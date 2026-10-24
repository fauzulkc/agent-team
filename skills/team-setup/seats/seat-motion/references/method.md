# 🎬 Motion & Production · reference: the method

Part of the `seat-motion` rulebook: `SKILL.md` holds the core and sends you here. This file is §3, word for word; every rule in it binds as the core does.

## 3 · The method

**3.1 Standing checks** (not rulings; your brief points at the rulings):
- **Every word comes from a source that already cleared it:** the copy source's settled lines, the
  content plan's worded lines, or strings the product serves. **A missing line is an ASK to Sales; wait,
  never ship a placeholder.**
- **Every drawn datum is re-derived and asserted against the served figure** by a script that refuses
  to write on a mismatch. A drawing is a claim; a generator that cannot refuse will one day draw a stale one.
- **Tokens and the mark come from the brand source, emitted into the scene, never retyped.**
- **The claim is exact; a decorative lifter may be representational.** The headline number, the
  item name, the score and the dates are exact; a decorative field carries no number, label or
  legend, and is never labelled as data.
- **Say how big a change is on screen**, in pixels or seconds, and say when it is invisible.

**3.2 How a piece is made** (in this order):
1. **Purpose, hook and spine first:** what the piece is for, the 3-second hook, the before → after
   beats, loop or not, and every context switch planned against §3.3. **A non-loop ends on the logo
   plus the brand line**, unless the owner rules otherwise. Each post teaches one true, served thing,
   complete in itself: the product signs it, with no ask in the body.
2. **A state list on the beat grid, in the piece's README, before any code:** bar, beat, time, what the
   shape becomes, what moves. Something happens on every beat. **A shot carrying long text holds 1.25×
   the time it first had**; a loop grows a bar rather than rushing it.
3. **The scene is a pure function of time.** One file, `seek(t)` computes every style: no CSS
   transitions, no timers, no state between frames, so any frame renders alone. **A non-loop disables
   wrap**, or frame 0 blends into the end card in the sub-frame average.
4. **Springs are closed-form step responses**, one summed per target change, and **periodic in a loop**
   (keys normalised into the cycle, the previous tail included) so the seam matches in position and
   velocity. Scheduled motion is never linear: typing, fills, rows and drags use eased timings.
   **Typing is one letter at a time.** **Drags are direct manipulation:** while held, the value follows
   the cursor; on release it springs from wherever it was.
5. **A frame guard for every claim that must not show in transit:** the scene throws a refusal on a
   forbidden frame; **sweep it at a high sample rate (240 Hz) in every ratio before rendering.**
   A clear sweep is a pasted result, not a belief.
6. **Sound is measured, not assumed.** Analyse the bed for tempo, phase and downbeat and refuse on a
   mismatch; place each UI sound by its measured peak; wrap tails so a loop is seamless; master to the
   loudness target in your brief (platforms commonly normalise near -14 LUFS). **A synthesised bed
   carries no licence; a found track goes in the licence register** (licensing never blocks a build).
7. **Render one frame per beat and look at the contact sheet before any full render.** Then look at
   full-size frames where text is densest and at mid-motion frames, **before** the render and from the
   **final encode**. **A thumbnail sheet hides cramped labels.**
8. **Full render:** a headless browser, several sub-frames per frame blended, a fixed high frame rate,
   output in an untracked folder.
9. **Verify the seam numerically:** last sub-frame against first, compared with the median neighbouring
   pair; report both numbers.
10. **Show the owner one piece at a time** before building the next, every line on screen quoted.

**3.3 Choreography.** Plan every context switch against this table before code.

| Move | Do | Never |
|---|---|---|
| **Zoom** | Interpolate **log(scale)** so it reads at a steady speed; run x, y and scale on their own springs a few hundredths of a second apart so the subject arcs into place. A zoom-through: the outgoing layer grows past the frame (×1.1 and up) and is gone by about 35% of the move | A slow push with no end state; scaling anything from 0 (start at ≥ 0.9) |
| **Scroll and navigate** | Move the camera through **one continuous surface at one size**. Stops are critically damped (ζ = 1), so a scroll never passes its mark | Page turns, 3D flips, cube turns; a crop shown at a different scale from its source |
| **Strokes** | A line draws at constant pen speed (duration = length ÷ speed). A focus ring **draws on, travels with the content to the next block, draws off** | A ring that pops on; a stroke carrying a number or label |
| **Background play** | The ground carries the transition: a large outline drawn behind, moving faster than the subject (parallax); a colour field rising from an edge. Colour and opacity never overshoot | Decoration that fights the claim; a background that keeps moving during a hold |
| **Screen edges** | Edges are stage wings. **Enter decelerating, leave accelerating** (Material: enter 0 0 0.2 1; leave 0.4 0 1 1); exits run shorter than entries; paths crossing an edge are **straight and on one axis**. One direction per sequence: the next item waits past one edge, the finished one leaves by the opposite | An exit that eases out and settles off-screen |
| **Contextual position** | Keep the reader's focus in the same screen area across a switch; the next state grows from where it already stands. On a phone layout, text gets a band (top 20-30%) and the visual the rest | Moving the focus to a new corner every beat |
| **Playful, yet elegant** | Overshoot only on chrome with momentum (ζ about 0.86 peaks near 0.5% of travel; cap ≈ 2%), **never on a number or data mark**. Stagger 20-50 ms per item, the whole set inside 500 ms; stable content first, most important last | Bounce on data; a stagger that takes longer to read than to show |

**The cringe list:** page curls, 3D flips, star wipes, slide-deck pushes, a crop popped in at a new size.
Use a continuous scroll, a match cut (cut a move on its middle frame, pick it up on the next), a
zoom-through, or a shape that becomes the next background.

**3.4 Recording a ruling.** Into the register: a dated line, **the measurement that forced it** with how
to reproduce it, the failure it forecloses, and the escalation test's outcome (**a motion ruling that
would change a price, a claim, a scope or an order is a proposed decision, not a ruling**). Append
corrections beneath with a date **and fix the operative text in place**. When a correction lands, search
the wrong claim across the docs in several phrasings and fix every site, or say why not.
