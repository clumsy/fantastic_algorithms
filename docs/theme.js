// Reader settings: colour theme (light, dark, nord) plus font, size, letter
// spacing, line spacing and line width, and the theme's page colours one by one. Runs in <head> so saved settings apply before the
// first paint; the controls are added once the page has loaded.
(function () {
    var THEMES = ['light', 'dark', 'nord'];
    var FONTS = {
        iowan: { label: 'Iowan Old Style', css: "'Iowan Old Style', 'Charis SIL', 'TeX Gyre Pagella', 'Palatino Linotype', Palatino, serif" },   // ships with macOS and iOS; elsewhere Charis SIL, from Google Fonts (style.css)
        charis: { label: 'Charis SIL', css: "'Charis SIL', Charter, 'Bitstream Charter', serif" },   // from Google Fonts (style.css), on every system
        palatino: { label: 'Palatino', css: "'TeX Gyre Pagella', 'Palatino Linotype', Palatino, 'Book Antiqua', serif" },
        georgia: { label: 'Georgia', css: "Georgia, 'DejaVu Serif', serif" },
        charter: { label: 'Charter', css: "Charter, 'Bitstream Charter', 'Charis SIL', 'Sitka Text', Cambria, serif" },   // Charis SIL is Charter extended
        sans: { label: 'Sans', css: "system-ui, -apple-system, 'Segoe UI', Roboto, 'Helvetica Neue', Arial, sans-serif" },
        mono: { label: 'Mono', css: "'Source Code Pro', Menlo, Consolas, monospace" },
        ember: { label: 'Ember Modern Mono', css: "'Ember Modern Mono', 'Amazon Ember Mono', 'Source Code Pro', Menlo, Consolas, monospace" }   // shows only where installed; not served by the site
    };
    var DEFAULT_FONT = 'iowan';
    // name: [default, min, max, step, unit]
    var RANGES = {
        size: [22, 14, 32, 1, 'px'],
        spacing: [0, -0.02, 0.12, 0.01, 'em'],
        lines: [1.6, 1.2, 2.6, 0.1, ''],           // 1.6 with 0 letter spacing: Iowan as Thinking Machines sets it
        width: [60, 30, 100, 5, '%']             // of the window; older saved pixel widths fall outside and reset
    };
    // the page colours a reader may change, per theme; style.css sets the defaults
    // (--var, the colour of variables, follows --link unless set)
    var COLOURS = [
        ['bg', 'background', ['--bg']],
        ['fg', 'text', ['--fg']],
        ['muted', 'secondary text', ['--muted']],
        ['link', 'links and maths', ['--link']],
        ['heading', 'headings', ['--heading']],
        ['code', 'code panel', ['--code-bg', '--code-inline-bg']],
        ['rule', 'lines', ['--rule']]
    ];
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
        applyColours();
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
    // ---- page colours: {theme: {key: '#rrggbb'}} in localStorage 'colours', applied
    // as inline CSS variables, which override the theme's own values
    var HEX = /^#[0-9a-f]{6}$/;
    function readColours() {
        var c = {};
        try { c = JSON.parse(load('colours') || '{}') || {}; } catch (e) { c = {}; }
        return typeof c === 'object' && !Array.isArray(c) ? c : {};
    }
    // a saved background and text the eye can't tell apart (a picker that sent black, say) would leave a page blank
    // for good: such a theme's saved colours are dropped when they are read, so the theme's own come back
    function luminance(hex) {
        return [1, 3, 5].map(function (i) {
            var c = parseInt(hex.substr(i, 2), 16) / 255;
            return c <= 0.03928 ? c / 12.92 : Math.pow((c + 0.055) / 1.055, 2.4);
        }).reduce(function (s, c, i) { return s + c * [0.2126, 0.7152, 0.0722][i]; }, 0);
    }
    function contrast(a, b) { var x = luminance(a), y = luminance(b); return (Math.max(x, y) + 0.05) / (Math.min(x, y) + 0.05); }
    var DEFAULT_BG = { light: '#ffffff', dark: '#1e1e22', nord: '#2e3440' }, DEFAULT_FG = { light: '#111111', dark: '#e2e2e2', nord: '#d8dee9' };
    function readable(all) {
        var dropped = false;
        Object.keys(all).forEach(function (t) {
            var c = all[t];
            if (!c || typeof c !== 'object' || !DEFAULT_BG[t]) return;
            var bg = HEX.test(c.bg) ? c.bg : DEFAULT_BG[t], fg = HEX.test(c.fg) ? c.fg : DEFAULT_FG[t];
            if (contrast(bg, fg) < 2) { delete all[t]; dropped = true; }
        });
        if (dropped) save('colours', Object.keys(all).length ? JSON.stringify(all) : null);
        return all;
    }
    var colours = readable(readColours());
    function themeColours() {
        var t = colours[root.getAttribute('data-theme')];
        return t && typeof t === 'object' ? t : {};
    }
    function applyColours() {
        var mine = themeColours();
        COLOURS.forEach(function (c) {
            var v = mine[c[0]];
            c[2].forEach(function (prop) {
                if (typeof v === 'string' && HEX.test(v)) root.style.setProperty(prop, v);
                else root.style.removeProperty(prop);
            });
        });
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
        colours = readable(readColours());
        applyTheme(pickTheme());
        prefs = readPrefs();
        applyPrefs();
        if (syncControls) syncControls();
    }
    window.addEventListener('pageshow', function (ev) { if (ev.persisted) refresh(); });
    window.addEventListener('storage', function (ev) { if (!ev.key || ev.key === 'theme' || ev.key === 'reader' || ev.key === 'colours') refresh(); });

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
        // the theme's colours, one picker each, in a row of their own opened by "colours"
        var swatch = button('colours', "Change this theme's colours", function () {
            var shown = row.classList.toggle('shown');
            swatch.setAttribute('aria-expanded', shown ? 'true' : 'false');
            if (shown) syncPickers();
        });
        swatch.setAttribute('aria-expanded', 'false');
        swatch.setAttribute('aria-controls', 'reader-colours');
        button('×', 'Close', function () { close(); toggle.focus(); }).className = 'close';

        var row = document.createElement('div');
        row.className = 'reader-colours';
        row.id = 'reader-colours';
        var pickers = {};
        COLOURS.forEach(function (c) {
            var label = document.createElement('label');
            label.appendChild(document.createTextNode(c[1] + ' '));
            var input = document.createElement('input');
            input.type = 'color';
            input.setAttribute('data-colour', c[0]);
            input.setAttribute('aria-label', c[1] + ' colour');
            input.addEventListener('input', function () {
                var t = root.getAttribute('data-theme');
                if (!HEX.test(input.value) || input.value === hex(getComputedStyle(root).getPropertyValue(c[2][0]).trim())) return;
                colours[t] = themeColours();
                colours[t][c[0]] = input.value;
                applyColours();
                save('colours', JSON.stringify(colours));
            });
            label.appendChild(input);
            row.appendChild(label);
            pickers[c[0]] = input;
        });
        var resetColours = document.createElement('button');
        resetColours.type = 'button';
        resetColours.textContent = 'reset colours';
        resetColours.title = "Back to this theme's own colours";
        resetColours.addEventListener('click', function () {
            delete colours[root.getAttribute('data-theme')];
            save('colours', Object.keys(colours).length ? JSON.stringify(colours) : null);
            applyColours();
            syncPickers();
        });
        row.appendChild(resetColours);
        bar.appendChild(row);

        // a colour picker needs #rrggbb: read the current value of each variable through a probe element
        function hex(css) {
            var probe = document.createElement('span');
            probe.style.color = css;
            document.body.appendChild(probe);
            var m = /rgba?\((\d+),\s*(\d+),\s*(\d+)/.exec(getComputedStyle(probe).color);
            probe.remove();
            return m ? '#' + [m[1], m[2], m[3]].map(function (x) { return ('0' + Number(x).toString(16)).slice(-2); }).join('') : '#000000';
        }
        function syncPickers() {
            var cs = getComputedStyle(root);
            COLOURS.forEach(function (c) { pickers[c[0]].value = hex(cs.getPropertyValue(c[2][0]).trim()); });
        }
        document.addEventListener('themechange', syncPickers);
        syncPickers();                             // a picker starts at #000000: show the real colours before any click

        syncControls = function () {               // after settings changed elsewhere: show the new values
            font.value = prefs.font;
            for (var k in RANGES) { inputs[k].value = prefs[k]; outputs[k].textContent = fmt(k, prefs[k]); }
            syncPickers();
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
                try { document.dispatchEvent(new Event('themechange')); } catch (e) { }
            });
            box.appendChild(a);
        });
        // the source on GitHub, after the themes (Octicons mark-github, MIT licence)
        box.appendChild(document.createTextNode(' · '));
        var gh = document.createElement('a');
        gh.href = 'https://github.com/clumsy/fantastic_algorithms';
        gh.className = 'github';
        gh.title = 'Source on GitHub';
        gh.setAttribute('aria-label', 'Source on GitHub');
        gh.innerHTML = '<svg viewBox="0 0 16 16" aria-hidden="true"><path d="M8 0C3.58 0 0 3.58 0 8c0 3.54 2.29 6.53 5.47 7.59.4.07.55-.17.55-.38 0-.19-.01-.82-.01-1.49-2.01.37-2.53-.49-2.69-.94-.09-.23-.48-.94-.82-1.13-.28-.15-.68-.52-.01-.53.63-.01 1.08.58 1.23.82.72 1.21 1.87.87 2.33.66.07-.52.28-.87.51-1.07-1.78-.2-3.64-.89-3.64-3.95 0-.87.31-1.59.82-2.15-.08-.2-.36-1.02.08-2.12 0 0 .67-.21 2.2.82.64-.18 1.32-.27 2-.27.68 0 1.36.09 2 .27 1.53-1.04 2.2-.82 2.2-.82.44 1.1.16 1.92.08 2.12.51.56.82 1.27.82 2.15 0 3.07-1.87 3.75-3.65 3.95.29.25.54.73.54 1.48 0 1.07-.01 1.93-.01 2.2 0 .21.15.46.55.38A8.013 8.013 0 0 0 16 8c0-4.42-3.58-8-8-8z"/></svg>';
        box.appendChild(gh);
        nav.appendChild(box);
        applyTheme(root.getAttribute('data-theme'));
        buildBar(toggle);
    });
})();
