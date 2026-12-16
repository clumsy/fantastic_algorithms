// Named formulas and maths terms in the text (tools/formulas.py wraps them in <span class="formula" data-formula="TeX">
// or <span class="term" data-def="words with $maths$">): a dotted underline, and a click, Enter or Space opens a small
// box under the phrase with the formula, or the term's definition, typeset by MathJax.
// A second click, Escape, or a click anywhere else closes it. One box is open at a time.
(function () {
    var box = null, owner = null;

    function close() {
        if (!box) return;
        box.remove();
        if (owner) owner.setAttribute('aria-expanded', 'false');
        box = owner = null;
    }

    function place() {
        if (!box || !owner) return;
        var r = owner.getBoundingClientRect(), w = box.offsetWidth, margin = 8;
        var left = Math.min(Math.max(margin, r.left + window.scrollX + r.width / 2 - w / 2),
                            window.scrollX + document.documentElement.clientWidth - w - margin);
        box.style.left = Math.max(margin, left) + 'px';
        box.style.top = (r.bottom + window.scrollY + 6) + 'px';
    }

    function open(el) {
        close();
        owner = el;
        box = document.createElement('div');
        var def = el.getAttribute('data-def');
        box.className = 'formula-box' + (def ? ' term-box' : '');
        box.setAttribute('role', 'dialog');
        box.setAttribute('aria-label', el.textContent);
        box.textContent = def !== null ? def : '\\[' + el.getAttribute('data-formula') + '\\]';
        document.body.appendChild(box);
        el.setAttribute('aria-expanded', 'true');
        place();
        if (window.MathJax && MathJax.typesetPromise) MathJax.typesetPromise([box]).then(place).catch(function () { });
    }

    function toggle(el) { if (owner === el) close(); else open(el); }

    document.addEventListener('click', function (ev) {
        var el = ev.target.closest && ev.target.closest('.formula, .term');
        if (el) { ev.preventDefault(); toggle(el); return; }
        if (box && !box.contains(ev.target)) close();
    });
    document.addEventListener('keydown', function (ev) {
        if (ev.key === 'Escape' && box) { var o = owner; close(); if (o) o.focus(); return; }
        var el = ev.target.closest && ev.target.closest('.formula, .term');
        if (el && (ev.key === 'Enter' || ev.key === ' ')) { ev.preventDefault(); toggle(el); }
    });
    window.addEventListener('resize', place);
    document.addEventListener('readerchange', place);
})();
