// BEGIN core
// Flood fill: recolour the connected region of same-coloured pixels around a seed, the paint bucket of every drawing
// program. A stack or queue of pixels to visit does it in O(region), and a scanline fill (Heckbert, 1990) pushes whole
// horizontal runs instead of single pixels, so it needs far fewer pushes. Labelling every region at once is connected
// components: two passes over the image with union-find (Rosenfeld and Pfaltz, 1966).
// Images are arrays of rows of colour values; fills return a new image and a count of the pushes they made.
const N4 = [[0, 1], [1, 0], [0, -1], [-1, 0]], N8 = [...N4, [1, 1], [1, -1], [-1, 1], [-1, -1]];
function fillStack(img, y, x, colour, nbrs = N4, useQueue = false) {
    const H = img.length, W = img[0].length, out = img.map(r => r.slice()), old = img[y][x];
    let pushes = 0;
    if (old === colour) return { img: out, pushes };
    const todo = [[y, x]]; out[y][x] = colour; pushes++;
    for (let head = 0; useQueue ? head < todo.length : todo.length; ) {
        const [i, j] = useQueue ? todo[head++] : todo.pop();
        for (const [dy, dx] of nbrs) { const a = i + dy, b = j + dx; if (a >= 0 && a < H && b >= 0 && b < W && out[a][b] === old) { out[a][b] = colour; todo.push([a, b]); pushes++; } }
    }
    return { img: out, pushes };
}
// scanline: fill the whole run of the seed's row, then look at the rows above and below the run and push one seed for
// every run of old colour found there
function fillScanline(img, y, x, colour) {
    const H = img.length, W = img[0].length, out = img.map(r => r.slice()), old = img[y][x];
    let pushes = 0;
    if (old === colour) return { img: out, pushes };
    const todo = [[y, x]]; pushes++;
    while (todo.length) {
        const [i, j] = todo.pop();
        if (out[i][j] !== old) continue;
        let l = j, r = j;
        while (l > 0 && out[i][l - 1] === old) l--;
        while (r + 1 < W && out[i][r + 1] === old) r++;
        for (let k = l; k <= r; k++) out[i][k] = colour;
        for (const a of [i - 1, i + 1]) {
            if (a < 0 || a >= H) continue;
            let inRun = false;
            for (let k = l; k <= r; k++) { const o = out[a][k] === old; if (o && !inRun) { todo.push([a, k]); pushes++; } inRun = o; }
        }
    }
    return { img: out, pushes };
}
// label every 4-connected region of equal colour: first pass gives each pixel the label of its left or upper neighbour
// of the same colour, merging the two when both match; the second pass replaces labels by their union-find roots
function labelRegions(img) {
    const H = img.length, W = img[0].length, L = img.map(r => new Int32Array(r.length)), parent = [0];
    const find = a => { while (parent[a] !== a) { parent[a] = parent[parent[a]]; a = parent[a]; } return a; };
    for (let i = 0; i < H; i++) for (let j = 0; j < W; j++) {
        const up = i && img[i - 1][j] === img[i][j] ? L[i - 1][j] : 0, left = j && img[i][j - 1] === img[i][j] ? L[i][j - 1] : 0;
        if (!up && !left) { parent.push(parent.length); L[i][j] = parent.length - 1; }
        else if (up && left) { const a = find(up), b = find(left); L[i][j] = Math.min(a, b); parent[Math.max(a, b)] = Math.min(a, b); }
        else L[i][j] = up || left;
    }
    const ids = new Map();
    const labels = L.map(r => Array.from(r, v => { const root = find(v); if (!ids.has(root)) ids.set(root, ids.size); return ids.get(root); }));
    return { labels, count: ids.size };
}
// END core
