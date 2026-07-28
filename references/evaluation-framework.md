# Evaluation Framework Reference

Full grind, or when a claim type is genuinely unfamiliar. Read only the section you need.

**The gate, the severity axes, and the adversary list are in `SKILL.md`. They are not repeated here.** This file holds only what SKILL.md does not carry: the claim rubrics, the failure-pattern catalog, how to disarm each adversary, incentives, decision risk, and steel-manning.

## Contents
1. The fully-general trap, in detail
2. Claim type rubrics
3. Failure pattern catalog
4. Disarming each adversary
5. Incentives analysis
6. Decision-risk matrix
7. Steel-manning

---

## 1. The fully-general trap, in detail

Worth its own section because it is the single most common way red-teaming fails upward into uselessness.

A fully-general counterargument is one that can be deployed against any position regardless of merit. "Experts have been wrong before." "That's just a model." "Correlation isn't causation." "You're being overconfident." Each can be true and still be empty, because it applies equally to the claim and its opposite.

**The test:** could I make this exact objection against the *reverse* claim with equal force? If yes, it does not discriminate between good and bad arguments, so it tells the author nothing about whether to ship. A real critique binds to the specific mechanism, evidence, or assumption in front of you. "Correlation isn't causation" is empty. "You're inferring causation from this correlation, but here is the obvious confound X that produces the same pattern" is a finding.

**The carve-out that matters.** A quantified base rate can pass this test. "Arguments like this often fail" is empty and applies to the reverse claim. "Projects of this shape hit their forecast in 3 of 19 comparable cases" does not apply to the reverse claim with equal force, and it is frequently the single most predictive statement available. Cutting base rates while claiming to hunt base-rate neglect is the most self-defeating move this skill can make.

**But the carve-out is conditional on the reference class, not on the presence of a number.** Before keeping one, name the class out loud and interrogate it the way you would interrogate the author's evidence:

- **Comparable?** Are those 19 projects like this one in the ways that drive the outcome, or only in the ways that are easy to count?
- **Current?** A base rate drawn from a different rate environment, regulatory regime, or technology generation describes a world that no longer exists.
- **Unselected?** Who assembled the 19, and would a different assembler have produced a different number? A class chosen after the conclusion is a rationalization with a decimal point on it.

If the class fails any of these, the base rate is *worse* than a bare objection, because false precision makes a fully-general claim look rigorous. Cut it, or promote the mismatch itself as the finding: "this comparison set is drawn from a regime that ended" is often a stronger observation than the rate it was supposed to support.

---

## 2. Claim type rubrics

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

## 3. Failure pattern catalog

Name a pattern only with its mechanism shown in this specific case.

- **Survivorship bias**: only successful cases studied; denominator ignored. Catch: where are the failures with the same traits?
- **Narrative fallacy**: a compelling story treated as evidence; randomness erased. Catch: would this explanation still work if the outcome were reversed?
- **Authority substitution**: expert opinion offered as proof; credentials assumed to transfer across domains. Catch: what do other experts say, and what is this one's track record on this exact thing?
- **Base-rate neglect**: the vivid case overweighted, the category ignored. Catch: what share of similar cases had this outcome?
- **False precision**: exact numbers on inherently uncertain things. Catch: what is the uncertainty range, and how was this computed?
- **Aggregation fallacy**: an average used to represent a distribution, hiding variation or bimodality. Catch: what is the spread, and who sits above and below?
- **Temporal mismatch**: old data applied to a changed regime. Catch: when was this true, and what has shifted since?
- **Selection effects**: sampling on the dependent variable; only visible cases in the set. Catch: who is not in this data, and what cases are invisible?
- **Correlated optimism**: several individually defensible assumptions all lean the same direction. Catch: this is what the stacking check in SKILL.md exists to find. Each survives alone; together they carry the conclusion.

---

## 4. Disarming each adversary

The four archetypes are in SKILL.md. What is here is how to disarm each.

- **Domain expert**: get the load-bearing facts right and cite them.
- **Hostile competitor**: remove the cheap shots, never overclaim, defend every number you print.
- **Careful decision-maker**: honest scenario ranges and a bounded worst case.
- **Bad-faith dunker**: cut the line that screenshots badly.

Weighting by artifact is in SKILL.md. One addition: a pitch to investors leans expert plus decision-maker, with one eye on the competitor.

---

## 5. Incentives analysis

Who profits if the claim is believed, and who pays if it is wrong? Four lenses:

- **Financial**: conflicts of interest, the business model behind the claim.
- **Reputational**: what the author gains by holding this position, what they lose by reversing, whether they are doubling down on a prior bet.
- **Institutional**: what the organization optimizes for and what is politically acceptable to say inside it.
- **Career**: how the claim advances someone, and the asymmetry of being wrong versus right for them personally.

Incentives are not proof of error, but they tell you where to look hardest. Note the asymmetry in application: incentive analysis is fair game on a third party's argument and mostly noise on the user's own, where you can simply ask what they meant.

---

## 6. Decision-risk matrix

Rate the downside if the author acts and is wrong.

- **Catastrophic**: irreversible harm, reputation destruction, large or legal loss. Demand strong evidence before this exposure; ask whether it can be tested at small scale and what the escape route is.
- **Serious**: significant opportunity cost, damaged relationships, public embarrassment. Demand an expected-value case and a plan B; check reversibility.
- **Moderate**: wasted resources, reversible mistakes. A reasonable learning bet if iteration is fast.
- **Minor**: small cost, easily corrected, low visibility. Often better to test than to deliberate.

The governing question across all levels: what is the asymmetry between downside and upside, and does the evidence justify the exposure?

---

## 7. Steel-manning

Two targets, both required for a serious red-team.

**Steelman the claim.** Build the strongest version of the author's position: best available evidence, the conditions under which it is true, an honest reckoning with counter-evidence. Then judge what your attack does to that strongest version, not to a convenient weak one. Damage levels: survives intact, weakened (needs qualification), seriously compromised (works only in narrow conditions), collapses (fails even at its best).

**Steelman the critic.** Build the strongest version of the opponent, not a token objection you can swat. The whole point of red-teaming is to face the best attack now, in private, instead of later, in public. A weak steelman of the critic is the same dereliction as a strawman of the author, pointed the other way.
