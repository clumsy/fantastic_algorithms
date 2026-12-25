// Finding a post by its name: the search behind the box, and the box itself, whose list opens with the first letter and
// holds only what fits. Used by quiz.js (type the name) and map.js (choose a post).
(function () {
    // BEGIN core
    function plain(text) { return text.toLowerCase().normalize('NFD').replace(/[\u0300-\u036f]/g, '').replace(/[\u2019']/g, '').replace(/[^a-z0-9]+/g, ' ').trim(); }

    // the posts whose names hold every typed word at the start of a word; those whose title begins with the text come first.
    // posts: window.POSTS, with the titles and the other names (uses.py)
    function find(posts, text, limit) {
        var typed = plain(text), names = posts.names || {};
        if (!typed) return [];
        var hits = Object.keys(posts.titles).map(function (s) {
            var title = plain(posts.titles[s]), all = ' ' + title + ' ' + plain(s) + ' ' + plain(names[s] || '');
            var ok = typed.split(' ').every(function (w) { return all.indexOf(' ' + w) !== -1; });
            var inTitle = typed.split(' ').every(function (w) { return (' ' + title).indexOf(' ' + w) !== -1; });
            return { slug: s, title: posts.titles[s], rank: !ok ? -1 : title.indexOf(typed) === 0 ? 0 : inTitle ? 1 : 2 };
        }).filter(function (h) { return h.rank >= 0; });
        hits.sort(function (a, b) { return a.rank - b.rank || (a.title < b.title ? -1 : 1); });
        return hits.slice(0, limit).map(function (h) { return h.slug; });
    }
    // END core

    if (typeof module !== 'undefined' && module.exports) { module.exports = { find: find }; return; }

    // opts: id (of the list), label (for screen readers), placeholder, choose(slug)
    function box(opts) {
        var el = window.Progress.el, POSTS = window.POSTS;
        var wrap = el('div', 'finder-box'), input = el('input'), list = el('ul'), hits = [], at = -1;
        input.type = 'text';
        input.autocomplete = 'off';
        input.spellcheck = false;
        input.placeholder = opts.placeholder;
        input.setAttribute('role', 'combobox');
        input.setAttribute('aria-label', opts.label);
        input.setAttribute('aria-autocomplete', 'list');
        input.setAttribute('aria-controls', opts.id);
        list.id = opts.id;
        list.setAttribute('role', 'listbox');
        list.setAttribute('aria-label', 'Matching posts');
        function open(yes) { list.hidden = !yes; input.setAttribute('aria-expanded', String(yes)); if (!yes) go(-1); }
        function go(i) {
            at = i;
            Array.prototype.forEach.call(list.children, function (li, k) { li.setAttribute('aria-selected', String(k === i)); });
            if (i >= 0) { input.setAttribute('aria-activedescendant', opts.id + '-' + i); list.children[i].scrollIntoView({ block: 'nearest' }); }
            else input.removeAttribute('aria-activedescendant');
        }
        input.addEventListener('input', function () {
            hits = find(POSTS, input.value, 8);
            list.textContent = '';
            hits.forEach(function (s, i) {
                var li = el('li', null, POSTS.titles[s]);
                li.id = opts.id + '-' + i;
                li.setAttribute('role', 'option');
                li.addEventListener('mousedown', function (ev) { ev.preventDefault(); });      // keep the focus in the box
                li.addEventListener('click', function () { opts.choose(s); });
                list.appendChild(li);
            });
            if (!hits.length && input.value.trim()) { var none = el('li', 'none', 'No post has this name'); none.setAttribute('role', 'presentation'); list.appendChild(none); }
            open(!!list.firstChild);
            go(-1);
        });
        input.addEventListener('keydown', function (ev) {
            if (ev.isComposing) return;
            if ((ev.key === 'ArrowDown' || ev.key === 'ArrowUp') && hits.length) {
                ev.preventDefault();
                if (list.hidden) open(true);
                go(ev.key === 'ArrowDown' ? (at + 1) % hits.length : (at <= 0 ? hits.length : at) - 1);
            } else if (ev.key === 'Enter' && !list.hidden && (at >= 0 || hits.length === 1)) {
                ev.preventDefault();
                opts.choose(hits[Math.max(at, 0)]);
            } else if (ev.key === 'Escape') open(false);
        });
        input.addEventListener('blur', function () { open(false); });
        input.addEventListener('focus', function () { if (list.firstChild) open(true); });
        wrap.appendChild(input);
        wrap.appendChild(list);
        open(false);
        return wrap;
    }
    window.Names = { find: find, box: box };
})();
