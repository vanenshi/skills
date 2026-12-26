# Color and contrast

## Contrast: the gate

| What | Minimum (WCAG 2.x AA) |
|---|---|
| Body text, labels, placeholder text, link text | 4.5:1 |
| Large text (≥ 24 px, or ≥ 18.7 px bold) | 3:1 |
| UI parts needed to understand or operate: input borders, icons, focus ring, chart marks, toggle states | 3:1 |
| Disabled controls, pure decoration, logos | No requirement, but disabled must still look disabled, not invisible |
| AAA body text (use for long reading and for low-vision audiences) | 7:1 |

**Compute every pair. Do not judge by eye and do not trust example values from any guide.**

```bash
python3 scripts/contrast.py '#6b7280' '#ffffff'            # one pair
python3 scripts/contrast.py --large '#3b82f6' '#ffffff'    # large text or UI part
python3 scripts/contrast.py --alpha 0.6 '#111827' '#ffffff'  # text drawn at 60% opacity
python3 scripts/contrast.py --suggest '#9ca3af' '#ffffff'  # nearest passing color
```

The script truncates instead of rounding, and exits 1 on any failure. Leave a margin: a pair at
4.51 breaks with the next token tweak.

Pairs to check, every time:
- Each text color on **every** surface it can land on (page, card, tinted panel, selected row, hover row).
- Links, small text and muted text on tinted backgrounds.
- Button label on the button, in default, hover, active and disabled states.
- Placeholder text. Error, warning and success text on their backgrounds.
- Focus ring against both the control and the page.
- Text on images or gradients: check the worst spot, or put the text on a solid box.
- Both themes.

Reference values (computed):

| Pair | Ratio | Verdict |
|---|---|---|
| `#6b7280` on `#ffffff` | 4.83 | pass |
| `#6b7280` on `#f3f4f6` | 4.39 | fail: use `#4b5563` on tinted surfaces |
| `#9ca3af` on `#ffffff` | 2.53 | fail as text; disabled or decoration only |
| `#94a3b8` on `#ffffff` | 2.56 | fail as text, although many kits call it "muted" |
| `#767676` on `#ffffff` | 4.54 | pass, with no margin |
| `#3b82f6` on `#ffffff` | 3.67 | fail for normal text and for white labels on it; `#2563eb` gives 5.16 |
| `#71717a` on `#18181b` | 3.66 | fail (a common dark-mode placeholder) |
| `#f97316` on `#ffffff` | 2.80 | fail even as a UI part |

Text hierarchy by opacity (60%, 40%) must be measured as drawn; 40% almost always fails.

Tools for a second opinion: browser DevTools contrast checker, axe, Lighthouse. For color-vision
deficiency, use the DevTools rendering emulation.

## Color system

**Roles, not swatches.** Define colors by job and use tokens, never raw hex in components:
- Surfaces: canvas, raised, overlay.
- Text: primary, secondary, muted, on-accent.
- Borders: subtle, strong, focus.
- Action: the one accent (primary button, links, selection, focus).
- Status: success, warning, error, info, each with text, background and border variants.
- Data: a separate series palette for charts.

Three layers: primitive scale (grey-100…900) → semantic role (text-muted) → component (button-bg).
A theme remaps the semantic layer only.

**Rules**
- One accent. A product interface is 90–95% neutral; the accent marks what is actionable or selected.
- Each color has one job. The action color never also means a status.
- Red is for errors and destructive actions only, never a neutral primary.
- **Never color alone.** Pair every status color with a word, icon or shape. About 8% of men cannot tell some colors apart; red/green as the only difference fails them.
- Grey text on a colored background looks washed out: use a darker or lighter shade of that background's hue.
- Tinted neutrals (slightly warm or cool greys) add cohesion; plain grey is also fine. Pick one and hold it.
- Avoid pure `#000` on pure `#fff` for large text areas; an off-black such as `#111827` reads softer and still passes easily.
- The most urgent state stands out most; calm states stay recognizable but quiet.
- Build the layout in greyscale first; add color last. If hierarchy fails in grey, color will not save it.
- For new palettes, OKLCH gives even lightness steps; lower the chroma near white and black.
- Follow the product's existing brand colors and tokens before inventing any. If a brand color fails contrast as text, keep it for fills and large shapes and derive a darker text variant.

## Dark mode

Dark mode is a second design, not an inversion.

- Background dark grey (around `#18181b`), not pure black. Text off-white (around `#fafafa`); secondary around `#a1a1aa`.
- Elevation is shown by a **lighter surface**, not a shadow. Step lightness a few percent per level.
- Lighten and desaturate the accent. On a light accent, the label may need to be dark: measure it.
- Borders as low-opacity white (6–12%).
- Light text on dark needs slightly more line height and weight to read as well.
- Re-run the contrast script for every pair and the focus ring in the dark theme. Passing in light proves nothing about dark.
- Images, shadows, charts and status colors each need a dark variant.

## Type and targets (the visual floor)

- Body text 16 px on the web; 14 px only for secondary text and dense data tables; never below 12 px.
- Line length 45–75 characters. Line height: body 1.5–1.7, UI 1.3–1.4, headings 1.0–1.25.
- Type scale from a ratio (1.2 dense, 1.25 most product UI). Weight and color separate levels better than size alone.
- Targets ≥ 24×24 CSS px; 44×44 for touch and primary actions; 8 px between adjacent targets.
- Focus ring ≥ 2 px, 3:1 against its surroundings, never removed without a replacement.
- Test at 320, 390, 768, 1024 and 1440 px, and at 200% zoom.

## Review output for a color pass

```
Pair                         Where                Ratio   Need   Verdict   Fix
text-muted on surface-raised card meta, light     4.39    4.5    FAIL      use grey-600 (#4b5563, 6.86)
white on accent              primary button       3.67    4.5    FAIL      accent → #2563eb (5.16)
focus ring on canvas         all inputs, dark     2.10    3.0    FAIL      ring → #93c5fd
```

List every pair you checked, not only the failures, so the user can see the coverage.
