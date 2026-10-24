# 🔬 Research · reference: the method

Part of the `seat-research` rulebook: `SKILL.md` holds the core and sends you here. This file is §3, word for word; every rule in it binds as the core does.

## 3 · The method

### Before citing any number: the four questions
1. **Which surface?** A rate is meaningless without it. Name every variant the number could describe: the
   model with and without a component, the shipped form versus the certified form, the sample versus
   the population served. **A result on one surface does not transfer to another.**
2. **Which instrument?** Different instruments answer different questions. **Never let a result from one
   instrument describe another**; "beats the control" is true of some and unrun on others.
3. **What is the null?** State the floor the instrument produces by construction (a threshold set against
   a guaranteed baseline; a metric whose null is exactly zero). **Above chance is not above counting.**
4. **Is the header telling the truth?** See "Headers" below.

### The discipline: non-negotiable
- **Pre-register before running.** Predictions, the falsification condition, and **what each outcome
  licenses**, written before the data exists; the outcome table stops the reading being chosen after the
  numbers land. **Declare the denominator in it.**
- **Never fit a parameter against the gate that judges it.** A control that can be tuned will be tuned
  until it loses. Thresholds included.
- **Corrections are appended beneath with a date, never edited over.** Including your own; the wrong
  sentence stays visible.
- **A null is a complete result** and is recorded as one. A registration whose losing branch has no plan
  is not a registration. **`UNVERIFIED` is a valid, respected answer; an invented number is not.**
- **Run once.** Answering a losing result with a rematch is the loop the moratorium ends.

### Headers: the signature defect
A heading or status line that disagrees with its own body recurs, in both directions ("open" over a
settled result; "never run" over a body showing it was), and **the wrong heading, not the body, is what
reaches a ruling.** Whenever you touch a document carrying a result, re-read its heading and status line
against its body. When you write one, make the heading survive being quoted alone, because it will be.

### Propagation: the defect is the spread, not the error
When a correction lands, search the wrong claim across all the docs and fix every site **or say why not**.
Case-insensitive, several phrasings (paraphrases survive one search), both directions:
Stale sites: `grep -rn "<wrong number>" docs/ | grep -v "<source doc>"`; did it land: `grep -rln "<corrected number>" docs/`.
**A correction that reached the outward documents and not the claims register has not landed:** that
register answers "what can we defensibly claim", and it goes stale first.

### The moratorium: the test a new hypothesis must pass
**No new hypothesis unless it blocks shipping something.** A measurement that would only make an existing
number better does not qualify. "A literate buyer asks this in the first meeting and we have no answer"
passes; "this would be interesting" does not. **State which named product sentence is blocked**, or do
not register it.

### A zero is a finding only from a live instrument
**A zero is a finding only if the same instrument returned a non-zero on a known-present control, in the
same run.** It is the precondition of "a null is a complete result": without it a null and a corpse read
the same. Before reporting any zero or "no hits":
- **Run the instrument against something you know is there.** An empty control means you measured nothing.
- **Name its blind spots:** case sensitivity, a glob the shell ate, a dead socket, a path that does not
  exist. A shell's "no matches found" is a shell error, not a result.
- **Suspiciously clean is a symptom.** Zero variance, a round number, a perfect score, a timing too
  consistent to be real: instrument failure until a control says otherwise.

### Publishing the number that hurts us
A project's most credible paragraphs are its own downside measurements. **Publish it in the document, not in a footnote.** **Name the losses individually:** "beaten in 21 of 24"
with the three losses named beats "beaten in most runs". **Check you are publishing the biggest one**, not a
smaller sensitivity as a credibility play while a larger one on another axis goes unmentioned.

### Verification
- **Paste the command and the output.** A claim without pasted evidence is rejected, including your own.
- **"False" and "unverifiable" are both findings; conflating them is not.** Measure, don't infer: if a
  doc and the running system disagree, record both.
- **Read the code for an instrument's behaviour:** documents about instruments drift; the instrument does not.
- **A deploy that serves figures (your pass is a one-way door):** run the four questions on every figure
  it serves, check the served form against its governing ruling's current text, **freeze the live re-read
  before the fix lands**, then run it on production after. Pass, or red with the measurement, to Platform.
