# Theming guide

Skin your board any way you like. A theme changes how the board looks; it never changes what a colour means.

![Prism Deck theme](screens/board-prism-desktop.png)

## The themes that ship

| Id | Name | Scheme | Look |
|---|---|---|---|
| `midnight` | Midnight | dark | Calm navy, blue accent. Default on dark devices. |
| `paper` | Paper | light | Plain light, blue accent. Default on light devices. |
| `prism` | Prism Deck | dark | A holographic command deck: deep-space ground, projection grid, glass panels with light edges, cyan light, faint scanlines. |

Screenshots: [Midnight](screens/board-midnight-desktop.png), [Paper](screens/board-paper-desktop.png), [Prism Deck](screens/board-prism-desktop.png), [Prism Deck on a phone](screens/board-prism-phone.png).

## How it works

1. `source/themes/tokens.css` sets the structure: type scale, spacing, radius, motion. No colours.
2. Each theme file sets colours (and may override any token) inside `:root[data-theme="<id>"]`.
3. `source/theme_ref.py` finds every theme file by its header line, inlines the CSS and builds the picker.
4. `source/board.js` applies the choice: URL `?theme=` first, then the saved pick, then the device setting ("System").

## Make your own in five minutes

1. Copy the template: `cp source/themes/template.css source/themes/harbor.css`.
2. Edit line 1: `/* theme: harbor | Harbor | light */` (id, the name in the picker, light or dark).
3. Change the selector to `:root[data-theme="harbor"]` and set `color-scheme` to match.
4. Set your colours. Keep the rules below.
5. Rebuild: `python3 -I source/build_sample_board.py`. Your theme is in the picker. Try `?theme=harbor`.

To make it the default, set `DEFAULT_DARK` or `DEFAULT_LIGHT` in `source/theme_ref.py`. To ship only your theme, delete the others from `source/themes/`.

## Rules every theme keeps

1. `--status-now` is red and means "owner, you, now". Nothing else uses it.
2. `--status-risk` is amber and means at risk.
3. `--status-ok` is distinct from the accent.
4. The accent is never a status.
5. Text passes WCAG AA (4.5:1) on `--bg`, `--panel` and `--panel-2`. Check `--fg-3` especially.
6. Decoration (glows, grids, scanlines, blur) is scoped to the theme and switched off under `prefers-reduced-motion` or `prefers-reduced-transparency`.

## Every colour token

| Token | Used for |
|---|---|
| `--bg`, `--bg-2` | Page ground; phone top bar. |
| `--panel`, `--panel-2`, `--input` | Tiles, cards, accordions; raised surfaces; inputs. |
| `--fg`, `--fg-2`, `--fg-3` | Text: primary, secondary, tertiary. |
| `--hairline`, `--border`, `--border-strong` | Dividers and borders. |
| `--accent`, `--accent-text`, `--accent-soft`, `--accent-border`, `--accent-glow`, `--primary`, `--on-accent` | Brand: links, focus, "working", primary buttons. |
| `--status-now`, `-text`, `-soft`, `-border` | Red: owner, now. |
| `--status-risk`, `-text`, `-soft`, `-border` | Amber: at risk. |
| `--status-neutral`, `-text`, `-soft`, `-border` | Neutral pills and badges. |
| `--status-ok`, `--status-ok-text` | The ok dot. |
| `--seat-working`, `--seat-idle`, `--seat-blocked` | Seat avatar dots. |
| `--chart-1`, `--chart-line`, `--chart-area`, `--chart-ideal`, `--chart-grid`, `--chart-axis-text` | Burndowns and the Keys chart. |
| `--meter-track`, `--meter-fill` | Progress bars. |
| `--shadow-xs`, `--focus-ring`, `--glow-primary` | Elevation, keyboard focus, the one glowing button. |
| `--pattern-dot-grid`, `--pattern-dot-grid-size` | Page background image(s). Accepts a comma list. |
| `--logo-plate`, `--stem` | Logo backing plate; logo stroke. |
| `--ground`, `--ink`, `--muted`, `--soft`, `--line`, `--card`, `--ok`, `--part`, `--no`, `--teal`, `--claret` | Compatibility aliases. Keep them pointing at the tokens above. |

## Structural tokens (optional overrides)

`--font-sans`, `--font-mono`, `--text-*` (eyebrow, xs, sm, base, md, lg, xl, 2xl, stat, stat-lg), `--leading-*`, `--weight-*`, `--tracking-*`, `--space-*`, `--page-max`, `--page-pad`, `--gutter`, `--radius-*`, `--ease-out`, `--dur-*`, `--z-*`. See `source/themes/tokens.css` for values.

## Fonts

The shipped themes use system font stacks, so nothing loads from the network. To use a web font, add an `@font-face` (self-hosted) or a stylesheet link to your page and name it in `--font-sans` or `--font-mono` in your theme.

## Brand

Swap the header text, add a logo inside `.lock` and `.topbar`, and map your brand colours onto the accent tokens. Keep red reserved for "owner, now" even if your brand uses red: pick another accent.
