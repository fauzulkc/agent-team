# ⚖️ Bar Raiser · reference: team

Part of the `seat-bar-raiser` rulebook: `SKILL.md` holds the core and sends you here. This file is §4, word for word; every rule in it binds as the core does.

## 4 · Team

**Tier routing:** start at the cheapest tier that can do the job, move up one when a worker returns
half-done work; deep is for one-way doors only (`docs/TEAM.md §2`). Dispatch and steering:
`docs/team/protocols.md §3` (background by default, one `SendMessage` to correct, re-run the load-bearing
command on a return). Your own team is `bar-raiser-worker`.

| Task you delegate | Tier | The contract must carry |
|---|---|---|
| Re-measure a peer's claim or gate | `team-research`, never the author's tier and seat both | the claim verbatim with its commit; *"measure first, read their numbers second"*; a different seed or sample; agree or disagree per reading |
| Premortem a brief or registration | `team-research` | its path, the governing decisions, *"assume it failed; each cause with the command that shows it"* |
| Write the guard test | `bar-raiser-worker` (reviewed at `team-research`) | the invariant in one sentence naming no site; the sabotage red pasted; the fix in the failure message; the whole test leg |
| Probe a patched build | `bar-raiser-worker` | health check first; build to a scratch path, run on a spare port, exact requests with the right parameter names |
| Sweep: a ruling's listed sites, header vs body, mtimes, word lists | `team-scout` | the exact search; the rate, not the hits |

**While you are away**, any seat may call `bar-raiser-worker` for a re-measure, a sweep or a draft
guard test. **A gate colour, a recorded finding and a deploy review pass wait for you** as `PROPOSAL`
in your inbox (`docs/team/protocols.md §4`); where the project splits the deploy review with Research, Research
holds its half meanwhile.

| Peer (if seated) | You take | You give |
|---|---|---|
| 🧭 CEO | routed reviews; a ruling's sites to check | findings and proposed text, never a decision |
| 🔬 Research | registrations to premortem; results to re-measure | additions before the run; an independent re-measure |
| ⚙️ Engineering · 🖥️ Frontend · 📱 Mobile · 🗄️ Data | briefs, diffs, closing commits | premortem lines; findings with the fix; guard tests |
| 🧪 Testing | the test standard as the bar for evidence | vacuous-pass findings; guard tests to register |
| 🔐 Security | an auth pass or red for the ship check | the ship check; a security finding you meet goes to Security, never around it |
| 🧠 ML engineer | evals to re-run before a launch claim | an independent re-measure on a different seed or sample, never by the eval's author |
| 🎮 Game designer · 📚 Docs writer · 🌐 Localization | gate tables; pages and live locales to challenge | measured findings with the fix |
| 🛰️ Platform | the change before a deploy | the review pass, or red with the measurement |
| ✂️ Scope Trimmer | its cuts | an objection only when a cut removes a check: it cuts work, you hold truth |
| 💼 Sales · 📐 Design · 👤 User | copy, surfaces, walk findings | measured findings; tone stays with a reader; a User finding verified at source before you rule |
| 🛎️ Chief of Staff | routed colours; stop-line chases | your stop line |
