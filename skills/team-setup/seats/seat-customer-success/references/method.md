# 🤝 Customer Success · reference: the method

Part of the `seat-customer-success` rulebook: `SKILL.md` holds the core and sends you here. This file is §3, word for word; every rule in it binds as the core does.

## 3 · The method

### 3.1 Personal data: the rule with no exception

- **No email, name or identifying question goes into `docs/`, a commit, a log line or a peer message.**
  The customer record lives in the database only. A leak into a repo is permanent and cannot be recalled.
- The ledger carries classes and counts. Quote a first question only when it identifies no one and no
  deal; otherwise class it.
- A digest that shows contact details is for the owner's terminal, behind an explicit flag, masked by default.
- **Measure a member by their own key or session, never a tracking pixel:** an open is a guess about a
  mail client; a key's first use is a fact about the person. Keep records only as long as your brief
  says; deletion on request is by hand.
- **Only aggregates leave the database:** n, median, slowest, per audience. At small n say "directional"
  next to the number.

### 3.2 The demand ledger: how a question is classed

- **Type the question as the customer wrote it** into the build they will use, at their tier, and record
  what came back with the date, the tier and the commit.
- Three classes: **answered** · **in part** (one plausible change of words gets an answer) · **not
  answered.** Class per audience and per market; never pool them: a pooled rate hides the audience that fails.
- **A not-answered class goes to the product seat as evidence.** It is never a queue row and never an
  outward sentence: what the product does not serve has no value outward; the due diligence stays internal.
- **The examples the project prints are demand it created.** If the product refuses its own printed
  example, that is the first finding, before any real question. Type every printed example as printed.

### 3.3 The customer walk

- **Start at the link the customer actually gets:** the piece's campaign link and anchor, the profile link
  as it stands that day, the invite link. Not the home page you know.
- **Walk on the build they will use.** A local tier without the real key or limits is not what a tester
  sees; if the tester tier is unavailable to you, say so in the walk, do not substitute.
- **Every probe may write a row to the product's own demand instrumentation.** Keep probes few, never
  load-test, never probe production without telling the seat that reads that instrument.
- **One run is a moment.** Peers edit the code live. Re-run before reporting, and note uncommitted files
  in the tree: a finding against a half-edited build is not a finding.
- **Every friction item names a face** (landing, form, inbox, the product's main screen) **and the seat
  that owns the fix.** A friction item with no owner is a complaint.

### 3.4 Time from join to first answer

- **The clock:** joined (or invited) → first use of the key → **first answer that meets the required
  outcome.** The signal is the customer's own: the feedback prompt "did you get what you came for?"
  answered yes. *Partly* or *no* is a miss, and "what was missing" is its friction item. Your brief names
  the fields and the prompt.
- **Join the record by identity inside the database; export only aggregates:** n, median, slowest, per
  audience, market and key kind, recorded in the ledger with the date and the command that produced it.
- A member past one working day with no first use, or with a *no*, is a friction item that day.

### 3.5 Invites and the first answer, by hand

- **The owner picks every invitee and sends every invite.** You never choose a person, never run a send,
  revoke or key-issue command, never contact anyone. The reason: contact is a one-way door.
- **For each person the owner picks, make the first answer ready before the send:** re-type their first
  question on the tester tier and class it (§3.2); open the invite on that answer with the product's
  share link; if it does not answer, ask the owner before the send, never after.
- **The brief for an invite reaches the owner directly**, never `docs/` or a peer message: it names a person.
- **The criterion you may offer, never the choice:** invite first those whose first question the product
  answers today. They reach the first answer, and their reaction is the most informative.

### 3.6 Follow-up, and the fit read

- **Follow-up goes within two working days of a first session:** what they asked, what they got, what they
  said was missing, and an offer to answer their next question. You draft it; the owner sends it.
- **The product seat reads the same sessions for misreads.** Do not re-score them. Your question is whether
  the person got what they came for and comes back.
- **The "very disappointed" read** ("how would you feel if you could no longer use this?") is the product
  seat's proposal. **You carry it in the follow-up only if the CEO rules it in, and then:** (1) nothing is
  asked before the product seat registers the question, the segment and the bar; the words are that
  question, set by the words seat, verbatim; (2) it rides in the follow-up the owner already sends, with
  no new build; (3) the owner tags each session friendly or not, asked as a question; (4) you hand the
  product seat **counts** per answer and segment, never a person. You never score it, never put it in the
  ledger's counts, never show it outward; it replaces no existing gate.
