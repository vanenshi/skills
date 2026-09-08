# Checks

Each check: what to look for → what counts as evidence. A finding without `file:line` is not a finding.

## Blocking (always)

**1 · Claimed vs actual.** Every promise in the description is met at a `file:line`, and nothing
unpromised changed. "No behavior change elsewhere" is a claim — a rewritten unrelated function
breaks it. Evidence: the claims checklist with met / not met / partial.

**2 · Bugs.** Null/empty/zero, off-by-one, wrong async (missing await, unawaited promise), swallowed
exception, wrong default, stale cache, non-idempotent retry, HTTP client that doesn't check status,
mutation of shared state, race between check and act. Evidence: *concrete input → wrong output*.
"Might break" is not a finding.

**3 · Security.** Every new/changed read or write: authorization present (ownership, tenant, role)
and equal to the sibling endpoints'? Input validated at the trust boundary? Injection (SQL, shell,
path, template, prompt)? Secrets, tokens, PII in logs/URLs/errors? Mass assignment? An empty or
commented-out check counts as absent.

**4 · Blast radius.** For every changed signature, route, enum value, error code, column, config
key, exported symbol: `git grep` the head for readers. Each reader not updated is a finding. A
removed/replaced function whose old callers still exist. Generated clients not regenerated.
Migration without a down path.

## Design (always)

**5 · Architecture conformance.** Module/layer boundary crossed outside the documented door
(shared kernel, `.Contracts`, public API, event). Dependency direction reversed. A rule placed in a
layer that cannot own it (UI deciding eligibility, controller doing persistence). ADR/constitution
in the repo contradicted — search `docs/`, `ADR`, `CONSTITUTION`, `AGENTS.md`, `CLAUDE.md` for
the touched concept.

**6 · Change-amplification patterns.** One fact living in N places. Sub-list below; each hit is
HIGH because the next edit to the "real" one misses this copy.

| # | Pattern | Looks like | Fix |
|---|---|---|---|
| p1 | Repeated literal | route/key/header/code string typed where a const/enum already exists (`git grep` the literal) | reference the definition |
| p2 | Magic number | `> 3`, `* 1000`, `[0..7]` with no name | named constant at the owner |
| p3 | Parallel enums / unions | backend enum + hand-typed FE union + DB check | one generated source or a parity test |
| p4 | Config default repeated | same port/URL/timeout in compose, settings, script | one env var |
| p5 | Copied error codes / messages | code string in both API and client by hand | generated mapping + coverage test |
| p6 | Copy-paste logic | same block twice, one token differs | one function, difference as parameter |
| p7 | Parallel arrays | two arrays that must stay index-aligned | one array of objects |
| p8 | Shape defined twice | DTO + hand-written interface + hand-typed schema | generate; mirrors get a parity test |
| p9 | Same thing, different names | `userId` / `user_id` / `UserID` mapped inline | one convention per layer, one mapper |
| p10 | Rule re-derived | "can approve" computed in UI, API, and job separately | one function answers it; all call it |
| p11 | Proxy instead of intent | `email.endsWith("@corp")`, `id < 1000`, `name.EndsWith("Service")` standing in for a real flag/role/type | check the actual property |
| p12 | Rule in code AND DB | app null/unique check duplicating a constraint with a different error | DB owns integrity; app translates the error |
| p13 | FE mirrors BE decision | UI recomputes eligibility instead of reading `canX` from the response | server sends the decision |
| p14 | Ordering dependency | works only if A registers before B, nothing asserts it | explicit dependency or a failing test |
| p15 | Stringly-typed keys | `dict["userId"]`, `headers["X-Tenant"]`, `getItem("token")` at every site | typed accessor / key const |
| p16 | Convention without enforcement | naming/placement rule that lives only in a doc | make it a test/lint/analyzer |
| p17 | Booleans that must agree | `loading && !error && data` juggled everywhere | one discriminated state |
| p18 | Shotgun surgery | one field = entity + migration + DTO + mapper + validator + form + column + i18n | flag; require checklist or codegen |
| p19 | Comment states rule, code doesn't | `// must be called after Init()` | make the wrong order impossible or throw |
| p20 | Duplicated fixtures | same seed object hand-built in many tests | one builder |
| p21 | Dead mirror | old constant/function left with zero readers; "kept for compatibility" on brand-new code | delete |

