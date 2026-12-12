"""The per-turn context a seated team pays: short descriptions, slim cores with references read on demand,
short worker stubs, and a lean docs/TEAM.md with its protocols on demand.

    python3 -m unittest tests.test_slim_context -v        (from the repo root; stdlib only)
"""
from __future__ import annotations

import json
import re
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

HERE = Path(__file__).resolve().parent
REPO = HERE.parent
SETUP = REPO / "skills" / "team-setup"
SCRIPTS = SETUP / "scripts"
sys.path.insert(0, str(HERE))
sys.path.insert(0, str(SCRIPTS))

import repo_fixtures as fx  # noqa: E402
import seatgen  # noqa: E402
import teamlib  # noqa: E402

DESCRIPTION_MAX = 350   # a seat's description: listed on every turn, once per seated seat
TOP_DESCRIPTION_MAX = 600  # team-setup and team-reevaluate
CORE_MAX = 10 * 1024    # a seat's SKILL.md: preloaded into every worker spawn and loaded with the seat
CORE_AVERAGE_MAX = 8 * 1024
WORKER_MAX = 1600       # a generated worker file
CAT = teamlib.catalogue()


def description(skill_md: Path) -> str:
    fm = re.match(r"---\n(.*?)\n---\n", skill_md.read_text(encoding="utf-8"), re.S).group(1)
    return re.search(r'^description:\s*"(.*)"\s*$', fm, re.M | re.S).group(1).replace('\\"', '"')


class Catalogue(unittest.TestCase):
    def test_every_seat_description_is_short_and_shaped(self):
        for team, row in CAT.items():
            desc = description(teamlib.SEATS_SRC / row["skill"] / "SKILL.md")
            with self.subTest(team):
                self.assertLessEqual(len(desc), DESCRIPTION_MAX, desc)
                self.assertTrue(desc.startswith(row["mark"]), desc)
                self.assertIn(". Use ", desc, "the triggers start at 'Use'")
                self.assertLessEqual(desc.count("Not for"), 1, desc)
                self.assertNotIn("Do NOT", desc)

    def test_no_description_names_a_seat_that_may_be_absent(self):
        """A description is listed whatever the roster holds, so it names no other seat's skill, and no other
        seat by name except the ones every team keeps (teamlib.ALWAYS)."""
        always = {CAT[t]["seat"] for t in teamlib.ALWAYS}
        for team, row in CAT.items():
            desc = description(teamlib.SEATS_SRC / row["skill"] / "SKILL.md")
            with self.subTest(team):
                self.assertNotRegex(desc, r"seat-[a-z]", desc)
                for other, o in CAT.items():
                    if other != team and o["seat"] not in always:
                        self.assertNotRegex(desc, rf"(?<![\w-]){re.escape(o['seat'])}(?![\w-])", f"names {o['seat']}")

    def test_every_core_is_slim_and_points_at_its_references(self):
        sizes = []
        for team, row in CAT.items():
            folder = teamlib.SEATS_SRC / row["skill"]
            core = (folder / "SKILL.md").read_text(encoding="utf-8")
            sizes.append(len(core.encode()))
            with self.subTest(team):
                self.assertLessEqual(len(core.encode()), CORE_MAX)
                heads = [int(h) for h in re.findall(r"(?m)^## (\d) · ", core)]
                self.assertEqual(heads, [0, 1, 5, 6], "the core keeps the seat, the first action, rules and traps, done")
                self.assertIn("## Read on demand", core)
                self.assertIn(f"`.claude/skills/{row['skill']}/references/`", core)
                for n, ref in ((2, "thinking.md"), (3, "method.md"), (4, "team.md")):
                    self.assertIn(f"`{ref}`, §{n}", core, f"the index names {ref}")
                    body = (folder / "references" / ref).read_text(encoding="utf-8")
                    self.assertEqual(re.findall(r"(?m)^## (\d) · ", body), [str(n)], ref)
        self.assertLessEqual(sum(sizes) / len(sizes), CORE_AVERAGE_MAX)

    def test_no_first_action_reads_a_large_register_whole(self):
        for team, row in CAT.items():
            core = (teamlib.SEATS_SRC / row["skill"] / "SKILL.md").read_text(encoding="utf-8")
            first = re.search(r"(?ms)^## 1 · .*?(?=^## )", core).group(0)
            with self.subTest(team):
                self.assertNotRegex(first, r"Read `docs/(DECISIONS|DESIGN)", "a register is searched, never read whole")
                self.assertNotRegex(first, r"\*\*Read the (register|state)\b")
                self.assertIn("Read `docs/TEAM.md` (the core)", first)
                self.assertIn("docs/team/protocols.md", first)
                if "DECISIONS.md" in first:
                    self.assertIn("never a whole read", first)

    def test_the_top_level_skills_have_short_descriptions_with_their_triggers(self):
        triggers = {"team-setup": ["set up the team", "sync the team's rulebooks"],
                    "team-reevaluate": ["re-evaluate the team", "add Sales to the team"]}
        for skill, phrases in triggers.items():
            desc = description(REPO / "skills" / skill / "SKILL.md")
            with self.subTest(skill):
                self.assertLessEqual(len(desc), TOP_DESCRIPTION_MAX, desc)
                for p in phrases:
                    self.assertIn(p, desc)

    def test_the_team_template_is_a_lean_core_and_the_protocols_hold_the_rest(self):
        core = (SETUP / "templates" / "TEAM.md").read_text(encoding="utf-8")
        proto = (SETUP / "templates" / "protocols.md").read_text(encoding="utf-8")
        self.assertEqual(re.findall(r"(?m)^## (\d+) · ", core), ["1", "2", "8", "9"])
        self.assertEqual(re.findall(r"(?m)^## (\d+) · ", proto), ["3", "4", "5", "6", "7", "10", "11"])
        self.assertIn("outranks everything here", core)
        self.assertIn("The mark is identity", core)
        # The naming rule binds on every turn, so it is in the core; the table it points to is on demand.
        self.assertIn("The mark titles the session too", core)
        self.assertIn("protocols §11", core)
        self.assertIn("## 11 · Naming sessions", proto)
        self.assertIn("never read them whole", core)
        self.assertLess(len(core.encode()), 8 * 1024)
        for rule in ("No git.", "Never take a ruling for the seat.", "Stop on surprise.", "Return ten lines or fewer",
                     "When another seat called you", "Log everything verbose", "Work only the contract"):
            self.assertIn(rule, proto.split("## 10 · ", 1)[1], rule)


