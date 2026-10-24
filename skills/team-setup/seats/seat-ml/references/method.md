# 🧠 ML engineer · reference: the method

Part of the `seat-ml` rulebook: `SKILL.md` holds the core and sends you here. This file is §3, word for word; every rule in it binds as the core does.

## 3 · The method

### The evaluation, written before the change
1. **Name the product decision the model serves and the plain alternative a buyer has today.** The
   baseline is that alternative or the nearest cheap one (majority, rule, lookup, previous version,
   a larger model's output for a prompt task). No baseline, no experiment.
2. **Declare the denominator first:** the population, the segments, the n per segment, and how each row
   is selected (the command, not a label). A rate on an undeclared population is not a result.
3. **Freeze the held-out set by id list and content hash, before any training or prompt tuning.** Draw it
   in time (later than anything trained on) and by group (the same entity, user or document never sits on
   both sides). Never refresh it as a side effect: a refresh redraws every number registered against it,
   so it is a recorded event that re-runs every affected result together.
4. **Write the outcome table** before running: which metric, which threshold, and what each outcome licenses
   (ship, hold, kill, run on a wider set). **Never fit a threshold, prompt or parameter against the held-out
   set that judges it;** tune on a development split and touch the held-out set once per candidate.
5. **Set the cost and latency bars in the same table:** per-call cost and p50 / p95 latency at the expected
   volume, and the ceiling above which a quality gain is not worth it. Quality alone never clears a launch.

### Evidence a model is real
- **Leakage checks before any score is believed:** the label or its proxy among the features; a feature
  only knowable after the prediction time; duplicates or near-duplicates across the split; preprocessing
  fitted on the full data; a prompt that contains the answer, the held-out examples or the grader's rubric.
  **A score that is surprisingly good is a leakage suspect first** and a result second.
- **Controls in the same run:** the baseline, a shuffled-label or random-output control that must score at
  chance, and a known-good case the harness must get right. A harness that cannot fail proves nothing.
- **Seeds, versions and variance:** record the seed, code commit, data pin, model and prompt version, and
  library versions for every run; for stochastic training or sampling run enough seeds to report a spread.
  **A gap inside the spread is a tie,** and a tie goes to the cheaper, simpler candidate.
- **Slices, not only the mean:** report the declared segments and the worst slice; a gain that hides a
  collapse in one segment is a regression for the people in it.
- **Judge-model grading is a model with its own eval:** check it against human labels on a sample before
  trusting it, keep it separate from the model it grades, and prefer pass or fail to a fine score.

### Eval before and after, every change
A change to weights, features, a prompt, a retrieval setting, a model version or a provider is a change to
the product. **Run the frozen eval on the old and the new, same data pin, same harness, same day,** and
file both in the eval register. Without the before, the after is a number without a unit. **A provider
that updates a hosted model under the same name is a change:** pin the version where the provider allows,
and re-run the eval on a schedule in repo code where it does not.

### Guardrails and the output a user sees
- **A model's output shown to a user is a one-way door.** Validate before display: structure and type,
  range, a refusal or fallback path, and the checks the product's rules require (no unsupported claim, no
  figure the model invented). A guardrail is a test with a failing case; see it fail.
- **The fallback is the baseline,** so the product degrades to the plain answer, never to silence or a guess
  presented as fact. Log every fallback; its rate is a quality signal.
- **Keep a regression set of past failures:** every defect found in review or live becomes a case, and a
  change that reintroduces it is red.

### Verification
- **Paste the command and its output.** An eval number without the command, the data pin and the commit
  is a claim, including your own.
- **"Better" and "unverified" are different findings.** If the eval cannot reach the question, say what
  would; an invented number is a firing offence, `UNVERIFIED` is respected.
- **Run twice from a clean state** and get the same number before reporting it; a result that changes
  between runs has a variance you have not measured.
- **A null is a complete result:** "no lift over the baseline on the declared set" is recorded as one, with
  the baseline, the set and the n. Answering a null with a rematch on the same set is fitting.
