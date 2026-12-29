---
name: architecture-review
description: Use when asked for an architecture review, an architecture audit, "what is wrong with the structure of this project", or "where should we improve the architecture" for a whole repo or a named subsystem. Reads the whole project through five lenses in parallel, verifies every finding at a file:line, and returns a short ranked list of improvements. Read-only. Not for a diff or PR (use reviewing-changes), and not for designing one module's interface (use codebase-design).
---

# Architecture Review

Read the whole project, find the structural problems that make change expensive or unsafe, and
return a short ranked list. The review ends in decisions for the user, never in a diff.

**No evidence, no finding.** A finding you cannot re-open at a `file:line` does not exist.
**Cost, not taste.** A finding states what the structure costs today (a bug class, a change that
touches N places, a rule that can drift). "Not how I would do it" is not a finding.
**A healthy verdict is a valid result.** Do not pad the list. Ten findings is the ceiling.

This skill never edits source, never writes an ADR, and never proposes an interface. Those come
after the user picks a finding.

## 1. Scope

| Request | Scope |
|---|---|
| nothing named | the whole repo |
| a subsystem, a folder, a pain point | that area, plus every module that calls it or that it calls |
| a planned change ("before we build X") | the modules X will touch; ask "what makes X hard?" |

If the user names a suspected problem, write it down and keep it out of every reviewer prompt.
Check it in step 4 against what the reviewers found unprompted, and report the result either way.

## 2. Map (main thread, facts only)

1. Read what the project says about itself: `CLAUDE.md`, `AGENTS.md`, `ARCHITECTURE.md`,
   `GLOSSARY.md`, `docs/adr/` (or `.architecture/`), the README, and any earlier review in
   `.claude/architecture-reviews/`. ADRs are decisions, not suggestions. Earlier reviews list
   the findings the user already rejected.
2. List the modules: build files (`*.sln`, `*.csproj`, `package.json` workspaces, `go.mod`,
   `pyproject.toml`), top-level source folders, entry points (HTTP, jobs, CLI, event handlers),
   data stores, external systems.
3. Run the bundled hot-spot script from the repo root:
   `python3 <this skill's directory>/hotspots.py [repo-dir] [--since "12 months ago"]`
   It prints churn per file, churn per module, and the file pairs from different modules that
   change in the same commit. Cross-module co-change is the cheapest signal of a leaking seam.
4. Write the **brief**: 400 words at most. Stack, module list with one line each, entry points,
   documented rules and ADR titles, the hot-spot output trimmed to the top rows, and what is out
   of scope. Facts only: no suspicions, no adjectives.

Large repo (more than about 1,500 source files): give the Boundaries and Depth lenses one
reviewer per top-level area, and scope the other lenses to the hot spots. Name in the report
what the review did not read.

## 3. Review (five subagents, one message)

Start one subagent per lens in a single message so that they run in parallel. Use
`model: "sonnet"`, a general-purpose agent, read-only. Each prompt contains: the brief, the
scope paths, the full text of that lens from [LENSES.md](LENSES.md), and the return format
below. Reviewers do not see each other's work and do not get the user's suspicion.

| Lens | Question |
|---|---|
| Boundaries | Do dependencies point the documented way, and does every crossing use the contract? |
| Rule ownership | Does each business rule have one owner, or is it re-derived and mirrored? |
| Depth | Which modules hide nothing, and which concept needs five files open? |
| Data and side effects | Who owns each table and each side effect, and what happens when a step fails? |
| Drift and testability | Where do the docs and ADRs disagree with the code, and what cannot be tested through its interface? |

Return format for each finding (at most 6 per reviewer, strongest first):

```
TITLE: <the problem in product terms, 12 words at most>
EVIDENCE: <file:line> — <what is there>   (2 to 5 rows; one row is an anecdote, not a pattern)
COST TODAY: <the bug class, the N-place change, or the rule that can drift>
DIRECTION: <one sentence; where the fix lives, not its design>
CONFIDENCE: <0.9 = opened and confirmed · 0.6 = read part of it · 0.3 = inferred from names>
ASSUMES: <what must be true for this to be a problem, or "nothing">
```

