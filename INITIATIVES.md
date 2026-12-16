# INITIATIVES row

Every board shows the owner's roadmap on top of everything else. This file is the standard for that row. Brand excepted, every board builds it the same way.
Reference code: `source/initiatives_ref.py` (renderer, hourly history), `source/initiatives.css` (layout, theme variables only), sample page `design/initiatives-sample.html` (invented data, rebuild with `python3 -I source/build_sample_initiatives.py`).

## 1. Where it sits

- A row directly under the header and banner, **above the existing widgets** (the old tile row). Label: "Roadmap initiatives, in rank order".
- One tile per roadmap initiative, **in the owner's stack rank**. The owner sets the list and the order; the PM never reorders it silently. Desktop 5 across (a sixth wraps), tablet 3 across, phone one column.
- Below, in the details, one accordion section "Roadmap initiatives" with one accordion per initiative, plus "Not on the roadmap row" and, when there are any, "Human-only items".
- Each tile is a link: it opens its accordion and scrolls to it (same `data-open` rule as every tile).

## 2. Hierarchy and tagging

Initiative > Epic > Story / Bug / Task.

- **Tag every open card to exactly one initiative.** The tag is how the board knows. Jira boards: one label per initiative on the epic (`initiative-1-...`; the number is the rank) with child cards inheriting it, and a card's own label wins over its epic's. Boards with no epics (own card store): tag the card itself, or map by a stated rule (release, kind) and print the rule in the accordion.
- If an epic level does not exist, group cards under a named container (a release, a theme) and say so in the accordion. Never invent an epic.
- A card that is on no initiative is **shown, not hidden**: it sits in the accordion "Not on the roadmap row" with its count. The tile row never counts it.
- A card is counted once. When a card could sit in two initiatives, the lower rank number wins.
- Closed epics and cards count toward percent done (they are the "done" side of scope).

## 3. What a tile shows

| Part | Rule |
|---|---|
| Rank | The owner's number, in a small badge. |
| Name | Plain English, from the owner's own words. |
| Percent done | Child cards done over total cards in the initiative, rounded. Show the fraction beside it ("7 of 20 cards done"). If the initiative has no countable cards, show "?" and say why; never invent a percent. Story points only when every card has them; otherwise count cards and say so. |
| Done | **Defined per initiative and printed in the accordion.** Examples: closed in the tracker; merged to the main branch; in production; shipped to a named stage. Pick the one the owner means and keep it for the life of the initiative. |
| Burndown | A small chart: still-open work as a solid line, **scope as a dashed step line** (a step up means work was added), a dot for now. The x axis runs from the first recorded point to the ETA. A one-line text summary under it ("Scope 20 . 13 open . history starts 16 Dec"). |
| Seats working now | The agent seats assigned to the initiative, as avatars with the usual dot (working, idle, blocked on an agent, blocked on the owner), and the line "N working now . M assigned". |
| ETA | **Clock-time ranges from the PM's own estimates** ("Thu 17 Dec 08:00 to 20:00"). Never a date the owner invented. With no PM estimate the tile says "No ETA yet" and why. ETAs kept by hand are marked "hand-kept". Estimates are machine clock time, not person-hours. |
| Status colour | The red-only-for-owner rule applies unchanged. **Red** only when a card in the initiative waits on the owner now ("N need you"). **Amber** when the initiative is at risk (blocked, behind its scope line, or paused). Everything else neutral. The brand colour is never a status. |

## 4. Burndown history

- Record a point **every hour from the first run**: `{ts, initiative, done, scope}`, one line per initiative per hour, appended to a JSONL file next to the board (`initiatives-history.jsonl`). `record_history()` in `source/initiatives_ref.py` does this and guards against a second line in the same UTC hour.
- Record only initiatives with a measured scope.
- Do not back-fill invented history. If real dates exist (merge dates), a board may draw from them and must say so in the tile note. Otherwise the note reads "history starts <date>".

## 5. Human-only items

Quotes from a person, customers on board, a signature: anything that needs the owner or another human. They are **listed separately** in "Human-only items" in the details, with a one-line note each, and are **never part of a team burndown, percent or scope**. The team's initiatives are what the code and the agents can make true.

## 6. Accessibility and copy

Same bar as the rest of the board (STANDARD.md section 8): tiles are links with a spoken name ("Rank 2, Unblock feature work: 1 of 2 cards done, view epics and cards"), every chart has a text summary, colour is never the only signal, plain English on the surface, ticket numbers only in small mono footers. No emoji, exclamation marks, or em or en dashes.

## 7. Acceptance checklist (add to STANDARD.md section 9)

- [ ] The row is above the old tile row at 1280, 1032 and 420 px, dark and light, with no sideways scroll.
- [ ] One tile per initiative in the owner's rank order; tapping opens its accordion.
- [ ] Every open card is either under an initiative or listed in "Not on the roadmap row", and the two counts add up to the open cards.
- [ ] Percent is cards done over total with the fraction shown, and "done" is defined in the accordion. No invented percent.
- [ ] ETAs come from PM estimates; no estimate shows "No ETA yet".
- [ ] A history line is written for every measured initiative each hour.
- [ ] Human-only items are listed apart and are in no percent or burndown.
- [ ] No more than three red things on the page.

## Designs become initiatives
When the owner asks for a design, or a design doc is created, add it to the board as an initiative right away. Until the owner defines initiatives, a board may derive them from its cards and must label them "derived".
