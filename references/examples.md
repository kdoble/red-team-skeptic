# Red Team Examples

Three complete runs in the exact output contract, then one labeled anti-example showing what a skipped gate looks like. Every example here emits the full structure, including the gate log. If your output does not look like these, you are not running the skill.

---

## Example 1: A public post. RETHINK.

### Draft

"Outsourced customer support providers are the biggest near-term winners from AI. Their entire cost base is information work, and AI eats information work. Every company should be pushing their support vendor to adopt AI now, because the ones who do will pass the savings on and the ones who don't will lose your business."

### Run

**Charitable reading:** support vendors run on labor-heavy information tasks, AI compresses exactly that cost, so those vendors have unusual near-term margin upside, and clients should pressure adoption to capture it.

**Load-bearing assumptions, ranked:** (1, heavy) vendors pass savings to clients rather than keeping them as margin. (2, medium) AI handles enough of the support workload soon enough to matter. (3, light) clients have leverage to make a vendor change tooling.

### Output

```text
VERDICT: RETHINK. The vendor can pocket the savings, so the advice to clients needs a new premise about their bargaining power.
Mode: Standard. Web verification: not run.

LOAD-BEARING ASSUMPTION
- That vendors rebate AI savings to clients rather than keeping them. The entire "push your vendor" recommendation rests here, and nothing in the draft defends it.

STRONGEST OPPOSITION
- Outsourcing margin history says the vendor keeps the gain until competition forces it out, and multi-year contracts make competition slow.
- Result: seriously compromised. The observation survives; the advice does not.

FINDINGS THAT SURVIVED THE GATE
| Claim (quoted verbatim) | Sound/Safe | Problem and mechanism | Severity | Fix |
|---|---|---|---|---|
| "the ones who do will pass the savings on" | Sound | A vendor can keep the margin. A multi-year contract and high switching costs weaken the pressure to lower prices. | Fatal: Load high, Likelihood high, Cost medium | Rebuild the advice around when clients can negotiate lower rates. Show where the contract or competing bids give them leverage. |
| "Every company should be pushing their support vendor to adopt AI now" | Safe | AI handling of support work is uneven. Ticket routing and tier-one deflection are real; full case ownership is not. A domain expert detaches this line and discredits the piece with it. | Moderate: Load medium, Likelihood high, Cost low | Scope it to the tasks that are ready. |

GATE LOG
| Objection considered (strongest version) | Killed by | Why |
|---|---|---|
| AI adoption carries integration costs that may not pay back quickly | Fully-general | Sinks any "adopt AI" claim. Not specific or binding to this one. |
| You cannot be certain support vendors are the biggest winners versus some other category | Fully-general | Unfalsifiable as stated, applies equally to the reverse claim. |
| Some support work is regulated and cannot be automated | Load-bearing | True, and the conclusion survives it intact. The draft does not claim total automation. |

Stacking check: all three cuts lean the same way, toward the draft overstating how ready AI is to absorb support work. That is a one-sided residue, so it was re-examined rather than counted. The mechanism generating all three is already promoted as the second finding, the unscoped "every company" line. No separate stacking finding.

TRIAGE
- Fix first: the pass-through assumption. Changing "will" to "might" leaves clients with no reason to push for adoption. A case for negotiating at renewal needs evidence of bargaining power.
- Worth addressing: scope the "every company" line.
- What would change this verdict: evidence that vendor price competition is strong enough to force pass-through would move this toward SHIP.
- Claims mapped: 4. Attacked: 4. Not attacked: none.
```

---

## Example 2: A strong argument. SHIP, and the SHIP costs work.

### Draft

"We should pass on acquiring this company. The price is $42M against $3.0M trailing EBITDA, so 14x. Our debt costs 9 percent. We would be buying negative leverage and betting entirely on a turnaround we have not underwritten. The seller's projection assumes 40 percent revenue growth we have no pipeline support for. We have walked from two deals on exactly this setup and been right both times."

### Run

