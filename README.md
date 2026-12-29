# skills

Skills for coding agents: a plan-first workflow, diff reading, staff-level change review,
whole-project architecture review,
Azure DevOps review, runtime debugging, and UX design.

Installable with the [skills](https://github.com/vercel-labs/skills) CLI:

```bash
npx skills add vanenshi/skills
```

The UX skills and `architecture-review` are also Claude Code plugins:

```
/plugin install ux-master --marketplace vanenshi/skills
/plugin install architecture-review --marketplace vanenshi/skills
```

## Personalizing

Several skills ship with `<org>`, `<project>`, `<repo>` placeholders and inline
`<!-- PERSONALIZE: … -->` markers rather than hardcoded values. They are meant to be filled in
for your setup — each such skill has a **Personalize before first use** section explaining
exactly what to set and how to discover the right value. Placeholders are never literals.

## Planning

| Skill | What it does |
| --- | --- |
| `plan-draft` | Interviews you ("grill" phase), investigates the codebase, then writes one self-contained plan under `.claude/plans/` and delegates a cold review. No code changes. |
| `plan-review` | Cold-reviews a plan in a fresh context: verifies its claims against the real codebase and returns an `APPROVE` / `REVISE` verdict with prioritised findings. Read-only. |
| `plan-execute` | Walks an approved plan's task checklist apply-loop style, verifies against the plan's definition of done, and commits the ADR if one is required. |
| `plan-handoff` | Shared procedure (not a command) for writing durable handoff files when work belongs in another repo or a future session. Used by `plan-draft`, `plan-execute`, and out-of-scope-work rules. |

Workflow: `/plan-draft <goal>` → review the draft and set `status: approved` →
`/plan-execute`.

## Review and debugging

| Skill | What it does |
| --- | --- |
| `abridge-diff` | Condenses a long diff into a "reading diff" — same rows and structure, mechanical bulk removed. The model emits coordinates and a Python applier writes the output, so no line can be invented. A local port of [boldsoftware/meat](https://github.com/boldsoftware/meat) that needs no API key. |
| `azure-devops` | Driving an Azure DevOps remote, MCP-first: the `mcp__ado__*` tools are the primary surface (typed schemas, native markdown fields), the `az` CLI kept as fallback. Covers tool selection, API-level gotchas, work-item linking, and the commit-split/PR create-update workflow. Self-updating — each gotcha exists because a real run hit it. |
| `code-review-azure` | Reviews an Azure DevOps PR: a change brief (what changed, what was decided, what to ask the author) followed by parallel review agents whose findings are independently validated before anything is posted. MCP-first for all PR metadata and thread posting. Builds on `azure-devops`. |
| `debug-mode` | Hypothesis-driven debugging with runtime log instrumentation and human-in-the-loop reproduction, for bugs that cannot be diagnosed by reading code alone. Strips every trace of instrumentation when done. |
| `architecture-review` | Whole-project architecture review, read-only. The main thread maps the modules and runs `hotspots.py` (churn per file and module, plus file pairs from different modules that change in the same commit). Five parallel reviewers then read the project through one lens each: boundaries, rule ownership, depth, data and side effects, drift and testability. The main thread opens every `file:line`, argues the other side, drops what does not hold, and ranks at most ten findings by cost and change frequency. The report goes to `.claude/architecture-reviews/`; every disposition stays pending until the user decides. |
| `reviewing-changes` | Staff-level review of any diff/PR/MR on any git host, from local git only. 37 checks in six groups (blocking, design, proof, context, repo health, LLM legibility) plus 21 change-amplification patterns. Every hunk gets a ledger row with forced slots (callers, test fails-without-change?, auth guard, invariant comments, history of removed lines) so a weaker model cannot skip the neighbour reads; every candidate finding passes a four-question verify step (changed line? concrete input? guard elsewhere? severity from the check-keyed table) before it is written; `sweep.py` mechanically finds literals already defined elsewhere, second implementations of existing helpers, one-implementation interfaces, zero-reader symbols, docs made false, N+1 loops, skipped tests and debt markers. |

## Design

| Skill | What it does |
| --- | --- |
| `ux-master` | Lead product designer for UI and UX work. Detects the target audience from the product (or asks), walks and scores a flow against standard UX rules, blocks dark patterns, redesigns flows by remove → default → defer → merge, and stops at a mockup gate before any real design. Includes a frequency-gated animation pass, a contrast checker script (`contrast.py`) and a pushback procedure for features that should not exist. Distilled from Emil Kowalski's skills, Impeccable, Intent, and others; see its `references/sources.md`. |
| `ux-writing` | User-facing product text in English and Persian: buttons, labels, errors, empty states, onboarding. |

## Conventions

| Skill | What it does |
| --- | --- |
| `conventional-commits` | Formats commit messages per the qoomon conventional-commits spec: types, scopes, breaking changes, body, footer. |

Besides the throwaway plan, the workflow maintains two durable docs: `CONTEXT.md` (the
project's ubiquitous-language glossary) and `docs/adr/` (architecture decision records).

Multi-repo workspaces can use handoff files under `.claude/handoffs/` to coordinate
cross-repo work — the origin plan gates on handoff status before execution.

## Credit

The plan skill is inspired by [mattpocock/grill-me](https://github.com/mattpocock/grill-me).

`architecture-review` borrows the independent-reviewer and challenge ideas from
[codenamev/ai-software-architect](https://github.com/codenamev/ai-software-architect) and the
depth vocabulary and deletion test from Matt Pocock's
[improve-codebase-architecture](https://www.aihero.dev/skills-improve-codebase-architecture).
