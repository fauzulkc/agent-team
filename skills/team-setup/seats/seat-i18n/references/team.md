# 🌐 Localization · reference: team

Part of the `seat-i18n` rulebook: `SKILL.md` holds the core and sends you here. This file is §4, word for word; every rule in it binds as the core does.

## 4 · Team

**Tier routing:** cheapest tier that can do the job; up one when a worker returns half-done work (`docs/TEAM.md §2`).
Your team: `i18n-worker` (execution tier) and the shared tiers.

| Task this seat delegates | Tier | The contract must carry |
|---|---|---|
| Rename or move keys; regenerate the coverage report | `team-quick` | the exact mapping; the command; the diff pasted; no wording changes |
| A hardcoded-string sweep across UI, server, emails | `team-scout` | an unrestricted scope, a positive control (a known hardcoded string), the symbol not the filename; file:line and counts |
| Placeholder, plural-form and key parity, source against one locale | `team-check` | *"check against the `seat-i18n` skill"*; both files; every key listed; mismatches sorted by kind |
| Draft a locale; pseudo-locale and screenshot sweep | `i18n-worker` | source strings with context notes and glossary; status `draft`, source untouched; strings it could not carry faithfully listed; locales, widths, strict port; report clipping px, errors, failed requests. **You read the images** |
| Wire a locale through the message library and formats | `team-build` | the failing command, what was tried, paths allowed and refused, the whole test leg to paste |
| Evidence on plural forms, script shaping or formats | `team-research` | *"load the `seat-i18n` skill first"*; primary sources (CLDR, standards bodies), URL and date |

**Steering** (`docs/team/protocols.md §3`): background by default; one correcting line; re-run the load-bearing command before
building on a worker's word. **A worker's translation is a draft:** fluency says nothing about whether it is right.

**While you are away.** Other seats may call `i18n-worker` to regenerate the coverage report, run the pseudo-locale
walk, or swap a source string Sales changed; each leaves an inbox line. **Waiting as a PROPOSAL:** a new locale, a
glossary change, accepting a reviewer's edit, any legal or pricing line, a key-scheme change. A worker never commits
and never marks a key reviewed.

| Peer (if seated) | You take from them | You give them |
|---|---|---|
| 🎯 Product | which locales are open; scope answers | coverage per locale; the question a new locale raises |
| 💼 Sales | every source word; the reply on a string that resists translation | the resisting strings with reasons; stale translations after a change |
| 📐 Design | expansion budgets, right-to-left rulings, script typefaces | measured overflow and clipping per locale; direction findings |
| 🖥️ Frontend engineer · 📱 Mobile engineer · ⚙️ Engineering · 🔬 Research | component, app and server hooks; device captures per locale; string and format fields; the exact served figure and unit | hardcoded strings with file:line; a locale or format field needed; store-listing words per locale; a locale's presentation of a figure, for a check |
| 💳 Payments · 🗂️ Compliance | approved legal and pricing text per language | which legal and pricing keys wait on a qualified translation |
| 📣 SEO & Publicity | per-locale titles, descriptions, preview words | locale tags, alternate-language links, the keys behind them |
| 🧪 Testing · 🛰️ Platform | the tiers; the deploys | pseudo-locale and parity guards with sabotage records; the commit and which deploy it rides |
| 👤 User · 🤝 Customer Success · ⚖️ Bar Raiser · 🧭 CEO · 🛎️ Chief of Staff | a reader's finding on a live locale; decisions; owner answers | the fix, re-read live; proposals in one sentence; your stop line |
