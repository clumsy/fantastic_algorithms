"""slots: rANS with M = 16 slots shared by three symbols in proportion to their probabilities: a 9/16, b 5/16, c 2/16.
The state x = 1000 (bits: about 10) encodes one more 'c' as 16 (x div 2) + 14 + x mod 2 = 8014, about 3 more bits,
log2(16/2); encoding 'a' would add only log2(16/9), less than a bit. Decoding reads x mod 16 to find the slot, and so the
symbol, then inverts the step."""
import sys, math
sys.path.insert(0, "../tools")
from svg import SVG

f = {"a": 9, "b": 5, "c": 2}; cum = {"a": 0, "b": 9, "c": 14}
cols = {"a": ("#2962ff", "#e8eeff"), "b": ("#e67e22", "#fff1e0"), "c": ("#2e7d32", "#e6f4e6")}
s = SVG(640, 230)
x0, w = 40, 34
k = 0
for sym in "abc":
    for t in range(f[sym]):
        c, fill = cols[sym]
        s.rect(x0 + k * w, 30, w, 40, stroke=c, fill=fill, sw=1.2); s.text(x0 + k * w + w / 2, 56, sym, size=16, color=c)
        s.text(x0 + k * w + w / 2, 88, str(k), size=12, color="gray"); k += 1
s.text(x0 + 8 * w, 20, "the 16 slots: x mod 16 says which symbol is on top of the state", size=14, color="gray")
for sym, x in (("c", 1000), ("a", 1000)):
    nx = (x // f[sym]) * 16 + x % f[sym] + cum[sym]
    y = 130 if sym == "c" else 185
    c = cols[sym][0]
    s.text(40, y, f"encode {sym}:  x = {x}  →  16 · ⌊{x}/{f[sym]}⌋ + {x} mod {f[sym]} + {cum[sym]} = {nx}", size=15, color=c, anchor="start")
    s.text(40, y + 22, f"adds log₂({nx}/{x}) = {math.log2(nx / x):.2f} bits, about log₂(16/{f[sym]}) = {math.log2(16 / f[sym]):.2f};  {nx} mod 16 = {nx % 16}, a slot of {sym}", size=14, color="gray", anchor="start")
s.save("img/slots.svg")
