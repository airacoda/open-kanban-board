# Operations

## Running

Your builder (a copy of `source/build_sample_board.py` with your own reads) is the only moving part. Run it on a timer, every 5 minutes (see [SETUP.md](SETUP.md) step 6). Each run:

1. Reads your sources.
2. Appends one history line per initiative and per key, at most once an hour.
3. Writes the page.

Write the page atomically so a reader never sees half a file: write to `board.html.tmp`, then rename over `board.html`.

If a source fails, keep the last good data and say so in one line on the page ("Could not read the tracker. Showing data from 08:27."). Never fill a gap with invented numbers.

## Watching it

- The page header shows the read time. If it stops moving, the timer or a source has failed.
- Log each run's exit code and duration. A run should take seconds.
- Keep history files small: a year of hourly lines for ten initiatives is under 10 MB.

## Updating

1. Read `CHANGELOG.md` for what changed.
2. `git pull` (or `git fetch --tags` and check out the new tag).
3. Rebuild the samples (`python3 -I source/build_sample_board.py`) and look at them.
4. Run your own builder once by hand and look at the result in a light and a dark theme, at desktop and phone width.
5. Write the version you now follow into a stamp file next to your board (for example `board.stamp` holding `1.0.0`).

Your theme files and your builder are yours: keep them in your own files (`source/themes/<yours>.css`, `source/build_board.py`) so an update does not overwrite them.

## Rollback

Keep it to one command.

- Code: `git checkout v1.0.0` (the last tag that worked), rebuild.
- Page: keep the previous `board.html` as `board.prev.html` on each run; to roll back, copy it back and pause the timer.
- History files are append-only and survive any rollback.

## Versioning

`VERSION` holds the standard's version. Minor versions add to the standard; a major version may change a rule. Each release is a signed git tag.
