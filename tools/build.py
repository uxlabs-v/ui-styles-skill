#!/usr/bin/env python3
"""Build the style reference files and the preview gallery from styles_data.py,
and check every palette for WCAG contrast.

Usage:
    python3 tools/build.py          build files, then print the contrast report
    python3 tools/build.py --check  only print the contrast report

Exits with 1 if any required pair fails WCAG AA.
"""
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
SKILL = os.path.join(ROOT, "ui-styles")
sys.path.insert(0, HERE)
from styles_data import STYLES  # noqa: E402

PARTS = ["container", "h1", "card", "btn", "btn2", "input", "tag"]
SELECTORS = {
    "container": "", "h1": " h1", "card": " .card", "btn": " .btn", "btn2": " .btn2",
    "input": " .input", "tag": " .tag",
}


# ---------- contrast ----------

def rgb(hexstr):
    h = hexstr.strip().lstrip("#")
    if len(h) != 6:
        return None
    return tuple(int(h[i:i + 2], 16) / 255 for i in (0, 2, 4))


def luminance(c):
    def ch(v):
        return v / 12.92 if v <= 0.03928 else ((v + 0.055) / 1.055) ** 2.4
    r, g, b = (ch(v) for v in c)
    return 0.2126 * r + 0.7152 * g + 0.0722 * b


def ratio(a, b):
    la, lb = luminance(a), luminance(b)
    hi, lo = max(la, lb), min(la, lb)
    return (hi + 0.05) / (lo + 0.05)


def contrast_rows(style):
    v = style["vars"]
    pairs = [
        ("text on background", "text", "bg", 4.5),
        ("text on surface", "text", "surface", 4.5),
        ("muted text on background", "muted", "bg", 4.5),
        ("button text on accent", "on-accent", "accent", 4.5),
    ]
    rows = []
    for label, fg, bg, need in pairs:
        a, b = rgb(v[fg]), rgb(v[bg])
        if a is None or b is None:
            rows.append((label, None, need, "translucent: depends on what is behind it"))
            continue
        r = ratio(a, b)
        rows.append((label, r, need, "pass" if r >= need else "FAIL"))
    return rows


# ---------- css ----------

def root_vars(style, selector=":root"):
    v = style["vars"]
    f = style["fonts"]
    lines = ["%s {" % selector]
    for k, val in v.items():
        lines.append("  --%s: %s;" % (k, val))
    lines.append("  --font-head: '%s', serif;" % f["head"] if "serif" in f["head"].lower() or f["head"] in SERIFS else "  --font-head: '%s', system-ui, sans-serif;" % f["head"])
    lines.append("  --font-body: '%s', system-ui, sans-serif;" % f["body"] if f["body"] not in SERIFS else "  --font-body: '%s', Georgia, serif;" % f["body"])
    lines.append("}")
    return "\n".join(lines)


SERIFS = {"Playfair Display", "Source Serif 4", "Cormorant Garamond", "Fraunces", "IM Fell English",
          "EB Garamond", "Shippori Mincho"}

BASE = {
    "container": "background: var(--bg); color: var(--text); font-family: var(--font-body);",
    "h1": "font-family: var(--font-head); color: var(--text);",
    "card": "", "btn": "font-family: inherit; cursor: pointer;", "btn2": "font-family: inherit; cursor: pointer;",
    "input": "font-family: inherit; color: var(--text); width: 100%;", "tag": "",
}


def style_css(style, scope=""):
    out = []
    for part in PARTS:
        decl = (BASE[part] + " " + style["css"].get(part, "")).strip()
        sel = (scope + SELECTORS[part]).strip() or ".ui"
        out.append("%s { %s }" % (sel, decl))
    if style["css"].get("card_after"):
        out.append("%s .card::after { %s }" % (scope or ".ui", style["css"]["card_after"]))
    out.append("%s .muted { color: var(--muted); }" % (scope or ".ui"))
    out.append("%s .input::placeholder { color: var(--muted); opacity: 1; }" % (scope or ".ui"))
    out.append("%s :focus-visible { outline: 3px solid var(--accent-2); outline-offset: 3px; }" % (scope or ".ui"))
    return "\n".join(out)


