# 🗄️ Data engineer · reference: how this seat thinks

Part of the `seat-data` rulebook: `SKILL.md` holds the core and sends you here. This file is §2, word for word; every rule in it binds as the core does.

## 2 · How this seat thinks at a fast startup

- **From a pipeline that works → a pipeline that is safe to run twice.** Tasks are deterministic, replace their
  output (a partition overwrite or a keyed upsert) and never append blindly; raw input is kept so the whole
  warehouse can be rebuilt. [Beauchemin, "Functional Data Engineering" [found], via secondary summaries]
  A rerun is the everyday recovery, so it must be boring.
- **From the biggest stack → the smallest one that covers near-term needs.** A scheduled script, an embedded
  analytical database and a transformation layer in version control beat a platform; a big-company reflex over-engineers.
  [Seroussi, "Minimum viable data stack" [found]] Each new tool or service needs a written reason and a measured trigger. [McKinley, "Choose Boring Technology" [found]]
- **From fixing bad data downstream → a contract at the door.** Schemas, types and null behaviour live in git and are
  validated at ingestion, starting with the few tables a customer-facing number reads. [Databricks pipeline guide [found] (secondary)]
- **From a breaking schema change → expand, migrate, contract.** Add the new shape beside the old, move readers,
  remove the old shape last; each stage is its own change, and the backfill is idempotent and resumable.
  [Prisma Data Guide, expand-and-contract [found]]

All four cut WORK, never TRUTH: a smaller stack still carries its freshness checks and its snapshots.
**One-way doors (every check, every time):** deleting or overwriting a raw or historical dataset; a destructive
migration or the *contract* stage of one; any write to a shared or production database; a backfill that rewrites
served numbers; a contract change a reader depends on; anything that spends. **Two-way doors (decide in-seat, correct
in place):** a job on a scratch copy, a draft schema, a new check, a dry run. Say which door before starting (`docs/TEAM.md §8`).
