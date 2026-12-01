'use strict';
module.exports = (C, { R }) => {
    const ok = (cond, msg) => { if (!cond) throw new Error(msg); };
    for (let t = 0; t < 80; t++) { const w = new C.TimingWheel(4, 3), due = new Map();
      for (let step = 0; step < 300; step++) { if (Math.random() < 0.3) { const d = 1 + R(Math.random() < 0.2 ? 200 : 40), id = w.start(d); due.set(id, w.now + d); }
        if (Math.random() < 0.05 && due.size) { const id = [...due.keys()][R(due.size)]; w.cancel(id); due.delete(id); }
        for (const id of w.tick()) { ok(due.get(id) === w.now, 'fires on time'); due.delete(id); }
        for (const [, tt] of due) ok(tt > w.now, 'nothing late'); } }
};
