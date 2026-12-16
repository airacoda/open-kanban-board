# Troubleshooting

| Symptom | Likely cause | Fix |
|---|---|---|
| `ModuleNotFoundError: initiatives_ref` | Builder run from a folder that is not `source/`'s parent, or copied elsewhere | Keep builders in `source/`; they add their own folder to the import path. |
| `SyntaxError` on start | Python older than 3.9 | `python3 --version`; install 3.9 or later. |
| My theme is not in the picker | Missing or malformed header line | Line 1 must be exactly `/* theme: <id> \| <Label> \| light */` (or `dark`). Run `python3 -I source/theme_ref.py` to list what it finds. |
| My theme is listed but looks like Midnight | Selector id does not match the header id | Use `:root[data-theme="<id>"]` with the same id. |
| Theme resets on every visit | Some browsers block localStorage for `file://` pages, or private browsing clears it | Serve the page over http, or use `?theme=<id>`. |
| `?theme=` does nothing | Unknown id | Ids are lowercase, digits and dashes. Unknown ids fall back to System. |
| Text hard to read in my theme | Contrast below AA | Check `--fg-2`, `--fg-3` on `--panel` with a contrast checker; aim for 4.5:1. |
| Burndown shows one dot | Only one history point so far | History starts on the first run and fills hourly. Do not back-fill. |
| Keys tile says "No rate yet" | Fewer than 3 readings in the last 6 hours | Wait; or check `append_hourly` is called every run. |
| Keys tile says "no usage source yet" | `reading` is None | Your adapter could not read the usage number. Fix the read; the tile says what is missing. |
| Reading shows "N min old" | The usage reading is older than `STALE_MIN` | Check whatever writes the usage number. |
| A question shows under "Not tied" | Its `initiative` is None or a rank the board does not have | Tag it with a current rank, or give `untaggedWhy`. |
| Every question shows as not tied | `R` was None | The initiatives could not be built; check the adapter. The page says so in a notice. |
| Tapping a row does nothing | JavaScript off is fine (pages use `:target`); a broken anchor is not | Check each initiative has a unique `id`. |
| Phone layout on a desktop | Window narrower than 640 px | Expected: layouts follow the window width (640, 900, 1200 px). |
| Sideways scroll on a phone | A long unbroken string in a title | Titles should be plain English; ticket ids belong in footers. |
