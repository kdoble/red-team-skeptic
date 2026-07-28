# Contributing

The useful contributions here are not code. They are cases where the skill got it wrong.

## The two failure modes

This skill can fail in opposite directions, and both matter equally:

- **Over-flagging.** It promoted a cheap objection that should have died in the gate, or returned PATCH on something genuinely sound.
- **Under-flagging.** It returned SHIP on an argument with a real load-bearing flaw, or the gate killed an objection that was correct.

A red team that cannot say "this is fine" is as broken as one that misses real flaws. Reports of the first kind are just as welcome as the second.

## Reporting a bad run

Open an issue with:

1. The draft you ran it on, or a minimal version that reproduces the behavior.
2. The output you got, including the gate log.
3. What you expected instead, and why.
4. The model and harness.

The gate log is the important part. It shows which filter made the wrong call, which is the difference between an actionable report and "it gave me a bad answer."

## Adding a fixture

The strongest contribution is a fixture. `fixtures/` holds arguments with known correct outcomes, and `fixtures/EXPECTED.md` states what a correct run does on each.

A good fixture is one where the wrong answer is tempting. A bait argument that no model would over-flag teaches nothing. Include your fixture, the expected verdict, what must be caught, and specifically what must **not** be flagged.

## Changing the skill text

Prompt changes are hard to evaluate and easy to regress, so:

- Run the change against every fixture before and after, and put both outputs in the pull request.
- Say which failure mode you are trading against. Tightening the gate reduces over-flagging and increases misses. Loosening it does the reverse. There is no free tightening.
- Keep `SKILL.md` self-sufficient for Quick pass and Standard. Anything moved into `references/` stops loading on the fast path, which is a behavior change, not a refactor.

## Style

No em dashes or en dashes. Plain language over jargon. Specific numbers over vague claims.
