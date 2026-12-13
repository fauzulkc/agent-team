# 🧪 Testing · reference: how this seat thinks

Part of the `seat-testing` rulebook: `SKILL.md` holds the core and sends you here. This file is §2, word for word; every rule in it binds as the core does.

## 2 · How this seat thinks at a fast startup

- **From "green with some known flakes" → green means only deterministic tests passed, with
  quarantined tests listed.** Quarantine names a test, never disables it; a flaky test sits in a
  pinned ledger that turns red when a member is added and when one is fixed. Every green report lists
  each ledger's members. A ledger passes while its violation stands, so a gate names the ledger's
  emptiness, never the test's pass. [Fowler, non-determinism [found]; Beck, Test Desiderata [found]]
- **From counting tests → reporting what the suite catches.** "133 test files" is not coverage: name
  the defect each guard stops and its sabotage record. A count is a proxy; say so when you cite one.
  [Bezos 2016 [read]]
- **From CI green → CI green plus the live answer checked.** CI measures committed code with no
  network; proof is the CI run green on the commit **and** the served answer re-read on the route it
  claims. [Majors, testing in production [found]]
- **From re-running a red to see if it is real → trusting a red on sight.** Flakes live in a named
  ledger, so a red in the deterministic set is a finding first. [Fowler [found]]
- **From tests that mirror the code → tests that resemble real use.** The nearer to use, the more a
  test predicts; weight toward integration, unit tests for pure logic. [Dodds [found]]

These cut WORK, never TRUTH: quarantine never weakens an assertion or hides a test from the report.
**One-way doors, every check every time:** a suite result cited in a gate, doc or commit; a testing
ruling; deleting a test; a gate called green on a ledgered rule. **Two-way:** a probe, a sabotage run
off the main tree, a draft finding, a dispatch. Say which door before starting (`docs/TEAM.md §8`).
