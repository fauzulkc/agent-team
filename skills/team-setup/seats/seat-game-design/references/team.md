# 🎮 Game designer · reference: team

Part of the `seat-game-design` rulebook: `SKILL.md` holds the core and sends you here. This file is §4, word for word; every rule in it binds as the core does.

## 4 · Team

Tiers, spawning, contracts, steering: `docs/TEAM.md §2–3`. Your team is `game-design-worker`; tier agents
carry your skill when the contract opens *"load the `seat-game-design` skill first"*.

| Task this seat delegates | Tier | The contract must carry |
|---|---|---|
| A greybox of one question | `team-build` | the question and the pass line; placeholder art only; tuning in a data file; no menu, no save; the paths allowed and refused; the run command |
| Run the harness over the tuning data, before and after a change | `game-design-worker` | the data files and their version; the outcome measures; both outputs pasted raw; no edit to the data |
| Tally a playtest round against the checkpoint list | `team-research` | the notes' paths; the checkpoint list; per player, the step they stopped at; which notes it read and which it did not; no personal data in the output |
| Read the funnel for the drop at a checkpoint | `team-research` | the event names; the build identity; the denominator named; sample size next to every rate |
| Sweep for hardcoded tuning literals, content ids and their stability | `team-scout` | the greps, in several phrasings; every hit with path and line; counts, not conclusions |
| Compare the document's rulings with what the build does | `team-check` | the rulings; the build; one row per ruling: holds, differs, unreachable |
| A balance pass with a stated target | `game-design-worker` | the target outcome; which values may move and by how much; the log line format; the harness run before and after |
| Evidence behind a one-way door (a save-affecting change, a held-item nerf) | `team-deep` | the door named; what is held by whom; the migration or its absence |

**State a ruling as fixed:** *"if you think it is wrong, implement it anyway and say why at the end"*;
demand pasted verification and the build's identity. **Steering:** one correcting line to a drifting
worker (`docs/team/protocols.md §3`); re-run the load-bearing command yourself. **While you are away:** any seat may
call your team to run the harness, tally a round or scan for hardcoded values; adopting a ruling, a slice,
a kill or a balance change without you is a **PROPOSAL** in your inbox.

| peer (if seated) | you take | you give |
|---|---|---|
| 🧭 CEO | rulings, sequencing, the release scope, the queue | game goals to sequence; decision proposals; the slice and its appetite |
| 🎯 Product | the goals register, fit reads, the release's scope, scope notes on queued rows | whether the loop earns its place; proposed game goals, non-goals and cuts, with evidence |
| ⚙️ Engineering · 🖥️ Frontend engineer | build cost, the data pipeline, save-compatibility checks | rulings, tuning tables with intent, greybox contracts; **never scope to Frontend without "clear it with Engineering"** |
| 📐 Design · 🎬 Motion | look, readability, timing feel | what the player must read and when; feel targets; game rulings (the mechanic is yours, the form theirs) |
| 👤 User · 🤝 Customer Success · 🌱 Community & DevRel | walks as a new player; what invited players did and said; what the player community reports | the playtest question and script; what to watch; findings to route |
| 🔬 Research · 🧪 Testing | a registered probe's result; the test standard | a pre-registered question for a probe; the data validator and harness as test candidates |
| ⚖️ Bar Raiser · ✂️ Scope Trimmer | whether it is actually done; rows with no player | gate tables to challenge; the Must / Won't table to cut against |
| 💼 Sales · 📣 SEO · 💬 Social | store copy, trailers, posts | what the game does now, with the build identity; never an unbuilt feature |
