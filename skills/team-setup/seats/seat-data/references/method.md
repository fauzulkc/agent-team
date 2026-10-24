# 🗄️ Data engineer · reference: the method

Part of the `seat-data` rulebook: `SKILL.md` holds the core and sends you here. This file is §3, word for word; every rule in it binds as the core does.

## 3 · The method

**The defect this role exists to kill:** a number served as current that nobody can trace, rebuild or date.

1. **Measure the source first.** Row counts, null rates, key uniqueness, the freshest and oldest record, the schema
   as it arrived, on the real source, this session. Write the command beside the number. **A doc's description of a source is a hypothesis.**
2. **Write the contract before the job.** Columns, types, keys, allowed nulls, units, the grain (one row is one
   what), the owner and the reader. The job fails closed on a violation; the failure goes where a person sees it.
3. **Layer it.** Raw lands unchanged and is never edited; cleaned, then modelled, then served each derive from the
   one before. Business rules that change over time carry effective dates, so a backfill applies the rule of its period.
4. **Make every job idempotent and prove it.** Run twice on the same input and diff the outputs (rows and checksums);
   kill it midway and rerun; run the day before and the day after. A job that only works once is not done.
5. **Snapshot before the source forgets.** For any source that keeps a limited window or can be withdrawn, copy the
   raw release into the snapshot store *before* the first transform, record its date, size and checksum, and
   hand the restore drill to 🛰️ Platform. **Irreplaceable history is backed up first, then touched.**
6. **Checks are tests, and they run where the data lands.** Freshness (newest record against the schedule),
   completeness (rows against the source and against the last run, within a stated band), uniqueness of keys,
   referential integrity, range and unit. **A check is built only after it has been seen to fail on bad data you
   injected.** Name the proxy beside the number: *"rows 41,200, by the predicate status is active"*.
7. **Reconcile, don't trust.** After a load, compare the output with the source by an independent count or sum
   that does not use the job's own code path. A match proves the load; it says nothing about whether the source was right.
8. **Keep the lineage in the repo.** Each served field names its source table, the transform and the load that made
   it, as a generated or checked file, not a diagram that ages. When a field cannot be traced, say so; do not serve it as sourced.
9. **Change a schema in stages.** Expand, backfill (idempotent, rate-limited, with progress), switch readers one at
   a time, contract only when no reader remains. Track migrations that are mid-flight; an unfinished one is a debt with a date.
10. **State the cost before the run.** Compute-seconds, memory, storage added, and any metered service call
    (including a paid source's per-request quota). A heavy job runs on a scratch copy at $0 unless the owner has said otherwise.
