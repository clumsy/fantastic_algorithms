// BEGIN core
// Poisson disk sampling by Bridson's algorithm: random points in a w x h rectangle, no two
// closer than r, spread until no more fit. Keep an "active" list of points that may still
// have room around them. Pick one, try k random candidates in the ring between r and 2r
// around it; accept the first that is at least r from every point, or retire the point if
// all k fail. A grid of cells r / sqrt(2) wide holds at most one point per cell, so
// checking a candidate looks at a 5 x 5 block of cells: O(1).
function poissonDisk(w, h, r, k = 30, rand = Math.random, onStep = null) {
    const cell = r / Math.SQRT2, gw = Math.ceil(w / cell), gh = Math.ceil(h / cell);
    const grid = new Int32Array(gw * gh).fill(-1), pts = [], active = [];
    let tries = 0;
    const fits = (x, y) => {
        if (x < 0 || y < 0 || x >= w || y >= h) return false;
        const cx = Math.floor(x / cell), cy = Math.floor(y / cell);
        for (let j = Math.max(0, cy - 2); j <= Math.min(gh - 1, cy + 2); j++)
            for (let i = Math.max(0, cx - 2); i <= Math.min(gw - 1, cx + 2); i++) {
                const p = grid[j * gw + i];
                if (p >= 0 && (pts[p][0] - x) ** 2 + (pts[p][1] - y) ** 2 < r * r) return false;
            }
        return true;
    };
    const add = (x, y) => { grid[Math.floor(y / cell) * gw + Math.floor(x / cell)] = pts.length; active.push(pts.length); pts.push([x, y]); };
    add(rand() * w, rand() * h);
    while (active.length) {
        const a = Math.floor(rand() * active.length), [px, py] = pts[active[a]];
        let found = false;
        for (let t = 0; t < k && !found; t++) {
            tries++;
            const ang = 2 * Math.PI * rand(), rad = r * Math.sqrt(1 + 3 * rand());   // uniform by area in the ring [r, 2r]
            const x = px + rad * Math.cos(ang), y = py + rad * Math.sin(ang);
            if (fits(x, y)) { add(x, y); found = true; if (onStep) onStep({ kind: 'add', from: active[a], point: pts.length - 1 }); }
        }
        if (!found) { if (onStep) onStep({ kind: 'retire', point: active[a] }); active[a] = active[active.length - 1]; active.pop(); }
    }
    return { points: pts, tries };
}

// the naive way: throw darts anywhere and compare each with every accepted point
function dartThrowing(w, h, r, misses = 3000, rand = Math.random) {
    const pts = []; let fails = 0, checks = 0;
    while (fails < misses) {
        const x = rand() * w, y = rand() * h;
        let ok = true;
        for (const p of pts) { checks++; if ((p[0] - x) ** 2 + (p[1] - y) ** 2 < r * r) { ok = false; break; } }
        if (ok) { pts.push([x, y]); fails = 0; } else fails++;
    }
    return { points: pts, checks };
}
// END core
