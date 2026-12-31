'use strict';
module.exports = (C, { R }) => {
    const ok = (cond, msg) => { if (!cond) throw new Error(msg); };
    const allOnes = (g, t, l, b, r) => { for (let i = t; i < b; i++) for (let j = l; j < r; j++) if (!g[i][j]) return false; return true; };
    for (let t = 0; t < 1500; t++) {
        const rows = R(8), cols = 1 + R(8), p = [0.5, 0.7, 0.9][R(3)];
        const g = Array.from({ length: rows }, () => Array.from({ length: cols }, () => +(Math.random() < p)));
        let count = 0, area = 0, side = 0;
        for (let a = 0; a < rows; a++) for (let b = a + 1; b <= rows; b++) for (let l = 0; l < cols; l++) for (let r = l + 1; r <= cols; r++)
            if (allOnes(g, a, l, b, r)) { count++; area = Math.max(area, (b - a) * (r - l)); if (b - a === r - l) side = Math.max(side, b - a); }
        ok(C.countOnesRectangles(g) === count, 'count ' + JSON.stringify(g) + ': ' + C.countOnesRectangles(g) + ' vs ' + count);
        const L = C.largestOnesRectangle(g);
        ok(L.area === area && (!area || (allOnes(g, L.top, L.left, L.bottom, L.right) && (L.bottom - L.top) * (L.right - L.left) === area)), 'largest ' + JSON.stringify(g));
        ok(C.largestOnesSquare(g) === side, 'square ' + JSON.stringify(g) + ': ' + C.largestOnesSquare(g) + ' vs ' + side);
    }
    // one histogram, by hand: bars 2 1 2 -> corners 2, 2, 4
    ok(JSON.stringify(C.cornerCounts([2, 1, 2])) === '[2,2,4]', 'corner counts');
    const full = Array.from({ length: 30 }, () => new Array(40).fill(1));
    ok(C.countOnesRectangles(full) === (30 * 31 / 2) * (40 * 41 / 2), 'a full grid has C(31,2) * C(41,2) rectangles');
    {
    // the post's room: towers and largest carpet of every row, and all 71 carpets
    const room = ['11011', '11110', '01111', '11111'].map(r => [...r].map(Number)), seen = []; C.histograms(room, (r, h) => seen.push(h.join('') + ':' + C.largestInHistogram(h).area));
    ok(seen.join(' ') === '11011:2 22120:4 03231:6 14342:9' && C.largestOnesSquare(room) === 3 && C.countOnesRectangles(room) === 71 && C.cornerCounts([0, 3, 2, 3, 1]).join() === '0,3,4,7,4', 'the room with three pillars');
    }
    return 'counts, largest rectangles and largest squares match brute force on 1500 random grids';
};
