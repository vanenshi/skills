---
name: architecture-review
description: Use when asked for an architecture review, an architecture audit, "what is wrong with the structure of this project", or "where should we improve the architecture" for a whole repo or a named subsystem. Returns a short ranked list of structural improvements, each verified at a file:line. Read-only. Not for a diff or PR (use reviewing-changes), and not for designing one module's interface (use codebase-design).
---

# Architecture Review

## Goal

Find the structural problems that make this project expensive or unsafe to change, and give
the user a short ranked list to decide on. The review ends in decisions, never in a diff.

A good review:

- **Proves every finding.** Each one has two or more `file:line` rows that you opened yourself
  after the reviewers reported. No evidence, no finding.
- **States a cost, not a taste.** The bug class, the change that touches N places, the rule
  that can drift. Lint, naming and file size are not architecture.
- **Weighs cost against change.** A flaw in code that changes every week outranks the same
  flaw in code nobody touches.
- **Respects decisions already made.** ADRs, documented rules and findings the user rejected in
  an earlier review stay closed, unless the cost is concrete enough to reopen them.
- **Stays short.** Ten findings at most. "Healthy" is a valid verdict.

## How

Cover the whole scope through independent reviewers, one per lens, in parallel subagents. Give
them facts about the project and no suspicions, the user's included, so that agreement between
two lenses is evidence. Then verify and rank on the main thread.

| Lens | Question |
|---|---|
| Boundaries | Do dependencies point the documented way, and does every crossing use the contract? |
| Rule ownership | Does each business rule have one owner, or is it re-derived and mirrored? |
| Depth | Which modules hide nothing, and which concept needs many files open to understand? |
| Data and side effects | Who owns each store and each side effect, and what happens when a step fails? |
| Drift and testability | Where do docs and ADRs disagree with the code, and what cannot be tested through its interface? |

`python3 <this skill's directory>/hotspots.py [repo-dir]` prints churn per file and module and
the file pairs from different modules that change together. Use it to aim the review and to rank.

Before a finding goes in the report, write the strongest case for the current shape. If that
case wins, drop the finding.

## Output

Write the full report to `.claude/architecture-reviews/<YYYY-MM-DD>-<scope>.md` (do not commit
it). Change nothing else.

```markdown
# Architecture review — <scope> — <date>
Verdict: Healthy | Sound with debts | Needs structural work — <one sentence why>
Read: <paths> · Not read: <paths>

## Findings
### 1. <the problem in product terms>  [Fix now | Plan | Watch · effort S/M/L]
- Evidence: `file:line` — what is there
- Cost today: …
- Direction: <where the fix lives, one sentence; not a design>
- Other side: <the case for the current shape, and why it lost>
- Decision needed: <the one question for the user>

## What is sound   <3 to 6 bullets>
## Dropped         <title — why; one line each>
## Disposition     <one row per finding: pending>
```

In the reply: the verdict, a table of the findings (title, tier, effort, one `file:line`), the
top recommendation traced as one real case, and the report path. Then ask which finding to
pursue. Dispositions stay `pending` until the user says accepted, rejected or deferred; record
a rejection with its reason so that the next review skips it.
