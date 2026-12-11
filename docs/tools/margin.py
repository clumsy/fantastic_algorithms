"""Write each post's margin cues (from cues.py) into its page, for cue.js to show beside the text.

A cue belongs to a section heading: a small drawing (an SVG string from cuelib.py) or one of the post's own
small figures ("move:img/name.svg"), and a one-line caption. The cues go into a hidden <aside class="cues">
at the end of the article. A moved figure is also wrapped in <div class="cue-moved"> where it stands, so
that when the margin is shown the figure appears there instead, and when it is not (narrow screens, print)
it stays in the text.

Idempotent: the aside and the wrappers are rebuilt on every run, so cues.py is the source.
"""
import html
import os
import re
import sys

TOOLS = os.path.dirname(os.path.abspath(__file__))
DOCS = os.path.dirname(TOOLS)
sys.path.insert(0, TOOLS)
from cues import CUES   # noqa: E402

index = open(os.path.join(DOCS, "index.html")).read()
slugs = re.findall(r'<li><a href="([^"/]+)/index.html">', index)
missing = [s for s in slugs if s not in CUES]
unknown = [s for s in CUES if s not in slugs]
if unknown:
    sys.exit(f"cues.py: unknown posts {unknown}")
if missing:
    sys.exit(f"cues.py: no cues for {len(missing)} posts: {', '.join(missing[:12])}{' ...' if len(missing) > 12 else ''}")

done = 0
for slug in slugs:
    path = os.path.join(DOCS, slug, "index.html")
    h = open(path).read()
    h2 = re.sub(r'\n?<aside class="cues" hidden>.*?</aside>\n?', "\n", h, flags=re.S)
    h2 = re.sub(r'<div class="cue-moved" data-section="[^"]*">(.*?)</div><!-- /cue-moved -->', r"\1", h2, flags=re.S)
    ids = re.findall(r'<h3 id="([^"]+)"', h2)
    items = []
    for section, drawing, caption in CUES[slug]:
        if section not in ids:
            sys.exit(f"{slug}: cues.py names a section that is not in the post: {section}")
        if drawing.startswith("move:"):
            src = drawing[5:]
            m = re.search(r'<img src="' + re.escape(src) + r'"[^>]*>', h2)
            if not m:
                sys.exit(f"{slug}: no figure {src} to move into the margin")
            img = m.group(0)
            at = h2.rfind('<h3 id="', 0, m.start())
            home = h2[at + 8:h2.index('"', at + 8)] if at >= 0 else None
            if home != section:
                sys.exit(f"{slug}: {src} is in section {home}, so it can only move into that section's cue, not {section}")
            h2 = h2[:m.start()] + f'<div class="cue-moved" data-section="{section}">{img}</div><!-- /cue-moved -->' + h2[m.end():]
            alt = re.search(r'alt="([^"]*)"', img)
            drawing = f'<img src="{src}" alt="{alt.group(1) if alt else ""}" style="display: block; width: 100%;"/>'
        elif not drawing.startswith("<svg"):
            sys.exit(f"{slug}: a cue must be an SVG or move:img/...")
        items.append(f'<figure class="cue" data-section="{section}">{drawing}<figcaption>{html.escape(caption, quote=False)}</figcaption></figure>')
    aside = '<aside class="cues" hidden>\n' + "\n".join(items) + "\n</aside>\n"
    k = h2.rindex("</article>")
    h2 = h2[:k].rstrip("\n") + "\n" + aside + h2[k:]
    if h2 != h:
        open(path, "w").write(h2)
    done += 1
print(f"margin: cues for {done} posts, {sum(len(v) for v in CUES.values())} cues")
