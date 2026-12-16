// BEGIN core
// The trapezoidal map (vertical decomposition) of n segments that do not cross, built by randomised incremental
// construction with its search structure, a DAG of x-nodes (left or right of an endpoint) and y-nodes (above or
// below a segment). Assumes general position: integer coordinates, no two endpoints with the same x, no shared
// endpoints. The map then has exactly 3n + 1 trapezoids; the DAG has expected size O(n), expected query time
// O(log n), and the build takes expected O(n log n).
function seg(a, b) { return a[0] < b[0] ? { p: a, q: b } : { p: b, q: a }; }   // p is the left endpoint

// is the point on s at x above the point on t at x? both span x; exact for integer coordinates
function above(s, x, t) {
    const dxs = s.q[0] - s.p[0], dxt = t.q[0] - t.p[0];
    const ys = s.p[1] * dxs + (s.q[1] - s.p[1]) * (x - s.p[0]);   // y on s, times dxs
    const yt = t.p[1] * dxt + (t.q[1] - t.p[1]) * (x - t.p[0]);   // y on t, times dxt
    return ys * dxt > yt * dxs;
}
function pointAbove(c, t) {                         // the point c above the segment t
    return (t.q[0] - t.p[0]) * (c[1] - t.p[1]) - (t.q[1] - t.p[1]) * (c[0] - t.p[0]) > 0;
}

// walk the DAG; where is either a point [x, y] or { x, on: s }, the point on segment s at that x; at an x-node a
// point with the same x goes right (used to step into the next trapezoid along a new segment). Returns the leaf.
function descend(root, where, path) {
    let v = root;
    while (v.kind !== 'leaf') {
        if (path) path.push(v);
        if (v.kind === 'x') {
            const x = Array.isArray(where) ? where[0] : where.x;
            v = x < v.p[0] ? v.left : v.right;
        } else {
            const up = Array.isArray(where) ? pointAbove(where, v.s) : above(where.on, where.x, v.s);
            v = up ? v.above : v.below;
        }
    }
    return v;
}

function trapezoid(top, bottom, leftp, rightp) {
    const t = { top, bottom, leftp, rightp, node: null };
    t.node = { kind: 'leaf', t };
    return t;
}

function startMap(L, B, R, T) {                    // the empty map: one trapezoid, the bounding box
    const first = trapezoid(seg([L, T], [R, T]), seg([L, B], [R, B]), [L, B], [R, B]);
    return { root: first.node, order: [], box: [L, B, R, T] };
}

function buildMap(segments, random = Math.random) {
    const S = segments.map(([a, b]) => seg(a, b));
    for (let i = S.length - 1; i > 0; i--) {        // a random insertion order is what keeps the DAG shallow
        const j = Math.floor(random() * (i + 1));
        [S[i], S[j]] = [S[j], S[i]];
    }
    let lo = [Infinity, Infinity], hi = [-Infinity, -Infinity];
    for (const s of S) for (const c of [s.p, s.q]) { lo = [Math.min(lo[0], c[0]), Math.min(lo[1], c[1])]; hi = [Math.max(hi[0], c[0]), Math.max(hi[1], c[1])]; }
    if (!S.length) lo = [0, 0], hi = [1, 1];
    const map = startMap(lo[0] - 1, lo[1] - 1, hi[0] + 1, hi[1] + 1);
    map.order = S;
    for (const s of S) insert(map, s);
    return map;
}

// the trapezoids that s crosses, from left to right
function crossed(map, s) {
    const out = [descend(map.root, s.p).t];
    while (s.q[0] > out[out.length - 1].rightp[0]) {
        const r = out[out.length - 1].rightp;
        out.push(descend(map.root, { x: r[0], on: s }).t);
    }
    return out;
}

