// Reader settings: colour theme (light, dark, nord) plus font, size, letter
// spacing, line spacing and line width. Runs in <head> so saved settings apply before the
// first paint; the controls are added once the page has loaded.
(function () {
    var THEMES = ['light', 'dark', 'nord'];
    var FONTS = {
        palatino: { label: 'Palatino', css: "'TeX Gyre Pagella', 'Palatino Linotype', Palatino, 'Book Antiqua', serif" },
        georgia: { label: 'Georgia', css: "Georgia, 'DejaVu Serif', serif" },
        charter: { label: 'Charter', css: "Charter, 'Bitstream Charter', 'Sitka Text', Cambria, serif" },
        sans: { label: 'Sans', css: "system-ui, -apple-system, 'Segoe UI', Roboto, 'Helvetica Neue', Arial, sans-serif" },
        mono: { label: 'Mono', css: "'Source Code Pro', Menlo, Consolas, monospace" }
    };
    var DEFAULT_FONT = 'palatino';
    // name: [default, min, max, step, unit]
    var RANGES = {
        size: [22, 14, 32, 1, 'px'],
        spacing: [0, -0.02, 0.12, 0.01, 'em'],
        lines: [1.8, 1.2, 2.6, 0.1, ''],
        width: [60, 30, 100, 5, '%']             // of the window; older saved pixel widths fall outside and reset
    };
    var root = document.documentElement;

    function load(key) {
        try { return localStorage.getItem(key); } catch (e) { return null; }
    }
    function save(key, value) {
        try { if (value === null) localStorage.removeItem(key); else localStorage.setItem(key, value); } catch (e) { }
    }

    // ---- theme
    function applyTheme(theme) {
        root.setAttribute('data-theme', theme);
        var links = document.querySelectorAll('.theme-switch a');
        for (var i = 0; i < links.length; i++) {
            links[i].classList.toggle('current', links[i].getAttribute('data-theme') === theme);
        }
    }
    function pickTheme() {                        // ?theme= in the URL, then the saved choice, then the system's
        var param = /[?&]theme=(\w+)/.exec(window.location.search);
        var t = param ? param[1] : load('theme');
        if (THEMES.indexOf(t) !== -1) return t;
        return window.matchMedia && window.matchMedia('(prefers-color-scheme: dark)').matches ? 'dark' : 'light';
    }
    applyTheme(pickTheme());

    // ---- typography: stored as JSON, applied as CSS variables read by style.css
    function readPrefs() {
        var p = {};
        try { p = JSON.parse(load('reader') || '{}') || {}; } catch (e) { p = {}; }
        var out = { font: FONTS[p.font] ? p.font : DEFAULT_FONT };
        for (var k in RANGES) {
            var r = RANGES[k], v = Number(p[k]);
            out[k] = isFinite(v) && v >= r[1] && v <= r[2] ? v : r[0];
        }
        return out;
    }
    var prefs = readPrefs();
    function applyPrefs() {
        root.style.setProperty('--font', FONTS[prefs.font].css);
        root.style.setProperty('--font-size', prefs.size + 'px');
        root.style.setProperty('--letter-spacing', prefs.spacing + 'em');
        root.style.setProperty('--line-height', String(prefs.lines));
        root.style.setProperty('--line-width', String(prefs.width));
        // let other scripts (the contents list) react to a new layout
        try { document.dispatchEvent(new Event('readerchange')); } catch (e) { }
    }
    applyPrefs();

    function fmt(k, v) {
        if (k === 'spacing') return (v > 0 ? '+' : '') + v.toFixed(2) + 'em';
        if (k === 'lines') return v.toFixed(1) + '×';
        return v + RANGES[k][4];
    }

    // Pages restored from the back-forward cache keep the theme and settings
    // they were left with, and other tabs may change them: apply the saved ones again.
    var syncControls = null;
    function refresh() {
        applyTheme(pickTheme());
        prefs = readPrefs();
        applyPrefs();
        if (syncControls) syncControls();
    }
    window.addEventListener('pageshow', function (ev) { if (ev.persisted) refresh(); });
    window.addEventListener('storage', function (ev) { if (!ev.key || ev.key === 'theme' || ev.key === 'reader') refresh(); });

    // ---- the settings bar: hidden until opened with the "Aa" toggle in the top
    // line; it overlays the page instead of taking space, and closes with the
    // toggle, its × button, Escape, a click anywhere else, or scrolling on
    function buildBar(toggle) {
        var bar = document.createElement('div');
        bar.className = 'reader-bar hidden';
        bar.id = 'reader-bar';
        bar.setAttribute('role', 'toolbar');
        bar.setAttribute('aria-label', 'Reading settings');

        var font = document.createElement('select');
        font.setAttribute('aria-label', 'Font');
        for (var f in FONTS) {
            var o = document.createElement('option');
            o.value = f; o.textContent = FONTS[f].label;
            font.appendChild(o);
        }
        font.value = prefs.font;
        font.addEventListener('change', function () { prefs.font = font.value; changed(); });
        var fontLabel = document.createElement('label');
        fontLabel.appendChild(document.createTextNode('font '));
        fontLabel.appendChild(font);
        bar.appendChild(fontLabel);

        var inputs = {}, outputs = {};
        // the stored key 'spacing' is letter spacing; its label says so now that line spacing exists
        var LABELS = { size: 'size', spacing: 'letters', lines: 'lines', width: 'width' };
        ['size', 'spacing', 'lines', 'width'].forEach(function (k) {
            var r = RANGES[k];
            var label = document.createElement('label');
            label.appendChild(document.createTextNode(LABELS[k] + ' '));
            var input = document.createElement('input');
            input.type = 'range'; input.min = r[1]; input.max = r[2]; input.step = r[3]; input.value = prefs[k];
            input.setAttribute('aria-label', k === 'spacing' ? 'letter spacing' : k === 'lines' ? 'line spacing' : k);
            var out = document.createElement('output');
            out.textContent = fmt(k, prefs[k]);
            input.addEventListener('input', function () { prefs[k] = Number(input.value); out.textContent = fmt(k, prefs[k]); changed(); });
            label.appendChild(input); label.appendChild(out);
            bar.appendChild(label);
            inputs[k] = input; outputs[k] = out;
        });

        function button(text, title, onclick) {
            var b = document.createElement('button');
            b.type = 'button'; b.textContent = text; b.title = title;
            b.addEventListener('click', onclick);
            bar.appendChild(b);
            return b;
        }
        button('reset', 'Back to the defaults', function () {
            prefs = { font: DEFAULT_FONT };
            for (var k in RANGES) { prefs[k] = RANGES[k][0]; inputs[k].value = prefs[k]; outputs[k].textContent = fmt(k, prefs[k]); }
            font.value = prefs.font;
            save('reader', null);
            applyPrefs();
        });
        button('×', 'Close', function () { close(); toggle.focus(); }).className = 'close';

        syncControls = function () {               // after settings changed elsewhere: show the new values
            font.value = prefs.font;
            for (var k in RANGES) { inputs[k].value = prefs[k]; outputs[k].textContent = fmt(k, prefs[k]); }
        };

        function changed() {
            applyPrefs();
            save('reader', JSON.stringify(prefs));
        }
        var openedAt = 0;
        function isOpen() { return !bar.classList.contains('hidden'); }
        function open() { openedAt = window.scrollY; bar.classList.remove('hidden'); toggle.setAttribute('aria-expanded', 'true'); font.focus(); }
        function close() { bar.classList.add('hidden'); toggle.setAttribute('aria-expanded', 'false'); }

        toggle.addEventListener('click', function (ev) { ev.preventDefault(); if (isOpen()) close(); else open(); });
        document.addEventListener('keydown', function (ev) {
            if (ev.key === 'Escape' && isOpen()) { close(); toggle.focus(); }
        });
        document.addEventListener('click', function (ev) {
            if (isOpen() && !bar.contains(ev.target) && !toggle.contains(ev.target)) close();
        });
        window.addEventListener('scroll', function () {
            if (isOpen() && Math.abs(window.scrollY - openedAt) > 60) close();
        }, { passive: true });
        document.body.insertBefore(bar, document.body.firstChild);
    }

    document.addEventListener('DOMContentLoaded', function () {
        var nav = document.querySelector('nav.home');
        if (!nav) return;
        var box = document.createElement('span');
        box.className = 'theme-switch';

        var toggle = document.createElement('a');
        toggle.href = '#';
        toggle.className = 'reader-toggle';
        toggle.textContent = 'Aa';
        toggle.title = 'Reading settings';
        toggle.setAttribute('aria-controls', 'reader-bar');
        toggle.setAttribute('aria-expanded', 'false');
        box.appendChild(toggle);

        THEMES.forEach(function (theme) {
            box.appendChild(document.createTextNode(' · '));
            var a = document.createElement('a');
            a.href = '#';
            a.textContent = theme;
            a.setAttribute('data-theme', theme);
            a.addEventListener('click', function (ev) {
                ev.preventDefault();
                save('theme', theme);
                applyTheme(theme);
            });
            box.appendChild(a);
        });
        nav.appendChild(box);
        applyTheme(root.getAttribute('data-theme'));
        buildBar(toggle);
    });
})();
