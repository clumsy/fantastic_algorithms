// BEGIN core
// Lindenmayer systems (Lindenmayer, 1968): an axiom string and rewriting rules applied to every symbol at once,
// generation after generation, then read by a turtle (Prusinkiewicz): F and G draw a step forward, f moves
// without drawing, + and - turn by a fixed angle, [ and ] push and pop the turtle's state for branches; other
// symbols only steer the rewriting. A rule may list several right-hand sides with weights, chosen at random
// for each symbol (stochastic L-systems), which makes every plant different.
function rewrite(axiom, rules, n, rnd = Math.random) {
    let s = axiom;
    for (let g = 0; g < n; g++) {
        let out = '';
        for (const ch of s) {
            const r = rules[ch];
            if (r === undefined) out += ch;
            else if (typeof r === 'string') out += r;
            else {                             // [[weight, replacement], ...]
                let t = rnd() * r.reduce((a, [w]) => a + w, 0), k = 0;
                while (t >= r[k][0] && k < r.length - 1) { t -= r[k][0]; k++; }
                out += r[k][1];
            }
        }
        s = out;
    }
    return s;
}
function turtle(s, angleDeg, step = 1, startAngle = 90) {   // returns line segments [x1, y1, x2, y2, depth]
    const segs = [], stack = [], a = angleDeg * Math.PI / 180;
    let x = 0, y = 0, h = startAngle * Math.PI / 180, depth = 0;
    for (const ch of s) {
        if (ch === 'F' || ch === 'G') { const nx = x + step * Math.cos(h), ny = y + step * Math.sin(h); segs.push([x, y, nx, ny, depth]); x = nx; y = ny; }
        else if (ch === 'f') { x += step * Math.cos(h); y += step * Math.sin(h); }
        else if (ch === '+') h += a;
        else if (ch === '-') h -= a;
        else if (ch === '|') h += Math.PI;
        else if (ch === '[') { stack.push([x, y, h, depth]); depth++; }
        else if (ch === ']') [x, y, h, depth] = stack.pop();
    }
    return { segs, end: [x, y] };
}
const LSYSTEMS = {
    koch: { axiom: 'F--F--F', rules: { F: 'F+F--F+F' }, angle: 60, n: 4 },
    dragon: { axiom: 'FX', rules: { X: 'X+YF+', Y: '-FX-Y' }, angle: 90, n: 11 },
    hilbert: { axiom: 'A', rules: { A: '+BF-AFA-FB+', B: '-AF+BFB+FA-' }, angle: 90, n: 5 },
    arrowhead: { axiom: 'F', rules: { F: 'G-F-G', G: 'F+G+F' }, angle: 60, n: 7 },
    plant: { axiom: 'X', rules: { X: 'F+[[X]-X]-F[-FX]+X', F: 'FF' }, angle: 25, n: 6 },
    bush: { axiom: 'F', rules: { F: [[1, 'F[+F]F[-F]F'], [1, 'F[+F]F'], [1, 'F[-F]F']] }, angle: 25.7, n: 5 },
};
// END core
