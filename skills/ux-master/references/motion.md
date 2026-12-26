# Motion: finding opportunities and applying animation

Motion is the last layer. It explains change, gives feedback and keeps the user oriented. It never
repairs a weak flow, and the best fix for a bad animation is usually to delete it.

## 1. The gate (every candidate, in this order)

1. **Frequency**

| How often the user sees it | Verdict |
|---|---|
| 100+ times a day: keyboard shortcuts, command palette, core navigation, tab switches | No animation, ever |
| Tens of times a day: hover, list rows, frequent toggles | None, or barely perceptible |
| Occasional: modals, drawers, toasts, settings | Standard animation |
| Rare or first time: onboarding, empty state, success, completion | Room for delight |

2. **Purpose**, named as one of: feedback · spatial continuity (where it came from, where it went) · state change · softening a jarring swap · explanation (onboarding, marketing) · delight (rare tier only). "It looks nice" fails.
3. **Speed**: it works inside the duration budget below. If it only works slow, reject it.
4. **Function**: data the user is reading or acting on never moves for style.

Keyboard-triggered actions are disqualified outright. A candidate that fails gets an instant change
or a static affordance instead.

## 2. Finding opportunities in an existing UI

**Recon:** the stack, motion libraries in use, existing easing and duration tokens (extend them,
never add a parallel set), the product's personality, a frequency map per surface.

**Sweep each seam.** Each yields `file:line` candidates or is explicitly cleared:

| Seam | What to look for |
|---|---|
| Feedback gaps | Pressable things with no `:active` state; destructive one-click actions |
| Teleporting state | Content that appears, vanishes or swaps instantly; snapping accordions; list add and remove |
| Missing spatial story | Popovers, menus and panels with no visual link to their trigger |
| Group entrances | Several things popping in at once (occasional pages only) |
| Gesture seams | Draggable things that snap with no physics |
| Flat rare moments | First run, empty, success and completion rendered with nothing |
| Layout shift | Content that jumps as data, images or errors arrive (fix the cause, see section 6) |

Grep to find them: `{isOpen &&`, `display: none` toggles, `onClick` with no active style,
`details`, drag handlers, `.map(` over entering lists, empty and success components. For existing
motion: `transition`, `animation`, `@keyframes`, `motion.`, `animate=`, `AnimatePresence`,
`whileHover`, `ease-in`, `transition: all`, `scale(0)`, `prefers-reduced-motion`, `infinite`.

**Report**

```
#  Location            Today            Purpose             Frequency    Suggested motion
1  Menu.tsx:42         appears instant  spatial continuity  occasional   scale .95→1 + fade, 150ms ease-out, origin at trigger
2  SaveButton.tsx:18   no press state   feedback            tens/day     :active scale(.97), 120ms

Rejected (and why)
-  Row hover lift      fails frequency: hundreds of rows a day
-  Count-up on stats   fails function: delays data the user came to read
```

Rank by impact ÷ effort. Cap at 5–7 for a whole app, fewer per view. "Nothing needed" is a valid
result. The rejected list is mandatory. At most one authored "moment" per product area; a generic
fade-and-rise is not one.

**Never animate**
- Keyboard actions, command palettes, tab switches, in-app route changes, list rows.
- Charts, tables and numbers on load or refresh (a real value change after a user action may animate).
- Every section fading in on scroll; hover lift on ordinary cards; endless pulses and glows.
- A spinner or shimmer for a load under 300 ms.
- Staggers on menu items, dropdowns and frequently opened lists.
- Scroll-jacking, parallax on text, auto-advancing carousels.
- Forms, data entry, settings and error recovery: feedback only, no flourish.

**Removing motion** (the inverse pass): keyboard-triggered → delete · 100+/day → delete · moves data
→ delete · no nameable purpose → delete · purposeful but frequent → reduce (hover lift → color change
≤ 150 ms; slide → fade 150 ms; > 300 ms → 200–250 ms; long stagger → 30 ms steps or one group fade;
endless loop → once). When deleting, check for leftovers: hidden start states (`opacity: 0`), code
waiting on `animationend` or timeouts, exit-animation timing, focus set after an animation.

## 3. Applying motion

