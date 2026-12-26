# Reviewing a UI and a UX flow

## Order of work

1. **Promise.** State in one sentence what the product or flow promises the user. If you cannot, that is the first finding.
2. **Cold run.** Run it as the audience would: no tour, realistic data, from their real entry point (ad, email, deep link, signup). Log every hesitation, every "I had to think", every dead end. Use the browser pane or simulator; screenshots are a fallback; code reading alone is the weakest evidence.
3. **Count steps to value.** Every screen, field, decision and wait from entry to the moment the user *has* what they came for (not "saw the dashboard"). Record the numbers.
4. **Walk each step** with the checks below.
5. **State inventory** for each screen.
6. **Stress pass** with worst-case data.
7. **Bad-pattern scan** (`bad-patterns.md`).
8. **Report** in the format from `SKILL.md`. Context and excuses come after the findings, never before.

Separate what you saw (fact) from what you infer ("appears to"), and say how to check the inference.
Test the team's own explanation of the flow against what the product does.

## Per-step checks

**Cognitive walkthrough.** Four questions at every step:
1. Will the user be trying to do this now?
2. Will they notice the control that does it?
3. Will they connect that control with what they want?
4. After acting, will they see that it worked?

Four yes → pass. One no → hesitation. Two or more → failure. A "no" on question 1 is the worst: the
step should not exist or is in the wrong place.

**Two gulfs.** "How do I do it?" (execution: goal → plan → find control → act) and "Did it work?"
(evaluation: perceive → interpret → compare with goal). Name which gulf each problem sits in.

**Per incident:** what the person meant to do, what they did, and what the design had just told them.
Slips (right intent, wrong action) need separation and constraints. Mistakes (wrong model) need
information at the decision point.

**Per key task:** can it be completed; steps taken vs the minimum needed; where errors happen;
recovery without restart and with progress kept; effort in proportion to the task. Also ask: what if
this step fails, is abandoned and resumed, or needs data from earlier that is gone?

## Heuristics (Nielsen's 10)

Judge each as **Holds / Strained / Broken** with the evidence.

1. Visibility of system status
2. Match between system and the real world (the user's words, not internal ones)
3. User control and freedom (back, undo, cancel, escape)
4. Consistency and standards (one verb for one action; platform conventions)
5. Error prevention
6. Recognition rather than recall (nothing to remember across screens)
7. Flexibility and efficiency (shortcuts for experts that do not burden novices)
8. Minimalist design (every element earns its place)
9. Help users recognize, diagnose and recover from errors (what, why, how to fix; input kept; no blame)
10. Help and documentation (in context, task-focused)

**Trunk test** on any page landed on cold: What product is this? What page? What are the main
sections? What can I do here? Where am I in the structure? Where is search? The page title matches
the link that led here.

**Quick diagnostic:** main action obvious · navigation clear · system shows activity · errors
helpful · undo or back works · works without hover · every control labelled · no "huh?" moment.

## UX laws, each with its test

| Law | Practical test |
|---|---|
| **Krug: don't make me think** | Does any label need explaining? Rename it. Users scan and take the first plausible option. |
| **Clicks are cheap when obvious** | Do not count clicks; count decisions, fields and waits. The "3-click rule" is a myth. |
| **Jakob** | Does it work like the products this audience already uses? Break a convention only with a one-sentence reason. |
| **Hick** | Count choices per screen. More choices → slower, more abandonment. Group, default or stage them. |
| **Fitts** | Primary action large and near the thumb or pointer. Destructive action away from frequent ones. |
| **Miller (working memory)** | Is the user made to hold anything across screens? Show it instead. (Not a 7-item menu cap.) |
| **Tesler (conservation of complexity)** | Complexity that cannot be removed: is the system carrying it, or the user? |
| **Postel** | Accept any reasonable input format and normalize it; output strictly. |
| **Norman: signifiers, mapping, constraints, feedback** | Can you tell what is clickable? Is the control near and shaped like its effect? Are impossible options prevented? |
| **Peak-end** | Design the worst moment and the last one (success, "now what?"). A flow is judged by its weakest touchpoint. |
| **Doherty** | Response within about 400 ms, or optimistic UI or a skeleton. |
| **Response bands** | ≤ 0.1 s feels direct · ≤ 1 s no indicator · 1–10 s indicator · > 10 s progress, background it, notify. |
| **Goodwill reservoir** | Each re-asked question, hidden fee or rejected format drains it. List the drains. |
| **5-second test** | Cold on the screen: what is this, what can I do, what first? |
| **First-click test** | Would the first click be right? Below about 70% correct in a test, the signifier is too weak. |

## State inventory

For every screen, list the states the design lacks. Row format: *state · what the user sees · what
they can do · how they recover*.

default · empty (first use, cleared, no results, no permission) · loading · partial · error
(validation, system, network, permission, timeout) · success ("now what?") · offline · disabled (and
why) · overflow (too much content).

Component states: default, hover, focus, active, disabled, loading, success, error.

## Stress pass (worst-case data)

Change the data, not the component. Use plausible values backed by the schema.

- Long hyphenated name, 1-letter name, 60-character email, missing optional fields.
- 0, 1 and 1,000+ items. Every enum status. A long translation (German runs 30–40% longer).
- Emoji, RTL and CJK text. For Persian: ZWNJ kept, correct digits, Jalali dates if the product uses them.
- At 320 px, the real container width, the widest screen, 200% zoom, dark mode.
- Behavior: double-click and rapid submit, browser back mid-flow, refresh mid-flow, two tabs, session expiry, offline mid-action, a shared link that needs sign-in, HTTP 400/401/403/404/429/500.

Rate breakage as **Broken / Ugly / Fragile** (one realistic step from breaking). Truncation rule:
wrap identifiers people need whole; end-truncate secondary text; middle-truncate file names and
emails; never truncate numbers, amounts or dates.

## Personas for a walk-through

Pick 2–3 that fit the real audience. Never present them as research.

| Persona | Probes |
|---|---|
| Power user | Core task under 60 s, shortcuts, bulk actions, skippable onboarding, Esc closes |
| First-timer | First action clear in 5 s, labelled icons, no jargon, back and undo, confirmation of success |
| Assistive-tech user | Keyboard only, focus visible, names and alt text, contrast, announcements, 200% zoom |
| Stress tester | 0 and 1,000 items, long strings, RTL, refresh and back mid-flow |
| Distracted mobile user | One thumb, state kept after interruption, slow network, autofill, 44 px targets |

## Accessibility floor (check in every review)

1. Everything by keyboard, logical order, no traps.
2. Visible focus (≥ 2 px, 3:1), never hidden under sticky bars.
3. Semantic HTML first; every control has a name; visible label matches the accessible name.
4. Contrast per `color-contrast.md`; no color-only meaning.
5. Targets ≥ 24×24 px, 44×44 for touch and primary.
6. Reduced motion honored; nothing flashes; long motion can pause.
7. Dialogs: focus moves in, is trapped, Esc closes, focus returns.
8. Reflow at 320 px and 400% zoom; zoom never disabled; `lang` and `dir` set.
9. Dynamic changes announced (`role="status"` / `role="alert"`).
10. Errors in text; gestures have a single-pointer alternative; paste and password managers allowed.

Automated tools (axe, Lighthouse) catch roughly a third of accessibility problems. Run them, then
check by hand.

## Ranking

Rank by harm: people reached × how often it fails × cost of the failure. Count users who "finished
with the wrong result" or "got there by guessing" separately from successes. Include a **Keep** list:
what works and must survive the fixes. A review that only adds things has made the product worse;
every review names what to cut.
