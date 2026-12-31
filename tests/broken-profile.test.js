'use strict';
module.exports = (C, { R }) => {
    const ok = (cond, msg) => { if (!cond) throw new Error(msg); };
    // brute force: place dominoes in the first free cell, recursively
    const brute = (w, h, blocked = new Set()) => {
        const g = Array.from({ length: h }, (_, y) => Array.from({ length: w }, (_, x) => blocked.has(y * w + x)));
        const go = () => {
            let y = 0, x = 0, found = false;
            for (y = 0; y < h && !found; y++) for (x = 0; x < w; x++) if (!g[y][x]) { found = true; break; }
            if (!found) return 1;
            y--;
            let c = 0;
            if (x + 1 < w && !g[y][x + 1]) { g[y][x] = g[y][x + 1] = true; c += go(); g[y][x] = g[y][x + 1] = false; }
            if (y + 1 < h && !g[y + 1][x]) { g[y][x] = g[y + 1][x] = true; c += go(); g[y][x] = g[y + 1][x] = false; }
            return c;
        };
        return go();
    };
    for (let w = 1; w <= 6; w++) for (let h = 1; h <= 7; h++) ok(Number(C.dominoTilings(w, h)) === brute(w, h), 'tilings of ' + w + ' x ' + h);
    for (let t = 0; t < 200; t++) {
        const w = 1 + R(5), h = 1 + R(6), B = new Set(); for (let k = 0; k < R(5); k++) B.add(R(w * h));
        ok(Number(C.dominoTilings(w, h, B)) === brute(w, h, B), 'with holes');
    }
    // the 8 x 8 chessboard: 12 988 816; Kasteleyn's product formula for 10 x 10 cross-checks
    ok(C.dominoTilings(8, 8) === 12988816n, 'chessboard');
    let prod = 1;
    for (let j = 1; j <= 5; j++) for (let k = 1; k <= 5; k++) prod *= 4 * Math.cos(Math.PI * j / 11) ** 2 + 4 * Math.cos(Math.PI * k / 11) ** 2;
    ok(C.dominoTilings(10, 10) === BigInt(Math.round(prod)), 'Kasteleyn 10 x 10: ' + C.dominoTilings(10, 10) + ' vs ' + Math.round(prod));
    // a tiling sampled from the DP counts is valid
    for (let t = 0; t < 50; t++) { const w = 2 + R(5), h = 2 + R(6); if (w * h % 2) continue; const T = C.sampleTiling(w, h); ok(T && T.flat().every(v => v >= 0) && new Set(T.flat()).size === w * h / 2, 'sampled tiling'); }
    {
    // the post's floors
    ok([[3, 2], [3, 4], [6, 6], [8, 8], [10, 10]].map(([w, h]) => C.dominoTilings(w, h)).join() === '3,11,6728,12988816,258584046368' && C.dominoTilings(5, 5) === 0n, 'the floors');
    }
    return 'domino tilings of every board up to 6 x 7 and of boards with holes match brute force; 8 x 8: 12988816; 10 x 10: ' + C.dominoTilings(10, 10) + ', as Kasteleyn\'s formula says';
};
