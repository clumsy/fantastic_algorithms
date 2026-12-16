// Named formulas and maths terms in the text (tools/formulas.py wraps them in <span class="formula" data-formula="TeX">
// or <span class="term" data-def="words with $maths$">): a dotted underline, and a click, Enter or Space opens a small
// box under the phrase with the formula, or the term's definition, typeset by MathJax; data-where says what the
// formula's symbols are and data-aka adds its other names. A second click, Escape, or a click anywhere else closes it. One box is open at a time.
// With a mouse (hover: hover), resting on the phrase for a moment opens the box too, and moving away closes it again
// unless it was opened, or pinned, by a click.
(function () {
    var box = null, owner = null, pinned = false, timer = null;
    var hover = window.matchMedia && window.matchMedia('(hover: hover) and (pointer: fine)').matches;

    function close() {
        clearTimeout(timer);
        if (!box) return;
        box.remove();
        if (owner) owner.setAttribute('aria-expanded', 'false');
        box = owner = null; pinned = false;
    }

    function place() {
        if (!box || !owner) return;
        var r = owner.getBoundingClientRect(), w = box.offsetWidth, margin = 8;
        var left = Math.min(Math.max(margin, r.left + window.scrollX + r.width / 2 - w / 2),
                            window.scrollX + document.documentElement.clientWidth - w - margin);
        box.style.left = Math.max(margin, left) + 'px';
        box.style.top = (r.bottom + window.scrollY + 6) + 'px';
    }

    function open(el, pin) {
        close();
        owner = el; pinned = pin;
        box = document.createElement('div');
        var def = el.getAttribute('data-def'), aka = el.getAttribute('data-aka');
        box.className = 'formula-box' + (def !== null ? ' term-box' : '');
        box.setAttribute('role', 'dialog');
        box.setAttribute('aria-label', el.textContent);
        box.textContent = def !== null ? def : '\\[' + el.getAttribute('data-formula') + '\\]';
        var where = el.getAttribute('data-where');
        if (where) {                                   // what the formula's symbols are, in words with $maths$
            var w = document.createElement('div');
            w.className = 'formula-where';
            w.textContent = where;
            box.appendChild(w);
        }
        if (aka) {
            var p = document.createElement('div');
            p.className = 'formula-aka';
            p.textContent = 'Also called ' + aka + '.';
            box.appendChild(p);
        }
        document.body.appendChild(box);
        el.setAttribute('aria-expanded', 'true');
        place();
        if (window.MathJax && MathJax.typesetPromise) MathJax.typesetPromise([box]).then(place).catch(function () { });
    }

    function toggle(el) {
        if (owner === el && !pinned) { pinned = true; return; }    // opened by hovering: a click keeps it open
        if (owner === el) close(); else open(el, true);
    }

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
    if (hover) {
        // mouseover and mouseout bubble, so one listener covers every phrase; moving into the box keeps it open
        document.addEventListener('mouseover', function (ev) {
            var el = ev.target.closest && ev.target.closest('.formula, .term');
            if (el && el !== owner) { clearTimeout(timer); timer = setTimeout(function () { if (!pinned) open(el, false); }, 300); }
            else if (el || (box && box.contains(ev.target))) clearTimeout(timer);
        });
        document.addEventListener('mouseout', function (ev) {
            var el = ev.target.closest && ev.target.closest('.formula, .term'), to = ev.relatedTarget;
            if (!el && !(box && box.contains(ev.target))) return;
            if (to && ((owner && owner.contains(to)) || (box && box.contains(to)) || (el && el.contains(to)))) return;
            clearTimeout(timer);
            if (box && !pinned) timer = setTimeout(close, 300);
        });
    }
    window.addEventListener('resize', place);
    document.addEventListener('readerchange', place);
})();
