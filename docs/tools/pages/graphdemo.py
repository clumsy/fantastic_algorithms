"""Shared JS for small graph demos: parse an edge list and draw a circular layout."""
GRAPH_JS = r'''
function gdParse(text, weighted) {                 // "a b [w]" per line or comma; returns names, edges [u, v, w]
    const names = [], id = {}, E = [];
    const vid = s => { if (!(s in id)) { id[s] = names.length; names.push(s); } return id[s]; };
    text.split(/[\n,]+/).map(s => s.trim().split(/\s+/)).forEach(p => {
        if (p.length === 1 && p[0]) vid(p[0]);
        else if (p.length >= 2) E.push([vid(p[0]), vid(p[1]), weighted && p.length > 2 ? Number(p[2]) : 1]);
    });
    return { names, E };
}
function gdDraw(names, E, opts) {                  // opts: { directed, edgeColor(i), edgeDash(i), edgeLabel(i), nodeStroke(v), nodeFill(v) }
    const n = names.length, W = 420, cx = W / 2, cy = 190, R = 150, r = 15;
    const P = names.map((_, i) => [cx + R * Math.cos(2 * Math.PI * i / Math.max(1, n) - Math.PI / 2), cy + R * Math.sin(2 * Math.PI * i / Math.max(1, n) - Math.PI / 2)]);
    let svg = '<svg viewBox="0 0 ' + W + ' 380" width="60%" xmlns="http://www.w3.org/2000/svg" font-family="Times, serif"><defs>';
    ['black', 'gray', 'red', 'blue', 'darkgreen', 'darkorange', 'purple', 'teal', 'brown', 'magenta', 'navy'].forEach(c => svg += '<marker id="gd-' + c + '" viewBox="0 0 10 10" refX="10" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0,0 L10,5 L0,10 z" fill="' + c + '"/></marker>');
    svg += '</defs>';
    const seen = {};
    E.forEach(([u, v], i) => {
        const col = opts.edgeColor ? opts.edgeColor(i) : 'black', dash = opts.edgeDash && opts.edgeDash(i) ? ' stroke-dasharray="5 3"' : '';
        const lab = opts.edgeLabel ? opts.edgeLabel(i) : '';
        if (u === v) {
            const [x, y] = P[u], dx = (x - cx) / R, dy = (y - cy) / R;
            svg += '<circle cx="' + (x + dx * 24) + '" cy="' + (y + dy * 24) + '" r="10" fill="none" stroke="' + col + '"' + dash + '/>';
            if (lab !== '') svg += '<text x="' + (x + dx * 44) + '" y="' + (y + dy * 44 + 4) + '" text-anchor="middle" font-size="12" fill="' + col + '">' + lab + '</text>';
            return;
        }
        const key = Math.min(u, v) + '-' + Math.max(u, v), k = seen[key] = (seen[key] || 0) + 1;
        const [x1, y1] = P[u], [x2, y2] = P[v], d = Math.hypot(x2 - x1, y2 - y1), ux = (x2 - x1) / d, uy = (y2 - y1) / d;
        const bend = (k - 1) * 18 * (k % 2 ? 1 : -1) + (opts.directed && E.some(([a, b]) => a === v && b === u) ? 12 : 0);
        const mx = (x1 + x2) / 2 - uy * bend, my = (y1 + y2) / 2 + ux * bend;
        const sx = x1 + ux * r, sy = y1 + uy * r, ex = x2 - ux * r, ey = y2 - uy * r;
        svg += '<path d="M' + sx + ',' + sy + ' Q' + mx + ',' + my + ' ' + ex + ',' + ey + '" fill="none" stroke="' + col + '" stroke-width="' + (col === 'black' || col === 'gray' ? 1 : 2) + '"' + dash + (opts.directed ? ' marker-end="url(#gd-' + col + ')"' : '') + '/>';
        if (lab !== '') svg += '<text x="' + (mx - uy * 8) + '" y="' + (my + ux * 8 + 4) + '" text-anchor="middle" font-size="12" fill="' + col + '">' + lab + '</text>';
    });
    names.forEach((s, i) => svg += '<circle cx="' + P[i][0] + '" cy="' + P[i][1] + '" r="' + r + '" fill="' + (opts.nodeFill ? opts.nodeFill(i) : 'white') + '" stroke="' + (opts.nodeStroke ? opts.nodeStroke(i) : 'black') + '" stroke-width="' + (opts.nodeStroke && opts.nodeStroke(i) !== 'black' ? 2.5 : 1) + '"/><text x="' + P[i][0] + '" y="' + (P[i][1] + 4) + '" text-anchor="middle" font-size="12">' + escapeHtml(s) + '</text>');
    return svg + '</svg>';
}
const GD_PALETTE = ['blue', 'darkgreen', 'darkorange', 'purple', 'teal', 'brown', 'magenta', 'navy'];
'''
