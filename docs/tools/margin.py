"""Write each post's margin cues (from cues.py) into its page, for cue.js to show beside the text.

A cue belongs to a paragraph: cue.js draws it in the right margin level with that paragraph. A cue is
(section, drawing, caption) or (section, drawing, caption, anchor). The drawing is an SVG string from
cuelib.py, or "move:img/name.svg" for one of the post's own small figures in that section, which then leaves
the text while the margin is shown (it is wrapped in <div class="cue-moved"> where it stands) instead of being
shown twice. A drawn cue may carry short labels (values, names, indices) but no sentences, and may not share a section with a figure that
stays in the text. The anchor is a piece of the paragraph's text; without one, a cue goes beside the first paragraph
of its section, and a moved figure beside the paragraph just before it, the one that introduces it.

The paragraph gets data-cue="k" and the cue data-anchor="k"; the cues go into a hidden <aside class="cues"> at
the end of the article. Idempotent: the aside, the wrappers and the marks are rebuilt on every run, so cues.py
is the source.
"""
import html
import os
import re
import sys

TOOLS = os.path.dirname(os.path.abspath(__file__))
DOCS = os.path.dirname(TOOLS)
sys.path.insert(0, TOOLS)
from cues import CUES   # noqa: E402

BLOCK = re.compile(r'<(p|ul|ol|pre)(\s[^>]*)?>', re.S)

index = open(os.path.join(DOCS, "index.html")).read()
slugs = re.findall(r'<li><a href="([^"/]+)/index.html">', index)
missing = [s for s in slugs if s not in CUES]
unknown = [s for s in CUES if s not in slugs]
if unknown:
    sys.exit(f"cues.py: unknown posts {unknown}")
if missing:
    sys.exit(f"cues.py: no cues for {len(missing)} posts: {', '.join(missing[:12])}{' ...' if len(missing) > 12 else ''}")


def plain(s):
    return re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", " ", s))).strip()


