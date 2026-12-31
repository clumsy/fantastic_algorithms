'use strict';
module.exports = (C, { R }) => {
    const ok = (cond, msg) => { if (!cond) throw new Error(msg); };
    const valid = (a, less) => a.every((x, i) => i === 0 || !less(x, a[(i - 1) >> 1]));
    let ops = 0;
    // the post's six patients: how each one climbs, what happens when the first is called in, and the whole room at once
    const room = new C.BinaryHeap(), log = [];
    for (const x of [4, 2, 7, 1, 5, 6]) { room.trace = []; room.push(x); log.push((room.trace.length - 1) + ':' + room.a.join(' ')); }
    ok(log.join(', ') === '0:4, 1:2 4, 0:2 4 7, 2:1 2 7 4, 0:1 2 7 4 5, 1:1 2 6 4 5 7', 'six patients ' + log);
    ok(new C.BinaryHeap(undefined, [4, 2, 7, 1, 5, 6]).a.join(' ') === '1 2 6 4 5 7' && room.pop() === 1 && room.a.join(' ') === '2 4 6 7 5', 'called in, and all at once');
    // random pushes and pops against a sorted array
    for (let t = 0; t < 400; t++) {
        const h = new C.BinaryHeap(), ref = [];
        for (let s = 0; s < 200; s++) {
            if (R(3) || !ref.length) { const x = R(50); h.push(x); ref.push(x); }
            else { ref.sort((x, y) => x - y); ok(h.pop() === ref.shift(), 'pop is the minimum'); }
            ok(h.size === ref.length && valid(h.a, h.less), 'heap order');
            ok(!ref.length || h.peek() === Math.min(...ref), 'peek');
            ops++;
        }
    }
    // heapify, max-heap through less, pairs
    for (let t = 0; t < 300; t++) {
        const a = Array.from({ length: R(300) }, () => R(1000));
        const h = new C.BinaryHeap((x, y) => x > y, a);
        ok(valid(h.a, h.less), 'heapify gives a max-heap');
        const out = []; while (h.size) out.push(h.pop());
        ok(JSON.stringify(out) === JSON.stringify(a.slice().sort((x, y) => y - x)), 'drains in order');
        ok(JSON.stringify(C.heapsort(a.slice())) === JSON.stringify(a.slice().sort((x, y) => x - y)), 'heapsort');
        const k = 1 + R(20);
        ok(JSON.stringify(C.topK(a, k)) === JSON.stringify(a.slice().sort((x, y) => y - x).slice(0, k)), 'top k');
    }
    // indexed heap: decrease-key and remove against a brute-force map
    for (let t = 0; t < 300; t++) {
        const n = 1 + R(40), h = new C.IndexedHeap(n), ref = new Map();
        for (let s = 0; s < 300; s++) {
            const op = R(4), v = R(n);
            if (op < 2) { const k = R(100), lower = !ref.has(v) || k < ref.get(v); ok(h.insertOrDecrease(v, k) === lower, 'insertOrDecrease result'); if (lower) ref.set(v, k); }
            else if (op === 2 && ref.size) {
                const [u, k] = h.popMin(), best = Math.min(...ref.values());
                ok(k === best && ref.get(u) === k, 'popMin'); ref.delete(u);
            } else { h.remove(v); ref.delete(v); }
            ok(h.size === ref.size && h.h.every((u, i) => h.pos[u] === i && (i === 0 || h.key[h.h[(i - 1) >> 1]] <= h.key[u])), 'positions and order');
        }
    }
    // traced sift paths step from parent to child
    { const h = new C.BinaryHeap(); for (let i = 20; i > 0; i--) h.push(i); h.trace = []; h.push(0); const p = h.trace;
      ok(p[0] === 20 && p[p.length - 1] === 0 && p.every((v, i) => !i || v === (p[i - 1] - 1) >> 1), 'sift-up path ' + p); }
    // Floyd's heapify uses fewer than 2n comparisons; n pushes of increasing keys use n - 1, of decreasing ones about n log n
    const n = 1 << 16, inc = Array.from({ length: n }, (_, i) => i), dec = inc.slice().reverse(), rnd = Array.from({ length: n }, () => R(1e9));
    const fh = C.heapifyComparisons(dec), fr = C.heapifyComparisons(rnd);
    ok(fh < 2 * n && fr < 2 * n, 'heapify linear ' + fh + ' ' + fr);
    const pd = C.pushComparisons(dec);
    ok(C.pushComparisons(inc) === n - 1 && pd > 13 * n, 'pushes ' + pd);
    return 'push, pop and peek equal a sorted array over ' + ops + ' random operations; heapify, max-heaps, heapsort and top k checked on 300 arrays; decrease-key and remove in the indexed heap against a map; heapify of 65,536 keys in decreasing order used ' + fh + ' comparisons (random order ' + fr + ', both under 2n), against ' + pd + ' for pushing them one by one';
};
