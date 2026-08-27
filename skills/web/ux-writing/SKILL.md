---
name: ux-writing
description: Write and revise interface copy — labels, buttons, empty states, errors, onboarding, notifications, and confirmation text. Use when asked for microcopy, UX writing, content design, better error messages, empty states, CTA wording, or when UI text is vague, clever, or written from the system's point of view.
license: MIT
metadata:
  category: web
  tags: ux,copy,content-design,microcopy
---

# UX Writing

Words in a product exist to help someone finish a job. They are not decoration, not brand voice exercises, and not a place to apologize for the software.

Write from the user's side of the screen. Name things by what people recognize and control, never by how the system is built.

## Voice

- Active, specific, sentence case
- Second person ("your invoice"), not first person ("we have processed")
- Same word for the same action across the flow: the button **Publish** yields **Published**, not **Success**
- Plain verbs. No "leverage", "seamless", "delightful", "simply", "just"
- Clever is a last resort. Specific always beats witty
- Match the product's register, then stay there. Do not mix legal, meme, and enterprise in one screen

## Controls

| Job | Pattern | Avoid |
| --- | --- | --- |
| Primary action | Verb + object: "Save changes", "Send invite" | "Submit", "OK", "Continue" when the destination is knowable |
| Secondary | Visible alternative: "Cancel", "Keep editing" | "No thanks" on destructive dialogs |
| Toggle | State of the thing: "Email notifications" | "Enable email notification functionality" |
| Nav | Destination noun: "Billing" | "Manage your billing settings here" |

A label labels. A placeholder demonstrates a format (`acme.com`). Do not use placeholder as the only label.

## Errors

Errors do three things, in this order: what happened, why it matters if needed, what to do next.

- "Card declined. Try another card or pay with invoice." — good
- "Something went wrong." — incomplete
- "Oops! We couldn't process that 😔" — noise
- Do not blame the user ("invalid input") without saying which field and what format
- Do not dump internal codes (`E_CONN_REFUSED`) in the UI unless the audience is developers
- Keep the user's data. Never clear a form because one field failed

## Empty, loading, success

- Empty is an invitation: what to do, and a control that does it. Not "No data found"
- Loading names the wait: "Saving…" (ellipsis character). Do not invent fake progress
- Success confirms the outcome and the next step. A green check with no sentence is not enough when the user might wonder "did it actually send?"

## Confirmations and irreversible actions

Lead with the consequence, then the action.

- Title: "Delete 12 customers?"
- Body: what is lost, what is not
- Button: "Delete customers" (not "Yes")
- Offer undo for reversible deletes; confirm only when undo is impossible or costly

## Length

- Buttons: 1–4 words
- Helper text: one short sentence
- Dialogs: title + two sentences max unless the law requires more
- If legal copy is required, link out; do not paste a policy into a toast

## Checklist before shipping copy

- Would a new user know what happens when they press this?
- Does every error tell them how to continue?
- Does empty state start work, or just narrate absence?
- Are the same concepts named the same way on every screen?
- Could this sentence be cut without losing a fact? If yes, cut it
