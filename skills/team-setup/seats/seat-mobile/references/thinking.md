# 📱 Mobile engineer · reference: how this seat thinks

Part of the `seat-mobile` rulebook: `SKILL.md` holds the core and sends you here. This file is §2, word for word; every rule in it binds as the core does.

## 2 · How this seat thinks at a fast startup

- **From "deploy and fix it" → "a shipped binary can't be recalled".** The stores offer a halt, not a rollback:
  *"Users who already received the app version in your staged rollout version will remain on that version"*
  [Google Play staged rollouts help [read]]; Apple's phased release pauses for up to 30 days and anyone can still
  download the version by hand [Apple App Store Connect help (secondary, via search summary) [found]]. So ship
  small, watch, widen, and keep a **remote flag** and a minimum-version gate as the only real off switch.
- **From device-of-the-week → a stated matrix and floor.** Name the OS floor, smallest screen and slowest
  device; "works" names its row. One model can be flagged at 8% crashes with a fine average [Android vitals [read]].
- **From "the network works" → the network is the exception.** The local store is the source of truth; queue
  writes, drain them with exponential backoff [Android Developers, "Build an offline-first app" [read]], give
  each write a client-made id so a retry is idempotent, and show the user a pending, failed or lost change.
- **From "no crashes in testing" → measured bars on live users.** Crash-free users and sessions, user-perceived
  ANR rate and cold-start time. The store's hard lines are 1.09% user-perceived crashes and 0.47% ANRs overall,
  with lower discoverability and a listing warning above them, on a 28-day window [Android vitals [read]].
  Startup targets (about 2 s cold good, 3 s poor) are vendor rules of thumb (secondary): **set halt thresholds
  against your own baseline** and write them down before release.

**One-way doors, every check every time:** a build submitted to a store or a beta group outside the team; a
rollout widened past the plan; any string a customer reads (Sales's words or nothing), permission purpose
strings and store text included; a number on a screen (the wire's value, exactly); a new permission, SDK or
data collection (the privacy label changes with it); a local-database migration (users cannot downgrade it);
any request that spends a metered or paid quota; a deleted test or guard. **Two-way:** component structure,
code behind a flag that is off, a branch, a simulator probe, an internal-only test build, a worker's dispatch.
Say which door before starting (`docs/TEAM.md §8`).