Numbers re-derived from stated inputs before anything else, because the conclusion is arithmetic. Show the operation, not just the answer, so a reader can check each line:

- Multiple: 42.0 / 3.0 = **14.0x**. Ties with the draft.
- Unlevered yield: 3.0 / 42.0 = **7.14 percent**, against a 9 percent cost of debt. Negative leverage confirmed, spread **(186) basis points**.
- Sensitivity, the figure the draft never computed: EBITDA required for the yield to reach 9 percent is 42.0 x 0.09 = **$3.78M**, a **26 percent** lift from $3.0M.
- Unit check on the comparison the draft invites: the seller's 40 percent is **revenue** growth; the 26 percent is an **EBITDA** requirement. They are not the same quantity and cannot be compared without a margin assumption. At constant margin, 40 percent revenue growth clears a 26 percent EBITDA lift with room to spare.

That last line matters. Re-derivation does not defend the draft here; it removes a defense the draft was leaning on. The pass survives, but not for the reason a reader would assume.

### Output

```text
VERDICT: SHIP (pass on the deal). The arithmetic ties and the conclusion holds, but it rests on the absence of underwriting rather than on the deal being unreachable.
Mode: Standard. Web verification: not run. Numbers re-derived: 1 of 1 stated figure ties, plus 4 the draft omitted and this run computed.

LOAD-BEARING ASSUMPTION
- That trailing EBITDA of $3.0M is real and not carrying addbacks. Every figure above divides by it, and it is the one number taken from the seller.

STRONGEST OPPOSITION
- Negative leverage is survivable if the turnaround is real: the required EBITDA lift is only 26 percent, which the seller's own growth case would clear at constant margin.
- Result: weakened but not compromising. It defeats "the deal cannot work" but not "we have not underwritten whether it will," which is the reason the draft actually gives.

FINDINGS THAT SURVIVED THE GATE
| Claim (quoted verbatim) | Sound/Safe | Problem and mechanism | Severity | Fix |
|---|---|---|---|---|
| "betting entirely on a turnaround we have not underwritten" | Safe | Correct, and it is the only load-bearing reason here, but the draft buries it behind the leverage math. A reader who computes the 26 percent lift concludes the gap is bridgeable and reads the pass as reflexive. | Moderate: Load medium, Likelihood high, Cost low | Lead with the underwriting gap. Demote the leverage math to support. |
| "assumes 40 percent revenue growth" | Sound | Offered as the reason the turnaround is implausible, but revenue growth is not EBITDA growth. Without a margin assumption the two cannot be compared, and at constant margin the seller's case clears the requirement. | Moderate: Load medium, Likelihood high, Cost low | State the required EBITDA lift (26 percent) and say what margin assumption would be needed. |
| "$3.0M trailing EBITDA" | Sound | Taken from the seller and not tied to statements. It is the denominator under every figure, so an addback-inflated number moves the whole analysis. | Moderate: Load high, Likelihood low, Cost low | Confirm against audited statements. Does not change the pass. |

GATE LOG
| Objection considered (strongest version) | Killed by | Why |
|---|---|---|
| Walking from two prior deals does not make this one the same | Fully-general | Applies to any pattern-based reasoning. The writer uses the record as color, not as the load-bearing reason. |
| A 14x multiple is high for this asset class | Fully-general as offered | No reference class or number attached. With a stated comparable set it would qualify under the base-rate carve-out; without one it sinks any purchase equally. |
| The 9 percent cost of debt may not be the marginal rate | Bet | Would not wager. Plausible, but the sign of the spread does not flip until roughly 7.1 percent, and nothing suggests financing that cheap. |

Stacking check: the residue is not one-sided. The prior-deals objection leans toward the deal being better than stated; the 14x objection leans toward worse. The cost-of-debt objection is excluded from the pattern by rule, having been cut on the bet test. Nothing to re-examine.

TRIAGE
- Fix first: nothing blocking. Reorder so the underwriting gap leads.
- Worth addressing: the revenue-versus-EBITDA comparison, and tying the $3.0M to audited statements.
- What would change this verdict: a credible underwritten path to $3.78M EBITDA, which is a 26 percent lift and not a heroic one. That is where the file would have to be reopened.
- Claims mapped: 5. Attacked: 5. Not attacked: none.
```

