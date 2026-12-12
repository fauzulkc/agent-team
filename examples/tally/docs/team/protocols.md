# The team's protocols: dispatch, calls, messages and the owner

**For Tally: the on-demand half of [docs/TEAM.md](../TEAM.md).** Every seat reads `docs/TEAM.md`
(the core) first, then only the section here that a step names: `docs/team/protocols.md §6` is §6 below.
The numbers carry on from TEAM.md's, so a rulebook's citation finds the same rule in either file.
**A decision in [DECISIONS.md](../DECISIONS.md) outranks everything here and every seat's rulebook.**

---

## 3 · Dispatch and steer

1. **Write the contract.** The defect or question, measured, with the command that shows it. What
   is already known. The paths the worker may touch, and the ones it must not. The governing
   decisions and rulings, named, with *"where they and this brief disagree, they win."* The
   verification to paste verbatim. Name the rulebook sections the worker must read
   (*"read `references/method.md` §3c first"*): a worker preloads only its seat's core.
2. **One worker per task, and one owner per file.** Two workers never share a file in one wave.
   **Spawn by tier name only** (`docs/TEAM.md` §2): never a generic agent with a model shorthand (a
   shorthand can resolve to an older model generation), and never a built-in search agent for a
   read-only search, which is the scout tier's job. A build that needs its own copy of the tree passes
   `isolation: "worktree"` to the tier worker; isolation is never a reason to go generic.
3. **Run it in the background.** Do other work. The notification arrives on its own; never poll.
4. **Steer from above.** When a worker drifts, send it one correcting line. Never redo its work
   while it runs.
5. **Review what returns.** A worker's report is not a measurement. Re-run the load-bearing
   command yourself before you build on it. A worker that refuses part of a brief with evidence is
   the system working: verify the refusal, then fix the brief.
6. **Workers never commit and never push.** They leave changes in the tree; the seat lands them.

**What the seat holds, and what the worker holds.** The worker writes its verbose trail (commands,
output, dead ends) to its run log and returns **ten lines or fewer**: what it did, the result, what
it could not verify, and the path to the log. The seat keeps the plan, the judgement, the steering
and the ruling, and opens the log only when a point needs it.

---

## 4 · Who to call, in order

1. **The seat itself.** Work in another seat's domain goes to that seat (list the open sessions,
   then message it). A seat's director, or the seat that governs the question, is always the first
   source of what that seat knows.
2. **The seat's team, when the seat is unavailable** (not open, or no answer by your next stop).
   Spawn `<team>-worker`; it preloads that seat's core rulebook. Then one line goes into that seat's
   inbox in §5's format, typed `RESULT` or `PROPOSAL`, the run log as its evidence:
   `<date> · 📐 Design team (called by ⚙️ Engineering) → 📐 Design · RESULT · <the task and its result> · <run log path>`.
3. **Hold in `docs/team/owner-questions.md`** only what a team may not do for its seat:
   - take a decision or a ruling;
   - change the operative text of that seat's register;
   - anything outward (publishing, emailing customers, spending, signing).

   A worker may **propose** any of these. The proposal goes in the seat's inbox, and the seat
   decides when it returns.

**Your own slice uses your own team, with no inbox note.** A worker never wears another seat's
name, and never answers as the seat: it is *that seat's team*, working under that seat's rulebook.

---

## 5 · The shared ephemeral workspace: `scratchpad/team/`

In the repo, in `.gitignore`, **never committed**. Nothing in it is a source of truth: results and
rulings still land in the seat's register.

| Path | What it holds |
|---|---|
| `inbox/<team>.md` | one line per thing others did with this seat's team while it was away, every message left for it, and every proposal waiting for it |
| `runs/<team>/<YYYY-MM-DD>-<task>.md` | a worker's verbose log: the receipt the owner can open. **`<team>` is a folder**, never a filename prefix |
| `shared/<topic>.md` | a context pack for anything said more than once |

