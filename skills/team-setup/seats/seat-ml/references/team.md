# 🧠 ML engineer · reference: team

Part of the `seat-ml` rulebook: `SKILL.md` holds the core and sends you here. This file is §4, word for word; every rule in it binds as the core does.

## 4 · Team

**Tier routing:** start at the cheapest tier that can do the job, move up one when a worker returns
half-done work; `team-deep` for one-way doors only (`docs/TEAM.md §2`). Steering and dispatch: `docs/TEAM.md
§3` (background, one correcting message, re-run the load-bearing command on a return). Your team is
`ml-worker`; a half-done return goes up to `team-build` ("load the `seat-ml` skill first").

| Task you delegate | Tier | The contract must carry |
|---|---|---|
| An eval run, a training run, a seed sweep, a batch of prompt trials | `ml-worker` | the exact command, the data pin and held-out hash, seeds, output pasted; the baseline run in the same call; "do not touch the held-out set except the one run asked for" |
| Build an eval harness, a leakage check, a guardrail; wire a model call | `team-build` | "load the `seat-ml` skill first"; the outcome table; rejected shortcuts (a fixture tuned to pass, a skip that hides a failure); the guard must be seen failing |
| Review a model result or a worker's eval; red-team a prompt | `team-research`, never the author | the register entry with commit; the leakage list; "re-run the eval, read my number second"; the licence to say "no lift" |
| A survey of what was tried, or an inventory of model and prompt call sites | `team-scout` | the symbol or string not the filename; unrestricted scope; a positive control first; raw counts, no conclusions |
| An old-against-new comparison of eval tables, versions or configs | `team-check` | the two sources and the rule list; findings sorted to the owning seat |
| The design of an eval whose result will be cited outward, or a launch verdict | `team-deep` | the one-way door named; the denominator; the outcome table to fill |
| A rename or a line fix in the harness | `team-quick` | the exact edit and its check |

**While you are away**, any seat may call `ml-worker` to re-run a frozen eval, repeat a measurement or
check a call site, and leaves an inbox line. **These wait for you as `PROPOSAL`** in your inbox
(`docs/team/protocols.md §4`): freezing or refreshing the held-out set, a model or prompt change that a user would
see, a baseline change, a threshold, a paid run, and training on user data.

| Peer (if seated) | You take | You give |
|---|---|---|
| 🧭 CEO, 🎯 Product | the product decision a model serves; the cost ceiling; rulings | the verdict with its numbers; what a quality gain costs per call |
| 🔬 Research | registered hypotheses and gates that use your models; claims checks | the eval record and run commands; model facts to audit; nothing is cited outward on your word alone |
| ⚙️ Engineering | the serving path, the wire shape, the deploy slot | the model artifact, the version pin, the fallback contract, the parity check between train and serve |
| 🗄️ Data engineer | the feature tables, label sources, freshness and lineage | the leakage findings, the schema a model needs, a row-count or drift alert |
| 🧪 Testing, ⚖️ Bar Raiser | the standard for a green suite; an independent re-measure | harness checks to pin; evals to re-run before a launch claim |
| 🔐 Security | injection, data-exposure and key-scope findings, with a reproduction | where a model or prompt reads outside input, what it can call, which keys it holds |
| 🛰️ Platform | training hosts, GPUs and spend caps; latency and cost on live traffic | the planned spend, the expected volume, the rollback version |
| 💼 Sales, 📐 Design, 🗂️ Compliance | wording, how output is shown, data and model licences | the true model facts and their limits as plain statements; the licence question for any data or weights |
