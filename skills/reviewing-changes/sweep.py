#!/usr/bin/env python3
"""Mechanical pre-review sweep: what does this diff ADD that the repo already has?

    python3 sweep.py <base> <head> [repo-dir]

Reads only the added/removed lines of `git diff base head` in code files, then asks the head
tree the questions a reviewer forgets to ask: does this literal already exist as a constant?
does a helper already do this? is this new symbol read anywhere? does a doc describe the old
behavior? Output is compact text (each section capped); every "existing:" row is a candidate
finding. Heuristics, language-agnostic; false positives are cheap, misses are not.
"""
import re
import subprocess
import sys
from collections import defaultdict

_EXCL = ["node_modules/**", "bin/**", "obj/**", "dist/**", ".next/**", "build/**", "gen/**", "generated/**",
         "*.min.*", "*.lock", "package-lock.json", "pnpm-lock.yaml", "yarn.lock", "*.snap", "*.Designer.cs",
         "*.g.cs", "Migrations/**", "migrations/**", "*.md", "*.mdx", "*.txt", "*.rst", "*.adoc", "*.json",
         "*.yml", "*.yaml", "*.csv", "*.svg", "*.csproj", "*.slnx", "*.sln", "*.props", "*.targets", "*.xml",
         "*.toml", "*.ini", "*.env", "*.env.*", "*.config"]
# a number on a line that IS a definition (const, enum member, schema length/precision) is the owner, not a copy
NUMBER_DEF_LINE = re.compile(r"\b(const|readonly|static|enum|case|HasMaxLength|HasPrecision|maxLength|MaxLength|\.max\(|\.min\(|\.length\()\b|^\s*[A-Za-z_]\w*\s*=\s*-?\d+\s*,?\s*$")
# both forms: `:!x` matches at root, `:!**/x` matches nested
SRC_EXCLUDE = [f":!{g}" for g in _EXCL] + [f":!**/{g}" for g in _EXCL]
DOC_GLOBS = ["*.md", "*.mdx", "*.txt", "*.rst", "*.adoc"]
CODE_FILE = re.compile(r"\.(ts|tsx|js|jsx|mjs|cjs|cs|py|go|rs|kt|kts|swift|java|rb|php|sql|sh|vue|svelte)$")
GENERATED_HINT = re.compile(r"(^|/)(gen|generated|__generated__|openapi|migrations?)/|\.(lock|snap|min\.js|g\.cs|Designer\.cs|d\.ts)$|(^|/)(package-lock\.json|pnpm-lock\.yaml|yarn\.lock|Cargo\.lock|poetry\.lock|packages\.lock\.json)$", re.I)
MAX_ROWS = 40

