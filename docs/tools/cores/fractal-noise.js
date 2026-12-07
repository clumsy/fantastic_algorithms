// BEGIN core
// Perlin gradient noise (Perlin 1985, improved 2002) and fractional Brownian motion (fBm): a smooth random
// function built on an integer lattice. Each lattice point gets a pseudo-random gradient, from a permuted table;
// the value at a point blends the four corners' dot products of gradient and offset with the fade curve
// 6t^5 - 15t^4 + 10t^3, whose first and second derivatives vanish at the corners. fBm adds octaves: each one
// at twice the frequency (lacunarity) and half the amplitude (gain) of the last, so detail appears at every
// scale, like terrain or clouds.
function makePerm(seed) {                     // a shuffled 0..255, doubled so indices need no wrap-around
    let s = seed >>> 0 || 1;
    const rnd = () => { s ^= s << 13; s >>>= 0; s ^= s >>> 17; s ^= s << 5; s >>>= 0; return s / 4294967296; };
    const p = [...Array(256).keys()];
    for (let i = 255; i > 0; i--) { const j = Math.floor(rnd() * (i + 1)); [p[i], p[j]] = [p[j], p[i]]; }
    return Uint8Array.from([...p, ...p]);
}
const fade = t => t * t * t * (t * (t * 6 - 15) + 10);
function grad2(h, x, y) {                     // one of 8 directions: (+-1, +-1), (+-1, 0), (0, +-1) scaled
    switch (h & 7) {
        case 0: return x + y; case 1: return -x + y; case 2: return x - y; case 3: return -x - y;
        case 4: return x; case 5: return -x; case 6: return y; default: return -y;
    }
}
function perlin2(perm, x, y) {               // in about [-1, 1], 0 at every lattice point
    const X = Math.floor(x), Y = Math.floor(y), xf = x - X, yf = y - Y, xi = X & 255, yi = Y & 255;
    const u = fade(xf), v = fade(yf);
    const aa = perm[perm[xi] + yi], ab = perm[perm[xi] + yi + 1], ba = perm[perm[xi + 1] + yi], bb = perm[perm[xi + 1] + yi + 1];
    const x1 = grad2(aa, xf, yf) + u * (grad2(ba, xf - 1, yf) - grad2(aa, xf, yf));
    const x2 = grad2(ab, xf, yf - 1) + u * (grad2(bb, xf - 1, yf - 1) - grad2(ab, xf, yf - 1));
    return x1 + v * (x2 - x1);
}
function fbm2(perm, x, y, octaves = 6, lacunarity = 2, gain = 0.5) {
    let sum = 0, amp = 1, freq = 1, norm = 0;
    for (let o = 0; o < octaves; o++) { sum += amp * perlin2(perm, x * freq, y * freq); norm += amp; amp *= gain; freq *= lacunarity; }
    return sum / norm;                        // scaled so the result stays in about [-1, 1]
}
// "value noise", random values at the lattice blended the same way: cheaper, but blockier, with visible axis-
// aligned structure, which is why gradient noise is preferred
function valueNoise2(perm, x, y) {
    const X = Math.floor(x), Y = Math.floor(y), u = fade(x - X), v = fade(y - Y), xi = X & 255, yi = Y & 255;
    const val = (i, j) => perm[perm[i] + j] / 127.5 - 1;
    const a = val(xi, yi), b = val(xi + 1, yi), c = val(xi, yi + 1), d = val(xi + 1, yi + 1);
    return a + u * (b - a) + v * (c + u * (d - c) - a - u * (b - a));
}
// END core
