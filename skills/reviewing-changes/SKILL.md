---
name: reviewing-changes
description: Use when asked to review a diff, PR, MR, branch, commit range or "what did they change" before it merges — any language, any git host (GitHub, Azure DevOps, GitLab, local). Also use before opening your own PR, and when a diff was written by a weaker model or an agent and needs a staff-level pass for long-term repo health.
---

# Reviewing Changes

A diff is a bet on how the repo looks in two years and on how cheaply the next reader
(human or model) understands it. Review the **residue** the change leaves, not just its lines.

**Violating the letter of a check is violating its spirit.** "Minor", "out of scope for this PR",
"they probably know" are not reasons to drop a finding.

## Inputs

Work from local git only — host-independent and cheaper than any API.

| You have | Do |
|---|---|
| a range / branch | `RANGE=<base>...<head>` (default `origin/main...HEAD`, or `main...HEAD`) |
| a PR/MR URL or number | fetch the branch with the host tool or `git fetch origin pull/N/head:pr-N` / `refs/pull/N/merge`; then it's a range |
| a description (PR body, commit messages, user text) | that is the **claim** list for check 1 — save it before reading code |

## Procedure — read hunks, not files

1. **Map**: `git diff --stat $RANGE` and `git log --oneline $RANGE`. Classify every file: `source · test · doc · schema/migration · generated/lock/vendored · config`.
   Generated and lock files are never read; only verify they were regenerated with their source (check 27).
2. **Claims**: write the description's promises as a checklist. Add "no unrelated changes" as an implicit claim.
3. **Hunks**: `git diff $RANGE -- <source+test files>`. For context read the smallest window:
   `git show <head>:<file> | sed -n 'A,Bp'`. Never `cat` a whole file unless the hunk cannot be understood without it.
4. **Sweep — the repo already has it?** This is where weak reviews fail: they judge the new code
   on its own and never look for what already exists. Run the mechanical sweep **before judging**:

   ```bash
   python3 <this skill's directory>/sweep.py <base> <head> [repo-dir]
   ```

   It reads only the added/removed lines and asks the head tree: literal/number already a
   constant somewhere? (p1/p2) · helper concept (http, retry, cache, validation, logger) already
   implemented? (check 11) · interface with one implementation? (check 10) · new symbol with zero
   readers? (check 12/p21) · doc mentioning a touched name or behavior word? (check 14) · loop with
   a query inside, bulk method nearby? (check 16) · skipped tests, debt markers, empty catch,
   proxy checks (checks 7, 8, p11). Output is ~3 KB. **Every row with an `existing:` / `ZERO
   readers` / doc hit is verified at its file:line and becomes a finding or is explicitly
   dismissed in the `Sweep` section of the report.** The script is a heuristic: it cannot find
   everything, so still read the hunks; but you may not report "no existing equivalent" for
   anything it listed.
   For blast radius of *changed* signatures/routes, `git grep -n -F '<name>' <head>` per name, or
   `codebase-memory` `detect_changes(since=<base>)` + `trace_path` when indexed.
5. **Route the checks**: always run groups **Blocking, Design, Proof** and Health checks
   **11, 12, 14, 16, 20** (all answered by the sweep) from [checks.md](checks.md).
   Load a conditional section only when its predicate is true for this diff:

   | Predicate (observable in step 1/3) | Load |
   |---|---|
   | new external call, queue, transaction, retry, timeout | Health 17, 18 |
   | schema, migration, data backfill, destructive column/table op | Health 15 |
   | manifest / lockfile / new import from an unknown package | Health 19 |
   | prompt strings, model calls, tool definitions, rendering model output | Legibility 28 |
   | file > 600 lines touched, new barrel/index/re-export, reflection/scan/registry | Legibility 21, 23 |

   A claim in the description does not excuse a pattern: "repository so we can swap storage
   later" *is* speculative generality (check 10), not a justification for it.
   Only report what you can point at in the diff or the head. The absence of something the
   description never promised (a router, a UI) is not a finding — put it under Could not verify.

6. **Report** using the contract below. Then stop. No fixes unless asked.

## Output contract

```
Verdict: BLOCK | MERGE WITH DECLARED DEBT | MERGE
Claims: <claim> — met | not met (file:line) | partially (file:line)

Sweep (REQUIRED, one row per added literal / number / helper / abstraction / loop-with-query / renamed name)
<added thing> @ file:line → existing: <file:line of the const/helper/bulk method/doc> | none
  (every row with an "existing" hit becomes a finding below)

Findings (most severe first; one line each)
BLOCK  · file:line · <concrete failing input → wrong outcome> · fix: <one sentence>
HIGH   · file:line · ...
MED    · ...
LOW    · ...

Declared debt (intentional shortcuts the author named) → each gets a handoff/task reference or "none filed" (finding)
Could not verify: <what needed a runtime/DB/secret you do not have>
```

Severity: **BLOCK** = ships a bug, a security hole, an irreversible step, or an unmet claim.
**HIGH** = duplicated truth, missing/weakened test, blast-radius caller not updated, doc made false.
**MED** = unnecessary complexity, second-way, legibility. **LOW** = everything else worth a line.
Style, formatting and praise are never findings.

## Red flags — you are about to under-review

- "The description says it does X" → you have not verified X at file:line.
- "Small diff, quick pass" → small diffs remove tests and add proxies too.
- "That file wasn't changed" → blast radius lives in unchanged files.
- "Probably intentional" → intentional debt is *declared*; undeclared is a finding.
- "Style nit" → drop it. If it is really pattern 1–21 or check 10, it is not style.
- Reporting a finding without `file:line` → it is not a finding yet.
