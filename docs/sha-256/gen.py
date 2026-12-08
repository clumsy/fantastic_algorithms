"""SHA-256 padding of the message "abc" into one 64-byte block, as 4 rows of 16 bytes: the three message bytes
(blue), the 0x80 byte that holds the single 1 bit (red), zeros, and the message length in bits, 24 = 0x18, in the
last 8 bytes, big-endian (green). The block is then read as 16 big-endian 32-bit words."""
import sys
sys.path.insert(0, "../tools")
import svg
from svg import SVG

svg.COLORS["green"] = "#2a8a2a"
msg = b"abc"
block = bytearray(64); block[:3] = msg; block[3] = 0x80; block[56:] = (len(msg) * 8).to_bytes(8, "big")
s = SVG(560, 200)
C = 32
for i, b in enumerate(block):
    r, c = divmod(i, 16)
    x, y = 20 + c * C, 20 + r * 36
    col = "blue" if i < 3 else "red" if i == 3 else "green" if i >= 56 else "#bbbbbb"
    s.rect(x, y, C - 2, 28, stroke=col, fill="none", sw=1.4 if col != "#bbbbbb" else 0.8)
    s.text(x + C / 2 - 1, y + 19, f"{b:02x}", size=12, color=col if col != "#bbbbbb" else "gray")
    if c % 4 == 0: s.line(x - 1, y - 3, x - 1, y + 31, color="#dddddd", arrow=False)
s.text(20, 180, "blue: the message \"abc\"; red: 0x80, the appended 1 bit; gray: zeros;", size=11, color="gray", anchor="start")
s.text(20, 196, "green: the length, 24 bits = 0x18, in 64 bits; each group of 4 bytes is one word", size=11, color="gray", anchor="start")
s.save("img/padding.svg")
