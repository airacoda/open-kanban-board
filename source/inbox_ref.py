#!/usr/bin/python3
#!/usr/bin/python3 -I
"""Open Kanban board: the Do first box, the ranked initiatives inbox, the focus pages and the Keys page. See QUESTIONS.md and KEYS.md.
Read only: no answer buttons until the signed-answer phase. Brand-neutral and source-neutral; every colour comes from theme variables (source/inbox.css).
Needs initiatives_ref.render_row(R, now, tz, kit) to have run first with kit["collect"] = {} (it fills the burndown, meter, seats and epics each focus page reuses).
A board feeds it plain dicts:  D = {"now", "tz", "questions": [question dicts, see questions_ref], "keys": [keys_ref.analyze() results],
"initiatives": R (the same dict initiatives_ref takes), "stalledIds": set of card foot ids with no movement for a day}."""
import questions_ref as Q
import keys_ref as KEYS

ANSWER = "Answer in the owner's chat for now"   # each board words this for its own answer place until the signed-answer phase exists


def _waited(q, now):
    h = max((now - q["asked"]).total_seconds() / 3600, 0)
    return "under 1 h" if h < 1 else (f"{h:.0f} h" if h < 48 else f"{h / 24:.0f} days")


def qcard(q, now, kit, names, show_ini=False):
    e, pill = kit["e"], kit["pill"]
    pinned = q.get("pinned") and q["sev"] != "release"
    sev = "" if pinned else pill(Q.SEV_LABEL[q["sev"]], "now" if q["sev"] == "release" else "", "" if q["sev"] == "release" else "id")
    pin = pill("Pinned on your word", "", "id") if pinned else ""
    ini = ""
    if show_ini:
        r = q.get("initiative")
        ini = f'<span class="qini">{e(("Rank " + str(r) + " · " + names[r]) if r in names else "Not tied to an initiative")}</span>'
    blocks = q.get("blocks") or ("the release" if q.get("holdsRelease") else "not recorded")
    return (f'<article class="q2 {"blocks" if q["sev"] == "release" or q.get("pinned") else ""}" id="{q["id"]}">'
            f'<div class="qmeta"><span>Asked {q["asked"].astimezone(now.tzinfo):%a %H:%M} · waiting {_waited(q, now)}</span>{sev}{pin}{ini}</div>'
            f'<p class="qtext">{e(q["text"][:1].upper() + q["text"][1:])}</p><p class="qsub">Blocks: {e(blocks)}</p>'
            f'<p class="qans">{e(ANSWER)}</p></article>')


def do_first(G, now, kit, names):
    e = kit["e"]
    qs = G["first"]
    if not qs:
        return ('<section class="first clear" id="dofirst" aria-label="Do first"><h2>Nothing jumps the line</h2>'
                '<p class="sub">No release or production question waits on you.</p></section>')
    return (f'<section class="first" id="dofirst" aria-label="Do first"><h2>Do first · jumps every rank</h2>'
            f'<p class="sub">Release and production questions, and any pinned on your word, whatever initiative they belong to. {e(ANSWER)}.</p>'
            f'<div class="qgrid">{"".join(qcard(q, now, kit, names, True) for q in qs)}</div></section>')


def _cards(I):
    """-> [{title, col ('todo'|'doing'|'done'), foot}] flattened from the initiative's epics. A card dict may set its own col."""
    return [{"title": c["title"], "col": c.get("col") or ("done" if c.get("done") else "todo"), "foot": c["foot"]} for ep in I["epics"] for c in ep["cards"]]


def _stalled(I, stalled_ids):
    return [c for c in _cards(I) if c["foot"] in stalled_ids and c["col"] != "done"]


def row(I, qs, parts, now, kit, stalled_ids):
    e, pill = kit["e"], kit["pill"]
    n, tone = Q.needs_badge(qs)
    shown, rest = Q.top(qs)
    in_first = sum(1 for q in qs if q.get("doFirst"))
    st = _stalled(I, stalled_ids)
    badge = f'<span class="cnt {tone}">{n} need you</span>' if n else ""
    pct = f'<span class="mono">{I["pct"]}%</span>' if I["pct"] is not None else ""
    seats = f'<span class="chips">{parts.get("chips", "")}</span>' if I["seats"] else "<span>No seats</span>"
    eta = I["eta"].get("text") or "No ETA yet"
    stl = pill(f"{len(st)} stalled", "risk", "") if st else ""
    meter = parts.get("meter", "")
    head = (f'<a class="ihead" href="#focus-{I["id"]}" aria-label="{e("Rank " + str(I["rank"]) + ", " + I["name"] + ": " + I["frac"] + ", " + str(n) + " need you. Open its page")}">'
            f'<span class="rk mono">{I["rank"]}</span><span class="iname">{e(I["name"])}</span><span class="ichev" aria-hidden="true">&rsaquo;</span>'
            f'<span class="iline">{badge}{pill(I["pill"], I["tone"], I["dot"])}{pct}<span>{e(I["frac"])}</span></span>'
            f'<span class="imeter">{meter}</span>'
            f'<span class="iline"><span>ETA {e(eta)}</span>{seats}{stl}</span></a>')
    extra = ""
    if rest:
        extra += f'<a class="more2" href="#focus-{I["id"]}">Show {rest} more for this initiative</a>'
    if in_first:
        extra += f'<a class="more2" href="#dofirst">{in_first} more sits in Do first above</a>'
    if shown:
        body = f'<div class="iq"><div class="qgrid">{"".join(qcard(q, now, kit, {}) for q in shown)}</div>{extra}</div>'
    elif extra:
        body = f'<div class="iq">{extra}</div>'
    else:
        body = '<div class="quiet">Nothing waits on you here.</div>'
    return f'<div class="init{" zero" if not n else ""}" id="row-{I["id"]}">{head}{body}</div>'


