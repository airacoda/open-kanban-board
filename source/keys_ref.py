#!/usr/bin/python3 -I
"""Open Kanban board: the KEYS tile and Keys page. Brand-neutral and source-neutral. See KEYS.md.
One tile for however many Claude keys the board's team uses. A board reads its own usage numbers and feeds this module plain data;
nothing here reads a credential or acts on a line.

Key spec (the board's own):  {"id", "name", "who" (plain words: who uses it), "lines": [{"at": 80, "what": "all stop, your call", "owner": True}]}
  lines are the owner's ceilings. owner True: the owner must act when it is crossed (red). owner False: the system handles it itself (amber).
Reading (the board's own): {"usedPct", "resetsAt", "sampledAt"} (aware datetimes), or None when the source is missing.
History: one JSONL line per key per UTC hour: {ts, key, usedPct, resetsAt, sampledAt}. A missing reading writes nothing (no data is not a zero)."""
import json
from datetime import datetime, timedelta, timezone

STALE_MIN = 30      # a reading older than this shows its age
RATE_HOURS = 6      # pace over the last 6 hours
MIN_POINTS = 3      # under 3 readings in that window: "No rate yet"
WEEK = timedelta(days=7)
TONE_RANK = {"now": 0, "risk": 1, "": 2}


# ----------------------------------------------------------------------------- history

def read_history(path, key_id):
    out = []
    try:
        for line in open(path):
            try:
                r = json.loads(line)
            except ValueError:
                continue
            if r.get("key") == key_id and {"ts", "usedPct", "resetsAt"} <= r.keys():
                out.append(r)
    except OSError:
        pass
    return out


def append_hourly(path, now, key_id, reading, source=""):
    """One record per UTC hour per key. -> 1 if a line was added."""
    if not reading:
        return 0
    hour = now.astimezone(timezone.utc).strftime("%Y-%m-%dT%H")
    if any(r["ts"][:13] == hour for r in read_history(path, key_id)):
        return 0
    rec = {"ts": now.astimezone(timezone.utc).isoformat(timespec="seconds"), "key": key_id, "usedPct": reading["usedPct"],
           "resetsAt": reading["resetsAt"].isoformat(), "sampledAt": reading["sampledAt"].isoformat(timespec="seconds"), "source": source}
    with open(path, "a") as f:
        f.write(json.dumps(rec) + "\n")
    return 1


# ----------------------------------------------------------------------------- numbers

def points(hist, reading, now):
    """-> [(datetime, pct)] for this key week only (same reset), oldest first, with the live reading last."""
    rs = reading["resetsAt"].isoformat() if reading else None
    pts = [(datetime.fromisoformat(r["ts"]), float(r["usedPct"])) for r in hist if rs is None or r["resetsAt"] == rs]
    if reading:
        pts.append((min(reading["sampledAt"], now), reading["usedPct"]))
    return sorted(pts)


def rate(pts, now):
    """Percent an hour over the last 6 hours, or None with under 3 readings in that window."""
    win = [p for p in pts if (now - p[0]).total_seconds() <= RATE_HOURS * 3600]
    if len(win) < MIN_POINTS:
        return None
    hrs = (win[-1][0] - win[0][0]).total_seconds() / 3600
    if hrs < 1:
        return None
    return max((win[-1][1] - win[0][1]) / hrs, 0.0)


def when(t, tz):
    return t.astimezone(tz).strftime("%a %H:%M")


def span(h):
    return f"{int(h // 24)} d {round(h % 24)} h" if h >= 48 else f"{round(h)} h"


def judge(lines, used, burn, resets_at, now, tz):
    """-> {"tone", "text", "full"}. Red only when the pace will cross a line that needs the owner's call before the reset."""
    lines = sorted(lines, key=lambda l: l["at"])
    left = max((resets_at - now).total_seconds() / 3600, 0)
    past = [l for l in lines if l["at"] <= used]
    nxt = next((l for l in lines if l["at"] > used), None)
    full = "no rate yet"
    if burn is not None:
        full_h = (100 - used) / burn if burn > 0 else None
        full = when(now + timedelta(hours=full_h), tz) if full_h is not None and full_h < left else "not before reset"
    if past and not nxt:
        top = past[-1]
        return {"tone": "now" if any(l.get("owner") for l in past) and top.get("owner") else "risk", "full": full,
                "text": f"Past the {top['at']}% line. {top['what'][:1].upper() + top['what'][1:]}."}
    if burn is None:
        if past:
            return {"tone": "now" if any(l.get("owner") for l in past) else "risk", "text": f"Past the {past[-1]['at']}% line. No rate yet.", "full": full}
        return {"tone": "", "text": f"No rate yet: under {MIN_POINTS} readings in the last {RATE_HOURS} hours.", "full": full}
    if nxt and burn > 0 and (nxt["at"] - used) / burn < left:
        h = (nxt["at"] - used) / burn
        mine = bool(nxt.get("owner"))
        return {"tone": "now" if mine else "risk", "full": full,
                "text": f"Hits the {nxt['at']}% line {when(now + timedelta(hours=h), tz)}, in {span(h)}. Then: {nxt['what']}." + (" Slow it down or raise the line." if mine else "")}
    return {"tone": "", "text": f"Lasts until reset. About {min(100, used + burn * left):.0f}% used by then.", "full": full}