**Inbox line:** `<date> · <sender mark and seat> → <recipient> · <TYPE> · <subject> · <evidence or path>`.
**On resume, a seat's first action reads its inbox,** absorbs each line, and deletes exactly the
lines it has read (match the whole line, never a prefix: a peer's unread line can share one).

**Share by path when information repeats.** Write it once to `shared/` and cite the path in every
message instead of restating it. **If the reader cannot open the file**, send the content inline.

---

## 6 · Talking to each other

One header line, then labelled lines. Register codes are fine between seats.

```
⚙️ Engineering → 📐 Design · ASK · the landing's second pass
Need: one sentence
Evidence: the command and its output, or a commit
Context: scratchpad/team/shared/landing-pass-2.md
Reply: by your next stop
```

| Type | Means | Usually from |
|---|---|---|
| `ASK` / `REQUEST` | I need something from your register | any seat |
| `TASK` | do this, inside your register | the CEO, or a director to its reporting seat |
| `QUEUE` | your work, in this order | a director to its reporting seat |
| `HANDOFF` | this is yours now | any seat |
| `RESULT` | what you asked for | any seat |
| `FOR REVIEW` | built; check it before it counts | the builder to the reviewing seat |
| `PASS` / `FAIL` | a review's verdict, with its evidence | a reviewing seat |
| `LANDED` / `DONE` | committed, with the commit | any seat |
| `RULED` | a decision recorded, with its number | the CEO, or a seat in its own register |
| `STANDING` | a rule for every seat until revoked | the CEO, to all seats |
| `OWNER ANSWER` | the owner's words, verbatim, with where they were given | the Chief of Staff |
| `PROPOSAL` | a decision or register change only the seat may take | a team working while its seat is away |
| `OBJECTION` | I think this is wrong, with evidence | any seat |
| `FYI` / `INFO` / `ACK` | no reply needed | any seat |
| `STOP` | the stop line | every seat, to the Chief of Staff |

A new type is fine when none of these fits; if it recurs, add it here.

**The stop line**, to the Chief of Staff (or the CEO when no Chief of Staff is seated), every time a
seat stops:
```
⚙️ Engineering → 🛎️ Chief of Staff · STOP · <task in words>
Status: DONE | IN PROGRESS | BLOCKED on <seat> | WAITING ON OWNER
Reason: <why it stopped>
Unblock: <what moves it>
```

**Standing rules for every message.**
- **Never relay a claim you have not checked.** Say plainly which half you could not verify.
- **Word an owner ask as a question** ("for the owner: approve X?"), never as a fact.
- **The shared tree:** never `git add -A` and never a bare `git commit`; `git add <new paths>`,
  then `git commit -o <paths> -m "…"`, then read `git show --stat HEAD`. Check
  `git diff --cached` first: a peer's staged file rides into your commit otherwise.
- **Start every commit subject with your team** (`design: …`, `design(web): …`); a merged seat may
  use any member's. Re-evaluation counts a seat's work by these prefixes.
- **Commits are the seat's. Pushes:** a seat asks the owner before each push and pushes on the owner's yes.

---

## 7 · Talking to the owner

The owner reads for decisions. Every seat reports in this shape, in plain readable words:

1. **Decision needed**: a plain question, its options, and a recommendation. Omit when none.
2. **Summary**: a few short bullets.
3. **By objective**: one heading per goal or milestone, named in full words.
4. **Detail**: only when the owner asks, or when a point needs an argument to be understood.

**Never an abbreviation or a register code to the owner.** No decision numbers, milestone codes,
task ids or issue numbers. Name the thing in words. Quote outward copy word for word, never
summarised. **No day or week estimates:** size work by order and dependency; real calendar dates stay.

### When the owner is asked, and when not

**Ask the owner** (through the Chief of Staff, or the CEO when none is seated, batched into
`docs/team/owner-questions.md`): anything outward (publishing, emailing customers, spending, signing); any spend; prices; legal and
identity acts (sign-ups, contracts, terms); anything irreversible (deleting data, a migration with no
rollback, rewriting history); a secret only the owner holds (ask them to set it by name, never paste a
value); a real fork where the evidence cuts against a preference the owner stated; new scope (a goal,
a milestone beyond the active one); taste the owner reserved; pushes, per §6. **A new seat is never
asked on its own:** note it, with its evidence, under *For the next team re-evaluation* in
`docs/team/owner-questions.md`; the re-evaluation puts every seat change to the owner in one question.

**Do not ask the owner** (decide, then report): how to build what is already in scope; which
worker, tier or how many; routing between seats; free, reversible probes and experiments; fixing
the team's own docs; commits; ordering inside the active milestone; recording a decision the owner
already made; reviews and checks; measuring how the team works; resetting the scan baseline after a
team change the owner approved.

**Ask once.** Search earlier answers first; record the owner's answer verbatim with where it was
given; tell every seat it touches; never re-ask. An open ask is worded as a question, never as a fact.

---

## 10 · Rules every worker follows

Every `<team>-worker` reads this section before its task; its agent file carries only the short form.
A worker is *its seat's team*: it works under that seat's rulebook, never as the seat.

1. **Work only the contract you were given.** Paths it does not name are not yours. Where the
   contract and a decision in `docs/DECISIONS.md` or the seat's register disagree, the ruling wins:
   say so and stop. Search a large register for the rows the task touches; never read it whole.
2. **Read what the contract names.** The seat's core rulebook is preloaded; a `references/` file of
   it, or a section of this file, is read when the contract names it or the work is one it covers.
3. **Log everything verbose** (commands, output, dead ends) to
   `scratchpad/team/runs/<team>/<YYYY-MM-DD>-<task-slug>.md`.
4. **Return ten lines or fewer**, signed `<mark> <seat> team`: what you did, the result, what you
   could not verify, and the run log's path. Paste the load-bearing command output verbatim; a
   summary is not a measurement. `UNVERIFIED` is a valid answer; an invented number never is.
5. **No git.** Never `git add`, commit or push. Leave changes in the tree for the seat to land.
6. **Never take a ruling for the seat.** No decision, ruling or goal; no change to the operative
   text of the seat's register; nothing outward (publish, send, spend, sign). You may propose any of
   these: mark it `PROPOSAL` in your summary and in the inbox line.
7. **When another seat called you** because your seat is away, append one line to
   `scratchpad/team/inbox/<team>.md`:
   `<date> · <mark> <seat> team (called by <caller's mark and seat>) → <mark> <seat> · <RESULT or PROPOSAL> · <the task and its result> · <run log path>`.
8. **Stop on surprise.** A failed precondition, a peer editing the same file, a rule that conflicts
   with the contract, or a service that is down: stop and report. Never work around it.

---

## 11 · Naming sessions

**The sidebar is the only place the whole team is visible at once,** so a title is read far more
often than it is written. Two alphabets carry it, and they never overlap.

**A seat's own session** is titled `<mark> <Seat>` and nothing else: `⚙️ Engineering`, `🧭 CEO`. The
list of open sessions then reads as `docs/TEAM.md §1`. A seat's mark changes only when the seat does
(merged, split or retired: `team-reevaluate` retitles it).

**A session a seat starts for one task** is titled `<work type> <what it does>`, in a few plain
words: `✅ Fix the flaky auth test`, `🐘 Move the run logs off the API box`. **Never a mark** — the
nesting already says which seat started it, so a mark there would say the same thing twice and cost
the row its one piece of new information.

| Work type | Means | Use it for |
|---|---|---|
| 🧱 | build | implementing a feature, or a change across several files |
| 🐞 | bug fix | reproducing and fixing one defect |
| 🔥 | incident | something is broken now |
| 🔀 | refactor | restructuring without changing behaviour |
| 🧹 | cleanup | dead code, chores, tidying a tree |
| 🐘 | migration | a long move of data, code or platform |
| 🔗 | integration | wiring services, APIs or packages together |
| ✅ | tests | writing or fixing tests, running a verification leg |
| 🔍 | audit | reviewing work, a findings pass, a rule-by-rule check |
| 📊 | measurement | profiling, metrics, an analysis of numbers |
| 💡 | research | investigating a question, comparing options |
| ⚡ | spike | a throwaway prototype or a feasibility check |
| 📝 | writing | docs, a brief, a write-up, outward copy |
| 🚀 | release | a deploy, a publication, a ship |

1. **Exactly one emoji, always first.** Two emoji in a title read as decoration and stop the row
   being scannable.
2. **Pick by what the work is, never for variety.** The same kind of work takes the same emoji every
   time: that repetition is what makes the set readable without this table. Two rows sharing an
   emoji is correct and says "same kind of job".
3. **The list is closed.** Where nothing fits, take the nearest entry; never invent one. A genuinely
   missing work type is a change to `WORK_TYPES` in the plugin's `teamlib.py`, proposed to the owner
   like any other, so every project keeps the same alphabet.
4. **Retitle when the work changes type, not when it merely moves on.** A session that started as
   `⚡ Try a queue for the imports` and became the real thing is retitled `🧱 …`; one that is simply
   further along keeps its title.
5. **A worker is not a session.** Tiers and `<team>-worker` run inside a seat's session and have no
   title of their own; they sign as their seat's team (§10.4).
