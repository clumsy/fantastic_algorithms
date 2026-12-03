// BEGIN core
// Horn-SAT: clauses with at most one positive literal, i.e. rules
// "a and b and ... imply h" (or imply false). Start with everything false and
// fire rules whose bodies are all true; each fired rule makes its head true.
// A counter per rule makes this linear. The result is the smallest model, or
// null when some rule with head false fires.
function hornSat(nVars, rules) {                  // rules: [[body vars], head var or -1 for false]
    const missing = rules.map(([body]) => new Set(body).size), watch = Array.from({ length: nVars }, () => []);
    rules.forEach(([body], r) => new Set(body).forEach(v => watch[v].push(r)));
    const value = new Array(nVars).fill(false), queue = [];
    const fire = r => { const h = rules[r][1]; if (h < 0) return false; if (!value[h]) { value[h] = true; queue.push(h); } return true; };
    for (let r = 0; r < rules.length; r++) if (missing[r] === 0 && !fire(r)) return null;
    for (let i = 0; i < queue.length; i++) {
        for (const r of watch[queue[i]]) if (--missing[r] === 0 && !fire(r)) return null;
    }
    return value;
}
// END core
