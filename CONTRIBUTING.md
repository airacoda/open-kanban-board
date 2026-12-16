# Contributing

Thanks for helping.

1. Open an issue first for anything bigger than a small fix, so we can agree on the change.
2. Keep the standard's rules: red only for "owner, now", plain English, no emoji, no exclamation marks, no em or en dashes in copy.
3. Reference code stays brand-neutral and source-neutral: renderers take plain data and theme variables, never read a source or hard-code a colour.
4. Use invented sample data only. Never commit real names, hostnames, tokens or board snapshots.
5. If you change a renderer, a theme or the CSS, rebuild the sample pages (`python3 -I source/build_sample_board.py` and `python3 -I source/build_sample_initiatives.py`), check them in a light and a dark theme at desktop and phone width, and commit them with the change.
6. New themes are welcome in `source/themes/`: original art and names only, and they must keep the status colour rules in `docs/THEMING.md`.
7. A change to the standard itself bumps `VERSION` and adds a `CHANGELOG.md` entry.

By contributing you agree your work is released under the MIT License.
