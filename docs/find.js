// Asks the questions of find.html one at a time. The tree is the page's own nested list (written by tools/finder.py);
// the answers so far are the URL's hash, #yny for yes, no, yes, so the back button works and a result can be linked.
(function () {
    document.addEventListener('DOMContentLoaded', function () {
        var box = document.getElementById('finder'), root = document.querySelector('.whole-tree > .ask');
        if (!box || !root) return;
        var child = function (e, sel) { return Array.prototype.filter.call(e.children, function (c) { return c.matches(sel); })[0]; };
        var question = function (ask) { return child(ask, 'summary').textContent; };
        var next = function (ask, answer) { return child(child(ask, answer === 'y' ? '.yes' : '.no'), '.ask, .answers'); };
        var isAnswer = function (e) { return e.classList.contains('answers'); };
        function count(e) {                          // different posts still possible
            var seen = {};
            e.querySelectorAll('a').forEach(function (a) { seen[a.getAttribute('href')] = true; });
            return Object.keys(seen).length;
        }
        function el(tag, cls, text) { var e = document.createElement(tag); if (cls) e.className = cls; if (text !== undefined) e.textContent = text; return e; }
        function path() { var m = /^#([yn]*)$/.exec(window.location.hash); return m ? m[1] : ''; }
        function link(to, text) { var a = el('a', null, text); a.href = '#' + to; return a; }

        var focus = false;                           // after the first answer, move the focus along for the keyboard
        function show() {
            var here = root, done = '', p = path(), trail = el('ol', 'trail');
            for (var i = 0; i < p.length && !isAnswer(here); i++) {
                var li = el('li');
                li.appendChild(link(done, question(here)));
                li.appendChild(el('b', null, p[i] === 'y' ? ' Yes' : ' No'));
                trail.appendChild(li);
                here = next(here, p[i]);
                done += p[i];
            }
            box.textContent = '';
            var head;
            if (isAnswer(here)) {
                head = el('p', 'asked', here.children.length === 1 ? 'Take a look at this one:' : 'Take a look at these:');
                box.appendChild(head);
                box.appendChild(here.cloneNode(true));
                var again = el('p', 'left');
                again.appendChild(link('', 'Start again'));
                box.appendChild(again);
            } else {
                head = el('p', 'asked', question(here));
                box.appendChild(head);
                var row = el('p', 'choices');
                [['y', 'Yes'], ['n', 'No']].forEach(function (c) {
                    var b = el('button', null, c[1]);
                    b.type = 'button';
                    b.addEventListener('click', function () { focus = true; window.location.hash = done + c[0]; });
                    row.appendChild(b);
                });
                box.appendChild(row);
                box.appendChild(el('p', 'left', count(here) + ' posts are still possible.'));
            }
            if (done) box.appendChild(trail);        // below, so that the buttons stay where they are
            head.tabIndex = -1;
            if (focus) head.focus({ preventScroll: true });
        }
        document.addEventListener('keydown', function (ev) {         // Y and N answer
            if (ev.ctrlKey || ev.metaKey || ev.altKey || /^(INPUT|SELECT|TEXTAREA)$/.test(ev.target.tagName)) return;
            var i = ['y', 'n'].indexOf(ev.key.toLowerCase()), b = box.querySelectorAll('.choices button')[i];
            if (b) b.click();
        });
        window.addEventListener('hashchange', show);
        show();
    });
})();
