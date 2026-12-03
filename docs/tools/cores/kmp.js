// BEGIN core
// Knuth-Morris-Pratt. pi[i] is the length of the longest proper prefix of
// p[0..i] that is also a suffix of it (a "border"); on a mismatch the search
// falls back along borders instead of re-reading the text.
function prefixFunction(p, stats = null) {
    const pi = new Array(p.length).fill(0);
    for (let i = 1, k = 0; i < p.length; i++) {
        while (k > 0 && p[i] !== p[k]) { k = pi[k - 1]; if (stats) stats.comparisons++; }   // fall back to a shorter border
        if (stats) stats.comparisons++;
        if (p[i] === p[k]) k++;
        pi[i] = k;
    }
    return pi;
}

function kmpSearch(text, p, stats = null) {
    if (!p.length) return [];
    const pi = prefixFunction(p), out = [];
    for (let i = 0, k = 0; i < text.length; i++) {
        while (k > 0 && text[i] !== p[k]) { k = pi[k - 1]; if (stats) stats.comparisons++; }
        if (stats) stats.comparisons++;
        if (text[i] === p[k]) k++;
        if (k === p.length) { out.push(i - p.length + 1); k = pi[k - 1]; }
    }
    return out;
}

// the same information as a DFA over an alphabet: next state for every (state, char)
function kmpAutomaton(p, alphabet) {
    const pi = prefixFunction(p), m = p.length, delta = [];
    for (let k = 0; k <= m; k++) {
        delta.push({});
        for (const c of alphabet) {
            if (k < m && p[k] === c) delta[k][c] = k + 1;
            else delta[k][c] = k === 0 ? 0 : delta[pi[k - 1]][c];
        }
    }
    return delta;
}
// the search again, recording every step for the step-through player
// (line numbers refer to the search pseudocode: 0 loop, 1 fall back, 2 match, 3 report;
// start is where the pattern sits under the text, k how many of its characters match)
function kmpSteps(text, p) {
    const pi = prefixFunction(p), frames = [], hits = [];
    let k = 0;
    for (let i = 0; i < text.length; i++) {
        frames.push({ line: 0, i, k, start: i - k, hits: hits.slice(), note: 'read text[' + i + '] = "' + text[i] + '" with ' + k + ' pattern characters matched' });
        while (k > 0 && text[i] !== p[k]) {
            const from = k; k = pi[k - 1];
            frames.push({ line: 1, i, k, start: i - k, from, hits: hits.slice(), note: '"' + text[i] + '" ≠ "' + p[from] + '": fall back from ' + from + ' to π[' + (from - 1) + '] = ' + k + ', shifting the pattern by ' + (from - k) });
        }
        if (text[i] === p[k]) { k++; frames.push({ line: 2, i, k, start: i - k + 1, hits: hits.slice(), note: '"' + text[i] + '" matches: ' + k + ' characters matched' }); }
        else frames.push({ line: 2, i, k, start: i, miss: true, hits: hits.slice(), note: '"' + text[i] + '" ≠ "' + p[0] + '": nothing matched, move on' });
        if (k === p.length) {
            hits.push(i - p.length + 1);
            const from = k; k = pi[k - 1];
            frames.push({ line: 3, i, k, start: i - k + 1, from, hits: hits.slice(), note: 'match at ' + (i - p.length + 1) + '; continue from π[' + (from - 1) + '] = ' + k });
        }
    }
    return { pi, frames, hits };
}
// END core
