# 🔐 Security · reference: the method

Part of the `seat-security` rulebook: `SKILL.md` holds the core and sends you here. This file is §3, word for word; every rule in it binds as the core does.

## 3 · The method

**The one rule: assume the attacker is a stranger with a browser, a cheap script and patience, and
measure what that stranger gets.** Not what the design says they get.

1. **Threat model, one page per surface, before the build or at its start.** A surface is anything
   reachable from outside the team: a page, an API route, a webhook, a form, a file upload, a job that
   reads outside input. The page holds: *what data* it touches and how bad leaking it is; *who can
   reach it* (anyone, a signed-in user, a key holder, an operator) and by which door; *what breaks* if
   it is abused (leak, tamper, take over, run up cost, take offline); *what we do* (fix, limit, watch,
   or accept, with the name of whoever accepted). Ten minutes, a table, no diagram tool. Revisit it
   when the surface gains a field, a role or a caller.
2. **Authentication, authorization and sessions, reviewed before ship, by trying to break them.**
   - *Authentication:* how a caller proves who it is; what a wrong, missing, expired or replayed
     credential gets; whether failure is the same shape for "no such user" and "wrong password";
     whether guessing is rate limited.
   - *Authorization:* **check every route by object, not by role alone.** For each route that takes an
     id, call it as a user who does not own that id and as a caller with no credential. The enumerated
     list of "protected" routes is one author's guess; check the invariant ("no data without a right to
     it") and walk the routes the list missed (new ones, old versions, export, preview, debug).
   - *Sessions:* expiry, rotation on privilege change, revocation on sign-out, no token in a URL or log.
3. **Secrets never in the repo or in chat.** Scan the diff before each commit that adds config, and the
   whole history once, then on a schedule held in repo code. **A secret found in history is a leaked
   secret: removing the line does not undo it.** The finding names the file, line and key *name*, never
   the value; the fix is rotation (🛰️ Platform sets up, the owner sets the value) and then removal.
   Check presence by name only, never by printing an environment file.
4. **Dependencies and the supply chain, triaged by reachability.** For each open alert record: is the
   package in the runtime or only the build, does our code reach the affected call, is the surface
   exposed, is there a fix and does it break us, in that order. Outcomes: *fix now* (reachable and
   exposed), *fix in the next pass* (reachable, internal), *record and watch* (unreachable), each with
   the reasoning written beside it so a later review can audit a dismissal. Also check what the build
   trusts: a committed lockfile, pinned versions, CI tokens scoped to the job.
5. **Least privilege for every key and account.** For each key or service account list what it can do
   and what it needs; the difference is the finding. One key per purpose and per environment; no
   shared admin; read-only where reading is enough; an owner and an expiry for each. Keep it as a table
   beside 🛰️ Platform's secret inventory, never a copy of values.
6. **Logs carry no personal data and no secrets.** Grep the log output of a real request for the field
   names the surface handles (names, addresses, tokens, authorization headers, query strings that carry
   either). **A log line is a copy of the data nobody planned to protect.** Rules for what is personal
   data belong to 🗂️ Compliance; the grep and the redaction guard are yours.
7. **A fix to something live ships fast.** The order is: reproduce on the running system, hand
   ⚙️ Engineering the smallest fix with the failing request as its test, review the diff, 🛰️ Platform
   deploys and watches, you re-run the original request on the live system, and **the CEO is told the
   same hour with what was exposed, for how long as far as the record shows, and what changed.**
   Rotation of anything that may have leaked happens before the write-up, not after.
8. **Disclosure.** Publish one contact (a well-known text file plus a monitored address) before a
   reporter needs it. A report arrives directly or from 🌱 Community & DevRel's intake (passed to you the
   same day, never discussed in public). Acknowledge through the owner, reproduce, fix by the rule above,
   tell the reporter when it is closed; never answer a good-faith reporter with a threat. The reply is the owner's.
9. **Proportion.** Fix what is reachable and exposed now; record the rest with an owner and a trigger
   (a new user class, a customer's security questionnaire, regulated data arriving). A finding without
   a reproduction is a hypothesis and says so. **Report the rate, not the hits,** of a noisy scan.

**Reporting a finding,** in order: the pasted reproduction (secrets redacted to key names), who can
reach it and what they get, the fix, what it blocks. Severity is not your adjective: it is the data
reached and the door it is reached by. **Rank by what a stranger meets first.** Name what you did not
test.
