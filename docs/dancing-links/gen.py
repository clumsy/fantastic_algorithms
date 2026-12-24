import sys
sys.path.insert(0, "../tools")
from svg import Plain, SVG

COLS = "ABCDEFG"
ROWS = [("C", "E", "F"), ("A", "D", "G"), ("B", "C", "F"), ("A", "D"), ("B", "G"), ("D", "E", "G")]
SOL = {0, 3, 4}
CW = 36
X0, Y0 = 80, 40
s = SVG(X0 + len(COLS) * CW + 30, Y0 + len(ROWS) * CW + 20)
for c, name in enumerate(COLS):
    s.text(X0 + c * CW + CW / 2, Y0 - 12, name, italic=True)
for r, row in enumerate(ROWS):
    on = r in SOL
    s.text(X0 - 12, Y0 + r * CW + CW / 2 + 5, f"row {r + 1}", anchor="end", size=13, color="red" if on else "black")
    for c, name in enumerate(COLS):
        has = name in row
        col = "red" if on and has else "black"
        s.rect(X0 + c * CW, Y0 + r * CW, CW, CW, stroke=col, sw=2 if col == "red" else 1, fill="white" if has else "#f2f2f2")
        s.text(X0 + c * CW + CW / 2, Y0 + r * CW + CW / 2 + 5, "1" if has else "", color=col)
s.save("img/matrix.svg")

# the dance: remove x from a doubly linked list, x keeps its pointers
s = SVG(560, 230)
def box(x, y, label, col="black", dash=False):
    s.rect(x, y, 70, 36, stroke=col, dash=dash, sw=2 if col != "black" else 1)
    s.text(x + 35, y + 23, label, color=col)
for panel, (title, removed) in enumerate([("before", False), ("after remove(x)", True)]):
    y = 40 + panel * 100
    s.text(10, y + 23, title, anchor="start", italic=True, size=13)
    box(150, y, "L"); box(290, y + (20 if removed else 0), "x", "blue" if removed else "black", dash=removed); box(430, y, "R")
    if not removed:
        s.line(220, y + 12, 288, y + 12); s.line(290, y + 26, 222, y + 26)
        s.line(360, y + 12, 428, y + 12); s.line(430, y + 26, 362, y + 26)
    else:
        s.path(f"M220,{y + 8} C300,{y - 22} 360,{y - 22} 428,{y + 8}", color="red")
        s.path(f"M430,{y + 30} C360,{y + 6} 300,{y + 6} 222,{y + 30}", color="red")
        s.line(325, y + 20, 222, y + 18, color="blue", dash=True)
        s.line(325, y + 54, 428, y + 22, color="blue", dash=True)
s.text(150, 222, Plain("x.left.right = x.right;  x.right.left = x.left   (x still points at L and R)"), anchor="start", size=12, color="blue")
s.save("img/dance.svg")
