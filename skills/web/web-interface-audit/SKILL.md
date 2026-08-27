---
name: web-interface-audit
description: Audit UI files for accessibility, interaction, performance, and UX implementation quality. Use when asked to review UI, check accessibility, audit design, review UX implementation, check WCAG, inspect focus states, forms, motion, images, or compare a site against web interface best practices. Works on React, Vue, Svelte, HTML, and CSS. Complements ux-reviewer (flows) and frontend-design (building new UI).
license: MIT
metadata:
  category: web
  tags: accessibility,ux,audit,wcag,performance
---

# Web Interface Audit

Review existing UI **code** for implementation quality. This is not a product-strategy review (`ux-reviewer`) and not a visual identity brief (`frontend-design`). It is a file-level audit: can a keyboard user complete the task, does the URL reflect state, do forms fail kindly, does motion respect the user.

If no files are named, identify the relevant UI surfaces (pages, components, CSS) from the request and audit those. Do not ask to delay the audit if the files are discoverable.

## Method

1. Read the named files (and their styles/tests if they change the finding).
2. Check every rule in [references/checklist.md](references/checklist.md).
3. Report only failures, grouped by file, in `path:line` form.
4. Skip explanation unless the fix is non-obvious.
5. Mark clean files with `✓ pass`.

Do not rewrite the product. Do not mix "add a marketing hero" into an accessibility audit. If a finding is structural (wrong screen, extra tap), note it once and point the user at `ux-reviewer`.

## Output

```text
## src/components/IconButton.tsx

src/components/IconButton.tsx:42 - icon-only button missing aria-label
src/components/IconButton.tsx:18 - outline-none with no focus-visible replacement

## src/components/Card.tsx

✓ pass
```

No preamble. No severity theater. High signal.

## Priority order when many issues exist

1. Cannot complete the task with keyboard or screen reader
2. Data loss (no unsaved-change guard, destructive action with no confirm/undo)
3. Focus trap / focus covered by sticky chrome
4. Forms: missing labels, blocked paste, errors not associated
5. Motion that ignores `prefers-reduced-motion`
6. Layout shift (images without dimensions)
7. Typography/content nits (ellipsis character, tabular nums)

## After the audit

If the user asks to fix, patch highest-priority failures first and re-audit the touched files. Do not "improve" visual design during an audit fix unless asked.
