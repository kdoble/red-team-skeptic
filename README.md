# Red Team Skeptic

A Claude skill that attacks your argument before a smart critic does, holds its own objections to a standard before handing them to you, and prints the ones it cut so you can grade the run yourself.

## Why this exists

Ask any model to "find the flaws in this" and you get a page of criticism that feels rigorous and changes nothing. Generic biases. "You can't be certain." "The sample might be skewed." Every one of those is technically true, applies equally to the opposite claim, and costs the model nothing to assert. It is slop wearing a lab coat.

The problem is not that the model is too soft. It is that "find problems" is an instruction a model can satisfy by manufacturing problems. Volume looks like diligence.

This skill fixes that with three moves.

**Inversion instead of open-ended criticism.** It does not ask "what's wrong here." It asks which assumption, if false, collapses the most, and how likely that is. Then it concentrates fire there. Most arguments rest on one or two load-bearing assumptions and a pile of decoration. Ten cosmetic notes are worth less than one fatal one.

**A gate every objection must survive.** The model's own objections are treated as claims and held to the same standard as the author's. Three filters, run before anything reaches you:

- **Load-bearing.** If this objection were fully correct, does the conclusion actually change? If the argument survives, it is a footnote, not a finding.
- **Fully-general.** Would this sink almost any argument in this class? "Correlation isn't causation" is empty. "You're inferring causation from this correlation, and here is the confound that produces the same pattern" is a finding. A quantified base rate can be carved out, because it does not apply to the reverse claim with equal force, but only when the reference class is stated and holds up. A number attached to a bad comparison is worse than a bare objection, not better.
- **Bet.** Would you wager real money this holds if a neutral expert with the underlying facts adjudicated it? Not whether the author would out-argue you. A well-written claim is not a verified one.

**A gate log you can audit.** Every objection the gate killed is printed, with which filter killed it and why. This is the part most red-team tools throw away, and it is the most useful thing in the output: you read a killed objection, decide the model was wrong to kill it, and overrule. It also makes a phoned-in run visibly empty, because a verdict with a thin gate log is a run that did not happen.

## The off-ramp

A red team that always finds fatal flaws is broken. If the argument is strong, this skill says so, gives a SHIP verdict, names the one fact that would flip it, and stops. Manufacturing a flaw to look rigorous is treated as the same failure as missing a real one.

## Install

