'use strict';
module.exports = (C, { R }) => {
    const ok = (cond, msg) => { if (!cond) throw new Error(msg); };
    const perms = n => { if (n === 0) return [[]]; const out = []; for (const p of perms(n - 1)) for (let k = 0; k <= p.length; k++) out.push([...p.slice(0, k), n - 1, ...p.slice(k)]); return out; };
    const shuffle = a => { a = a.slice(); for (let i = a.length - 1; i > 0; i--) { const j = R(i + 1); [a[i], a[j]] = [a[j], a[i]]; } return a; };
    const rank = (prefs, i, h) => prefs[i].indexOf(h);        // lower is better
    // the core: allocations no coalition can block by trading its own items among itself
    const blocked = (prefs, alloc) => {
        const n = prefs.length;
        for (let S = 1; S < 1 << n; S++) {
            const mem = [...Array(n).keys()].filter(i => S >> i & 1);
            for (const p of perms(mem.length)) {
                const b = mem.map((_, k) => mem[p[k]]);           // member k gets member p[k]'s item
                if (mem.every((i, k) => rank(prefs, i, b[k]) <= rank(prefs, i, alloc[i])) && mem.some((i, k) => rank(prefs, i, b[k]) < rank(prefs, i, alloc[i]))) return true;
            }
        }
        return false;
    };
    let count = 0, lies = 0;
    for (let t = 0; t < 120; t++) {
        const n = 1 + R(5), prefs = Array.from({ length: n }, () => shuffle([...Array(n).keys()]));
        const { got } = C.topTradingCycles(prefs);
        ok([...got].sort((a, b) => a - b).every((h, i) => h === i), 'a permutation');
        ok(got.every((h, i) => rank(prefs, i, h) <= rank(prefs, i, i)), 'individually rational');
        ok(!blocked(prefs, got), 'in the core');
        const core = perms(n).filter(a => !blocked(prefs, a));
        ok(core.length === 1 && core[0].every((h, i) => h === got[i]), 'the unique core allocation');
        // strategy-proof: no agent gets a better item by reporting any other ranking
        for (let i = 0; i < n; i++) for (const lie of perms(n)) {
            const p2 = prefs.slice(); p2[i] = lie;
            ok(rank(prefs, i, C.topTradingCycles(p2).got[i]) >= rank(prefs, i, got[i]), 'manipulable');
            lies++;
        }
        count++;
    }
    // a large market runs fast and gives a permutation
    const n = 2000, prefs = Array.from({ length: n }, () => shuffle([...Array(n).keys()])), t0 = Date.now(), big = C.topTradingCycles(prefs), ms = Date.now() - t0;
    ok(new Set(big.got).size === n, 'large');
    {
    // the post's six rooms: Ann and Cleo swap and Eve stays, then Bob, Dan and Finn in a ring
    const who = 'Ann Bob Cleo Dan Eve Finn'.split(' '), lists = ['Cleo Bob Ann Dan Eve Finn', 'Ann Dan Cleo Bob Eve Finn', 'Ann Finn Cleo Bob Dan Eve', 'Cleo Finn Eve Bob Dan Ann', 'Eve Ann Bob Cleo Dan Finn', 'Ann Bob Cleo Eve Dan Finn'].map(l => l.split(' ').map(x => who.indexOf(x)));
    const res = C.topTradingCycles(lists);
    ok(res.got.map(i => who[i]).join(' ') === 'Cleo Dan Ann Finn Eve Bob' && res.rounds.length === 2, 'six rooms ' + res.got);
    // whatever Finn says, Ann and Cleo swap
    for (let k = 0; k < 6; k++) { const L = lists.slice(); L[5] = [k, ...lists[5].filter(x => x !== k)]; const g = C.topTradingCycles(L).got; ok(g[0] === 2 && g[2] === 0 && lists[5].indexOf(g[5]) >= 1, 'Finn says ' + k); }
    }
    return 'on ' + count + ' random markets of up to 5 agents: a permutation, individually rational, and the unique allocation in the core by brute force over all coalitions; no agent gained by any of ' + lies + ' misreports; 2,000 agents in ' + ms + ' ms, ' + big.rounds.length + ' rounds';
};
