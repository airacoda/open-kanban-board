#!/usr/bin/python3 -I
"""Open Kanban board: the INITIATIVES row. Brand-neutral and data-source-neutral.
Every colour, font and size comes from theme variables (source/initiatives.css). A board feeds it plain dicts built from its own
data (Jira, its own cards, GitHub). It never reads a source itself. See INITIATIVES.md for the rules.

Initiative dict (one per roadmap initiative, in the owner's rank order):
  rank, id (anchor), name (plain English), done, scope, unit ("cards"), pct (None when scope unknown), frac ("3 of 12 cards done"),
  state ("ok" | "missing" | "counting"), tone ("" | "risk" | "now"), pill, dot, sub (one line), needsYouCards (int),
  seats [(seat_id, status)] with status working|idle|risk|now|off, working (int),
  eta {text, note, short, end?}  (PM estimate in clock-time ranges, or "No ETA yet"; never a date the owner invented),
  history [{ts, done, scope}] (hourly), epics [{name, foot, cards:[{title, state, done, foot}]}], lead (optional sentence).
Unmapped: {count, cards:[{title, state, foot}]}.  Human: [{title, note}] listed on their own, never in a burndown."""
import json, os
from datetime import datetime, timedelta, timezone


# ----------------------------------------------------------------------------- history (hourly, from the start)

def load_history(path):
    out = []
    try:
        for ln in open(path):
            try:
                r = json.loads(ln)
            except ValueError:
                continue
            if {"ts", "initiative", "done", "scope"} <= r.keys():
                out.append(r)
    except OSError:
        pass
    return out


def record_history(path, snaps, now):
    """snaps: {rank: (done, scope)}. Appends one line per initiative unless it already has a line in this UTC hour. -> lines added.
    Only initiatives with a measured scope are recorded. Call it from every board refresh; the hour guard keeps it hourly."""
    hour = now.astimezone(timezone.utc).isoformat(timespec="seconds")[:13]
    seen = {(r["initiative"], r["ts"][:13]) for r in load_history(path)}
    add = [{"ts": now.astimezone(timezone.utc).isoformat(timespec="seconds"), "initiative": rk, "done": d, "scope": s}
           for rk, (d, s) in sorted(snaps.items()) if s and (rk, hour) not in seen]
    if add:
        with open(path, "a") as f:
            for r in add:
                f.write(json.dumps(r) + "\n")
    return len(add)


# ----------------------------------------------------------------------------- html

def burn_svg(I, now, tz, esc):
    """Scope as a dashed step line, still-open as a solid line, the dot is now."""
    W, H, top, base = 220, 64, 10.0, 48.0
    if not I.get("scope"):
        return ""
    pts = [(datetime.fromisoformat(h["ts"]), h["done"], h["scope"]) for h in I["history"]]
    pts.append((now, I["done"], I["scope"]))
    pts.sort(key=lambda x: x[0])
    t0 = pts[0][0]
    t1 = max(now, t0 + timedelta(hours=1))
    if I["eta"].get("end"):
        try:
            t1 = max(t1, datetime.fromisoformat(I["eta"]["end"]))
        except ValueError:
            pass
    span = (t1 - t0).total_seconds()
    smax = max(p[2] for p in pts) or 1
    X = lambda t: 6 + 208 * (t - t0).total_seconds() / span
    Y = lambda v: base - (base - top) * v / smax
    sc, op = [], []
    for i, (t, d, s) in enumerate(pts):
        if i and pts[i - 1][2] != s:
            sc.append(f"{X(t):.1f},{Y(pts[i - 1][2]):.1f}")
        sc.append(f"{X(t):.1f},{Y(s):.1f}")
        op.append(f"{X(t):.1f},{Y(s - d):.1f}")
    sc.append(f"214.0,{Y(pts[-1][2]):.1f}")
    left = t0.astimezone(tz).strftime("%-d %b")
    right = I["eta"].get("short") or "now"
    openn = I["scope"] - I["done"]
    line = f'<polyline points="{" ".join(op)}" fill="none" stroke="var(--chart-line)" stroke-width="2"/>' if len(op) > 1 else ""
    return (f'<svg width="100%" viewBox="0 0 {W} {H}" role="img" aria-label="Scope {I["scope"]:g} {esc(I["unit"])}, {openn:g} open now">'
            f'<line x1="6" y1="{base}" x2="214" y2="{base}" stroke="var(--chart-grid)"/>'
            f'<polyline points="{" ".join(sc)}" fill="none" stroke="var(--chart-ideal)" stroke-width="1.5" stroke-dasharray="4 4"/>{line}'
            f'<circle cx="{X(now):.1f}" cy="{Y(openn):.1f}" r="3.5" fill="var(--chart-line)"/>'
            f'<text x="6" y="61" font-size="9" font-family="var(--font-mono)" fill="var(--chart-axis-text)">{esc(left)}</text>'
            f'<text x="214" y="61" text-anchor="end" font-size="9" font-family="var(--font-mono)" fill="var(--chart-axis-text)">{esc(right)}</text></svg>')


