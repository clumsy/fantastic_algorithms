// BEGIN core
// Seam carving (Avidan and Shamir, 2007): shrink an image by removing, again and again, the connected path of pixels
// from top to bottom (one per row, each next to the one above) that crosses the least "energy", the sum of gradient
// magnitudes. Smooth sky and sea lose pixels; edges and objects keep theirs. The cheapest seam is a dynamic program:
// M[i][j] = e[i][j] + min(M[i-1][j-1], M[i-1][j], M[i-1][j+1]), then trace back from the smallest entry of the last row.
// Images are rows of [r, g, b] or of grey values; seams are arrays of column indices, one per row.
const lum = p => Array.isArray(p) ? 0.299 * p[0] + 0.587 * p[1] + 0.114 * p[2] : p;
// the energy: |horizontal difference| + |vertical difference| of luminance, with the image's edges repeated
function energy(img) {
    const H = img.length, W = img[0].length, L = img.map(r => r.map(lum)), at = (i, j) => L[Math.max(0, Math.min(H - 1, i))][Math.max(0, Math.min(W - 1, j))];
    return L.map((r, i) => r.map((_, j) => Math.abs(at(i, j + 1) - at(i, j - 1)) + Math.abs(at(i + 1, j) - at(i - 1, j))));
}
function cheapestSeam(E) {
    const H = E.length, W = E[0].length, M = [Float64Array.from(E[0])], from = [new Int32Array(W)];
    for (let i = 1; i < H; i++) {
        const m = new Float64Array(W), f = new Int32Array(W);
        for (let j = 0; j < W; j++) {
            let b = j; if (j > 0 && M[i - 1][j - 1] < M[i - 1][b]) b = j - 1; if (j + 1 < W && M[i - 1][j + 1] < M[i - 1][b]) b = j + 1;
            m[j] = E[i][j] + M[i - 1][b]; f[j] = b;
        }
        M.push(m); from.push(f);
    }
    let j = 0; for (let k = 1; k < W; k++) if (M[H - 1][k] < M[H - 1][j]) j = k;
    const seam = new Array(H), cost = M[H - 1][j];
    for (let i = H - 1; i >= 0; i--) { seam[i] = j; j = from[i][j]; }
    return { seam, cost };
}
const removeSeam = (img, seam) => img.map((r, i) => r.filter((_, j) => j !== seam[i]));
const transpose = img => img[0].map((_, j) => img.map(r => r[j]));
// remove k vertical seams (or horizontal ones, by transposing), recomputing the energy after each, as in the paper
function carve(img, k, horizontal = false) {
    let a = horizontal ? transpose(img) : img;
    const seams = [];
    for (let t = 0; t < k; t++) { const { seam } = cheapestSeam(energy(a)); seams.push(seam); a = removeSeam(a, seam); }
    return { img: horizontal ? transpose(a) : a, seams };
}
// the comparison: shrink the width by resampling every row (nearest neighbour)
function scaleWidth(img, W2) { const W = img[0].length; return img.map(r => Array.from({ length: W2 }, (_, j) => r[Math.min(W - 1, Math.floor((j + 0.5) * W / W2))])); }
// END core
