'use strict';
module.exports = C => {
    const ok = (cond, msg) => { if (!cond) throw new Error(msg); };
    const g = C.diamondSquare(6, 0.7, 3, [1, 2, 3, 4]), N = g.N;
    ok(N === 65 && g.h[0] === 1 && g.h[N - 1] === 2 && g.h[(N - 1) * N] === 3 && g.h[N * N - 1] === 4, 'corners kept');
    ok(g.h.every(Number.isFinite), 'every cell set');
    const a = C.diamondSquare(7, 0.5, 9), b = C.diamondSquare(7, 0.5, 9), c = C.diamondSquare(7, 0.5, 10);
    ok(a.h.every((v, i) => v === b.h[i]) && !a.h.every((v, i) => v === c.h[i]), 'seeded');
    // the bound: corners 0, so every height is at most the sum of the amplitudes, 1 + 2^-H + 2^-2H + ... per level
    for (const H of [0.3, 0.6, 1]) {
        const t = C.diamondSquare(8, H, 5), bound = 1 / (1 - 2 ** -H);
        ok(t.h.every(v => Math.abs(v) <= bound), 'bounded for H ' + H);
    }
    // roughness: the mean squared difference grows like d^(2H); fit the slope on log-log over d = 4 .. 64
    const slopes = [];
    for (const H of [0.3, 0.6, 0.9]) {
        let sx = 0, sy = 0, sxx = 0, sxy = 0, k = 0;
        for (let s = 0; s < 6; s++) {
            const t = C.diamondSquare(9, H, 100 + s);
            for (const d of [4, 8, 16, 32, 64]) { const x = Math.log2(d), y = Math.log2(C.structure(t, d)); sx += x; sy += y; sxx += x * x; sxy += x * y; k++; }
        }
        const slope = (k * sxy - sx * sy) / (k * sxx - sx * sx);
        ok(Math.abs(slope - 2 * H) < 0.25, 'H ' + H + ': slope ' + slope);
        slopes.push(slope);
    }
    const m = C.midpoint1d(10, 0.5, 1);
    ok(m.length === 1025 && m[0] === 0 && m[1024] === 0 && m.every(Number.isFinite), '1D');
    {
    // the post's string: averages of neighbours, and the coin moves them by 8, 4 and 2
    let line = [0, 0]; const coins = ['H', 'HT', 'THHT'], rounds = coins.map((c, r) => { const next = []; for (let i = 0; i + 1 < line.length; i++) next.push(line[i], (line[i] + line[i + 1]) / 2 + (c[i] === 'H' ? 1 : -1) * 8 / 2 ** r); next.push(line[line.length - 1]); return (line = next).join(' '); });
    ok(rounds.join() === '0 8 0,0 8 8 0 0,0 2 8 10 8 6 0 -2 0', 'the string ' + rounds);
    ok([1, 0.6, 0.3].map(H => Math.round(100 * 2 ** -H)).join() === '50,66,81' && (4 + 8 + 6 + 2) / 4 === 5 && (4 + 8 + 9) / 3 === 7, 'steps and the cloth');
    }
    return 'corners kept, every cell set, seeded, bounded by the sum of the amplitudes; the mean squared height difference grows like d^(2H): fitted exponents ' + slopes.map(s => s.toFixed(2)).join(', ') + ' for H = 0.3, 0.6, 0.9 (expected 0.6, 1.2, 1.8)';
};
