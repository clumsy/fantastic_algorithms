import sys
sys.path.insert(0, "../tools")
from svg import SVG

# fingerprints as (quotient, remainder) for 8 slots, inserted in this order
FPS = [(1, 5), (1, 2), (3, 7), (1, 6), (3, 1), (4, 4), (6, 3)]
M = 8


def layout(pairs):
    slots = [None] * (M + 4)
    occ = [0] * (M + 4)
    pos, prev = 0, -1
    for q, r in sorted(pairs):
        pos = max(pos, q)
        occ[q] = 1
        slots[pos] = (q, r, int(q == prev), int(pos != q))
        prev = q; pos += 1
    return slots, occ


slots, occ = layout(FPS)
CW = 62
X0, Y0 = 110, 40
s = SVG(X0 + (M + 1) * CW + 20, 230)
colors = {1: "red", 3: "blue", 4: "black", 6: "black"}
for i in range(M + 1):
    x = X0 + i * CW
    sl = slots[i]
    col = colors.get(sl[0], "black") if sl else "black"
    s.text(x + CW / 2, Y0 - 10, i, size=11, color="gray")
    s.rect(x, Y0, CW, 34, stroke=col, sw=2 if sl and col != "black" else 1, fill="white" if sl else "#f2f2f2")
    s.text(x + CW / 2, Y0 + 22, f"r={sl[1]}" if sl else "", size=13, color=col)
    for k, (name, val) in enumerate([("occupied", occ[i]), ("continuation", sl[2] if sl else 0), ("shifted", sl[3] if sl else 0)]):
        s.text(x + CW / 2, Y0 + 60 + k * 22, val, size=13, color="black" if val else "gray")
        if i == 0:
            s.text(X0 - 10, Y0 + 60 + k * 22, name, anchor="end", size=12, italic=True)
    if sl:
        s.text(x + CW / 2, Y0 + 140, f"home {sl[0]}", size=11, color=col)
s.text(X0 - 10, Y0 + 22, "remainder", anchor="end", size=12, italic=True)
s.text(X0, Y0 + 175, "run of home 1 (red) fills 1-3; run of home 3 (blue) is shifted to 4-5; 4 and 6 follow; one cluster spans slots 1-7", anchor="start", size=12)
s.save("img/slots.svg")
print([(i, sl) for i, sl in enumerate(slots) if sl])
