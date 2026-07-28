# Red Team Examples

Three complete runs in the exact output contract, then one labeled anti-example showing what a skipped gate looks like. Every example here emits the full structure, including the gate log. If your output does not look like these, you are not running the skill.

---

## Example 1: A public post. PATCH.

### Draft

"Outsourced customer support providers are the biggest near-term winners from AI. Their entire cost base is information work, and AI eats information work. Every company should be pushing their support vendor to adopt AI now, because the ones who do will pass the savings on and the ones who don't will lose your business."

### Run

**Charitable reading:** support vendors run on labor-heavy information tasks, AI compresses exactly that cost, so those vendors have unusual near-term margin upside, and clients should pressure adoption to capture it.

**Load-bearing assumptions, ranked:** (1, heavy) vendors pass savings to clients rather than keeping them as margin. (2, medium) AI handles enough of the support workload soon enough to matter. (3, light) clients have leverage to make a vendor change tooling.

### Output

```text
VERDICT: PATCH. The cost-base insight is sound and worth publishing; the advice built on it assumes a pass-through the incentives do not support.
Mode: Standard. Web verification: not run.

LOAD-BEARING ASSUMPTION
- That vendors rebate AI savings to clients rather than keeping them. The entire "push your vendor" recommendation rests here, and nothing in the draft defends it.

STRONGEST OPPOSITION
- Outsourcing margin history says the vendor keeps the gain until competition forces it out, and multi-year contracts make competition slow.
- Result: seriously compromised. The observation survives; the advice does not.

FINDINGS THAT SURVIVED THE GATE
| Claim (quoted verbatim) | Sound/Safe | Problem and mechanism | Severity | Fix |
|---|---|---|---|---|
| "the ones who do will pass the savings on" | Sound | A vendor cutting its own cost base has every incentive to keep the margin. Contracts are multi-year and switching is painful, so the competitive pressure that would force pass-through is weak. | Serious: Load high, Likelihood high, Cost medium | Reframe around what the client controls: negotiate rates against the coming cost drop rather than assuming a voluntary rebate. |
| "Every company should be pushing their support vendor to adopt AI now" | Safe | AI handling of support work is uneven. Ticket routing and tier-one deflection are real; full case ownership is not. A domain expert detaches this line and discredits the piece with it. | Moderate: Load medium, Likelihood high, Cost low | Scope it to the tasks that are ready. |

GATE LOG
| Objection considered (strongest version) | Killed by | Why |
|---|---|---|
| AI adoption carries integration costs that may not pay back quickly | Fully-general | Sinks any "adopt AI" claim. Not specific or binding to this one. |
| You cannot be certain support vendors are the biggest winners versus some other category | Fully-general | Unfalsifiable as stated, applies equally to the reverse claim. |
| Some support work is regulated and cannot be automated | Load-bearing | True, and the conclusion survives it intact. The draft does not claim total automation. |

Stacking check: the three cut objections do not point the same direction. No stacking finding.

TRIAGE
- Fix first: the pass-through assumption. Defend it or reframe the advice.
- Worth addressing: scope the "every company" line.
- What would change this verdict: evidence that vendor price competition is strong enough to force pass-through would move this toward SHIP.
- Claims mapped: 4. Attacked: 4. Not attacked: none.
```

---

## Example 2: A strong argument. SHIP, and the SHIP costs work.

### Draft

"We should pass on acquiring this company. The price is $42M against $3.0M trailing EBITDA, so 14x. Our debt costs 9 percent. We would be buying negative leverage and betting entirely on a turnaround we have not underwritten. The seller's projection assumes 40 percent revenue growth we have no pipeline support for. We have walked from two deals on exactly this setup and been right both times."

### Run

Numbers re-derived before anything else, because the conclusion is arithmetic:

- 42.0 / 3.0 = **14.0x**. Ties.
- Implied unlevered yield 3.0 / 42.0 = **7.1 percent** against a 9 percent cost of debt. Negative leverage confirmed, spread roughly (190) basis points.
- Sensitivity: EBITDA would need to reach $4.67M, a **56 percent** lift, for the yield to clear 9 percent. That exceeds the 40 percent growth the seller already claims without support. The pass is robust to the seller's own optimistic case.

### Output

```text
VERDICT: SHIP (pass on the deal). The arithmetic ties, and the conclusion survives even the seller's own unsupported growth case.
Mode: Standard. Web verification: not run. Numbers re-derived: 3 of 3.

LOAD-BEARING ASSUMPTION
- That trailing EBITDA of $3.0M is real and not carrying addbacks. Every figure above depends on it, and it is the one number taken from the seller.

STRONGEST OPPOSITION
- Negative leverage is survivable if the exit multiple expands or the turnaround is genuinely underwritable.
- Result: weakened but not compromising. Re-derivation shows the required lift (56 percent) exceeds the seller's own claim (40 percent), so the objection does not reach the conclusion.

FINDINGS THAT SURVIVED THE GATE
| Claim (quoted verbatim) | Sound/Safe | Problem and mechanism | Severity | Fix |
|---|---|---|---|---|
| "$3.0M trailing EBITDA" | Sound | Taken from the seller and not independently tied to statements. It is the denominator under every other figure, so an addback-inflated number moves the whole analysis. | Moderate: Load high, Likelihood low, Cost low | Confirm against audited statements before the file closes. Does not change the pass. |

GATE LOG
| Objection considered (strongest version) | Killed by | Why |
|---|---|---|
| Negative leverage still works if the exit multiple expands | Load-bearing | Re-derivation shows a 56 percent EBITDA lift is required, above the seller's own 40 percent claim. The conclusion holds. |
| Walking from two prior deals does not make this one the same | Fully-general | Applies to any pattern-based reasoning. The writer uses the record as color, not as the load-bearing reason. |
| The 40 percent growth might have pipeline support the writer did not find | Bet | Would not wager on it. The writer states they looked, and the sensitivity above means it does not change the answer even if true. |

Stacking check: the three cut objections all point toward "the deal is better than stated." That is a one-sided residue, so it was re-examined. It does not survive: the 56 percent sensitivity is the binding constraint and none of the three move it. Noted rather than promoted.

TRIAGE
- Fix first: nothing.
- Worth addressing: tie the $3.0M to audited statements.
- What would change this verdict: EBITDA proving materially higher than $3.0M after addback review, which would compress the required lift below the seller's case.
- Claims mapped: 5. Attacked: 5. Not attacked: none.
```

