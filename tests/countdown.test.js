'use strict';
module.exports = (C, { R }) => {
    const ok = (cond, msg) => { if (!cond) throw new Error(msg); };
    // brute force in Hutton's style: repeatedly replace two numbers by one combination
    const reach = nums => { const out = new Set(); const go = xs => { for (const x of xs) out.add(x); for (let i = 0; i < xs.length; i++) for (let j = 0; j < xs.length; j++) if (i !== j) { const a = xs[i], b = xs[j], rest = xs.filter((_, k) => k !== i && k !== j); const c = [a + b, a * b]; if (a > b) c.push(a - b); if (b > 1 && a % b === 0) c.push(a / b); for (const v of c) go(rest.concat(v)); } }; go(nums); return out; };
    for (let t = 0; t < 400; t++) {
        const nums = Array.from({ length: 1 + R(t < 300 ? 4 : 5) }, () => 1 + R(t % 2 ? 10 : 100)), target = 1 + R(500);
        const all = reach(nums), want = Math.min(...[...all].map(v => Math.abs(v - target)));
        const r = C.countdown(nums, target);
        ok(Math.abs(r.value - target) === want, 'closest ' + nums + ' -> ' + target + ': ' + r.value);
        ok(C.evaluate(r.expr) === r.value, 'expression ' + r.expr + ' = ' + r.value);
        const used = r.expr.match(/\d+/g).map(Number).sort((a, b) => a - b), pool = nums.slice().sort((a, b) => a - b);
        ok(used.every(u => { const i = pool.indexOf(u); if (i < 0) return false; pool.splice(i, 1); return true; }), 'each number at most once');
    }
    const st = { pairs: 0 }, r = C.countdown([25, 50, 75, 100, 3, 6], 952, st);
    ok(r.value === 952 && C.evaluate(r.expr) === 952, 'James Martin\'s game');
    {
    // the post's three numbers, and what all of them together make
    ok([...C.countdownValues([2, 3, 5])[7].keys()].sort((a, b) => a - b).join() === '1,4,5,6,7,9,10,11,13,16,17,21,25,30' && C.countdown([25, 50, 75, 100, 3, 6], 952).value === 952, 'two, three and five');
    }
    return '25 50 75 100 3 6 -> 952: ' + r.expr + ' (' + r.distinct.toLocaleString() + ' values over all subsets, ' + st.pairs.toLocaleString() + ' pairs combined)';
};
