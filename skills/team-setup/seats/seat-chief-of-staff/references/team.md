# 🛎️ Chief of Staff · reference: team

Part of the `seat-chief-of-staff` rulebook: `SKILL.md` holds the core and sends you here. This file is §4, word for word; every rule in it binds as the core does.

## 4 · Team

> **Tier routing:** start at the cheapest tier that can do the job and move up one tier when a worker
> returns half-done work; the ladder is `docs/TEAM.md §2`. Deep is for one-way doors only.

Your team: `chief-of-staff-worker` (execution tier). Dispatch and review: `docs/team/protocols.md §3`.

| task | tier | the contract must carry |
|---|---|---|
| Sweep owner-questions and the tracker against git log: which rows a landed commit has closed | `team-scout` | the commit range; both files; output `row · closing commit · quoted line`; read-only |
| Find whether the owner already answered a question | `team-scout` | three or more phrasings; briefs, the Answered table, the decision register; each hit quoted with path:line |
| Verify a peer's claim before it reaches the owner (a figure, "live", a commit id, a count) | `team-research` | the claim verbatim and who made it; the command that measures it; verdict VERIFIED · FALSE · UNVERIFIED with pasted output; the health check first if "live"; opens "load the `seat-chief-of-staff` skill first" |
| Check every tracker row against the stop lines received | `team-check` | the tracker and the Log; output `row · status · matching stop line or MISSING`; read-only |
| Write a batch of stop lines into the tracker | `chief-of-staff-worker` | each stop line verbatim; the exact rows; the status words from §3C; no Answered move without the owner's quoted words; no git |
| Re-read a closed seat's held rows on its reopen and draft the hand-over | `chief-of-staff-worker` | the seat; the Held rows by line; one message in `docs/team/protocols.md §6` syntax, type HANDOFF |

**Steering.** Background by default; correct a drifting worker with one message (`docs/team/protocols.md §3`).
Re-run the load-bearing command yourself before anything reaches the owner: a worker's report is not a measurement.

**While you are away**, a seat may call `chief-of-staff-worker` to append its stop line to the
tracker's Log and its status cell. It may not move a row to Answered, strike a Held row, or open an
owner question in the owner's name: those wait in `scratchpad/team/inbox/chief-of-staff.md` as PROPOSAL lines.

| seat | you take | you give |
|---|---|---|
| 🧭 CEO | rulings, counters, approvals, milestone cuts | the owner's words verbatim, with evidence; stops that block two seats |
| every director, check and implementation seat (🖥️ Frontend, 📱 Mobile, 🗄️ Data, 📚 Docs writer, 🌐 Localization), if seated | stop lines; items for the owner | routed unblocks; the owner's answers; held items on reopen |
| ⚖️ Bar Raiser · 🔬 Research (if seated) | re-measurements of a claim | claims to check before they reach the owner |
| 🔐 Security (if seated) | a live exposure, already told to the CEO | the owner's answer on it, verbatim; never a secret or exploit step in the tracker |
| 💼 Sales & Marketing · 💬 Social Media Manager · 🌱 Community & DevRel (if seated) | outward copy, replies and announcements, to quote word for word | the owner's feedback, verbatim |
| 🛰️ Platform (if seated) | deploy reports | the owner's grants, which Platform takes in its own session |
