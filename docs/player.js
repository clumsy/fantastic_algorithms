// Step-through player shared by the posts: shows one frame of an algorithm's run
// at a time, with the pseudocode line that produced it highlighted.
//   new Player(element, { code: [lines], frames: [{ line, note, ... }], draw: (frame, index) => html })
// Controls: first, back, play/pause, forward, last, a position slider and a speed
// menu; the left and right arrow keys step while the player has focus.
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
        btn('▶|', 'Next step', function () { self.go(self.i + 1); });
        btn('⏭', 'Last step', function () { self.go(self.frames().length - 1); });
        this.slider = el('input'); this.slider.type = 'range'; this.slider.min = 0; this.slider.setAttribute('aria-label', 'Step');
        this.slider.addEventListener('input', function () { self.go(Number(self.slider.value)); });
        bar.appendChild(this.slider);
        this.count = el('span', 'player-count'); bar.appendChild(this.count);
        this.speed = el('select'); this.speed.setAttribute('aria-label', 'Speed');
        [['slow', 1200], ['normal', 600], ['fast', 200]].forEach(function (s) { var o = el('option', null, s[0]); o.value = s[1]; if (s[1] === 600) o.selected = true; self.speed.appendChild(o); });
        this.speed.addEventListener('change', function () { if (self.timer) { self.stop(); self.toggle(); } });
        bar.appendChild(this.speed);
        var body = el('div', 'player-body');
        this.view = el('div', 'player-view');
        this.code = el('pre', 'player-code');
        body.appendChild(this.view); body.appendChild(this.code);
        this.note = el('p', 'player-note');
        root.appendChild(bar); root.appendChild(body); root.appendChild(this.note);
        root.addEventListener('keydown', function (ev) {
            if (ev.target.tagName === 'INPUT' && ev.target.type !== 'range') return;
            if (ev.key === 'ArrowRight') { self.go(self.i + 1); ev.preventDefault(); }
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
        this.go(0);
    };
    Player.prototype.go = function (i) {
        var f = this.opts.frames;
        if (!f.length) return;
        this.i = Math.max(0, Math.min(f.length - 1, i));
        var fr = f[this.i];
        this.view.innerHTML = this.opts.draw(fr, this.i);
        for (var k = 0; k < this.lines.length; k++) this.lines[k].classList.toggle('current', k === fr.line);
        this.note.innerHTML = fr.note || '';
        this.slider.value = this.i;
        this.count.textContent = (this.i + 1) + ' / ' + f.length;
        if (this.i === f.length - 1) this.stop();
    };
    Player.prototype.toggle = function () {
        if (this.timer) { this.stop(); return; }
        if (this.i === this.opts.frames.length - 1) this.go(0);
        var self = this;
        this.playBtn.textContent = '⏸'; this.playBtn.title = 'Pause'; this.playBtn.setAttribute('aria-label', 'Pause');
        this.timer = setInterval(function () { self.go(self.i + 1); }, Number(this.speed.value));
    };
    Player.prototype.stop = function () {
        if (this.timer) clearInterval(this.timer);
        this.timer = null;
        if (this.playBtn) { this.playBtn.textContent = '▶'; this.playBtn.title = 'Play'; this.playBtn.setAttribute('aria-label', 'Play'); }
    };
    window.Player = Player;
})();
