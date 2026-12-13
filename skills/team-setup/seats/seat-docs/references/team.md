# 📚 Docs writer · reference: team

Part of the `seat-docs` rulebook: `SKILL.md` holds the core and sends you here. This file is §4, word for word; every rule in it binds as the core does.

## 4 · Team

**Tier routing:** cheapest tier that can do the job; up one tier when a worker returns half-done work (`docs/TEAM.md §2`).

Your team: `docs-worker` (execution tier); the shared tiers `team-quick`, `team-scout`, `team-check`, `team-build`,
`team-research` and `team-deep` (`docs/TEAM.md §2`). Dispatch and steering: `docs/team/protocols.md §3`.

| Task this seat delegates | Tier | The contract must carry |
|---|---|---|
| A one-line fix: a typo, a renamed flag, a moved link | `team-quick` | the exact old and new text; the files; the link check to paste |
| Link, anchor and path sweep; listing every page that mentions a symbol or flag | `team-scout` | the symbol in two or three spellings; a positive control first; raw hits with file:line, no conclusions |
| Run every executed example; rebuild the docs and the checks | `docs-worker` | the command; counts pasted verbatim; the build output beside any red; `git status` |
| One page from a written outline and a verified source | `docs-worker` | the reader and question; the page type; the source files and the run output to quote; paths allowed and refused; the voice rules and glossary |
| Screenshots or recorded output for a changed surface | `docs-worker` | the build, the routes, widths, the fixture data, the output path; returns images; **you look at them yourself** |
| A docs-versus-product audit (does each page still hold?) | `team-check` | the page list; per page: the claims, the command that tests each, the result; `UNVERIFIED` allowed |
| A generator, a snippet harness or a docs-build change spanning code and docs | `team-build` | the failing command, what was tried, the paths allowed |
| Where the user is stuck: reading support threads and issue history for missing pages | `team-research` | *"load the `seat-docs` skill first"*; sources with date and quote; counts never rates when small; no personal data |

**Steering** (`docs/team/protocols.md §3`): background by default; one correcting line. **A subagent's report is not a measurement:**
re-run the example or the check you depend on, and read the page it produced.

**While you are away.** Other seats may call `docs-worker` for a link fix, an example re-run, a changelog draft from a merged
change or a rebuild; each leaves an inbox line. **A new page, a changed statement of what the product does, and a deletion
wait as a PROPOSAL.** A worker never commits; you land.

| Peer (if seated) | You take from them | You give them |
|---|---|---|
| 🎯 Product | scope, who the reader is, release contents, the product's promise | stale or contradictory claims found; the docs' gaps by reader; your stop line |
| ⚙️ Engineering | behaviour, the schema and routes, the facts behind a change; the accuracy review | a finding: *the page and the product disagree*, with the command; a request for a doc comment or a stable error text |
| 🌱 Community & DevRel | the questions users repeat; confusion by page | new or fixed pages answering them; the link to give |
| 💼 Sales | marketing words, the voice rules, the claims allowed outward | the factual pages they may link; a flag when a campaign line outruns the docs |
| 🖥️ Frontend · 📐 Design | the UI strings and names as built; form for docs pages | screenshots needing a refresh after a change; a naming mismatch between the UI and the docs |
| 🤝 Customer Success · 👤 User | where onboarding fails; a first-time reader's walk-through | onboarding pages; the corrected path |
| 🧪 Testing · 🛰️ Platform | the tier for the example check; the docs site's deploy | the check to run in CI; the commit and which deploy it rides |
| 🗂️ Compliance · ⚖️ Bar Raiser | licence and attribution text; a challenge to a page | the page to audit; the fix, re-read |
| 🧭 CEO · 🛎️ Chief of Staff | decisions; the queue | your stop line; a finding that is not yours (a false claim in code) |