def analyze(spec, reading, hist, now, tz):
    """-> state dict for one key. spec and reading as in the module docstring; hist from read_history."""
    if not reading:
        return {"state": "nosource", "id": spec["id"], "name": spec["name"], "tone": "", "used": -1,
                "need": spec.get("need") or "The usage source for this key is missing or unreadable."}
    pts = points(hist, reading, now)
    burn = rate(pts, now)
    age = (now - reading["sampledAt"]).total_seconds() / 60
    j = judge(spec["lines"], reading["usedPct"], burn, reading["resetsAt"], now, tz)
    return {"state": "ok", "id": spec["id"], "name": spec["name"], "who": spec.get("who", ""), "lines": sorted(spec["lines"], key=lambda l: l["at"]),
            "used": reading["usedPct"], "burn": burn, "resetsAt": reading["resetsAt"], "reset": when(reading["resetsAt"], tz),
            "toReset": max((reading["resetsAt"] - now).total_seconds() / 3600, 0), "weekStart": reading["resetsAt"] - WEEK, "points": pts,
            "nReadings": len(pts), "ageMin": age, "stale": age > STALE_MIN, "sampled": reading["sampledAt"].astimezone(tz).strftime("%H:%M"),
            "judge": j, "tone": j["tone"], "source": spec.get("source", "")}


def worst_first(Ks):
    """Red keys first, then amber, then the rest by percent used. A key with no source goes last."""
    return sorted(Ks, key=lambda K: (K["state"] != "ok", TONE_RANK.get(K["tone"], 2), -K["used"]))


# ----------------------------------------------------------------------------- html (theme variables only)

def bar(K):
    marks = "".join(f'<s style="left:{l["at"]}%"></s>' for l in K["lines"])
    return f'<span class="kbar" aria-hidden="true"><i style="width:{min(K["used"], 100):g}%"></i>{marks}</span>'


def chart(K, tz, esc):
    """The week: used so far (solid), the owner's lines (dashed), where the last 6 hours' pace lands (dotted)."""
    W, H, L, R, T, B = 340, 150, 30, 8, 8, 22
    t0, t1, now = K["weekStart"], K["resetsAt"], K["points"][-1][0]
    span_s = max((t1 - t0).total_seconds(), 1)
    x = lambda t: L + max(min((t - t0).total_seconds() / span_s, 1), 0) * (W - L - R)
    y = lambda p: T + (100 - p) / 100 * (H - T - B)
    grid = "".join(f'<line x1="{L}" x2="{W - R}" y1="{y(p):.1f}" y2="{y(p):.1f}" stroke="var(--chart-grid)"/><text x="{L - 4}" y="{y(p) + 3:.1f}" font-size="9" text-anchor="end" fill="var(--chart-axis-text)">{p}%</text>' for p in (0, 50, 100))
    lines = "".join(f'<line x1="{L}" x2="{W - R}" y1="{y(l["at"]):.1f}" y2="{y(l["at"]):.1f}" stroke="var(--chart-ideal)" stroke-dasharray="5 4"/>'
                    f'<text x="{L + 4}" y="{y(l["at"]) - 2.5:.1f}" font-size="8.5" fill="var(--chart-axis-text)">{esc(l.get("label") or "line " + str(l["at"]) + "%")}</text>' for l in K["lines"])
    pl = " ".join(f"{x(t):.1f},{y(p):.1f}" for t, p in K["points"])
    proj = ""
    if K["burn"]:
        end_h = min(K["toReset"], (100 - K["used"]) / K["burn"]) if K["burn"] > 0 else K["toReset"]
        tend = now + timedelta(hours=end_h)
        col = "var(--status-now)" if K["tone"] == "now" else "var(--chart-line)"
        proj = f'<line x1="{x(now):.1f}" y1="{y(K["used"]):.1f}" x2="{x(tend):.1f}" y2="{y(min(100, K["used"] + K["burn"] * end_h)):.1f}" stroke="{col}" stroke-width="2" stroke-dasharray="3 4"/>'
    line = f'<polyline fill="none" stroke="var(--chart-line)" stroke-width="2.5" stroke-linejoin="round" points="{pl}"/>' if len(K["points"]) > 1 else ""
    return (f'<svg class="kchart" viewBox="0 0 {W} {H}" role="img" aria-label="{esc(K["name"])}: {K["used"]:g} percent of the week used. {esc(K["judge"]["text"])} Resets {esc(K["reset"])}.">'
            f'{grid}{lines}{line}{proj}<circle cx="{x(now):.1f}" cy="{y(K["used"]):.1f}" r="4.5" fill="var(--chart-line)" stroke="var(--panel)" stroke-width="2"/>'
            f'<text x="{L}" y="{H - 6}" font-size="9" fill="var(--chart-axis-text)">{esc(when(t0, tz))}</text>'
            f'<text x="{W - R}" y="{H - 6}" font-size="9" text-anchor="end" fill="var(--chart-axis-text)">reset {esc(K["reset"])}</text></svg>')


