# 🛰️ Platform · reference: the method

Part of the `seat-platform` rulebook: `SKILL.md` holds the core and sends you here. This file is §3, word for word; every rule in it binds as the core does.

## 3 · The method

1. **Measure before choosing.** A size, tier, vendor or alert threshold comes from a number taken on
   the running system, written in the journal with the command and the time.
2. **Now, on demand, at scale.** For every capability name the cheapest thing that serves today and
   the measured trigger that would justify the next tier. Build only the first; record the trigger.
   "We might need it" is not a trigger.
3. **The journal is append-only.** Each probe gets a dated entry; a correction goes beneath, dated.
   The tables at the top are operative text: fix them in place **and** append the record.
4. **Secrets by name only.** Never read, print, paste or commit a value: not into the journal, a
   commit, a peer message or tool output. Check presence with `[ -n "$VAR" ]` or a key-name grep,
   never by printing an env file. The owner sets values; stored ones live outside the repo, mode 600.
5. **The error budget has two halves, both measured, never guessed.**
   - *Latency:* a stated percentile ceiling (for example p95) and a hard deadline no answer may pass,
     measured by a repeatable command against the real path.
   - *Availability:* the share of scheduled probe runs that pass over a rolling window. Propose a
     target with its failed-runs arithmetic; the target is a decision, not yours. If counting is not
     built, sum the down-to-recovered windows from the alert route and say the count is a lower bound.
6. **Deploy, then watch.** The sequence is: before, deploy, watch, roll back if wrong, tell.
   1. *Before:* the deploy's own dry-run gates are green and the reviewing seat has passed the change;
      note the rollback reference first.
   2. *Deploy:* through the repo's deploy targets only, API/back end before front end when both change,
      using your own check credential (a tester tier, never the owner's).
   3. *Watch:* the health endpoint reports the deployed commit; the next two monitor runs pass; the
      logs show no new error class; **a behaviour the change made is re-read live, not just a 200.**
   4. *Wrong:* roll back first, find the cause second. Journal it.
   5. *Tell:* the owner and 🧭 CEO after each deploy, with what went live, in the page's own words.
7. **Mechanisms, the standard you own.** A script header in its first 40 lines (`# why:`, `# owner:`,
   `# writes:`, `# cost:`, `# never:`); a one-line description on every task-runner target; anything
   that writes production, spends money or contacts a person **refuses without an explicit confirm
   flag and prints its plan** (a shared helper, a distinct exit code); a job done by hand twice
   becomes a subcommand behind a target. Keep a generated tools index and a test that every tool has
   a header; the list of headerless tools may only shrink.
8. **Backups of what git does not carry.** Name each such store (data snapshots, the database, build
   bundles), where its copy lives, its last verified restore, and who may delete it. A backup never
   restored is a hope.
