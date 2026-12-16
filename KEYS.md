# KEYS tile

One tile for however many Claude keys the board's team uses. Brand excepted, every board builds it the same way.
Reference code: `source/keys_ref.py` (numbers, tile, Keys page), `source/inbox.css` (layout). Sample: `design/questions-keys-sample.html`.

## 1. Where it sits

In the summary tile row (the old "plan key" tile is replaced). Never one tile per key: a phone would push the roadmap down. The tile is a link to the Keys page (`#focus-keys`).

## 2. What it shows

- **One key:** a big percent used this week, a bar with the owner's ceiling drawn on it, one sentence, the reset time.
- **Two or more keys:** still one tile; one thin row per key, worst first: name, percent, bar with ceilings, and one line.
- **The one line, per key:** burn per hour (last 6 hours), when it is full at that pace ("Full Thu 14:21") or "Lasts until reset" with the percent expected at reset, and the reset time. A reading older than 30 minutes says how old it is.
- **Keys page:** per key: percent used, burn per hour, full-by time or "lasts until reset", reset time, who uses it, and a chart of the week: used so far (solid), the ceilings (dashed, labelled), and where the last 6 hours' pace lands (dotted).

## 3. Colour

Red only when the pace will cross a ceiling **before the reset** and the owner must act (an "owner" ceiling: all stop, his call). Amber when it will cross a ceiling the system handles itself (seats move to another key, new work pauses), or when a key is already past one. Otherwise neutral. The brand colour is never a status.

## 4. Data (the board's own)

Per key: percent used and reset time (the board's usage source), the owner's ceilings, who uses it, and an hourly history. Record one line per key per UTC hour from the first run (`append_hourly`): `{ts, key, usedPct, resetsAt, sampledAt}`. A missing reading writes nothing; no data is not a zero. The week chart starts with whatever real points exist; never back-fill invented history. Under 3 readings in the last 6 hours the tile says "No rate yet". A key with no source shows "no usage source yet" and what is missing. Never read, print or store a credential; use numbers a status line or usage check already writes.

## 5. Ceilings

Each key lists its ceilings as `{at, what, owner, label}`. Examples (sample only): `{at: 90, what: "seats move to the owner's plan", owner: False}`, `{at: 80, what: "all stop, your call", owner: True}`. Draw every ceiling on the bar and on the chart. A ceiling can change for a week by the owner's word; say so in `what` or `label`.

## 6. Accessibility and copy

The tile's spoken name lists every key with its percent and sentence. Text and bar both carry the meaning. Plain English, no emoji, exclamation marks or em or en dashes.

## 7. Acceptance checklist (add to `STANDARD.md` section 9)

- [ ] One Keys tile in the summary row, whatever the number of keys; worst key first.
- [ ] Each key shows percent, burn per hour, full-by or "lasts until reset", reset time and its ceilings on the bar.
- [ ] Keys page has the week chart with ceilings and the pace line.
- [ ] Red only when a key will cross an owner ceiling before reset; amber for system-handled; neutral otherwise.
- [ ] "No rate yet" under 3 readings; stale readings show their age; a missing source says so.
- [ ] An hourly history line is written per key; no invented history.
