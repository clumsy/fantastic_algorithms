'use strict';
module.exports = (C, { R }) => {
    const ok = (cond, msg) => { if (!cond) throw new Error(msg); };
    // no false negatives, and the false-positive rate matches (1 - e^{-kn/m})^k
    for (const [m, k, n] of [[1000, 3, 100], [10000, 7, 1000], [4096, 4, 800]]) {
        const b = new C.Bloom(m, k), added = Array.from({ length: n }, (_, i) => 'in' + i + ':' + R(1e9));
        added.forEach(x => b.add(x));
        ok(added.every(x => b.has(x)), 'every added element is found');
        const trials = 50000; let fp = 0;
        for (let i = 0; i < trials; i++) if (b.has('out' + i)) fp++;
        const want = Math.pow(1 - Math.exp(-k * n / m), k), got = fp / trials;
        ok(Math.abs(got - want) < 4 * Math.sqrt(want * (1 - want) / trials) + 0.002, 'false positives ' + got + ' vs ' + want);
    }
    const p = C.positions('hello', 64, 5);
    ok(p.length === 5 && p.every(x => x >= 0 && x < 64) && C.positions('hello', 64, 5).join() === p.join(), 'positions are deterministic and in range');
    const b = new C.Bloom(9586, 7), n = 1000; for (let i = 0; i < n; i++) b.add('w' + i);
    let fp = 0; for (let i = 0; i < 100000; i++) if (b.has('x' + i)) fp++;
    {
    // the post's sixteen lamps
    const srt = w => C.positions(w, 16, 3).slice().sort((a, b) => a - b).join(), row = new C.Bloom(16, 3); ['dog', 'hen', 'rat'].forEach(w => row.add(w));
    ok(['dog', 'hen', 'rat', 'owl', 'yak'].map(srt).join('|') === '0,7,9|4,6,13|2,5,15|0,5,10|4,9,15', 'lamps');
    ok(!row.has('owl') && row.has('yak') && row.has('dog') && row.bits.reduce((x, y) => x + y, 0) === 9, 'owl and yak');
    const nothing = (m, k) => (1 - Math.exp(-k / m)) ** k; ok(nothing(5, 3).toFixed(2) === '0.09' && nothing(10, 7).toFixed(3) === '0.008' && nothing(15, 10).toFixed(4) === '0.0007' && nothing(20, 14).toFixed(5) === '0.00007', 'the table');
    }
    return '1,000 words in 9,586 bits with 7 hashes: ' + (fp / 1000).toFixed(2) + '% false positives (1% expected)';
};
