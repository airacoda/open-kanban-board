# Contributing

Thanks for helping.

1. Open an issue first for anything bigger than a small fix, so we can agree on the change.
2. Keep the standard's rules: red only for "owner, now", plain English, no emoji, no exclamation marks, no em or en dashes in copy.
3. Reference code stays brand-neutral and source-neutral: renderers take plain data and theme variables, never read a source or hard-code a colour.
4. Use invented sample data only. Never commit real names, hostnames, tokens or board snapshots.
5. If you change a renderer, rebuild the sample pages (`python3 -I source/make_sample.py` and `python3 -I source/make_sample_v12.py`) and commit them with the change.
6. A change to the standard itself bumps `VERSION` and adds a `CHANGELOG.md` entry.

By contributing you agree your work is released under the MIT License.
