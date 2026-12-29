# Lenses

One section per reviewer. Paste the whole section into that reviewer's prompt. Every lens has
the same rules: stay inside the lens, cite `file:line`, report a pattern (two or more places)
and not an anecdote, and say what you did not read. Use the project's own domain words from
`GLOSSARY.md`. For module vocabulary use: module, interface, seam, adapter, depth, leverage,
locality. Search first (`grep`, `glob`, the import graph), then open files to confirm.

## Boundaries

Question: do dependencies point the documented way, and does every crossing use the contract?

Look for:
- **Direction.** Build the module dependency graph from imports and project references. Report
  cycles, and report inner code that imports outer code (domain → infrastructure, core → web,
  shared → feature).
- **Crossings off the contract.** One module reaching into another's internals: its tables, its
  private types, its folder below the public entry, when a `.Contracts` package, an event or a
  public API exists for that purpose.
- **The dumping ground.** A `shared`, `common`, `utils` or `core` module that most modules
  import and that knows feature-specific things.
- **Framework leakage.** HTTP, ORM or UI types in the signatures of business logic.
- **Entry points that do the work.** Controllers, route handlers, jobs or components that hold
  business rules instead of calling the module that owns them.
- **Client ↔ server.** A client that knows the server's storage shape, or two clients that each
  rebuild the same server concept.

Not this lens: whether a module is too thin (Depth), duplicated rules (Rule ownership).

## Rule ownership

Question: does each business rule have one owner, or is it re-derived and mirrored?

Look for:
- **Rules with several homes.** Authorization, eligibility, pricing, validation, status
  transitions, date and money math. Pick each rule the product has, search for every place that
  decides it, and report the rules decided in two or more places.
- **Mirrors without a parity test.** UI ↔ backend validation, cache ↔ store, a SQL policy ↔ an
  application check, a generated type ↔ a hand-written copy. A mirror is acceptable only with a
  test that fails when the two sides differ.
- **Branching on a proxy.** Code that decides a rule from an id, a kind, a role string or a name
  pattern (`if (user.email.endsWith(...))`, `if (type === 3)`), not from the rule's owner.
- **Names that lie.** A function named for a mechanism ("users-with-capability") that callers
  use as a product answer ("eligible approvers"), or the reverse.
- **Scattered constants.** The same threshold, limit or status list written in several files.
- **Trust-boundary validation.** Input checked in the client or the handler only, or checked in
  a different way per entry point.

Not this lens: where the rule's module sits in the graph (Boundaries).

## Depth

Question: which modules hide nothing, and which concept needs five files open?

Look for:
- **Shallow modules.** An interface nearly as complex as the implementation: pass-through
  services, repositories that rename one ORM call, wrappers with one caller. Apply the deletion
  test: if the module were deleted, would the complexity vanish (shallow) or reappear in N
  callers (it earns its place)?
- **Scattered concepts.** One product concept whose understanding needs many small files and
  hops. Count the files a reader opens to follow one use case from entry to persistence.
- **Hypothetical seams.** An interface with exactly one implementation and no test double that
  needs it. One adapter is a hypothetical seam; two is a real one.
- **Wide interfaces.** Many parameters, flags that switch behaviour, callers that must call
  three methods in the right order, config a caller has to know.
- **Extracted for testability only.** Pure helpers with unit tests, while the real bugs sit in
  how callers combine them.
- **God modules.** The opposite failure: one module that owns several unrelated concepts, shown
  by a high churn count and commits about unrelated features.

Not this lens: design the deeper interface. Name the cluster and the cost; stop there.

## Data and side effects

Question: who owns each table and each side effect, and what happens when a step fails?

Look for:
- **Shared writes.** A table, collection, bucket or cache key written by more than one module.
  List the writers per store.
- **Schema ↔ code.** Invariants the code assumes and the schema does not enforce (uniqueness,
  foreign keys, non-null, status values), and the reverse.
- **Multi-step operations with no failure story.** Write then call an external system, two
  stores updated in sequence, a job that is not idempotent, a retry that repeats a side effect
  (email, charge, webhook). Report what state remains when step 2 fails.
- **Side effects in surprising places.** Sending, charging or publishing inside a getter, a
  mapper, a constructor, a render path or a read query.
- **Derived state stored twice.** A count, a status or a total kept next to the rows that
  define it, with no single place that updates both.
- **Config and secrets.** Environment read deep inside business logic, one value read under two
  names, behaviour that differs per environment by an `if`.
- **Swallowed errors at a boundary.** `catch` that logs and continues where data can be lost.

Not this lens: query speed and indexes, unless the structure forces the slow path (N+1 that
the module shape makes unavoidable).

## Drift and testability

Question: where do the docs and ADRs disagree with the code, and what cannot be tested through
its interface?

Look for:
- **Doc ↔ code drift.** Each rule in `ARCHITECTURE.md`, `CLAUDE.md`, `AGENTS.md` and each ADR:
  find one place that follows it and search for places that break it. Report rules the code
  breaks in two or more places, and documented modules that no longer exist.
- **Two ways to do one thing.** Two HTTP clients, two state stores, two validation libraries,
  two error styles, an old and a new pattern with no stated end date for the old one.
- **Untestable shapes.** Logic that creates its own dependencies, reads the clock, the network
  or global state directly, or can only run through the whole app.
- **Tests that pin the wrong thing.** Tests that reach past the interface into internals, mock
  the module under test, or would pass if the behaviour broke. Critical paths (money, auth,
  data deletion) with no test at all.
- **Dead structure.** Modules, flags, feature folders and abstractions with no live caller.
- **Stalled migrations.** A half-finished move (naming, framework, folder layout) where both
  shapes are live; count the files on each side.

Not this lens: test coverage numbers, style, lint.
