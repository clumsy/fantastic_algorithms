'use strict';
module.exports = (C, { R }) => {
    const ok = (cond, msg) => { if (!cond) throw new Error(msg); };
    const servers = ['A', 'B', 'C', 'D', 'E'], keys = Array.from({ length: 20000 }, (_, i) => 'k' + i);
    const before = keys.map(k => C.owner(k, servers)), after = keys.map(k => C.owner(k, servers.filter(s => s !== 'C')));
    for (let i = 0; i < keys.length; i++) if (before[i] !== after[i]) ok(before[i] === 'C', 'only C keys move');
    const shares = servers.map(s => before.filter(o => o === s).length / keys.length); shares.forEach(x => ok(Math.abs(x - 0.2) < 0.02, 'balance'));
};