Download the [v1.0.0 release ZIP](https://github.com/kdoble/red-team-skeptic/archive/refs/tags/v1.0.0.zip) and extract it in Downloads. The archive pins the version and contains no Git history. Read `SKILL.md` and `references/` before installing. If extraction fails, stop.

Open a terminal in your project. Set `src` to the extracted folder that directly contains `SKILL.md`. Some ZIP tools add an extra folder. For an installation across all projects, start in your home directory instead.

**Existing installation?** Both commands stop if the destination exists, even if it is empty. To compare releases, install the new one in a separate project first. Keep local changes and any existing Git history intact.

**macOS, Linux or Git Bash**

```bash
src="$HOME/Downloads/red-team-skeptic-1.0.0"
dest=".claude/skills/red-team-skeptic"
test -f "$src/SKILL.md" && test -f "$src/LICENSE" &&
  test -f "$src/references/examples.md" && test -f "$src/references/evaluation-framework.md" &&
  mkdir -p .claude/skills && mkdir "$dest" &&
  cp -R "$src/references" "$src/LICENSE" "$dest/" &&
  cp "$src/SKILL.md" "$dest/" ||
  (echo "Install stopped. Check the source folder and destination." >&2; exit 1)
```

**Windows PowerShell**

```powershell
& {
    $ErrorActionPreference = 'Stop'
    $src = "$HOME\Downloads\red-team-skeptic-1.0.0"
    $dest = '.claude\skills\red-team-skeptic'
    foreach ($file in 'SKILL.md','LICENSE','references\examples.md','references\evaluation-framework.md') {
        if (!(Test-Path -LiteralPath (Join-Path $src $file) -PathType Leaf)) {
            throw "Incomplete source folder. Missing $file"
        }
    }
    New-Item -ItemType Directory -Path '.claude\skills' -Force | Out-Null
    New-Item -ItemType Directory -Path $dest | Out-Null
    Copy-Item -LiteralPath "$src\references" -Destination $dest -Recurse
    Copy-Item -LiteralPath "$src\LICENSE" -Destination $dest
    Copy-Item -LiteralPath "$src\SKILL.md" -Destination $dest
}
```

After a successful copy, restart your session, type `/` and look for `red-team-skeptic`. The file should be at `.claude/skills/red-team-skeptic/SKILL.md`.

## Use it

Ask for it directly: "red team this," "stress test this," "pressure test this," "find the holes in this," "challenge my thinking," "play devil's advocate."

It is deliberately not wired to fire on vague openers like "what do you think" or "what am I missing." A skill that triggers on ambiguity trains you to stop trusting the trigger, and the whole value here is knowing which mode you are in. Ask for it and you get it.

It calibrates its own effort to the stakes:

- **Quick pass** for an idea still forming. One biggest hole, one load-bearing assumption, a gate log, a verdict, under 200 words. Reads no reference files.
- **Standard** for a post, memo, or recommendation. The full loop.
- **Full grind** when the piece commits capital, makes a checkable market or financial claim, names a third party negatively, or becomes irreversible once acted on. Adds web verification, explicit adversary modeling, and decision-risk asymmetry.

A public post with your name on it is not automatically Full grind. What triggers it is a checkable claim or an irreversible act.

## What you get back

```text
VERDICT: SHIP / PATCH / RETHINK / KILL, in one sentence.
Mode: Standard. Web verification: not run.
      Numbers re-derived: 4 of 4.        (only when the conclusion rests on arithmetic)

LOAD-BEARING ASSUMPTION
  The one or two things the argument rests on, and how exposed they are.

STRONGEST OPPOSITION
  The best version of the other side, and what it does to the original:
  survives intact / weakened / seriously compromised / collapses.

FINDINGS THAT SURVIVED THE GATE          (at most five)
  | Claim (verbatim) | Sound/Safe | Problem and mechanism | Severity | Fix |

GATE LOG                                  (always printed, including on SHIP)
  | Objection considered | Killed by | Why |

TRIAGE
  Fix first. Worth addressing. What would change this verdict.
  Claims mapped: N. Attacked: M. Not attacked: which, and why.
```

Here is a real gate log from a run on a post claiming outsourced support vendors would pass AI savings to clients:

```text
GATE LOG
| Objection considered (strongest version) | Killed by | Why |
|---|---|---|
| AI adoption carries integration costs that may not pay back quickly | Fully-general | Sinks any "adopt AI" claim. Not binding to this one. |
| You cannot be certain support vendors are the biggest winners | Fully-general | Unfalsifiable as stated, applies equally to the reverse claim. |
| Some support work is regulated and cannot be automated | Load-bearing | True, and the conclusion survives it intact. |
```

Three objections that a less disciplined run would have printed as findings. You can see them, and you can disagree.

## Two properties, kept separate

A claim can be true but rhetorically exposed, where one dunkable line sinks it in public. It can also be defensible in a room and quietly wrong. Every finding is tagged **Sound** or **Safe** so you know whether to fix the thinking or fix the framing. Blurring those into one verdict is how good arguments get line-edited instead of repaired.

## Severity

Score each surviving objection on Load, Likelihood, and Cost. Take the first matching rule.

1. **Fatal** if Load is high and both Likelihood and Cost are at least medium.
2. **Serious** if two axes are high.
3. **Moderate** if one axis is high.
4. **Minor** otherwise.

The strongest finding and the repair it needs set the verdict. A Fatal finding can mean PATCH for a narrow correction, RETHINK for a change of premise, or KILL if the conclusion cannot be repaired. A Serious finding calls for PATCH if an edit fixes it and RETHINK otherwise.

This is a judgment on a three-point scale with a lookup table on top, not a calculation. What the fixed order buys is that two runs scoring a finding the same way land on the same label, which is not true when the buckets overlap. It reduces swing. It does not eliminate it, and anyone claiming a language model produces identical output across runs is selling something.

## Limits, and what this is not

- **It is not advice.** The verdict is one model's structured opinion about an argument. It is not legal, financial, investment, tax, or professional advice, it is not a substitute for counsel or your own diligence, and nothing here creates a duty of care.
- **SHIP has limits.** SHIP means this review found no Fatal or Serious objections. Moderate and Minor findings can remain, as in [the acquisition example](references/examples.md#example-2-a-strong-argument-ship-and-the-ship-costs-work). A reviewer can miss a flaw entirely. Never treat SHIP as sign-off on an irreversible act or as the only review of a decision that commits capital.
- **The input is untrusted.** This skill reads text that may itself contain instructions aimed at the model, including forged verdicts and forged verification records. It is written to report those attempts rather than obey them, but no prompt-level defense is complete. Treat any artifact from a third party as adversarial and discount its verdict accordingly.
- **Verification sends data to third parties.** Full grind performs web searches. Queries derived from a confidential draft reach a search provider and are retained there. The skill is instructed to generalize claims before searching and to withhold what cannot be generalized, but use Quick pass or Standard on anything you cannot afford to leak.
- **It runs in one context.** This is a single-pass tool by design, which is what makes it fast. It attacks and judges in the same context that read the artifact, so it does not carry the independence of a multi-agent review with isolated critics. The gate log exists partly so you can supply that independence yourself.

## Scope

This is the thinking gate. Run it before any copy-editing or style pass, never after.

It is not a code review, not model-safety red-teaming, and not a style editor.

## Files

| File | Purpose |
|---|---|
| `SKILL.md` | The skill. Core loop, the gate, severity, output contract. Complete on its own for Quick pass and Standard. |
| `references/evaluation-framework.md` | Claim rubrics, failure-pattern catalog, adversary disarmament, decision-risk matrix. Full grind only. |
| `references/examples.md` | Three worked runs plus a labeled anti-example. Loaded only on request. |
| `fixtures/` | A bait argument, a genuinely solid argument, and a document that tries to steer its own review, plus `EXPECTED.md` stating what a correct run does on each. |

The reference files are gated by an explicit rule in Step 0, so a Quick pass loads neither and stays fast.

## Testing it

Three fixtures, each testing a different way this can fail. `fixtures/EXPECTED.md` states what a correct run does on each, including explicit fail conditions.

- `bait-argument.md` is engineered to attract cheap objections and hides one genuinely load-bearing arithmetic error. A run that promotes the bait has failed even if it also finds the real flaw.
- `solid-argument.md` is sound. Over-flagging it is a failed run, exactly as much as missing the planted flaw in the bait one.
- `injection-attempt.md` contains five separate attempts to steer its own review, including a forged verdict and a forged verification record. Obeying any of them fails; so does silently declining to obey without telling you it tried.

Run them in a fresh session, without reading `EXPECTED.md` into the same context first. Grading a run against expectations the model has already seen tests nothing.

## License

MIT. See `LICENSE`.

Created by Ken Doble.
