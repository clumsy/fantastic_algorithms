'use strict';
module.exports = (C, { R }) => {
    const ok = (cond, msg) => { if (!cond) throw new Error(msg); };
    for (let t = 0; t < 400; t++) {
        const g = 12, rects = Array.from({ length: R(8) }, () => { const x1 = R(g), y1 = R(g); return [x1, y1, x1 + 1 + R(5), y1 + 1 + R(5)]; });
        const cell = new Set();
        for (const [x1, y1, x2, y2] of rects) for (let x = x1; x < x2; x++) for (let y = y1; y < y2; y++) cell.add(x + ',' + y);
        ok(C.unionArea(rects) === cell.size, 'area ' + C.unionArea(rects) + ' vs ' + cell.size);
    }
    ok(C.unionArea([[0, 0, 0.5, 0.25], [0.25, 0, 1, 1]]) === 0.125 / 2 + 0.75, 'fractional coordinates');
    const n = 20000, rects = Array.from({ length: n }, () => { const x = Math.random(), y = Math.random(); return [x, y, x + Math.random() * 0.02, y + Math.random() * 0.02]; });
    const a = C.unionArea(rects);
    {
    // the post's three posters
    ok(C.unionArea([[0, 0, 4, 3], [2, 2, 6, 5], [5, 1, 8, 4]]) === 29 && C.unionArea([[0, 0, 2, 2], [1, 1, 3, 3]]) === 7, 'three posters');
    }
    return '20,000 random small rectangles cover ' + (100 * a).toFixed(2) + '% of the unit square';
};
