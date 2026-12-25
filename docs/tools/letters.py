"""Write letters.json: the outlines, widths and kerning of the letters in the figures and margin cues.

mathlabel.py draws the words of a label from it, so they look the same on every system, whatever fonts it has. Run this
only to add a character (CHARS) or a face (FACES):
  python3 -m venv /tmp/letters && /tmp/letters/bin/pip install fonttools uharfbuzz
  /tmp/letters/bin/python docs/tools/letters.py
It downloads the fonts to /tmp/letters. All are free: TeX Gyre Termes (GUST Font License), the look of Times; Inter (SIL
Open Font License 1.1); DejaVu Sans and Sans Mono (Bitstream Vera license), the look of Menlo.
"""
import json
import os
import re
import urllib.request

import uharfbuzz as hb
from fontTools.pens.basePen import BasePen
from fontTools.pens.transformPen import TransformPen
from fontTools.ttLib import TTFont

TMP = "/tmp/letters"
CTAN = "https://mirrors.ctan.org/fonts/"
FACES = {"times": CTAN + "tex-gyre/opentype/texgyretermes-regular.otf", "times-italic": CTAN + "tex-gyre/opentype/texgyretermes-italic.otf",
         "times-bold": CTAN + "tex-gyre/opentype/texgyretermes-bold.otf", "sans": "https://fonts.googleapis.com/css2?family=Inter",
         "mono": CTAN + "dejavu/truetype/DejaVuSansMono.ttf"}
SPARE = CTAN + "dejavu/truetype/DejaVuSans.ttf"          # for the signs a face lacks
ASCII = [chr(c) for c in range(32, 127)]
CHARS = ASCII + list("£°·¼½×÷–—‘’“”…€⅓⅔⅛↑→↓↔↘∅−≟≤≥≠≪␣●★✓✗âäöüéèáíóãñçß")


def fetch(url):
    path = os.path.join(TMP, re.sub(r"\W+", "-", url.split("/")[-1]) + ".font")
    if not os.path.exists(path):
        get = lambda u: urllib.request.urlopen(urllib.request.Request(u, headers={"User-Agent": "Mozilla/4.0"}), timeout=60).read()
        data = get(url)
        if "googleapis" in url:                          # a style sheet that names the font
            data = get(re.search(r"url\((https://[^)]*\.ttf)\)", data.decode()).group(1))
        open(path, "wb").write(data)
    return path


class Outline(BasePen):
    """writes one command per piece, each with all its points, as mathlabel.py reads them"""
    def __init__(self, glyphs):
        super().__init__(glyphs)
        self.d = []

    def add(self, command, *points):
        self.d.append(command + " ".join(str(round(v)) for p in points for v in p))

    def _moveTo(self, p): self.add("M", p)
    def _lineTo(self, p): self.add("L", p)
    def _curveToOne(self, a, b, p): self.add("C", a, b, p)
    def _qCurveToOne(self, a, p): self.add("Q", a, p)
    def _closePath(self): self.add("Z")


def glyph(font, ch):
    """[width, outline] of a character in thousandths of an em, y upwards, or None"""
    name = font.getBestCmap().get(ord(ch))
    if name is None:
        return None
    k, glyphs = 1000 / font["head"].unitsPerEm, font.getGlyphSet()
    pen = Outline(glyphs)
    glyphs[name].draw(TransformPen(pen, (k, 0, 0, k, 0, 0)))
    return [round(font["hmtx"][name][0] * k), "".join(pen.d)]


def kerning(path):
    """{pair of letters: change of their distance}, where it is worth it"""
    face = hb.Face(hb.Blob.from_file_path(path))
    font = hb.Font(face)

    def widths(t):
        b = hb.Buffer()
        b.add_str(t); b.guess_segment_properties()
        hb.shape(font, b, {"liga": False, "clig": False, "calt": False})
        return [p.x_advance for p in b.glyph_positions]
    alone = {c: widths(c)[0] for c in ASCII}
    pairs = {a + b: round((widths(a + b)[0] - alone[a]) * 1000 / face.upem) for a in ASCII for b in ASCII}
    return {p: v for p, v in pairs.items() if abs(v) > 4}


os.makedirs(TMP, exist_ok=True)
spare, faces = TTFont(fetch(SPARE)), []
short = lambda v: json.dumps(v, ensure_ascii=False, separators=(",", ":"))
for name, url in FACES.items():
    font = TTFont(fetch(url))
    glyphs = {c: glyph(font, c) or glyph(spare, c) for c in CHARS}
    lost = [c for c, g in glyphs.items() if g is None]
    if lost:
        raise SystemExit(f"{name} has no {' '.join(lost)}")
    kern = {} if name == "mono" else kerning(fetch(url))
    faces.append(f'{short(name)}: {{"kern": {short(kern)},\n"glyphs": {{\n' + ",\n".join(f"{short(c)}: {short(g)}" for c, g in glyphs.items()) + "}}")
with open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "letters.json"), "w") as f:
    f.write("{\n" + ",\n".join(faces) + "\n}\n")
print(f"letters.json: {len(CHARS)} characters in {len(FACES)} faces")
