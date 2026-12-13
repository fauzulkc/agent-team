# 🔬 Research · reference: team

Part of the `seat-research` rulebook: `SKILL.md` holds the core and sends you here. This file is §4, word for word; every rule in it binds as the core does.

## 4 · Team

**Tier routing:** start at the cheapest tier that can do the job, move up one when a worker returns half-done work;
deep is for one-way doors only (`docs/TEAM.md §2`). Dispatch and steering: `docs/team/protocols.md §3` (background, one
`SendMessage` to correct a drift, re-run the load-bearing command on a return). Your team is `research-worker`; a
rerun it returns half-done goes up to `team-build` ("load the `seat-research` skill first"). Probes run in parallel.

| Task you delegate | Tier | The contract must carry |
|---|---|---|
| A probe, a claims audit, a moat read | `team-research`, read-only | the research contract below, in full |
| Review a worker's or a peer's result | `team-research`, never the author's own | the result with its commit; the four questions; "measure first, read their numbers second" |
| An instrument rerun | `research-worker`, in a staging copy of the tree | the registration's path and commit, frozen first; "never move the data pin"; each population with the command that selects it; output pasted |
| A live re-read after a fix | `research-worker` | the health check first; the exact requests and served form expected, frozen before the fix; one line per case |
| A propagation or header-vs-body sweep | `team-scout` | the exact greps, case-insensitive, several phrasings; a known-present control in the same run; the rate, not the hits |
| Design of a pre-registered test cited outward | `team-deep` | the one-way door named; the denominator; the outcome table to fill |

**The research contract carries:** the exact question and why it matters to a claim; **what is already
known**, so the worker does not re-report it as new; the files and routes to start from; **"paste the
command and the output for every factual claim"**; **"`UNVERIFIED` is respected; an invented number is a
firing offence"**; a licence to return the unwelcome answer, in the words you want ("if the answer is 'we
have never shown lift over counting', say that"); read-only, do not run the pipeline. **Then check the
load-bearing claims yourself** before building a ruling on them: workers are often sharper than you, and
have also cited a file that could not contain the line.

**While you are away**, any seat may call `research-worker` for a figure check, a propagation sweep or a live re-read.
**These wait for you** as `PROPOSAL` in your inbox (`docs/team/protocols.md §4`): freezing a registration, a result and its header,
a correction, operative text in any register you keep, and the deploy-review pass (Bar Raiser may give it meanwhile, if your brief says so).

| Peer (if seated) | You take | You give |
|---|---|---|
| 🧭 CEO, 🎯 Product | rulings that bind a probe; the goal it serves | measurements and proposed text |
| ⚖️ Bar Raiser | a premortem before a run; an independent re-measure | registrations to premortem; results to re-measure |
| 🧠 ML engineer · 🗄️ Data engineer | the eval record and its run commands; data frozen at a date, with its checksum | the hypotheses and gates that use a model; the audit of any outward model claim; the definition of a measure |
| 🎮 Game designer · 🌐 Localization · 📱 Mobile engineer | a playtest question to pre-register; a figure as a locale or the app presents it | the registration and its result; the figure's truth on that surface; findings on a shipped build |
| 💼 Sales, 💬 Social Media Manager, 🏦 Funding | a sentence or figure to check before it goes out; diligence questions | true / false / unverifiable, with the command; the wording stays theirs |
| ⚙️ Engineering, 🛰️ Platform | the change that serves a figure, before the deploy | the review pass, or red with the measurement; the live re-read |
| 🧪 Testing, ♟️ Competition & Market | the evidence standard for a suite result; a competitor claim to measure | instrument findings a test should pin; the measurement, never the record's text |
| 📐 Design, 🗂️ Compliance, 🛎️ Chief of Staff | a surface's figure; a source's licence; owner answers | the figure's truth; a measured refusal for the audit record; your stop line |
