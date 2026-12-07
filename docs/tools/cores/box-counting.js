// BEGIN core
// Box-counting dimension: cover a set with a grid of boxes of side eps and count the boxes N(eps) that contain
// part of it. For a set of dimension D, N(eps) grows like eps^-D, so D is the slope of log N(eps) against
// log(1/eps). Points are [x, y] in the unit square; the counts use a hash set of occupied box indices.
function boxCounts(points, sizes) {
    return sizes.map(eps => {
        const k = Math.round(1 / eps), seen = new Set();
        for (const [x, y] of points) seen.add(Math.min(k - 1, Math.floor(x * k)) * k + Math.min(k - 1, Math.floor(y * k)));
        return { eps, count: seen.size };
    });
}
function fitDimension(counts) {               // least-squares slope of log N against log(1/eps)
    let sx = 0, sy = 0, sxx = 0, sxy = 0;
    const n = counts.length;
    for (const { eps, count } of counts) { const x = Math.log(1 / eps), y = Math.log(count); sx += x; sy += y; sxx += x * x; sxy += x * y; }
    return (n * sxy - sx * sy) / (n * sxx - sx * sx);
}
const dyadic = (from, to, base = 2) => { const s = []; for (let k = from; k <= to; k++) s.push(base ** -k); return s; };
// test sets with known dimensions, sampled densely enough for the smallest boxes used
function kochCurve(level) {                    // log 4 / log 3 = 1.2619
    let pts = [[0, 0.3], [1, 0.3]];
    for (let l = 0; l < level; l++) {
        const out = [];
        for (let i = 0; i + 1 < pts.length; i++) {
            const [ax, ay] = pts[i], [bx, by] = pts[i + 1], dx = (bx - ax) / 3, dy = (by - ay) / 3;
            const p = [ax + dx, ay + dy], q = [ax + 2 * dx, ay + 2 * dy], c = Math.cos(Math.PI / 3), s = Math.sin(Math.PI / 3);
            out.push([ax, ay], p, [p[0] + dx * c - dy * s, p[1] + dx * s + dy * c], q);
        }
        out.push(pts[pts.length - 1]); pts = out;
    }
    return pts;
}
function sierpinski(n) {                       // the chaos game: log 3 / log 2 = 1.585
    const V = [[0, 0], [1, 0], [0.5, Math.sqrt(3) / 2]], pts = [];
    let x = 0.3, y = 0.3;
    for (let i = 0; i < n + 20; i++) { const v = V[Math.floor(Math.random() * 3)]; x = (x + v[0]) / 2; y = (y + v[1]) / 2; if (i >= 20) pts.push([x, y]); }
    return pts;
}
function cantorDust(level) {                   // product of two middle-thirds Cantor sets: 2 log 2 / log 3 = 1.2619
    let c = [0];
    for (let l = 0; l < level; l++) { const w = 3 ** -(l + 1), nx = []; for (const a of c) nx.push(a, a + 2 * w); c = nx; }
    const h = 3 ** -level / 2, pts = [];          // the centres of the smallest squares, away from box edges
    for (const a of c) for (const b of c) pts.push([a + h, b + h]);
    return pts;
}
function brownianPath(n) {                     // a planar random walk's trace: dimension 2 in the limit
    const pts = [];
    let x = 0.5, y = 0.5;
    for (let i = 0; i < n; i++) { x += (Math.random() - 0.5) * 0.004; y += (Math.random() - 0.5) * 0.004; x = Math.abs(x) % 2; x = x > 1 ? 2 - x : x; y = Math.abs(y) % 2; y = y > 1 ? 2 - y : y; pts.push([x, y]); }
    return pts;
}
// END core
