"""Margin cues for every post: small drawings, each with a one-line caption, that cue.js shows in the right
margin level with the paragraph they belong to. Written into the pages by margin.py.

Each entry is (section id, drawing, caption) or (section id, drawing, caption, anchor). A drawing is an SVG
string, or "move:img/<file>.svg" for one of the post's own small figures in that section, which then moves into
the margin when there is room for it and stays in the text when there is not. A drawn cue carries the post's own
example: its values, indices and highlighted steps, as short labels (richlib.py); the caption names what the
picture shows and may use $...$ maths. margin.py rejects labels that are small, long or outside the drawing, and
a drawing in a section whose figure stays in the text. Without an anchor, a cue sits beside the first paragraph
of its section, a moved figure beside the paragraph that introduces it.

The cues live in cues_rich.py and cues_r1.py, cues_r2.py, ..., split by the order of posts.py only to keep the
files short; every post appears in exactly one of them. cues_x1.py, cues_x2.py, ... add more cues to posts already
listed, for sections the first files left without a picture.
"""
import glob
import importlib
import os

CUES = {}
for _f in ["cues_rich"] + sorted((os.path.basename(f)[:-3] for f in glob.glob(os.path.join(os.path.dirname(os.path.abspath(__file__)), "cues_r[0-9]*.py"))),
                                 key=lambda m: int(m[6:])):
    for _slug, _cues in importlib.import_module(_f).CUES.items():
        assert _slug not in CUES, _slug
        CUES[_slug] = list(_cues)
for _f in sorted((os.path.basename(f)[:-3] for f in glob.glob(os.path.join(os.path.dirname(os.path.abspath(__file__)), "cues_x[0-9]*.py"))),
                 key=lambda m: int(m[6:])):
    for _slug, _cues in importlib.import_module(_f).CUES.items():
        assert _slug in CUES, _slug
        CUES[_slug] = CUES[_slug] + list(_cues)