**7 · Tech debt — declared or not.** A shortcut is allowed only when *declared*: named in a code
comment with its ceiling and retirement path, and in the description, and filed as a task/handoff.
Undeclared (`TODO later`, `catch {}`, `not implemented yet`, hard-coded tenant) → finding.
Declared → list under "Declared debt"; if no task is filed, that is the finding.

**10 · Unnecessary complexity.** For every added function/class/file/dependency ask: *what
simpler thing would also work, and why wasn't it used?* If you can name it, it's a finding (MED).
Never trade correctness for simplicity — a finding here that deletes validation, error handling or
a security check is invalid.

| Sub-pattern | Looks like |
|---|---|
| Abstraction with one user | interface with one impl, factory for one product, base class with one child, generic used with one type, "so we can swap later" |
| Premature optimization | cache/memo/pool/batch/parallelism with no measurement and no hot path |
| Speculative generality | knob for a value that never changes, parameter nobody passes, flag with one state |
| Reinventing the platform | own retry/date/validation/uniqueness when stdlib/framework/DB/existing dep does it |
| Indirection with no decision | forwarding wrapper, field-by-field mapper with identical names, service calling one repo method |
| Unasked refactor | files moved/renamed/reformatted in a diff meant to do one thing |
| Over-defensive | null checks the type already guarantees, catch-rethrow, re-validating after the boundary |
| Clever over boring | regex where `split` works, reduce where a loop reads, reflection where a switch does |
| Size smell | new dependency for <30 lines, new file for one function used once, three layers where one fits |

## Proof (always)

**8 · Tests carry the change.** Every new branch/rule has a test that fails without it. Tests
assert behavior, not implementation. No test skipped, deleted, loosened, or turned tautological
(asserting a literal against itself). No literal routes/codes in tests where a const exists (p1).
A test that only proves the happy path of a security check is missing the negative case.
**Vacuous test**: for every test that covers a changed function, ask "would this assertion still
pass with the change reverted, or with the function returning its zero value?" If yes, the test
proves nothing — e.g. `expect(list(u, 10_000).length).toBeLessThanOrEqual(100)` on an empty store
passes whether or not the clamp exists. A test the diff made vacuous by removing the behavior it
guarded is HIGH even though it is green. Evidence: the assert line and the input that makes it
independent of the code under test.

**9 · Verification honesty.** Gates actually run and the output shown is real and unfiltered. Generated
artifacts (clients, OpenAPI, snapshots, lockfiles) changed in the same commit as their source.
"Tests pass" with no command shown is unverified.

## Health (repo in two years)

**11 · Second way of doing a thing.** The diff does something the repo already does another way:
second HTTP client, date lib, validation style, error shape, folder convention, logger. `git grep`
for the existing one. Fix: use it, or migrate all of it in its own PR.

**12 · Deletes what it replaces.** New path lands, old path stays. Every symbol with zero readers
after this diff is a finding (`git grep` it). Aliases "for compatibility" added in the same PR are
dead on arrival.

**13 · Vocabulary drift.** New name for an existing concept, or a term absent from the project's
glossary/CONTEXT. Point to the canonical word or require the glossary update in this diff.

**14 · Docs made false.** *(predicate: a doc mentions a name/behavior this diff changed)* README,
ADR, convention, CONTEXT, inline API doc now lies. Same-diff update required. A lying doc poisons
every future session that trusts it.

**15 · Reversibility.** *(predicate: schema/migration/data/external side effect)* One `git revert`
undoes it? Down migration present? Destructive column op staged (add → backfill → drop)? Webhook,
queue, bucket created with no teardown?

**16 · Real performance regression.** N+1 introduced (loop with an await/query inside where a bulk
call exists or is trivial), unbounded query, whole-table load filtered in memory, sync I/O on a hot
path, new filter with no index. Name the query and the growth factor. (Distinct from check 10's
*premature* optimization — this one has evidence.)

**17 · Operational failure modes.** *(predicate: external call / transaction / retry)* No timeout.
Retry without idempotency. Partial failure leaves data half-written. Error collapsed into a generic
500. Retry on non-retryable errors.

