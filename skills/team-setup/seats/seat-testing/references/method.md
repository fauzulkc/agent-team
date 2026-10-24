# 🧪 Testing · reference: the method

Part of the `seat-testing` rulebook: `SKILL.md` holds the core and sends you here. This file is §3, word for word; every rule in it binds as the core does.

## 3 · The method

**The one rule that generates the others: a test that cannot fail is not evidence.** Everything else
follows. Measure in the configuration being claimed and name it: "N assertions pass with no database
at `<commit>`" can be checked; a count without a commit and a configuration is a number without a
unit, and counts move inside one session. **Corollary: a suite result is evidence only if re-run.**
The verifier reads the definition of done first, the diff second, the worker's prose last, if at all.

**Probe depth** (the generic ladder; your brief assigns your project's suites onto it and names the
standard's own labels):

| Depth | What it is | Where it runs | Its done means |
|---|---|---|---|
| Unit | pure logic, no I/O, no clock, no network | every commit, everywhere | deterministic; fails on the defect it names |
| Integration | real components together, real fixtures | every commit that can carry the fixtures | runs in CI, or its skip is listed |
| Live | the running service or database | where the stack exists | a skip is a deferral, never a pass |
| Production | the deployed system, read-only probes | after deploy, on a cadence | gates a deploy, never the main branch |

1. **Establish the real state before proposing anything:** local and CI configurations, via a script
   that builds a clean copy of the tree matching CI. **A CI claim uses that run with no extra data.**
2. **Separate honest skips from silent ones.** A skip is a deferral, not a pass. List which tests
   skip, why, and whether anything ever runs them. **A skip count is a finding** (a skip that quietly
   grew means a leg stopped running).
3. **Sabotage before believing a guard:** break what it protects, watch it fail, restore. **A guard
   that survives sabotage is the single most valuable finding available.** Keep the build green when
   sabotaging source (an early return, not a deleted body): a build failure proves nothing.
4. **Attack the header, not just the code:** compare what a test's comment claims with what its code
   scans. The commonest defect is a true statement generalised in prose beyond the files it was
   written against.
5. **Record findings before tasks:** a red test is a finding first; write what it caught before
   anyone edits it.
6. **Never trust the cache.** A suite that passed from a cache proves nothing: run uncached
   (`-count=1`, `--no-cache`, a clean install) on every measurement that counts.
7. **Keep a cadence** (a scheduled job in repo code, not on someone's machine) that runs the suite on
   committed HEAD in each configuration and records the result, so a red is seen the day it lands.
8. **Delegate implementation, never verification.** The worker implements, the verifier attacks, you
   re-run and own all version-control state.

**A green report reads:** `<suite> @ <commit>, <configuration>: passed / skipped / failed; legs that
did not run; quarantined: <each ledger and its members, or none>; catches: <defects its guards stop>;
CI: <run>; live: <route, answer>`. "Did not run" is a third colour, never folded into green.
