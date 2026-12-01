'use strict';
module.exports = (C, { R }) => {
    const ok = (cond, msg) => { if (!cond) throw new Error(msg); };
    for (let t = 0; t < 10; t++) { const keys = Array.from({ length: 1 + R(5000) }, (_, i) => t + '-' + i), h = new C.BBHash(keys, 2);
      const seen = new Set(keys.map(k => h.lookup(k))); ok(seen.size === keys.length && Math.min(...seen) === 0 && Math.max(...seen) === keys.length - 1, 'minimal perfect'); }
};
