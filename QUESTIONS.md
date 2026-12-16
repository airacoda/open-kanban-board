# QUESTIONS inside initiatives (phase 1)

Supersedes the stand-alone "Questions waiting on you" section of `STANDARD.md` section 6 for boards that have an initiatives row. The ranked initiative list becomes the owner's inbox. Brand excepted, every board builds it the same way.
Reference code: `source/questions_ref.py` (records, order, grouping), `source/inbox_ref.py` (Do first box, rows, focus pages), `source/inbox.css` (layout, theme variables only), `source/board.js` (the "Needs me" filter). Sample page with invented data: `design/questions-keys-sample.html` (rebuild with `python3 -I source/make_sample_v12.py`).

## 1. First screen, top to bottom

1. Banner and summary tiles (including the Keys tile, see `KEYS.md`). The old "Waiting on you" tile stays and counts the questions wherever they sit.
2. **Do first.** Any question that holds a release or production, plus any the PM pins on the owner's word. It sits here whatever its initiative or rank. Empty most days; then it says so in one line ("Nothing jumps the line"). This box and the "need you" badges are the only red on the question surface.
3. **Initiatives in the owner's rank order.** One row each: rank, name, status pill, percent with its bar, fraction, ETA, seats, stalled count, and the red badge "N need you". Under the row, **the top 2 blocking questions, already open, no tap**. A third or later question sits behind "Show N more for this initiative", which opens the initiative's focus page. A row with no questions shrinks to one line: "Nothing waits on you here." A "Needs me" switch hides rows with nothing for the owner.
4. **"Not tied to an initiative"** is the last row, always. Unranked work never outranks ranked work. It is dashed so it reads as a catch-all.
5. Details accordions below, unchanged.

Order inside a row: most blocking first (holds release or production, then blocks work, then can wait); ties keep the PM's order. A Do first question is not repeated in its row's top 2; the row says "N more sits in Do first above" and the initiative's focus page lists it.

## 2. Two levels only

Initiative row, then its focus page. No accordion sits inside another. Tabs and sections exist only on the focus page.

**Focus page** (one per initiative, plus "Not tied" and Keys), reached by tapping the row header:
- Header: rank, status, "N need you", name, bar, facts (percent, ETA, seats, stalled count).
- "Needs you": every question for this initiative.
- Burndown with the scope line (as the tile, larger) and its legend.
- Cards by status: three columns, To do, In progress, Done (up to 8 each, then "+N more in the tracker"); stalled cards are marked.
- Epics and cards: the initiatives accordion body.

Phone: the focus page replaces the list; a back link ("All initiatives") returns. iPad and laptop (900 px and up): two panes, list on the left, the chosen initiative on the right, no page change. Pages are plain anchors (`#focus-<id>`), so back works and a page is a page.

## 3. What merges into an initiative, what stays global

Merges: questions and decisions; human-only items that become questions of kind "do"; stalled work (a count on the row, the cards on the focus page); the Kanban columns (per initiative, on its page); seats (already on the row); key trouble (if a seat's key will run out before the initiative's ETA, the ETA line says so, when the board has that data).
Stays global: production health, release status, the Keys tile, velocity, CI runners; seats on no initiative (one line); cards on no initiative (a count that links to the list).
The old stand-alone questions section is removed. The red count in the top bar stays and turns on the "Needs me" filter.

## 4. Question record (board fills it from its own source)

`id` (stable, never the text), `initiative` (rank, or None with `untaggedWhy`), `blocks` (card numbers or one plain line), `holdsRelease`, `pinned`, `section` ("decisions" can wait, "blocks" blocks work), `asked` (aware datetime), `askedBy` (seat), `forOwner`, `kind` (yes_no, do, choice, words; used from phase 2), `pos` (PM order). The PM tags every question with an initiative or writes why it has none; a tag pointing at a rank the board does not have counts as untied. Boards whose questions are text lines may use `parse_tags` ("Initiative: 2", "Initiative: none (reason)", "Do first: yes").

## 5. No answer buttons until phase 2 (signed answers)

Phase 1 is read only. Question cards carry no Yes, No, Defer or text box. Each card ends with the line "Answer in the owner's chat for now" (the board names its own answer place). The caption under the list says the same. Phase 2 adds answering: every answer signed by a passkey with user verification, a signed ledger, and a no-model dispatcher that delivers the exact words to the asking seat. Until then boards must not show buttons that look as if they send.

## 6. Accessibility and copy

Same bar as `STANDARD.md` section 8. Each row header is one link with a spoken name ("Rank 2, Unblock feature work: 1 of 2 cards done, 3 need you. Open its page"). Colour is never the only signal (the badge says "need you"). No emoji, exclamation marks or em or en dashes.

## 7. Acceptance checklist (add to `STANDARD.md` section 9)

- [ ] Do first is above rank 1 and holds every release or production question; empty it says so in one line.
- [ ] Initiatives sit in the owner's rank order; each shows at most 2 open questions, most blocking first, and "Show N more" for the rest.
- [ ] "Not tied to an initiative" is the last row; every question is under an initiative or there.
- [ ] Tapping a row opens its focus page (cards as columns, stalled work, burndown); two levels only; phone back link works; two panes at 900 px and up.
- [ ] No answer buttons. Each card says where to answer.
- [ ] The question counts on the tile, the top bar and the rows add up.
- [ ] No sideways scroll at 1280, 1032 and 420 px, dark and light; no more than three red things on the page.