Note what makes this a real SHIP rather than a lazy one. The numbers were recomputed from their inputs rather than read back, which is what surfaced the unit mismatch between revenue and EBITDA. The sensitivity the draft never ran was run. The verdict holds while the draft's stated reasoning is corrected, which is the normal shape of a good SHIP: the conclusion survives, the argument for it gets better. And the falsifier is a specific number with a place to check it, not a shrug.

---

## Example 3: KILL.

### Draft

"Our churn problem is a pricing problem. Customers who leave cite cost in exit surveys more than any other reason, so cutting the entry tier by 30 percent will stop the bleeding and pay for itself through retention."

### Output

```text
VERDICT: KILL. The conclusion rests on exit-survey attribution, the one source that systematically cannot support it, and the price cut does not pay for itself at any plausible elasticity.
Mode: Standard. Web verification: not run. Numbers re-derived: 1 of 2. The break-even was never computed by the author, so it was derived here; no churn rate is stated, so it cannot be closed.

LOAD-BEARING ASSUMPTION
- That stated reasons in exit surveys identify cause. Everything follows from this, and it is the weakest available evidence for the claim.

STRONGEST OPPOSITION
- Cost is the most socially acceptable reason to give when leaving, so it is over-reported by departing customers regardless of the real driver.
- Result: collapses. Remove the survey attribution and there is no evidence pricing drives churn at all.

FINDINGS THAT SURVIVED THE GATE
| Claim (quoted verbatim) | Sound/Safe | Problem and mechanism | Severity | Fix |
|---|---|---|---|---|
| "cite cost in exit surveys more than any other reason" | Sound | Exit surveys measure stated reasons, not causes, and cost is the least confrontational answer available. The comparison that would establish cause, price sensitivity between cohorts that stayed and left, is absent. | Fatal: Load high, Likelihood high, Cost high | None by editing. The claim needs different evidence, not narrower wording. |
| "will stop the bleeding and pay for itself through retention" | Sound | A 30 percent cut means each retained account pays 0.70x, so holding revenue flat needs 1 / 0.70 = 42.9 percent more retained accounts. Within the first year that is unreachable by retention alone at any annual churn below 30 percent, since eliminating churn entirely only multiplies retained accounts by 1 / (1 minus churn). At 20 percent churn the ceiling is 25 percent. No churn figure is offered, and "stop the bleeding" is a first-year claim. Note this break-even holds revenue flat, while "pay for itself" is a profit claim: serving 42.9 percent more accounts raises cost to serve, so the profit break-even is higher still. The generous version already fails. | Fatal: Load high, Likelihood high, Cost high | None by editing. State current entry-tier churn and compute the break-even on margin, not revenue. If annual churn is under 30 percent, the cut cannot pay for itself in year one through retention and the claim has to go. |

GATE LOG
| Objection considered (strongest version) | Killed by | Why |
|---|---|---|
| Exit surveys have low response rates | Load-bearing | True but does not reach the conclusion; the attribution problem does, and it is stronger. |
| Competitors might cut prices in response | Fully-general | Applies to any pricing decision. |
| The 30 percent figure seems arbitrary | Bet | Would not wager. It may be well-founded internally, and it is not what breaks the argument. |

Stacking check: all three cuts lean against the draft, but one was cut on the bet test and is excluded by rule. The remaining two were re-examined and trace to no mechanism beyond the attribution problem already promoted. Nothing added. On a KILL a residue leaning further against the draft cannot change the verdict anyway, which is worth saying rather than leaving the reader to assume the check was skipped.

TRIAGE
- Fix first: nothing is fixable by editing. Establish whether price drives churn before proposing a price remedy.
- Worth addressing: state current entry-tier churn and compute the break-even before any cut is proposed.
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
