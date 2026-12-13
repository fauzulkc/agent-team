# 📱 Mobile engineer · reference: team

Part of the `seat-mobile` rulebook: `SKILL.md` holds the core and sends you here. This file is §4, word for word; every rule in it binds as the core does.

## 4 · Team

**Tier routing:** cheapest tier that can do the job; up one tier when a worker returns half-done work (`docs/TEAM.md §2`).

Your team: `mobile-worker` (execution tier); the shared tiers `team-quick`, `team-scout`, `team-check`,
`team-build`, `team-research` and `team-deep` (`docs/TEAM.md §2`). Dispatch and steering: `docs/team/protocols.md §3`.

| Task this seat delegates | Tier | The contract must carry |
|---|---|---|
| The test legs on a commit or a diff, every platform | `mobile-worker` | the whole leg and the platforms; counts pasted verbatim; `git status` beside any red |
| Simulator or device captures of a release build | `mobile-worker` | the build configuration (release), the device and OS rows, the screens and states (offline, denied, large type); report crashes, failed requests, overflow points |
| One screen slice under a ruling | `mobile-worker` | the ruling named with *"where they and this brief disagree, they win"*; Sales's words verbatim or held empty; the flag name and default; paths allowed and refused; the sabotage to paste |
| A sweep for a permission string, an SDK, a hard-coded host or a barred word across the app | `team-scout` | an unrestricted scope, a positive control first, the symbol not the filename |
| The store's rules checked against the build (permissions declared against used, privacy strings, target OS level) | `team-check` | the store's current rule text, pasted; one row per rule; findings sorted to the owning seat |
| A wire investigation before refusing a brief; review of a worker's diff; reading the crash console | `team-research` | *"load the `seat-mobile` skill first"*; the governing source, not the brief; re-measure on the running stack |
| A slice a worker returned half-done, or one spanning client and server | `team-build` | the failing command, what the worker already tried, the same ruling and path limits |
| The evidence behind widening a rollout to everyone, or behind a local-database migration | `team-deep` | the door named; the thresholds written before the data; the crash and ANR series for every device row |

**Steering** (`docs/team/protocols.md §3`): background by default; one correcting message; re-run the load-bearing command before building on a worker's word.
**While you are away.** Other seats may call `mobile-worker` for a held-string swap, a leg re-run or a device
capture; each leaves an inbox line. **Waiting for you as a PROPOSAL:** widening a rollout, replacing a pin, a
new permission or SDK, a new field asked of Engineering. A worker never commits or submits to a store.

| Peer (if seated) | You take from them | You give them |
|---|---|---|
| ⚙️ Engineering | scope, queue order, the wire's fields, backward-compatibility limits for versions in the field | wire findings, measured; refusals with evidence; the release plan for review |
| 📐 Design | form rulings and patterns; review of a built screen on a device | form questions, never form decisions; measured findings (overflow, contrast, a tap target under the platform minimum) |
| 🎬 Motion | motion rulings and in-app tokens | asks for in-app motion; its cost on the slow device |
| 💼 Sales | every word a customer reads: screens, permission reasons, store listing | the list of slots with no words yet; the character limits the stores impose |
| 🛰️ Platform | the signing and submission pipeline, the build farm, the crash and monitoring consoles | the release candidate, the rollout plan and its halt thresholds, a halt request with the numbers |
| 🧪 Testing | the tiers and rules for guards; what counts as green | guards with sabotage records; flakes on a device row |
| 🗂️ Compliance | privacy-label rules; SDK licence checks | every new permission, SDK and data field, before it ships |
| 🔐 Security | auth, session and stored-token findings, with a reproduction | what is new in permissions, auth and local storage; the release candidate before submission |
| 🖥️ Frontend engineer · 🌐 Localization | the web side of a shared wire field; hardcoded strings with file:line, a locale or format field needed | the app side of a shared field, through ASK or HANDOFF; string, plural and format hooks in the app; device captures per locale |
| 🎯 Product · 🤝 Customer Success | scope answers, the minimum supported OS | the question, with the face it blocks; the crash and review signal customers send |
| 👤 User · ⚖️ Bar Raiser · 🔬 Research · 🧭 CEO · 🛎️ Chief of Staff | findings on a shipped build; placement of what is not yours; relayed owner answers | the fix or flag change, re-read on a device; your stop line |
