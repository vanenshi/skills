#!/usr/bin/env python3
"""WCAG 2.x contrast checker.

Usage:
  contrast.py FG BG [FG BG ...]          check pairs
  contrast.py --large FG BG              large text or UI part (needs 3:1)
  contrast.py --alpha 0.6 FG BG          FG drawn at that opacity over BG
  contrast.py --suggest FG BG            also print the nearest passing FG

Colors: #rgb, #rrggbb, or #rrggbbaa (alpha is blended over BG).
Exit code 1 if any pair fails, so it can gate a check.
"""
import sys


def parse(c):
    c = c.strip().lstrip("#")
    if len(c) in (3, 4):
        c = "".join(ch * 2 for ch in c)
    if len(c) not in (6, 8):
        raise ValueError(f"bad color: {c}")
    rgb = tuple(int(c[i:i + 2], 16) for i in (0, 2, 4))
    a = int(c[6:8], 16) / 255 if len(c) == 8 else 1.0
    return rgb, a


def blend(fg, a, bg):
    return tuple(round(f * a + b * (1 - a)) for f, b in zip(fg, bg))


def lum(rgb):
    def ch(v):
        s = v / 255
        return s / 12.92 if s <= 0.04045 else ((s + 0.055) / 1.055) ** 2.4
    r, g, b = (ch(v) for v in rgb)
    return 0.2126 * r + 0.7152 * g + 0.0722 * b


def ratio(a, b):
    la, lb = lum(a), lum(b)
    hi, lo = max(la, lb), min(la, lb)
    return (hi + 0.05) / (lo + 0.05)


def hexs(rgb):
    return "#%02x%02x%02x" % rgb


def suggest(fg, bg, need):
    """Move FG toward black or white (whichever reaches `need` sooner)."""
    best = None
    for target in ((0, 0, 0), (255, 255, 255)):
        for step in range(1, 101):
            t = step / 100
            c = tuple(round(f + (g - f) * t) for f, g in zip(fg, target))
            if ratio(c, bg) >= need:
                if best is None or step < best[0]:
                    best = (step, c)
                break
    return best[1] if best else None


def main(argv):
    need, alpha, want_suggest, colors = 4.5, None, False, []
    i = 0
    while i < len(argv):
        a = argv[i]
        if a == "--large":
            need = 3.0
        elif a == "--alpha":
            i += 1
            alpha = float(argv[i])
        elif a == "--suggest":
            want_suggest = True
        elif a in ("-h", "--help"):
            print(__doc__)
            return 0
        else:
            colors.append(a)
        i += 1
    if not colors or len(colors) % 2:
        print(__doc__)
        return 2

    failed = False
    for fg_s, bg_s in zip(colors[::2], colors[1::2]):
        (fg, fa), (bg, _) = parse(fg_s), parse(bg_s)
        if alpha is not None:
            fa = alpha
        shown = blend(fg, fa, bg)
        r = ratio(shown, bg)
        # Truncate, never round up to a pass.
        r_txt = f"{int(r * 100) / 100:.2f}"
        ok = r >= need
        failed |= not ok
        aaa = " (AAA)" if need == 4.5 and r >= 7 else ""
        note = f" drawn as {hexs(shown)}" if fa < 1 else ""
        print(f"{'PASS' if ok else 'FAIL'}  {r_txt}:1  need {need}:1  {fg_s} on {bg_s}{note}{aaa}")
        if not ok and want_suggest:
            s = suggest(shown, bg, need)
            if s:
                print(f"      nearest passing foreground: {hexs(s)} ({int(ratio(s, bg) * 100) / 100:.2f}:1)")
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
