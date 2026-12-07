// BEGIN core
// The Hilbert curve: a path through all cells of a 2^k x 2^k grid in which consecutive cells always share an
// edge, built recursively from four copies of itself, the lower two rotated. Its index d is a 1D key for a 2D
// point that keeps nearby points nearby, used for spatial indexes, database keys and cache-friendly traversal.
// Conversions in O(k): at each scale s = 2^(k-1), ..., 1, read one quadrant (two bits of d) and rotate or flip
// the rest of the coordinates into that quadrant's frame.
function hilbertD2XY(n, d) {                  // n = 2^k cells per side; d in [0, n^2)
    let x = 0, y = 0;
    for (let s = 1, t = d; s < n; s *= 2, t = Math.floor(t / 4)) {
        const rx = 1 & (t >> 1), ry = 1 & (t ^ rx);
        if (ry === 0) { if (rx === 1) { x = s - 1 - x; y = s - 1 - y; } [x, y] = [y, x]; }   // rotate the sub-square
        x += s * rx; y += s * ry;
    }
    return [x, y];
}
function hilbertXY2D(n, x, y) {
    let d = 0;
    for (let s = n / 2; s >= 1; s /= 2) {
        const rx = (x & s) > 0 ? 1 : 0, ry = (y & s) > 0 ? 1 : 0;
        d += s * s * ((3 * rx) ^ ry);
        if (ry === 0) { if (rx === 1) { x = s - 1 - (x & (s - 1)); y = s - 1 - (y & (s - 1)); } else { x &= s - 1; y &= s - 1; } [x, y] = [y, x]; }
        else { x &= s - 1; y &= s - 1; }
    }
    return d;
}
// the Morton (Z-order) key, for comparison: interleave the bits of x and y. Cheaper, but it jumps across the grid.
function mortonXY2D(x, y) { let d = 0; for (let b = 0; b < 16; b++) d += (((x >> b) & 1) * 2 ** (2 * b)) + (((y >> b) & 1) * 2 ** (2 * b + 1)); return d; }
function mortonD2XY(d) { let x = 0, y = 0; for (let b = 0; b < 16; b++) { x |= (Math.floor(d / 2 ** (2 * b)) & 1) << b; y |= (Math.floor(d / 2 ** (2 * b + 1)) & 1) << b; } return [x, y]; }
// how many contiguous runs of keys cover a rectangle of cells: the number of separate range scans a query needs
function runs(keys) { keys.sort((a, b) => a - b); let r = keys.length ? 1 : 0; for (let i = 1; i < keys.length; i++) if (keys[i] !== keys[i - 1] + 1) r++; return r; }
function rectRuns(n, x0, y0, w, h, key) { const ks = []; for (let x = x0; x < x0 + w; x++) for (let y = y0; y < y0 + h; y++) ks.push(key(n, x, y)); return runs(ks); }
// END core
