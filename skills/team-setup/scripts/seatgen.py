#!/usr/bin/env python3
"""Compose seat rulebooks that the catalogue doesn't hold: merged seats and derived (new or split) seats.

    seatgen.py merge  --team growth --seat Growth --mark 📈 --of sales,seo,social --out <dir>
    seatgen.py derive --team web --seat "Web engineer" --mark 🖥️ --base seat-frontend \\
                      --kind implementation --reports-to Engineering --scope "only apps/web/" --out <dir>

A rulebook is a core SKILL.md (§0, §1, the "Read on demand" index, §5, §6) and its references/ folder
(§2 to §4, word for word). A MERGE is deterministic and complete: each member's whole preamble (the text
between its H1 and section 0) is kept under "As <member>" ahead of section 0, every section of every
member's core is kept under "As <member>", with a short header on holding several roles at once, and
every member's references/ go to references/<member>/, with the member's index pointing there. Every
member's own paths, in every member's text, become the merged seat's (`docs/team/<member>.md`,
`scratchpad/team/inbox/<member>.md`, `scratchpad/team/runs/<member>/`, `<member>-worker`,
`seat-<member>`), as a derive's do. It can be recomposed from newer member rulebooks at any time (`scaffold.py --sync` does).

A DERIVE copies a base rulebook and its references under the new seat's name and mark, rewrites the base seat's own
paths to the new seat's (`docs/team/<base>.md`, `scratchpad/team/inbox/<base>.md`,
`scratchpad/team/runs/<base>/`, `<base>-worker`, `seat-<base>`), adds the seat's scope to §0, and
puts an AUTHORING NEEDED banner at the top telling any reader not to act under it: the session that
created it rewrites the rulebook for the role (references/seat-contract.md), then deletes the
banner line. Until then the generator writes no worker for the seat, its --check fails, and
`scaffold.py` reports it.
Standard library only.
"""
from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from teamlib import SEATS_SRC, catalogue  # noqa: E402
if hasattr(sys.stdout, "reconfigure"):  # Windows consoles default to cp1252; seat marks need UTF-8
    sys.stdout.reconfigure(encoding="utf-8"); sys.stderr.reconfigure(encoding="utf-8")

AUTHORING_MARK = "AUTHORING NEEDED"
MERGED_DESCRIPTION_MAX = 600  # a merged seat's description; it is listed on every turn, so it stays short
SECTION_RE = re.compile(r"^## (\d) · (.+)$", re.M)


def parse(skill_text: str) -> dict:
    fm = re.match(r"---\n(.*?)\n---\n", skill_text, re.S)
    body = skill_text[fm.end():] if fm else skill_text
    desc = re.search(r'^description:\s*"(.*)"\s*$', fm.group(1), re.M).group(1) if fm else ""
    h1 = re.search(r"^# (.+)$", body, re.M)
    loyalty = re.search(r"Single loyalty:\s*(.+?)\*\*", body, re.S)
    first = SECTION_RE.search(body)
    preamble = body[h1.end():first.start()].strip() if h1 and first and first.start() > h1.end() else ""
    sections: dict[int, tuple[str, str]] = {}
    matches = list(SECTION_RE.finditer(body))
    for i, m in enumerate(matches):
        end = matches[i + 1].start() if i + 1 < len(matches) else len(body)
        sections[int(m.group(1))] = (m.group(2).strip(), body[m.end():end].strip())
    return {"description": desc.replace('\\"', '"'), "h1": h1.group(1) if h1 else "",
            "loyalty": re.sub(r"\s+", " ", loyalty.group(1).replace("**", "")).strip() if loyalty else "",
            "preamble": preamble, "sections": sections, "body": body}


def first_sentence(desc: str) -> str:
    d = re.sub(r"^\S+\s", "", desc, count=1)  # drop the mark
    return d.split(". ")[0].rstrip(".")


def quote(s: str) -> str:
    return s.replace("\\", "\\\\").replace('"', '\\"')


def references(skill_dir: Path) -> dict[str, str]:
    """A rulebook's reference files, {"references/<name>.md": text}, in name order."""
    d = skill_dir / "references"
    return {f"references/{p.relative_to(d).as_posix()}": p.read_text(encoding="utf-8")
            for p in sorted(d.rglob("*.md"))} if d.is_dir() else {}


def member_refs(text: str, member: str) -> str:
    """Point a member's references at its own subfolder of the merged seat's references/, so two members'
    `references/method.md` never collide (`references/testing/method.md`, `references/bar-raiser/method.md`)."""
    return re.sub(rf"(?<![\w/-])((?:\.claude/skills/seat-{re.escape(member)}/)?references/)(?=[\w-]+\.md|`)",
                  rf"\g<1>{member}/", text)


