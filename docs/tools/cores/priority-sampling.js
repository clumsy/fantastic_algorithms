// BEGIN core
// Priority sampling (Duffield, Lund and Thorup): give item i the priority
// w_i / u_i with u_i uniform in (0, 1], keep the k highest priorities, and let tau
// be the (k+1)-th highest. Each kept item stands for max(w_i, tau); the estimate
// of any subset's total weight is unbiased.
function prioritySample(items, k) {             // items: [{ key, w }], w > 0
    const scored = items.map(it => ({ key: it.key, w: it.w, q: it.w / (1 - Math.random()) }));
    scored.sort((a, b) => b.q - a.q);
    const tau = scored.length > k ? scored[k].q : 0;
    const sample = scored.slice(0, k).map(it => ({ key: it.key, w: it.w, q: it.q, est: Math.max(it.w, tau) }));
    return { sample, tau };
}

function subsetEstimate(result, pred) {         // estimated total weight of the items with pred(key)
    let s = 0;
    for (const it of result.sample) if (pred(it.key)) s += it.est;
    return s;
}

// one-pass version with a min-heap of the k + 1 highest priorities
function prioritySampleStream(stream, k) {
    const heap = [];                            // min-heap on q, holds at most k + 1 items
    const less = (a, b) => heap[a].q < heap[b].q;
    const swap = (a, b) => { [heap[a], heap[b]] = [heap[b], heap[a]]; };
    const up = i => { while (i > 0) { const p = (i - 1) >> 1; if (!less(i, p)) break; swap(i, p); i = p; } };
    const down = i => { for (;;) { let m = i; const l = 2 * i + 1, r = l + 1; if (l < heap.length && less(l, m)) m = l; if (r < heap.length && less(r, m)) m = r; if (m === i) return; swap(i, m); i = m; } };
    for (const it of stream) {
        const q = it.w / (1 - Math.random());
        if (heap.length < k + 1) { heap.push({ key: it.key, w: it.w, q }); up(heap.length - 1); }
        else if (q > heap[0].q) { heap[0] = { key: it.key, w: it.w, q }; down(0); }
    }
    if (heap.length <= k) return { sample: heap.map(it => ({ ...it, est: it.w })), tau: 0 };
    const tau = heap[0].q;
    return { sample: heap.slice(1).map(it => ({ ...it, est: Math.max(it.w, tau) })), tau };
}
// END core
