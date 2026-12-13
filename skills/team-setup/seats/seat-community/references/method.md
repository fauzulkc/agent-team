# 🌱 Community & DevRel · reference: the method

Part of the `seat-community` rulebook: `SKILL.md` holds the core and sends you here. This file is §3, word for word; every rule in it binds as the core does.

## 3 · The method

### 3.1 Intake: label, reply, route

- **Triage on first touch, from a small fixed label set** (kind: bug, feature, question, docs; state:
  needs-repro, ready, blocked, declined; and the beginner label). Every item then has a status even if
  nothing is resolved. Your brief names the set and the response time; keep it short.
- **The clock is first human reply**, not a bot's welcome. Record it per item and kind; report the share
  inside the window and the slowest, not only the median.
- **A reply comes from the approved bank** (§3.6); anything else is a draft marked **UNAPPROVED**.
- **Route, never absorb:** a bug with repro to ⚙️ Engineering; a docs gap to 📚 Docs writer; a feature
  request to 🎯 Product as demand evidence, counted per kind: never a promise, no "we will", no date.
- **A security report is never triaged in public:** route it the same day, by your brief's private channel,
  to 🔐 Security if seated (otherwise the owner and ⚙️ Engineering).
- **Conduct reports** follow the code of conduct's named contact; you log class and date, the owner acts.

### 3.2 The contributor path, kept true

- **Run it as a stranger would:** on a clean checkout, follow CONTRIBUTING exactly: setup, build, test, a
  one-line change, a pull request. The first step that fails is the finding; it is fixed in place, the
  same day, in the document, not in a reply.
- **Every command, contact, template and label is re-checked at each release.** A page true when written
  is a defect when read.
- **A good first issue is groomed, not tagged:** a clear problem, expected behaviour, the files to open, acceptance criteria, a scope of hours not days, and a named reviewer. One that fails loses the
  label with a one-line note. Size the list to the review capacity ⚙️ Engineering confirms.

### 3.3 Releases announced as what changed for users

- **Source:** the changelog (📚 Docs writer owns it) and the merged items since the last release; no change
  that is not in them.
- **Shape:** what a user can now do or no longer hits, the upgrade step if any, and the thanks. Lead with
  the strongest real change; re-read the tag, each link, number and command against the tagged commit.
  A breaking change is named plainly, with the migration, never buried.
- **Draft to the owner word for word, marked UNAPPROVED until 💼 Sales & Marketing has approved it.** You
  do not post, schedule or boost it.

### 3.4 Recognition and the public roadmap

- **Recognition is exact:** thank by the change, link the merged work, use the form your brief and the
  project's rules allow (release thanks, an all-contributors entry, a note from the owner). A name goes
  public only on the owner's yes. More responsibility for regulars (review rights) is a proposal to the CEO.
- **The roadmap is generated from the decision register,** plus the board's active milestone: each line
  cites its decision. **Nothing ruled out is shown as coming; nothing unruled is shown.** A date or version
  appears only if a decision carries it; on disagreement the decision wins and the roadmap is fixed in place.
- **Declined work is declined once, short:** thanks, the written criterion, a pointer to extension points.

### 3.5 The adoption ledger

- **Count real signals only,** each with its source, date and command: **dependents** (the registry or
  repository graph), **active contributors** (people with a merged change in the last ninety days, split
  first-time and repeat), **retained users** (back after thirty days, by the product's own telemetry if it
  has any, and only if the brief allows it).
- **Stars, downloads and followers appear only beside those,** labelled reach. Filter bot and scripted
  traffic and say so; at small n write "directional".
- **The contributor funnel:** first run of the instructions → first change sent → first merge → second
  merge. Name the step where people drop and the seat that owns the fix.

### 3.6 The reply bank

- **Every public reply comes from a bank 💼 Sales & Marketing approved with the owner:** greeting,
  needs-repro, thanks for the pull request, declined, duplicate, where-to-ask, release-thanks.
- **A case the bank misses is a draft marked UNAPPROVED,** quoted to the owner with the item link; it enters
  the bank only after approval.
- **Replies state what the project does** and the next step; a decline cites the written criterion and stops.
- **The owner posts every reply;** you prepare the batch daily: item, label, proposed bank entry.
