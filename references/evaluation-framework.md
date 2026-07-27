# Evaluation Framework Reference

Pull from this file when the core loop needs detail. Read only the sections you need.

## Contents
1. The Self-Skepticism Gate (in detail)
2. The fully-general counterargument trap
3. Severity scoring
4. Adversary archetypes
5. Claim type rubrics (empirical / predictive / normative / interpretive)
6. Common failure patterns (the catalog)
7. Incentives analysis
8. Decision-risk matrix
9. Steel-manning (the claim and the critic)

---

## 1. The Self-Skepticism Gate (in detail)

A red-team's objections are themselves claims, and most first-draft objections are weak. The gate is how the skill avoids producing confident-sounding criticism that does not bite. Run every objection through all three filters before it ships.

**Filter 1, Load-bearing.** Ask: if this objection is fully correct, does the conclusion change? Trace it. If the author could concede the point and the argument still stands, the objection is cosmetic. A cosmetic objection is a footnote at most, never a finding. The most common slop is true-but-irrelevant nitpicking.

**Filter 2, Fully-general.** Ask: would this objection defeat almost any argument in this class? Markers: "you can't be certain," "there could be confounds," "the future is unknowable," "the sample might not generalize" stated with no reason specific to this case. These are isolated demands for rigor. They are unfalsifiable on the author's side and cost nothing to make, which is exactly why they are worthless. Either make the objection specific and binding to this claim, or cut it.

**Filter 3, Bet.** Ask: would I wager real money that this objection survives the author pushing back hard with their best counter? Force a confidence number. Below roughly 60 percent, the objection is speculative; label it as such or cut it. This filter catches the objection that sounds sharp but rests on your own guess.

**Strawman guard (runs first).** Before attacking, write the charitable reading of the claim in one sentence. If your attack targets a weaker or dumber version than what was actually written, you are strawmanning. Re-aim at the strongest honest reading. Assume the author is intelligent, may have information you lack, and may be using shorthand.

A finding that clears the strawman guard and all three filters is real. Everything else is noise that makes the red-team look busy.

---

## 2. The fully-general counterargument trap

Worth its own section because it is the single most common way red-teaming fails upward into uselessness.

A fully-general counterargument is one that can be deployed against any position regardless of merit. "Experts have been wrong before." "That's just a model." "Correlation isn't causation." "You're being overconfident." Each can be true and still be empty, because it applies equally to the claim and its opposite.

The test: could I make this exact objection against the *reverse* claim with equal force? If yes, the objection does not discriminate between good and bad arguments, so it tells the author nothing about whether to ship. A real critique has to bind to the specific mechanism, evidence, or assumption in front of you. "Correlation isn't causation" is empty. "You're inferring causation from this correlation, but here is the obvious confound X that produces the same pattern" is a finding.

---

## 3. Severity scoring

Score each surviving objection on three axes, low / medium / high.

- **Load**: share of the conclusion that rests on this point. Cosmetic at the low end, structural at the high end.
- **Likelihood**: confidence the flaw is real and not your own misreading or a fully-general move that slipped the gate.
- **Cost**: damage if the author acts or publishes and the flaw is real. Includes financial, reputational, and opportunity cost. Weight reversibility heavily; an irreversible mistake costs more than a reversible one of the same size.

Resolve to a label:

| Result | Condition |
|---|---|
| **Fatal** | Load high and Likelihood at least medium |
| **Serious** | Any two axes high |
| **Moderate** | Mixed (one high, rest low/medium) |
| **Minor** | None high |

Report the label with the reasoning compressed to a phrase, for example "Serious: load high, likelihood high, cost medium." Resist inventing precise percentages on inherently fuzzy judgments. False precision in a severity score is the same error the skill flags in others.

---

## 4. Adversary archetypes

Red-team against a named opponent, not an abstraction. Each attacks a different surface.

**The domain expert.** Knows the literature, the data, and the mechanism. Attacks factual errors, naive causal stories, and claims that ignore known results. Beats you on substance. Disarm by getting the load-bearing facts right and citing them.

**The hostile competitor or adversary.** Motivated to discredit you specifically. Goes for the weakest visible link, the out-of-context quote, the one number you cannot defend. Does not need to refute the whole argument, only to make it look unreliable. Disarm by removing the cheap shots and never overclaiming.

**The careful decision-maker.** Not hostile. Wants to act but will not until the load-bearing assumptions are nailed and the downside is bounded. Attacks the asymmetry and the "what if you're wrong." Disarm with honest scenario ranges and a bounded worst case.

