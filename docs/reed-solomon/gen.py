"""block: "Reed-Solomon" (12 bytes) with 10 check bytes, as 22 byte boxes in hex; five bytes are corrupted in
transit (red). The 10 syndromes of the received block, the error locator of degree 5 that Berlekamp-Massey finds,
and the positions of its roots are computed by the post's code (rs_example.json, regenerated with node) and drawn
here; the corrected block equals the codeword."""
import sys, json, os
sys.path.insert(0, "../tools")
from svg import Plain, SVG

d = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "rs_example.json")))
cw, bad, syn, lam, errs = d["cw"], d["bad"], d["s"], d["lam"], d["errors"]
assert errs == [0, 5, 11, 18, 21] and len(lam) == 6
C, X0 = 28, 12
s = SVG(640, 262)
def row(y, data, label, hot=lambda i: None):
    s.text(X0, y - 9, label, size=17, color="gray", anchor="start")
    for i, v in enumerate(data):
        col = hot(i)
        s.rect(X0 + i * C, y, C - 3, 30, stroke=col or ("blue" if i >= 12 else "#999999"), fill={"red": "#ffdede", "#2a8a2a": "#dff2dd"}.get(col, "#dde6ff" if i >= 12 else "none"), sw=2.2 if col else 1)
        s.text(X0 + i * C + (C - 3) / 2, y + 20, Plain(f"{v:02x}"), size=14, color=col or "black")
row(30, cw, "sent: Reed-Solomon in 12 bytes, and 10 extra ones")
row(116, bad, "5 bytes are damaged", lambda i: "red" if bad[i] != cw[i] else None)
row(202, cw, "found and put right: " + ", ".join(map(str, errs)), lambda i: "#2a8a2a" if i in errs else None)
s.save("img/block.svg")
