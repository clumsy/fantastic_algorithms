// BEGIN core
// Iterated function systems and the chaos game (Hutchinson 1981; Barnsley and Demko 1985). A few contracting
// affine maps w_i(x, y) = (a x + b y + e, c x + d y + f) have exactly one compact set A with A = w_1(A) u ... u w_k(A),
// the attractor. The chaos game draws it: start anywhere, repeatedly apply a randomly chosen map, and plot the
// points after the first few, which have moved to within a pixel of A. Probabilities p_i weight how densely
// each part is filled. maps: [a, b, c, d, e, f, p].
function chaosGame(maps, n, burn = 20, start = [0, 0]) {
    const cum = []; let s = 0; for (const m of maps) { s += m[6]; cum.push(s); }
    let [x, y] = start;
    const xs = new Float64Array(n), ys = new Float64Array(n), which = new Uint8Array(n);
    for (let i = -burn; i < n; i++) {
        const r = Math.random() * s; let k = 0; while (cum[k] < r) k++;
        const [a, b, c, d, e, f] = maps[k];
        [x, y] = [a * x + b * y + e, c * x + d * y + f];
        if (i >= 0) { xs[i] = x; ys[i] = y; which[i] = k; }
    }
    return { xs, ys, which };
}
// the deterministic alternative: apply every map to every point of a set, k times (k^depth points)
function hutchinson(maps, depth, start = [[0, 0]]) {
    let pts = start;
    for (let t = 0; t < depth; t++) { const out = []; for (const [x, y] of pts) for (const [a, b, c, d, e, f] of maps) out.push([a * x + b * y + e, c * x + d * y + f]); pts = out; }
    return pts;
}
// the largest factor by which a map can stretch a distance: its matrix's largest singular value. Below 1 for all maps
// means the system contracts and has a unique attractor.
function contraction([a, b, c, d]) {
    const s = a * a + b * b + c * c + d * d, det = a * d - b * c;
    return Math.sqrt((s + Math.sqrt(Math.max(0, s * s - 4 * det * det))) / 2);
}
// probabilities proportional to |det|, the area each map keeps, fill the attractor about evenly (with a floor
// for maps that flatten everything onto a line)
function evenProbabilities(maps, floor = 0.01) {
    const w = maps.map(m => Math.max(floor, Math.abs(m[0] * m[3] - m[1] * m[2]))), s = w.reduce((x, y) => x + y, 0);
    return maps.map((m, i) => [...m.slice(0, 6), w[i] / s]);
}
const IFS = {
    fern: [[0, 0, 0, 0.16, 0, 0, 0.01], [0.85, 0.04, -0.04, 0.85, 0, 1.6, 0.85], [0.2, -0.26, 0.23, 0.22, 0, 1.6, 0.07], [-0.15, 0.28, 0.26, 0.24, 0, 0.44, 0.07]],
    sierpinski: [[0.5, 0, 0, 0.5, 0, 0, 1], [0.5, 0, 0, 0.5, 0.5, 0, 1], [0.5, 0, 0, 0.5, 0, 0.5, 1]],
    dragon: [[0.5, -0.5, 0.5, 0.5, 0, 0, 1], [-0.5, -0.5, 0.5, -0.5, 1, 0, 1]],
    maple: [[0.14, 0.01, 0, 0.51, -0.08, -1.31, 0.1], [0.43, 0.52, -0.45, 0.5, 1.49, -0.75, 0.35], [0.45, -0.49, 0.47, 0.47, -1.62, -0.74, 0.35], [0.49, 0, 0, 0.51, 0.02, 1.62, 0.2]],
};
// END core
