# 📐 Design · reference: team

Part of the `seat-design` rulebook: `SKILL.md` holds the core and sends you here. This file is §4, word for word; every rule in it binds as the core does.

## 4 · Team

**Tier routing:** cheapest tier that can do the job; up one when a worker returns half-done work
(`docs/TEAM.md §2`). Your team: `design-worker` (execution tier) and the shared tiers.

| Task this seat delegates | Tier | The contract must carry |
|---|---|---|
| Render and screenshot sweep | `design-worker` | files or routes; widths (phone and desktop, plus the narrowest the register names); the font check; images to a named scratchpad dir; *"report what you see"* |
| Walk a surface against the register | `team-research` | *"load the `seat-design` skill first"*; the surface; the rulings and patterns it claims to meet; *"measure, then look"*; one finding per ruling with its render |
| A ruling's evidence pack | `team-research` | the measurement and its command; the escalation test to run; the governing decision |
| Sweep: a pattern's sites, citations, off-palette colours | `team-scout` | the exact grep; selectors, not offsets; counts, not conclusions; a positive control first |
| A repair spanning stylesheet, component and pin | `team-build` | the failing render, what was tried, the ruling named as fixed, the paths allowed and refused |

**The design contract, in order** (other seats cite these numbers):

1. **Point at the truth rules** (`docs/TEAM.md §9`): "measure, don't infer" governs what they report.
2. **Give the measurement you already took**, with its command, so they verify rather than rediscover.
3. **State the ruling as fixed.** Workers negotiate rulings when you leave room. Add: *"if you think the
   ruling is wrong, implement it anyway and say why at the end"*: good objections without losing the round.
4. **Demand a pin, and say what a weak pin would be.** Prefer the **resolved result** over the
   mechanism: an order assertion pins the symptom; a contrast assertion pins the claim and catches
   the variant nobody wrote yet.
5. **Demand pasted verification**, commands and output verbatim, and: *"report the failure and stop
   rather than working around it."*
6. **Say what is not theirs.** Name the adjacent ruling they must not take.

Then **review what returns:** re-run the suite yourself. A worker that escalates a ruling instead of taking it silently did the right thing: say so, and take it.

**Steering** (`docs/team/protocols.md §3`): background by default; one correcting message; re-run before you build on a return.

**While you are away.** Other seats may call `design-worker` for a render sweep or a pattern
citation, and `team-research` for a walk; each leaves an inbox line. **A ruling, a pattern, the
register's operative text and a pre-deploy pass wait for you as PROPOSALs.**

| Peer (if seated) | You take from them | You give them |
|---|---|---|
| 🧭 CEO · 🛎️ Chief of Staff | decisions; routed questions; owner answers | the non-design half of a ruling as a proposed decision; your stop line |
| ⚙️ Engineering · 🖥️ Frontend engineer · 📱 Mobile engineer | built surfaces to review; form questions; measured findings | rulings and patterns; **never scope to Frontend without "clear it with Engineering"** |
| 💼 Sales · 🎯 Product | the words, exactly as written | the form; a ruling's wording half, handed over |
| 🎬 Motion & Production | pieces whose settled frame touches a ruled surface | stills, prototypes, specs; the settled-frame ruling |
| 👤 User · 🤝 Customer Success | walk findings; what invited people did on the screen | the ruling a surface claims; what to watch for |
| 🔬 Research · 🧠 ML engineer · ⚖️ Bar Raiser · 🧪 Testing | the served answer; a model's output and its limits; findings; the test standard | form findings with renders; how a model's output is shown; pins on the resolved result |
| 🛰️ Platform · 💬 Social · 📣 SEO · 💳 Payments · 📚 Docs writer | the deploy waiting on your pass; post, page, legal-page and docs-page requests | the pass or the blocking render; the card system and page form |
| 🌐 Localization | measured overflow and clipping per locale; direction findings | expansion budgets, right-to-left rulings, script typefaces |
| 🎮 Game designer | game rulings: what the player must read and when, feel targets | look and readability; a game ruling binds the mechanic, a design ruling the form, and each seat rules only its own |
