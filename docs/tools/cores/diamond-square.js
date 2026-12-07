// BEGIN core
// Diamond-square terrain (Fournier, Fussell and Carpenter, 1982; the diamond-square form as described by Miller,
// 1986): a (2^n + 1) x (2^n + 1) heightmap. Start with the four corners; then, halving the step each round, set
// each square's centre to the average of its four corners plus noise (diamond step), and each edge midpoint to the
// average of its up to four neighbours plus noise (square step). The noise shrinks by 2^-H per halving, so H in
// (0, 1] sets the roughness: the surface's fractal dimension is about 3 - H.
function seededRandom(seed) { let s = seed >>> 0 || 1; return () => { s = (s + 0x6D2B79F5) >>> 0; let t = s; t = Math.imul(t ^ (t >>> 15), t | 1); t ^= t + Math.imul(t ^ (t >>> 7), t | 61); return ((t ^ (t >>> 14)) >>> 0) / 4294967296; }; }
function diamondSquare(n, H, seed, corners = [0, 0, 0, 0]) {
    const N = (1 << n) + 1, h = new Float64Array(N * N), rnd = seededRandom(seed), noise = a => (2 * rnd() - 1) * a;
    h[0] = corners[0]; h[N - 1] = corners[1]; h[(N - 1) * N] = corners[2]; h[N * N - 1] = corners[3];
    let amp = 1;
    for (let step = N - 1; step > 1; step /= 2, amp *= 2 ** -H) {
        const half = step / 2;
        for (let y = half; y < N; y += step) for (let x = half; x < N; x += step)          // diamond: square centres
            h[y * N + x] = (h[(y - half) * N + x - half] + h[(y - half) * N + x + half] + h[(y + half) * N + x - half] + h[(y + half) * N + x + half]) / 4 + noise(amp);
        for (let y = 0; y < N; y += half) for (let x = (y / half) % 2 === 0 ? half : 0; x < N; x += step) {   // square: edge midpoints
            let s = 0, c = 0;
            if (y >= half) { s += h[(y - half) * N + x]; c++; }
            if (y + half < N) { s += h[(y + half) * N + x]; c++; }
            if (x >= half) { s += h[y * N + x - half]; c++; }
            if (x + half < N) { s += h[y * N + x + half]; c++; }
            h[y * N + x] = s / c + noise(amp);
        }
    }
    return { N, h };
}
// 1D midpoint displacement, the same idea on a line: each midpoint gets the average of its ends plus shrinking noise
function midpoint1d(n, H, seed) {
    const N = (1 << n) + 1, h = new Float64Array(N), rnd = seededRandom(seed);
    let amp = 1;
    for (let step = N - 1; step > 1; step /= 2, amp *= 2 ** -H) for (let x = step / 2; x < N; x += step) h[x] = (h[x - step / 2] + h[x + step / 2]) / 2 + (2 * rnd() - 1) * amp;
    return h;
}
// mean squared height difference at horizontal distance d: grows like d^(2H) for a fractal surface
function structure(g, d) { const { N, h } = g; let s = 0, c = 0; for (let y = 0; y < N; y += 3) for (let x = 0; x + d < N; x++) { const e = h[y * N + x + d] - h[y * N + x]; s += e * e; c++; } return s / c; }
// END core
