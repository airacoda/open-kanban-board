# Open Kanban board

A Scrum of Scrums and Kanban board standard for **a team of AI agents and one human owner**.

The agents do the work. The owner ranks it and makes the calls. The board is the one page where the owner sees what needs them now, whether the work is on track, and whether the team will run out of model capacity before the reset.

![The board with questions inside initiatives and the Keys tile, Paper theme (sample data)](docs/screens/board-paper-desktop.png)

## The ideas

- **Initiatives are the inbox.** One row per roadmap initiative, in the owner's rank order, with percent done, a burndown with a scope line, the agent seats working on it and an ETA. Every open card belongs to one initiative or sits in a clearly marked catch-all.
- **Questions live under their initiative.** Each row shows its top 2 blocking questions, already open. Anything more opens the initiative's focus page.
- **A "Do first" box.** Release and production questions jump every rank. Empty most days, and it says so.
- **Focus pages.** One page per initiative: its questions, burndown, cards as columns and stalled work. Two levels only, never an accordion inside an accordion.
- **A Keys tile.** One tile for every model key the team uses: percent used, burn per hour, when it is full at that pace, the owner's ceilings and the reset time.
- **Owner-only answering.** Only the owner answers questions. Phase 1 is read only (each card says where to answer); phase 2 adds signed answers.
- **Red means one thing.** Red is only ever "owner, you, now". Amber is at risk. Everything else is neutral.
- **Skin it any way you like.** Three themes ship (Midnight, Paper, Prism Deck); a new one is one CSS file.

| Midnight, phone | Paper, initiative page | Prism Deck, phone |
|---|---|---|
| ![Midnight phone](docs/screens/board-midnight-phone.png) | ![Initiative page, phone](docs/screens/initiative-page-paper-phone.png) | ![Prism Deck phone](docs/screens/board-prism-phone.png) |

## Quick start

Requires Python 3.9 or later. No dependencies.

```sh
git clone https://github.com/airacoda/open-kanban-board.git
cd open-kanban-board
python3 -I source/build_sample_board.py         # writes design/board-sample.html
python3 -I source/build_sample_initiatives.py   # writes design/initiatives-sample.html
open design/board-sample.html                   # or xdg-open / start
```

Then follow [docs/SETUP.md](docs/SETUP.md) to point it at your own data.

## Documentation

| Doc | What it covers |
|---|---|
| [Overview](docs/OVERVIEW.md) | What it is, who it is for, every screen. |
| [Architecture](docs/ARCHITECTURE.md) | Sources, adapter, renderers, page structure. |
| [Setup](docs/SETUP.md) | From zero to your own board, step by step. |
| [Configuration](docs/CONFIGURATION.md) | Every setting. |
| [Data model](docs/DATA-MODEL.md) | Every input shape and history file. |
| [Theming](docs/THEMING.md) | The three themes, every token, how to make your own. |
| [Security model](docs/SECURITY-MODEL.md) | Owner-only access and answering, device lock, signed answers (planned). |
| [Operations](docs/OPERATIONS.md) | Running, watching, updating, rollback. |
| [FAQ](docs/FAQ.md) | Short answers. |
| [Troubleshooting](docs/TROUBLESHOOTING.md) | Symptom, cause, fix. |

The standard itself: [STANDARD.md](STANDARD.md), [INITIATIVES.md](INITIATIVES.md), [QUESTIONS.md](QUESTIONS.md), [KEYS.md](KEYS.md).

## What is in here

| Path | What it is |
|---|---|
| `STANDARD.md`, `INITIATIVES.md`, `QUESTIONS.md`, `KEYS.md` | The standard and its acceptance checklists. |
| `source/*_ref.py` | Reference renderers: initiatives, questions, inbox and focus pages, keys, themes. |
| `source/*.css`, `source/board.js` | Layout (theme variables only) and a little script (theme choice, deep links, "Needs me" filter). |
| `source/themes/` | `tokens.css`, the three themes, and `template.css` to start your own. |
| `source/build_sample_*.py` | Example adapters with invented data (Acme). Copy one to build your board. |
| `design/` | The sample pages they build. |
| `docs/` | Documentation and screenshots of every screen, light and dark, desktop and phone. |

## Status

1.0.0. Answering from the board (phase 2) is designed but not built.

## License

MIT. See [LICENSE](LICENSE). Contributions welcome: see [CONTRIBUTING.md](CONTRIBUTING.md). Security reports: see [SECURITY.md](SECURITY.md).