done = 0
for slug in slugs:
    path = os.path.join(DOCS, slug, "index.html")
    h = open(path).read()
    h2 = re.sub(r'\n?<aside class="cues" hidden>.*?</aside>\n?', "\n", h, flags=re.S)
    h2 = re.sub(r'<div class="cue-moved" data-section="[^"]*">(.*?)</div><!-- /cue-moved -->', r"\1", h2, flags=re.S)
    h2 = re.sub(r' data-cue="\d+"', "", h2)
    items = []
    for k, cue in enumerate(CUES[slug]):
        section, drawing, caption = cue[:3]
        moved = drawing.startswith("move:")
        anchor = cue[3] if len(cue) > 3 else None
        hs = h2.find(f'<h3 id="{section}"')
        if hs < 0:
            sys.exit(f"{slug}: cues.py names a section that is not in the post: {section}")
        he = h2.find("<h3 id=", hs + 10)
        he = he if he >= 0 else h2.rindex("</article>")
        if drawing.startswith("move:"):
            src = drawing[5:]
            m = re.search(r'<img src="' + re.escape(src) + r'"[^>]*>', h2)
            if not m or not hs < m.start() < he:
                sys.exit(f"{slug}: no figure {src} in section {section} to move into the margin")
            img = m.group(0)
            wrapped = f'<div class="cue-moved" data-section="{section}">{img}</div><!-- /cue-moved -->'
            h2 = h2[:m.start()] + wrapped + h2[m.end():]
            he += len(wrapped) - len(img)
            alt = re.search(r'alt="([^"]*)"', img)
            drawing = f'<img src="{src}" alt="{alt.group(1) if alt else ""}" style="display: block; width: 100%;"/>'
            blocks = [b for b in BLOCK.finditer(h2, hs, m.start())]
            if anchor is None:
                if not blocks:
                    sys.exit(f"{slug}: nothing before {src} in its section to put it beside")
                target = blocks[-1]
            else:
                target = None
        elif not drawing.startswith("<svg"):
            sys.exit(f"{slug}: a cue must be an SVG or move:img/...")
        else:
            # the margin is for pictures: labels inside them (a value, a name, an index) are fine, sentences are
            # not, and nothing may be smaller than 12 units (about 11 px on screen), as the column is drawn at about 1:1
            for m in re.finditer(r'<text[^>]*font-size="([0-9.]+)"[^>]*>(.*?)</text>', drawing):
                size, words = float(m.group(1)), html.unescape(re.sub(r"<[^>]+>", "", m.group(2)))
                if size < 12:
                    sys.exit(f"{slug}: a label in the cue for {section} is too small ({size} px): {words!r}")
                if len(words) > 16:
                    sys.exit(f"{slug}: the cue for {section} has a sentence in it ({words!r}); the caption is the place for words")
            # every label must lie inside the drawing (estimated width: a sans-serif character is about 0.58 em)
            # (the box of a label with maths is known: mathlabel.py measured it)
            vb_h = float(re.search(r'viewBox="0 0 [0-9.]+ ([0-9.]+)"', drawing).group(1))
            for m in re.finditer(r'<g transform="translate\(0,([0-9.]+)\)">|<text ([^>]*)>(.*?)</text>', re.sub(r"<g data-box=.*?</g>", "", drawing)):
                if m.group(1) is not None or 'transform="rotate' in m.group(2):
                    continue                     # stacked parts and rotated labels are checked by eye
                a = m.group(2)
                x = float(re.search(r'\bx="(-?[0-9.]+)"', a).group(1)); y = float(re.search(r'\by="(-?[0-9.]+)"', a).group(1))
                size = float(re.search(r'font-size="([0-9.]+)"', a).group(1))
                wd = len(html.unescape(re.sub(r"<[^>]+>", "", m.group(3)))) * size * (0.62 if "monospace" in a else 0.58)
                anc = re.search(r'text-anchor="(\w+)"', a); anc = anc.group(1) if anc else "start"
                x0 = x - wd / 2 if anc == "middle" else x - wd if anc == "end" else x
                if "<g transform" not in drawing and (x0 < -2 or x0 + wd > 222 or y - size * 0.75 < -2 or y > vb_h + 3):
                    sys.exit(f"{slug}: a label in the cue for {section} runs off the drawing: {html.unescape(re.sub(r"<[^>]+>", "", m.group(3)))!r} at ({x:.0f}, {y:.0f})")
            for m in re.finditer(r'data-box="([^"]*)"', drawing):
                left, top, right, bottom = map(float, m.group(1).split())
                if "<g transform" not in drawing and (left < -0.5 or right > 220.5 or top < -0.5 or bottom > vb_h + 1):
                    sys.exit(f"{slug}: a label with maths in the cue for {section} runs off the drawing: {m.group(1)}")
            # and a drawing must not repeat a figure that stays in the text
            if re.search(r'<img src="img/', h2[hs:he]):
                stays = [m.group(1) for m in re.finditer(r'<img src="(img/[^"]+)"', h2[hs:he])
                         if f'<div class="cue-moved" data-section="{section}"><img src="{m.group(1)}"' not in h2[hs:he]]
                if stays:
                    sys.exit(f"{slug}: a drawn cue in {section}, beside its figure {stays[0]}, would show the idea twice")
            target = None
        if target is None:
            blocks = list(BLOCK.finditer(h2, hs, he))
            if anchor is not None:
                ends = [h2.find(f"</{b.group(1)}>", b.end()) for b in blocks]
                hits = [b for b, e in zip(blocks, ends) if anchor in plain(h2[b.end():e])]
                if len(hits) != 1:
                    sys.exit(f"{slug}: cue anchor {anchor!r} matches {len(hits)} paragraphs in {section}")
                target = hits[0]
            elif blocks:
                target = blocks[0]
            else:
                sys.exit(f"{slug}: section {section} has no paragraph for its cue")
        tag = target.group(0)
        if "data-cue=" in tag:
            sys.exit(f"{slug}: two cues for the same paragraph in {section}; give one an anchor")
        h2 = h2[:target.start()] + tag[:-1].rstrip("/") + f' data-cue="{k}">' + h2[target.end():]
        items.append((target.start(), f'<figure class="cue" data-anchor="{k}" data-section="{section}"{' data-moved="1"' if moved else ''}>{drawing}'
                      f'<figcaption>{html.escape(caption, quote=False)}</figcaption></figure>'))
    items = [f for _, f in sorted(items)]          # in page order, so cue.js stacks them top to bottom
    aside = '<aside class="cues" hidden>\n' + "\n".join(items) + "\n</aside>\n"
    k = h2.rindex("</article>")
    h2 = h2[:k].rstrip("\n") + "\n" + aside + h2[k:]
    if h2 != h:
        open(path, "w").write(h2)
    done += 1
print(f"margin: cues for {done} posts, {sum(len(v) for v in CUES.values())} cues")
