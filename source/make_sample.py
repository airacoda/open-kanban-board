#!/usr/bin/python3 -I
"""Builds design/initiatives-row-mockup-sample.html: the INITIATIVES row with invented sample data (a fictional company).
Run: python3 -I source/make_sample.py"""
import html, os, sys
from datetime import datetime, timedelta, timezone
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import initiatives_ref as IR

tz = timezone(timedelta(hours=-4))
now = datetime(2026, 12, 16, 12, 0, tzinfo=tz)
esc = lambda x: html.escape(str(x))
CH = '<svg class="chev" width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" aria-hidden="true"><path d="m6 9 6 6 6-6"/></svg>'


def pill(t, tone="", dot=""):
    return f'<span class="pill {tone}">{f"<i class={chr(34)}{dot}{chr(34)}></i>" if dot or tone else ""}{esc(t)}</span>'


def avatar(sid, st, cls="av"):
    d = {"working": "w", "idle": "id", "risk": "risk", "now": "now", "off": "off"}[st]
    return f'<span class="{cls}" title="{esc(sid)}">{esc(sid[:2].upper())}<b class="{d}"></b></span>'


kit = dict(e=esc, pill=pill, avatar=avatar, chev=CH, plain=lambda t: t)


def hist(steps):
    return [{"ts": (now - timedelta(hours=len(steps) - i)).astimezone(timezone.utc).isoformat(timespec="seconds"), "done": d, "scope": s} for i, (d, s) in enumerate(steps)]


def ini(rank, name, done, scope, history, **kw):
    cs = [{"title": f"{name} task {i + 1}", "state": "Done" if i < done else "To do", "done": i < done, "foot": f"S-{rank}{i:02d}"} for i in range(scope)]
    half = max(1, len(cs) // 2)
    epics = [{"name": "First epic", "foot": f"E-{rank}1", "cards": cs[:half]}, {"name": "Second epic", "foot": f"E-{rank}2", "cards": cs[half:]}]
    base = dict(rank=rank, id=f"ini-{rank}", name=name, done=done, scope=scope, unit="cards", pct=round(100 * done / scope) if scope else None,
                frac=f"{done} of {scope} cards done", state="ok", tone="", pill="On track", dot="ok", sub="Child cards done over total.", needsYouCards=0, handKept=False,
                seats=[("ann", "working"), ("bo", "idle")], working=1,
                eta={"text": "Thu 17 Dec 08:00 to 20:00", "short": "17 Dec", "note": "PM estimate.", "end": "2026-12-17T20:00:00-04:00"},
                history=history, epics=epics, lead=None)
    base.update(kw)
    return base


R = {"inis": [
    ini(1, "Platform cleanup", 7, 20, hist([(0, 20), (2, 20), (4, 20), (5, 22), (7, 20)]), tone="risk", pill="At risk", dot="", lead="Example: changes wait for the next release."),
    ini(2, "Unblock feature work", 1, 2, hist([(0, 2), (0, 2), (1, 2)]), needsYouCards=1, tone="now", pill="Needs you", dot="", seats=[("cy", "now")], working=0),
    ini(3, "Mobile designs", 19, 36, hist([(12, 36), (15, 36), (19, 36)]), seats=[("di", "working"), ("ed", "working"), ("fa", "idle")], working=2,
        eta={"text": "No ETA yet", "short": "", "note": "Waiting on the PM's estimate."}),
    ini(4, "Partner pull requests", 17, 18, hist([(14, 18), (16, 18), (17, 18)]), seats=[("gi", "idle")], working=0, pill="Nearly done"),
    ini(5, "Investor ready", 0, 0, [], state="missing", pct=None, frac="Counting claims", pill="Counting", dot="id", epics=[], seats=[], working=0,
        eta={"text": "No ETA yet", "short": "", "note": "The claim list is not written yet."}),
], "unmapped": {"count": 3, "cards": [{"title": "Sample card on no roadmap initiative", "state": "To do", "foot": "S-901"}, {"title": "Another untagged card", "state": "In review", "foot": "S-902"}, {"title": "A third untagged card", "state": "To do", "foot": "S-903"}]},
   "human": [{"title": "Customer quote from a friendly security lead", "note": "Owner action. Not counted."}, {"title": "Sign the first design partner", "note": "Owner action. Not counted."}]}

row, sec = IR.render_row(R, now, tz, kit)
css = "\n".join(open(os.path.join(HERE, f)).read() for f in ("theme-sample.css", "board.css", "initiatives.css"))
js = open(os.path.join(HERE, "board.js")).read()
page = (f'<!doctype html><html lang="en" data-theme="dark"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover"><meta name="robots" content="noindex">'
        f'<title>Open Kanban board: initiatives row, sample data</title><style>{css}</style></head><body><div class="page">'
        f'<header class="top"><div class="lock"><div><div class="eb">Sample team board</div><div class="nm">Acme (sample data)</div></div></div>'
        f'<div class="meta"><span class="rt mono">Read 12:00 AST</span><div class="seg"><button class="btn" data-theme-btn="dark">Dark</button><button class="btn" data-theme-btn="light">Light</button></div></div></header>'
        f'<p class="caption">All names and numbers on this page are invented sample data. The initiatives row sits above the other tiles and widgets.</p>'
        f'{row}<div class="label-d">Details</div><div class="acc">{sec}</div></div><script>{js}</script></body></html>')
out = os.path.join(HERE, "..", "design", "initiatives-row-mockup-sample.html")
open(out, "w").write(page)
print("wrote", os.path.normpath(out), len(page))
