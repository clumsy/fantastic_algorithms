'use strict';
module.exports = C => {
    const ok = (cond, msg) => { if (!cond) throw new Error(msg); };
    const rnd = C.seeded(9), d = 1000, N = 100;
    const X = Array.from({ length: N }, () => Float64Array.from({ length: d }, () => C.gaussian(rnd)));
    // the squared length ratio is an average of k squares: mean 1, standard deviation sqrt(2/k)
    const sds = [];
    for (const k of [20, 80, 320]) for (const make of [C.gaussianMatrix, C.sparseMatrix]) {
        const A = make(k, d, k), Y = X.map(x => C.project(A, x)), v = C.distortion(X, Y).ratios.map(r => r * r);
        const m = v.reduce((a, b) => a + b) / v.length, sd = Math.sqrt(v.reduce((a, b) => a + (b - m) ** 2, 0) / v.length);
        ok(Math.abs(m - 1) < 3 * Math.sqrt(2 / k) / 4 && Math.abs(sd / Math.sqrt(2 / k) - 1) < 0.25, 'moments ' + [k, m, sd]);
        sds.push([k, make === C.gaussianMatrix ? 'g' : 's', sd]);
    }
    // at the k of the proof, every pair is within eps; in practice by a wide margin
    const res = [];
    for (const eps of [0.5, 0.3]) {
        const k = C.jlDimension(N, eps);
        for (const make of [C.gaussianMatrix, C.sparseMatrix]) { const A = make(k, d, 7), r = C.distortion(X, X.map(x => C.project(A, x))); ok(r.eps < eps, 'within eps ' + [eps, k, r.eps]); res.push([eps, k, r.eps]); }
    }
    // the smallest k at which every pair of these 100 points stayed within 0.3, over 5 random matrices each
    let kmin = 0;
    for (let k = 40; k <= 400; k += 40) { let all = true; for (let s = 0; s < 5 && all; s++) { const A = C.gaussianMatrix(k, d, 100 + s), r = C.distortion(X, X.map(x => C.project(A, x))); if (r.eps >= 0.3) all = false; } if (all) { kmin = k; break; } }
    ok(kmin > 0 && kmin < C.jlDimension(N, 0.3), 'empirical k ' + kmin);
    // the map is linear, so it preserves more than distances: the sketch of x + y is the sum of the sketches
    const A = C.gaussianMatrix(50, d, 5), s1 = C.project(A, X[0]), s2 = C.project(A, X[1]), s12 = C.project(A, X[0].map((v, i) => v + X[1][i]));
    ok(s12.every((v, i) => Math.abs(v - s1[i] - s2[i]) < 1e-9), 'linear');
    // ten clusters in 1,000 dimensions: after projection, is each point's nearest neighbour still in its cluster?
    const cent = Array.from({ length: 10 }, () => Float64Array.from({ length: d }, () => C.gaussian(rnd) * 0.3));
    const P = Array.from({ length: 200 }, (_, i) => cent[i % 10].map(c => c + C.gaussian(rnd) * 0.2)), lab = P.map((_, i) => i % 10);
    ok(C.nearestSameLabel(P, lab) === 1, 'clusters are separated in full dimension');
    const kept = [2, 5, 20, 80].map(k => C.nearestSameLabel(P.map(x => C.project(C.gaussianMatrix(k, d, k + 1), x)), lab));
    ok(kept[3] === 1 && kept[0] < kept[3], 'clusters survive projection ' + kept);
    ok(C.jlDimension(1e6, 0.1) === Math.ceil(4 * Math.log(1e6) / (0.005 - 0.001 / 3)), 'bound formula');
    {
    // the post's Ann and Ben, their four mixtures, and the table of how many are needed
    const ann = [4, 1, 3], ben = [3, 3, 1], mix = (s, p) => s.reduce((t, v, i) => t + v * p[i], 0), sq4 = [[1, 1, 1], [1, 1, -1], [1, -1, 1], [-1, 1, 1]].map(s => (mix(s, ann) - mix(s, ben)) ** 2);
    ok(sq4.join() === '1,9,25,1' && sq4.reduce((p, q) => p + q) / 4 === C.dist(ann, ben) ** 2, 'four mixtures ' + sq4);
    ok([100, 1000, 1e6, 1e9].map(n => C.jlDimension(n, 0.3)).join() === '512,768,1536,2303', 'how many');
    }
    return 'squared distance ratios had standard deviation ' + sds.map(([k, t, sd]) => sd.toFixed(3) + ' (' + (t === 'g' ? 'Gaussian' : 'sparse') + ', k = ' + k + ')').join(', ') + ' against sqrt(2/k) = ' + [20, 80, 320].map(k => Math.sqrt(2 / k).toFixed(3)).join(', ') + '; at the proof\'s k = ' + res[0][1] + ' and ' + res[2][1] + ' for eps 0.5 and 0.3 the worst pair moved by ' + res.map(r => r[2].toFixed(3)).join(', ') + '; k = ' + kmin + ' already kept all 4,950 pairs within 0.3 for 5 of 5 matrices; in 10 clusters of 1,000-dimensional points the nearest neighbour stayed in the same cluster for ' + kept.map(v => Math.round(100 * v) + '%').join(', ') + ' of points at k = 2, 5, 20, 80';
};
