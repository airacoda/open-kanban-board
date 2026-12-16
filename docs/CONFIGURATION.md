# Configuration

There is no config file. Settings live where they are used: module constants, the data you pass in, theme files, and the page URL. This page lists every one.

## Themes (`source/theme_ref.py`, `source/themes/`)

| Setting | Default | What it does |
|---|---|---|
| `THEME_DIR` | `source/themes` | Folder scanned for theme files. |
| `DEFAULT_DARK` | `midnight` | Theme used under "System" when the device prefers dark. |
| `DEFAULT_LIGHT` | `paper` | Theme used under "System" when the device prefers light. |
| Theme header line | | `/* theme: <id> \| <label> \| <light\|dark> */` on line 1 of a theme file. Files without it are ignored. |
| `switcher(label=...)` | `"Theme"` | The picker's label. |
| Tokens | `source/themes/tokens.css` | Type scale, spacing, layout widths, radius, motion. Any theme may override them. Full list in [THEMING.md](THEMING.md). |

## In the browser (`source/board.js`)

| Setting | Values | What it does |
|---|---|---|
| `?theme=<id>` in the URL | any installed theme id, or `auto` | Picks the theme for this view. Wins over the saved choice. Unknown ids fall back to `auto`. |
| `localStorage["board-theme"]` | theme id or `auto` | The viewer's saved pick, set by the picker. |
| `dark`, `light` | legacy ids | Mapped to `midnight` and `paper`. |
| `#<anchor>` in the URL | `focus-ini-<rank>`, `focus-keys`, `focus-none`, `inbox`, any section id | Opens that page or section, including nested `<details>`. |

## Questions (`source/questions_ref.py`, `source/inbox_ref.py`)

| Setting | Default | What it does |
|---|---|---|
| `inbox_ref.ANSWER` | `"Answer in the owner's chat for now"` | The line each card ends with in phase 1. Word it for your own answer place. |
| `questions_ref.top(qs, n=2)` | 2 | Questions shown open under each initiative. The standard says 2. |
| `SEV_LABEL` | release, blocks, wait | Pill words for the three severities. |
| `PROD_RE` | `\bproduction\b` | A question whose text mentions production counts as holding production. |
| `INI_RE`, `DOFIRST_RE` | | Optional tag parser for questions kept as text lines: `Initiative: 2`, `Initiative: none (why)`, `Do first: yes`. |
| `D["tracker"]` | `"the tracker"` | How the "Not tied" page names your tracker. |
| `D["unmappedNote"]` | `"open cards on no initiative"` | The count label on the "Not tied" row. |
| `D["stalledIds"]` | set | Card ids with no movement for a day. You decide what stalled means. |

## Keys (`source/keys_ref.py`)

| Setting | Default | What it does |
|---|---|---|
| `STALE_MIN` | 30 | A reading older than this many minutes shows its age. |
| `RATE_HOURS` | 6 | Burn rate is measured over this many hours. |
| `MIN_POINTS` | 3 | Fewer readings than this in the window shows "No rate yet". |
| `WEEK` | 7 days | Length of the usage window; the week starts at `resetsAt - WEEK`. |
| Key `lines` | per key | The owner's ceilings: `{at, what, owner, label}`. `owner: True` turns red when the pace crosses it before reset. |
| `tile(href=...)` | `#focus-keys` | Where the Keys tile links. |

## Initiatives (`source/initiatives_ref.py`)

| Setting | What it does |
|---|---|
| History path | Any JSONL path you pass to `record_history` / `load_history`. Keep it beside the board. |
| `state` | `ok`, `missing` or `counting`: whether the scope is measured. |
| `tone` | `""`, `risk` or `now`. Only use `now` when a card waits on the owner. |
| `eta` | Your PM's estimate as a clock-time range, or "No ETA yet" with a reason. |
| `kit["collect"]` | Pass `{}` to let the inbox reuse each initiative's parts on its focus page. |

## The kit (passed to every renderer)

| Key | Example | What it is |
|---|---|---|
| `e` | `html.escape` | Escapes every printed value. Do not replace it with a no-op. |
| `pill` | see the sample builder | Renders a status pill: `pill(text, tone, dot)`. |
| `avatar` | see the sample builder | Renders a seat avatar: `avatar(seat_id, status)`. |
| `chev` | SVG string | The accordion chevron. |
| `plain` | `lambda t: t` | Hook to turn raw text into plain English (strip ticket ids, etc.). |
| `collect` | `{}` | Filled by `render_row`, read by `inbox`. |

## Layout tokens worth knowing

`--page-max` (1280px), `--page-pad`, `--gutter`, `--tap-min` (44px), `--kanban-col-w`. Breakpoints are fixed in the CSS at 640, 900 and 1200 px; the standard depends on them.
