'use strict';
module.exports = (C, { R }) => {
    const ok = (cond, msg) => { if (!cond) throw new Error(msg); };
    const servers = ['A', 'B', 'C', 'D', 'E'], keys = Array.from({ length: 20000 }, (_, i) => 'k' + i);
    const before = keys.map(k => C.owner(k, servers)), after = keys.map(k => C.owner(k, servers.filter(s => s !== 'C')));
    for (let i = 0; i < keys.length; i++) if (before[i] !== after[i]) ok(before[i] === 'C', 'only C keys move');
    const shares = servers.map(s => before.filter(o => o === s).length / keys.length); shares.forEach(x => ok(Math.abs(x - 0.2) < 0.02, 'balance'));
    {
    // the post's six coats: numbers, winners, and who moves when C closes
    const coats = 'Ann Cleo Eve Gina Hal Leo'.split(' '), four = ['A', 'B', 'C', 'D'], nums = coats.map(n => four.map(r => Math.floor(100 * C.score(n, r))).join('/'));
    ok(nums[0] === '56/42/19/47' && nums[5] === '57/0/97/28' && coats.map(n => C.owner(n, four)).join('') === 'ABDCAC' && coats.map(n => C.owner(n, ['A', 'B', 'D'])).join('') === 'ABDBAA' && coats.filter(n => C.hash32(n) % 4 !== C.hash32(n) % 3).length === 5, 'six coats ' + nums);
    }
};
