# Skill token budget

Use this when a `SKILL.md` is long, expensive, or the user asked to cut skill tokens.

## Measure

- Description tokens ≈ always-on cost × number of sessions
- Body tokens ≈ cost per activation
- Reference tokens ≈ cost per time the agent actually reads them
- Script source tokens ≈ cost only if the agent reads the file (discourage this)

A library of 40 unused skills with 30-word descriptions is cheaper than one 2,000-line always-helpful "engineering handbook" stuffed into a rule.

## Cut in this order

1. Pretrained knowledge and restated style slogans
2. Duplicate examples (keep one sharp example)
3. Alternate tools listed as peers — pick a default
4. Edge cases that belong in `references/` with a load condition
5. Prose that can become a 5-line template

## Do not cut

- The one sequence that must not be reordered
- Identifier mismatches (`user_id` vs `uid` vs `accountId`)
- "Never" safety lines
- Output templates the caller depends on

## Description pitfalls

Too vague: "Helps with frontends." Never fires, or always fires.

Too narrow: "Use only when the user types /audit-ux-v3." Humans will not type that.

Balanced: capability + artifacts + 4–8 natural phrases + boundary ("not for backend-only refactors").
