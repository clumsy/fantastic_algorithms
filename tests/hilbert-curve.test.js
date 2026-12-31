'use strict';
module.exports = (C, { R }) => {
    const ok = (cond, msg) => { if (!cond) throw new Error(msg); };
    for (let k = 0; k <= 9; k++) {
        const n = 2 ** k, seen = new Set();
        let prev = null;
        for (let d = 0; d < n * n; d++) {
            const [x, y] = C.hilbertD2XY(n, d);
            ok(x >= 0 && y >= 0 && x < n && y < n && !seen.has(x * n + y), 'a bijection, order ' + k);
            seen.add(x * n + y);
            ok(C.hilbertXY2D(n, x, y) === d, 'inverse, order ' + k + ' d ' + d);
            if (prev) ok(Math.abs(x - prev[0]) + Math.abs(y - prev[1]) === 1, 'consecutive cells share an edge');
            prev = [x, y];
        }
        if (k > 0) { ok(C.hilbertD2XY(n, 0).join() === '0,0' && C.hilbertD2XY(n, n * n - 1).join() === (n - 1) + ',0', 'starts and ends on the bottom row'); }
    }
    for (let t = 0; t < 2000; t++) { const x = R(65536), y = R(65536), d = C.mortonXY2D(x, y); ok(C.mortonD2XY(d).join() === x + ',' + y, 'Morton inverse'); }
    ok(C.mortonXY2D(3, 5) === 0b100111, 'Morton interleave');
    // range queries: Hilbert needs fewer runs than Morton on random rectangles of a 256 x 256 grid
    const n = 256, H = (n, x, y) => C.hilbertXY2D(n, x, y), M = (n, x, y) => C.mortonXY2D(x, y);
    let h = 0, m = 0;
    for (let t = 0; t < 300; t++) { const w = 1 + R(40), hh = 1 + R(40), x0 = R(n - w), y0 = R(n - hh); h += C.rectRuns(n, x0, y0, w, hh, H); m += C.rectRuns(n, x0, y0, w, hh, M); }
    ok(h < m, 'Hilbert clusters better: ' + h / 300 + ' vs ' + m / 300);
    {
    // the post's sixteen houses, number 27 of 64, and how many neighbours have close numbers
    ok([3, 2, 1, 0].map(y => [0, 1, 2, 3].map(x => C.hilbertXY2D(4, x, y)).join(' ')).join('/') === '5 6 9 10/4 7 8 11/3 2 13 12/0 1 14 15' && [...C.hilbertD2XY(8, 27)].join() === '3,6', 'sixteen houses');
    let near = 0, all = 0; for (let x = 0; x < 8; x++) for (let y = 0; y < 8; y++) for (const [p, q] of [[x + 1, y], [x, y + 1]]) if (p < 8 && q < 8) { all++; if (Math.abs(C.hilbertXY2D(8, x, y) - C.hilbertXY2D(8, p, q)) <= 3) near++; } ok(Math.round(100 * near / all) === 74, 'close neighbours');
    }
    return 'bijective and invertible on every cell for orders 0 to 9 (512 x 512), consecutive cells always adjacent; Morton keys invert on 2,000 random points; on 300 random rectangles of a 256 x 256 grid Hilbert needs ' + (h / 300).toFixed(1) + ' runs of keys on average, Morton ' + (m / 300).toFixed(1);
};
