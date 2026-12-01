import sys
sys.path.insert(0, "../tools")
from svg import SVG

# pi = 2 + 1/3 (2 + 2/5 (2 + 3/7 (2 + ...))): the mixed-radix array starts as all 2s
N = 10
s = SVG(60 + N * 58 + 40, 120)
for i in range(N):
    x = 60 + i * 58
    s.rect(x, 30, 54, 34)
    s.text(x + 27, 52, 2)
    s.text(x + 27, 84, f"{i}/{2 * i + 1}" if i else "1", size=12, color="blue")
s.text(50, 52, "a", italic=True, anchor="end")
s.text(50, 84, "radix", italic=True, anchor="end", size=12)
s.text(60 + N * 58 + 6, 52, "…", anchor="start")
s.text(60, 110, "digit i is worth i/(2i+1) of the digit to its left; carries move right to left", anchor="start", size=12, color="gray")
s.save("img/radix.svg")
