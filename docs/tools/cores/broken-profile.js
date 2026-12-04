// BEGIN core
// Broken profile DP: count the ways to tile a w x h board with dominoes. Fill the cells
// one by one in row order. The state is a w-bit mask, the "profile": bit j says whether
// the cell in column j of the next w cells is already covered by a domino from above. At
// each cell, either it is covered (move on), or place a horizontal domino (if the next
// cell in the row is free) or a vertical one (sticking into the row below). O(w h 2^w).
function dominoTilings(w, h, blocked = new Set()) {
    let dp = new Map([[0, 1n]]);
    for (let y = 0; y < h; y++) for (let x = 0; x < w; x++) {
        const nd = new Map(), add = (m, c) => nd.set(m, (nd.get(m) || 0n) + c);
        const here = y * w + x, bit = 1 << x;
        const freeRight = x + 1 < w && !blocked.has(here + 1), freeBelow = y + 1 < h && !blocked.has(here + w);
        for (const [m, c] of dp) {
            if (blocked.has(here)) { if (!(m & bit)) add(m, c); continue; }     // a hole: nothing may cover it
            if (m & bit) { add(m & ~bit, c); continue; }                         // already covered from above
            if (freeBelow) add(m | bit, c);                                     // vertical: covers the cell below
            if (freeRight && !(m & (bit << 1))) add(m | (bit << 1), c);          // horizontal: covers the next cell
        }
        dp = nd;
    }
    return dp.get(0) || 0n;
}

// one tiling chosen uniformly at random, by counting completions and choosing each domino
// with probability proportional to the number of tilings it allows
function sampleTiling(w, h) {
    const cells = w * h, memo = new Map();
    const count = (i, m) => {                     // tilings of cells i.. given the profile m of cells i..i+w-1
        if (i === cells) return m === 0 ? 1n : 0n;
        const key = i * (1 << w) + m; if (memo.has(key)) return memo.get(key);
        const x = i % w, y = Math.floor(i / w);
        let c = 0n;
        if (m & 1) c = count(i + 1, m >> 1);
        else {
            if (y + 1 < h) c += count(i + 1, (m | (1 << w)) >> 1);
            if (x + 1 < w && !(m & 2)) c += count(i + 1, (m | 2) >> 1);
        }
        memo.set(key, c); return c;
    };
    if (count(0, 0) === 0n) return null;
    const T = Array.from({ length: h }, () => new Array(w).fill(-1));
    let m = 0, id = 0;
    for (let i = 0; i < cells; i++) {
        const x = i % w, y = Math.floor(i / w);
        if (m & 1) { m >>= 1; continue; }
        const cv = y + 1 < h ? count(i + 1, (m | (1 << w)) >> 1) : 0n, ch = x + 1 < w && !(m & 2) ? count(i + 1, (m | 2) >> 1) : 0n;
        const r = BigInt(Math.floor(Math.random() * 2 ** 52)) * (cv + ch) / (2n ** 52n);
        if (r < cv) { T[y][x] = T[y + 1][x] = id++; m = (m | (1 << w)) >> 1; }
        else { T[y][x] = T[y][x + 1] = id++; m = (m | 2) >> 1; }
    }
    return T;
}
// END core
