#!/usr/bin/python3 -I
"""Builds design/board-sample.html: Open Kanban board (questions inside initiatives, Do first, focus pages, Keys tile) with
invented sample data (a fictional company). Run: python3 -I source/build_sample_board.py"""
import html, os, sys
from datetime import datetime, timedelta, timezone
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import initiatives_ref as IR
import theme_ref as THEME
import inbox_ref as INBOX
import keys_ref as KEYS

tz = timezone(timedelta(hours=-4))
now = datetime(2026, 12, 16, 12, 0, tzinfo=tz)
esc = lambda x: html.escape(str(x))
CH = '<svg class="chev" width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" aria-hidden="true"><path d="m6 9 6 6 6-6"/></svg>'


def pill(t, tone="", dot=""):
    return f'<span class="pill {tone}">{f"<i class={chr(34)}{dot}{chr(34)}></i>" if dot or tone else ""}{esc(t)}</span>'


def avatar(sid, st, cls="av"):
    d = {"working": "w", "idle": "id", "risk": "risk", "now": "now", "off": "off"}[st]
    return f'<span class="{cls}" title="{esc(sid)}">{esc(sid[:2].upper())}<b class="{d}"></b></span>'


kit = dict(e=esc, pill=pill, avatar=avatar, chev=CH, plain=lambda t: t, collect={})


def hist(steps):
    return [{"ts": (now - timedelta(hours=len(steps) - i)).astimezone(timezone.utc).isoformat(timespec="seconds"), "done": d, "scope": s} for i, (d, s) in enumerate(steps)]


def ini(rank, name, done, scope, history, **kw):
    cs = [{"title": f"{name} task {i + 1}", "state": "Done" if i < done else "To do", "done": i < done, "foot": f"S-{rank}{i:02d}",
           **({"col": "doing", "state": "In progress"} if done <= i < done + 2 else {})} for i in range(scope)]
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
   "human": [{"title": "Customer quote from a friendly security lead", "note": "Owner action. Not counted."}]}


def q(i, text, ini_rank, blocks, hours, **kw):
    d = dict(id=f"q{i}", text=text, initiative=ini_rank, blocks=blocks, asked=now - timedelta(hours=hours), askedBy="pm", pos=i, section="blocks")
    d.update(kw)
    return INBOX.Q.enrich(d)


QS = [
    q(1, "Deploy the Thursday release to production?", 1, "the release and every fix waiting behind it", 20, holdsRelease=True),
    q(2, "Which of the two sign-in designs should the team build?", 2, "two cards in Unblock feature work", 6),
    q(3, "Is the new pricing page wording approved?", 2, "one card", 30),
    q(4, "Should the team buy the extra test devices?", 2, "nothing is blocked yet", 3, section="decisions"),
    q(5, "Does the partner contract need a second reader?", 4, "one pull request", 8),
    q(6, "Rename the product in the app store listing?", None, "nothing is blocked yet", 50, section="decisions", untaggedWhy="not on the roadmap row"),
    q(7, "Approve the vendor invoice?", 3, "nothing is blocked yet", 2, section="decisions", pinned=True),
]

keysspec = [
    {"id": "team", "name": "Team key", "who": "every build seat", "lines": [{"at": 90, "what": "last 10% is held back, seats move to the owner's plan", "owner": False, "label": "90% ceiling"}], "source": "the sample reading"},
    {"id": "owner", "name": "Owner's own plan", "who": "the owner and their assistants", "lines": [{"at": 80, "what": "all stop, your call", "owner": True, "label": "your 80% line"}], "source": "the sample reading"},
]


def series(start, step_per_h, hours, resets):
    t0 = now - timedelta(hours=hours)
    return [{"ts": (t0 + timedelta(hours=i)).astimezone(timezone.utc).isoformat(timespec="seconds"), "key": "", "usedPct": round(start + step_per_h * i, 2), "resetsAt": resets.isoformat()} for i in range(hours + 1)]


rt, ro = now + timedelta(days=2, hours=5), now + timedelta(days=5)
Ks = []
for spec, used, per_h, reset in ((keysspec[0], 61.0, 0.4, rt), (keysspec[1], 71.0, 1.1, ro)):
    h = series(used - per_h * 24, per_h, 24, reset)
    Ks.append(KEYS.analyze(spec, {"usedPct": used, "resetsAt": reset, "sampledAt": now - timedelta(minutes=4)}, h, now, tz))

row, sec = IR.render_row(R, now, tz, kit)
D = {"now": now, "tz": tz, "questions": QS, "keys": Ks, "initiatives": R, "stalledIds": {"S-107", "S-108"}, "unmappedNote": "open cards on no initiative", "tracker": "the tracker"}
inbox_html, G = INBOX.inbox(D, kit, kit["collect"])
nq = len(QS)
tiles = (f'<nav class="tiles" aria-label="Summary"><a class="tile s2 t-wait now" href="#inbox"><div class="eb">Waiting on you</div><div class="num hero mono">{nq}</div>'
         f'<div class="row"><div class="ctx">questions<br>{len(G["first"])} in Do first</div>{pill("Needs you", "now", "")}</div></a>{KEYS.tile(Ks, esc)}</nav>')
css = THEME.css() + "\n" + "\n".join(open(os.path.join(HERE, f)).read() for f in ("board.css", "initiatives.css", "inbox.css"))
js = open(os.path.join(HERE, "board.js")).read()
page = (f'<!doctype html><html lang="en" data-theme="midnight"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover"><meta name="robots" content="noindex">'
        f'<title>Open Kanban board: questions in initiatives and Keys tile, sample data</title><style>{css}</style></head><body>'
        f'<div class="topbar"><span class="nm">Acme board</span><a class="redc mono" href="#inbox" aria-label="{nq} questions waiting on you">{nq}</a>{THEME.switcher()}</div><div class="page">'
        f'<header class="top"><div class="lock"><div><div class="eb">Sample team board</div><div class="nm">Acme (sample data)</div></div></div>'
        f'<div class="meta"><span class="rt mono">Read 12:00 AST</span>{THEME.switcher()}</div></header>'
        f'<p class="caption">All names and numbers on this page are invented sample data.</p>'
        f'{tiles}{inbox_html}<div class="label-d">Details</div><div class="acc">{sec}</div></div><script>{js}</script></body></html>')
out = os.path.join(HERE, "..", "design", "board-sample.html")
open(out, "w").write(page)
print("wrote", os.path.normpath(out), len(page))
