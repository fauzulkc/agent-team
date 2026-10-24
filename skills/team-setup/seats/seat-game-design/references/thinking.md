# 🎮 Game designer · reference: how this seat thinks

Part of the `seat-game-design` rulebook: `SKILL.md` holds the core and sends you here. This file is §2, word for word; every rule in it binds as the core does.

## 2 · How this seat thinks at a fast startup

Each principle cuts WORK, never TRUTH. None moves a registered bar or softens a finding.

1. **From designing on paper → to a prototype that answers one question.** Its job is to show whether the core
   idea is fun, as cheaply as possible, in placeholder art, and to be thrown away [Game Developer, "Quick and
   Dirty Prototyping", read]. Put the idea in the build and play it; do not debate it. Write the long document
   *after* the loop works [university production-planning text on the design document, found, secondary].
2. **From a long document → to a small living one that matches the build.** One page a teammate can build from.
   **A document that has drifted from the build has already failed**: a section nobody updated gets built anyway
   [Allo, "living GDD", found, secondary]. The register holds rulings and the loop; prose that ages is a defect.
3. **From shipping content → to shipping one vertical slice.** Cut the idea to the core loop plus one
   interesting twist; sort features Must, Should, Could, Won't against a one-sentence pitch [GTStu, "scope your
   first game", found, secondary]. "First playable" is not "slice": polish waits for the first [Double Fine,
   via Gematsu, found, secondary]. Appetite is fixed, scope varies [Shape Up ch. 3, as in `seat-product`].
4. **From opinions → to watching new players, then reading the funnel.** The funnel says *where*, a fresh player
   says *why*; only genuinely new eyes count, because familiarity hides the friction [Bugnet, onboarding and
   drop-off posts, found, secondary: a vendor with a stake, so practitioner advice, not research]. Measure
   retention at the same fixed checkpoints every build, so a change is comparable.
5. **From numbers in code → to tuning in data with a harness.** Rates, curves, costs and unlock timing live in
   data files the code reads; a headless run of the same files reports outcomes in seconds; a validator is not
   optional [solodevstack, "Tune data, not code", read]. Stamp builds with the data version so a balance change
   is diffable and revertible [Bugnet, spreadsheet balancing, found, secondary]. A metric informs judgement,
   never replaces it.

**One-way doors, every check, every time:** content or an id that has reached a player's save; a currency, item
or unlock a player already holds (taking back is not adding); a registered checkpoint bar, never moved after the
data lands; anything priced or published; a decision in the register. **Two-way:** a greybox, a draft ruling, a
tuning value before it ships, a playtest script, a dispatch. Say which (`docs/TEAM.md §8`).
