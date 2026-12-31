"""Lattice points under the line y = (5x + 3) / 8 for 0 <= x < 11: counted column by column
they are the floor sum; the same points counted row by row are a floor sum with the slope
inverted, 8/5, which is one step of Euclid's algorithm."""
import sys
sys.path.insert(0, "../tools")
from svg import SVG, Plain

n, m, a, b = 11, 8, 5, 3
U, X0, Y0 = 30, 40, 220
s = SVG(420, 254)
ymax = (a * (n - 1) + b) // m
for x in range(n + 1):
    s.line(X0 + x * U, Y0, X0 + x * U, Y0 - (ymax + 0.6) * U, color="#eeeeee", arrow=False)
for y in range(ymax + 1):
    s.line(X0, Y0 - y * U, X0 + n * U, Y0 - y * U, color="#eeeeee", arrow=False)
s.line(X0, Y0 - b / m * U, X0 + n * U, Y0 - (a * n + b) / m * U, color="blue", arrow=False, sw=2)
total = 0
for x in range(n):
    h = (a * x + b) // m
    total += h
    for y in range(1, h + 1):
        s.circle(X0 + x * U, Y0 - y * U, 4, stroke="black", fill="black")
    s.text(X0 + x * U, Y0 + 24, h, size=16, color="red")
for y in range(1, ymax + 1):
    cnt = sum(1 for x in range(n) if (a * x + b) // m >= y)
    s.text(X0 + n * U + 14, Y0 - y * U + 4, cnt, size=16, color="green", anchor="start")
s.text(X0 + 5 * U, Y0 - (a * 5 + b) / m * U - 20, Plain("(5x + 3) / 8"), size=17, color="blue", anchor="end", italic=True)
s.save("img/floor.svg")
print(total)
