'use strict';
module.exports = (C, { R }) => {
    const ok = (cond, msg) => { if (!cond) throw new Error(msg); };
    for (let t = 0; t < 80; t++) { const w = new C.TimingWheel(4, 3), due = new Map();
      for (let step = 0; step < 300; step++) { if (Math.random() < 0.3) { const d = 1 + R(Math.random() < 0.2 ? 200 : 40), id = w.start(d); due.set(id, w.now + d); }
        if (Math.random() < 0.05 && due.size) { const id = [...due.keys()][R(due.size)]; w.cancel(id); due.delete(id); }
        for (const id of w.tick()) { ok(due.get(id) === w.now, 'fires on time'); due.delete(id); }
        for (const [, tt] of due) ok(tt > w.now, 'nothing late'); } }
    {
    // the post's hotel: four slips at 47, and what happens until 283
    const porter = new C.TimingWheel(10, 3); for (let i = 0; i < 47; i++) porter.tick(); const guest = {}, diary = [];
    [['A', 2], ['B', 6], ['C', 28], ['D', 236]].forEach(([n, d]) => guest[porter.start(d)] = n);
    while (porter.now < 283) { const log = [], up = porter.tick(log); log.forEach(e => diary.push(porter.now + guest[e.id] + e.from + e.to)); up.forEach(k => diary.push(porter.now + guest[k])); }
    ok(diary.join() === '49A,50B10,53B,70C10,75C,200D21,280D10,283D', 'the night: ' + diary);
    }
};