**18 · Observability.** *(predicate: new failure path at a boundary)* When this fails at 3am, which
log line or metric names it? A new branch with no signal is a nameless future outage.

**19 · Dependency hygiene.** *(predicate: manifest/lockfile/new package)* Maintained? License
(commercial traps: MediatR 13+, MassTransit 9+, FluentAssertions 8+, AutoMapper 15+)? Size?
Existing dep or stdlib already covers it? Pinned? Lockfile updated?

**20 · Commit shape.** Mixed concerns in one commit; message says *what* not *why*; generated files
split from their source; formatting churn mixed with logic. Bad history breaks bisect and future
`git log` reads.

## Legibility (the repo is read by models more than humans)

**21 · Grep-ability.** *(predicate: barrel/index/re-export, registry, reflection, string dispatch,
decorator registration, deep relative import)* Can a reader jump usage → definition with one
search? Each layer of indirection that hides the definition is a finding.

**22 · Locality.** Everything needed to understand one behavior sits together. Needless scatter
across files by layer = N reads per question. (Not a call for giant files.)

**23 · File / function size.** *(predicate: touched file > 600 lines or function > 80)* A file no
model reads fully is a file it guesses about. Flag files that crossed the line in this diff.

**24 · Comments state constraints, not history.** "Must run after X because Y" is gold. "Used to
be Z", "replaces the old …" is poison. Wrong comments are worse than none — models trust them.

**25 · Rules are mechanical.** A convention the diff relies on exists as a test, lint, analyzer or
hook? If only a doc enforces it, the finding is "make it a check, or it won't survive the next
weak-model edit."

**26 · Deterministic gates.** Any added script/command: one invocation, non-zero exit on failure,
no prompts, no interactive steps. Agents cannot drive a "press Y".

**27 · Generated output discipline.** Generated files committed with their source, never hand-edited,
regenerable by one command that is itself in the gate.

**28 · Untrusted content into an LLM.** *(predicate: prompts / model calls / tool defs)* User or
document text enters a prompt undelimited; tool output treated as instructions; model output
executed, rendered, or persisted without validation.

**29 · Predictability over cleverness.** Implicit conversions, operator overloads, global mutable
state, monkey-patching, ambient context that changes behavior by call order. The bug lands in the
*next* diff, written by someone who trusted the surface.

## Context (always — answered by the neighbour reads in SKILL.md step 4)

**33 · Invariant comments honoured.** Every comment in a touched file that states a constraint
("must be sorted before X", "call after Init()", "clamp: caused INC-2231", "assumes non-empty")
is a rule the diff must still satisfy. Read each one against the new code. Violated → HIGH, with
the comment's line and the new line that breaks it. A comment left in place that is now false is
additionally check 24. Comments are the cheapest spec the repo has; a diff that contradicts one
either found a bug in the comment (then the comment changes in the same diff) or introduced one.

**34 · History of removed lines.** For every removed or rewritten line that is not pure formatting,
run `git log -S'<fragment>' --oneline -- <file>` (or `git blame <base> -L A,B`). If the commit that
introduced it is a fix, an incident follow-up, a security change or a revert, this diff is a
candidate regression → BLOCK unless the description names that commit and explains why it is now
safe. Evidence: the introducing commit hash and subject, and the removed line. "Cleanup" and
"simplify" commits are where fixes die.

**35 · Repo instructions are claims.** Rules in `CLAUDE.md`, `AGENTS.md`, `CONTRIBUTING*`, ADRs
and `docs/` conventions are treated exactly like description claims (check 1): each rule the diff
touches is met at a file:line or is a finding at the tier of the underlying check (a violated
architecture rule is check 5; a violated test rule is check 8).

## The review itself

**30** Every finding has `file:line`, a check number, and a concrete failure or a concrete alternative.
**31** Severity comes from the tier table in SKILL.md, keyed by check. Blocking on style teaches people to ignore reviews; blocking on a doc teaches them to ignore BLOCK.
**32** Every "merge with declared debt" produces the task/handoff in the same breath.
**36** Pre-existing defects on untouched lines are reported in their own section, never as findings against the diff — unless the diff made them reachable or made a caller/test/doc wrong.
**37** Zero verified findings is a complete report. A review padded with unverified LOWs is a worse review than a short one.