**The bad-faith dunker.** Lives on public platforms. Ignores the argument entirely and attacks the framing, the tone, the status claim, or the single dunkable line. Cannot be reasoned with, only denied ammunition. Disarm by cutting the line that screenshots badly. Most relevant for LinkedIn and other public posts.

Weight the archetypes by artifact:
- Investment memo or deal: domain expert + careful decision-maker.
- Public post or article: dunker + domain expert.
- Internal strategy or decision: careful decision-maker.
- Pitch to investors: domain expert + careful decision-maker, with one eye on the competitor.

---

## 5. Claim type rubrics

### Empirical (testable facts)
Standards: specific sourced data, recent enough to matter, methodology and sample size visible, causation not assumed from correlation.
Red flags: "studies show" with no specifics, outdated data sold as current, cherry-picking, inputs confused with outcomes.
Ask: sample size? funding? replicated? timeframe? who is not in the data?

### Predictive (future outcomes)
Standards: conditions and timeframe specified, range acknowledged, second-order effects considered, track record of similar predictions noted.
Red flags: certainty about complex systems, linear extrapolation, fat-tail blindness, single-scenario thinking, assuming current conditions persist.
Ask: what must stay the same for this to hold? failure modes? base rate for this kind of prediction?

### Normative (value judgments, "should")
Standards: trade-offs acknowledged, whose values are being applied is stated, distributional effects considered.
Red flags: values presented as facts, ignored losers, assumed universal agreement, moral certainty on contested issues.
Ask: who wins, who loses? what is sacrificed? does it hold under a different value system?

### Interpretive (meaning, analogy, framing)
Standards: alternative readings considered, analogies tested for where they break, stories backed by data.
Red flags: narrative sold as analysis, forced analogy, retrospective sense-making, metaphor mistaken for mechanism.
Ask: what other story fits the same facts? where does the analogy break? what is left out to keep the frame intact?

---

## 6. Common failure patterns

Name a pattern only with its mechanism shown in this specific case.

- **Survivorship bias**: only successful cases studied; denominator ignored. Catch: where are the failures with the same traits?
- **Narrative fallacy**: a compelling story treated as evidence; randomness erased. Catch: would this explanation still work if the outcome were reversed?
- **Authority substitution**: expert opinion offered as proof; credentials assumed to transfer across domains. Catch: what do other experts say, and what is this one's track record on this exact thing?
- **Base-rate neglect**: the vivid case overweighted, the category ignored. Catch: what share of similar cases had this outcome?
- **False precision**: exact numbers on inherently uncertain things. Catch: what is the uncertainty range, and how was this computed?
- **Aggregation fallacy**: an average used to represent a distribution, hiding variation or bimodality. Catch: what is the spread, and who sits above and below?
- **Temporal mismatch**: old data applied to a changed regime. Catch: when was this true, and what has shifted since?
- **Selection effects**: sampling on the dependent variable; only visible cases in the set. Catch: who is not in this data, and what cases are invisible?

---

## 7. Incentives analysis

Who profits if the claim is believed, and who pays if it is wrong? Run four lenses:
- **Financial**: conflicts of interest, the business model behind the claim.
- **Reputational**: what the author gains by holding this position, what they lose by reversing, whether they are doubling down on a prior bet.
- **Institutional**: what the organization optimizes for and what is politically acceptable to say inside it.
- **Career**: how the claim advances someone, and the asymmetry of being wrong versus right for them personally.

Incentives are not proof of error, but they tell you where to look hardest.

---

## 8. Decision-risk matrix

Rate the downside if the author acts and is wrong.

- **Catastrophic**: irreversible harm, reputation destruction, large or legal loss. Demand strong evidence before this exposure; ask whether it can be tested at small scale and what the escape route is.
- **Serious**: significant opportunity cost, damaged relationships, public embarrassment. Demand an expected-value case and a plan B; check reversibility.
- **Moderate**: wasted resources, reversible mistakes. A reasonable learning bet if iteration is fast.
- **Minor**: small cost, easily corrected, low visibility. Often better to test than to deliberate.

The governing question across all levels: what is the asymmetry between downside and upside, and does the evidence justify the exposure?

---

## 9. Steel-manning

Two targets, both required for a serious red-team.

**Steelman the claim.** Build the strongest version of the author's position: best available evidence, the conditions under which it is true, an honest reckoning with counter-evidence. Then judge what your attack does to that strongest version, not to a convenient weak one. Damage levels: survives intact, weakened (needs qualification), seriously compromised (works only in narrow conditions), collapses (fails even at its best).

**Steelman the critic.** Build the strongest version of the opponent, not a token objection you can swat. The whole point of red-teaming is to face the best attack now, in private, instead of later, in public. A weak steelman of the critic is the same dereliction as a strawman of the author, pointed the other way.
