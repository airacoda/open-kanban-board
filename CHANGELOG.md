# Changelog

## 1.0.0 (16 Dec 2026)

First public release.

- The board standard (`STANDARD.md`): layouts, components, status logic (red only for "owner, now"), accessibility bar and acceptance checklist.
- Initiatives as the owner's inbox (`INITIATIVES.md`): one row per roadmap initiative in the owner's rank, percent done, burndown with a scope line, seats, ETA, hourly history.
- Questions inside initiatives (`QUESTIONS.md`): a Do first box, top 2 blocking questions per initiative, one focus page per initiative, read-only answering for phase 1.
- Keys tile (`KEYS.md`): one tile for every model key the team uses, with burn rate, full-by time, ceilings and a week chart.
- Themes (`source/themes/`, `source/theme_ref.py`): a token system, a theme picker that remembers the viewer's choice and follows the device by default, and three skins: Midnight (dark), Paper (light) and Prism Deck (holographic command deck). Drop in one CSS file to add your own.
- Brand-neutral reference renderers in `source/` and sample pages with invented data in `design/`.
- Documentation in `docs/`: overview, architecture, setup, configuration, data model, theming, security model, operations, FAQ, troubleshooting, and screenshots of every screen in light and dark at desktop and phone width.