STRING_LIT = re.compile(r'''["'`]([A-Za-z0-9_./:\-@#$%+=?&\[\]{}|~^*]{4,120})["'`]''')
IDENT_SKIP = re.compile(r"^(\./|\.\./|@/|~/|https?://|utf-?8$|application/|text/|image/|true|false|null|undefined|string|number|boolean|object|GET|POST|PUT|PATCH|DELETE|[0-9.:\-/]+$|[a-z]+(-[a-z0-9]+)*$)", re.I)
NUMBER_IN_LOGIC = re.compile(r"(?:[<>=!]=?|\?\?|\|\||&&|\breturn|\bcase|\(|,)\s*(-?\d{1,6})\b(?!\s*[:.])")
SYMBOL_DEF = re.compile(
    r"^\s*(?:export\s+|public\s+|internal\s+|protected\s+|static\s+|abstract\s+|sealed\s+|partial\s+|async\s+|default\s+|readonly\s+|def\s+|fn\s+|func\s+)*"
    r"(?:function|class|interface|record|enum|struct|const|let|var|type|trait|def|fn|func|[A-Z][A-Za-z0-9_<>\[\]?]*\s)\s*([A-Za-z_][A-Za-z0-9_]{2,})\s*(?:[=(<:{]|\s*$|\s+implements|\s+extends|\s*where)"
)
EXPORTED = re.compile(r"^\s*(export\b|public\b|internal\b|pub\b)|^(function|class|def|fn|func|type|interface|const)\b")
ONE_IMPL_DEF = re.compile(r"\b(?:interface|abstract\s+class|trait|protocol)\s+([A-Za-z_][A-Za-z0-9_]+)")
BARREL = re.compile(r"^\s*export\s+(\*|\{[^}]*\})\s+from\s+|^\s*(global\s+)?using\s+static\b|__all__\s*=")
HELPER_CONCEPTS = [
    ("http client", r"\bfetch\(|HttpClient|axios|got\(|requests\.(get|post)|urllib|RestClient"),
    ("retry loop", r"\bretr(y|ies)\b|attempt\w*\s*[<>+]|while\s*\(\s*true\s*\)"),
    ("cache", r"\bcache\b|new Map\(|MemoryCache|\blru\b|memoize"),
    ("date formatting", r"toISOString|strftime|DateTimeFormat|moment\(|dayjs|date-fns|\.ToString\(\"[yMd]"),
    ("validation", r"\bvalidat\w*\(|zod|yup|joi|FluentValidation|IsValid\("),
    ("id generation", r"uuid|randomUUID|Guid\.New|nanoid|ulid"),
    ("env access", r"process\.env|os\.environ|Environment\.GetEnvironmentVariable|getenv"),
]
LOOP_START = re.compile(r"\b(for|foreach|while)\b.*[\{:]\s*$|\.(forEach|map)\(")
AWAIT_OR_QUERY = re.compile(r"\bawait\b|\.(find|get|fetch|query|load|select)\w*\(|\bSELECT\b|db\.|repo\w*\.|context\.", re.I)
SKIPPED_TEST = re.compile(r"\.(skip|only)\(|\bxit\(|\bxdescribe\(|\bxtest\(|\[Skip\b|\[Ignore\b|@pytest\.mark\.skip|@Ignore|@Disabled|\bt\.Skip\(")
DEBT = re.compile(r"\bTODO\b|\bFIXME\b|\bHACK\b|\bXXX\b|not implemented|for now\b|workaround|kept for compat|backward.?compat", re.I)
EMPTY_CATCH = re.compile(r"catch\s*(\([^)]*\))?\s*\{\s*(//[^\n]*|/\*[^*]*\*/)?\s*\}|except[^:]*:\s*pass\b")
PROXY_CHECK = re.compile(r"\.(endsWith|startsWith|includes|contains|StartsWith|EndsWith|Contains)\(\s*[\"'][^\"']*[\"']\s*\)\s*\)?\s*(\{|&&|\|\||\?)|\bid\s*[<>]=?\s*\d+|\.(email|Email)\b.*(==|===|\.match|EndsWith|endsWith)", re.I)
IMPORT_LINE = re.compile(r"^\s*(import\b|from\s+\S+\s+import|using\s+[A-Z]|require\()")
BEHAVIOR_WORDS = re.compile(r"\b(delete|remove|cancel|immutable|owner|admin|tenant|permission|auth\w*|deprecat\w*|required|optional|default)\b", re.I)


def sh(*args, cwd=None):
    return subprocess.run(args, capture_output=True, text=True, cwd=cwd).stdout


