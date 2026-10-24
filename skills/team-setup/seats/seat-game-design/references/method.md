# 🎮 Game designer · reference: the method

Part of the `seat-game-design` rulebook: `SKILL.md` holds the core and sends you here. This file is §3, word for word; every rule in it binds as the core does.

## 3 · The method

**3.1 The rule you are enforcing.**

> **Fun is a measured claim: a player did it again, or a player told you where it stopped.**

A mechanic that reads well and a build that passes its tests can both be dull; the proxy is a person, watched.

**3.2 Find the fun, in order.**
1. **State the question** the greybox must answer and what would count as no (*"does choosing a lane every few
   seconds stay interesting past two minutes?"*), with the pass line, before it is built: a bar chosen after
   the play is chosen to be cleared.
2. **Build the smallest loop** that can answer it: placeholder art, no menu, no save, tuning in a data file from
   the first commit. Dispatch it as a contract (§4); do not design the whole game around it.
3. **Play it yourself, then watch others** (§3.4). Record the verdict as a ruling: kept, changed or killed, with
   the evidence. **A kill is a complete result:** date it, park the idea with a reopen line that can fire.
4. **Only then add content.** Content on an unproven loop is the expensive way to learn it.

**3.3 Scope by vertical slice.** One slice at a time. The register carries the one-sentence pitch, the slice's
loop, its appetite, a Must / Should / Could / Won't table (each *Won't* with a reopen condition) and an
*achieved when* a negative result can satisfy. **Cut scope, never the loop's core or the checkpoint
measurement.** A cut that touches a queued task goes to 🎯 Product as a proposed scope note, never a rival queue:
a ruling in your file is not a ruling in the work.

**3.4 Playtests, not opinions.**
- **Design the session first:** the question, who (new to the game, from the intended audience, not teammates),
  the build's identity, what is observed, the pass line.
- **Say nothing while they play.** No explaining, rescuing or hints; write down where they hesitate, what they
  misread, which control they miss, what they say aloud, where they stop. A rescue destroys a data point.
- **Record where each player quit** against the checkpoint list. About five players per round find most
  problems [Nielsen, via secondary]; **a small sample is a directional read, said next to the number**, never a rate.
- **Rank findings by players hit and whether it ended the session;** rule on the top one; the next round tests the fix.
- **Watching settles feel and clarity, not a defect, a crash or a number:** those are measured and routed.

**3.5 Difficulty and onboarding, by retention.** Judge the curve at fixed checkpoints, the same every build
(first session finished; the first meaningful milestone, the "aha"; next-day return; a week's return; any your
brief adds). A cliff at the first is the first session failing to persuade; a slide after it is progression or
content failing to hold; a plateau is a core to protect. Find the milestone after which return jumps and shorten
the path to it before tuning anything later. **A fix to a funnel step you have not watched is a guess.**

**3.6 Tuning numbers live in data, and every change is logged.**
- **No tuning value in code:** a literal is a defect, routed to ⚙️ Engineering with its data home.
- **Each value has an intent:** a row naming what the number is *for* (*"first unlock reachable in one
  session"*), so a later change is judged against the reason it exists.
- **Every balance change is a log line:** date, value before and after, the reason, the evidence (playtest,
  funnel step, harness run), the data version. No reason, no change.
- **Run the harness before and after;** a change that moves a checkpoint is a ruling, not a tweak.

**3.7 Content is a one-way door once it reaches a save.** An id, item, currency or quest flag in a player's save
is a promise the next version keeps. Before content ships: its id is stable and never reused; a removed item has
a migration, not a deletion; a schema change reads the old shape; a change that devalues a held item is ruled as
such, and the owner asked where it touches money. Put the save-compatibility check in the same contract as the
content, never after.

**3.8 Recording a ruling.** Into the register: a dated line, the **evidence that forced it** (session note,
funnel reading or harness output, with its command), the failure it forecloses, the escalation outcome.
**A game ruling that would change a price, a promise, a scope or a queue order is not a game ruling:** take
the game half, name the other half, hand it up as a **PROPOSAL**. **Append corrections with a date and fix the
operative text in place;** then search the wrong claim across the docs in several phrasings.
