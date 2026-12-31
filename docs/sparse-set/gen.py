"""board: the notes of ten children and the board after 7, 2 and 5 have come; grey is yesterday's. leave: after 7 has gone home."""
import sys
sys.path.insert(0, "../tools")
from svg import SVG, Plain

CW, CH, X0, YN, YB, BLUE = 46, 34, 74, 30, 134, "#5555ff"


class Set:
    def __init__(self): self.board, self.note, self.count = [None] * 11, [None] * 11, 0
    def comes(self, x): self.count += 1; self.board[self.count] = x; self.note[x] = self.count
    def goes(self, x): last = self.board[self.count]; self.board[self.note[x]] = last; self.note[last] = self.note[x]; self.count -= 1


def draw(st, name, ask=None, written=()):
    s = SVG(X0 + 10 * CW + 8, 216); here = set(st.board[1:st.count + 1]); X = lambda i: X0 + (i - 1) * CW
    for row, y, arr, word in (("n", YN, st.note, "notes"), ("b", YB, st.board, "board")):
        s.text(X0 - 12, y + 24, Plain(word), size=17, anchor="end", italic=True)
        for i in range(1, 11):
            on = i in here if row == "n" else i <= st.count; new = (row, i) in written; col = "blue" if new else "darkorange" if (row, i) == ("n", ask) else "black" if on else "#999999"
            s.rect(X(i), y, CW, CH, stroke=col if on or col == "darkorange" else "#bbbbbb", fill="#dde6ff" if new else "white" if on else "#f2f2f2", sw=2.4 if col in ("blue", "darkorange") else 1.4 if on else 1)
            if arr[i]: s.text(X(i) + CW / 2, y + 24, Plain(str(arr[i])), size=19, color=col)
            s.text(X(i) + CW / 2, y - 8 if row == "n" else y + CH + 19, Plain(str(i)), size=15, color="gray")
    for i in range(1, st.count + 1): x = st.board[i]; s.line(X(i) + CW / 2, YB - 2, X(x) + CW / 2, YN + CH + 3, color=BLUE, sw=1.8)
    if ask: s.line(X(ask) + CW / 2 - 4, YN + CH + 2, X(st.note[ask]) + CW / 2 + 9, YB - 4, color="darkorange", sw=2.4)
    x = X(st.count + 1); s.line(x, YB - 8, x, YB + CH + 28, color="black", dash=True, arrow=False, sw=2); s.text(x, YB + CH + 44, Plain(f"{st.count} lines count"), size=17)
    s.save(f"img/{name}.svg")


st = Set()
for x in (6, 4, 10, 1, 8, 9, 3): st.comes(x)      # yesterday
st.count = 0
for x in (7, 2, 5): st.comes(x)
assert (st.note[4], st.board[2], st.note[9]) == (2, 2, 6)
draw(st, "board", ask=4)
st.goes(7)
assert st.board[1] == 5 and st.note[5] == 1
draw(st, "leave", written=(("b", 1), ("n", 5)))
