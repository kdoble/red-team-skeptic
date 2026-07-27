# Red Team Examples

The first two examples show the full method: load-bearing ranking, the gate killing a weak objection, computed severity, a named adversary, and a verdict. The later examples are raw issue-spotting demonstrations; treat their objections as candidates that still have to clear the gate.

---

## Example 1: A public post (the gate in action)

### Draft

"Outsourced customer support providers are the biggest near-term winners from AI. Their entire cost base is information work, and AI eats information work. Every company should be pushing their support vendor to adopt AI now, because the ones who do will pass the savings on and the ones who don't will lose your business."

### Run

**Charitable reading:** support vendors run on labor-heavy information tasks, AI compresses exactly that cost, so those vendors have unusual near-term margin upside, and clients should pressure adoption to capture it.

**Load-bearing assumptions, ranked:**
1. (Heavy) Vendors will *pass savings to clients* rather than keep them as margin. The whole "push your vendor" advice rests here.
2. (Medium) AI reliably handles enough of the support workload soon enough to matter near-term.
3. (Light) Clients have the leverage to make a vendor change tooling.

**Candidate objections, run through the gate:**

- *"AI adoption has integration costs and might not pay off quickly."* Fully-general test: this sinks almost any "adopt AI" claim. Not specific or binding. **Cut.**
- *"You can't be certain support vendors are the biggest winners versus some other category."* Fully-general and unfalsifiable as stated. **Cut.**
- *"The advice to 'push your vendor' assumes savings flow to the client, but a vendor that cuts its own cost base has every incentive to keep the margin, not rebate it. Contracts are multi-year and switching vendors is painful, so the competitive pressure that would force pass-through is weak."* Load: high (this is assumption 1, the spine of the advice). Likelihood: high (incentive and switching-cost logic is concrete). Cost: medium (a client acts on bad advice, wastes leverage, gets no rebate). **Survives. Severity: Serious.**
- *"'Every company should push now' ignores that AI handling of support work is uneven; tier-one deflection and ticket routing are real, but full case ownership is not."* Load: medium (qualifies the timing, not the core). Likelihood: high. Cost: low. **Survives. Severity: Moderate.**

**Adversary:** public post, so the dunker and the domain expert. The dunker screenshots "every company should be pushing their support vendor to adopt AI now" as breathless hype. The domain expert notes that vendor margin capture, not client rebate, is the historically observed pattern in outsourcing.

**Verdict: PATCH.** The core insight (support vendors sit on an information-work cost base AI compresses) is sound and worth publishing. The advice built on it is exposed.

- **Fix first:** the pass-through assumption. Either defend it (where does the competitive pressure come from?) or reframe the advice around what the client actually controls (negotiate rates against the coming cost drop, do not assume voluntary rebate).
- **Worth addressing:** soften "every company should push now" to the tasks that are actually ready, so the expert cannot pick it apart.
- **What would change the verdict:** evidence that vendor price competition is strong enough to force pass-through would upgrade the advice from PATCH toward SHIP.

---

## Example 2: A strong argument (the off-ramp)

### Draft

"We should pass on acquiring this company. The price implies 14x trailing EBITDA, our debt costs 9 percent, so we would be buying negative leverage and betting entirely on a turnaround we have not underwritten. The seller's projection assumes 40 percent revenue growth we have no pipeline support for. We have walked from two deals on exactly this setup and been right both times."

### Run

**Charitable reading:** negative leverage plus an unsupported projection plus no underwritten turnaround equals a pass, consistent with prior discipline.

**Load-bearing assumption:** that the trailing multiple and debt cost are accurate and the growth assumption is genuinely unsupported. Both are checkable and stated as the writer's own numbers.

**Candidate objections, through the gate:**
- *"Negative leverage can still work if the multiple expands at exit."* Bet test: would I wager this holds against the writer? No. The writer explicitly is not underwriting multiple expansion, which is the disciplined position. **Cut.**
- *"Past success walking from two deals doesn't guarantee this one is the same."* Fully-general; could be said of any pattern. The writer uses the track record as supporting color, not as the load-bearing reason. **Cut as a finding, footnote at most.**
- *"The 40 percent growth might have pipeline support the writer hasn't found."* Load: high if true. Likelihood: low; the writer states they looked. Could note as the one thing to confirm. **Footnote, not a finding.**

Nothing clears the gate as a real flaw. The argument is decision-ready and consistent with a stated, tested discipline.

**Verdict: SHIP (pass on the deal).** Residual risk: confirm the pipeline review was thorough before the file is closed, since that single number carries the thesis. Otherwise this needs no patching. Do not manufacture objections to look rigorous.

---

## Example 3: A market thesis (raw issue-spotting)

### Claim

"Low-code platforms are permanently changing software development. Custom development budgets will decline 15 to 20 percent annually as companies standardize. Avoid all custom-dev service businesses, focus on platform vendors."

### Candidate issues (still must pass the gate)
- **Linear extrapolation** (load high): assumes a recent adoption trend persists with no equilibrium. Base rate: prior "permanent" deaths of custom work (offshoring, frameworks, no-code v1) were overstated each time.
- **Aggregation fallacy** (load high): "custom development" is not one thing; regulated-industry integration work behaves nothing like brochure-site builds.
- **Missing counter-evidence** (load medium): platform lock-in costs, the ceiling where low-code projects get rewritten, and rising integration demand created by the platforms themselves.
- *Cut by the gate:* "budgets could go either way, the future is uncertain" is fully-general, no bite.

**Steelman counter:** some custom-dev segments are structurally impaired, others (compliance-heavy integration, performance-critical systems, platform migration work) show resilience, and platform vendors have largely priced in adoption growth. The defensible version: avoid commodity custom dev, be selective in specialized shops, treat platform vendors' risk-reward as already shifted.

**Verdict: RETHINK.** Survives only in a far narrower form. The blanket "avoid all custom-dev service businesses" is the load-bearing overclaim and it collapses.

---

## Example 4: Industry prediction (raw issue-spotting)

### Claim

"AI will displace 40 percent of knowledge workers within 5 years. Companies not aggressively adopting will be obsolete. This is the internet revolution at 10x speed."

### Candidate issues (still must pass the gate)
- **Aggregation fallacy** (load high): "knowledge workers" spans roles with wildly different substitution potential.
- **Extrapolation without mechanism** (load high): how does 40 percent happen, through what channel, on what timeline? Displacement or augmentation?
- **Forced analogy** (load medium): "10x the internet" is asserted, not measured; adoption barriers and regulation are ignored.
- *Cut by the gate:* "predictions about AI are hard" is fully-general, worthless.

**Steelman counter:** AI meaningfully changes knowledge work, with large gains in specific tasks. A defensible version: 10 to 30 percent of knowledge-work hours automated or augmented over 5 to 10 years, with heavy variation by sector and task.

**Verdict: RETHINK.** The core direction is right; every quantified claim needs major qualification before it is safe to act on or publish.

---

## What separates a finding from slop

A finding binds to this specific claim, changes the conclusion if true, and is something you would bet on. Slop is generic, would apply to the reverse claim equally, and costs nothing to assert. The gate is the difference. Run it on your own objections as ruthlessly as you run the analysis on the author's argument.
