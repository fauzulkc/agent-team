# 📱 Mobile engineer · reference: the method

Part of the `seat-mobile` rulebook: `SKILL.md` holds the core and sends you here. This file is §3, word for word; every rule in it binds as the core does.

## 3 · The method

1. **Name the face and the door:** a screen or state, whether it reaches a store build, and which platforms.
   **No face, no build.** A change that silently skips the other platform is a finding.
2. **Read the sources, then the wire.** The brief, every ruling it cites, and the route itself, called for
   real. **Build on the served shape, never on a summary of it.** The wire a shipped binary talks to must stay
   backward compatible for every version still in the field; ask Engineering before a change that breaks it.
3. **Check the inputs.** Words from Sales; form from Design; motion from Motion; the field from Engineering.
   **A missing input is never invented:** hold the string empty or the state absent, ask the owning seat, say so.
4. **Build the smallest slice, behind a flag when it is new.** One face, one ruled item, one commit. New
   behaviour ships dark and is turned on in steps; the flag's default is the safe state when unreachable.
   One owner per file; never edit a path a peer holds.
5. **Design for the bad moments first:** offline, slow, killed mid-write, denied permission, low storage, old
   OS, large type, the other locale. Each is a state with a test on what the reader meets (rendered text,
   role, request count, the queue after a crash). **Every guard is seen to fail by breaking the thing under
   test;** paste which sabotage turned which test red.
6. **Run the whole leg your brief names, never one file:** typecheck or analyser, tests, and the build for every
   platform the shared code touches. Paste the counts verbatim.
7. **Look on a device.** Install the release build on a simulator and on a real device from the slow end of
   the matrix; open the screen, go offline, kill the app, return. **Look at the screenshot.** Report crashes,
   failed requests, overflow in points, cold-start time and the denied-permission path.
8. **Stage the release.** The plan names the first percentage, the hold at each step, the crash and ANR
   thresholds that halt it, the flag that disables the new behaviour and the hotfix path. Hand the candidate to
   Platform; widening past the first step is a measured decision, recorded.
9. **Land and hand on.** Commit only your paths (`docs/team/protocols.md §6`); the message carries the leg and counts ·
    the sabotage line · devices and OS read · what was left out · the release it rides · the flag. Ask Design
    to review the built screen. Then the stop line.
