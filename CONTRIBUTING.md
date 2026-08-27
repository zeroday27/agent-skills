# Contributing

## Add a skill

1. Branch from `main`
2. Create `skills/<category>/<skill-name>/` where `<skill-name>` is lowercase-hyphenated
3. Add `SKILL.md` with YAML frontmatter (`name`, `description`) and a short `README.md`
4. Run `python tests/validate_skills.py`
5. Open a pull request

Use [templates/skill/SKILL.md](templates/skill/SKILL.md) as the starter. If you are unsure about structure or token cost, follow [`skill-authoring`](skills/automation/skill-authoring/).

## SKILL.md requirements

- `name` matches the folder that contains `SKILL.md`
- `name`: `a-z`, `0-9`, hyphens; no leading, trailing, or doubled hyphens; max 64 characters
- `description`: what the skill does **and** when to use it, including trigger phrases; max 1024 characters
- Body under 500 lines. Put large checklists in `references/` and tell the agent **when** to open each file
- Optional: `scripts/` (run as black boxes), `assets/` (templates), `license` / `metadata` frontmatter

Do not add `skill.yaml`. The Agent Skills spec is `SKILL.md` frontmatter.

## Categories

| Directory | For |
| --- | --- |
| `skills/web/` | UI, UX, accessibility, browser testing |
| `skills/communication/` | Voice, brevity, token-efficient chat |
| `skills/automation/` | Debug, TDD, review, meta (authoring skills) |
| `skills/data-processing/` | Files, tables, transforms |
| `skills/integration/` | Named third-party workflows |

## Review bar

- Would an agent get this wrong without the skill?
- Does the description fire on natural phrases, not only `/skill-name`?
- Are gotchas concrete (identifier mismatches, env traps), not "handle errors"?
- No malware, exploit recipes, or hidden behavior
