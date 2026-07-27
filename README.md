# Red Team Skeptic

A Claude skill that attacks your argument before a smart critic does, and refuses to hand you objections it would not bet on.

## Why this exists

Ask any model to "find the flaws in this" and you get a page of criticism that feels rigorous and changes nothing. Generic biases. "You can't be certain." "The sample might be skewed." Every one of those is technically true, applies equally to the opposite claim, and costs the model nothing to assert. It is slop wearing a lab coat.

The problem is not that the model is too soft. It is that "find problems" is an instruction a model can satisfy by manufacturing problems. Volume looks like diligence.

This skill fixes that with two moves.

**Inversion instead of open-ended criticism.** It does not ask "what's wrong here." It asks which assumption, if false, collapses the most, and how likely that is. Then it concentrates fire there. Most arguments rest on one or two load-bearing assumptions and a pile of decoration. Ten cosmetic notes are worth less than one fatal one.

**A gate every objection must survive.** The model's own objections are treated as claims and held to the same standard as the author's. Three filters, run before anything reaches you:

- **Load-bearing.** If this objection were fully correct, does the conclusion actually change? If the argument survives, it is a footnote, not a finding.
- **Fully-general.** Would this sink almost any argument in this class? "Correlation isn't causation" is empty. "You're inferring causation from this correlation, and here is the confound that produces the same pattern" is a finding.
- **Bet.** Would you wager real money this holds when the author pushes back hard? If not, label it speculative or cut it.

The output reports how many objections the gate killed, and names the strongest one it killed. A skipped gate is visible instead of silent.

## The off-ramp

A red team that always finds fatal flaws is broken. If the argument is strong, this skill says so, gives a SHIP verdict, names the residual risk, and stops. Manufacturing a flaw to look rigorous is treated as the same failure as missing a real one.

## Install

```bash
git clone <REPO-URL> .claude/skills/red-team-skeptic
```

Restart your session after install so the skill registers. It also works as a plugin skill if your setup uses a marketplace pattern, and the three markdown files can simply be pasted into any agent that reads instructions from files.

## Use it

Say any of: "red team this," "stress test this," "find the holes," "poke holes in this," "what am I missing," "challenge my thinking," "pressure test this."

It calibrates its own effort to the stakes:

- **Quick pass** for an idea still forming. One biggest hole, one load-bearing assumption, a verdict.
- **Standard** for a post, memo, or recommendation. The full loop.
- **Full grind** when the piece commits capital, makes a checkable market or financial claim, names a third party negatively, or becomes irreversible once acted on. Adds web verification on load-bearing empirical claims, explicit adversary modeling, and decision-risk asymmetry.

A public post with your name on it is not automatically Full grind. What triggers it is a checkable claim or an irreversible act.

## What you get back

```text
VERDICT: SHIP / PATCH / RETHINK / KILL, in one sentence.

LOAD-BEARING ASSUMPTION
  The one or two things the argument rests on, and how exposed they are.

STRONGEST OPPOSITION
  The best version of the other side, and what it does to the original:
  survives intact / weakened / seriously compromised / collapses.

FINDINGS THAT SURVIVED THE GATE
  At most five. Each tagged Sound (is it true) or Safe (is it defensible),
  with mechanism, computed severity, and a fix.
  Gate killed N objections.

TRIAGE
  Fix first. Worth addressing. What would change this verdict.
```

Severity is computed, not asserted. Each surviving objection is scored on Load, Likelihood, and Cost, then resolved: Fatal if Load is high and Likelihood at least medium, Serious if any two axes are high, Moderate if mixed, Minor otherwise. Severity then maps to the verdict, so the same draft does not swing between PATCH and RETHINK across runs.

## Two properties, kept separate

A claim can be true but rhetorically exposed, where one dunkable line sinks it in public. It can also be defensible in a room and quietly wrong. Every finding is tagged **Sound** or **Safe** so you know whether to fix the thinking or fix the framing. Blurring those into one verdict is how good arguments get line-edited instead of repaired.

## Files

| File | Purpose |
|---|---|
| `SKILL.md` | The skill. Core loop, the gate, severity, output contract. |
| `references/evaluation-framework.md` | Claim rubrics, the failure-pattern catalog, adversary archetypes, decision-risk matrix. Loaded on demand. |
| `references/examples.md` | Worked runs, including the gate killing a weak objection and a clean SHIP. |

The reference files load only when the run needs them, so a Quick pass stays fast.

## License

MIT. See `LICENSE`.

Created by Ken Doble.
