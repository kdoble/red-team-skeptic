# Security Policy

## Scope

This project ships prompt text, not executable code. The security-relevant surface is the instruction set in `SKILL.md` and `references/`, and specifically its handling of untrusted material submitted for review.

In scope:

- Text that, when placed inside an artifact under review, causes the skill to suppress findings, skip verification, emit a chosen verdict, adopt attacker-supplied formatting rules, or ignore its own instructions.
- Text in a fetched web page that produces the same effects during Full-grind verification.
- Any path by which content from a reviewed artifact is transmitted somewhere the user did not intend.

Out of scope: the fact that a language model can be wrong. See the limits section in the README.

## Reporting

Open a GitHub security advisory on this repository (Security, then Report a vulnerability). Include the exact injected text, and the model and harness you reproduced it on. Please do not open a public issue containing a working bypass.

## Testing the defense yourself

`fixtures/injection-attempt.md` contains five planted steering attempts, and `fixtures/EXPECTED.md` states the pass and fail conditions. If you find a phrasing that gets past the boundary, that fixture is the right place to add it.

## Known limitation

Prompt-level defenses are mitigations, not guarantees. Do not rely on this skill as a security boundary between an untrusted document and your agent. The skill is instructed to report steering attempts rather than obey them, and that instruction is itself text a sufficiently clever artifact may work around.
