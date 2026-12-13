# How to author a seat rulebook

Every seat's rulebook (`.claude/skills/seat-<team>/`) follows this contract, whether it came from the
catalogue, was derived for a role the catalogue doesn't hold, or was written by hand. A **derived**
rulebook arrives as a copy of its base (core and references), its paths already renamed to the new
seat's, with an `AUTHORING NEEDED` banner line under the H1. Until that line is gone the seat has no
worker and the generator's `--check` fails, so a seat never works from a rulebook written for someone else.

## Before writing

1. Read the project's `docs/TEAM.md` (the core every seat reads) and `docs/team/protocols.md` (the
   protocol read on demand). The rulebook **points to them** as `docs/TEAM.md §n` (§1, §2, §8, §9) and
   `docs/team/protocols.md §n` (§3 to §7, §10, §11); it never restates tiers, message syntax, the inbox,
   git rules, the owner's report shape or how sessions are titled.
2. Read the seat's brief, `docs/team/<team>.md`: project facts live there, not in the rulebook.
3. Read the base rulebook it was derived from, and two or three neighbouring seats it hands off to,
   so the hand-off tables agree on both sides.
4. Research the role: three to five searches on how the best operator of this role works at a fast,
   early-stage company. Cite only pages you opened (`[read]`) or found (`[found]`); label anything
   second-hand `(secondary)`. When a split seat shares its base's role, research only what differs.

## The skeleton: a slim core and its references

**Why it is split:** a seat's description is listed on every turn of every session, and its `SKILL.md`
is loaded with the seat and preloaded into every worker it spawns. So the core holds what must bind on
every task, and the depth lives in `references/`, read before the work it covers.

```
seat-<team>/SKILL.md            the core, at most 10 KiB (aim for 8)
---
name: seat-<team>
description: "<mark> <Seat>: <the role, in one clause>. Use for <four to six trigger nouns or phrases>. Not for <one thing>."   ≤ 350 characters
---

# <mark> <Seat>

**Single loyalty: <one line>.**

## 0 · The seat
## 1 · First action, every time
## Read on demand                 the index: which reference to read before which work
## 5 · Rules and traps
## 6 · Done, stop, and report

seat-<team>/references/thinking.md   ## 2 · How this seat thinks at a fast startup
seat-<team>/references/method.md     ## 3 · The method
seat-<team>/references/team.md       ## 4 · Team
```

Each reference opens with a one-line header (`# <mark> <Seat> · reference: <what>`) saying it is part
of the rulebook and binds as the core does, then holds its section whole, under its own `## n · `
heading, so `§3c` means the same thing wherever it is cited.

| § | Where | Holds |
|---|---|---|
| 0 | core | What it owns and does not own (a table; exact files and paths are in the brief); whom it reports to; its kind; "a decision in `docs/DECISIONS.md` outranks this rulebook and your brief" |
| 1 | core | Read the inbox (delete exactly the lines read) → `docs/TEAM.md` (the core) → the brief → `git log` since its last commit, new decisions by `git diff`, the tracker → a health check only if it uses a live service. **A large register (decisions, design, motion, goals) is searched for the rows a task touches, never read whole.** |
| index | core | `## Read on demand`: the references folder by path, and one line per file naming its section, its topics and the work to read it before |
| 2 | `references/thinking.md` | 3–5 shifts written "from → to", each with its source; then its one-way doors (every check, every time) and two-way doors (decide in the seat, time-box, correct in place) |
| 3 | `references/method.md` | The role's core procedure, step by step |
| 4 | `references/team.md` | A table: task it delegates → tier by **name** (`team-quick`, `team-scout`, `team-check`, `<team>-worker`, `team-build`, `team-research`, `team-deep`) → what the contract must carry, including the reference sections the worker must read; steering (`docs/team/protocols.md §3`); what other seats may call its team for while it is away, and what waits for it as a PROPOSAL; a hand-off table of peer seats by mark and name ("if seated") |
| 5 | core | Its rules and traps, each with a one-line reason; ends "Traps this project has paid for live in your brief; add new ones there." **Keep here every prohibition that binds on every task;** a rule that binds only inside one procedure may live with it in §3, which the index sends the seat to before that procedure. |
| 6 | core | Done means (plus the brief's *Done means here*); the stop line (`docs/team/protocols.md §6`); the owner's report shape (`docs/team/protocols.md §7`: plain words, no codes, decision first) |

## Hard rules

- **Seven sections across the core and its references, the mark in the description and the H1, the
  `name` equal to its folder.**
- **A short description:** at most 350 characters: mark, role, triggers after "Use", at most one "Not
  for" clause. **It names no other seat's skill and no seat that may be absent** (only the CEO and the
  Bar Raiser are always seated): say "not for prices", never "use seat-sales".
- **A slim core:** at most 10 KiB; nothing moves to a reference that must bind on every task.
- **No model names**: tiers by name only, so a model change is one edit in `docs/TEAM.md` §2.
- **Project-neutral if it will be shared**; project facts go in the brief.
- **Bold the rule, then the reason.** Dense and imperative; 130–240 lines across core and references.
- **A check seat never signs off work its own seat built.** A split seat states its scope in §0 and
  names its sibling, and every hand-off between them goes through ASK or HANDOFF.
- **Delete the `AUTHORING NEEDED` banner line last**, then run `python3 scripts/gen-team-agents.py`
  (it writes the seat's worker now) and `python3 scripts/gen-team-agents.py --check` until it passes.
