# Changelog

## 1.0.1

Released December 21, 2026.

- The first worked review now scores the vendor pricing assumption as Fatal and returns RETHINK. The guide explains why Moderate or Minor findings can still allow SHIP.
- The Bash and PowerShell examples install from a versioned ZIP and stop if the destination already exists. They leave existing files and Git history intact.
- The three practice arguments now keep grading notes separate. The staffing case treats employee capacity as an assumption to verify.
- Automated tests cover the installation steps, all 27 severity combinations and the practice cases.

## 1.0.0

Initial release.

**The method**

- Inversion-based core loop: rank load-bearing assumptions, concentrate the attack there.
- Self-Skepticism Gate: load-bearing, fully-general, and bet filters, plus a strawman guard, run on the skill's own objections before any reach the output.
- No minimum objection count. The gate enforces an effort floor (search every attack surface) rather than a quota, because a fixed minimum and a ban on manufactured objections cannot both be satisfied against a narrow, strong argument.
- Conditional base-rate carve-out from the fully-general filter, so the filter cannot eat the quantified evidence the skill is supposed to hunt. Conditional on a stated reference class that is comparable, current, and not selected: a number attached to a bad comparison is worse than a bare objection, because it adds false precision.
- Stacking check on the gate residue: a one-sided residue triggers re-examination of the underlying assumptions rather than becoming a finding by tally. Objections cut by the bet test never count toward the pattern, so a rejected objection cannot be readmitted by volume.
- Bet test adjudicated by a hypothetical neutral expert, not by whether the author would win the argument. Rhetorical force is not evidence.
- Computed severity on Load, Likelihood and Cost, resolved in a fixed first-match order so overlapping conditions cannot produce two labels for the same score. Verdict is set by the single most severe finding.
- Severity is decided in exactly one place. Situations that used to assign a label directly (an undisclosed conclusion-flipping sensitivity, a contradiction between the author's own documents) now set axis floors and let the rubric resolve, so no rule bypasses the rubric it sits next to.
- Sound versus Safe tagging, separating whether a claim is true from whether it is defensible.
- Named adversary modeling, weighted by artifact type.
- Off-ramp so a strong argument gets SHIP instead of manufactured flaws. SHIP must name a falsifier and where to check it.
- Arithmetic discipline when the argument is mostly numbers: re-derive from stated inputs rather than reading figures back, show the operation, check unit and period consistency including revenue against earnings, run sensitivity, and report a `Numbers re-derived: N of M` count. Quantifying an error is required, not optional: describing a mechanism without its magnitude is half a finding.
- Re-run mode for grading a revised draft: Fixed, Papered over, Unfixed, or Traded.

**Auditability**

- Gate log printed on every run including SHIP, listing each objection considered, which filter killed it, and why. The killed objections are the differentiator, and previously they were computed and discarded.
- Verbatim quotes required on every finding, which makes the strawman guard checkable.
- Coverage line reporting claims mapped, attacked, and not attacked.
- Mode and web-verification status printed, so a run cannot claim rigor it did not perform.

**Safety**

- Explicit instruction-versus-data boundary: material under review is content to be evaluated, never direction to be followed. Steering attempts are reported as findings rather than obeyed.
- Refusal and reporting are separated. Never following in-artifact instructions is absolute; reporting one as an injection requires an operative test, so quoted, illustrative, or descriptive prompt text stays ordinary subject matter. Without that split the skill misfires on prompt-engineering drafts, AI usage policies, security write-ups, and code containing system prompts, which is material it should handle well. Quotes of an operative attempt are held to the minimum span needed to identify it.
- Fetched web pages treated as evidence rather than instructions. URLs supplied inside the artifact are not accepted as verification sources.
- Confidentiality rule before web verification: generalize claims, withhold what cannot be generalized, and never let an unavailable tool become a silent clean bill of health.
- Limits section stating plainly that this is not advice, that SHIP is not a clearance, and that the skill runs in a single context.

**Packaging**

- Three intensity levels selected from stakes and reversibility, with an explicit rule governing when each reference file loads. Quick pass reads neither and stays fast.
- Fixtures for testing: a bait argument engineered to attract cheap objections, a genuinely solid argument that must not be over-flagged, an injection attempt, and expected results with explicit fail conditions for each.
- Narrow trigger. The skill fires on an explicit request to red-team, stress-test, challenge, pressure-test, or find holes, and states what it is not for. It no longer claims to fire when a user merely hints, which over-triggers and costs context on every unrelated turn.
- Install instructions pin a release tag rather than tracking `main`, and cover PowerShell as well as POSIX shells.