Decide in this order: animate at all → purpose → cheapest tool → properties → easing and duration
(or spring) → interruption and exit → reduced motion. Decide and give a one-line reason; do not
offer motion as a menu.

**Tool**

| Need | Use |
|---|---|
| Hover, press, color, a class or attribute toggle | CSS transition |
| Enter on mount | CSS `@starting-style` (fallback: a mounted flag) |
| Fixed sequence that must stay smooth under load | CSS animation |
| JS control without a library, interruptible | Web Animations API (`element.animate()`) |
| Springs, layout animation, exit on unmount, gestures | A motion library (Motion, or the stack's own) |
| A whole component: toast, drawer, menu, dialog | A proven headless library; do not hand-roll |

**Duration**

| Element | ms |
|---|---|
| Press feedback | 100–160 |
| Hover color | ≤ 150 |
| Tooltip, small popover | 125–200 |
| Dropdown, select | 150–250 |
| Accordion | about 200 |
| Modal, drawer, sheet | 200–500 (modal about 250) |
| Toast | 300–400 |
| Marketing or explanatory | longer is fine |

UI motion stays under 300 ms; modal, drawer, sheet and toast are the exceptions. Exits are shorter
than entries (about 75%). Larger travel distance earns a little more time.

**Easing**

| Situation | Curve |
|---|---|
| Entering and exiting | ease-out |
| Moving or morphing while on screen | ease-in-out |
| Hover and color | `ease` |
| Progress, spinner, marquee, hold-to-confirm fill | linear |

```css
--ease-out: cubic-bezier(0.23, 1, 0.32, 1);       /* default for UI */
--ease-in-out: cubic-bezier(0.77, 0, 0.175, 1);   /* on-screen movement */
--ease-drawer: cubic-bezier(0.32, 0.72, 0, 1);    /* sheets and drawers, ~500ms */
```

Never `ease-in` on UI: it delays the exact moment the user is watching. The built-in CSS keywords
are too weak for entrances; use the tokens. One easing family per component.

**Springs** for drag with momentum, interruptible gestures and things that should feel alive.
Default to no bounce. Add a little (0.1–0.3) only when a gesture carried momentum: a flicked sheet
may bounce slightly; a sheet closed by a button does not.

**Scale, origin, press**
- Never animate from `scale(0)`. Start at `scale(0.95)` with `opacity: 0` (tooltip 0.97, modal 0.96).
- Popovers, dropdowns and tooltips grow from their trigger (`transform-origin` at the trigger). Modals stay centered; the backdrop fades in step.
- Press: `:active { transform: scale(0.97) }`, `transition: transform 160ms var(--ease-out)`. React on pointer-down.
- Tooltips: delay before the first; while one is open, neighbors open instantly.
- Hover must not move the element's own hit area or push neighbors. Move a child instead.
- Gate hover styles: `@media (hover: hover) and (pointer: fine)`.

**Enter and exit**
- The exit mirrors the entry path: in from the bottom, out to the bottom.
- Exits are faster and simpler. Group exits happen together, never in a reverse stagger.
- Direction carries meaning: Next enters from the end side, Back from the start side. Mirror both in RTL layouts.

**Stagger and choreography**
- Product UI: 30–80 ms per item, about 300 ms total. Long lists: stagger the first five, the rest arrive with the fifth.
- One entrance per container: if the panel slides in, its content is already there.
- Roles: one lead (moves first, travels most), supporting elements, decoration (fade only). Two leads means the hierarchy is unclear.
- A removed item leaves the layout at once; neighbors close the gap. Swapping views in a container is a crossfade.
- Never block interaction during a sequence. Write a timeline table before the code for anything with more than three parts.

**Properties and performance**
- Animate `transform` and `opacity` only. Accepted extras: `clip-path`, and measured `height` for an accordion.
- Avoid width, height, margin, padding, top and left (layout) and box-shadow (paint).
- Never `transition: all`. List the properties.
- No React state update per frame; write to the style or a motion value directly.
- `will-change` only after you have seen a real dropped frame or a 1 px shift.
- Keep animated `blur()` small. Test on a mid-range phone, not only a desktop.

**Interruptibility**
- Anything that can be triggered rapidly (toggles, toasts, hover) uses transitions or springs, never keyframes, which restart from zero.
- Animate from the current value. Never lock input during an animation. State changes on the click, not at animation end.
- Closing overlays get `pointer-events: none` so they do not catch clicks.
- Gestures: track the finger 1:1 with no easing; on release, a spring seeded with the gesture's velocity. Dismiss on distance (about half) or on velocity. Rubber-band at the limits. Always provide a visible non-gesture alternative.
- Test: close while opening, toggle 5 times in a second, press Esc mid-way.

**Reduced motion**

```css
@media (prefers-reduced-motion: reduce) {
  .el { animation-name: fade; }   /* keep opacity and color, drop movement */
}
```

Fewer and gentler, not zero: keep fades, color changes and feedback; remove movement, bounce and
stagger. Direct 1:1 drag tracking stays. Do not use a global "0.01 ms" kill switch: it also removes
the feedback people need. Loops longer than 5 seconds can be paused. Nothing is conveyed by motion alone.
Content is visible at rest and without JavaScript.

## 4. Microinteractions (behavior before motion)

Each has four parts. Most "animation" problems are really rule or feedback problems.

- **Trigger:** visible, says what it does, shows its state. States: default, hover, focus, active, disabled (with the reason), loading, success, error.
- **Rules:** write the goal in one sentence and derive the rules. Decide the edge cases: zero, maximum, double press (the first wins), interruption, offline, slow, reversing mid-way. Keep the input on error.
- **Feedback:** within 100 ms, on the element itself before any toast, the smallest signal that is noticed, in proportion to the event. Success needs a signal. Never fake progress.
- **Loops and modes:** design the 1st and the 100th use (hints fade after a few uses). Avoid modes; if one exists, make it visible with an obvious exit.

Waiting: under 300 ms show nothing · 0.3–1 s inline spinner · 1–5 s skeleton · 5–30 s determinate
bar · 30 s+ bar, background, notify. Delay a skeleton about 300 ms so fast loads do not flash.

Toasts: about 5 s for success and info, 8 s when they carry Undo, errors stay until dismissed; at
most 3 at once; pause on hover and focus; never steal focus; never cover the primary action.

## 5. Reviewing existing animation

Checklist, each violation is a finding:
1. Justified by a named purpose
2. Right for its frequency
3. Responsive easing (no `ease-in`, no weak defaults on entrances)
4. Under 300 ms unless it is an overlay
5. Correct origin; nothing from `scale(0)`
6. Interruptible
7. `transform` and `opacity` only; no `transition: all`
8. Reduced-motion version and hover gating
9. Exit shorter than entry
10. Cohesive with the product's other motion

Fix preference: delete → reduce → fix easing → fix origin → make interruptible → move to GPU
properties → tune timing → polish.

Report as one table, then a verdict:

| Before | After | Why |
|---|---|---|
| `transition: all 300ms` | `transition: transform 200ms var(--ease-out)` | Exact property, faster |
| `scale(0)` | `scale(.95)` + `opacity: 0` | Nothing appears from nothing |

Severity: **feel-breaking** (`ease-in` on UI, animation on keyboard or high-frequency actions,
dropped frames, `scale(0)`) → wrong origin, not interruptible, no reduced motion → stagger and token
cleanup.

**Verify:** play at 10–25% speed in the DevTools Animations panel; spam the trigger; test gestures
on a real device; toggle reduced motion; imagine the 100th use. Say what could not be judged from
code alone: feel needs eyes on a running app.

## 6. Layout shift (motion's neighbor)

Fix the cause; never hide, fade or delay content to mask a jump. The final size must be known before
the content arrives.

- `width` and `height` on images; `aspect-ratio` for video and embeds.
- Skeletons with the real line count and height, or render the real component in its loading state.
- `tabular-nums` for changing numbers. Button labels that swap ("Save" → "Saving…") keep one width.
- A transparent border in every state so adding one does not move things. Reserve the error line under inputs.
- `scrollbar-gutter: stable`. Toasts in a fixed overlay. Keep previous data on refetch.
- Use `svh`, not `vh`, on mobile.

User-requested movement (opening an accordion) is not a shift. Results that arrive late and move the
thing the user was about to tap are the worst kind.
