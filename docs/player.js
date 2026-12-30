// Step-through player shared by the posts: shows one frame of an algorithm's run
// at a time, with the pseudocode line that produced it highlighted.
//   new Player(element, { code: [lines], frames: [{ line, note, ... }], draw: (frame, index) => html })
// Controls: first, back, play/pause, forward, last, a position slider and a speed
// menu; the left and right arrow keys step while the player has focus.
// With ask: (frame, next, player) => null or { q, a: [answers], right: index, why } there is a switch "ask me what comes next":
// it goes to the next step for which ask has a question and asks it, and a button leads on to the one after it. Stepping and
// playing stop at the questions too. A click on an answer, or its number on the keyboard,
// takes the step and says whether it was right, with why if it wasn't; going forward again shows the step without a guess. After
// three right answers in a row to one kind of question (kind, if a demo has several) it isn't asked any more. Whether the reader
// wants to guess is remembered for all posts. Player.choices builds an answer list from numbers.
(function () {
    function el(tag, cls, text) { var e = document.createElement(tag); if (cls) e.className = cls; if (text !== undefined) e.textContent = text; return e; }

    function Player(root, opts) {
        this.root = root; this.opts = opts; this.i = 0; this.timer = null;
        root.classList.add('player');
        root.tabIndex = 0;
        root.innerHTML = '';
        var bar = el('div', 'player-controls'), self = this;
        var btn = function (label, title, fn) { var b = el('button', null, label); b.type = 'button'; b.title = title; b.setAttribute('aria-label', title); b.addEventListener('click', fn); bar.appendChild(b); return b; };
        btn('⏮', 'First step', function () { self.go(0); });
        btn('◀', 'Previous step', function () { self.go(self.i - 1); });
        this.playBtn = btn('▶', 'Play', function () { self.toggle(); });
        btn('▶|', 'Next step', function () { self.forward(); });
        btn('⏭', 'Last step', function () { self.go(self.frames().length - 1); });
        this.slider = el('input'); this.slider.type = 'range'; this.slider.min = 0; this.slider.setAttribute('aria-label', 'Step');
        this.slider.addEventListener('input', function () { self.go(Number(self.slider.value)); });
        bar.appendChild(this.slider);
        this.count = el('span', 'player-count'); bar.appendChild(this.count);
        this.speed = el('select'); this.speed.setAttribute('aria-label', 'Speed');
        [['slow', 1200], ['normal', 600], ['fast', 200]].forEach(function (s) { var o = el('option', null, s[0]); o.value = s[1]; if (s[1] === 600) o.selected = true; self.speed.appendChild(o); });
        this.speed.addEventListener('change', function () { if (self.timer) { self.stop(); self.toggle(); } });
        bar.appendChild(this.speed);
        if (opts.ask) {
            var label = el('label', 'player-guess'); this.guess = el('input'); this.guess.type = 'checkbox';
            try { this.guess.checked = localStorage.getItem('guess') === '1'; } catch (e) { }
            this.guess.addEventListener('change', function () { try { localStorage.setItem('guess', self.guess.checked ? '1' : '0'); } catch (e) { } self.stop(); if (!self.guess.checked) { self.close(); return; } self.score.row = {}; if (self.next() < 0) self.go(0); self.jump(); });
            label.appendChild(this.guess); label.appendChild(document.createTextNode(' ask me what comes next')); bar.appendChild(label);
        }
        var body = el('div', 'player-body');
        this.view = el('div', 'player-view');
        this.code = el('pre', 'player-code');
        body.appendChild(this.view); body.appendChild(this.code);
        this.note = el('p', 'player-note');
        this.askBox = el('div', 'player-ask'); this.askBox.hidden = true; this.askBox.setAttribute('role', 'group'); this.askBox.setAttribute('aria-live', 'polite');
        root.appendChild(bar); root.appendChild(body); root.appendChild(this.note); root.appendChild(this.askBox);
        root.addEventListener('keydown', function (ev) {
            if (ev.target.tagName === 'INPUT' && ev.target.type !== 'range' && ev.target.type !== 'checkbox') return;
            if (self.asked && ev.key >= '1' && ev.key <= String(self.asked.a.length)) { self.answer(Number(ev.key) - 1); ev.preventDefault(); }
            else if (ev.key === 'ArrowRight') { self.forward(); ev.preventDefault(); }
            else if (ev.key === 'ArrowLeft') { self.go(self.i - 1); ev.preventDefault(); }
            else if (ev.key === ' ' && ev.target === root) { self.toggle(); ev.preventDefault(); }
        });
        this.setCode(opts.code);
        this.load(opts.frames);
    }
    Player.prototype.frames = function () { return this.opts.frames; };
    Player.prototype.setCode = function (lines) {
        this.code.innerHTML = '';
        this.lines = lines.map(function (l) { var s = el('span', 'player-line', l); return s; });
        var code = this.code;
        this.lines.forEach(function (s) { code.appendChild(s); code.appendChild(document.createTextNode('\n')); });
    };
    Player.prototype.load = function (frames) {        // new frames, e.g. after the input changed
        this.stop();
        this.opts.frames = frames;
        this.slider.max = Math.max(0, frames.length - 1);
        this.score = { right: 0, all: 0, row: {} };
        this.go(0);
    };
    Player.prototype.go = function (i) {
        var f = this.opts.frames;
        if (!f.length) return;
        this.close();
        this.i = Math.max(0, Math.min(f.length - 1, i));
        var fr = f[this.i];
        this.view.innerHTML = this.opts.draw(fr, this.i);
        for (var k = 0; k < this.lines.length; k++) this.lines[k].classList.toggle('current', k === fr.line);
        this.note.innerHTML = fr.note || '';
        this.slider.value = this.i;
        this.count.textContent = (this.i + 1) + ' / ' + f.length;
        if (this.i === f.length - 1) this.stop();
        this.offer();
    };
    Player.prototype.forward = function () {            // one step, with a question before it if the reader wants to guess
        var f = this.opts.frames, playing = !!this.timer, self = this;
        if (this.asked || !this.guess || !this.guess.checked || this.i >= f.length - 1) { this.go(this.i + 1); return; }
        var ask = this.question(this.i);
        if (!ask) { this.go(this.i + 1); return; }
        this.stop();
        this.asked = ask; this.resume = playing;
        this.askBox.innerHTML = '';
        var q = el('p'); q.innerHTML = ask.q; this.askBox.appendChild(q);
        ask.a.forEach(function (text, k) { var b = el('button', null, text); b.type = 'button'; b.addEventListener('click', function () { self.answer(k); }); self.askBox.appendChild(b); });
        this.askBox.hidden = false;
        if (this.askBox.scrollIntoView) this.askBox.scrollIntoView({ block: 'nearest' });
    };
    Player.prototype.question = function (i) {          // the question before the step from i, unless the reader knows the answer by now
        var f = this.opts.frames, ask = i < f.length - 1 ? this.opts.ask(f[i], f[i + 1], this) : null;
        return ask && !(this.score.row[ask.kind || ''] >= 3) ? ask : null;
    };
    Player.prototype.next = function () {               // where the next question is, or -1
        for (var i = this.i; i < this.opts.frames.length - 1; i++) if (this.question(i)) return i;
        return -1;
    };
    Player.prototype.jump = function () { var i = this.next(); if (i >= 0) { this.stop(); if (i !== this.i) this.go(i); this.forward(); } };
    Player.prototype.offer = function () {              // while the switch is on: a button that leads to the next question
        if (!this.guess || !this.guess.checked) return;
        var self = this;
        this.askBox.innerHTML = ''; this.askBox.hidden = false;
        var over = this.next() < 0, b = el('button', null, over ? 'Ask me from the beginning' : this.score.all ? 'Next question' : 'Ask me'); b.type = 'button';
        b.addEventListener('click', function () { if (over) { self.score = { right: 0, all: 0, row: {} }; self.go(0); } self.jump(); self.root.focus({ preventScroll: true }); });
        this.askBox.appendChild(b);
    };
    Player.prototype.answer = function (k) {
        var ask = this.asked, right = k === ask.right, s = this.score, kind = ask.kind || '', resume = this.resume;
        s.all++; if (right) s.right++;
        s.row[kind] = right ? (s.row[kind] || 0) + 1 : 0;
        this.go(this.i + 1);
        var verdict = el('span', 'player-verdict');
        verdict.innerHTML = '<b>' + (right ? 'Right.' : 'Not quite. The answer is \u201c' + ask.a[ask.right].replace(/&/g, '&amp;').replace(/</g, '&lt;') + '\u201d.') + '</b> ' + (right ? '' : (ask.why || '') + ' ') +
            '<span class="player-score">' + s.right + ' of ' + s.all + ' right' + (s.row[kind] === 3 ? '. You know this now, so it won\u2019t be asked again' : '') + '.</span><br/>';
        this.note.insertBefore(verdict, this.note.firstChild);
        this.root.focus({ preventScroll: true });        // the button is gone; the keys go on working
        if (resume && right && this.i < this.opts.frames.length - 1) this.toggle();      // after a wrong guess there is something to read
    };
    Player.prototype.close = function () { this.asked = null; this.askBox.hidden = true; this.askBox.innerHTML = ''; };
    // the right number among others, in order and each once: { a, right }, or null if there is nothing to choose from
    Player.choices = function (right, others, name) {
        var all = Array.from(new Set([right].concat(others))).sort(function (a, b) { return a - b; });
        return all.length < 2 ? null : { a: all.map(name || String), right: all.indexOf(right) };
    };
    Player.prototype.toggle = function () {
        if (this.timer) { this.stop(); return; }
        if (this.i === this.opts.frames.length - 1) this.go(0);
        var self = this;
        this.playBtn.textContent = '⏸'; this.playBtn.title = 'Pause'; this.playBtn.setAttribute('aria-label', 'Pause');
        this.timer = setInterval(function () { self.forward(); }, Number(this.speed.value));
    };
    Player.prototype.stop = function () {
        if (this.timer) clearInterval(this.timer);
        this.timer = null;
        if (this.playBtn) { this.playBtn.textContent = '▶'; this.playBtn.title = 'Play'; this.playBtn.setAttribute('aria-label', 'Play'); }
    };
    window.Player = Player;
})();
