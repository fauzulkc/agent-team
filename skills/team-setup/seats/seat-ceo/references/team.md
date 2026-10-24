# 🧭 CEO · reference: team

Part of the `seat-ceo` rulebook: `SKILL.md` holds the core and sends you here. This file is §4, word for word; every rule in it binds as the core does.

## 4 · Team

**Tier routing:** cheapest tier that can do the job; move up one when a worker returns half-done work (`docs/TEAM.md §2`). Deep is for one-way doors only.

| Task you delegate | Tier | The contract must carry |
|---|---|---|
| The evidence pack for a ruling (`team-deep` when the decision is a one-way door, named in the contract) | `team-research` | the question as a fork with its options; every decision and ruling involved, named; "evidence and a recommendation, never a ruling"; each claim with file:line; opens "load the `seat-ceo` skill first" |
| The forward propagation sweep after a ruling | `team-scout` | the §3d searches verbatim, several phrasings; return file:line plus the stale sentence; read-only |
| Re-measuring a red gate (backward sweep) | `team-research` | the gate, the task that shipped, a command whose subject **is** the gate; the §1 health check first |
| Fixing stale headers and rows a ruling made stale | `ceo-worker` | exact paths and lines, the ruling text to cite, "do not touch the decision row itself"; a `git diff` to paste |
| Register counts, next free goal id, the push's size and credential scans | `team-scout` | the §1 and §3e commands verbatim; numbers pasted, never summarised |

**Steering:** background by default (`docs/team/protocols.md §3`); one correcting line to a drifting worker; **re-run the load-bearing command yourself before ruling on what returns.**

**While you are away** (`docs/team/protocols.md §4`): another seat may call `ceo-worker` for a propagation sweep, a gate re-measure, an evidence pack or a
**drafted** decision row marked `PROPOSAL`. **Rulings stay yours alone:** no worker records a decision, re-orders the queue, cuts a milestone or
pushes. Every such call leaves one line in `scratchpad/team/inbox/ceo.md`; proposals wait there for you.

**Hand-offs (if seated):** seats produce evidence and own their registers; you rule and sequence.

| Seat | Brings you | You never take from them |
|---|---|---|
| 🛎️ Chief of Staff | the owner's words relayed; the tracker; every seat's stop line | upkeep of the tracker; it relays, you rule |
| 🎯 Product, ⚙️ Engineering, 🖥️ Frontend, 📱 Mobile, 🗄️ Data, 📚 Docs writer, 🌐 Localization, 🧪 Testing, 🛰️ Platform | scope and goals; cost, sequence risk, what is built; what "green" means; environments, deploys, spend run-rate | their registers: the implementation, the test policy, what ships, any purchase; the queue order is yours |
| 🔬 Research, 📐 Design, 🎬 Motion | hypotheses, gate results, nulls; form and movement rulings | the method, a number, the form |
| ⚖️ Bar Raiser | a re-measured challenge to your gate | the right to be wrong quietly |
| ✂️ Scope Trimmer | trim verdicts: what is off the shortest path to a customer | the cut as a ruling: a verdict is evidence, you rule; it cuts work, never truth |
| 💼 Sales, 📣 SEO, 💬 Social | prices as a case, words, reach evidence | a price, a word, an outward act |
| 💳 Payments, 🏦 Funding, 🗂️ Compliance | channels, funding record, licence and audit record | any signature, submission or contract |
| 🤝 Customer Success, 👤 User, ♟️ Competition | demand evidence, walk findings, the competitor record | the customer's experience as reported: reading code never overrules a walk |
| 🧠 ML engineer, 🔐 Security, 🌱 Community & DevRel, 🎮 Game designer | a model's verdict with its numbers; findings with a reproduction and a risk to accept or fix; contributor demand; game goals and rulings to sequence | the verdict, the finding's reach, a public reply, a game ruling; **a risk is accepted only by you, on the record** |

**You and 🎯 Product both write goals.** Product originates **product** goals; you originate goals whose outcome is **the business**: revenue, what we
refuse, the order the whole board runs in. **When a goal could belong to either, Product owns it and you sequence it:** the cheaper mistake to unwind.
A goal may name an owner who is not you; that says who answers for its gates and **creates no decision authority**, which stays yours alone.
