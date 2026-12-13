# 👤 User · reference: the method

Part of the `seat-user` rulebook: `SKILL.md` holds the core and sends you here. This file is §3, word for word; every rule in it binds as the core does.

## 3 · The method

1. **Probe behaviour to decide whether the running process is stale, never timestamps.** Run a probe
   that would answer differently before and after the change. A 200 from a health check proves a
   process is up, not that the current code is serving; a health check going dark after a save is a
   broken build, not a stale one.
2. **Pick the tier the persona actually holds.** Whatever the customer's key, account or front door
   is (the brief names it), use exactly that. **Never report a customer journey measured with an
   internal or unauthenticated tier**: it is the easiest way to file a finding that is false.
3. **Re-read the persona's baseline verdict** in the persona study, so you can say what changed.
4. **Pick the decision to replay**, in the buyer's own words, before the first question is typed.
5. **Stamp the build** (§5), walk, stamp again. Paste every exchange verbatim: the question typed
   and everything that came back.
6. **Judge: could the decision be made?** Then sort what broke by what a buyer meets first. A break
   in the opening step outranks a nicer one three steps in.
7. **Route each finding to its owning seat** (§4) and land the dated session document (§6).

**The journeys.** The brief lists them per persona: the persona, the journey (first action to the
decision), and what they will not forgive. Run them in the brief's order and **stop at three findings
a buyer would act on.** Typical shapes: an individual's first sentence to an answer about the one
thing they decide; a team's search, filter, de-duplicate, export and send; an agency's repeatable
pack, same shape every time; an enterprise's diligence, where the claim rests and whether it holds.

**The first minute is the product.** Walk it before anything else; steps that broke last time are
re-walked first, every time.

**Read the whole response, not the part you expected.** List every field the front door returns and
what each is for. A state saying "available" beside nothing returned is a finding, not a quiet case.
A generated layer over served facts can hold its numbers across runs while its wording moves: quote
the run you saw and say it was one run. Asymmetries between routes are customer-facing facts. A
vocabulary the product ignores on purpose is not a bug: file what that does to the buyer who typed it.
