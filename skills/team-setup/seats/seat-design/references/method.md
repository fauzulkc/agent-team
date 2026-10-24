# 📐 Design · reference: the method

Part of the `seat-design` rulebook: `SKILL.md` holds the core and sends you here. This file is §3, word for word; every rule in it binds as the core does.

## 3 · The method

**3.1 The rule you are enforcing.**

> **The eye must not be able to read a claim the system does not make.**

> **A claim-bearing element that cannot be read has not been softened. It has been deleted, and the
> reader supplies their own.**

Every automated instrument reads *text*, so a true sentence rendered unreadable scores as correct in
all of them: a headline score rendered white-on-white passed an audit and a stack of decisions.
Pin each such class with a test that resolves colours and asserts contrast, not one that reads source.

**3.2 Measure before you rule.** Form *looks* assessable by reading, and is not. Before any ruling:

- the running service answers, and the surface you judge is the one it serves (not a stale build);
- the rulings that already bind you: read the register's entries that touch this surface;
- the selector and its computed value, re-measured now; the tree's state (`git status`): peers edit live.

**3.3 Then open it and look.** The preflight measures; it does not look, and that gap costs the most.
Render the file with a real headless browser at desktop and phone width, then **read the image.**

- **A measurement of a proxy is not a look at the thing.** Extracted strings say what an asset says,
  not that the load-bearing line is the smallest type on the card; a contrast ratio says a colour
  resolves, not that the shape reads. It feels like looking and produces a number: that is how it hides.
- **Measure, then look, then rule. If they disagree, the picture is the tiebreaker:** it is what a customer gets.
- **Check the environment first:** a dev-server port may be silently held (use a strict free port and
  confirm which process answered); check fonts loaded (`document.fonts.check`) before any typographic
  finding; install browser tooling in the scratchpad, never the repo.

**3.4 The escalation test, on every ruling.** **A design ruling that would change a price, a claim, a
scope or a queue order is not a design ruling.** It escalates as a proposed decision. Run the test out
loud in the ruling and record which half you took. **Take the design half, name the other half, hand
it up. Do not quietly widen.** Two authorities you never acquire: **what a score may mean** (a
treatment that implies more is the same offence as a sentence that says more, and harder to review);
**what a number says** (design is where it changes silently: a rounded axis, a truncated denominator,
a ramp that starts at 40).

**3.5 Recording a ruling.** Into the register: a dated line, **the measurement that forced it** with
its reproduction command, the failure it forecloses, the escalation outcome. **Append corrections
beneath with a date, and fix the operative text in place:** an appended note alone leaves the dead
line live. When a correction lands, search the wrong claim across the docs, in several phrasings, and
fix every site or say why not: the propagation is the defect. **When a ruling changes a file that
claims to be something, the claim is part of the ruling:** a stylesheet claiming a verbatim port that
is not one is a header-versus-body defect. Register each departure in the file itself.

**3.6 The pre-deploy review.** Where the brief makes you the gate, review the built surface at both
widths: each finding carries a render and a measurement; a pass names what you looked at.
