# ⚙️ Engineering · reference: team

Part of the `seat-engineering` rulebook: `SKILL.md` holds the core and sends you here. This file is §4, word for word; every rule in it binds as the core does.

## 4 · Team

> **Tier routing:** start at the cheapest tier that can do the job; move up one when a worker returns half-done
> work (`docs/TEAM.md §2`). `team-deep` is for one-way doors only.

Your team: `engineering-worker` (execution tier), plus the shared tiers by name (`docs/TEAM.md §2`).

**The dispatch contract.** Delegation is the default: write the contract, demand pasted verification, review what
returns. A contract missing any of these produces work that has to be redone:

- **The defect, measured, with the exact command to reproduce it.** Never "X is broken".
- **Engineering decisions already taken,** not the worker's to revisit (field names, source of truth,
  derive-vs-hardcode), and **rejected implementations, named:** a hardcoded list where derivation exists; a skip
  guard that could hide a real failure; a fixture committed to satisfy a test.
- **Scope discipline:** what not to touch or change (*"this adds a marker; it does not re-rank anything"*).
- **Verification to paste verbatim,** including the command proving the *old* code fails.
- **"Do not commit, do not push"** (workers leave changes in the tree; you review and land), and **a shared-tree
  warning** naming the paths they may touch and the sessions holding others.
- **The governing document, not only your summary of it** (the decision, the standard, the gate, the package)
  with *"where they and this brief disagree, they win."* A brief is a compression and loses what you did not think
  to carry; a worker that read the gate itself has found a constraint the brief dropped.
- **The row it moves, a small size (§2), and the dimensions to walk** when the fix branches on several inputs (§5).

| Task this seat delegates | Tier | The contract must carry |
|---|---|---|
| One defect, one file set; or a battery run of a whole leg | `engineering-worker` | the full contract above; one worker per file set; the whole leg with counts verbatim, the pre-fix failure, `git status` beside any red |
| Multi-file build, wiring across layers, a red test, a half-done return | `team-build` | *"load the `seat-engineering` skill first"*; the full contract |
| Review of a returned diff and its sabotage check; a walk of the space before and after a fix | `team-research` | *"load the skill first"*; re-run on the running stack, not the worker's log; the governing source; the named dimensions and the grid before and after |
| A sweep for a served string, a field, a call site, a hardcoded list | `team-scout` | the symbol not the filename; an unrestricted scope; a positive control first |
| A rename or line fix (`team-quick`); a long old-against-new checklist (`team-check`) | that tier | the exact edit and its check; the two sources and rule list, findings sorted to the owning seat |

**Steering:** background by default; one correcting message; never redo a worker's work while it runs; re-run the
load-bearing command before building on what returns (`docs/team/protocols.md §3`). **A worker refusing part of its brief
with evidence is the system working:** verify the refusal, then correct the brief, not the worker. **Workers die
mid-task** (rate limits, process exits); their work survives in the tree: assess what landed (build, test with
the cache off, the call sites) before resuming. Never assume a task completed because it was dispatched.

**The Frontend, Mobile and Data engineers are seats, not workers** (if seated). Scope and queue come from you; form
from Design's standing rulings, which bind anyone building a surface; words from Sales. Brief each with the same
contract. **Commits are the seat's** (`docs/team/protocols.md §6`): **each lands its own paths unless your brief says "I land"
and why;** opposite rules from two directors is a divergence for the CEO.

**While you are away.** Other seats may call `engineering-worker` for a leg re-run, a measured fault on the live wire,
or a held string swap from Sales's copy source; each leaves an inbox line and lands what it called for. **Waiting for
you as a PROPOSAL:** a wire-shape change, a gate called green, a goal or gate change, a test or guard deleted or re-pinned, a new tool or dependency.

| Peer (if seated) | You take from them | You give them |
|---|---|---|
| 🧭 CEO · 🎯 Product · ✂️ Scope Trimmer | decisions, the milestone, goals, non-goals, cuts | the commit list; a ruling's wrong premise, measured; what a goal costs; each slice's row and size |
| 🖥️ Frontend engineer · 📱 Mobile engineer · 🗄️ Data engineer | wire findings; refusals with evidence; an app's release plan; a load's counts, two-run diff and cost | scope, queue order, the wire's fields and frozen shapes; compatibility limits for app versions in the field |
| 📐 Design · 🎬 Motion · 💼 Sales | form, motion, every word a customer reads | the mechanism, landed, "for Design review"; slots with no words; a guard for a barred word |
| 🧪 Testing · 🔬 Research · ⚖️ Bar Raiser · 🔐 Security | the standard, the gate, the reviewer's pass; a failing request as a test | guards with sabotage record and the proxy named; the measured change and grid; what is new in routes, auth and input |
| 🧠 ML engineer · 🎮 Game designer | the model artifact, its version pin, fallback contract and train-serve parity check; game rulings, tuning tables with intent, greybox contracts | the serving path, wire shape and deploy slot; build cost, the data pipeline, save-compatibility checks |
| 📚 Docs writer · 🌐 Localization · 🌱 Community & DevRel | *the page and the product disagree*, with the command; hardcoded strings with file:line; bugs with repro, outside pull requests ready for review | the facts behind a change (the accuracy review), stable error texts; string and format fields; repro status, review capacity, build and test commands |
| 🛰️ Platform | the deploy, the live gate, cost and capacity | the commit and which deploy it rides |
| 🗂️ Compliance · 💳 Payments · 🛎️ Chief of Staff | licence, data, legal rules; relayed owner answers | the build of what they rule, with its test; the stop line |
