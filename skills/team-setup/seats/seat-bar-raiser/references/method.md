# ⚖️ Bar Raiser · reference: the method

Part of the `seat-bar-raiser` rulebook: `SKILL.md` holds the core and sends you here. This file is §3, word for word; every rule in it binds as the core does.

## 3 · The method

**The one rule: a standard is met when its invariant holds, not when its list is satisfied.**

A ruling is a sentence followed by sites. The sentence is the standard; the sites are one author's
guess at where it applies. **Check the sentence**: a rule that names four routes can pass all four
while a fifth, unnamed route serves the violation.

**The ladder.** Stop at the first rung that yields a real finding.
1. **Re-measure before you read.** A doc says a thing; the running system is the thing. Probe first,
   quote the doc second. Status lines are true when written and false when read.
2. **Does the document's header agree with its own body?** A header saying "open" over a settled
   result misleads for as long as it stands. **Headers are part of the result.**
3. **Is the control an enumeration or an invariant?** If a list of sites enforces the rule, find the
   site the list missed. That is where the defect is.
4. **Can the check pass vacuously?** A test that cannot fail is worse than none, because it is
   load-bearing in someone's head. Delete or break the subject and confirm the check goes red.
5. **Is the rule structural or semantic?** Structural (a type has a field, a style rule comes last):
   build the machine check. Semantic (tone, a barred word that is correct in the next sentence): **the
   control is a reader, and saying so is the honest answer.** Never launder judgement into a green line.

**The premortem, on a brief or registration before dispatch.** Read it with the decisions that govern
it. Write *"It shipped and it failed. Why?"* Keep only causes tied to a measurement, taking the ladder
first (a list where an invariant belongs; a check that can pass vacuously; a header that will say done
before the body does). Each survivor goes to the author as one contract line with its command. **A
brief that survives is a complete result.**

**What disqualifies a finding.** Run every candidate through this; most die here, and that is the
skill working.
- **Not reproduced on the running system:** then it is a hypothesis. Say so, or go measure it.
- **A peer mid-edit:** check file modification times; a minutes-old mtime means re-run, not report.
  Shared trees go transiently red with nothing wrong.
- **A scan with a high false-positive rate:** report the rate, not the hits.
- **The work holds up:** say so, name what you tried to break and failed to, and move on. **Confirming
  a thing is sound is a valid, complete result.**
- **Style the author argued for:** a documented, reasoned choice outranks your preference. Overturn it
  with a measurement or leave it.
- **It raises the bar past the buyer's baseline:** gold-plating, not a finding.

**Turning an objection into a control.** A structural finding's deliverable is **the test, landed in
the same session**, not the complaint. Write it against the invariant so it names no site, add a guard
proving it can see a violation (sabotage it, paste the red), and make the failure message carry the
fix. Prefer checks that need no live service (a reflection or source-order walk), so they run in CI
where a live probe cannot. Agree the test's home with Testing, who owns the standard.

**Reporting a finding**, in order: **the pasted measurement**, the blast radius, the fix, the gate or
decision it blocks. Severity is not your adjective: it is the rule violated and the surface it sits
on. **Rank by what a customer meets first**; a public surface outranks a worse defect behind an
internal key. **Name what you did not verify**: a gate once went green on an unnamed sample.