def row_none(qs, un, now, kit, note="open cards on no initiative"):
    e = kit["e"]
    n, tone = Q.needs_badge(qs)
    shown, rest = Q.top(qs)
    badge = f'<span class="cnt {tone}">{n} need you</span>' if n else ""
    head = (f'<a class="ihead" href="#focus-none" aria-label="Not tied to an initiative: {n} questions, {un} open cards. Open its page">'
            f'<span class="rk mono">·</span><span class="iname">Not tied to an initiative</span><span class="ichev" aria-hidden="true">&rsaquo;</span>'
            f'<span class="iline">{badge}<span>{n} question{"s" if n != 1 else ""} the PM has not tagged · {un} {e(note)}</span></span></a>')
    extra = f'<a class="more2" href="#focus-none">Show {rest} more not tied to an initiative</a>' if rest else ""
    body = (f'<div class="iq"><div class="qgrid">{"".join(qcard(q, now, kit, {}) for q in shown)}</div>{extra}</div>' if shown else '<div class="quiet">Every question carries an initiative.</div>')
    return f'<div class="init none{" zero" if not n else ""}" id="row-none">{head}{body}</div>'


def _cols(I, kit, stalled_ids):
    e, plain = kit["e"], kit["plain"]
    out = ""
    for name, key in (("To do", "todo"), ("In progress", "doing"), ("Done", "done")):
        cs = sorted([c for c in _cards(I) if c["col"] == key], key=lambda c: c["foot"])
        items = "".join(f'<div class="kc"><div class="t">{e(plain(c["title"]))}</div><div class="f"><span class="mono">{e(c["foot"])}</span>'
                        f'{"<span class=age>stalled</span>" if c["foot"] in stalled_ids and key != "done" else ""}</div></div>' for c in cs[:8])
        more = f'<div class="more">+{len(cs) - 8} more in the tracker</div>' if len(cs) > 8 else ""
        out += f'<div class="col"><h4 class="eb">{name} · {len(cs)}</h4>{items or "<p class=empty>None</p>"}{more}</div>'
    return f'<div class="cols3">{out}</div>'


LEGEND = ('<div class="legend"><span><svg width="28" height="8" aria-hidden="true"><line x1="0" y1="4" x2="28" y2="4" stroke="var(--chart-ideal)" stroke-width="1.5" stroke-dasharray="4 4"/></svg>Scope. A step up means work was added.</span>'
          '<span><svg width="28" height="8" aria-hidden="true"><line x1="0" y1="4" x2="20" y2="4" stroke="var(--chart-line)" stroke-width="2"/><circle cx="23" cy="4" r="3.5" fill="var(--chart-line)"/></svg>Still open. The dot is now.</span></div>')


def focus(I, qs, parts, now, kit, stalled_ids):
    e, pill = kit["e"], kit["pill"]
    n, tone = Q.needs_badge(qs)
    st = _stalled(I, stalled_ids)
    eta = I["eta"]
    facts = (f'<div class="ffacts"><div><b class="mono">{(str(I["pct"]) + "%") if I["pct"] is not None else "No percent"}</b>{e(I["frac"])}</div>'
             f'<div><b>ETA</b>{e(eta.get("text") or "No ETA yet")}{("<br>" + e(eta["note"])) if eta.get("note") else ""}</div>'
             f'<div><b>Seats</b>{e(parts.get("seatsV") or "None assigned")}</div><div><b>Stalled</b>{len(st)} card{"s" if len(st) != 1 else ""}</div></div>')
    qhtml = "".join(qcard(q, now, kit, {}) for q in Q.order(qs)) or '<p class="empty">Nothing waits on you here.</p>'
    first_note = '<p class="caption">A question marked "Pinned on your word" or holding a release also sits in Do first.</p>' if any(q.get("doFirst") for q in qs) else ""
    bd = parts.get("bd") or '<p class="empty">No measured scope, so no burndown.</p>'
    cards = _cols(I, kit, stalled_ids) if _cards(I) else ""
    return (f'<section class="focus" id="focus-{I["id"]}" aria-label="{e(I["name"])}"><a class="back" href="#inbox">&lsaquo; All initiatives</a>'
            f'<div class="fhead"><div class="qmeta"><span class="rk mono">{I["rank"]}</span>{pill(I["pill"], I["tone"], I["dot"])}{f"<span class={chr(34)}cnt {tone}{chr(34)}>{n} need you</span>" if n else ""}</div>'
            f'<h2>{e(I["name"])}</h2>{parts.get("meter", "")}{facts}</div>'
            f'<h3 class="eb">Needs you · {n}</h3><div class="fq">{qhtml}</div>{first_note}'
            f'<h3 class="eb">Burndown</h3><div class="fbd">{bd}{LEGEND}</div>'
            + (f'<h3 class="eb">Cards by status</h3>{cards}' if cards else "")
            + f'<h3 class="eb">Epics and cards</h3><div class="fbody">{parts.get("body", "")}</div></section>')


