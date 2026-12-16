#!/usr/bin/python3 -I
"""Open Kanban board: questions inside initiatives (phase 1, read only). Brand-neutral and source-neutral.
A board turns its own questions (a morning file, a decisions list, a tracker) into plain dicts and feeds them to inbox_ref. See QUESTIONS.md.

Question dict:
  id (anchor), text (plain English), initiative (rank int, or None when tied to none), untaggedWhy (why it is tied to none, optional),
  blocks (one plain line: what it holds up), holdsRelease (bool: holds a release or production), pinned (bool: owner said "do first"),
  section ("decisions" or "blocks": a question that blocks nothing can wait), asked (aware datetime), askedBy (seat name),
  forOwner (bool: it needs the owner in person), pos (the PM's own order, ties keep it), kind ("yes_no" | "do" | "choice" | "words", for phase 2).
Phase 1 shows no answer buttons. The page says where to answer for now (inbox_ref.ANSWER_NOTE)."""
import re

SEV_ORDER = {"release": 0, "blocks": 1, "wait": 2}
SEV_LABEL = {"release": "Holds the release or production", "blocks": "Blocks work", "wait": "Can wait"}
PROD_RE = re.compile(r"\bproduction\b", re.I)
INI_RE = re.compile(r"\bInitiative:\s*(\d+|none)\b\.?(?:\s*\(([^)]*)\)\.?)?", re.I)
DOFIRST_RE = re.compile(r"\bDo first:\s*yes\b(?:\s*\([^)]*\))?\.?", re.I)


def parse_tags(line):
    """Optional helper for boards whose questions are lines of text. "Initiative: 2", "Initiative: none (reason)", "Do first: yes".
    -> (initiative rank or None, pinned, reason when tagged none)."""
    m = INI_RE.search(line or "")
    rank, why = None, None
    if m:
        if m.group(1).isdigit():
            rank = int(m.group(1))
        else:
            why = (m.group(2) or "").strip() or None
    return rank, bool(DOFIRST_RE.search(line or "")), why


def strip_tags(text):
    """The question as shown: the tag fields are for the board, not for the owner to read."""
    t = DOFIRST_RE.sub("", INI_RE.sub("", text or ""))
    return re.sub(r"\s{2,}", " ", t).strip()


def severity(q):
    """release: holds a release or production. blocks: blocks work. wait: can wait (a decision, or it blocks nothing)."""
    if q.get("holdsRelease") or PROD_RE.search(q.get("blocks") or ""):
        return "release"
    b = (q.get("blocks") or "").strip().lower()
    if q.get("section") == "decisions" or b.startswith("nothing"):
        return "wait"
    return "blocks"


def do_first(q):
    """Do first holds release and production questions, plus any the PM pinned on the owner's word."""
    return bool(q.get("pinned")) or q.get("sev") == "release"


def enrich(q):
    """Adds sev, doFirst and forOwner defaults to a question dict (in place)."""
    q["sev"] = severity(q)
    q["doFirst"] = do_first(q)
    q.setdefault("forOwner", True)
    q.setdefault("pos", 0)
    q.setdefault("untaggedWhy", None)
    return q


def order(qs):
    """Most blocking first; ties keep the PM's order."""
    return sorted(qs, key=lambda q: (SEV_ORDER.get(q.get("sev"), 3), q.get("pos", 0)))


def group(qs, ranks):
    """-> {"first": [...], rank: [...] for every rank, None: [...]}. A question tagged with a rank the board does not have counts as untied.
    Do first questions also stay listed on their initiative's focus page, but never in its top 2."""
    out = {"first": [], None: []}
    for r in ranks:
        out[r] = []
    for q in qs:
        if q.get("doFirst"):
            out["first"].append(q)
        r = q.get("initiative") if q.get("initiative") in ranks else None
        out[r].append(q)
    for k in out:
        out[k] = order(out[k])
    return out


def top(qs, n=2):
    """-> (the n most blocking questions that are not already in Do first, how many more wait behind them)."""
    rest = [q for q in order(qs) if not q.get("doFirst")]
    return rest[:n], max(len(rest) - n, 0)


def needs_badge(qs):
    """-> (count, tone). Red ('now') only when at least one question needs the owner in person."""
    n = len(qs)
    return n, ("now" if any(q.get("forOwner") for q in qs) else "")
