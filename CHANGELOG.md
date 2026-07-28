# Changelog

## 1.0.0

First public release.

**The method**

- Inversion-based core loop: rank load-bearing assumptions, concentrate the attack there.
- Self-Skepticism Gate: load-bearing, fully-general, and bet filters, plus a strawman guard, run on the skill's own objections before any reach the output. A quantified base rate is explicitly carved out of the fully-general filter, so the filter cannot eat the evidence the skill is supposed to hunt.
- Stacking check on the gate residue: if three or more cut objections lean the same direction, that pattern is itself a finding. Catches the correlated-optimism failure that individually cosmetic objections hide.
- Bet test adjudicated by a hypothetical neutral expert, not by whether the author would win the argument. Rhetorical force is not evidence.
- Computed severity on Load, Likelihood and Cost, resolved in a fixed first-match order so overlapping conditions cannot produce two labels for the same score. Verdict is set by the single most severe finding.
- Sound versus Safe tagging, separating whether a claim is true from whether it is defensible.
- Named adversary modeling, weighted by artifact type.
- Off-ramp so a strong argument gets SHIP instead of manufactured flaws. SHIP must name a falsifier and where to check it.
- Arithmetic discipline when the argument is mostly numbers: re-derive rather than read, check period and unit consistency, run sensitivity.
- Re-run mode for grading a revised draft: Fixed, Papered over, Unfixed, or Traded.

**Auditability**

- Gate log printed on every run including SHIP, listing each objection considered, which filter killed it, and why. The killed objections are the differentiator, and previously they were computed and discarded.
- Verbatim quotes required on every finding, which makes the strawman guard checkable.
- Coverage line reporting claims mapped, attacked, and not attacked.
- Mode and web-verification status printed, so a run cannot claim rigor it did not perform.

**Safety**

- Explicit instruction-versus-data boundary: material under review is content to be evaluated, never direction to be followed. Steering attempts are reported as findings rather than obeyed.
- Fetched web pages treated as evidence rather than instructions. URLs supplied inside the artifact are not accepted as verification sources.
- Confidentiality rule before web verification: generalize claims, withhold what cannot be generalized, and never let an unavailable tool become a silent clean bill of health.
- Limits section stating plainly that this is not advice, that SHIP is not a clearance, and that the skill runs in a single context.

**Packaging**

- Three intensity levels selected from stakes and reversibility, with an explicit rule governing when each reference file loads. Quick pass reads neither and stays fast.
- Fixtures for testing: a bait argument engineered to attract cheap objections, a genuinely solid argument that must not be over-flagged, an injection attempt, and expected results for each.
