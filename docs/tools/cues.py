"""Margin cues for every post: for some of its sections, a small drawing and a one-line caption that cue.js
shows in the right margin while that section is being read. Written into the pages by margin.py.

Each entry is (section id, drawing, caption). A drawing is an SVG string from cuelib.py, or
"move:img/<file>.svg" for one of the post's own small figures in that section, which then moves into the
margin when there is room for it and stays in the text when there is not. Sections without a cue keep the
previous cue on screen. The parts are split by the order of posts.py only to keep the files short.
"""
from cues_a import CUES as A
from cues_b import CUES as B
from cues_c import CUES as C
from cues_d import CUES as D
from cues_e import CUES as E

CUES = {}
for part in (A, B, C, D, E):
    for slug, cues in part.items():
        assert slug not in CUES, slug
        CUES[slug] = cues