def main():
    if len(sys.argv) < 3:
        print(__doc__); return 2
    base, head = sys.argv[1], sys.argv[2]
    cwd = sys.argv[3] if len(sys.argv) > 3 else None
    root = sh("git", "rev-parse", "--show-toplevel", cwd=cwd).strip()
    if not root:
        print("not a git repo"); return 2

    def grep(pattern, *, fixed=False, globs=None, ignore_case=False):
        # git grep's regex dialect has no \b and no lookarounds, so the regex path runs a
        # loosened -E pattern in git and re-filters every row with Python's `re`.
        cmd = ["git", "grep", "-n", "-I"]
        if fixed:
            cmd.append("-F"); git_pat = pattern
        else:
            cmd.append("-E"); git_pat = re.sub(r"\\b|\(\?[!=<][^)]*\)", "", pattern)
        if ignore_case: cmd.append("-i")
        cmd += ["-e", git_pat, head, "--"] + (globs or SRC_EXCLUDE)
        flags = re.I if ignore_case else 0
        rows = []
        for line in sh(*cmd, cwd=root).splitlines():
            parts = line.split(":", 3)          # <head>:<file>:<line>:<text>
            if len(parts) < 4: continue
            if not fixed and not re.search(pattern, parts[3], flags): continue
            rows.append((parts[1], int(parts[2]), parts[3]))
        return rows

    diff = sh("git", "diff", "-U0", "--no-color", base, head, cwd=root)
    added, removed = defaultdict(list), defaultdict(list)
    cur, new_ln = None, 0
    for line in diff.splitlines():
        if line.startswith("+++ "):
            cur = line[6:] if line.startswith("+++ b/") else None
        elif line.startswith("@@"):
            m = re.search(r"\+(\d+)", line); new_ln = int(m.group(1)) if m else 0
        elif cur and line.startswith("+") and not line.startswith("+++"):
            added[cur].append((new_ln, line[1:])); new_ln += 1
        elif cur and line.startswith("-") and not line.startswith("---"):
            removed[cur].append(line[1:])
    added_set = {(f, n) for f, rows in added.items() for n, _ in rows}
    changed_files = set(added) | set(removed)
    code_added = {f: r for f, r in added.items() if CODE_FILE.search(f) and not GENERATED_HINT.search(f)}
    code_removed = {f: r for f, r in removed.items() if CODE_FILE.search(f) and not GENERATED_HINT.search(f)}
    new_files = {l.split("\t")[-1] for l in sh("git", "diff", "--name-status", base, head, cwd=root).splitlines() if l.startswith("A")}

    out = []
    P = out.append

    def section(title, rows):
        P(f"\n## {title}")
        if len(rows) > MAX_ROWS:
            rows = rows[:MAX_ROWS] + [f"  … {len(rows) - MAX_ROWS} more omitted (large diff — split it?)"]
        out.extend(rows)

    P(f"SWEEP {base}..{head}  files={len(changed_files)} code={len(code_added)}")
    gen = sorted(f for f in changed_files if GENERATED_HINT.search(f))
    if gen: P("generated/lock touched (verify regenerated with source, don't read): " + ", ".join(gen[:12]))
    ws_only = [l.split("\t")[2] for l in sh("git", "diff", "-w", "--numstat", base, head, cwd=root).splitlines() if l.startswith("0\t0\t")]
    if ws_only: P("whitespace/format-only files (unasked refactor?): " + ", ".join(ws_only[:12]))

    # 1. literals & numbers already defined elsewhere
    rows, seen = [], set()
    for f, lines in code_added.items():
        for n, text in lines:
            if IMPORT_LINE.match(text): continue
            for m in STRING_LIT.finditer(text):
                v = m.group(1)
                if v in seen or IDENT_SKIP.search(v): continue
                seen.add(v)
                hits = [(hf, hl) for hf, hl, _ in grep(v, fixed=True) if (hf, hl) not in added_set]
                if hits:
                    rows.append(f'  "{v}" @ {f}:{n} → existing: ' + "; ".join(f"{hf}:{hl}" for hf, hl in hits[:4]))
            if "test" not in f.lower() and not NUMBER_DEF_LINE.search(text):
                for m in NUMBER_IN_LOGIC.finditer(text):
                    v = m.group(1)
                    if v in ("0", "1", "-1", "2", "100"): continue
                    rows.append(f"  number {v} @ {f}:{n}: `{text.strip()[:90]}` → named constant?")
    section("literals added → already exist elsewhere? (p1/p2)", rows)

    # 2. removed imports
    rows = [f"  {f}: {t.strip()[:110]}" for f, lines in code_removed.items() for t in lines if IMPORT_LINE.match(t)]
    section("imports removed (is the definition now spelled inline?)", rows)

    # 3. barrels / re-exports
    rows = [f"  {f}:{n}: {t.strip()[:100]}" for f, lines in code_added.items() for n, t in lines if BARREL.search(t)]
    rows += [f"  new index file: {f}" for f in new_files if re.search(r"(^|/)(index|mod|__init__)\.[a-z]+$", f) and f in code_added]
    section("re-exports / barrels / index files added (grep-ability, check 21)", rows)

    # 4. helpers that may already exist
    rows = []
    for label, pat in HELPER_CONCEPTS:
        where = [f"{f}:{n}" for f, lines in code_added.items() for n, t in lines if re.search(pat, t)]
        if not where: continue
        existing = sorted({hf for hf, hl, _ in grep(pat) if hf not in changed_files})
        rows.append(f"  {label} added @ {', '.join(where[:3])} → existing: {', '.join(existing[:5]) or 'none'}")
    section("new helper concepts → existing implementation elsewhere? (check 11)", rows)

    # 5. abstractions with one implementation
    rows = []
    for f, lines in code_added.items():
        for n, t in lines:
            m = ONE_IMPL_DEF.search(t)
            if not m: continue
            name = m.group(1)
            impls = [(hf, hl) for hf, hl, ht in grep(name, fixed=True)
                     if (hf, hl) != (f, n) and re.search(
                         rf"(implements|extends)\s+[^{{]*\b{name}\b|\b(class|record|struct)\s+\w+[^{{;]*:\s*[^{{;]*\b{name}\b|\bimpl\b.*\b{name}\b|<\s*{name}\s*,", ht)]
            rows.append(f"  {name} @ {f}:{n} → implementations: {len(impls)}" + ("  ← one-impl abstraction? (check 10)" if len(impls) <= 1 else ""))
    section("interfaces/abstract types added → implementation count", rows)

    # 6. exported symbols with zero readers
    rows, names = [], set()
    for f, lines in code_added.items():
        if "test" in f.lower(): continue
        for n, t in lines:
            m = SYMBOL_DEF.match(t)
            if not m or not EXPORTED.match(t): continue
            if re.match(r"\s+(const|let|var)\b", t) and not re.match(r"\s*(export|public)\b", t): continue
            name = m.group(1)
            if len(name) < 4 or name in ("const", "return", "export", "async", "await", "string", "number"): continue
            if len(name) >= 6: names.add(name)
            hits = grep(rf"\b{re.escape(name)}\b")
            outside = [1 for hf, hl, _ in hits if hf != f]
            same = [1 for hf, hl, _ in hits if hf == f and hl != n]
            if not outside:
                rows.append(f"  {name} @ {f}:{n} → readers: 0 other files, {len(same)} same file" + ("  ← ZERO readers anywhere (check 12 / p21)" if not same else ""))
    section("exported symbols added with no reader outside their file", rows)

    # 7. docs mentioning changed symbols / behavior words
    rows, seen = [], set()
    for f, lines in code_removed.items():
        for t in lines:
            m = SYMBOL_DEF.match(t)
            if m and len(m.group(1)) >= 6: names.add(m.group(1))
    for name in sorted(names):
        for hf, hl, ht in grep(name, fixed=True, globs=DOC_GLOBS)[:2]:
            if (hf, hl) not in seen:
                seen.add((hf, hl)); rows.append(f"  {name} → {hf}:{hl}: {ht.strip()[:100]}")
    words = set()
    for lines in list(code_removed.values()) + [[t for _, t in l] for l in code_added.values()]:
        for t in lines:
            words.update(w.lower() for w in BEHAVIOR_WORDS.findall(t))
    for w in sorted(words):
        for hf, hl, ht in grep(rf"\b{w}", globs=DOC_GLOBS, ignore_case=True)[:2]:
            if (hf, hl) not in seen:
                seen.add((hf, hl)); rows.append(f"  '{w}' → {hf}:{hl}: {ht.strip()[:100]}")
    section("docs mentioning touched symbols / behavior words (doc made false? check 14)", rows)

    # 8. loops with await/query inside
    rows = []
    for f, lines in code_added.items():
        for i, (n, t) in enumerate(lines):
            if not LOOP_START.search(t): continue
            body = " ".join(x for _, x in lines[i + 1:i + 5])
            if not AWAIT_OR_QUERY.search(body): continue
            bulk = []
            for obj, meth in re.findall(r"\b([a-zA-Z_]\w*)\.(\w+)\(", body)[:3]:
                bulk += [f"{hf}:{hl} {ht.strip()[:70]}" for hf, hl, ht in grep(rf"\b{meth}s?\w*\s*\(\s*\w*(ids|Ids|keys|list|\[\])") if hf not in changed_files][:2]
            rows.append(f"  {f}:{n} `{t.strip()[:80]}` → bulk candidates: {'; '.join(bulk) or 'none found'}")
    section("loops containing await/query (N+1? check 16) → bulk method nearby?", rows)

    # 9. tests weakened, debt markers, proxy checks
    section("tests skipped/focused (check 8)",
            [f"  {f}:{n}: {t.strip()[:100]}" for f, lines in code_added.items() for n, t in lines if SKIPPED_TEST.search(t)])
    rows = [f"  {f}:{n}: {t.strip()[:100]}" for f, lines in code_added.items() for n, t in lines if DEBT.search(t)]
    for f, lines in code_added.items():
        if EMPTY_CATCH.search("\n".join(t for _, t in lines)): rows.append(f"  {f}: empty catch / except-pass")
    section("debt markers / swallowed errors (declared + task filed? check 7)", rows)
    section("proxy checks (string/id shape standing in for a real flag? p11)",
            [f"  {f}:{n}: {t.strip()[:100]}" for f, lines in code_added.items() for n, t in lines if PROXY_CHECK.search(t)])

    print("\n".join(out))
    return 0


if __name__ == "__main__":
    sys.exit(main())
