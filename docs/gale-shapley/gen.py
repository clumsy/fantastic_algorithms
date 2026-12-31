"""rounds: three doctors ask three hospitals in turn. The lines are numbered in the order of the questions; those that count in
the end are thick and blue, the others dashed."""
import sys
sys.path.insert(0, "../tools")
from svg import SVG, Plain

D = {"Ann": ["Lake", "City", "Hill"], "Bob": ["City", "Lake", "Hill"], "Cleo": ["City", "Hill", "Lake"]}
H = {"City": ["Ann", "Cleo", "Bob"], "Lake": ["Bob", "Ann", "Cleo"], "Hill": ["Ann", "Bob", "Cleo"]}
nxt, has, free, asked = dict.fromkeys(D, 0), {}, list(D), []
while free:
    d = free.pop(0); h = D[d][nxt[d]]; nxt[d] += 1; asked.append((d, h)); e = has.get(h)
    if e is None or H[h].index(d) < H[h].index(e):
        has[h] = d
        if e: free.append(e)
    else: free.append(d)
assert has == {"City": "Ann", "Lake": "Bob", "Hill": "Cleo"} and len(asked) == 6
s = SVG(560, 268)
y = {"Ann": 36, "Bob": 134, "Cleo": 232, "Lake": 36, "City": 134, "Hill": 232}
for k, (d, h) in enumerate(asked, 1):
    on = has[h] == d
    x1, y1, x2, y2 = 100, y[d], 440, y[h]
    s.line(x1, y1, x2, y2, color="blue" if on else "gray", arrow=False, sw=3.4 if on else 1.6, dash=not on)
    t = {1: 0.3, 2: 0.16, 3: 0.2, 4: 0.36, 5: 0.17, 6: 0.3}[k]
    s.circle(x1 + t * (x2 - x1), y1 + t * (y2 - y1), 12, stroke="white", fill="white")
    s.text(x1 + t * (x2 - x1), y1 + t * (y2 - y1) + 6, Plain(str(k)), size=18, color="blue" if on else "gray")
for who in D: s.rect(30, y[who] - 21, 76, 42, stroke="black", fill="white"); s.text(68, y[who] + 7, Plain(who), size=20)
for h in H: s.rect(440, y[h] - 21, 76, 42, stroke="black", fill="white"); s.text(478, y[h] + 7, Plain(h), size=20)
s.save("img/rounds.svg")
