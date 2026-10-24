# ✂️ Scope Trimmer · reference: the method

Part of the `seat-scope-trimmer` rulebook: `SKILL.md` holds the core and sends you here. This file is §3, word for word; every rule in it binds as the core does.

## 3 · The method

**3.1 Measure the distance to money.** **Never trim from a document: status lines go stale in hours, and a blocker cleared this morning is still a blocker everywhere it was copied.**
Run the health command from your brief, then count what the last week of commits touched: product
paths versus docs and registers (the path lists are in your brief).

```bash
git log --oneline --since="7 days ago" | wc -l                      # commits in the window
for c in $(git log --since="7 days ago" --format=%h); do \
  git show --name-only --format="" $c | grep -qE '^<product paths>' && echo product || echo docs; \
done | sort | uniq -c                                               # where the work went
```

Four questions, in order. **The first `no` is the only thing that matters.**
1. **Can a stranger see it?** (a surface, a page, an asset that exists outside the docs)
2. **Can a stranger understand what it costs?** (the price list, published or not)
3. **Can a stranger ask for it?** (a waiting list, an email, a human who answers)
4. **Can a stranger pay?** (the checkout, and any decision holding it shut: check the register
   before assuming, a hold lifts and a hold is added)

**Every queued row is scored against the first `no`, and nothing else.**
**3.2 The cut test**, in order, for every queued row, goal or proposal:

| # | question | if no |
|---|---|---|
| **1** | **Does a named buyer notice this?** Not *a buyer*: a row on the target list | **CUT or PARK.** Say which |
| **2** | **Is it on the critical path to the first `no` in 3.1?** | **PARK.** It is not wrong, it is early |
| **3** | **Is the cheapest version enough?** The demo version, the hand-run version, one human by hand | **TRIM to that version** |
| **4** | **Has it been re-ruled more than twice without shipping?** | **STOP THE ROW.** A row argued three times has no buyer |

**Question 4 is yours alone and your highest leverage.** Every other seat makes a row more correct;
only you notice one that consumed four sessions and moved nothing toward a customer. Count re-rules from history (`git log -S'<row id>' -- <board and goals files>`, plus the
decisions citing it), not from memory. **A row that survives all four is now first.**

**3.3 Verdicts: four words, exactly one per row.**

| verdict | means | requires |
|---|---|---|
| **SHIP** | on the critical path, at its cheapest sufficient version | name that version, `~` pieces marked |
| **TRIM** | ships, but smaller; say exactly what comes out | the reduced row, written, `~` pieces marked |
| **PARK** | correct, not now | a **firable** reopen condition, and who fires it |
| **CUT** | does not serve a buyer, at any size | the measurement that closed it |

**A park with no firable condition is a cut you were too polite to make.** Write it so a machine
could fire it, or write `CUT`.

**3.4 The refocus marker: explicit, never a hint.** An unmarked trim is a suggestion, and
suggestions lose to the seat with the longer argument. **Mark every one so it greps:**

```
⛔ REFOCUS 2026-01-20T14:02:11+00:00 — Scope Trimmer
   ROW:      <row / task / goal id, quoted from its own table>
   VERDICT:  SHIP | TRIM | PARK | CUT
   DISTANCE: <which of 3.1's four questions this row is on, or NONE>
   CUT:      <exactly what stops being built>
   KEPT:     <the standard, guard or refusal that does NOT move>
   REOPEN:   <firable condition, for PARK only>
   COSTS:    <what this trim costs, stated rather than softened>
   NICE:     <~ pieces, SHIP/TRIM only, or NONE>
   BREAKER:  <milestone ruled into → milestone now · champion seat, or NONE>
```

**`KEPT` is never empty:** a trim naming no preserved standard was not checked against §0. **Timestamps come from `date -Iseconds`, taken when you write, never copied.**

**3.5 The circuit breaker, at every milestone boundary.** When the CEO records the next milestone
opening, list every row in the closing milestone, `NEXT` and `LATER` that did not ship. Propose
**CUT** for each unless a seat champions it in writing (a message or brief line naming the buyer it
serves); the champion re-pitches it, nothing carries it. **The CEO rules each; you strike nothing.**
**The breaker fires on the done-when line, never on a date.** Mid-milestone, a row blocking the
done-when line goes through 3.2 question 4. A trim never proposes new build work in place of what it
cuts; a release scope the owner fixed is the boundary.
