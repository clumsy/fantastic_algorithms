'use strict';
module.exports = (C, { R }) => {
    const ok = (cond, msg) => { if (!cond) throw new Error(msg); };
    // the dynamic program finds the cheapest connected seam: check against every seam of small energy tables
    for (let t = 0; t < 300; t++) {
        const H = 1 + R(5), W = 1 + R(5), E = Array.from({ length: H }, () => Array.from({ length: W }, () => R(10)));
        let best = Infinity;
        const rec = (i, j, s) => { s += E[i][j]; if (i === H - 1) { best = Math.min(best, s); return; } for (const d of [-1, 0, 1]) if (j + d >= 0 && j + d < W) rec(i + 1, j + d, s); };
        for (let j = 0; j < W; j++) rec(0, j, 0);
        const { seam, cost } = C.cheapestSeam(E);
        ok(cost === best && seam.reduce((s, j, i) => s + E[i][j], 0) === best, 'cheapest');
        ok(seam.every((j, i) => i === 0 || Math.abs(j - seam[i - 1]) <= 1), 'connected');
    }
    // a picture: smooth sky gradient, a bright disc (the "object") and textured ground; shrink it to 60% of its width
    const H = 60, W = 100, img = Array.from({ length: H }, (_, i) => Array.from({ length: W }, (_, j) => {
        if (Math.hypot(i - 25, j - 70) < 9) return [250, 220, 40];
        if (i > 45) return [60 + 40 * ((i * 7 + j * 13) % 3), 120, 50];
        return [120 + i, 170 + i, 230];
    }));
    const disc = a => a.flat().filter(p => p[0] === 250).length, before = disc(img);
    const res = C.carve(img, 40), scaled = C.scaleWidth(img, 60);
    ok(res.img.length === H && res.img.every(r => r.length === 60), 'size');
    ok(disc(res.img) === before && disc(scaled) < 0.75 * before, 'object kept ' + [before, disc(res.img), disc(scaled)]);
    // horizontal seams shrink the height the same way
    const hz = C.carve(img, 10, true); ok(hz.img.length === 50 && hz.img[0].length === W, 'horizontal');
    {
    // the post's three rows of pixels: the line costs 2 + 1 + 2
    const three = C.cheapestSeam([[5, 8, 2, 9], [7, 1, 6, 3], [4, 9, 2, 7]]); ok(three.cost === 5 && three.seam.join() === '2,1,2', 'three rows ' + JSON.stringify(three));
    }
    return 'the dynamic program found the cheapest connected seam of every one of 300 small energy tables, checked against all seams; removing 40 seams from a 100 x 60 picture kept all ' + before + ' pixels of its bright disc, while scaling the width kept ' + disc(scaled) + '; horizontal seams shrank the height by 10';
};
