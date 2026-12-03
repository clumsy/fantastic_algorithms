// BEGIN core
// Pareto sets (skylines, maxima): the points that no other point dominates, where
// p dominates q if p is at least as large in every coordinate and larger in one.
function dominates(p, q) {
    let better = false;
    for (let i = 0; i < p.length; i++) { if (p[i] < q[i]) return false; if (p[i] > q[i]) better = true; }
    return better;
}

function paretoBrute(points) {                    // O(n^2) for checking
    return points.map((_, i) => i).filter(i => !points.some(q => dominates(q, points[i])));
}

// 2D: by decreasing x (then y), a point survives if its y beats every y seen so far,
// or ties the best y of an identical point. O(n log n) for the sort, then one pass.
function pareto2d(points) {
    const idx = points.map((_, i) => i).sort((a, b) => points[b][0] - points[a][0] || points[b][1] - points[a][1]);
    const out = [];
    let best = null;                              // the point with the largest y so far
    for (const i of idx) {
        const p = points[i];
        if (!best || p[1] > best[1] || (p[0] === best[0] && p[1] === best[1])) { out.push(i); if (!best || p[1] > best[1]) best = p; }
    }
    return out;
}

// 3D: by decreasing x, keep the 2D skyline of the (y, z) values seen so far as a
// staircase with increasing y and decreasing z. The first step with y' >= y has the
// largest z' among those, so one binary search decides whether the point is covered.
function pareto3d(points) {
    const idx = points.map((_, i) => i).sort((a, b) => { const p = points[a], q = points[b]; return q[0] - p[0] || q[1] - p[1] || q[2] - p[2]; });
    const stair = [], out = [];                   // steps [y, z, x of the point that made it]
    for (const i of idx) {
        const [x, y, z] = points[i];
        let lo = 0, hi = stair.length;
        while (lo < hi) { const m = (lo + hi) >> 1; if (stair[m][0] < y) lo = m + 1; else hi = m; }
        const s = stair[lo];
        if (s && s[1] >= z && !(s[0] === y && s[1] === z && s[2] === x)) continue;   // dominated; an identical point is not
        out.push(i);
        if (s && s[0] === y && s[1] === z) continue;                                 // an identical step is already there
        let a = lo;                               // drop the steps the new point covers: y' <= y and z' <= z
        while (a > 0 && stair[a - 1][1] <= z) a--;
        const b = s && s[0] === y ? lo + 1 : lo;  // a step with the same y and a smaller z
        stair.splice(a, b - a, [y, z, x]);
    }
    return out;
}
// END core
