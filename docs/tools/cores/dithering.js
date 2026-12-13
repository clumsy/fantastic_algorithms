// BEGIN core
// Dithering: show a grey image with only black and white pixels, so that from a distance the average brightness of
// every region is right. A plain threshold loses every grey level. Ordered dithering compares each pixel with a tiled
// matrix of thresholds (Bayer, 1973), which turns a level into a fixed pattern; error diffusion (Floyd and Steinberg,
// 1976) rounds pixels one by one and pushes the rounding error onto the neighbours not yet visited.
// Images are arrays of rows of values in [0, 1]; outputs are rows of 0 and 1.
function threshold(img, t = 0.5) { return img.map(row => row.map(v => v >= t ? 1 : 0)); }
// the n x n Bayer matrix for n a power of two, with entries 0 .. n^2 - 1, built recursively from the 2 x 2 one
function bayer(n) {
    if (n === 1) return [[0]];
    const m = bayer(n / 2), h = n / 2;
    return Array.from({ length: n }, (_, i) => Array.from({ length: n }, (_, j) => 4 * m[i % h][j % h] + [[0, 2], [3, 1]][Math.floor(i / h)][Math.floor(j / h)]));
}
function ordered(img, n = 8) { const B = bayer(n); return img.map((row, i) => row.map((v, j) => v > (B[i % n][j % n] + 0.5) / (n * n) ? 1 : 0)); }
// error diffusion with a weight kernel: [dy, dx, weight] entries, weights summing to the share of the error passed on.
// Floyd-Steinberg passes all of it, 7/16 right, 3/16 below left, 5/16 below, 1/16 below right; Atkinson passes 6/8,
// which keeps more contrast and clips highlights
const FLOYD_STEINBERG = [[0, 1, 7 / 16], [1, -1, 3 / 16], [1, 0, 5 / 16], [1, 1, 1 / 16]];
const ATKINSON = [[0, 1, 1 / 8], [0, 2, 1 / 8], [1, -1, 1 / 8], [1, 0, 1 / 8], [1, 1, 1 / 8], [2, 0, 1 / 8]];
function diffuse(img, kernel = FLOYD_STEINBERG, serpentine = false) {
    const H = img.length, W = img[0].length, e = img.map(r => Float64Array.from(r)), out = img.map(r => new Array(W).fill(0));
    for (let i = 0; i < H; i++) {
        const back = serpentine && i % 2 === 1;                     // alternate the direction on every row
        for (let k = 0; k < W; k++) {
            const j = back ? W - 1 - k : k, v = e[i][j], q = v >= 0.5 ? 1 : 0, err = v - q;
            out[i][j] = q;
            for (const [dy, dx, w] of kernel) { const y = i + dy, x = j + (back ? -dx : dx); if (y < H && x >= 0 && x < W) e[y][x] += err * w; }
        }
    }
    return out;
}
// how far a dithered image is from the original as the eye sees it: blur both with a Gaussian of width sigma, then the
// root mean square difference
function perceivedError(img, out, sigma = 1.5) {
    const r = Math.ceil(3 * sigma), w = Array.from({ length: 2 * r + 1 }, (_, k) => Math.exp(-((k - r) ** 2) / (2 * sigma * sigma))), H = img.length, W = img[0].length;
    const blur = a => { const t = a.map(row => row.map((_, j) => { let s = 0, z = 0; for (let k = -r; k <= r; k++) { const x = j + k; if (x >= 0 && x < W) { s += w[k + r] * row[x]; z += w[k + r]; } } return s / z; })); return t.map((row, i) => row.map((_, j) => { let s = 0, z = 0; for (let k = -r; k <= r; k++) { const y = i + k; if (y >= 0 && y < H) { s += w[k + r] * t[y][j]; z += w[k + r]; } } return s / z; })); };
    const A = blur(img), B = blur(out);
    let s = 0; for (let i = r; i < H - r; i++) for (let j = r; j < W - r; j++) s += (A[i][j] - B[i][j]) ** 2;
    return Math.sqrt(s / ((H - 2 * r) * (W - 2 * r)));
}
// END core