def compose_merge(team: str, seat: str, mark: str, members: list[str]) -> str:
    """The merged seat's SKILL.md alone; compose_merge_files() has its references too."""
    return compose_merge_files(team, seat, mark, members)["SKILL.md"]


def compose_merge_files(team: str, seat: str, mark: str, members: list[str]) -> dict[str, str]:
    """The merged seat's files, {relative path: text}: one SKILL.md holding every member's core, and every
    member's references under references/<member>/, each with the merged seat's paths."""
    cat = catalogue()
    parsed = []
    for m in members:
        row = cat[m]
        parsed.append((row, parse((SEATS_SRC / row["skill"] / "SKILL.md").read_text(encoding="utf-8"))))
    teams = [r["team"] for r, _ in parsed]

    def own(text: str, member: str | None = None) -> str:  # every member's own paths become the merged seat's
        if member:
            text = member_refs(text, member)
        for m in teams:
            text = own_paths(text, m, team)
        return text

    roles = [r["seat"] for r, _ in parsed]
    role_list = ", ".join(roles[:-1]) + " and " + roles[-1] if len(roles) > 1 else roles[0]
    desc = (f"{mark} {seat}: one seat holding the {role_list} roles. Use for anything those seats handle: "
            + "; ".join(first_sentence(p["description"]) for _, p in parsed) + ".")
    if len(desc) > MERGED_DESCRIPTION_MAX:
        desc = desc[:MERGED_DESCRIPTION_MAX - 1].rsplit(" ", 1)[0] + "…"
    out = [f'---\nname: seat-{team}\ndescription: "{quote(desc)}"\n---\n',
           f"# {mark} {seat}\n",
           "**Single loyalty: each role below, held honestly at once.**\n",
           *(f"*As {r['mark']} {r['seat']}:* " + re.sub(r"^(#+) ", r"\1### ", own(p["preamble"], r["team"]), flags=re.M) + "\n"
             for r, p in parsed if p["preamble"]),
           f"<!-- COMPOSED by agent-team seatgen from {', '.join(r['skill'] for r, _ in parsed)}. "
           "Recomposed by `scaffold.py --sync` while unedited; edit freely to make it this project's own. -->\n",
           "**This seat holds several roles in one session**, because the project is small enough that "
           "separate seats would be overhead. Four rules come with that:\n"
           "- **Name the hat.** Every message and report says which role is speaking "
           f"(`{mark} {seat} (as {roles[0]})`). A decision in one role's register is recorded there.\n"
           "- **When the roles pull against each other, say so.** Name the conflict in your report and "
           "take it to the CEO; never settle it silently in favour of the role you were wearing.\n"
           "- **Checks stay independent.** If a check seat (Bar Raiser, Testing, User, Security) is held "
           "here, it never signs off work this same seat built; ask another seat's team to check it.\n"
           "- **Grow out of it.** When one role's work dominates, ask for a split (`team-reevaluate`).\n"]
    for n in range(7):
        if not any(n in p["sections"] for _, p in parsed):
            continue  # a section every member keeps in references/ (§2 to §4)
        title = next(p["sections"][n][0] for _, p in parsed if n in p["sections"])
        out.append(f"## {n} · {title}\n")
        for row, p in parsed:
            if n in p["sections"]:
                body = own(p["sections"][n][1], row["team"])
                body = re.sub(r"^### ", "#### ", body, flags=re.M)
                body = re.sub(r"^## (?!\d · )", "#### ", body, flags=re.M)  # "## Read on demand" stays in its member
                out.append(f"### As {row['mark']} {row['seat']}\n\n{body}\n")
    files = {"SKILL.md": "\n".join(out).rstrip() + "\n"}
    for row, _ in parsed:
        for path, text in references(SEATS_SRC / row["skill"]).items():
            files[f"references/{row['team']}/{path[len('references/'):]}"] = own(text, row["team"])
    return files


def own_paths(body: str, base_team: str, team: str) -> str:
    """Rewrite a base rulebook's references to its own seat (brief, inbox, run logs, worker, skill name) so
    they point at the derived seat `team`. References to other seats are left alone."""
    b = re.escape(base_team)
    edge = r"(?![\w-])"
    for pat, new in ((rf"docs/team/{b}\.md", f"docs/team/{team}.md"),
                     (rf"scratchpad/team/inbox/{b}\.md", f"scratchpad/team/inbox/{team}.md"),
                     (rf"scratchpad/team/runs/{b}/", f"scratchpad/team/runs/{team}/"),
                     (rf"(?<![\w-]){b}-worker{edge}", f"{team}-worker"),
                     (rf"(?<![\w-])seat-{b}{edge}", f"seat-{team}")):
        body = re.sub(pat, new, body)
    return body


