// BEGIN core
// Ukkonen's algorithm: the suffix tree of a string in O(n) for a fixed alphabet. The tree holds
// every suffix as a path from the root, with edges labelled by substrings (stored as [start, end)
// into the text). It is built one character at a time. Leaves are "open": their edges end at the
// current end of the text, so extending them is free. The rest of the work is a pointer to the
// active point, the longest suffix not yet made explicit, and suffix links that jump from one
// internal node to the node for the same string minus its first character.
function suffixTree(text, onStep = null) {
    const s = text + '\u0000', n = s.length;     // a unique terminator makes every suffix a leaf
    const start = [-1], end = [-1], link = [0], next = [new Map()], leafEnd = { v: 0 };
    const isLeaf = [false];
    const node = (st, en, leaf) => { start.push(st); end.push(en); link.push(0); next.push(new Map()); isLeaf.push(leaf); return start.length - 1; };
    const len = v => (isLeaf[v] ? leafEnd.v : end[v]) - start[v];
    let activeNode = 0, activeEdge = 0, activeLen = 0, remaining = 0;
    for (let i = 0; i < n; i++) {
        leafEnd.v = i + 1; remaining++;
        let last = -1;
        while (remaining > 0) {
            if (activeLen === 0) activeEdge = i;
            const c = s[activeEdge];
            if (!next[activeNode].has(c)) {                       // rule 2: a new leaf from an explicit node
                next[activeNode].set(c, node(i, 0, true));
                if (last >= 0) { link[last] = activeNode; last = -1; }
            } else {
                const nx = next[activeNode].get(c);
                if (activeLen >= len(nx)) { activeEdge += len(nx); activeLen -= len(nx); activeNode = nx; continue; }   // walk down
                if (s[start[nx] + activeLen] === s[i]) {         // rule 3: already there; stop for this phase
                    if (last >= 0 && activeNode !== 0) { link[last] = activeNode; last = -1; }
                    activeLen++; break;
                }
                const split = node(start[nx], start[nx] + activeLen, false);   // rule 2 inside an edge: split it
                next[activeNode].set(c, split);
                next[split].set(s[i], node(i, 0, true));
                start[nx] += activeLen; next[split].set(s[start[nx]], nx);
                if (last >= 0) link[last] = split;
                last = split;
            }
            remaining--;
            if (activeNode === 0 && activeLen > 0) { activeLen--; activeEdge = i - remaining + 1; }
            else if (activeNode !== 0) activeNode = link[activeNode];
        }
        if (onStep) onStep({ i, remaining, activeNode, activeLen, nodes: start.length });
    }
    const T = { s, start, end: start.map((_, v) => isLeaf[v] ? n : end[v]), next, isLeaf };
    return T;
}

function contains(T, p) {                         // is p a substring? walk down from the root: O(|p|)
    let v = 0, k = 0;
    while (k < p.length) {
        const w = T.next[v].get(p[k]); if (w === undefined) return false;
        for (let j = T.start[w]; j < T.end[w] && k < p.length; j++, k++) if (T.s[j] !== p[k]) return false;
        v = w;
    }
    return true;
}

function countOccurrences(T, p) {                 // leaves below the end of p's path
    let v = 0, k = 0;
    while (k < p.length) {
        const w = T.next[v].get(p[k]); if (w === undefined) return 0;
        for (let j = T.start[w]; j < T.end[w] && k < p.length; j++, k++) if (T.s[j] !== p[k]) return 0;
        v = w;
    }
    let c = 0; const st = [v];
    while (st.length) { const x = st.pop(); if (T.isLeaf[x]) c++; else for (const y of T.next[x].values()) st.push(y); }
    return c;
}

function longestRepeat(T) {                       // the deepest internal node: the longest substring occurring twice
    let best = ''; const st = [[0, 0]];
    while (st.length) {
        const [v, depth] = st.pop();
        for (const w of T.next[v].values()) if (!T.isLeaf[w]) {
            const d = depth + T.end[w] - T.start[w];
            if (d > best.length) best = T.s.slice(T.end[w] - d, T.end[w]);
            st.push([w, d]);
        }
    }
    return best;
}

function distinctSubstrings(T) {                  // the total length of all edge labels, minus the terminator's
    let total = 0;
    for (let v = 1; v < T.start.length; v++) total += T.end[v] - T.start[v] - (T.isLeaf[v] ? 1 : 0);
    return total;
}
// END core
