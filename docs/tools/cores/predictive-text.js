// BEGIN core
// Predictive text: a trie of the vocabulary in which every node also stores the
// most frequent word below it, so the best completion of any prefix is a walk
// down the trie and nothing more. The same trie keyed by phone digits gives T9.
class Completer {
    constructor(words, key = c => c) {             // words: [[word, frequency]]
        this.root = Completer.node();
        this.key = key;
        for (const [w, f] of words) this.add(w, f);
    }
    static node() { return { kids: new Map(), best: null, bestFreq: -1, words: [] }; }
    add(word, freq) {
        let n = this.root;
        const offer = m => { if (freq > m.bestFreq || (freq === m.bestFreq && word < m.best)) { m.best = word; m.bestFreq = freq; } };
        offer(n);
        for (const c of word) {
            const k = this.key(c);
            if (!n.kids.has(k)) n.kids.set(k, Completer.node());
            n = n.kids.get(k);
            offer(n);                               // every node on the path may get a new best word
        }
        n.words.push([word, freq]);                 // with T9 keys several words can end at one node
    }
    find(prefix) {
        let n = this.root;
        for (const c of prefix) { n = n.kids.get(this.key(c)); if (!n) return null; }
        return n;
    }
    complete(prefix) { const n = this.find(prefix); return n ? n.best : null; }
    topK(prefix, k) {                               // the k most frequent words below the prefix
        const n = this.find(prefix), out = [];
        const go = m => { out.push(...m.words); for (const [, c] of m.kids) go(c); };
        if (n) go(n);
        return out.sort((a, b) => b[1] - a[1] || (a[0] < b[0] ? -1 : 1)).slice(0, k).map(x => x[0]);
    }
}

const T9 = { a: 2, b: 2, c: 2, d: 3, e: 3, f: 3, g: 4, h: 4, i: 4, j: 5, k: 5, l: 5, m: 6, n: 6, o: 6, p: 7, q: 7, r: 7, s: 7, t: 8, u: 8, v: 8, w: 9, x: 9, y: 9, z: 9 };
const t9key = c => String(T9[c] || c);
// END core
