# Architecture

```
 your sources                 your adapter (you write)        reference renderers (this repo)        output
 ------------                 ------------------------        -------------------------------        ------
 tracker, GitHub,     --->    read + map to plain dicts  ---> initiatives_ref.render_row()     ---> one static
 agent status files,          (initiatives, questions,        questions_ref (order, group)           HTML page
 PM question list,            key readings)                   inbox_ref.inbox()                      (inline CSS + JS)
 usage numbers                record hourly history           keys_ref.analyze() / tile() / page()
                                                              theme_ref.css() / switcher()
```

## Principles

- **Renderers never read a source.** They take plain Python dicts and return HTML strings. This keeps them testable, source-neutral and safe to share.
- **Renderers never hard-code a colour.** Every colour, font, size and radius is a CSS custom property set by a theme.
- **Everything printed is escaped** through `kit["e"]` (normally `html.escape`).
- **No dependencies.** Python 3.9+ standard library and a browser. No build step, no framework.
- **Static output.** The page works from disk, from any static web server, or behind any auth proxy.

## Files

| File | Role |
|---|---|
| `source/initiatives_ref.py` | The initiatives row, burndown SVG, hourly burndown history (`record_history`, `load_history`). |
| `source/questions_ref.py` | Question records: severity, Do first, ordering, grouping by initiative, top N, the "need you" badge. Optional text tag parser. |
| `source/inbox_ref.py` | The Do first box, ranked inbox rows with their top 2 questions, focus pages, the "Not tied" row, the Keys page wrapper. |
| `source/keys_ref.py` | Key usage: hourly history, burn rate, full-by time, ceiling judgement, the Keys tile and Keys page with week chart. |
| `source/theme_ref.py` | Finds theme files, concatenates theme CSS, renders the theme picker. |
| `source/themes/` | `tokens.css` (structure), one file per theme, `template.css` to start your own. |
| `source/board.css`, `initiatives.css`, `inbox.css` | Layout and components. Theme variables only. |
| `source/board.js` | Theme choice and memory, deep links that open nested sections, the "Needs me" filter, phone Kanban accordions. |
| `source/build_sample_board.py` | Example adapter with invented data: the full board. |
| `source/build_sample_initiatives.py` | Example adapter: the initiatives row on its own. |

## Page structure

- Header (desktop and tablet) or sticky top bar (phone), each with the theme picker.
- Summary tiles: Waiting on you, Keys, plus any of your own.
- Do first box.
- The inbox: one row per initiative in rank order, then "Not tied to an initiative".
- Focus pages, shown with the CSS `:target` selector: on a phone the page replaces the list, from 900 px it sits beside it.
- Details accordions (native `<details>`).

No JavaScript is needed to read the board. JavaScript adds theme memory, the filter and deep-link opening.

## Two levels only

An initiative row, then its focus page. Nothing nests deeper. This is a rule of the standard, not a limit of the code.
