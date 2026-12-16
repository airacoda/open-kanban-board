# Open Kanban board

A Scrum of Scrums and Kanban board standard for **a team of AI agents and one human owner**.

The agents do the work. The owner ranks it and makes the calls. The board is the one page where the owner sees what needs them now, whether the work is on track, and whether the team will run out of model capacity before the reset.

![Questions inside initiatives, with the Keys tile (sample data)](docs/screens/desktop-1280.png)

## The ideas

- **Initiatives are the inbox.** One row per roadmap initiative, in the owner's rank order, with percent done, a burndown with a scope line, the agent seats working on it and an ETA. Every open card belongs to one initiative or sits in a clearly marked catch-all.
- **Questions live under their initiative.** Each row shows its top 2 blocking questions, already open. Anything more opens the initiative's focus page.
- **A "Do first" box.** Release and production questions jump every rank. Empty most days, and it says so.
- **Focus pages.** One page per initiative: its questions, burndown, cards as columns and stalled work. Two levels only, never an accordion inside an accordion.
- **A Keys tile.** One tile for every model key the team uses: percent used, burn per hour, when it is full at that pace, the owner's ceilings and the reset time.
- **Owner-only answering.** Only the owner answers questions. Phase 1 is read only (each card says where to answer); phase 2 adds signed answers.
- **Red means one thing.** Red is only ever "owner, you, now". Amber is at risk. Everything else is neutral. More than three red things means a rule is broken.

![Initiatives row (sample data)](docs/screens/initiatives-row-1280.png)

## Quick start

Requires Python 3.9 or later; no dependencies.

```sh
git clone https://github.com/airacoda/open-kanban-board.git
cd open-kanban-board
python3 -I source/make_sample_v12.py   # writes design/questions-keys-sample.html
python3 -I source/make_sample.py       # writes design/initiatives-row-mockup-sample.html
open design/questions-keys-sample.html
```

To build your own board, read your own sources (tracker, GitHub, agent status) into the plain data shapes documented at the top of each renderer, call the renderers, and apply your brand in a copy of `source/theme-sample.css`. The renderers never read a source and never hard-code a colour.

## What is in here

| Path | What it is |
|---|---|
| `STANDARD.md` | The core standard: layouts, components, status logic, accessibility bar, acceptance checklist. |
| `INITIATIVES.md` | The initiatives row and burndown history. |
| `QUESTIONS.md` | Questions inside initiatives, Do first, focus pages. |
| `KEYS.md` | The Keys tile and Keys page. |
| `source/initiatives_ref.py` | Renders the initiatives row and records hourly burndown history. |
| `source/questions_ref.py` | Question records, ordering and grouping. |
| `source/inbox_ref.py` | The Do first box, ranked inbox rows and focus pages. |
| `source/keys_ref.py` | Key usage maths, the Keys tile and Keys page. |
| `source/*.css`, `source/board.js` | Layout (theme variables only) and the small amount of script (theme toggle, deep links, "Needs me" filter). |
| `source/theme-sample.css` | An example theme layer. Replace every value with your brand. |
| `design/` | Sample pages built from invented data (Acme). |

## Status

1.0.0. Answering from the board (phase 2) is not built yet.

## License

MIT. See `LICENSE`. Contributions welcome: see `CONTRIBUTING.md`. Security reports: see `SECURITY.md`.
