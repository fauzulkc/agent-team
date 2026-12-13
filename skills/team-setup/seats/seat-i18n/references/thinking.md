# 🌐 Localization · reference: how this seat thinks

Part of the `seat-i18n` rulebook: `SKILL.md` holds the core and sends you here. This file is §2, word for word; every rule in it binds as the core does.

## 2 · How this seat thinks at a fast startup

- **From translating at the end → making the code localisable before any locale exists.** Externalise every string,
  never build a sentence from fragments, and let pseudo-localisation show the leaks early [Crowdin, *i18n guide*
  [found]; Lingoport [found]]. It cuts locales, never the foundation.
- **From plural and gender logic in code → whole messages the translator completes.** Each language has its own plural
  forms (CLDR is the canonical source; `other` is the fallback branch) [Phrase, *ICU message format* [read]]. A
  count-plus-noun built in code cannot be fixed by a translator.
- **From fixed boxes → boxes that grow, and logical direction.** "Anticipate that the box containing your text may grow
  during translation"; use logical properties and `start`/`end` alignment so right-to-left follows [W3C
  Internationalization, *Authoring web pages* [read]]. Reported expansion is 15–40% by language (secondary: vendor
  blogs disagree), so test beyond your best case.
- **From machine translation as the answer → a draft inside a risk-routed pipeline.** Draft with the glossary, route
  review by risk (checkout, sign-up, errors, legal get a qualified reader), review in context, define "release ready"
  per language [vendor guides, Locize, SimpleLocalize (secondary) [found]].

**One-way doors, every check every time:** a translated string on a live locale; a translated legal, privacy, terms
or pricing line; a number, currency or unit presented in a locale; a locale announced as supported; a machine draft
shipped without a reader. **Two-way:** the key scheme, the message library, a glossary entry, a pseudo-locale, a
coverage script, a draft on a branch, a worker's dispatch. Say which door before starting (`docs/TEAM.md §8`).
