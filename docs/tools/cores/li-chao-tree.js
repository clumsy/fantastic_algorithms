// BEGIN core
// A Li Chao tree: a set of lines (or segments) over integer x in [lo, hi], answering
// "the lowest value at x" in O(log U). It is a segment tree over x in which every node
// keeps one line, the one that wins at its midpoint among the lines that stopped there.
// Two lines cross at most once, so the line that loses at the midpoint can only win on
// one side, and only that child has to see it.
function lineAt(l, x) { return l[0] * x + l[1]; }

class LiChaoTree {
    constructor(lo, hi) { this.lo = lo; this.hi = hi; this.line = [null]; this.kids = [[0, 0]]; }
    child(v, side) {
        if (!this.kids[v][side]) { this.line.push(null); this.kids.push([0, 0]); this.kids[v][side] = this.line.length - 1; }
        return this.kids[v][side];
    }
    // insert y = m x + c on [l, r] (default: everywhere); onVisit({ v, lo, hi, kept, pushed, side })
    add(m, c, l = this.lo, r = this.hi, onVisit = null) { this.insert(0, this.lo, this.hi, [m, c], Math.max(l, this.lo), Math.min(r, this.hi), onVisit); }
    insert(v, lo, hi, ln, l, r, onVisit) {
        if (r < lo || hi < l) return;
        const mid = Math.floor((lo + hi) / 2);
        if (l > lo || r < hi) {                    // a segment covers part of this range: pass it to the children
            if (l <= mid) this.insert(this.child(v, 0), lo, mid, ln, l, r, onVisit);
            if (r > mid) this.insert(this.child(v, 1), mid + 1, hi, ln, l, r, onVisit);
            return;
        }
        const cur = this.line[v];
        if (cur === null) { this.line[v] = ln; if (onVisit) onVisit({ v, lo, hi, kept: ln, pushed: null, side: -1, empty: true }); return; }
        let win = cur, lose = ln;
        if (lineAt(ln, mid) < lineAt(cur, mid)) { win = ln; lose = cur; }
        this.line[v] = win;
        // the loser can still win at one end of the range, and then only on that side of mid
        const side = lo === hi ? -1 : lineAt(lose, lo) < lineAt(win, lo) ? 0 : lineAt(lose, hi) < lineAt(win, hi) ? 1 : -1;
        if (onVisit) onVisit({ v, lo, hi, kept: win, pushed: side < 0 ? null : lose, side });
        if (side === 0) this.insert(this.child(v, 0), lo, mid, lose, lo, mid, onVisit);
        else if (side === 1) this.insert(this.child(v, 1), mid + 1, hi, lose, mid + 1, hi, onVisit);
    }
    query(x, onVisit = null) {                    // the lowest of the lines on the path from the root to x
        let v = 0, lo = this.lo, hi = this.hi, best = Infinity;
        for (;;) {
            const l = this.line[v];
            if (l) best = Math.min(best, lineAt(l, x));
            if (onVisit) onVisit({ v, lo, hi, line: l, best });
            if (lo === hi) return best;
            const mid = Math.floor((lo + hi) / 2), side = x <= mid ? 0 : 1;
            if (!this.kids[v][side]) return best;
            v = this.kids[v][side];
            if (side === 0) hi = mid; else lo = mid + 1;
        }
    }
}
// END core
