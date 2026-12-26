# Bad patterns: detect and refuse

Two families. **Dark patterns** work against the user on purpose; refuse to build them and offer the
honest alternative. **Negligent patterns** hurt by carelessness; report and fix them.

Core test: does the person leave with a false belief about what happened or what they will pay?
That is deception. Second test: would this be fine if a journalist described it plainly?

## Dark patterns

| Pattern | How to detect it | Honest alternative |
|---|---|---|
| Confirmshaming | Decline text carries emotion ("No, I don't like saving") | Neutral "No thanks" |
| Prechecked or bundled consent | A consent box starts checked; one box covers several purposes | Unchecked, one purpose each |
| Roach motel / asymmetric effort | Count clicks to join vs to leave; accept vs reject | Same effort both ways, same visibility |
| Forced continuity | Card needed for "free"; no reminder before the first charge | No card for trial, or a clear reminder and one-click cancel |
| Hidden costs / sneak into basket | Total appears late; an item nobody added | Full price early; nothing pre-added |
| Trick questions | Double negatives; checked means "no" | Plain positive wording |
| Misdirection | Decline is small grey text; the business option looks like the only one | Equal visual weight for both |
| Fake urgency, scarcity, social proof | Timer resets on reload; "3 left" not from real data | Real data or nothing |
| Bait and switch / disguised ads | The label does not match the outcome | Label says what happens |
| Privacy zuckering | Share-everything default; privacy controls buried | Private by default |
| Nagging / permission harassment | Re-asks after "no"; interstitial on every visit | Ask once, in context, respect the answer |
| Forced registration | Account wall before any value | Value first, account when it is needed |
| Addictive loops | Endless feed with no end, streak-loss threats, autoplay chains, fake badges | Natural stopping points, user-set limits |
| Accessibility as a weapon | Cancel or unsubscribe fails by keyboard or screen reader; CAPTCHA with no alternative | Same access for every path |
| AI manipulation | Fake emotion to create guilt, hidden AI decisions, unexplained personalisation | Disclose AI, explain, let the user decide |

Severity: deception, consent tricks and fake urgency are P0. Harassment and streak pressure are P1.
Nagging is P2. Legal status of specific practices changes by country and year; do not quote a law from
memory, check it live.

When the user asks for one: name it ("This is confirmshaming"), say what it costs (trust, churn,
legal risk), and propose the honest version that serves the same business goal. Do not build the
deceptive version.

## Negligent patterns

**Flow**
- Dead ends: no next step after success, error or empty state.
- Setup before value: plan choice, long onboarding, required profile before first use.
- Re-asking data already given; collecting data "just in case".
- Confirmation dialogs on recoverable actions (use undo).
- Modal for something that needs no interruption.
- Hijacked back button; state lost on refresh or back.
- Navigation that mirrors the org chart instead of user tasks.

**Communication**
- "An error occurred" with no cause or fix. Blaming the user.
- Jargon and internal names. Two verbs for one action ("delete" and "remove").
- Silent actions: something happened and nothing showed it. Fake progress.
- Vague labels: "Resources", "Hub", "More", "Manage".

**Controls**
- Icon-only buttons without labels. Hover-only information or actions.
- Placeholder used as the label. No mark for required vs optional.
- Validation only on submit, or errors while the user is still typing.
- Disabled button with no explanation.
- Wall of equal options with no default or grouping.
- Destructive action next to a frequent one, same weight.
- A 200-item dropdown where search or type-ahead fits.

**Visual**
- No focal point; three "primary" buttons. Everything in cards, cards in cards.
- Low-contrast text, placeholder or disabled content. Color as the only signal.
- Layout that jumps as content loads.
- Decorative numbers, badges and charts that carry no decision.

**Generic "AI-made" tells** (avoid unless the brief asks): purple-to-blue gradients and gradient
text; identical icon-heading-text card grids; a big-number hero metric; tiny uppercase eyebrow labels
over every heading; one soft shadow and one radius on everything; decorative glass blur; emoji as
icons; fade-and-rise on every section; hover lift on every card; invented stats and testimonials.
Test: could someone guess this look from the product category alone?

**Process self-deception** (catch it in your own work)
- One blended persona smoothing three different paths into one.
- A problem statement shaped to fit the solution already chosen.
- A story presented as evidence. Numbers that were never measured, not labelled "estimated".
- Describing what is on the screen instead of why.