def compose_derive(team: str, seat: str, mark: str, base: str, kind: str, reports_to: str, scope: str,
                   register: str = "", sibling: str = "") -> str:
    """The derived seat's SKILL.md alone; compose_derive_files() has its references too."""
    return compose_derive_files(team, seat, mark, base, kind, reports_to, scope, register, sibling)["SKILL.md"]


def compose_derive_files(team: str, seat: str, mark: str, base: str, kind: str, reports_to: str, scope: str,
                         register: str = "", sibling: str = "") -> dict[str, str]:
    """The derived seat's files, {relative path: text}: the base's core and references, under the new seat's
    name and paths, with the AUTHORING NEEDED banner on the core."""
    text = (SEATS_SRC / base / "SKILL.md").read_text(encoding="utf-8")
    p = parse(text)
    base_mark, _, base_name = p["h1"].partition(" ")
    base_row = next((r for r in catalogue().values() if r["skill"] == base), None)
    base_team = base_row["team"] if base_row else base[len("seat-"):] if base.startswith("seat-") else base
    base_seat = f"{base_row['mark']} {base_row['seat']}" if base_row else p["h1"]
    desc = (f"{mark} {seat}: {scope}. Derived from the {base_name} rulebook. "
            f"Use for this seat's work in a project whose docs/TEAM.md seats this role.")
    body = own_paths(p["body"], base_team, team)
    body = body.replace(f"# {p['h1']}", f"# {mark} {seat}", 1)
    banner = (f"\n> **{AUTHORING_MARK}. Do not act under this rulebook:** it was copied from {base_seat} "
              f"(`{base}`) for a new role the catalogue doesn't hold, and still describes that seat. A worker "
              f"or session that reads this: tell the CEO and stop. The session that seated it rewrites it for "
              f"**{seat}** following `references/seat-contract.md` in the team-setup skill (research the role, "
              f"keep the seven sections, cite sources, tier names only), then deletes this line. Kind: {kind}. "
              f"Reports to: {reports_to}. Scope: {scope}."
              + (f" Register: {register}." if register else "")
              + (f" Sibling seat: {sibling} (split the work by the scope above; hand off with ASK/HANDOFF)." if sibling else "")
              + "\n")
    body = re.sub(r"^(# .+\n)", lambda m: m.group(1) + banner, body, count=1, flags=re.M)
    scope_line = (f"\n**Scope of this seat:** {scope}."
                  + (f" Everything else in this role belongs to {sibling}." if sibling else "") + "\n")
    body = re.sub(r"^(## 0 · .+\n)", lambda m: m.group(1) + scope_line, body, count=1, flags=re.M)
    files = {"SKILL.md": f'---\nname: seat-{team}\ndescription: "{quote(desc)}"\n---\n' + body}
    for path, ref in references(SEATS_SRC / base).items():
        files[path] = own_paths(ref.replace(f"# {p['h1']} · ", f"# {mark} {seat} · ", 1), base_team, team)
    return files


def needs_authoring(skill_file: Path) -> bool:
    return skill_file.is_file() and AUTHORING_MARK in skill_file.read_text(encoding="utf-8")


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest="cmd", required=True)
    m = sub.add_parser("merge")
    m.add_argument("--team", required=True); m.add_argument("--seat", required=True)
    m.add_argument("--mark", required=True); m.add_argument("--of", required=True)
    m.add_argument("--out", type=Path, required=True)
    d = sub.add_parser("derive")
    for k in ("--team", "--seat", "--mark", "--base", "--kind", "--reports-to", "--scope"):
        d.add_argument(k, required=True)
    d.add_argument("--register", default=""); d.add_argument("--sibling", default="")
    d.add_argument("--out", type=Path, required=True)
    a = ap.parse_args()
    if a.cmd == "merge":
        files = compose_merge_files(a.team, a.seat, a.mark, [x.strip() for x in a.of.split(",") if x.strip()])
    else:
        files = compose_derive_files(a.team, a.seat, a.mark, a.base, a.kind, a.reports_to, a.scope, a.register,
                                     a.sibling)
    write_files(a.out / f"seat-{a.team}", files)
    for path, text in files.items():
        print(f"wrote {a.out / f'seat-{a.team}' / path} ({text.count(chr(10))} lines)")
    return 0


def write_files(dst: Path, files: dict[str, str]) -> None:
    """Write a composed rulebook's files under dst, LF on every platform, so the lock's hash matches."""
    for path, text in files.items():
        f = dst / path
        f.parent.mkdir(parents=True, exist_ok=True)
        f.write_bytes(text.encode("utf-8"))


if __name__ == "__main__":
    sys.exit(main())
