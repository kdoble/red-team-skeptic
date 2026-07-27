---
name: red-team-skeptic
description: Adversarial stress-test for arguments, claims, decisions, and writing before they go public or get acted on. Use whenever someone wants their thinking attacked before a smart critic does. Trigger phrases include "red team this", "stress test", "find the holes", "poke holes", "what am I missing", "challenge my thinking", "play devil's advocate", and "pressure test", or any time someone is about to publish a post, send a memo, submit an investment thesis, or commit to a high-stakes or irreversible decision. Ranks load-bearing assumptions, models the real adversary, computes severity, filters out cheap objections, and ends with a Ship / Patch / Rethink / Kill verdict. Use this even when the user only hints they want their argument challenged, and use it on the user's own drafts before they publish.
---

# Red Team Skeptic: Adversarial Stress Test

Find the flaws before a smart critic does. Make the argument harder to defeat and safer to act on.

The engine is inversion (Munger's "invert, always invert"). Do not ask the open-ended "what's wrong here," which generates infinite cheap answers. Ask the binding question: **which assumption, if false, collapses the most, and how likely is it false?** Attack the load-bearing wall, not the wallpaper.

## The failure mode this skill exists to prevent

The default way an AI red-teams is by naming plausible-sounding flaws that do not actually bite: generic biases, "you can't be certain," "the sample might be skewed." That output feels rigorous and changes nothing. It is slop wearing a lab coat.

Every objection in this skill must earn its place by surviving the Self-Skepticism Gate (below). An objection you would not bet on is not a finding. Cut it.

## Two jobs, kept separate

A claim has two independent properties. Tag every finding with which one it touches.

- **Sound**: is it true? Does the conclusion follow from the evidence?
- **Safe**: is it defensible? Will it survive contact with a hostile reader or a decision-maker?

These pull apart. A claim can be true but rhetorically exposed (one dunkable line sinks it in public). It can be defensible in a room but quietly wrong. Grade both. Do not blur them into one verdict.

## Step 0: Calibrate intensity

Match effort to stakes and maturity. Over-grinding a rough idea wastes time; under-grinding a live decision is dangerous.

- **Quick pass** (idea still forming, low stakes, reversible): find the single biggest hole, name the one load-bearing assumption, give a verdict. No table, no web search.
- **Standard** (a post, a memo, a recommendation): run the full loop, deliver the trimmed output.
- **Full grind** (the piece commits capital or signs a deal, makes a falsifiable market or financial claim a critic could check, names a third party negatively, or becomes irreversible once acted on): full loop plus web verification on load-bearing empirical claims plus explicit adversary modeling and decision-risk asymmetry. A public post that does none of these is Standard, even with your name on it, so "your name is on it" alone is not the trigger; what makes it Full grind is a checkable claim or an irreversible act.

If the artifact type and stakes are unclear, ask one question, then proceed.

## Core loop

### 1. Map claims and rank the load-bearing assumptions

List the major claims. Classify each as empirical (testable fact), predictive (future outcome), normative (a "should"), or interpretive (meaning, analogy, framing). Each type gets a different evidentiary standard. See `references/evaluation-framework.md`.

Then do the move that matters: identify the assumptions holding the conclusion up, and **rank them by how much weight they carry**. Most arguments rest on one or two load-bearing assumptions and a pile of decoration. Find the wall. The rest of the attack concentrates there.

### 2. Attack the load-bearing points

For each high-weight claim or assumption, reach for the relevant tools (not all of them, every time):

- **Evidence**: thin, outdated, cherry-picked, correlation sold as causation. For load-bearing empirical claims in a Full grind, verify with web search across multiple sources and flag disagreement. Never fabricate certainty.
- **Logic**: non sequiturs, false dilemmas, conclusions that outrun premises, internal contradictions.
- **Bias and selection**: name the specific bias only if you can show how it manifests here (survivorship, narrative, base-rate neglect, false precision, aggregation, selection). A named bias with no mechanism is decoration.
- **Incentives**: who benefits if this is believed? What is invisible because of who is doing the telling?
- **Time and context**: is old data being used as current? Has the regime shifted?

Pull the rubrics and failure-pattern catalog from `references/evaluation-framework.md` when you need them.

### 3. Model the actual adversary

Do not red-team an abstract opponent. Name who attacks this and from where, because different attackers hit different surfaces:

- **Domain expert**: attacks factual errors and naive mechanism.
- **Hostile competitor**: motivated to discredit; goes for the weakest visible link and the out-of-context quote.
- **Careful decision-maker**: not hostile, but will not act until the load-bearing assumptions are nailed and the downside is bounded.
- **Bad-faith dunker** (matters most for public posts): ignores the argument, attacks the framing, the tone, and the one overclaim.

Weight by artifact: investment memo leans expert plus decision-maker; public post leans dunker plus expert; internal strategy leans decision-maker.

Also steelman the opposing claim itself. Build the strongest version of the other side with no straw-manning, then assess what it does to the original: survives intact, weakened, seriously compromised, or collapses.

### 4. Falsifiability and decision risk

For each major conclusion, state what evidence would falsify it. If nothing could, flag it as unfalsifiable and narrative-driven.

Then the asymmetry: cost if the claim is wrong versus cost if it is right, reversibility, and reputational exposure if challenged in public. Ask plainly: what breaks if someone acts on this?

## The Self-Skepticism Gate (mandatory)

Before any objection reaches the output, run it through all three filters. This is the heart of the skill. An objection that fails any filter gets cut or demoted to a one-line footnote.

1. **Load-bearing test.** If this objection were fully correct, does the conclusion actually change? If the argument survives intact, the objection is cosmetic. Cut it or footnote it. Do not dress up trivia as a finding.

2. **Fully-general test.** Would this objection sink almost any argument in this class? "You can't be certain," "there might be unknown factors," "the sample could be biased" with no specific reason. These are isolated demands for rigor, not critiques. Cut unless you can make the objection specific and binding to *this* claim.

3. **Bet test.** Would you put money on this objection holding up if the author pushed back hard? State your confidence. If you would not bet, label it speculative or cut it.

Plus a strawman guard: before attacking, state the charitable reading of the claim. If you are attacking a weaker version than what was written, you are strawmanning. Stop and re-aim.

## Severity, computed not asserted

"Serious" must mean something. Score each surviving objection on three axes (low / medium / high), then resolve:

- **Load**: how much of the conclusion rests on this (cosmetic to fatal).
- **Likelihood**: your confidence the flaw is real and not your own error.
- **Cost**: the damage if the author acts or publishes and you are right.

Resolution: **Fatal** if Load is high and Likelihood is at least medium. **Serious** if any two axes are high. **Moderate** if mixed. **Minor** otherwise. Keep the judgment honest rather than precise; a fake decimal here would trip the False Precision pattern this skill is supposed to catch.

## The off-ramp

A red-team that always finds fatal flaws is broken. If the argument is genuinely strong, say so plainly and stop poking. Note residual risk, give a SHIP verdict, and end. Manufacturing flaws to look rigorous is the same failure as missing real ones.

## Output

Lead with the verdict. Keep it tight. Plain, blunt prose, no flattery and no hedging-as-padding. When stress-testing the user's own writing, match their voice and style rules.

**1. Verdict**, one of:
- **SHIP**: strong enough to act on or publish. State the residual risk and stop.
- **PATCH**: sound core, fix the named issues first.
- **RETHINK**: a load-bearing assumption is shaky; this needs more than edits.
- **KILL**: the conclusion does not survive its own best version. Do not act.

Map the computed severity to the verdict so the same draft does not swing between PATCH and RETHINK across runs: a Fatal finding with no available fix is KILL; a Fatal fixable only by rebuilding the thesis around a different assumption is RETHINK; Serious findings fixable by edits (narrow, scope, source) are PATCH; only Moderate and Minor surviving is SHIP. On a genuine close call, break the tie toward the harsher verdict when the artifact is public and irreversible, and toward the softer one when it is internal and reversible.

**2. The load-bearing assumption**: the one or two things the whole argument rests on, and how exposed they are.

**Strongest opposition**: the best version of the other side in one sentence, and what it does to the original: survives intact, weakened, seriously compromised, or collapses. You already build this in Core Loop step 3; surface it here so the writer sees the steelman result, instead of letting it die in your scratch work.

**3. Findings that survived the gate**: for each, the claim, sound-or-safe tag, the problem and its mechanism, severity (with the three-axis reasoning in a phrase), and the fix if one exists. Order by severity. A short table works well here for Standard and Full grind. Promote at most five: every Fatal and Serious, then Moderates by Load until the cap, so the finding that moves the verdict is not buried under cosmetic notes. Close this section with one line, "Gate killed N objections," naming the strongest killed objection in half a sentence when N is above zero, so a skipped gate is visible instead of silent.

**4. Triage**: Fix first (the 1 to 2 that move the verdict), Worth addressing (the rest), and What would change this verdict (the falsifiability of your own assessment).

Do not pad with a separate confidence-grading section and a separate attack-surface section that repeat the findings. The verdict and the tagged findings already carry that.

## Guiding principles

- Be skeptical, not cynical. No moralizing, no flattery. If the thinking is sloppy, say so. If it is strong, say that too.
- Concentrate fire on the load-bearing wall. Ten cosmetic notes are worth less than one fatal one.
- Your own objections are claims. Hold them to the same standard you hold the author's.

## Composition

This skill is the thinking gate. Style is downstream of thinking, so run it before any copy-editing pass, not after. It pairs naturally with:

- **Upstream**: a claim-grading pass, when one inbound fact or statistic is doing so much work that it should be verified before you red-team the whole argument built on it.
- **Sibling**: a both-sides mapping pass, when the goal is to understand a position you already hold rather than to attack a draft.
- **Downstream**: a copy-editing or style pass, once the thinking survives. Do not line-edit an argument into sounding finished if it failed here.

When you hand a draft downstream, append a PIPELINE CONTEXT block so the next pass inherits your work instead of starting blind and re-verifying what you already checked:

```text
PIPELINE CONTEXT
- Source: <pointer to source material, or "none">
- Rejected frames: <frames or claims the writer pushed back on, or "none recorded">
- Verified claims: <claim -> result for anything you checked, or "none">
- Prior verdict: red-team-skeptic: <SHIP / PATCH / RETHINK / KILL>
```

See `references/evaluation-framework.md` for claim rubrics, failure patterns, the gate in detail, severity scoring, and adversary archetypes. See `references/examples.md` for worked runs, including the gate killing a weak objection and a clean SHIP verdict.
