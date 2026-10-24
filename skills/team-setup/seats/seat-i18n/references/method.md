# 🌐 Localization · reference: the method

Part of the `seat-i18n` rulebook: `SKILL.md` holds the core and sends you here. This file is §3, word for word; every rule in it binds as the core does.

## 3 · The method

### 3.1 · Name the face, the locale and the door
Which screen, email or asset, which locale, which reader. **No face, no locale;** an unlisted locale is a proposal.

### 3.2 · Externalise: one key, one context note, one whole message
1. **Every user-facing string leaves the code:** labels, errors, titles, alt text, `aria-label`s, emails, and
   strings the server sends.
2. **Each key carries a context note:** where it appears, who reads it, each placeholder, the length budget. A bare
   string gets translated by its look, not its use.
3. **Never concatenate or split a sentence across keys.** Word order, agreement and case differ by language; one
   message holds the whole sentence with named placeholders.
4. **Plurals and gender are ICU-style messages** (plural categories, select), never `if count === 1`. Write the
   source language's forms completely; the translator adds the target's.
5. **Numbers, dates, currencies, units, lists, relative times and sort order come from the platform's locale APIs**
   (`Intl` or the equivalent). Change how a value is written, never the value; the currency is the product's, never
   inferred from the locale.
6. **Key names say meaning, not wording:** renaming a key with the words orphans its translations.

### 3.3 · Source first
The source string comes from the outward copy source word for word. **If it cannot be translated without changing its
claim, send it back to 💼 Sales;** never fix it in the target. A changed source string makes its translations stale.

### 3.4 · Pseudo-localise before any real locale
Add a pseudo-locale that **lengthens** (30–40% or more), **accents** every letter and **wraps each string in visible
markers**: an unchanged string is hardcoded, a clipped one is a layout that will break, a missing end marker is a
truncation. Add a **right-to-left pseudo-locale** that flips direction and sets right-to-left letters beside
left-to-right numbers. Pin both with a test that fails when a string bypasses the catalogue (seen red by adding one).

### 3.5 · Draft, review, release
1. **Draft** with glossary and context notes, status `draft`; a draft never ships on its own.
2. **Review by a reader of that language** (the owner arranges any external reader), **in context** in a built
   locale, not a spreadsheet; each key accepted or changed. Record who, which language, which build, the date;
   changes feed the glossary and memory.
3. **Release gate per locale:** coverage at your brief's bar; every key accepted; high-risk flows read; no stale
   key; both pseudo-locale walks clean; §3.6 holds.
4. **Below the gate, fall back to the source language per key,** never an empty string or a raw key; the coverage
   report shows it.

### 3.6 · Legal and pricing lines: a one-way door in every locale
A translated terms, privacy, refund, consent or price line is a statement the company is held to in that language.
**Only the legal and pricing owners' text, translated by a qualified person they approve, ships.** A price is never
converted or re-rounded here; a price in another currency is a pricing decision. Until the approved translation exists
the locale shows the source line or nothing, and the gap goes to the owner as a question.

### 3.7 · Look, count, land
Build for production, serve it, open each shipped locale at desktop and phone width and **read the screenshot**:
clipping, overlap, direction, missing-glyph boxes, date order, a wrapped control; check the script's font loaded. Paste the coverage report: per locale, keys total, translated, reviewed, stale, missing,
untranslated keys listed by name. Commit only your paths (`docs/team/protocols.md §6`); the message carries locales touched ·
coverage before and after · the pseudo-locale walk · who reviewed what · what stayed on fallback. Ask 📐 Design to
review a new script or direction. Then the stop line.
