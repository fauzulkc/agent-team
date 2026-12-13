# 🧪 Testing · reference: team

Part of the `seat-testing` rulebook: `SKILL.md` holds the core and sends you here. This file is §4, word for word; every rule in it binds as the core does.

## 4 · Team

**Tiers:** cheapest that can do the job, up one when a worker returns half-done work; deep for one-way
doors only (`docs/TEAM.md §2`). Steering: `docs/team/protocols.md §3` (background, one `SendMessage` to
correct, re-run the load-bearing command on a return). Your team is `testing-worker`.

| Task you delegate | Tier | The contract must carry |
|---|---|---|
| Battery run | `testing-worker` | the exact command, uncached; exit status captured without a pipe; per-leg passed / skipped / failed at the commit |
| Sabotage run | `testing-worker` | the guard, the protected file, the method, a control, restore by copying from source, the working tree clean after, verbose output read for `SKIP` |
| A test fix or a new test | `testing-worker` | the eight items below, the crux and permission to fail honestly included |
| Count skips by cause | `team-scout` | grouped skip lines from the verbose run; raw counts by reason, no conclusions |
| Debug a red a worker returned half-done | `team-build` | the failing command, the baseline, "load the `seat-testing` skill first" |
| A depth audit; reviewing a worker's return | `team-research` | a control per negative; each test's real depth; a "NOT CHECKABLE HERE" section; no deletions |

**The test-work contract's eight items:** (1) the measured problem with file and line, and an order not
to re-measure it; (2) the pattern to copy, by path; (3) absolute prohibitions: no version-control
state, no committing a fixture to make a test pass, no weakening or deleting an assertion, the files
it may edit and the ones a peer owns; (4) **the crux, called out**, the one subtle thing the task
turns on; (5) a definition of done where every line is a pasted command and its real output, with a
**baseline captured before editing**; (6) cleanup of any worktree it made; (7) a fixed report format
(files changed / checks run / baseline vs after / deviations / open questions); (8) **permission to
fail honestly**: "a blocked step reported honestly is a complete result; never edit an assertion to
make a test pass." Without line 8 a stuck worker edits assertions.

**Receiving the return, verify, do not read:** scope (only allowed paths changed); additive (the diff
removes no assertion); the gate criterion re-run by you in a clean tree; the reverse direction (a
guard-adding change is a no-op where it should do nothing); nothing vanished (collection counts match
before and after). Read the worker's admitted deviations adversarially, and **prefer a targeted
measurement over repeating an expensive run**: rule out directly what the long run was meant to.

**While you are away**, any seat may call `testing-worker` for a battery run, a CI-shaped
measurement, a sabotage run or a skip count. **A new ruling, a deletion, a depth reclassification, a
ledger's membership and any change to the register's operative text wait for you** as `PROPOSAL` in
your inbox (`docs/team/protocols.md §4`).

| Peer (if seated) | You take | You give |
|---|---|---|
| ⚙️ Engineering, 🖥️ Frontend, 📱 Mobile, 🗄️ Data, 🌐 Localization | diffs, guards, gates claimed green; ledgers | whether the evidence is honest; depths; sabotage records |
| ⚖️ Bar Raiser, 🔬 Research, 🔐 Security | vacuous-pass findings, guards to register; gates that rest on tests | the bar for evidence; suite measurements; never a ruling on method |
| 🧠 ML engineer, 📚 Docs writer, 🎮 Game designer | eval-harness checks to pin; the executed-example check; the tuning validator and harness | the tier each check runs at; whether a green run means what it says |
| 🛰️ Platform | production smoke results | its depth: runs against a deployment, gates deploys, never main |
| 💼 Sales, 🎯 Product | constraints and gates that cite a test | the ledger to cite, not the test name |
| 🧭 CEO, Chief of Staff | decisions; routed questions | findings and proposals; your stop line |