def _verdict(K):
    """The one line under a key on the tile: pace, full-by or lasts until reset, the sentence, the reset."""
    if K["burn"] is None:
        pace = ""
    else:
        pace = f'{K["burn"]:.1f}% an hour · '
    j = K["judge"]
    full = f' Full {K["judge"]["full"]}.' if j["full"] not in ("not before reset", "no rate yet") else ""
    age = f' Reading {K["ageMin"]:.0f} min old.' if K["stale"] else ""
    return f'{pace}{j["text"]}{full} Resets {K["reset"]}.{age}'


def tile(Ks, esc, href="#focus-keys"):
    """The one Keys tile for the summary row. Ks: list of analyze() results (any number). -> html (an <a> to the Keys page)."""
    Ks = worst_first(Ks)
    if not Ks or all(K["state"] != "ok" for K in Ks):
        need = Ks[0]["need"] if Ks else "No key is configured for this board."
        return (f'<a class="tile s2 t-plan t-keys" href="{href}" aria-label="Keys: no usage source yet, open the Keys page">'
                f'<div class="top"><div class="eb">Claude keys</div><span class="ph">no usage source yet</span></div>'
                f'<div class="ttl">No usage numbers yet</div><div class="ctx">{esc(need)}</div></a>')
    tone = Ks[0]["tone"] if Ks[0]["tone"] in ("now", "risk") else ""
    spoken = ". ".join(f'{K["name"]}: {K["used"]:g} percent of the week used, {K["judge"]["text"]}' if K["state"] == "ok" else f'{K["name"]}: no usage source yet' for K in Ks)
    head = f'<div class="top"><div class="eb">Claude key{"s" if len(Ks) != 1 else ""} · {"week" if len(Ks) != 1 else esc(Ks[0]["name"])}</div><span class="eb kopen">Open</span></div>'
    if len(Ks) == 1:
        K = Ks[0]
        body = f'<div class="num mono">{K["used"]:g}%</div>{bar(K)}<div class="ctx kvd {K["tone"]}">{esc(_verdict(K))}</div>'
    else:
        rows = ""
        for K in Ks:
            if K["state"] != "ok":
                rows += f'<div class="krow"><span class="nm">{esc(K["name"])}</span><span class="pc mono">?</span><span class="vd">{esc(K["need"])}</span></div>'
                continue
            rows += (f'<div class="krow"><span class="nm">{esc(K["name"])}</span><span class="pc mono">{K["used"]:g}%</span>{bar(K)}'
                     f'<span class="vd kvd {K["tone"]}">{esc(_verdict(K))}</span></div>')
        body = f'<div class="krows">{rows}</div>'
    return f'<a class="tile s2 t-plan t-keys {tone}" href="{href}" aria-label="{esc(spoken)}. Open the Keys page">{head}{body}</a>'


def page(Ks, tz, esc):
    """The Keys page body: one card per key, worst first."""
    out = ""
    for K in worst_first(Ks):
        if K["state"] != "ok":
            out += f'<article class="kcard"><h3>{esc(K["name"])}</h3><p><span class="ph">no usage source yet</span></p><p class="lead">{esc(K["need"])}</p></article>'
            continue
        j = K["judge"]
        rate_txt = f'{K["burn"]:.1f}% an hour' if K["burn"] is not None else "No rate yet"
        full = {"not before reset": "Lasts until reset", "no rate yet": "No rate yet"}.get(j["full"], j["full"])
        ceil = " · ".join(f'{l["at"]}%: {l["what"]}' for l in K["lines"])
        out += (f'<article class="kcard {"now" if K["tone"] == "now" else ""}"><h3>{esc(K["name"])}</h3><p class="sub">Used by {esc(K["who"])}</p>'
                f'<p class="verdict {K["tone"]}">{esc(j["text"])}</p>{chart(K, tz, esc)}'
                f'<div class="kfacts"><div><b class="mono">{K["used"]:g}%</b>of the week used</div><div><b class="mono">{esc(rate_txt)}</b>pace, last {RATE_HOURS} hours</div>'
                f'<div><b>{esc(full)}</b>full at this pace</div><div><b>{esc(K["reset"])}</b>weekly reset, in {esc(span(K["toReset"]))}</div></div>'
                f'<p class="caption">Ceilings drawn: {esc(ceil)}. Read {esc(K["sampled"])}{(" from " + esc(K["source"])) if K["source"] else ""}. '
                f'Solid line: used this week. Dashed: the ceilings. Dotted: where the last {RATE_HOURS} hours\' pace lands. Under {MIN_POINTS} readings in {RATE_HOURS} hours the pace says "No rate yet".</p></article>')
    return f'<div class="kcards">{out}</div>'
