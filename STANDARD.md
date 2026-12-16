# The board standard

The core rules every board built on this standard follows. `INITIATIVES.md`, `QUESTIONS.md` and `KEYS.md` extend it. The brand is the only allowed difference between two boards.

## 1. What the board is for

One page that shows how a team of AI agents is doing, read by one human owner. The agents work; the owner decides. The board answers three questions at a glance: what needs me now, is the work on track, and will the team run out of model capacity before the reset.

## 2. The rules that matter most

1. **Red means "owner, you, now." Nothing else is red.** Amber means at risk. Everything else is neutral. If more than three things are red, a rule is being broken.
2. **Glance first, detail second.** A row of tiles on top; everything else in collapsed sections below, each showing its count.
3. **Plain English on the surface.** No ticket numbers, branch names or commit IDs in tiles or card titles. They may appear in small mono text in a card footer or an opened section.
4. **The brand colour is not a status.** Use it for primary actions, focus, "an agent is working" and magnitude charts. It never means good or bad.
5. **Calm and dense.** No emoji, no exclamation marks, no em or en dashes in copy.

Every colour, size and radius is a CSS variable in the theme layer (`source/theme-sample.css` is the example). Use the variables; do not hard-code new values.

## 3. Layouts and breakpoints

One responsive page, not three apps.

| Layout | Viewport (CSS px) | Tiles |
|---|---|---|
| Desktop | 1200 and up | 5-column grid |
| Tablet | 640 to 1199 | 3-column grid, question cards in 2 columns, buttons at least 44 px |
| Phone | under 640 | 2-column grid, sticky 56 px top bar with the red count, Kanban columns as one accordion each, body text 16 px, tap targets at least 44 px |

Above the tiles: the initiatives row (`INITIATIVES.md`). Below: single-column accordions (Release, Velocity and burndown, Who is doing what, Board, Stalled work, Health, Done since yesterday, Done not shipped).

## 4. Components

- **Stat tile.** A link that scrolls to its section and opens it: eyebrow, mono number, one line of context, optional status pill. A 2 px top seam in red or amber only when the tile has that status.
- **Status pill.** Mono, uppercase, with a dot: now (red), risk (amber), neutral, working (brand dot), ok. The word always matches the colour.
- **Accordion.** Native `<details>`/`<summary>` with chevron, title, count badge and, from tablet up, a one-line summary. The badge is neutral unless the section holds a red or amber item.
- **Question card.** Asking agent, wait time, a "Needs you" pill only when it blocks work, the question in one line, and "Blocks: ...". Answering rules are in `QUESTIONS.md` section 5.
- **Seat avatar.** Rounded square with initials and a dot: brand = working, grey = idle, amber = blocked on another agent, red = blocked on the owner, hollow = offline.
- **Kanban card.** Plain title; footer with owner avatar, age (amber after 24 h waiting or in review; red only when it waits on the owner), card number in small mono, at most one pill.
- **Charts.** Brand ramp only, each with a one-line text summary.

## 5. Status logic (implement exactly)

| Thing | Red | Amber | Neutral |
|---|---|---|---|
| Waiting on you tile | count above 0 | | count is 0 ("Nothing waiting on you. The team is unblocked.") |
| Release | held for the owner's yes | failed checks and the team is on it | shipping, live |
| A question | blocks the release or the whole team | waited over 24 h | everything else |
| Kanban age | the card waits on the owner | over 24 h waiting or in review | otherwise |
| Burndown | | actual over 20% above the ideal line | on track |
| Seat | blocked on the owner | blocked on another agent | idle, offline |
| Health | production down | known issue waiting on a release | up |
| Model keys | see `KEYS.md` section 3 | | |

A section's count badge takes the highest colour of the items inside it. Never colour a whole section red.

## 6. Questions

Questions waiting on the owner live under their initiatives. See `QUESTIONS.md`. Phase 1 is read only: no buttons that look as if they send.

## 7. Data

The board reads its own sources (tracker, GitHub, agent status files, usage numbers) and hands plain data to the reference renderers in `source/`, which never read a source themselves. Refresh about every 5 minutes. Never auto-scroll. If a source fails, keep the last data and say so in one line ("Could not read the tracker. Showing data from 08:27."). Never show invented numbers.

## 8. Accessibility and quality bar

- WCAG AA contrast in both themes.
- The theme follows `prefers-color-scheme`; a manual toggle overrides it and is remembered.
- `prefers-reduced-motion` stops all motion.
- Every interactive element is a real `<a>`, `<button>`, `<summary>` or `<textarea>` with a visible focus ring. Tiles are links with spoken names ("14 questions waiting on you, view").
- Colour is never the only signal: every pill has a word, every chart a text summary.
- `<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">`.

## 9. Acceptance checklist

- [ ] At 1280, 1032 and 420 px wide, dark and light, the page uses the right layout with no sideways scroll.
- [ ] No more than three red things on the page; red only where section 5 says.
- [ ] Every tile scrolls to its section and opens it.
- [ ] Every section starts collapsed and shows its count.
- [ ] On the phone: tap targets at least 44 px, Kanban columns are accordions.
- [ ] No ticket numbers or branch names in tile or card titles. No emoji, exclamation marks, or em or en dashes in the copy.
- [ ] The checklists in `INITIATIVES.md`, `QUESTIONS.md` and `KEYS.md` pass.
