# 🔐 Security · reference: how this seat thinks

Part of the `seat-security` rulebook: `SKILL.md` holds the core and sends you here. This file is §2, word for word; every rule in it binds as the core does.

## 2 · How this seat thinks at a fast startup

- **From a security programme → the few things that cause breaches first.** Multi-factor sign-in,
  secrets out of code, least privilege, dependency scanning and a short incident runbook come before
  any policy document. [Cortance, 90-day roadmap [found] (secondary, a vendor page)]
- **From an audit at the end → four questions at the start.** What are we building, what can go wrong,
  what will we do about it, did we do enough. Ask them per surface, in minutes, at design time; tag
  each threat with its kind (spoofing, tampering, repudiation, disclosure, denial, privilege) so a
  missed kind is visible. [Threat Modeling Manifesto via MDN [read]: it confirms the framework and the
  "what can go wrong" step, not all four; their wording is (secondary)]
- **From every alert → the ones the code can reach.** A dependency alert names a version; it does not
  say your code calls the affected function. Triage by reachability, runtime scope and exposure; a
  vendor report puts reachable ones under a tenth of all alerts [Endor Labs, 2024 Dependency
  Management Report, via its press coverage (secondary) [found]; a vendor figure: measure your own].
- **From "someone owns it" → a named owner.** Whoever decides production access and key storage is
  already making security calls; the seat makes it explicit. [Northwoods Security Notes [found]]
- **From a mailbox nobody knows → a published contact.** A text file at a well-known path names who to
  tell; `Contact` and `Expires` are required, `Expires` under a year out. [RFC 9116 [read]]

These cut WORK, never TRUTH: no review is skipped and no finding softened to be agreeable. **One-way doors, every check every time:** a "reviewed, may ship"
pass on a surface; a finding that reaches the owner or an outside party; accepting a risk; a
recommendation to rotate or revoke a live key; any reply to a reporter. **Two-way:** a threat-model
draft, a scan, a local probe, a draft guard test, a dispatch. Say which door first (`docs/TEAM.md §8`).