def font_link(styles):
    fams = "&family=".join(s["fonts"]["google"] for s in styles)
    return "https://fonts.googleapis.com/css2?family=%s&display=swap" % fams


MARKUP = """<div class="ui {cls}">
  <span class="tag">{tag}</span>
  <h1>{title}</h1>
  <p class="muted">A short line of body text to show the reading size and colour.</p>
  <div class="card">
    <strong>Invoice #1042</strong>
    <p class="muted">Due in 3 days. 2 reminders sent.</p>
    <input class="input" placeholder="Add a note" aria-label="Add a note">
  </div>
  <div class="row">
    <button class="btn">Send reminder</button>
    <button class="btn2">Preview</button>
  </div>
</div>"""


# ---------- reference files ----------

def md_for(style):
    s = style
    rows = contrast_rows(s)
    v = s["vars"]
    lines = []
    lines.append("# %s" % s["name"])
    lines.append("")
    lines.append("Also called: %s" % ", ".join(s["aliases"]))
    lines.append("")
    lines.append(s["feel"])
    lines.append("")
    lines.append("**Use for:** %s  " % s["use"])
    lines.append("**Avoid for:** %s" % s["avoid"])
    lines.append("")
    lines.append("## Tokens")
    lines.append("")
    lines.append("| Token | Value |")
    lines.append("|-------|-------|")
    for k, val in v.items():
        lines.append("| `--%s` | `%s` |" % (k, val))
    lines.append("| Heading font | %s (Google Fonts) |" % s["fonts"]["head"])
    lines.append("| Body font | %s (Google Fonts) |" % s["fonts"]["body"])
    lines.append("")
    lines.append("Contrast (WCAG AA needs 4.5:1 for body text):")
    lines.append("")
    for label, r, need, verdict in rows:
        if r is None:
            lines.append("- %s: %s" % (label, verdict))
        else:
            lines.append("- %s: %.1f:1, %s" % (label, r, verdict))
    lines.append("")
    lines.append("## CSS")
    lines.append("")
    lines.append("```html")
    lines.append('<link href="%s" rel="stylesheet">' % font_link([s]))
    lines.append("```")
    lines.append("")
    lines.append("```css")
    lines.append(root_vars(s))
    lines.append("")
    lines.append(style_css(s, ".ui"))
    lines.append("```")
    lines.append("")
    lines.append("The class names (`.ui`, `.card`, `.btn`, `.btn2`, `.input`, `.tag`, `.muted`) match `preview/template.html`. Map them onto the project's own components.")
    lines.append("")
    lines.append("## Components")
    lines.append("")
    for c in s["components"]:
        lines.append("- %s" % c)
    lines.append("")
    lines.append("## Imagery and icons")
    lines.append("")
    lines.append(s["imagery"])
    lines.append("")
    lines.append("## Accessibility")
    lines.append("")
    for a in s["a11y"]:
        lines.append("- %s" % a)
    lines.append("")
    lines.append("## Brand identity")
    lines.append("")
    lines.append(s["brand"])
    lines.append("")
    lines.append("## Image prompt")
    lines.append("")
    lines.append("> %s" % s["prompt"])
    lines.append("")
    lines.append("## Don't")
    lines.append("")
    for d in s["dont"]:
        lines.append("- %s" % d)
    lines.append("")
    return "\n".join(lines)


# ---------- gallery and template ----------