function insert(map, s) {
    const D = crossed(map, s), k = D.length;
    // the pieces above and below s: a wall at the right corner r of D[j] survives only on the side of s where r is
    const U = [], W = [];
    let u = trapezoid(D[0].top, s, s.p, null), w = trapezoid(s, D[0].bottom, s.p, null);
    for (let j = 0; j < k; j++) {
        U.push(u); W.push(w);
        if (j === k - 1) break;
        const r = D[j].rightp;
        if (pointAbove(r, s)) { u.rightp = r; u = trapezoid(D[j + 1].top, s, r, null); }
        else { w.rightp = r; w = trapezoid(s, D[j + 1].bottom, r, null); }
    }
    u.rightp = s.q; w.rightp = s.q;
    for (let j = 0; j < k; j++) {
        const d = D[j], v = d.node;                 // the old leaf becomes an inner node, so its parents stay right
        let sub = { kind: 'y', s, above: U[j].node, below: W[j].node };
        if (j === k - 1 && d.rightp[0] > s.q[0])
            sub = { kind: 'x', p: s.q, left: sub, right: trapezoid(d.top, d.bottom, s.q, d.rightp).node };
        if (j === 0 && d.leftp[0] < s.p[0])
            sub = { kind: 'x', p: s.p, left: trapezoid(d.top, d.bottom, d.leftp, s.p).node, right: sub };
        delete v.t;
        Object.assign(v, sub);
    }
}

function locate(map, c, path) { return descend(map.root, c, path).t; }

function trapezoids(map) {                          // every leaf once
    const seen = new Set(), out = [], stack = [map.root];
    while (stack.length) {
        const v = stack.pop();
        if (seen.has(v)) continue;
        seen.add(v);
        if (v.kind === 'leaf') out.push(v.t);
        else if (v.kind === 'x') stack.push(v.right, v.left);
        else stack.push(v.below, v.above);
    }
    return out;
}

function dagSize(map) {
    const seen = new Set(), stack = [map.root];
    while (stack.length) { const v = stack.pop(); if (seen.has(v)) continue; seen.add(v); if (v.kind === 'x') stack.push(v.left, v.right); else if (v.kind === 'y') stack.push(v.above, v.below); }
    return seen.size;
}

function depth(map) {                               // the longest root-to-leaf path, in inner nodes
    const memo = new Map(), f = v => {
        if (v.kind === 'leaf') return 0;
        if (memo.has(v)) return memo.get(v);
        const d = 1 + Math.max(...(v.kind === 'x' ? [f(v.left), f(v.right)] : [f(v.above), f(v.below)]));
        memo.set(v, d); return d;
    };
    return f(map.root);
}

function yAt(s, x) { return s.p[1] + (s.q[1] - s.p[1]) * (x - s.p[0]) / (s.q[0] - s.p[0]); }
function corners(t) {                               // the four corners, for drawing
    const a = t.leftp[0], b = t.rightp[0];
    return [[a, yAt(t.bottom, a)], [b, yAt(t.bottom, b)], [b, yAt(t.top, b)], [a, yAt(t.top, a)]];
}

// random segments in general position, for demos and tests: integer endpoints in [0, size) x [0, height), no two touching
// (so no crossings, shared endpoints or overlaps), no shared x-coordinates
function randomSegments(n, size, random = Math.random, maxLen = Math.max(1, Math.floor(size / 3)), height = size) {
    const out = [], xs = new Set(), R = m => Math.floor(random() * m);
    const cr = (a, b, c) => (b[0] - a[0]) * (c[1] - a[1]) - (b[1] - a[1]) * (c[0] - a[0]);
    const meet = (s, t) => cr(s[0], s[1], t[0]) * cr(s[0], s[1], t[1]) <= 0 && cr(t[0], t[1], s[0]) * cr(t[0], t[1], s[1]) <= 0;   // cross or touch
    for (let tries = 0; out.length < n && tries < 200 * n; tries++) {
        const a = [R(size), R(height)], b = [Math.min(size - 1, Math.max(0, a[0] + R(2 * maxLen) - maxLen)), Math.min(height - 1, Math.max(0, a[1] + R(2 * maxLen) - maxLen))];
        if (a[0] === b[0] || xs.has(a[0]) || xs.has(b[0])) continue;
        if (out.some(t => meet([a, b], t))) continue;
        out.push([a, b]); xs.add(a[0]); xs.add(b[0]);
    }
    return out;
}
// END core