def _card(kit, title, pill_html, foot):
    return f'<div class="kc"><div class="t">{kit["e"](title)}</div><div class="f">{pill_html}<span class="mono">{kit["e"](foot)}</span></div></div>'


def render_row(R, now, tz, kit):
    """R = {"inis": [initiative], "unmapped": {...}, "human": [...]}. kit = {e, pill, avatar, chev, plain, collect (optional dict; fills it for inbox_ref)}.
    -> (row html for under the summary tiles, section html for the details accordion)."""
    e, pill, avatar, CHEV = kit["e"], kit["pill"], kit["avatar"], kit["chev"]
    tiles, acc = [], []
    for I in R["inis"]:
        need = f'<span class="cnt now">{I["needsYouCards"]} need you</span>' if I.get("needsYouCards") else ""
        hk = '<span class="ph">hand-kept</span>' if I.get("handKept") else ""
        if I["state"] == "counting":
            pc = f'<div class="pc"><span class="num mono">...</span><span class="fr">{e(I["frac"])}</span></div>'
            meter = '<div class="meter" role="img" aria-label="Counting"><i style="width:0%"></i></div>'
            bd = '<div class="bd"><div class="note">No burndown until the work is counted</div></div>'
        elif I["state"] == "missing" or not I["scope"]:
            pc = f'<div class="pc"><span class="num mono">?</span><span class="fr">{e(I["frac"] or "Not read yet")}</span></div>'
            meter = '<div class="meter" role="img" aria-label="Not read yet"><i style="width:0%"></i></div>'
            bd = '<div class="bd"><div class="note">No cards to count, so no burndown</div></div>'
        else:
            pc = f'<div class="pc"><span class="num mono">{I["pct"]}%</span><span class="fr">{e(I["frac"])}</span></div>'
            meter = f'<div class="meter" role="img" aria-label="{e(I["frac"])}"><i style="width:{I["pct"]}%"></i></div>'
            first = I["history"][0]["ts"] if I["history"] else now.isoformat()
            hs = datetime.fromisoformat(first).astimezone(tz).strftime("%-d %b")
            bd = f'<div class="bd">{burn_svg(I, now, tz, e)}<div class="note">Scope {I["scope"]:g} · {I["scope"] - I["done"]:g} open · history starts {e(hs)}</div></div>'
        chips = "".join(avatar(s, st, "av") for s, st in I["seats"])
        seats_v = f'{I["working"]} working now · {len(I["seats"])} assigned'
        eta = I["eta"]
        tiles.append(
            f'<a class="tile itile {I["tone"]}" href="#{I["id"]}" data-open="{I["id"]}" aria-label="{e("Rank " + str(I["rank"]) + ", " + I["name"] + ": " + I["frac"] + ", view epics and cards")}">'
            f'<div class="top"><span class="rk mono">Rank {I["rank"]}</span>{pill(I["pill"], I["tone"], I["dot"])}</div>'
            f'<div class="ttl">{e(I["name"])}</div>{pc}{meter}<div class="sub">{e(I["sub"])} {need}{hk}</div>{bd}'
            f'<div class="ft"><div class="fl"><span class="lb">Seats</span><span class="chips">{chips}</span><span class="v">{e(seats_v)}</span></div>'
            f'<div class="fl"><span class="lb">ETA</span><span class="v"><b class="mono">{e(eta.get("text") or "No ETA yet")}</b><br>{e(eta.get("note") or "")}</span></div></div></a>')
        body = f'<p class="lead">{e(I["lead"])}</p>' if I.get("lead") else ""
        for ep in I["epics"]:
            cs = ep["cards"]
            dn = sum(1 for c in cs if c["done"])
            cards = "".join(_card(kit, kit["plain"](c["title"]), pill(c["state"], "", "ok" if c["done"] else "id"), c["foot"])
                            for c in sorted(cs, key=lambda c: (c["done"], c["foot"])))
            body += (f'<details class="epic"><summary>{CHEV}<span class="en">{e(ep["name"])}</span><span class="cnt">{len(cs)}</span>'
                     f'<span class="sum">{dn} of {len(cs)} done{(" · " + e(ep["foot"])) if ep.get("foot") else ""}</span></summary>'
                     f'<div class="ebody"><div class="cards">{cards or "<div class=kc>No cards</div>"}</div></div></details>')
        if not I["epics"]:
            body += '<p class="caption">No cards carry this initiative yet.</p>'
        if kit.get("collect") is not None:   # the focus pages in inbox_ref reuse these parts
            kit["collect"][I["id"]] = {"bd": bd, "body": body, "pc": pc, "meter": meter, "chips": chips, "seatsV": seats_v}
        acc.append(f'<details class="ini" id="{I["id"]}"><summary>{CHEV}<span class="rk mono">{I["rank"]}</span><h3>{e(I["name"])}</h3>{need}'
                   f'<span class="hide-sm">{pill(I["pill"], I["tone"], I["dot"])}</span>'
                   f'<span class="sum mono">{(str(I["pct"]) + "% · ") if I["pct"] is not None else ""}{e(I["frac"])}</span></summary><div class="ibody">{body}</div></details>')
    U = R["unmapped"]
    ucards = "".join(_card(kit, kit["plain"](c["title"]), pill(c["state"], "", "id"), c["foot"]) for c in U["cards"])
    more = U["count"] - len(U["cards"])
    if kit.get("collect") is not None:
        kit["collect"]["unmapped"] = {"cards": ucards, "more": more, "count": U["count"]}
    acc.append(f'<details class="ini" id="unmapped"><summary>{CHEV}<h3>Not on the roadmap row</h3><span class="cnt">{U["count"]}</span><span class="sum">Open cards no initiative holds</span></summary>'
               f'<div class="ibody"><p class="lead">{e(U.get("lead") or "These open cards are tagged to no initiative. Tag a card to an initiative to move it onto the row.")}</p>'
               f'<div class="cards ucards">{ucards}</div>{f"<div class=more>+{more} more not shown</div>" if more > 0 else ""}</div></details>')
    H = R.get("human") or []
    if H:
        hl = "".join(f'<div class="kc"><div class="t">{e(h["title"])}</div><div class="f"><span class="mono">{e(h["note"])}</span></div></div>' for h in H)
        acc.append(f'<details class="ini" id="human"><summary>{CHEV}<h3>Human-only items</h3><span class="cnt">{len(H)}</span><span class="sum">Owner items, never in a team burndown</span></summary>'
                   f'<div class="ibody"><p class="lead">Quotes, customers and other things only a person can do. They are listed here and counted nowhere.</p><div class="cards ucards">{hl}</div></div></details>')
    legend = ('<div class="legend"><span><svg width="28" height="8" aria-hidden="true"><line x1="0" y1="4" x2="28" y2="4" stroke="var(--chart-ideal)" stroke-width="1.5" stroke-dasharray="4 4"/></svg>Scope. A step up means work was added.</span>'
              '<span><svg width="28" height="8" aria-hidden="true"><line x1="0" y1="4" x2="20" y2="4" stroke="var(--chart-line)" stroke-width="2"/><circle cx="23" cy="4" r="3.5" fill="var(--chart-line)"/></svg>Still open. The dot is now.</span>'
              '<span>Seat dot: purple or accent is working now, grey is assigned and idle. ETAs are the PM\'s estimates.</span></div>')
    row = f'<div class="label-d">Roadmap initiatives · in rank order</div><nav class="irow" aria-label="Roadmap initiatives">{"".join(tiles)}</nav>{legend}'
    nneed = sum(1 for I in R["inis"] if I["tone"] == "now")
    nrisk = sum(1 for I in R["inis"] if I["tone"] == "risk")
    nwork = sum(I["working"] for I in R["inis"])
    summary = f"{nneed} needs you · {nrisk} at risk · {nwork} seat{'s' if nwork != 1 else ''} working on these now · {U['count']} cards not on the row"
    sec = (f'<details class="sec" id="initiatives"><summary>{CHEV}<h2>Roadmap initiatives</h2><span class="cnt {"now" if nneed else ""}">{len(R["inis"])}</span><span class="sum">{e(summary)}</span></summary>'
           f'<div class="body"><p class="caption">Initiative, then epics, then cards. Card numbers stay in the small footer line.</p><div class="inis">{"".join(acc)}</div></div></details>')
    return row, sec