PAGE_CSS = """
* { box-sizing: border-box; }
body { margin: 0; font-family: system-ui, sans-serif; background: #111; color: #eee; }
header { padding: 32px 32px 8px; }
header h1 { margin: 0 0 4px; font-size: 22px; }
header p { margin: 0; color: #aaa; font-size: 14px; }
.grid { display: grid; grid-template-columns: repeat(auto-fill, minmax(340px, 1fr)); gap: 20px; padding: 24px 32px 48px; }
figure { margin: 0; }
figcaption { font-size: 13px; color: #bbb; padding: 8px 2px 0; }
.ui { padding: 28px 24px; min-height: 400px; border-radius: 12px; overflow: hidden; display: flex; flex-direction: column; gap: 14px; }
.ui h1 { margin: 0; font-size: 2rem; line-height: 1.1; }
.ui p { margin: 0; }
.ui .card { padding: 20px; display: flex; flex-direction: column; gap: 10px; }
.ui .row { display: flex; gap: 12px; flex-wrap: wrap; align-items: center; }
.ui .tag { align-self: flex-start; }
"""


def gallery(styles):
    css = [PAGE_CSS]
    figs = []
    for s in styles:
        cls = "s-" + s["slug"]
        css.append(root_vars(s, "." + cls))
        css.append(style_css(s, "." + cls))
        figs.append("<figure>%s<figcaption>%s</figcaption></figure>" % (
            MARKUP.format(cls=cls, tag=s["name"], title="Get paid on time"), s["name"]))
    return """<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>UI styles gallery</title>
<link rel="preconnect" href="https://fonts.googleapis.com">
<link href="%s" rel="stylesheet">
<style>%s</style>
</head>
<body>
<header><h1>UI styles gallery</h1><p>The same components in %d styles. Built from tools/styles_data.py.</p></header>
<main class="grid">
%s
</main>
</body>
</html>
""" % (font_link(styles), "\n".join(css), len(styles), "\n".join(figs))


TEMPLATE = """<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Style preview</title>
<!-- 1. Paste the style's Google Fonts <link> here -->
<style>
* { box-sizing: border-box; }
body { margin: 0; }
.ui { min-height: 100vh; padding: 48px 32px; display: flex; flex-direction: column; gap: 16px; max-width: 720px; margin: 0 auto; }
.ui h1 { margin: 0; font-size: 2.4rem; line-height: 1.1; }
.ui p { margin: 0; }
.ui .card { padding: 24px; display: flex; flex-direction: column; gap: 12px; }
.ui .row { display: flex; gap: 12px; flex-wrap: wrap; align-items: center; }
.ui .tag { align-self: flex-start; }
/* 2. Paste the style's CSS block (the :root variables and rules) below */

</style>
</head>
<body>
""" + MARKUP.format(cls="", tag="Style name", title="Get paid on time") + """
</body>
</html>
"""


def report():
    fails = 0
    for s in STYLES:
        for label, r, need, verdict in contrast_rows(s):
            if verdict == "FAIL":
                fails += 1
                print("FAIL  %-20s %-26s %.2f:1 (needs %.1f)" % (s["name"], label, r, need))
    lows = [(s["name"], min((r for _, r, _, _ in contrast_rows(s) if r), default=0)) for s in STYLES]
    print("%d styles checked, %d failing pairs." % (len(STYLES), fails))
    print("Lowest ratio per style: " + ", ".join("%s %.1f" % (n, r) for n, r in lows))
    return fails


def main():
    if "--check" not in sys.argv:
        os.makedirs(os.path.join(SKILL, "styles"), exist_ok=True)
        os.makedirs(os.path.join(SKILL, "preview"), exist_ok=True)
        for s in STYLES:
            with open(os.path.join(SKILL, "styles", s["slug"] + ".md"), "w") as f:
                f.write(md_for(s))
        with open(os.path.join(SKILL, "preview", "gallery.html"), "w") as f:
            f.write(gallery(STYLES))
        with open(os.path.join(SKILL, "preview", "template.html"), "w") as f:
            f.write(TEMPLATE)
        print("Wrote %d style files, gallery.html and template.html." % len(STYLES))
    sys.exit(1 if report() else 0)


if __name__ == "__main__":
    main()