Reviewers also return `CLEAN: <what they checked and found sound>` so that the report can say
what is healthy, and `NOT READ: <paths>` for what they skipped.

## 4. Verify and challenge (main thread)

Reviewers are wrong often enough that an unverified finding is a liability. For every finding:

1. **Open each evidence row.** If the code does not say what the row claims, drop the row. A
   finding with fewer than two true rows is dropped, or moved to "Watch" if the one row is severe.
2. **Argue the other side.** Write one sentence for why the current shape could be correct
   (a deliberate trade-off, an ADR, a framework constraint, a seam with two real adapters). If
   that sentence is stronger than the cost, drop the finding. If an ADR covers it, drop it
   unless the cost is concrete enough to reopen the ADR; then mark it "contradicts ADR <title>".
3. **Skip what the user already rejected** in an earlier review, unless the evidence changed.
4. **Merge duplicates.** Two lenses that reach the same location independently are one finding
   with higher confidence. A theme three lenses touch is the top candidate.
5. **Check the user's suspicion** from step 1: found unprompted, found only when you look for
   it, or not supported.

Then rank by `cost × how often the area changes ÷ effort`. Use the hot-spot numbers: a flaw in
code nobody touches is "Watch", the same flaw in the top churn module is "Fix now".

| Tier | Meaning |
|---|---|
| Fix now | causes bugs or blocks work today, in code that changes often |
| Plan | real cost, needs a design decision or an ADR first |
| Watch | true but cheap to live with, or in code that does not change |

## 5. Report

Write the full report to `.claude/architecture-reviews/<YYYY-MM-DD>-<scope>.md` in the repo
(do not commit it), then give the user the short version in the reply. Report file layout:

```markdown
# Architecture review — <scope> — <date>
Verdict: Healthy | Sound with debts | Needs structural work — <one sentence why>
Read: <paths> · Not read: <paths>

## Findings
### 1. <title>  [Fix now · effort S/M/L · confidence 0.x]
- Evidence: `file:line` — what is there (each row verified)
- Cost today: …
- Direction: …
- Other side: <the sentence from step 4.2, and why it lost>
- Decision needed: <the one question the user must answer> · ADR needed: yes/no

## What is sound        <the CLEAN rows worth keeping; 3 to 6 bullets>
## Suspected by the user <result of step 4.5, or omit>
## Dropped              <finding title — why it was dropped; one line each>
## Disposition          <one row per finding: pending>
```

The reply holds the verdict, a table of the findings (title, tier, effort, one evidence
`file:line`), the top recommendation with the reason, and the path of the report file. Trace
the top finding as one real case with real paths before you generalize.

Every disposition stays `pending`. Accepted, rejected and deferred are the user's words; write
them into the file only when the user says them, with the reason for a rejection so that the
next review skips it.

## 6. Stop, then route

Ask which finding to pursue, one question, with your recommendation first. Then:

| The user picks | Do |
|---|---|
| a shallow module or a missing seam | Skill `codebase-design` for the vocabulary and the design-it-twice pattern, then Skill `grilling` to walk the decision (use each one that is installed) |
| a finding that constrains future code | propose the ADR text in the reply; write it after approval |
| a finding that needs a multi-step change | Skill `plan-draft` with the finding as the goal |
| "not now" for a finding with a real cost | Skill `plan-handoff` so that the debt has a file |

## Red flags in your own review

| You are about to write | Do instead |
|---|---|
| "consider introducing a layer / interface / service" | name the cost first; one adapter is a hypothetical seam |
| a finding whose evidence is a folder name | open the files, or drop it |
| "inconsistent naming", "large file", "missing comments" | those are lint, not architecture; leave them out |
| twelve findings | keep the ones the user would act on this quarter |
| a rewrite recommendation | name the smallest move that removes the cost |
| a finding that restates an ADR's accepted trade-off | drop it |
