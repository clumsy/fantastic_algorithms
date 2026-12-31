"""boards: the solved board, with no wrong pair and the gap in row 1 (sum 1, odd), and the puzzle with the prize, with 14 and
15 swapped (sum 2, even)."""
import sys
sys.path.insert(0, "../tools")
from svg import SVG, Plain

goal = list(range(1, 16)) + [0]
prize = goal[:]; prize[13], prize[14] = prize[14], prize[13]


def wrong(t):
    u = [x for x in t if x]
    return sum(1 for i in range(len(u)) for j in range(i + 1, len(u)) if u[i] > u[j])


s = SVG(480, 246)
S = 44
for k, t in enumerate((goal, prize)):
    x0, y0 = 20 + k * 260, 10
    s.rect(x0 - 3, y0 - 3, 4 * S + 6, 4 * S + 6, stroke="black", sw=2)
    for i, v in enumerate(t):
        r, c = divmod(i, 4)
        if v:
            hot = k == 1 and v in (14, 15)
            s.rect(x0 + c * S + 2, y0 + r * S + 2, S - 4, S - 4, stroke="red" if hot else "black", fill="#ffe5e5" if hot else "#eeeeee", sw=2 if hot else 1)
            s.text(x0 + c * S + S / 2, y0 + r * S + S / 2 + 6, v, size=18, color="red" if hot else "black")
    i = wrong(t)
    s.text(x0 + 2 * S, y0 + 4 * S + 26, f"wrong pairs: {i}, row: 1", size=17, color="gray")
    s.text(x0 + 2 * S, y0 + 4 * S + 48, Plain(f"the sum {i + 1} is {'odd' if (i + 1) % 2 else 'even'}"), size=17, color="blue" if (i + 1) % 2 else "red")
s.save("img/boards.svg")
