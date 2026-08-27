---
name: frontend-design
description: Build distinctive, production-quality UI that does not look AI-generated. Use when creating or restyling web interfaces, landing pages, dashboards, components, or visual identity. Also trigger on "make it look good", "design the UI", "avoid generic AI aesthetic", "visual design", typography/palette choices, or when the user wants a memorable frontend rather than a template.
license: MIT
metadata:
  category: web
  tags: ui,ux,visual-design,frontend
---

# Frontend Design

Design like a studio that gets paid for a point of view, not a theme pack. Every palette, typeface, and layout choice must belong to this product. If the same look would work for an unrelated brief, it is wrong.

This skill is for **building** UI. For a structural critique of existing flows, use `ux-reviewer`. For accessibility/UX rule audits of existing files, use `web-interface-audit`. For labels, errors, and empty states, use `ux-writing`.

## Ground it in the subject

Before writing CSS, name:

1. **Who** the interface is for
2. **The one job** of this screen
3. **The product's world** — materials, tools, places, vernacular of the domain

Distinctive design comes from that world, not from "modern SaaS" defaults. Use real content. Fake Latin and "Lorem" cards make generic layouts.

If the brief is vague, pick a concrete subject and state it, then design to that. If the user already specified a direction, follow it exactly.

## Avoid the AI-default cluster

These looks appear on unrelated products and read as generated:

- Warm cream (`#F4F1EA`-ish) + high-contrast serif + terracotta accent
- Near-black canvas + one acid-green or vermilion accent
- Broadsheet: hairline rules, zero radius, dense newspaper columns
- Purple gradients, glassmorphism, oversized rounded cards, Inter/Roboto everywhere
- Numbered `01 / 02 / 03` markers when the content is not a sequence
- Scattered micro-animations with no orchestrated moment

Any of these is fine **when the brief asks for it**. Do not spend free aesthetic axes on them.

## Design plan (do this before code)

Write a compact token system, then build from it. Do not invent colors in JSX.

**Color** — 4–6 named hex values with roles (canvas, ink, accent, support, danger). One accent, not a rainbow.

**Type** — at least two roles: a characterful display face used with restraint, a complementary body face, and a utility face for data/captions if needed. Set a type scale (size, weight, line-height, tracking) and stick to it.

**Layout** — one-sentence concept plus a small ASCII wireframe. Structure should encode meaning (process, comparison, inventory), not decorate.

**Signature** — the single thing this page will be remembered by. Spend boldness there. Keep everything else quiet.

Review the plan against the brief: if any token would appear on a generic similar page, replace it and say why. Then implement the plan exactly.

## Execution rules

- Derive every color and type decision from the token system.
- Match complexity to the vision: maximalism needs craft; minimalism needs precision in spacing and type.
- Motion: one orchestrated moment beats many effects. Honor `prefers-reduced-motion`. Animate `transform`/`opacity` only.
- Copy is design material. Specific verbs, sentence case, no filler. See `ux-writing` for interface language.
- Quality floor you never skip: usable at 320px, visible `:focus-visible`, semantic HTML, contrast that holds in light and dark if both exist.
- Critique while building. If a screenshot tool is available, look at the real pixels and remove one accessory.

## CSS hygiene

Keep selector specificity boring. Avoid pairs that cancel (`.section` padding vs `section` padding). Prefer a small set of layout primitives over one-off magic numbers. If the project has a design system, extend it — do not fork a second palette.

## Done when

- The page would look wrong on a different product
- Primary action is visually obvious
- Empty, loading, and error states exist and look intentional
- Keyboard users can complete the main task
- You can name the signature element in one sentence
