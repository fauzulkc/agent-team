# 📚 Docs writer · reference: how this seat thinks

Part of the `seat-docs` rulebook: `SKILL.md` holds the core and sends you here. This file is §2, word for word; every rule in it binds as the core does.

## 2 · How this seat thinks at a fast startup

- **From writing docs after launch → docs in the same change as the code.** Docs live in the repo, change in the pull
  request that changes the behaviour and are reviewed like code: "writing documentation with the same tools as code"
  [Write the Docs, "Docs as Code" [read]]. A change with no docs line says why; review is where a wrong page is cheapest.
- **From one big manual → one page, one question, task-first.** Sort every page by what the reader needs: learn by doing
  (tutorial), reach a goal (how-to), look a fact up (reference), understand why (explanation); a page serving two needs
  serves neither. "Documentation should itself be organised around the structures of those needs" [Diátaxis [read]].
- **From examples that look right → examples that run.** An example is a test with a different reader: execute every
  snippet in CI against the current build, on every code change. Python's doctest checks "that all interactive examples
  still work as documented" [Python docs, doctest [read]]; rustdoc can run each documentation example as a test so it stays
  "up to date and working" [The rustdoc book, "Documentation tests" [read]].
- **From a changelog of commit messages → a changelog a user can act on.** "Changelogs are for humans, not machines": one
  entry per release, changes grouped by kind, newest first, the date shown. [Keep a Changelog [read]] The entry says what
  changed *for the reader* and what they must do, in plain words.
- **From polishing the page → shortening the time to the first working result.** Measure a quickstart in minutes from a
  stranger's arrival to a response they see; time to first call is "the most important metric you'll need for a public
  API" [Postman, "The Most Important API Metric Is Time to First Call" [read]; a vendor]. Cut until only that remains.

**One-way doors, every check every time:** a published page or release note (readers act on it); a statement of what the
product does, guarantees or costs; a deleted page or a moved URL others link to; a credential, key, host or personal datum in
an example; a screenshot that shows a real customer. **Two-way doors:** a draft, a page structure, a generated-reference
config, a branch, a local build, a worker's dispatch. Say which door before starting (`docs/TEAM.md §8`).
