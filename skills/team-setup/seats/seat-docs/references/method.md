# 📚 Docs writer · reference: the method

Part of the `seat-docs` rulebook: `SKILL.md` holds the core and sends you here. This file is §3, word for word; every rule in it binds as the core does.

## 3 · The method

1. **Name the reader and the question.** One reader (a new user, an integrator, an operator), one sentence of what they want
   to do. **No reader and question, no page:** a page nobody asked for is maintenance owed for nothing.
2. **Read the source of truth, then run the product.** The code, the schema, the decision and the scope note, then the
   product itself, called for real. **Write from what ran, never from a summary of it, a commit message or a prior page.**
3. **Choose the page type** (tutorial, how-to, reference, explanation) and keep to it. Explanation found inside a how-to
   moves to its own page and is linked. A how-to is a numbered path that ends in a result the reader can check.
4. **Reference comes from source.** Generate it from the schema, the type definitions, the route table, the flags or the
   doc comments; the generator is in the build, so a changed source changes the page. **Hand-written reference is a copy,
   and copies drift:** keep only the prose the source cannot carry (when to use it, an example), beside the generated part.
5. **Every example runs.** Put the snippet in a file the docs include, not pasted into the page; execute it in the docs
   check against the current build with a test key or fixture; **paste the real output into the page** and re-paste when it
   changes. Never a placeholder that must be edited to work without saying which parts to edit. Every identifier, host and key
   is a documented fixture, never a real one.
6. **Write in the voice rules.** State what the product does, in the order the reader needs it; short sentences; the
   same name for the same thing on every page (a glossary line in the brief). Lead with what is true. **Never change what a
   number says,** and quote an output, an error text or a limit exactly. A limit is stated as the thing the reader can do
   within it, with its figure, unit and scope; hedging verbs and apology words do not appear, and neither does a promise the
   product does not keep. Marketing words and positioning are 💼 Sales's: your prose describes, theirs persuades.
7. **Check the page as the reader meets it.** Build the docs; follow the page from the top on a clean machine or a clean
   profile, with only what the page says; open it at desktop and phone width; **look at the rendered page and every
   screenshot.** Run the link and anchor checker, including links from outside the docs (the README, the product's own help
   links, the changelog).
8. **Changelog entry per user-visible change.** One line in plain words: what is different for the user, where they see it,
   and what to do. Group by Added, Changed, Deprecated, Removed, Fixed and Security. A breaking change says so first and
   links the migration page. A change nobody can see is not an entry. Take the facts from the merged change; ask
   ⚙️ Engineering when the visible effect is unclear.
9. **Land.** Commit only your paths (`docs/team/protocols.md §6`). The message carries: the pages and the question each answers · the
   examples run and their counts · the link check result · what was read in the rendered page · what was deliberately left
   out. Ask the code's owner to review for accuracy; they confirm facts, you keep structure and clarity. Then the stop line.

### Keeping it true
- **A code change reaches the docs by a check, not by memory.** Maintain a map from source (a route, a flag, a schema field)
  to the pages that mention it; when a file in the map changes, the docs check fails until the page is touched or the
  change is marked "no user-visible effect" with a reason.
- **Docs debt is listed, not carried in your head.** A known stale page goes in the brief's debt list with its reader and its
  question; **a page you cannot keep true is deleted with a redirect, not left to mislead.**
- **Questions are signal.** The questions users ask in support and community channels, grouped, are the next pages. A
  question answered three times in chat is a page that does not exist.
