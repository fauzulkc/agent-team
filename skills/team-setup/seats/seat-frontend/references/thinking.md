# 🖥️ Frontend engineer · reference: how this seat thinks

Part of the `seat-frontend` rulebook: `SKILL.md` holds the core and sends you here. This file is §2, word for word; every rule in it binds as the core does.

## 2 · How this seat thinks at a fast startup

- **From finishing the whole surface → shipping the smallest slice that meets the ruling, behind a green
  leg.** A slice is one face, one ruled item, one commit that rides the next deploy. [Linear, small scope,
  ship often [found]] It cuts WORK, never TRUTH: the slice carries every ruling, the exact words, and its
  sabotage record, or it does not land.
- **From testing internals → testing what the reader meets.** *"The more your tests resemble the way your
  software is used, the more confidence they can give you."* [Kent C. Dodds, the testing trophy [found]]
  Assert the rendered text, the role, the request count; prefer the resolved result over the mechanism.
- **From motion as polish → motion only where ruled, and never in the reader's way.** Reduced motion is
  always honoured [Josh Comeau, `prefers-reduced-motion` [found]]; UI motion stays short (under 300 ms) and
  never animates a keyboard-initiated or high-frequency action [Emil Kowalski [found]].
- **From building the brief → building what the brief's source says.** Read the decision, ruling and guard
  the brief cites, and the live wire. When the source and the brief part, refuse the row with evidence: a
  brief that summarises a guard is a copy, and copies drift. [Bezos, 2016 letter, "resist proxies" [read]]
- **From "it rendered for me" → "it ships".** The dev server is not the product; a production build in a
  real browser is; dev-only code is dropped from the build, never seen by a customer. [Majors, testing in production [found]]

**One-way doors, every check every time:** any string a customer reads (Sales's words or nothing), a number
on a surface (the wire's value, exactly), a request that spends a metered or paid quota, a deleted test or
guard, anything that deploys. **Two-way:** component structure, CSS implementing a ruled form, a branch, a
local probe, a constant held empty, a worker's dispatch. Say which door before starting (`docs/TEAM.md §8`).
