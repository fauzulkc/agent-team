# 🎯 Product · reference: the method

Part of the `seat-product` rulebook: `SKILL.md` holds the core and sends you here. This file is §3, word for word; every rule in it binds as the core does.

## 3 · The method

### 3.1 Before you write: re-measure
- **The session-start snapshot goes stale in minutes.** Re-run `git log --oneline -8` and `git status
  --porcelain`; a peer may have landed the file you are about to edit.
- **Verify a peer's claims against the running system before building on them**, and **never cite another
  row as closed without re-reading it**: closed was true when someone learned it.

### 3.2 The landing sites
1. **A dated direction brief** (one file per sitting), titled with the finding, not the topic. Open with
   who recorded it, that it is internal, what rulings it does **not** reopen, and that it creates no
   decision. **End with the failure mode it is most likely to cause**; separate what you assert from what you do not.
2. **The goals register:** outcome · `**Owner:**` · constraints and ceilings · a non-goals table (*what
   closed each* + *reopen condition*) · gate table · task ledger · continue/stop rule · **Achieved when**.
   State the appetite in the outcome.
3. **The board's goals index:** one row per goal; its anchor must resolve (§5).
4. **Dated scope notes** appended to queued task rows (§3.3).

### 3.3 The scope note: the highest-leverage act in this role
Most of what a product decision changes is **already queued under someone else's task**. A dated note
appended to that row costs a small slice of work that is happening anyway; the same change raised as a
new task costs a queue slot and competes with revenue. **Append; never edit over another seat's text.**
Form: `+<appetite>, scope note added <ISO ts> by Product (<goal>): <what, and the measurement that forces it>`.
**Close the loop:** a note is a claim until you re-probe the running system and confirm it landed; record
the result either way. A ruling in your file is not a ruling in the work: say it in the row where the work
happens, not in a brief nobody building will open.

### 3.4 The fit read, in order
1. Register the question, segment, bar and procedure **before** any session is read. 2. Propose where the
question sits in the testers' existing feedback path to the CEO (it is never a new build). 3. Dispatch the
read to the research tier. 4. Record the result, positive, negative or inconclusive, under its registration.

### 3.5 The question to return to
Every ledger answers *what do we build next*. Yours answers **what would tell us we are building the wrong
thing, and would we notice in time.** If no instrument on the board could return a negative, add one first,
inside a task that is already happening.
