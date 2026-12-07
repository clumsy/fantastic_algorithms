"""The four phases of one Monte Carlo tree search iteration on a small tree, each node labelled wins/visits:
select down by the UCB rule (blue path), expand one new child (green), simulate a random game from it to the
end (dashed), and back up the result along the path (red): every node on it gets a visit, and the nodes
whose move was made by the winner (depths 1 and 3 here) also get a win."""
import sys
sys.path.insert(0, "../tools")
import svg
from svg import SVG

svg.COLORS["green"] = "#2a8a2a"
s = SVG(560, 262)
# the tree: node -> (x offset, depth, label before, label after backup)
T = {"r": (0, 0, "11/21", "11/22"), "a": (-36, 1, "7/10", "8/11"), "b": (0, 1, "3/8", "3/8"), "c": (36, 1, "0/3", "0/3"),
     "a1": (-54, 2, "2/4", "2/5"), "a2": (-18, 2, "1/6", "1/6")}
E = [("r", "a"), ("r", "b"), ("r", "c"), ("a", "a1"), ("a", "a2")]
path = ["r", "a", "a1"]
for k, name in enumerate(("select", "expand", "simulate", "back up")):
    x0 = 70 + k * 140
    P = {v: (x0 + dx, 40 + d * 50) for v, (dx, d, _, _) in T.items()}
    P["new"] = (x0 - 54, 190)                    # depth 3
    for u, v in E:
        on = u in path and v in path and k in (0, 3)
        s.line(*P[u], *P[v], color=("blue" if k == 0 else "red") if on else "#999999", arrow=False, sw=2 if on else 1)
    if k >= 1:
        s.line(*P["a1"], *P["new"], color="red" if k == 3 else "green", arrow=False, sw=2)
        s.circle(*P["new"], 5, stroke="green", fill="green")
        s.text(P["new"][0] + 18, P["new"][1] + 4, "1/1" if k == 3 else "0/0", size=10, color="red" if k == 3 else "gray")
    if k == 2:
        s.path(f"M{P['new'][0]},{P['new'][1] + 6} q8,10 -2,18 q-10,8 2,17", color="gray", dash=True, arrow=False)
        s.text(P["new"][0] + 24, P["new"][1] + 36, "a win for the", size=10, color="gray", anchor="start")
        s.text(P["new"][0] + 24, P["new"][1] + 48, "player at the root", size=10, color="gray", anchor="start")
    for v, (dx, d, before, after) in T.items():
        x, y = P[v]
        s.circle(x, y, 5, stroke="black", fill="white")
        lab = after if k == 3 and v in path else before
        s.text(x, y - 9, lab, size=10, color="red" if k == 3 and v in path else "gray")
    s.text(x0, 256, name, size=13)
s.save("img/phases.svg")
