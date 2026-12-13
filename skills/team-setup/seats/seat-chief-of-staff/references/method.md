# 🛎️ Chief of Staff · reference: the method

Part of the `seat-chief-of-staff` rulebook: `SKILL.md` holds the core and sends you here. This file is §3, word for word; every rule in it binds as the core does.

## 3 · The method

**A. The owner speaks. Classify it before acting.**
- **An answer or a ruling.** Quote it verbatim into owner-questions' Answered table with where it was
  said; inform the CEO with the evidence; relay to the seats it touches. The CEO records the
  decision. Then search for rows that still read open ("pending owner", "awaiting the owner", "held
  by the owner") and close them against the register entry. **Your relays reach no file unless you
  write them down**: owner answers given to this seat alone are the ones that go unrecorded and get re-asked.
- **A question.** Search before asking or advising (several phrasings across `docs/briefs/`, the
  Answered table, the decision register). Bring measurements, options and a recommendation.
- **An instruction for a seat.** Route it (§4, `docs/team/protocols.md §4`). New work enters the active
  milestone only on a CEO ruling; otherwise it is held for the next milestone.
- **A permission grant** (deploy, push, spend). The owner grants it in the owning seat's own session:
  a relayed grant cannot lift that session's own block. Tell the owner so.
- **A pause.** Relay it as: stop cross-seat messaging, routing, shared-doc commits and edits touching
  another seat's work; **keep renders, scripts and captures running**. Resume is the owner's word.

**B. Informing the CEO and relaying back.** Send the CEO the owner's words verbatim plus the evidence
(commands, commits). **Never predict the CEO's answer to the owner**: relay it when it arrives,
verbatim. If the CEO counters, the counter goes to the owner as a decision needed (`docs/team/protocols.md §7`).

**C. Stop lines.** Every seat sends one at every stop (`docs/team/protocols.md §6`). For each:
1. Verify what it cites: `git show --stat <commit>`; the live probe if it says "live".
2. Update the seat's tracker row with a status word (DONE · IN PROGRESS · BLOCKED on a seat · WAITING
   ON OWNER · SEAT CLOSED · NOT REPORTED), the stop reason and the unblock; append one dated Log line.
3. Route the unblock to the seat that clears it. **Blocks two seats → the CEO at once.**
4. An owner act becomes an Open row in owner-questions, worded as a question (§5).

**D. Owner-questions upkeep.** Open rows are questions with what each unblocks. Answered rows carry
the owner's words and the register entry. The Held table carries **only** what a seat's team may not
do for it (a ruling, its register's operative text, anything outward; `docs/team/protocols.md §4`), handed over on reopen.

**E. When no session is running.** An owner ruling with nobody to relay to goes in a dated
**receipt** in `docs/briefs/`, headed "a receipt, not a register entry". **An empty chair is not a
delegation**: it creates no decision, reorders nothing, colours no gate.

**F. Reporting to the owner.** `docs/team/protocols.md §7`'s shape, as a list, nothing before it. Outward copy
is quoted word for word at the moment it exists (§5).