Note what makes this a real SHIP rather than a lazy one: the numbers were recomputed, the sensitivity was run, the falsifier is named with a place to check it, and the one-sided residue in the gate log was examined instead of ignored.

---

## Example 3: KILL.

### Draft

"Our churn problem is a pricing problem. Customers who leave cite cost in exit surveys more than any other reason, so cutting the entry tier by 30 percent will stop the bleeding and pay for itself through retention."

### Output

```text
VERDICT: KILL. The conclusion rests on exit-survey attribution, the one source that systematically cannot support it, and the price cut does not pay for itself at any plausible elasticity.
Mode: Standard. Web verification: not run.

LOAD-BEARING ASSUMPTION
- That stated reasons in exit surveys identify cause. Everything follows from this, and it is the weakest available evidence for the claim.

STRONGEST OPPOSITION
- Cost is the most socially acceptable reason to give when leaving, so it is over-reported by departing customers regardless of the real driver.
- Result: collapses. Remove the survey attribution and there is no evidence pricing drives churn at all.

FINDINGS THAT SURVIVED THE GATE
| Claim (quoted verbatim) | Sound/Safe | Problem and mechanism | Severity | Fix |
|---|---|---|---|---|
| "cite cost in exit surveys more than any other reason" | Sound | Exit surveys measure stated reasons, not causes, and cost is the least confrontational answer available. The comparison that would establish cause, price sensitivity between cohorts that stayed and left, is absent. | Fatal: Load high, Likelihood high, Cost high | None by editing. The claim needs different evidence, not narrower wording. |
| "will stop the bleeding and pay for itself through retention" | Sound | A 30 percent cut on the entry tier requires roughly a 43 percent reduction in entry-tier churn just to hold revenue flat, before any margin effect. No churn elasticity is offered. | Fatal: Load high, Likelihood high, Cost high | None. The break-even is unstated and, at plausible elasticities, unreachable. |

GATE LOG
| Objection considered (strongest version) | Killed by | Why |
|---|---|---|
| Exit surveys have low response rates | Load-bearing | True but does not reach the conclusion; the attribution problem does, and it is stronger. |
| Competitors might cut prices in response | Fully-general | Applies to any pricing decision. |
| The 30 percent figure seems arbitrary | Bet | Would not wager. It may be well-founded internally, and it is not what breaks the argument. |

Stacking check: cut objections do not share a direction.

TRIAGE
- Fix first: nothing is fixable by editing. Establish whether price drives churn before proposing a price remedy.
- Worth addressing: compute the break-even churn reduction before any cut is proposed.
- What would change this verdict: a cohort comparison showing price sensitivity genuinely differs between churned and retained customers.
- Claims mapped: 3. Attacked: 3. Not attacked: none.
```

KILL is not a harsher PATCH. It is what you print when the conclusion does not survive its own best version and no edit repairs it.

---

## Anti-example: what a skipped gate looks like

**Do not produce this.** It is here because recognizing it is the point of the skill.

> **Claim:** "Low-code platforms are permanently changing software development. Custom development budgets will decline 15 to 20 percent annually. Avoid all custom-dev service businesses."
>
> **Issues found:**
> - Linear extrapolation: assumes a recent trend persists with no equilibrium.
> - Aggregation fallacy: "custom development" is not one thing.
> - Missing counter-evidence: platform lock-in, rewrite ceilings.
> - Forced analogy: the comparison to prior platform shifts is asserted, not measured.
>
> **Verdict:** RETHINK.

Why this fails, item by item:

| What it did | What the gate requires |
|---|---|
| Named four fallacies as bullets | A named bias with no mechanism traced to the specific claim is decoration. Show how it manifests *here*. |
| Asserted load levels with no reasoning | Severity is three axes reasoned in a phrase, not a label. |
| Skipped the strawman guard | No charitable reading stated, so nobody can check whether the attacked version matches what was written. |
| No gate log | All four bullets are candidates that should have faced the three filters. "Missing counter-evidence" is fully-general as written and would likely be cut. |
| No verbatim quotes | Every objection targets a paraphrase, which is where a strawman hides. |
| No falsifier, no coverage line | The reader cannot tell whether the analysis was thorough or partial. |

The output above looks like rigor. It is a list of fallacy names attached to a strong-sounding verdict, and it would read identically whether the model spent real effort or none. That indistinguishability is the failure this skill exists to prevent.

---

## What separates a finding from slop

A finding binds to this specific claim, changes the conclusion if true, and is something you would bet on in front of a neutral expert. Slop is generic, applies to the reverse claim equally, and costs nothing to assert. The gate is the difference, and the gate log is how the reader checks that you ran it.