def focus_none(qs, um, now, kit, tracker="the tracker"):
    e = kit["e"]
    qhtml = "".join(qcard(q, now, kit, {}) for q in Q.order(qs)) or '<p class="empty">Every question carries an initiative.</p>'
    more = f'<div class="more">+{um["more"]} more not shown</div>' if um.get("more", 0) > 0 else ""
    return (f'<section class="focus" id="focus-none" aria-label="Not tied to an initiative"><a class="back" href="#inbox">&lsaquo; All initiatives</a>'
            f'<div class="fhead"><h2>Not tied to an initiative</h2><p class="lead">Questions the PM has not tagged with an initiative, because what they block is not on the roadmap row or is unclear. '
            f'This row always sits last, so unranked work never outranks ranked work.</p></div>'
            f'<h3 class="eb">Questions · {len(qs)}</h3><div class="fq">{qhtml}</div>'
            f'<h3 class="eb">Open cards on no initiative · {um.get("count", 0)}</h3><p class="lead">These carry no initiative tag. Tag a card in {e(tracker)} to move it onto the row.</p>'
            f'<div class="cards ucards">{um.get("cards", "")}</div>{more}</section>')


def focus_keys(Ks, tz, kit):
    e = kit["e"]
    return (f'<section class="focus" id="focus-keys" aria-label="Keys"><a class="back" href="#inbox">&lsaquo; Board</a>'
            f'<div class="fhead"><h2>Keys</h2><p class="lead">Every Claude key this team uses, worst first. Red only when a key will cross a line you must act on before it resets.</p></div>'
            f'{KEYS.page(Ks, tz, e)}</section>')


def inbox(D, kit, collect):
    """-> html for Do first, the ranked inbox and every focus page. D: the board's data with D['initiatives'] and D['keys']."""
    now, tz, e = D["now"], D["tz"], kit["e"]
    R = D.get("initiatives")
    inis = R["inis"] if R else []
    names = {I["rank"]: I["name"] for I in inis}
    for q in D["questions"]:
        if "sev" not in q:   # a question built without the derived fields
            Q.enrich(q)
    G = Q.group(D["questions"], list(names))
    stalled_ids = D.get("stalledIds", set())
    rows = "".join(row(I, G[I["rank"]], collect.get(I["id"], {}), now, kit, stalled_ids) for I in inis)
    um = collect.get("unmapped", {"cards": "", "more": 0, "count": (R or {}).get("unmapped", {}).get("count", 0)})
    rows += row_none(G[None], um.get("count", 0), now, kit, D.get("unmappedNote", "open cards on no initiative"))
    pages = "".join(focus(I, G[I["rank"]], collect.get(I["id"], {}), now, kit, stalled_ids) for I in inis)
    pages += focus_none(G[None], um, now, kit, D.get("tracker", "the tracker")) + focus_keys(D["keys"], tz, kit)
    sel = "".join(f'.panes:has(#focus-{I["id"]}:target) #row-{I["id"]}{{border-color:var(--accent-border)}}' for I in inis) + ".panes:has(#focus-none:target) #row-none{border-color:var(--accent-border)}"
    notag = "" if R else '<div class="notice">The roadmap initiatives could not be built, so every question shows as not tied.</div>'
    tools = ('<div class="tools"><div class="label-d">Roadmap · your rank order · questions under each</div>'
             '<div class="seg" role="group" aria-label="Filter"><button type="button" class="btn on" data-filter="all" aria-pressed="true">All</button>'
             '<button type="button" class="btn" data-filter="need" aria-pressed="false">Needs me</button></div></div>')
    return (f'<style>{sel}</style>{do_first(G, now, kit, names)}{notag}<div class="panes"><section class="inbox" id="inbox" aria-label="Roadmap initiatives in rank order">{tools}'
            f'<div class="ilist">{rows}</div><p class="caption">Read only for now: {e(ANSWER)}. Tap an initiative for its page: questions, burndown and cards.</p></section>{pages}</div>'), G
