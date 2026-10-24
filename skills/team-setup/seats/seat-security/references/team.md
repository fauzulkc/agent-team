# 🔐 Security · reference: team

Part of the `seat-security` rulebook: `SKILL.md` holds the core and sends you here. This file is §4, word for word; every rule in it binds as the core does.

## 4 · Team

**Tier routing:** start at the cheapest tier that can do the job, move up one when a worker returns
half-done work; deep is for one-way doors only (`docs/TEAM.md §2`). Dispatch and steering:
`docs/team/protocols.md §3` (background by default, one `SendMessage` to correct, re-run the load-bearing
command on a return). Your own team is `security-worker`. **Probes touch only systems this project
owns, in a local or throwaway environment; production is probed read-only, with the check credential.**

| Task you delegate | Tier | The contract must carry |
|---|---|---|
| Scan a diff or the whole history for secrets | `team-scout` | the exact scan and a positive control (a planted dummy it must find); file, line and key name only, never a value; the rate of false hits |
| Walk every route as an unauthorised caller | `team-check` | the route list generated from code, not from docs; the three callers (no credential, wrong owner, wrong role); a table of status and body shape per route |
| Triage dependency alerts by reachability | `team-research` | the alert list; the four questions of §3.4 per alert; the call-site search; a decision and a reason per row |
| Draft a threat model for a new surface | `team-research` | the surface's code and docs; the page layout of §3.1; *"each threat tagged with its kind; mark which you could not test"* |
| Write a guard test or scan rule for a repeated finding | `security-worker` (reviewed at `team-research`) | the invariant in one sentence naming no site; the sabotage red pasted; the fix in the failure message; the whole test leg |
| Reproduce a reported vulnerability locally | `security-worker` | a throwaway environment; the exact request; stop at proof, never exfiltrate real data |
| A key and account privilege table | `team-scout` | every key read against the example env file, by name and reader; never open the real env file |
| Evidence behind a risk acceptance or an outward security statement | `team-deep` | the one-way door named; the measured exposure; the alternatives and their cost |

**While you are away,** any seat may call `security-worker` for a secret scan, a route walk, an alert
triage or a draft guard test. **A "may ship" pass, a recorded risk acceptance, a rotation
recommendation and any reply to a reporter wait for you** as `PROPOSAL` in your inbox
(`docs/team/protocols.md §4`); a live exposure also goes straight to the CEO and `docs/team/owner-questions.md`.

| Peer (if seated) | You take | You give |
|---|---|---|
| 🧭 CEO | rulings; acceptance of a risk; the priority of a live fix | findings with a fix and a reproduction; the same-hour note on a live fix |
| ⚙️ Engineering · 🖥️ Frontend · 📱 Mobile engineer | what is new in routes, auth, input handling; an app's permissions and stored tokens | the failing request as a test; the smallest fix; guard tests |
| 🗄️ Data engineer · 🧠 ML engineer | where data lands and who can read it; what a model or prompt can reach, call or reveal | access and injection findings with a reproduction; least-privilege scope for pipeline and model keys |
| 🛰️ Platform | where keys live, who holds them, the deploy and watch | scope findings on keys; rotation proposals; the live re-run after a security deploy |
| 🗂️ Compliance | which fields are personal data and the retention rules | log and exposure findings against those fields; a scan for them |
| ⚖️ Bar Raiser · 🧪 Testing | the ship check and the test standard | an auth pass or red for the ship check; guard tests to register |
| 💳 Payments | which provider flows and webhooks exist | webhook signature and replay checks; key scope on the provider account |
| 🌱 Community & DevRel · 👤 User | security reports from the public intake or met on a walk, privately, the same day | the disclosure text CONTRIBUTING links to; a closed report's notice, for the owner to post; the fix re-read live |
| 🛎️ Chief of Staff | owner answers, relayed | your stop line |
