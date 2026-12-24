"""block: "Reed-Solomon" (12 bytes) with 10 check bytes, as 22 byte boxes in hex; five bytes are corrupted in
transit (red). The 10 syndromes of the received block, the error locator of degree 5 that Berlekamp-Massey finds,
and the positions of its roots are computed by the post's code (rs_example.json, regenerated with node) and drawn
here; the corrected block equals the codeword."""
import sys, json, os
sys.path.insert(0, "../tools")
from svg import Plain, SVG, Tex

d = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "rs_example.json")))
cw, bad, syn, lam, errs = d["cw"], d["bad"], d["s"], d["lam"], d["errors"]
assert errs == [0, 5, 11, 18, 21] and len(lam) == 6
C, X0 = 27, 30
s = SVG(660, 300)
def row(y, data, label, hot=lambda i: None):
    s.text(X0, y - 8, label, size=12, color="gray", anchor="start")
    for i, v in enumerate(data):
        col = hot(i)
        s.rect(X0 + i * C, y, C - 3, 26, stroke=col or ("blue" if i >= 12 else "#999999"), fill={"red": "#ffdede"}.get(col, "#dde6ff" if i >= 12 else "none"), sw=2 if col else 1)
        s.text(X0 + i * C + (C - 3) / 2, y + 17, Plain(f"{v:02x}"), size=10, color=col or "black")
row(30, cw, "sent: 12 message bytes \u201cReed-Solomon\u201d, then 10 check bytes (blue)")
s.text(X0 + 12 * C / 2 - 1, 75, "".join(chr(c) for c in cw[:12]), size=11, color="gray")
row(110, bad, "received: 5 bytes changed", lambda i: "red" if bad[i] != cw[i] else None)
s.text(X0, 168, Tex(r"syndromes (the received block evaluated at $\alpha^0, \dots, \alpha^9$): " + " ".join(f"{v:02x}" for v in syn)), size=12, anchor="start")
s.text(X0, 190, f"Berlekamp-Massey: an error locator of degree {len(lam) - 1}, so {len(lam) - 1} errors", size=12, anchor="start")
s.text(X0, 212, "its roots (Chien search) give the positions " + ", ".join(map(str, errs)) + "; Forney's formula gives the values", size=12, color="red", anchor="start")
row(250, cw, "corrected: equal to what was sent", lambda i: "#2a8a2a" if i in errs else None)
s.save("img/block.svg")
