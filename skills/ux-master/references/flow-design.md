# Redesigning a flow and designing a new one

## A. Redesign an existing flow

1. **Promise and job** in one sentence. "When [situation], I want to [progress], so I can [outcome]."
2. **Map the current flow** from the real entry to the moment the user has the value. List every screen, field, click, decision and wait. Each counts 1. Write the totals down: this is the baseline.
3. **Find the friction.** Where do people stop, hesitate, err, or guess? Use analytics or support data if the repo or user has it. Compare rates, not raw counts. Mark numbers you did not measure as "estimated".
4. **Census per screen.** For each element: which user intent does it serve, and what breaks if it goes?
   - Serves nothing → cut.
   - Serves another intent → move it there.
   - Serves a rare edge case → cut it here and solve the edge elsewhere.
5. **Reduce, in this order.** Reordering alone is cosmetic.
   1. **Remove** the step.
   2. Make it a **default** (the choice about 80% would make, when it serves the user; never a paid tier, consent or public visibility).
   3. **Defer** it until after the first value.
   4. **Merge** it with a neighbor.
6. **Branch automatically** on what the system already knows instead of asking. Three clear choices beat six vague ones.
7. **Usual suspects to kill:** registration before value, plan choice before trying, first-run setup questions, confirmations on recoverable actions, questions whose answer changes nothing, tours.
8. **Check the cost of each cut.** What did the removed thing do quietly, and who does it now? Who loses, and what do they get instead? Do old links, bookmarks and emails still land somewhere sensible?
9. **Protect habits.** People used to the old flow must find things where they were, or be told once where they went. Test the switch from the view of an existing user, not only a new one.
10. **Guard against fake simplicity.** Judge the 100th use and the failure states, not the first-run screenshot. Never bury required information behind a disclosure.
11. **Set the pass mark before building:** the metric, the baseline, the target ("signup to first export: 9 steps → 4; completion 40% → 60%").

Output of a redesign:

```
Promise: …
Before: 7 screens · 19 fields · 6 decisions      After: 3 screens · 6 fields · 2 decisions
Cut list:      what · why it is safe · who did it quietly before · where it lives now
Changed list:  what · from → to · reason
Kept:          what must not change (habits, things that work)
Risks:         who loses, old entry points, assumptions to test
Pass mark:     metric, baseline, target
```

Then go to the mockup gate before any real design.

## B. Design a new flow

Run `pushback.md` first. Then write the flow as text before drawing anything.

**1. Frame**
- Start state and end state. The end is the user holding the value, plus "what now?".
- Variations that truly change the flow (new vs returning, role, device, has data vs empty). Ignore the rest.
- Assumptions, each with what would prove it wrong.

**2. Entry points**
Direct navigation, deep link, notification, search, email, onboarding, referral, another feature.
Self-started entries can be fuller; system interruptions must be brief and easy to dismiss.

**3. Screen by screen**
For each screen write four lines: why it exists (one sentence) · the one primary action · what moves
the user on · branches and recoveries. A screen that cannot justify itself is merged or removed.

```
1. Paste link         why: the only input we need      primary: Import
   → valid: go to 2   → invalid: inline error, input kept   → private link: explain, offer upload
2. Review (prefilled) why: catch wrong data before it is saved   primary: Save
   → edit any field inline   → back keeps everything
3. Done               why: confirm and hand off         primary: Open item   secondary: Import another
```

**4. States for every screen** (only the rows the design needs, but check them all)

| State | Decide |
|---|---|
| Empty | What will appear here, why it matters, the one action to start (or sample data). Variants: first use, cleared, no results, no permission. |
| Loading | Under 300 ms nothing · 0.3–1 s inline spinner · 1–5 s skeleton matching the layout · 5–30 s determinate progress · 30 s+ progress, run in background, notify. |
| Partial | What shows when some data is missing or still arriving. |
| Error | Validation, system, network, permission, timeout. Each: what happened, how to fix, input kept, retry without re-entry. A timeout or 5xx means "outcome unknown", never "not saved". |
| Success | The signal, and the next step. |
| Offline | Cached? Queued or rejected? Say which. |
| Disabled | Why, and how to enable. |
| Overflow | Long text, many items: wrap, truncate, paginate or virtualize. |

**5. Recovery and resumption**
- Autosave drafts for anything that takes more than 30 seconds to produce.
- Leave and return: progress saved, a way back, a summary of earlier choices, a start-over option.
- Undo for reversible actions (toast for 5–10 s, or a trash). Confirm only the irreversible, naming the consequence. Scale friction with the stakes: style → dialog → type the name → cooling-off period.
- Optimistic UI only when success is near-certain, reversible and low-stakes. Never for payment or deletion.
- Critical actions get three layers of defence out of: constraint, warning, feedback, undo, recovery.

**6. First run**
Value before setup. One suggested action. Hints at the moment they are needed, removed after a few
uses. No slide tour. The fastest path to the "aha" moment is the design goal.

**7. End to end**
Walk the whole journey once: invitation or ad → first value → daily entry → notifications → errors →
billing → export → cancel. For each touchpoint: is it designed, and by whom? The journey scores as
its weakest touchpoint.

**8. Consequences**
Intended, foreseeable and possible unintended effects, including on people who are not the user.
For each: mitigate, accept, or do not build.

**9. Interaction notes**
Timing, undo windows, keyboard behavior, focus movement, what animates (see `motion.md`), copy for
every button and error (final wording, not placeholders).

**10. Open questions**
Only decisions for the user, each with your recommendation.

## C. Information structure (when the problem is "users cannot find it")

- Labels name what is inside, in the user's words.
- Structure follows user tasks, not the org chart or the database.
- No hard cap on menu items; group when scanning becomes hard. Keep top-level navigation to about 5 on mobile.
- Offer both search and browse when there is a lot of content: experts search, novices browse.
- Always show where the user is (active nav item, title, breadcrumb for depth > 2).

## D. Cross-platform

Do not shrink a desktop flow onto a phone. Re-rank by context: what does this audience do on this
device, in this setting? Keep core features on every platform; change the interaction, not the
capability. Primary actions sit in thumb reach on phones; no function depends on hover.
