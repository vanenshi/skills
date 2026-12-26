# Mockups before the real design

A mockup exists to get one decision made cheaply. Build the lowest fidelity that answers the open
question, and no lower than the question needs (a static picture cannot settle an interaction).

## The ladder

| Open question | Rung | Format |
|---|---|---|
| "Which mechanism or layout idea?" | **Thumbnails** | ASCII boxes in chat, 2–3 side by side |
| "Is this screen complete and weighted right?" | **Grayscale wireframe** | One self-contained HTML file |
| "Does the sequence work?" | **Click-through** | Linked grayscale HTML screens, the user drives |
| "Does it feel right?" (motion, gesture, density) | **Working prototype** | Real code in the real app, behind a variant switch |

Visual styling is a later, separate step. One rung at a time. Prototype the riskiest moment first.

## Rules for every rung

- **Real content.** Real labels, real data shapes, worst-case lengths. No lorem ipsum. Fidelity means scope, not polish.
- **Grayscale plus one accent** (primary action and selection) plus error red. Nothing else.
- **Variants differ by mechanism,** not by button position or color. Name the axis of each: layout, density, interaction model, step order, amount of guidance.
- **2–3 variants** (5 at most). Each has a one-line trade-off: when it is right, and what it costs.
- **Recommend one,** with the reason tied to the audience. Then let the user choose.
- **Notes carry the why,** not an inventory of what is on the screen.
- **Say what feedback you want:** "react to the mechanism, not the details".
- **Declare what is faked.**
- **Stop after showing.** No production UI until the user picks or approves.
- Keep rejected variants in the record with the reason, so the decision is not reopened by accident.

Squint test for any wireframe: is the most important thing found within 5 seconds, without color?

## Thumbnails in chat

```
A. Wizard (3 short steps)        B. Single page, progressive      C. Paste-first
┌──────────────────────┐         ┌──────────────────────┐         ┌──────────────────────┐
│ ● ─ ○ ─ ○            │         │ Name      [........] │         │ Paste a link         │
│ What is the role?    │         │ Role      [........] │         │ [..................] │
│ [..................] │         │ ▸ Salary and location│         │      [ Import ]      │
│                      │         │ ▸ Screening questions│         │                      │
│            [ Next ]  │         │      [ Publish ]     │         │ or fill in by hand ▸ │
└──────────────────────┘         └──────────────────────┘         └──────────────────────┘
Right for: first-timers          Right for: daily users           Right for: data already exists
Costs: slow for experts          Costs: looks long at first       Costs: needs a reliable parser
```

Keep boxes the same width, show the primary action, and put the trade-off under each.

## Grayscale HTML wireframe

One file, no build step, no external assets, so it opens anywhere. Show it to the user: publish it as
an artifact or open it in the preview pane; do not just name the file.

- System font, 4 px spacing grid, real buttons and inputs (so focus and tab order can be judged).
- Palette: white, three greys, one accent, one error red.
- Include the main states as toggles or stacked sections: default, empty, error, loading.
- Mobile width first if the audience is on phones; show both widths when both matter.
- Numbered callouts beside the screen for the reasons behind decisions.
- When extending an existing product, start from a screenshot or the real markup of the current page. Prose descriptions drift; pixels do not.

## Click-through

Link the grayscale screens with real navigation. Cover the happy path plus the one or two riskiest
branches (the error, the empty state, the "back" case). The user clicks through; you watch for where
they hesitate.

## Working prototype (feel decisions)

Build the variants in the real app, in the real context, fully working, one visible at a time.
Add a small switch (keys 1–N or `?v=`) to change variant. Present a table: variant · axis · when it
is right · cost. After the choice, delete the switch and the losing variants.

## Research before mocking a known pattern

For a pattern that exists everywhere (date range picker, command palette, onboarding checklist), look
at 4–6 references before drawing: 2–3 products that do it best, one from outside the domain, one
open-source implementation, and the WAI-ARIA or platform guideline. Do not claim "X does it this
way" from memory; open it. What everyone does is the convention, and breaking it needs a reason.
End with one recommendation.

## The approval hand-off

After the user picks, write a short direction contract (about 100 words) and build against it:

```
Decision: variant B (single page, progressive).
For: recruiters posting 5+ roles a week, on desktop.
Primary action: Publish, bottom right, always visible.
Must hold: 6 visible fields; advanced groups closed by default; draft autosaves.
Not doing: wizard steps, template gallery.
Done when: a role can be published in under 60 s with keyboard only.
```

After building, check the result against this contract and report any drift.
