# Setup, from zero

You need a computer with Python 3.9 or later, git and a web browser. Nothing else is installed.

## 1. Get the code

```sh
git clone https://github.com/airacoda/open-kanban-board.git
cd open-kanban-board
python3 --version          # 3.9 or later
```

## 2. Build the sample board

```sh
python3 -I source/build_sample_board.py
python3 -I source/build_sample_initiatives.py
```

Each prints the file it wrote, in `design/`.

## 3. Open it

```sh
open design/board-sample.html            # macOS
xdg-open design/board-sample.html        # Linux
start design\board-sample.html           # Windows
```

Try the theme picker in the header (Midnight, Paper, Prism Deck, System). Tap an initiative row to open its page. Tap "Open" on the Keys tile for the Keys page. Add `?theme=prism` to the address to pick a theme by link.

## 4. Make it your board

1. Copy the example adapter: `cp source/build_sample_board.py source/build_board.py`.
2. Replace the invented data in the copy with reads from your own sources. The shapes are in [DATA-MODEL.md](DATA-MODEL.md):
   - `R`: your initiatives in your rank order, each with its cards, seats, ETA and history.
   - `QS`: the questions waiting on you, each tagged to an initiative (or none).
   - `keysspec` and the readings: your model keys, your ceilings, your usage numbers.
3. Change the header text (the `Acme` strings) and the output path at the bottom of the file.
4. Record history on every run: call `initiatives_ref.record_history(path, {rank: (done, scope)}, now)` and `keys_ref.append_hourly(path, now, key_id, reading)`. Both guard against more than one line per hour.
5. Run it: `python3 -I source/build_board.py`.

## 5. Pick or make a skin

Set your default themes and add your own in `source/themes/`. See [THEMING.md](THEMING.md).

## 6. Refresh it

Run your builder every 5 minutes.

- macOS or Linux, cron: `*/5 * * * * cd /path/to/open-kanban-board && /usr/bin/python3 -I source/build_board.py >> board.log 2>&1`
- macOS launchd: a LaunchAgent with `StartInterval` 300 running the same command.
- Windows: Task Scheduler, repeat every 5 minutes.

## 7. Serve it to the owner only

The page shows your team's work. Serve it privately. See [SECURITY-MODEL.md](SECURITY-MODEL.md).

- On one machine: open the file directly.
- On a private network: `python3 -m http.server 8080 --bind 127.0.0.1 --directory design` behind a private network or VPN you trust, or any static server behind an authenticating proxy.
- Never put an owner's board on the public internet without authentication.

## 8. Check it

Walk the acceptance checklists in [../STANDARD.md](../STANDARD.md) section 9, [../INITIATIVES.md](../INITIATIVES.md), [../QUESTIONS.md](../QUESTIONS.md) and [../KEYS.md](../KEYS.md) at 1280, 1032 and 420 px, in a light and a dark theme.
