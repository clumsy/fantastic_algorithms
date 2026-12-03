// BEGIN core
// Aho-Corasick: all occurrences of many patterns in one pass over the text.
// A trie of the patterns plus, for every node, a failure link to the longest
// proper suffix of its string that is also in the trie, and an output link to
// the nearest pattern among those suffixes.
class AhoCorasick {
    constructor(patterns) {
        this.next = [new Map()]; this.fail = [0]; this.out = [0]; this.word = [-1]; this.depth = [0];
        this.patterns = patterns;
        patterns.forEach((p, i) => {
            let v = 0;
            for (const c of p) {
                if (!this.next[v].has(c)) {
                    this.next[v].set(c, this.next.length);
                    this.next.push(new Map()); this.fail.push(0); this.out.push(0); this.word.push(-1); this.depth.push(this.depth[v] + 1);
                }
                v = this.next[v].get(c);
            }
            if (this.word[v] === -1) this.word[v] = i;     // duplicates report the first copy
        });
        // breadth-first, so every shorter string's links are ready
        const queue = [];
        for (const [, u] of this.next[0]) queue.push(u);
        for (let qi = 0; qi < queue.length; qi++) {
            const v = queue[qi];
            for (const [c, u] of this.next[v]) {
                let f = this.fail[v];
                while (f && !this.next[f].has(c)) f = this.fail[f];
                this.fail[u] = this.next[f].has(c) && this.next[f].get(c) !== u ? this.next[f].get(c) : 0;
                const fu = this.fail[u];
                this.out[u] = this.word[fu] !== -1 ? fu : this.out[fu];   // nearest pattern on the failure chain
                queue.push(u);
            }
        }
    }

    step(v, c) {                                       // follow failure links until c can be read
        while (v && !this.next[v].has(c)) v = this.fail[v];
        return this.next[v].has(c) ? this.next[v].get(c) : 0;
    }

    // every (end position, pattern index) in the text, in order of end position
    search(text, trace = null) {
        const hits = [];
        let v = 0, i = 0;
        for (const c of text) {
            v = this.step(v, c);
            for (let u = this.word[v] !== -1 ? v : this.out[v]; u; u = this.out[u]) {
                hits.push([i, this.word[u]]);
            }
            if (trace) trace.push(v);
            i++;
        }
        return hits;
    }
}
// END core
