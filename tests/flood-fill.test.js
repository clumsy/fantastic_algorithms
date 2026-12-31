'use strict';
module.exports = (C, { R }) => {
    const ok = (cond, msg) => { if (!cond) throw new Error(msg); };
    const same = (a, b) => a.every((r, i) => r.every((v, j) => v === b[i][j]));
    let stackP = 0, scanP = 0, pixels = 0;
    for (let t = 0; t < 200; t++) {
        const H = 2 + R(40), W = 2 + R(40), k = 2 + R(3), img = Array.from({ length: H }, () => Array.from({ length: W }, () => R(k)));
        // smooth it a little so regions are larger than single pixels
        for (let s = 0; s < 2; s++) for (let i = 1; i < H; i++) for (let j = 1; j < W; j++) if (R(3)) img[i][j] = img[i - 1][j - (R(2))];
        const y = R(H), x = R(W), a = C.fillStack(img, y, x, 9), b = C.fillStack(img, y, x, 9, C.N4, true), c = C.fillScanline(img, y, x, 9);
        ok(same(a.img, b.img) && same(a.img, c.img), 'methods agree');
        ok(a.img.every((r, i) => r.every((v, j) => v === 9 ? img[i][j] === img[y][x] : v === img[i][j])), 'only the old colour changes');
        stackP += a.pushes; scanP += c.pushes; pixels += a.img.flat().filter(v => v === 9).length;
        // every filled pixel is in the same label as the seed, and no other pixel of that colour is
        const { labels } = C.labelRegions(img), lab = labels[y][x];
        ok(a.img.every((r, i) => r.every((v, j) => (v === 9) === (labels[i][j] === lab))), 'labels match the fill');
        // 8-connectivity fills a superset
        const e = C.fillStack(img, y, x, 9, C.N8); ok(a.img.every((r, i) => r.every((v, j) => v !== 9 || e.img[i][j] === 9)), '8 contains 4');
    }
    ok(scanP < stackP / 2, 'scanline pushes fewer ' + [scanP, stackP]);
    // the number of regions against an independent count by repeated filling
    for (let t = 0; t < 50; t++) {
        const img = Array.from({ length: 20 }, () => Array.from({ length: 20 }, () => R(3))), { count } = C.labelRegions(img);
        let n = 0, cur = img; for (let i = 0; i < 20; i++) for (let j = 0; j < 20; j++) if (cur[i][j] < 10) { cur = C.fillStack(cur, i, j, 10 + n).img; n++; }
        ok(count === n, 'region count ' + [count, n]);
    }
    {
    // the post's six pixels: A, B, C and D are painted, E and F are not
    const tiny = [[0, 0, 1], [0, 1, 0], [0, 1, 0]], done = C.fillStack(tiny, 0, 0, 2), painted = (done.img || done.out || done[0]);
    ok(JSON.stringify(painted) === '[[2,2,1],[2,1,0],[2,1,0]]' && done.pushes === 4, 'six pixels ' + JSON.stringify(done));
    }
    return 'stack, queue and scanline fills recoloured the same ' + pixels.toLocaleString('en-US') + ' pixels in 200 random images, and labelling into regions agreed with them; the stack fill pushed ' + stackP.toLocaleString('en-US') + ' pixels and the scanline fill ' + scanP.toLocaleString('en-US') + ' runs; region counts matched repeated filling';
};
