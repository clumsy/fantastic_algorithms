"""Margin cues for every post: small drawings, each with a one-line caption, that cue.js shows in the right
margin level with the paragraph they belong to. Written into the pages by margin.py.

Each entry is (section id, drawing, caption) or (section id, drawing, caption, anchor). A drawing is an SVG
string from cuelib.py, or "move:img/<file>.svg" for one of the post's own small figures in that section,
which then moves into the margin when there is room for it and stays in the text when there is not. A drawn
cue is a picture to help the intuition, with no text in it (the caption carries the words), and must not
repeat a figure of the post: margin.py rejects text in a drawing, and a drawing in a section whose figure
stays in the text. Most posts have one cue, beside the Intuition paragraph (cues_i.py).
Without an anchor, a cue sits beside the first paragraph of its section, a moved figure beside the paragraph
that introduces it. The parts are split by the order of posts.py only to keep the files short.
"""
from cues_a import CUES as A
from cues_b import CUES as B
from cues_c import CUES as C
from cues_d import CUES as D
from cues_e import CUES as E
from cues_i import CUES as INTUITION

CUES = {}
for part in (A, B, C, D, E):
    for slug, cues in part.items():
        assert slug not in CUES, slug
        CUES[slug] = list(cues)
for slug, cues in INTUITION.items():           # the Intuition cue comes first: it is the highest on the page
    CUES[slug] = list(cues) + CUES.get(slug, [])
