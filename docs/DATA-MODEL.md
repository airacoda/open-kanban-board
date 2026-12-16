# Data model

All inputs are plain Python dicts and lists. Times are timezone-aware `datetime` objects unless a field says ISO string. Your adapter builds these from your own sources; the renderers never read anything themselves.

## Initiatives: `R`

```python
R = {
  "inis": [initiative, ...],          # in the owner's rank order
  "unmapped": {"count": 3, "cards": [{"title", "state", "foot"}]},   # open cards on no initiative
  "human": [{"title", "note"}],       # owner-only items, never in a burndown
}
```

### Initiative

| Field | Type | Meaning |
|---|---|---|
| `rank` | int | The owner's rank, 1 is first. |
| `id` | str | Anchor id, for example `ini-2`. Focus page is `#focus-ini-2`. |
| `name` | str | Plain English name. |
| `done`, `scope` | int | Cards done and total cards. |
| `unit` | str | Usually `"cards"`. |
| `pct` | int or None | Percent done; None when the scope is not measured. Never invent it. |
| `frac` | str | "7 of 20 cards done". |
| `state` | str | `ok`, `missing`, `counting`. |
| `tone` | str | `""`, `risk`, `now`. |
| `pill`, `dot` | str | Status pill word and dot class (`ok`, `id`, `w`, or empty). |
| `sub` | str | One line under the percent, usually how done is measured. |
| `needsYouCards` | int | Cards waiting on the owner. |
| `seats` | list of `(seat_id, status)` | status: `working`, `idle`, `risk` (blocked on an agent), `now` (blocked on the owner), `off`. |
| `working` | int | Seats working now. |
| `eta` | dict | `{text, short, note, end?}`. `text` is a clock-time range or "No ETA yet". `end` is ISO, for the chart axis. |
| `history` | list | `[{ts (ISO UTC), done, scope}]`, hourly. |
| `epics` | list | `[{name, foot, cards: [{title, state, done, foot, col?}]}]`. `col: "doing"` puts a card in In progress. |
| `lead` | str or None | Optional sentence at the top of the accordion. |
| `handKept` | bool | The ETA is kept by hand; the tile says so. |

## Questions: `QS`

| Field | Type | Meaning |
|---|---|---|
| `id` | str | Stable anchor, never the text. |
| `text` | str | The question, plain English. |
| `initiative` | int or None | The rank it belongs to; None means not tied. |
| `untaggedWhy` | str | Why it is tied to none (optional). |
| `blocks` | str | One line: what it holds up. |
| `holdsRelease` | bool | Holds a release or production. Goes to Do first. |
| `pinned` | bool | The owner said "do first". Goes to Do first. |
| `section` | str | `blocks` (blocks work) or `decisions` (can wait). |
| `asked` | datetime | When it was asked. Drives "waiting 6 h". |
| `askedBy` | str | Seat name of the asker. |
| `forOwner` | bool | Needs the owner in person (turns the badge red). |
| `pos` | int | The PM's order; ties keep it. |
| `kind` | str | `yes_no`, `do`, `choice`, `words`. Reserved for phase 2. |

`questions_ref.enrich(q)` adds the derived fields `sev` (`release`, `blocks`, `wait`) and `doFirst`. `inbox_ref.inbox` calls it for any question that lacks them.

## Keys

```python
spec = {"id": "team", "name": "Team key", "who": "every build seat",
        "lines": [{"at": 90, "what": "seats move to another key", "owner": False, "label": "90% ceiling"}],
        "source": "where the reading came from"}
reading = {"usedPct": 61.0, "resetsAt": datetime, "sampledAt": datetime}   # or None when the source is missing
K = keys_ref.analyze(spec, reading, keys_ref.read_history(path, "team"), now, tz)
```

`analyze` returns a state dict (`used`, `burn`, `reset`, `judge`, `tone`, `points`, `stale` and more) that `tile()` and `page()` render.

## The inbox input: `D`

```python
D = {"now": now, "tz": tz, "questions": QS, "keys": [K, ...], "initiatives": R,
     "stalledIds": {"S-107"}, "unmappedNote": "open cards on no initiative", "tracker": "the tracker"}
html, groups = inbox_ref.inbox(D, kit, kit["collect"])
```

Call `initiatives_ref.render_row(R, now, tz, kit)` first, with `kit["collect"] = {}`.

## History files (JSONL, one object per line)

| File | Line | Written by |
|---|---|---|
| initiatives history | `{"ts", "initiative", "done", "scope"}` | `initiatives_ref.record_history`, at most once per initiative per UTC hour |
| keys history | `{"ts", "key", "usedPct", "resetsAt", "sampledAt"}` | `keys_ref.append_hourly`, at most once per key per UTC hour |

A missing reading writes nothing: no data is not a zero. Never back-fill invented history.
