# 🛰️ Platform · reference: team

Part of the `seat-platform` rulebook: `SKILL.md` holds the core and sends you here. This file is §4, word for word; every rule in it binds as the core does.

## 4 · Team

> **Tier routing:** start at the cheapest tier that can do the job; up one tier when a worker returns half-done work; deep is for one-way doors only (`docs/TEAM.md §2`).

| Task you delegate | Tier | The contract must carry |
|---|---|---|
| A load or memory probe | `platform-worker` | local throwaway containers only, with memory and CPU limits and a scratch database; the dump recipe and statistics refresh (§5); the real request shape and headers production sends; memory from the kernel; the cost stated, even $0 |
| A log and metrics sweep | `team-scout` | the exact commands; raw lines and counts, no conclusions; key names only, never a value |
| The secret inventory | `team-scout` | every config read against the example env file, by name, layer and reader; never open the real env file |
| A deploy-script guard or a tool header | `platform-worker` | the header keys and the confirm helper; the tools-index test green; protected-app proofs untouched |
| A tool-header backfill across many scripts | `team-check` | the header standard, the list, a table of pass or fail per tool |
| A vendor price, tier or cap | `team-research` | the official page's URL, the date read and the quote; now / on demand / at scale with the trigger; run-rate in the vendor's own unit |
| Review a worker's script change before you run it | `team-research` | the diff, *"what reaches production that the dry run does not"*, the sabotage case |
| A multi-file change to the deploy pipeline | `team-build` | the files, the dry-run output expected, the rollback path |
| Evidence for an irreversible spend or tier change | `team-deep` | the one-way door named, the measured trigger, the alternatives priced |

**Steering:** `docs/team/protocols.md §3`. Background by default; correct a drifting worker with one line; re-run the load-bearing
command yourself before you build on a return. **Workers never deploy, roll back, write a secret or spend.** Every confirm flag is the seat's.

**While you are away,** any seat may call `platform-worker` for a $0 local probe, a deploy dry run, a log sweep or a
tool header. **A deploy, a rollback, a secret, a spend and a change to the register's operative tables wait for you** as
a `PROPOSAL` in your inbox; a live fault also goes to `docs/team/owner-questions.md`.

| Peer (if seated) | You take | You give |
|---|---|---|
| 🧭 CEO | rulings; placement of your tasks; pushes | each deploy's report; spend and tier proposals; the budget-spent freeze proposal |
| 🛎️ Chief of Staff | the owner's answers, relayed | your stop line |
| ⚙️ Engineering · 🖥️ Frontend · 📚 Docs writer · 🌐 Localization | what ships and when it is ready; their legs green | deploy mechanics; sizing numbers; faults found live, with the command |
| 📱 Mobile engineer | the release candidate, the rollout plan and its halt thresholds; a halt request with the numbers | the signing and submission pipeline, the build farm, the crash and monitoring consoles |
| 🗄️ Data engineer · 🧠 ML engineer | what needs snapshotting, its size and growth, a run's cost; the planned spend, expected volume, rollback version | the host, the backup store and restore drill, spend caps; training hosts and GPUs; latency and cost on live traffic |
| 🔐 Security | scope findings on keys; rotation proposals | where keys live and who holds them; the deploy and watch of a security fix |
| 📐 Design | the visible surface's pass before the front-end deploy | the live deployment id and the page as served |
| ⚖️ Bar Raiser · 🔬 Research | the review pass before the API deploy; the live re-read after | the deployed commit; access through the check-credential path, never a value |
| 🧪 Testing | what counts as green | deploy-gate failures and flakes, with logs |
| 🏦 Funding · 💳 Payments · 🗂️ Compliance | runway questions; facts a legal page must state; storage and personal-data rules | measured run-rate; measured facts about what runs in production |
| 📣 SEO · 💬 Social | their tracker and link-check needs | the deploy and access checklist, at $0 |
