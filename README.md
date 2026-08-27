# Agent Skills

Curated, production-ready [Agent Skills](https://agentskills.io) for UI/UX work, token-efficient agents, and everyday engineering loops.

Each skill is a folder with a `SKILL.md` (instructions the agent loads on demand) plus a short human README. Compatible with Cursor, Claude Code, Codex CLI, Amp, OpenCode, and other spec implementations.

## Why skills instead of giant rules

Rules sit in context on every turn. Skills load **progressively**:

1. Name + description (~always)
2. `SKILL.md` body (when the task matches)
3. `references/` and `scripts/` (only when the body says so)

That is the primary token-reduction lever in this repo. Pair it with [`token-efficient`](skills/communication/token-efficient/) when chat verbosity is the problem, and [`skill-authoring`](skills/automation/skill-authoring/) when you are writing more skills.

## Catalog

### UI / UX

| Skill | Real-world job |
| --- | --- |
| [ux-reviewer](skills/web/ux-reviewer/) | Honest workflow critique from the actual screens (taps, dead ends, what to cut) |
| [frontend-design](skills/web/frontend-design/) | Distinctive visual UI — palette, type, signature — not the generic AI look |
| [web-interface-audit](skills/web/web-interface-audit/) | Accessibility, focus, forms, motion, CLS, URL state — `file:line` findings |
| [ux-writing](skills/web/ux-writing/) | Microcopy: errors, empty states, CTAs, confirmations |
| [webapp-testing](skills/web/webapp-testing/) | Click the running app (Playwright or the repo's e2e runner) |

### Token reduction

| Skill | Real-world job |
| --- | --- |
| [token-efficient](skills/communication/token-efficient/) | Compact chat + tool hygiene (search before dumping files, no tool narration) |
| [skill-authoring](skills/automation/skill-authoring/) | SKILL.md that stay under budget: short descriptions, lean bodies, on-demand refs |

### Engineering loop

| Skill | Real-world job |
| --- | --- |
| [systematic-debugging](skills/automation/systematic-debugging/) | Hypothesis, cheapest experiment, then a small patch |
| [tdd](skills/automation/tdd/) | Failing test first for a specified behavior or bug |
| [code-review](skills/automation/code-review/) | Diff/PR review: correctness and safety before nits |
| [tabular-data](skills/data-processing/tabular-data/) | CSV/JSON work in scripts so tables do not eat the context window |

## Install

Copy or clone a skill folder into an agent skills directory. Project installs are shared with the team when committed.

| Agent | Project path | User path |
| --- | --- | --- |
| Cursor | `.cursor/skills/<name>/` | `~/.cursor/skills/<name>/` |
| Claude Code | `.claude/skills/<name>/` | `~/.claude/skills/<name>/` |
| Codex CLI | `.codex/skills/<name>/` | `~/.codex/skills/<name>/` |
| Amp / OpenCode | `.agents/skills/<name>/` | `~/.agents/skills/<name>/` |

The folder name must match the `name` field in `SKILL.md`. Reload the agent after copying.

Example (Cursor, project):

```bash
cp -R skills/web/frontend-design .cursor/skills/frontend-design
```

## Repository layout

```
skills/
├── web/              # UI, UX, browser
├── communication/    # how the agent writes
├── automation/       # debug, TDD, review, skill authoring
├── data-processing/  # tables and file transforms
└── integration/      # vendor playbooks (empty on purpose)
templates/            # SKILL.md starter
tests/                # frontmatter and layout checks
```

## Quality bar

- One job per skill; trigger phrases live in `description`
- `SKILL.md` under 500 lines; bulk in `references/` with load conditions
- No secrets, no exploit content, no surprise side effects
- See [CONTRIBUTING.md](CONTRIBUTING.md) and [docs/selection.md](docs/selection.md) for why this set (and not every viral skill)

## License

[MIT](LICENSE)
