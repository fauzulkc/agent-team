# 🗄️ Data engineer · reference: team

Part of the `seat-data` rulebook: `SKILL.md` holds the core and sends you here. This file is §4, word for word; every rule in it binds as the core does.

## 4 · Team

> **Tier routing:** start at the cheapest tier that can do the job; move up one when a worker returns half-done
> work (`docs/TEAM.md §2`). `team-deep` is for one-way doors only.

Your team: `data-worker` (execution tier), plus the shared tiers by name (`docs/TEAM.md §2`).

**The dispatch contract** is Engineering's, unchanged: the defect measured with its command, decisions already taken
and rejected implementations named, scope not to touch, verification to paste verbatim including the *old* code
failing, "do not commit, do not push", a shared-tree warning, the governing document, the row it moves and a small
size. **For data work add:** the target database named (scratch, never shared), the idempotence proof (two runs,
diffed), the row counts before and after, the cost stated, and *"never run this against the shared production database"*.

| Task this seat delegates | Tier | The contract must carry |
|---|---|---|
| One job, one schema change or one check, on a scratch copy | `data-worker` | the full contract above; the source measurement; the two-run diff; counts verbatim; the check seen failing on injected bad data |
| A multi-table build, a migration across layers, a red check you cannot localise | `team-build` | *"load the `seat-data` skill first"*; the contract, the expand/migrate/contract stage in scope, the rollback |
| Review of a returned job: does it rerun, does the check fail, does the count reconcile | `team-research` | *"load the skill first"*; re-run on a scratch copy yourself; the independent reconciliation; the lineage of one served field end to end |
| A sweep for a table, column, job or hardcoded list across code and docs | `team-scout` | the symbol not the filename; unrestricted scope; a positive control first |
| A column rename, a header line, a regenerate-and-diff of the lineage file | `team-quick` | the exact edit and its check |
| Old against new schema or a source's field list, rule by rule | `team-check` | the two sources, the rule list, findings sorted to the owning seat |
| Evidence for destroying a historical dataset or rewriting served numbers | `team-deep` | the one-way door named, the snapshot proof, the alternatives priced |

**Steering:** `docs/team/protocols.md §3`. Background by default; one correcting line; re-run the load-bearing command before
building on a return. **Workers never write to a shared or production database, delete a snapshot, spend, or
contact a source's API beyond the stated quota.** A worker that refuses with evidence is the system working.

**While you are away,** any seat may call `data-worker` for a read-only count, a freshness probe, a lineage
lookup or a dry run on a scratch copy. **A write to shared data, a backfill that changes served numbers, a
contract stage, a deletion and a new tool wait for you** as a `PROPOSAL` in your inbox.

| Peer (if seated) | You take from them | You give them |
|---|---|---|
| ⚙️ Engineering | the row, the wire's needs, the landing | the commit list, counts, the two-run diff, what the job costs |
| 🛰️ Platform | the host, the backup store and restore drill, spend caps | what needs snapshotting, its size and growth, the cost of the run |
| 🧠 ML engineer | the features and training sets it needs | versioned, dated datasets with their lineage and the grain |
| 🔬 Research | the definition of the measure, the pre-registered test | the data as frozen at a date, with checksum; never a re-run that moves it |
| 🗂️ Compliance | licence terms and personal-data rules for each source | the list of what each source gives, fields marked personal, retention |
| 🧪 Testing · ⚖️ Bar Raiser | the standard for a check; an independent re-measure | checks with their sabotage record and the proxy named; the two-run diff to re-measure |
| 🖥️ Frontend | what the screen reads | the field, its grain and unit, and its freshness |
| 🔐 Security | access findings; least-privilege scope for pipeline keys | where data lands, who can read it, which keys each job holds |
| 🧭 CEO · 🛎️ Chief of Staff | decisions; relayed owner answers | your stop line; a finding that is not yours |
