'use strict';
module.exports = (C, { R }) => {
    const ok = (cond, msg) => { if (!cond) throw new Error(msg); };
    let se = 0, N = 0;
    for (let t = 0; t < 60; t++) { const A = new Set(), B = new Set(); for (let i = 0; i < 300; i++) { const x = 'w' + R(500); if (Math.random() < 0.7) A.add(x); if (Math.random() < 0.7) B.add(x); }
      se += (C.estimate(C.minhash(A, 128), C.minhash(B, 128)) - C.jaccard(A, B)) ** 2; N++; }
    ok(Math.sqrt(se / N) < 0.07, 'rms ' + Math.sqrt(se / N)); ok(Math.abs(C.candidateProbability(0.8, 20, 5) - 0.99965) < 1e-4, 'S-curve');
    {
    // the post's numbers: two shopping lists, one word changed in a sentence, and the drawers
    const fruit = [new Set(['apple', 'banana', 'cherry', 'date']), new Set(['banana', 'cherry', 'date', 'fig'])], fox = w => C.shingles('the quick brown fox ' + w + ' over the lazy dog');
    ok(C.jaccard(...fruit) === 0.6 && C.jaccard(fox('jumps'), fox('leaps')) === 0.4 && [0.3, 0.5, 0.8].map(s => (100 * C.candidateProbability(s, 20, 5)).toFixed(1)).join() === '4.7,47.0,100.0', 'lists and sentences');
    ok(Math.abs(C.estimate(C.minhash(fruit[0], 2000), C.minhash(fruit[1], 2000)) - 0.6) < 0.06, 'two thousand games');
    }
};
