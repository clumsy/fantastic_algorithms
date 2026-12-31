"""The four phases of one Monte Carlo tree search iteration on a small tree, each position labelled won/games:
go down by the bonus rule (blue path), add one new child (green), play a random game from it to the
end (dashed), and go back up along the path (red): every node on it gets a visit, and the nodes
whose move was made by the winner (depths 1 and 3 here) also get a win."""
import sys
sys.path.insert(0, "../tools")
import svg
from svg import SVG, Plain

svg.COLORS["green"] = "#2a8a2a"
s = SVG(640, 300)
# the tree: node -> (x offset, depth, label before, label after going back up)
T = {"r": (0, 0, "11/21", "11/22"), "a": (-46, 1, "7/10", "8/11"), "b": (2, 1, "3/8", "3/8"), "c": (50, 1, "0/3", "0/3"),
     "a1": (-62, 2, "2/4", "2/5"), "a2": (-14, 2, "1/6", "1/6")}
E = [("r", "a"), ("r", "b"), ("r", "c"), ("a", "a1"), ("a", "a2")]
path = ["r", "a", "a1"]
def box(x, y, t, col, fill="white"):
    s.rect(x - 22, y - 12, 44, 24, stroke=col, fill=fill, sw=2 if col != "#999999" else 1); s.text(x, y + 5, Plain(t), size=15, color=col if col != "#999999" else "black")
for k, name in enumerate(("go down", "add one", "play on", "go back up")):
    x0 = 86 + k * 158
    P = {v: (x0 + dx, 20 + d * 62) for v, (dx, d, _, _) in T.items()}; P["new"] = (x0 - 62, 206)
    for u, v in E:
        on = u in path and v in path and k in (0, 3)
        s.line(*P[u], *P[v], color=("blue" if k == 0 else "red") if on else "#999999", arrow=False, sw=2.6 if on else 1)
    if k >= 1: s.line(*P["a1"], *P["new"], color="red" if k == 3 else "green", arrow=False, sw=2.6)
    if k == 2: s.path(f"M{P['new'][0]},{P['new'][1] + 12} q12,9 -2,18 q-12,8 4,16", color="green", dash=True, arrow=False, sw=2); s.text(P["new"][0] + 14, P["new"][1] + 44, "won", size=15, color="green", anchor="start")
    for v, (dx, d, before, after) in T.items():
        on = v in path and k in (0, 3); box(*P[v], after if k == 3 and v in path else before, ("blue" if k == 0 else "red") if on else "#999999")
    if k >= 1: box(*P["new"], "1/1" if k == 3 else "0/0", "red" if k == 3 else "green")
    s.text(x0 - 8, 288, f"{k + 1}. {name}", size=17, color="gray")
s.save("img/phases.svg")
