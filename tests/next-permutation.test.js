'use strict';
module.exports = (C, { R }) => {
    const ok = (cond, msg) => { if (!cond) throw new Error(msg); };
    for (let t = 0; t < 200; t++) {
        const items = Array.from({ length: R(7) }, () => R(4));
        const got = [...C.permutations(items)].map(p => p.join(','));
        const all = new Set(); const go = (rest, acc) => { if (!rest.length) { all.add(acc.join(',')); return; } rest.forEach((x, i) => go([...rest.slice(0, i), ...rest.slice(i + 1)], [...acc, x])); };
        go(items, []);
        const want = [...all].sort((a, b) => { const x = a ? a.split(',').map(Number) : [], y = b ? b.split(',').map(Number) : []; for (let i = 0; i < x.length; i++) if (x[i] !== y[i]) return x[i] - y[i]; return 0; });
        ok(got.join('|') === want.join('|'), 'all distinct arrangements in order for ' + items);
    }
    const a = [1, 2, 3]; ok(C.nextPermutation(a) && a.join() === '1,3,2', 'next');
    const b = [3, 2, 1]; ok(!C.nextPermutation(b) && b.join() === '1,2,3', 'wraps');
    let count = 0; for (const p of C.permutations('mississippi'.split(''))) count++;
    {
    // the post's numbers, and how long the falling tail is on average
    const step = s => { const a = [...s]; C.nextPermutation(a); return a.join(''); };
    ok(step('13542') === '14235' && step('213') === '231' && step('321') === '123' && [...C.permutations([...'123'])].map(p => p.join('')).join() === '123,132,213,231,312,321', 'next numbers');
    let tail = 0, all = 0; for (const p of C.permutations([...'1234567'])) { let k = 1; while (k < 7 && p[6 - k] > p[7 - k]) k++; tail += k; all++; } ok(all === 5040 && tail / all < 1.8, 'tail ' + tail / all);
    }
    return 'distinct arrangements of "mississippi": ' + count;
};
