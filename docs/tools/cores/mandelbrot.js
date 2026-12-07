// BEGIN core
// Rendering the Mandelbrot set M = { c : z -> z^2 + c, from z = 0, stays bounded } well and fast.
// escape(): iterate until |z| > R (then c is outside) or maxIter (counted as inside). Smooth colouring: the
// fractional count n + 1 - log2(log |z|) removes the bands of integer counts. Distance estimation (Milnor,
// Thurston): with the derivative dz -> 2 z dz + 1, the distance from c to M is about 2 |z| log |z| / |dz|, which
// draws thin filaments that pixel sampling misses. Two quick inside tests skip the main cardioid and the
// period-2 bulb, where most interior pixels are.
function inCardioidOrBulb(cx, cy) {
    const q = (cx - 0.25) ** 2 + cy * cy;
    return q * (q + (cx - 0.25)) <= 0.25 * cy * cy || (cx + 1) ** 2 + cy * cy <= 1 / 16;
}
function escape(cx, cy, maxIter, R = 256) {
    if (inCardioidOrBulb(cx, cy)) return { inside: true, n: maxIter, smooth: maxIter, dist: 0 };
    let x = 0, y = 0, dx = 0, dy = 0, n = 0;
    for (; n < maxIter; n++) {
        const ndx = 2 * (x * dx - y * dy) + 1, ndy = 2 * (x * dy + y * dx);
        const nx = x * x - y * y + cx, ny = 2 * x * y + cy;
        x = nx; y = ny; dx = ndx; dy = ndy;
        const r2 = x * x + y * y;
        if (r2 > R * R) {
            const r = Math.sqrt(r2);
            return { inside: false, n: n + 1, smooth: n + 1 - Math.log2(Math.log(r)), dist: 2 * r * Math.log(r) / Math.hypot(dx, dy) };
        }
    }
    return { inside: true, n: maxIter, smooth: maxIter, dist: 0 };
}
// Mariani-Silver subdivision: if every pixel on a rectangle's border has the same escape count, fill the
// rectangle without computing its interior, else split it in four and recurse. M is connected (Douady and
// Hubbard), so a border of inside pixels cannot hide an outside region in between; for escape counts it is a
// very good heuristic rather than a guarantee. Returns counts per pixel and the number of pixels computed.
function renderMS(W, H, view, maxIter, minSide = 4) {
    const out = new Float64Array(W * H).fill(-1);
    let computed = 0;
    const scale = view.w / W;
    const get = (i, j) => { const k = j * W + i; if (out[k] < 0) { out[k] = escape(view.x0 + (i + 0.5) * scale, view.y0 + (j + 0.5) * scale, maxIter).n; computed++; } return out[k]; };
    const rect = (i0, j0, i1, j1) => {     // inclusive bounds
        const v = get(i0, j0);
        let same = true;
        for (let i = i0; i <= i1; i++) { if (get(i, j0) !== v) same = false; if (get(i, j1) !== v) same = false; }
        for (let j = j0; j <= j1; j++) { if (get(i0, j) !== v) same = false; if (get(i1, j) !== v) same = false; }
        if (same) { for (let j = j0 + 1; j < j1; j++) for (let i = i0 + 1; i < i1; i++) out[j * W + i] = v; return; }
        if (i1 - i0 < minSide || j1 - j0 < minSide) { for (let j = j0; j <= j1; j++) for (let i = i0; i <= i1; i++) get(i, j); return; }
        const im = (i0 + i1) >> 1, jm = (j0 + j1) >> 1;
        rect(i0, j0, im, jm); rect(im, j0, i1, jm); rect(i0, jm, im, j1); rect(im, jm, i1, j1);
    };
    rect(0, 0, W - 1, H - 1);
    return { counts: out, computed };
}
function renderAll(W, H, view, maxIter) {       // every pixel, for comparison
    const out = new Float64Array(W * H), scale = view.w / W;
    for (let j = 0; j < H; j++) for (let i = 0; i < W; i++) out[j * W + i] = escape(view.x0 + (i + 0.5) * scale, view.y0 + (j + 0.5) * scale, maxIter).n;
    return out;
}
// END core
