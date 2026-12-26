# Simplicity: fewer buttons, shorter forms, clearer screens

Simplicity means removing obstacles between the user and their goal. It does not mean hiding
features, removing labels, or minimalism that makes people guess.

## The distill procedure

1. **Name the one goal** of the screen for the primary audience. If it is unclear, ask.
2. **Inventory** everything on it: actions, fields, choices, sections, colors, type styles, containers, repeated text.
3. **Decide for each item:**
   - **Remove**: serves no intent of this audience on this screen.
   - **Default**: the system picks; the user can change it later.
   - **Defer**: move behind progressive disclosure or to a later moment.
   - **Merge**: two things that are one decision.
   - **Demote**: keep, with less visual weight (text button, overflow menu).
   - **Keep**.
4. **Flatten** the structure: no cards inside cards; use space instead of borders and boxes.
5. **Verify:** the task is faster, still completable, and the information needed to decide is still visible. Record what was removed, why, and where it can still be reached.

Remove the underlying need when you can, not just the control. A tooltip or coach mark is an
apology for a design that did not explain itself.

## Limits

| Thing | Limit |
|---|---|
| Primary actions per view | 1 |
| Secondary actions visible | 1–2; the rest in a menu |
| Options at one decision point | ≤ 4 fine · 5–7 group or disclose · 8+ redesign |
| Top-level navigation | about 5 on mobile; group when scanning gets hard on desktop |
| Font families | ≤ 2 |
| Text sizes on a screen | 3–4 |
| Accent colors | 1 |

Experts on a daily tool can take more density than this. Density is fine when it is organized;
choice overload is not. Decide from the audience, then hold the density level across the product.

## Cognitive-load check (8 items)

1. Single focus: one thing is clearly the point of the screen.
2. Chunks of 4 or fewer.
3. Related things are grouped; unrelated things are apart.
4. Clear visual hierarchy: you can name what is seen first, second, third.
5. One thing at a time: no multitasking demanded.
6. At most 4 choices per decision.
7. Nothing to remember from an earlier screen.
8. Progressive disclosure for what is optional.

Fails: 0–1 low load · 2–3 moderate · 4+ critical.

## Hierarchy (what makes a screen feel simple)

- Name the first, second and third thing the eye should hit. Make the layout match.
- Quiet the competitors before adding emphasis. Count the bold, filled, boxed and colored elements; most should lose their emphasis.
- Button tiers: one filled (primary), outline (secondary), text (tertiary). Destructive is red text; filled red only on the final confirm.
- Labels quieter than the values they describe.
- More space between groups than inside them. Spacing from one scale: 4 8 12 16 24 32 48 64.
- Left-align by default. Center only short headings, single-action screens and empty states.
- Tabular numbers for columns and values that change.
- Tests: squint or blur (is the primary action still obvious?), grayscale (does hierarchy survive without color?).

## Forms

**Ask less**
- Only what is needed now. Everything else is asked later, in context, or never.
- Do not ask for what you have, can derive (city from postcode, card type from number), or can default.
- When a field looks nosy, say why you ask.
- Mark the minority: if most fields are required, mark the optional ones, and the reverse.

**Layout**
- One column. Two columns only for tightly related pairs (first and last name, expiry and CVC).
- Visible label above every field. Placeholder is never the label; use it only for a format example.
- Field width matches the expected content (postcode short, email long).
- Group related fields under a heading. Show only the fields relevant to earlier answers.
- Long form for a novice audience: one topic per step, with progress shown. For experts: one page.
- Form width about 300–500 px.

**Input**
- Right `type`, `inputmode` and `autocomplete` on every field. Allow paste and password managers.
- Accept any reasonable format and normalize it (spaces in card numbers, phone formats, Persian and Latin digits).
- Constrain instead of explaining: a date picker over a format rule, a select over free text. But 2–4 options are radio buttons or a segmented control, and a long list gets search, not a 200-row dropdown.
- Inputs at least 16 px text on mobile web (smaller makes iOS zoom the page).

**Validation**
- Validate on blur. Once a field has shown an error, revalidate as the user types so the error clears at once.
- Never show an error while the user is still typing a first attempt.
- Cross-field rules on submit.
- Live feedback is right for password strength and character counts.
- Keep the submit button enabled. On press, name the missing fields and focus the first one. A disabled submit with no explanation is a dead end.
- Disable submit only while the request is in flight, to stop double sends, and keep the button the same size ("Save" → "Saving…").

**Errors**
- Beside the field, in text, naming the field and the fix: "Email is missing an @".
- Keep everything the user typed. Focus the first invalid field. Announce to screen readers (`aria-invalid`, `aria-describedby`).
- Reserve the space for the error line so the layout does not jump.

**Actions**
- The button names the action: verb + object ("Publish role", not "Submit"). The success message uses the same word ("Role published").
- Show success only after the server confirms.
- Edit in place where possible. Do not open a modal for something that needs no interruption.
- Settings save on change with a visible confirmation, or have one clear Save; never a mix on one page.

## Typical "too complicated" screens and the fix

| Symptom | Fix |
|---|---|
| Toolbar with 10 equal buttons | 1 primary, 2 visible secondary, rest in an overflow menu ordered by frequency |
| Table row with 6 action icons | 1–2 inline actions for the frequent ones, a row menu for the rest, bulk actions on selection |
| Settings page with 40 switches | Remove those with a right default; group the rest by task; search if still long |
| 15-field signup | Email (or SSO) only; collect the rest when it is first needed |
| Dashboard of 12 cards | Lead with the one number or list the audience acts on; demote or remove the rest |
| Filter panel with every attribute | The 3–4 most used filters visible, "More filters" for the rest, saved filters for experts |
| Wizard with 8 steps | Remove → default → defer → merge until 3 or fewer, or a single page with disclosure |
| Modal on top of a modal | One becomes a page or an inline section |
