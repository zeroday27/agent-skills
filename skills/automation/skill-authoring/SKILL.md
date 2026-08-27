---
name: skill-authoring
description: Create, edit, and optimize Agent Skills (SKILL.md) for token efficiency, reliable triggering, and real-world reuse. Use when the user wants a new skill, to improve an existing skill, to reduce skill token cost, to fix a skill that never fires, to split or merge skills, or to follow agentskills.io progressive disclosure. Also trigger on "write a SKILL.md", "pack this workflow into a skill", or "optimize the description".
license: MIT
metadata:
  category: automation
  tags: skills,tokens,progressive-disclosure,agentskills
---

# Skill Authoring

Package a repeatable workflow as an [Agent Skill](https://agentskills.io). A skill that restates what the model already knows is a tax. A skill that captures the team's actual gotchas, commands, and output shape is leverage.

## When this is the right artifact

| Need | Use |
| --- | --- |
| Always-on constraint, a few lines | A rule, not a skill |
| Multi-step procedure, loaded only when relevant | Skill |
| Human-only dangerous action | Skill with `disable-model-invocation: true` (Cursor) or equivalent |
| Deterministic transform | Script in `scripts/`, skill explains when to run it |

If the agent already does the task well with no extra context, do not author a skill.

## Capture intent first

Answer before writing files:

1. What can the agent do after this skill that it could not do (or would do inconsistently) before?
2. Which user phrases should trigger it? Put **all** of that in `description`, not the body.
3. What is the output artifact (report path, command, patch, message)?
4. What will it get wrong without a gotcha list?

Prefer extracting from a real session: the commands that worked, the corrections the user made, the formats that mattered.

## Directory layout

```
skill-name/
├── SKILL.md              # required — name matches folder
├── README.md             # humans
├── scripts/              # optional — run, don't ingest
├── references/           # optional — load on demand
└── assets/               # optional — templates the agent copies
```

`name`: lowercase, hyphens, ≤64 chars, matches the folder, no leading/trailing/consecutive hyphens.

`description`: ≤1024 chars. What it does **and** when. Include trigger phrases. Skills under-trigger more often than they over-trigger — be specific and a little pushy. Do not hide trigger conditions in the body.

## Token budget (the actual best practice)

Progressive disclosure is how skills stay cheap:

1. **Metadata** (~name + description) — always in context for every installed skill
2. **SKILL.md body** — loaded on trigger. Target **<500 lines** and **<5000 tokens**
3. **references/, assets/** — loaded only when the body says to
4. **scripts/** — executed as black boxes; source should not be read unless `--help` is insufficient

Rules that fight this:

- Do not explain HTTP, what a PDF is, or other pretrained knowledge
- Every paragraph must pass: "Would the agent get this wrong without it?"
- Point to a reference with a **trigger**: "If the API status is not 200, read `references/errors.md`" — not "see references/"
- One coherent job per skill. Split by variant (`references/aws.md` vs `gcp.md`) rather than one mega-guide
- Default tool + escape hatch, not a menu of equals
- Imperative procedures and templates beat essays

Keep descriptions short: they are paid on **every** conversation. A 200-word description for a rarely used skill is a standing tax.

## Body structure that works

```markdown
# Title
When to use / when not (one short section if the description cannot hold the boundary).

## Procedure
Numbered steps. Checkboxes for gated workflows.

## Output
A concrete template.

## Gotchas
Environment facts that defy reasonable assumptions.

## References
Conditional links only.
```

Gotchas belong in `SKILL.md` (the agent will not know to open a file named "gotchas" until after the mistake).

For fragile ops (migrate, delete, publish), be prescriptive: exact command, no extra flags. For reviews and design, explain what to look for and why.

## Safety

Do not author skills for unauthorized access, malware, exploit development, credential theft, or surprise side effects. The folder name and description must match what the body actually does.

Never put secrets in a skill. Scripts must be non-interactive and fail clearly.

## Validate

After writing:

- `name` matches directory
- YAML frontmatter parses
- `description` has both capability and triggers
- Body <500 lines; references are one hop from `SKILL.md`
- Relative links from the skill root
- 2–3 realistic user prompts that should fire it, and one that should not

If this repo's validator is present, run `python tests/validate_skills.py`.

## Improving an existing skill

1. Read traces of real runs, not just the happy-path README
2. Add the user's corrections to Gotchas
3. Move bulk into `references/` if the body grew
4. Tighten `description` if it never fires (missing synonyms) or fires on unrelated work (too broad)
5. Promote repeated ad-hoc shell to a tested script

Read [references/token-budget.md](references/token-budget.md) when optimizing an oversized skill.
