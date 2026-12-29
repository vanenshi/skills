#!/usr/bin/env python3
"""Hot spots and cross-module co-change from git history. Facts for the review brief.

    python3 hotspots.py [repo-dir] [--since "12 months ago"] [--depth 2] [--top 15]

Prints three capped sections:
  1. churn per file      (commits that touched it)
  2. churn per module    (module = first --depth path segments)
  3. co-change           (file pairs from DIFFERENT modules that change in the same commit)

A pair that co-changes often across a module line is a candidate leaking seam. Heuristic and
language-agnostic. Ceiling: commits that touch more than 40 files are skipped as bulk changes
(renames, formatters), and merges are ignored; a repo that squashes whole features into one
commit shows weaker co-change. Self-check: python3 hotspots.py --selftest
"""
import argparse
import re
import subprocess
import sys
from collections import Counter
from itertools import combinations

SKIP = re.compile(
    r"(^|/)(node_modules|dist|build|bin|obj|vendor|\.next|coverage|generated|gen|[Mm]igrations)/"
    r"|\.(lock|snap|min\.\w+|map|svg|png|jpe?g|gif|ico|pdf|csv|md|mdx|txt)$"
    r"|(^|/)(package-lock\.json|pnpm-lock\.yaml|yarn\.lock|\.gitignore)$"
    r"|\.(Designer|g)\.cs$"
)
BULK = 40


def module_of(path, depth):
    parts = path.split("/")
    return "/".join(parts[:depth]) if len(parts) > depth else "/".join(parts[:-1]) or "."


def analyse(commits, depth):
    files, modules, pairs = Counter(), Counter(), Counter()
    for changed in commits:
        changed = sorted({f for f in changed if not SKIP.search(f)})
        if not changed or len(changed) > BULK:
            continue
        files.update(changed)
        modules.update({module_of(f, depth) for f in changed})
        for a, b in combinations(changed, 2):
            if module_of(a, depth) != module_of(b, depth):
                pairs[(a, b)] += 1
    return files, modules, pairs


def read_commits(repo, since):
    out = subprocess.run(
        ["git", "-C", repo, "log", "--no-merges", f"--since={since}", "--name-only", "--pretty=format:%x00"],
        capture_output=True, text=True, check=True).stdout
    return [[line for line in block.splitlines() if line.strip()] for block in out.split("\x00")]


def selftest():
    commits = [["api/orders/a.ts", "web/cart/b.ts"], ["api/orders/a.ts", "web/cart/b.ts", "api/orders/c.ts"],
               ["api/orders/a.ts", "yarn.lock"], [f"x/y/f{i}.ts" for i in range(BULK + 1)]]
    files, modules, pairs = analyse(commits, 2)
    assert files["api/orders/a.ts"] == 3 and "yarn.lock" not in files, files
    assert modules["api/orders"] == 3 and "x/y" not in modules, modules
    assert pairs[("api/orders/a.ts", "web/cart/b.ts")] == 2, pairs
    assert ("api/orders/a.ts", "api/orders/c.ts") not in pairs, pairs
    print("selftest ok")


def main():
    p = argparse.ArgumentParser()
    p.add_argument("repo", nargs="?", default=".")
    p.add_argument("--since", default="12 months ago")
    p.add_argument("--depth", type=int, default=2)
    p.add_argument("--top", type=int, default=15)
    p.add_argument("--selftest", action="store_true")
    a = p.parse_args()
    if a.selftest:
        return selftest()
    try:
        commits = read_commits(a.repo, a.since)
    except subprocess.CalledProcessError as e:
        sys.exit(f"git log failed (is {a.repo} a git repo?): {e.stderr.strip()}")
    files, modules, pairs = analyse(commits, a.depth)
    print(f"# {len(commits)} commits since {a.since}, module depth {a.depth}")
    print("\n## churn per file")
    for f, n in files.most_common(a.top):
        print(f"{n:4d}  {f}")
    print("\n## churn per module")
    for m, n in modules.most_common(a.top):
        print(f"{n:4d}  {m}")
    print("\n## cross-module co-change (pairs seen 3+ times)")
    shown = [(pr, n) for pr, n in pairs.most_common(a.top) if n >= 3]
    for (x, y), n in shown:
        print(f"{n:4d}  {x}  <->  {y}")
    if not shown:
        print("none")


if __name__ == "__main__":
    main()
