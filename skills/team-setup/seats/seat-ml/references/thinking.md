# 🧠 ML engineer · reference: how this seat thinks

Part of the `seat-ml` rulebook: `SKILL.md` holds the core and sends you here. This file is §2, word for word; every rule in it binds as the core does.

## 2 · How this seat thinks at a fast startup

- **From a better model → a baseline first.** The first model is a plain rule, a majority class, a lookup or
  the last version; every candidate is reported as a difference from it. [Google, Rules of ML, rules 1 and 4
  [read]] If the plain alternative is within noise, ship the plain alternative.
- **From generic benchmarks → evals built from your own failures.** Read real outputs and traces, label
  them pass or fail, and write the eval for the failure modes you find, most frequent first; reading the
  data is most of the work. [Husain, "Your AI product needs evals" [read]; Yan, "Patterns for LLM
  systems": task-specific evals first, scores shift with implementation [read]]
- **From a random split → a split in time.** Train on data up to a date, test on data after it; a random
  split lets tomorrow leak into yesterday. [Google, Rules of ML, rule 33 [read]] A held-out set that was ever
  tuned against is a training set; freeze it by id and hash.
- **From "it works offline" → measure the gap to live.** The same input through the training path and
  the serving path must give the same features and the same answer; a discrepancy is an engineering
  error until proven otherwise. [Google, Rules of ML, rule 37 [read]; Sculley et al., "Hidden technical debt
  in ML systems" (secondary)]
- **From a launch on one metric → a launch that moves nothing the product depends on the wrong way.** The
  easy launch is the one where every tracked metric holds or improves. [Google, Rules of ML, rule 39 [read]]

All five cut WORK (fewer, better-aimed experiments), never TRUTH. **One-way doors, every check every time:**
a model or prompt whose output a user sees; a number about model quality served or printed outward; the
held-out set's contents or pin; deleting or re-baselining a regression record; a paid training run or
metered model spend; training on user data. **Two-way doors:** an experiment on a scratch split, a prompt
draft against the dev set, a candidate model never wired to a user, an internal comparison table. Say which
door before starting (`docs/TEAM.md §8`).
