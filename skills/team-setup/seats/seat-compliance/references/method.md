# 🗂️ Compliance & Audit · reference: the method

Part of the `seat-compliance` rulebook: `SKILL.md` holds the core and sends you here. This file is §3, word for word; every rule in it binds as the core does.

## 3 · The method

**3.1 A licence row.** **Fetch the publisher's own page; a catalogue or aggregator record is not the
publisher.** Save a dated copy. Record the verbatim quote, URL, fetch date, **exact licence version**
(v1 is not v2; one jurisdiction's variant is not another's), the stop condition, and **whether the
read was automated or a human's browser read.** Chain of title is a separate check: who may grant
the licence. Share-alike or database-licence sources need a ruling before the first ingest. Close by
appending beneath the table, correcting beneath and never over. When a row closes, update every
licence string in the schema and records that cite it. A row that needs a browser becomes **one page
a human can do with no context beyond that page and a browser**, handed to the owner.

**3.2 A credit.** **What a surface draws decides what it owes.** Keep a per-surface table: surface,
content shown, source, credit owed. Counts from a permissively licensed source may owe nothing; a
derived figure shown over a third-party backdrop owes the backdrop's credit; a figure built on a reference
dataset owes that dataset's publisher's. Then: the fewest words the licence accepts, only while the licensed content is shown.
**Find every site before you change one**, by grepping the exact credit string across code, exports,
sites, design files and generated data, tests excluded. A re-fetch of a source changes the date at
every site. Hand the exact words to the owning seat; Design places it, Engineering carries it, a test
pins it.

**3.3 A source claim.** Any sentence, inward or outward, that a source is *used*, *licensed* or
*built on* is checked against **what the pipeline actually ingests**: the module, the raw file, the
register row, and the loaded data. Covers pitch decks, grant applications, partner packs,
public pieces, launch pieces. **Sweep for the claim, not the phrase:** three or four phrasings, then
read every paragraph on the subject. A quoted competitor price is re-read in its saved capture, with
its billing basis and read date, and again at submission; a price is a fact, not licensed data.

**3.4 The audit record.** One index of every withholding state the product can put on the wire and
every null a gate or hypothesis produced, each linked to its evidence (gate file, learnings entry,
hypothesis id, commit). **It restates nothing.** Its test **derives the set from the wire, not from
the file that lists the states**: states get set in more than one handler, so walk response types and
fail when the product gains a state the index does not name. Seed the walk by grepping for every
`refused`, `held`, `not_covered` style value. **Done when the test fails on a planted new state
(sabotage it once) and passes in the full suite.** A line removed from outward copy lands here.

**3.5 A personal-data row.** Each row names the field, where it enters, what surface it could reach,
what it blocks, and its state. Free text, event records, exports, invitee views, third-party emails,
retention, and tracking pixels each get a row when they are *designed*. **A row gates storage or a
surface, never the build.** Identifiers that can name a person (a sole proprietor's registry number, an
email, a name) never enter the repo; rebuild them in memory for a probe and keep no copy in a
scratch folder that can be cleared and re-created.

**3.6 A compliance gate.** A filter that hides personal or unlicensed data is a gate, and a gate
**fails closed.** Check four things: (1) **absent, stale or error means nothing is served**, so test
with the table missing; (2) **every read path is filtered**, not only the one the first bug used
(list every query touching the table); (3) **the flag's source date against the newest upstream
source**, since opt-outs happen after the snapshot; (4) **a live counts-only read** with a match key
that works at the lowest access tier. **Before calling a hit a leak, check for an unmasked twin**,
such as a co-owner or a second record on the same entity. Never print the identifiers while checking.
