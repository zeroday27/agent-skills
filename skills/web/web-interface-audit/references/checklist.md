# Web Interface Checklist

Load this file when running a `web-interface-audit`. Flag a line only when the code actually violates the rule.

## Accessibility

- Icon-only controls need `aria-label` (or visible text)
- Form controls need a `<label>` or `aria-label`
- Images need `alt` (empty `alt=""` only if decorative)
- Decorative icons: `aria-hidden="true"`
- Use `<button>` for actions, `<a>` / `<Link>` for navigation — not `<div onClick>`
- Semantic landmarks before ARIA: `header`, `nav`, `main`, `footer`
- Heading levels are hierarchical; skip link to main content on app shells
- Toasts, inline validation, and live status use `aria-live="polite"` (assertive only for urgent errors)
- Meaningful media has captions/transcripts; decorative media is hidden from AT
- Never `user-scalable=no` or `maximum-scale=1`

## Focus

- Visible `:focus-visible` ring (or equivalent) on every interactive control
- Never `outline: none` / `outline-none` without a replacement
- Prefer `:focus-visible` over `:focus` so mouse clicks stay quiet
- Sticky headers, toasts, and overlays must not cover the focused element
- Compound widgets use `:focus-within` so the group reads as one control
- Modals trap focus and restore it on close

## Forms

- Inputs have `name` and an appropriate `autocomplete`
- Correct `type` / `inputmode` (`email`, `tel`, `url`, `numeric`)
- Do not block paste
- Labels are clickable (`htmlFor` or wrapping the control)
- `spellCheck={false}` on emails, codes, usernames, one-time passwords
- Submit stays enabled until the request starts; then pending state
- Errors sit next to the field, are associated (`aria-describedby`), and focus moves to the first error
- Warn before leaving with unsaved changes
- Placeholders are examples, not labels

## Motion

- Honor `prefers-reduced-motion` (reduce or disable)
- Animate `transform` and `opacity` only
- Never `transition: all`
- Animations are interruptible
- Decorative loops stop under reduced motion
- Autoplay motion longer than ~5s next to other content needs pause/stop/hide

## Content rendering

- Long strings: `truncate`, `line-clamp`, or `break-words`
- Flex children that truncate need `min-w-0`
- Empty arrays/strings get empty states, not broken chrome
- User-generated content is assumed short, average, and very long

## Images and media

- Explicit `width` and `height` (or CSS aspect-ratio) to prevent CLS
- Below-fold: `loading="lazy"`; LCP image: `priority` / `fetchpriority="high"`
- Prefer compressed video or stills over animated GIF

## Performance

- Lists of 50+ rows: virtualize or `content-visibility`
- No layout reads in render (`getBoundingClientRect`, `offsetWidth`, etc.)
- Controlled inputs must be cheap per keystroke
- Preconnect CDN/font origins that are actually used
- Fonts: `font-display: swap` (or equivalent)

## Navigation and state

- Filters, tabs, pagination, and expanded panels belong in the URL when share/reload matters
- Real links (`<a>` / router `Link`) so open-in-new-tab works
- Destructive actions: confirm or undo — never immediate silent delete

## Touch and chrome

- `touch-action: manipulation` on tappables when double-tap zoom delay matters
- Sheets/modals: `overscroll-behavior: contain`
- Full-bleed layouts use `env(safe-area-inset-*)`
- Gesture-only actions need a tap/click and keyboard equivalent
- `autoFocus` is desktop-only and rare

## Theming and i18n

- Dark UI sets `color-scheme: dark` on `html`
- Theme-color meta matches the page background
- Dates/numbers/currency via `Intl.*`, not hardcoded locales
- Brand names and code tokens: `translate="no"` when auto-translate would mangle them

## Copy (implementation)

- Buttons name the action: "Save API key", not "Continue" / "Submit"
- Errors include the next step
- Loading copy ends with an ellipsis character (`…`)
- Tabular numbers for comparable numeric columns

## Anti-patterns (always flag)

- `div`/`span` with click handlers that should be `button`/`a`
- Icon buttons without accessible names
- Images without dimensions
- `transition: all`
- Outline removed with no focus replacement
- Hardcoded date/number formats
- Zoom disabled
- Paste blocked
