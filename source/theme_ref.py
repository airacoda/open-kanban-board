#!/usr/bin/python3 -I
"""Open Kanban board: themes (skins). Finds every theme file in source/themes/, builds the CSS and the theme switcher.
A theme is one CSS file whose first line is a header comment:  /* theme: <id> | <label> | <light|dark> */
and whose rules are scoped to :root[data-theme="<id>"]. Drop a file in source/themes/ and it appears in the switcher.
tokens.css (structure, no colour) always loads first; template.css is a starting point and is never listed. See docs/THEMING.md."""
import html, os, re

HERE = os.path.dirname(os.path.abspath(__file__))
THEME_DIR = os.path.join(HERE, "themes")
HEADER = re.compile(r"/\*\s*theme:\s*([a-z0-9-]+)\s*\|\s*([^|*]+?)\s*\|\s*(light|dark)\s*\*/")
DEFAULT_DARK, DEFAULT_LIGHT = "midnight", "paper"   # used when the viewer has not picked one: follows the device setting


def discover(theme_dir=THEME_DIR):
    """-> [{"id", "label", "scheme", "path"}], defaults first, then by label."""
    out = []
    for name in sorted(os.listdir(theme_dir)):
        if not name.endswith(".css") or name in ("tokens.css", "template.css"):
            continue
        path = os.path.join(theme_dir, name)
        with open(path) as f:
            m = HEADER.search(f.readline())
        if m:
            out.append({"id": m.group(1), "label": m.group(2), "scheme": m.group(3), "path": path})
    order = {DEFAULT_DARK: 0, DEFAULT_LIGHT: 1}
    return sorted(out, key=lambda t: (order.get(t["id"], 2), t["label"].lower()))


def css(themes=None):
    """All theme CSS, tokens first. Inline it in a <style> or write it to one file."""
    themes = discover() if themes is None else themes
    parts = [open(os.path.join(THEME_DIR, "tokens.css")).read()]
    parts += [open(t["path"]).read() for t in themes]
    return "\n".join(parts)


def switcher(themes=None, label="Theme"):
    """The theme picker: a native <select>. "System" follows the device (DEFAULT_DARK or DEFAULT_LIGHT). board.js does the rest."""
    themes = discover() if themes is None else themes
    e = html.escape
    opts = '<option value="auto">System</option>' + "".join(f'<option value="{e(t["id"])}">{e(t["label"])}</option>' for t in themes)
    return (f'<label class="theme-pick"><span class="eb">{e(label)}</span>'
            f'<select data-theme-select data-default-dark="{DEFAULT_DARK}" data-default-light="{DEFAULT_LIGHT}" aria-label="{e(label)}">{opts}</select></label>')


if __name__ == "__main__":
    for t in discover():
        print(f'{t["id"]:12} {t["scheme"]:5} {t["label"]}')
