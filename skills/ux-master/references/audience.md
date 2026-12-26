# Audience: detect, then ask

Design rules flip with the audience. A dense table with shortcuts is right for a daily operator and
wrong for a first-time buyer. Settle the audience before judging or designing anything.

## 1. Detect from what exists

Look these up yourself. Do not ask the user for facts the repo holds.

| Signal | Where to look | What it tells you |
|---|---|---|
| Product promise | README, landing copy, app store text, meta tags | Who it claims to serve, the main job |
| Business model | Pricing page, plan/seat/billing models | B2B team tool vs consumer vs internal |
| Auth and roles | SSO, roles, permissions, admin areas, invites | Work tool, several user types |
| Domain words | Model, table and route names; seed and fixture data | Domain and expertise level expected |
| Expert features | Keyboard shortcuts, bulk actions, command palette, filters, exports | Frequent expert use |
| Device | Breakpoints, native targets, touch handlers, PWA manifest | Desk vs phone vs both |
| Language and region | Locale files, `dir="rtl"`, date/number formats, calendars | Who and where; RTL and script needs |
| Frequency | Notifications, digests, streaks, cron, "today" views | Daily vs occasional vs one-time |
| Stakes | Payments, deletion, publishing, legal, health, money movement | Cost of a mistake |
| Existing research | `PRODUCT.md`, `DESIGN.md`, PRDs, personas, analytics events, support strings | What the team already knows |

Write the result as a profile and show it to the user:

```
Audience (inferred)
- Who: recruiters at small agencies, working at a desk       [evidence: models/Role.ts, pricing page "per seat"]
- Job: when a new role opens, shortlist candidates fast so the client sees names in a day
- Frequency: daily, many times                                [evidence: bulk actions, saved filters]
- Expertise: domain experts, average tool skill
- Device: desktop first; mobile for reading only              [evidence: breakpoints, no touch handlers]
- Cost of a mistake: medium (wrong email to a candidate)
- Confidence: medium. Not found: how they do this today.
```

Describe people by behavior and context, never by demographics. Several distinct user types → one
profile each, and name the primary one for this flow.

## 2. Ask only what changes a decision

Ask when detection leaves a gap that would change the design. At most 4 questions, each with your
recommended answer, so "yes" accepts it. The four that matter most:

1. **Frequency**: daily, weekly, or once?
2. **Expertise**: do they know the domain, and do they know tools like this?
3. **Device and setting**: at a desk, on a phone on the go, interrupted, stressed?
4. **Cost of a mistake**: reversible annoyance, or money, data, reputation?

Useful follow-ups when the flow is new:
- The job: "When [situation], I want to [progress], so I can [outcome]", with no product name in it.
- What do they do today instead (including a spreadsheet, or nothing)?
- Where do they arrive from, and what happens right after?
- Who else is affected or can block it (approver, admin, the person on the other end)?
- Any users at risk: low literacy, disability, poor connection, a second language, a crisis moment?
- What must stay untouched? What would make a polished result still feel wrong?

Ask about past behavior ("walk me through the last time"), never "would you use…". No leading or
double questions. Do not ask for CSS values or style labels.

## 3. No answer

Write a proto-persona, label it **assumption**, and continue. List the assumptions in the report,
ordered by risk × uncertainty, with what would prove each wrong. If the repo has a place for product
context (`PRODUCT.md` or similar), offer to save the confirmed profile there so the next session does
not ask again.

## 4. Audience → design direction

| If the audience is | Lean toward |
|---|---|
| New, occasional, or new to the domain | Guidance, one thing per screen, visible labels, browsing, plain words, safe defaults |
| Expert, daily | Density, shortcuts, bulk actions, search and command palette, fewer confirmations, no decoration |
| Doing something irreversible or with money | Error prevention over speed, review step, explicit consequence text |
| Doing something frequent and low-stakes | Speed, undo instead of confirm, little or no animation |
| On a phone, interrupted | Single column, large targets, thumb-reach primaries, save and resume |
| Stressed or in a crisis | Calm plain copy, no humor, one clear next step |
| Mixed novice + expert | Simple default path, accelerators that do not clutter it |
| Reading right-to-left (Persian, Arabic) | Mirrored layout and motion direction, correct digits and calendar, tested with real text |

Power-user test: can an expert do the top task in half the steps of a novice?
Novice test: is the first action obvious within 5 seconds, with no jargon?

When two audiences conflict on one screen, the primary one for that flow wins, and the other gets a
path that does not cost the first anything.
