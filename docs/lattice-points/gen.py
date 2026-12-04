"""Lattice points under the line y = (5x + 3) / 8 for 0 <= x < 11: counted column by column
they are the floor sum; the same points counted row by row are a floor sum with the slope
inverted, 8/5, which is one step of Euclid's algorithm."""
import sys
sys.path.insert(0, "../tools")
from svg import SVG

n, m, a, b = 11, 8, 5, 3
U, X0, Y0 = 30, 40, 220
s = SVG(480, 270)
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
    s.text(X0 + x * U, Y0 + 16, h, size=11, color="red")
s.text(X0 - 12, Y0 + 16, "col:", size=10, color="red", anchor="end")
for y in range(1, ymax + 1):
    cnt = sum(1 for x in range(n) if (a * x + b) // m >= y)
    s.text(X0 + n * U + 14, Y0 - y * U + 4, cnt, size=11, color="green", anchor="start")
s.text(X0 + n * U + 14, Y0 + 16, "row", size=10, color="green", anchor="start")
s.text(X0 + n * U - 30, Y0 - (a * n + b) / m * U - 8, "y = (5x + 3) / 8", size=11, color="blue", anchor="end", italic=True)
s.text(14, 252, f"columns (red) add up to {total}: the floor sum; rows (green) count the same {total} points, and each row's", size=11, color="gray", anchor="start")
s.text(14, 268, "count is itself a floor sum with slope 8/5 - swapping the axes is a step of Euclid's algorithm", size=11, color="gray", anchor="start")
s.save("img/floor.svg")
print(total)
