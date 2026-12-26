# Sources and specialist skills

This skill is a distillation, rewritten in its own words. It keeps the procedures and numbers that
several strong sources agree on, and it resolves their conflicts. It does not copy their text.
Reviewed 2026-12-26.

## What each source contributed

| Source | Repository | Used for |
|---|---|---|
| Emil Kowalski's skills (`animate`, `find-animation-opportunities`, `review-animations`, `remove-animations`, `choreograph`, `animation-performance`, `gestures`, `fix-layout-shift`, `break-ui`, `prototype`, `ui-research`, `emil-design-eng`) | `emilkowalski/skills` | The whole motion model: frequency gate, durations, easing tokens, review checklist, layout-shift fixes. Also worst-case data testing and working prototypes with named variants. |
| Impeccable | `pbakaus/impeccable` | Critique and audit procedure, P0–P3 severity, cognitive-load checklist, distill procedure, hardening checks, context questions, direction contract, generic-design tells. |
| Intent (Design with Intent) | `ghaida/intent` | Cognitive walkthrough, state inventory, wireframe fidelity ladder, flow specification, anti-pattern and dark-pattern catalog, accessibility method, consequence scanning. |
| wondelai skills (`ux-heuristics`, `design-everyday-things`, `refactoring-ui`, `microinteractions`, `steve-jobs-design-review`, `jobs-to-be-done`, `lean-ux`, `web-typography`) | `wondelai/skills` | Nielsen and Krug heuristics, Norman's gulfs and error types, steps-to-value and the remove → default → defer → merge order, hierarchy rules, "compute the contrast figures", microinteraction structure, job statements, assumption tests. |
| interface-design | `Dammyjay93/interface-design` | Focal-point and hierarchy rules for product UI, dark-mode elevation, "show a rendered direction before building". |
| frontend-design | `anthropics/skills` | Plan → review-for-genericness → build, and the list of generic-design tells. |
| LottieFiles motion-design | `lottiefiles/motion-design-skill` | Cross-check for motion numbers. Its rules target illustration and brand motion; where it disagreed with Emil on product UI, Emil's values were used. |
| taste-skill | `Leonxlnx/taste-skill` | Cross-check for color dosage and motion on marketing pages. Marketing-site rules were not carried over. |
| grilling (local) | personal skill | Question rounds with recommended answers, used in pushback and audience questions. |

Looked at and not used: `nextlevelbuilder/ui-ux-pro-max-skill` (rules live in data files and scripts,
little reasoning), `jdrhyne/agent-skills` design-audit (mostly taste slogans), `ibelick/ui-skills`
(site-specific), `raphaelsalaja/userinterface-wiki` (not read).

## Additions not found in any source

Marked here so they can be questioned: audience detection from a codebase (`audience.md` section 1),
the practical tests for Fitts, Hick, Jakob, Tesler, Postel, peak-end and Doherty, ASCII thumbnails
as a mockup format, the concede rules in `pushback.md`, and `scripts/contrast.py`.

## How source conflicts were resolved

| Topic | Positions | Rule here |
|---|---|---|
| Exit easing | ease-out vs ease-in | ease-out both ways; exits shorter |
| Reduced motion | global kill switch vs targeted | Targeted: drop movement, keep fades and feedback |
| Validation timing | while typing / on submit only | On blur; live once a field has errored |
| Confirm vs undo | confirm destructive / undo beats confirm | Undo if reversible; confirm only the irreversible |
| Composite UX score | never / 10-point formulas | Counts per severity; a score only on request |
| Click counting | count every click / clicks are free | Count decisions, fields and waits |
| Menu size | 7 ± 2 cap / no cap | No hard cap; group when scanning gets hard |
| Asking questions | one at a time / all at once | Batches of 3–4 with recommended answers; grilling on request |
| Recommending a variant | never pre-pick / always pick | Recommend with a reason; the user decides |
| Body text size | 16 px / 14 px | 16 for reading and inputs, 14 for dense data, never under 12 |
| Default fonts (Inter, system) | banned / fine | Fine for product UI; a deliberate choice for brand pages |
| Color dosage | fixed 60/30/10 / no fixed share | Restrained: 90–95% neutral plus one accent for product UI |
| Scroll reveals, hero entrances | required / banned | Never in product UI; optional on landing pages |

Several sources carry wrong contrast examples (a passing grey called failing, a failing "muted"
grey used as text). That is why this skill computes every pair instead of quoting values.

## Using installed specialist skills

When one of these is installed, call it for depth inside the matching pipeline step. This skill keeps
control of the order, the mockup gate and the non-negotiable rules.

| Step | Specialist skill |
|---|---|
| Review and scoring | `impeccable` (critique, audit), `intent:evaluate` |
| Problem framing, pushback | `intent:strategize`, `grilling` |
| Flow design | `intent:journey`, `intent:organize`, `intent:fortify` |
| Wireframes | `intent:wireframe` |
| Interface text | `ux-writing`, `intent:articulate` |
| Accessibility | `intent:include`, `web-design-guidelines` |
| Motion | `emil-design-eng` and Emil's `animate`, `review-animations`, `find-animation-opportunities` |
| Visual build of a marketing page | `taste-skill`, `impeccable` |
| RTL and localisation | `intent:localize` |