class Seated(unittest.TestCase):
    def setUp(self) -> None:
        self._tmp = tempfile.TemporaryDirectory(prefix="agent-team-slim-")
        base = Path(self._tmp.name).resolve()
        (base / "home").mkdir()
        self.env = fx.isolated_env(base / "home", base)
        self.root = fx.build_lib(base / "repo", self.env)

    def tearDown(self) -> None:
        self._tmp.cleanup()

    def scaffold(self, *args) -> subprocess.CompletedProcess:
        res = subprocess.run([sys.executable, str(SCRIPTS / "scaffold.py"), "--root", str(self.root), *args],
                             capture_output=True, text=True, encoding="utf-8", env=self.env)
        self.assertEqual(res.returncode, 0, res.stdout + res.stderr)
        return res

    def seat(self, seats: list) -> None:
        plan = self.root / "docs" / "team" / "plan.json"
        plan.parent.mkdir(parents=True, exist_ok=True)
        plan.write_text(json.dumps({"project": "Tally", "seats": seats}, ensure_ascii=False), encoding="utf-8")
        self.scaffold("--plan", plan)

    def test_setup_copies_references_hashes_them_and_writes_short_workers(self):
        self.seat([{"team": "ceo"}, {"team": "engineering"},
                   {"team": "quality", "type": "merge", "seat": "Quality", "mark": "🛡️", "of": ["testing", "bar-raiser"]}])
        skills = self.root / ".claude" / "skills"
        self.assertTrue((skills / "seat-engineering" / "references" / "method.md").is_file())
        self.assertTrue((skills / "seat-quality" / "references" / "testing" / "method.md").is_file())
        self.assertTrue((skills / "seat-quality" / "references" / "bar-raiser" / "method.md").is_file())
        merged = description(skills / "seat-quality" / "SKILL.md")
        self.assertLessEqual(len(merged), seatgen.MERGED_DESCRIPTION_MAX)
        self.assertTrue((self.root / "docs" / "team" / "protocols.md").is_file())
        for team in ("ceo", "engineering", "quality"):
            worker = (self.root / ".claude" / "agents" / f"{team}-worker.md").read_text(encoding="utf-8")
            self.assertLessEqual(len(worker.encode()), WORKER_MAX, team)
            self.assertRegex(worker, rf"(?m)^skills:\n  - seat-{team}$", "the core is preloaded")
            self.assertIn("`docs/team/protocols.md` §10", worker)
            for never in ("git (add, commit, push)", "anything outward", "PROPOSAL", "Stop and report on surprise"):
                self.assertIn(never, worker)
        # an edit to a reference is an edit to the rulebook: the lock hashes the whole folder
        ref = skills / "seat-engineering" / "references" / "team.md"
        ref.write_text(ref.read_text(encoding="utf-8") + "\nOur own rule.\n", encoding="utf-8")
        out = self.scaffold("--sync").stdout
        self.assertIn("kept (edited in this project): .claude/skills/seat-engineering", out)
        self.assertIn("Our own rule.", ref.read_text(encoding="utf-8"))

    def test_sync_upgrades_a_team_seated_by_an_earlier_version(self):
        self.seat([{"team": "ceo"}, {"team": "engineering"}])
        team_doc = self.root / "docs" / "TEAM.md"
        proto = self.root / "docs" / "team" / "protocols.md"
        # Rebuild what 1.3 wrote: §3 to §7 inside TEAM.md (with a project edit), no protocols.md, a SKILL.md-only
        # rulebook recorded in the lock, the old generator with the project's own tiers.
        moved = re.search(r"(?ms)^## 3 · .*?(?=^## 10 · )", proto.read_text(encoding="utf-8")).group(0)
        moved = moved.replace("A new type is fine when none of these fits", "Our own type rule. A new type is fine when none of these fits")
        text = team_doc.read_text(encoding="utf-8")
        text = re.sub(r"(?ms)^## 3 to 7\b.*?(?=^## 8 · )", lambda _: moved, text)
        team_doc.write_text(text, encoding="utf-8")
        roster = teamlib.roster(team_doc)
        proto.unlink()
        eng = self.root / ".claude" / "skills" / "seat-engineering"
        old_core = "---\nname: seat-engineering\ndescription: \"⚙️ old\"\n---\n# ⚙️ Engineering\n\nthe 1.3 rulebook\n"
        for f in sorted(eng.rglob("*"), reverse=True):
            f.unlink() if f.is_file() else f.rmdir()
        (eng / "SKILL.md").write_bytes(old_core.encode())
        lock = teamlib.load_lock(self.root)
        lock["seat-engineering"]["hash"] = __import__("hashlib").sha256(b"SKILL.md" + old_core.encode()).hexdigest()
        teamlib.save_lock(self.root, lock)
        gen = self.root / "scripts" / "gen-team-agents.py"
        gen.write_text(re.sub(r'"execution": \{"model": "\w+"', '"execution": {"model": "our-model"',
                              gen.read_text(encoding="utf-8")).replace("Before the task, read", "OLD BODY"), encoding="utf-8")

        out = self.scaffold("--sync").stdout
        self.assertIn("updated: .claude/skills/seat-engineering", out)
        self.assertTrue((eng / "references" / "method.md").is_file())
        self.assertIn("moved: TEAM.md §3 to §7 into docs/team/protocols.md", out)
        p = proto.read_text(encoding="utf-8")
        self.assertIn("Our own type rule.", p, "the project's own §3 to §7 move word for word")
        self.assertIn("## 10 · Rules every worker follows", p)
        t = team_doc.read_text(encoding="utf-8")
        self.assertNotIn("## 6 · Talking to each other", t)
        # The pointer heading stays, whichever sections protocols.md holds by then.
        self.assertRegex(t, r"(?m)^## 3 to 7\b[^\n]*· ")
        self.assertEqual(teamlib.roster(team_doc), roster, "the roster is untouched")
        self.assertIn("updated: scripts/gen-team-agents.py (its TIERS kept)", out)
        g = gen.read_text(encoding="utf-8")
        self.assertIn('"execution": {"model": "our-model"', g)
        worker = (self.root / ".claude" / "agents" / "engineering-worker.md").read_text(encoding="utf-8")
        self.assertIn("model: our-model", worker)
        self.assertIn("Before the task, read", worker)
        # a second sync changes nothing
        again = self.scaffold("--sync").stdout
        self.assertNotIn("updated:", again)
        self.assertNotIn("moved:", again)

    def test_a_crlf_checkout_is_not_read_as_edited(self):
        """git's autocrlf on Windows checks the rulebooks out with CRLF; the lock holds LF hashes."""
        self.seat([{"team": "ceo"}, {"team": "engineering"}])
        eng = self.root / ".claude" / "skills" / "seat-engineering"
        for f in eng.rglob("*.md"):
            f.write_bytes(f.read_bytes().replace(b"\r\n", b"\n").replace(b"\n", b"\r\n"))
        out = self.scaffold("--sync").stdout
        self.assertNotIn("kept (edited in this project): .claude/skills/seat-engineering", out)
        # a real edit in a CRLF checkout still counts
        core = eng / "SKILL.md"
        core.write_bytes(core.read_bytes() + b"Our own rule.\r\n")
        out = self.scaffold("--sync").stdout
        self.assertIn("kept (edited in this project): .claude/skills/seat-engineering", out)


if __name__ == "__main__":
    unittest.main()
