// Report reader, spreads. Each reader with data-oa-spreads shows facing pages as the booklet opens
// from 48em (a page alone, the cover or the back cover, centred in the opening's frame) and one page
// under it. Previous page and Next page turn, Go to page (a native select) jumps, and where a strip
// of thumbnails stands over the reader each thumbnail is a button in one toolbar, with one Tab stop
// and the arrow keys. A reader with a dated step gets a button that goes to its page. Every turn is
// instant, leaves focus on the control that made it, and one status line names the pages shown. At
// either end the button keeps its place and focus, takes aria-disabled and points to the line that
// says why. Full size shows one whole page at its true 816 px and is offered only where the view is
// that wide; there the controls stay at the window's foot and each turn brings the page's top into
// view. Under 48em the words disclosure is open at the start. The size and the disclosure's state
// hold across turns, and crossing 48em keeps the lowest page of the view in view. The words come
// from data-oa- attributes on the reader, or on an element around it that carries
// data-oa-spreads-words, so the script holds none of its own. A copy inside a reader reaches that
// reader alone; a copy outside every reader reaches each one on the page once.
(function () {
  var me = document.currentScript;
  var own = me && me.closest ? me.closest('[data-oa-spreads]') : null;

  function start(box) {
    if (box.hasAttribute('data-oa-ready')) return;
    var view = box.querySelector('.oa-spreads-view');
    var pages = Array.prototype.slice.call(view.querySelectorAll('.oa-spreads-page'));
    var words = Array.prototype.slice.call(box.querySelectorAll('.oa-spreads-words'));
    var trues = Array.prototype.slice.call(box.querySelectorAll('.oa-spreads-true'));
    var prev = box.querySelector('.oa-spreads-prev');
    var next = box.querySelector('.oa-spreads-next');
    var status = box.querySelector('.oa-spreads-status');
    var why = box.querySelector('.oa-spreads-why');
    var hint = box.querySelector('.oa-spreads-hint');
    var sum = box.querySelector('.oa-spreads-words-sum');
    var strip = box.getAttribute('data-oa-strip') ? document.querySelector('[data-oa-pacing="' + box.getAttribute('data-oa-strip') + '"]') : null;
    var controls = box.querySelector('.oa-spreads-controls');
    var sizes = box.querySelector('.oa-spreads-size');
    var above = box.querySelector('.oa-spreads-above');
    var host = box.closest('[data-oa-spreads-words]');
    var wide = window.matchMedia('(min-width: 48em)');
    var N = pages.length;
    var total = +box.getAttribute('data-oa-total') || N;
    var t = function (k) { return box.getAttribute('data-oa-' + k) || (host && host.getAttribute('data-oa-' + k)) || ''; };
    var make = function (tag, cls, text) { var e = document.createElement(tag); e.className = cls; if (text) e.textContent = text; return e; };
    var uid = 'oa-spreads-' + (box.getAttribute('data-oa-strip') || Math.random().toString(36).slice(2)).toLowerCase();
    var fill = function (s, o) { return s.replace(/\{(\w+)\}/g, function (m, k) { return o[k] != null ? o[k] : m; }); };
    var name = function (i) { return pages[i].getAttribute('data-oa-title'); };
    var num = pages.map(function (p) { return +p.getAttribute('data-oa-page'); });
    // the views: single pages, or the openings by page number ([1], [2, 3], [4, 5] ...): an even
    // page and the odd page after it share a view
    var full = function () { return view.getAttribute('data-oa-size') === 'full'; };
    function views() {
      var v = [], i;
      for (i = 0; i < N; i++) {
        var last = v[v.length - 1];
        if (wide.matches && !full() && last && Math.floor(num[last[0]] / 2) === Math.floor(num[i] / 2)) last.push(i); else v.push([i]);
      }
      return v;
    }
    var V = views(), k = 0, chosen = null, thumbs = [];
    var label = function (i) { return fill(t('goto-option') || '{n} {name}', { n: num[i], name: name(i) }); };
    // the view that holds a page, by its number, keeping the page a reader chose in the select
    function go(n) {
      for (var i = 0; i < V.length; i++) if (V[i].some(function (j) { return num[j] === n; })) { k = i; chosen = n; draw(true); return; }
    }
    // Go to page: the label and a native select, after the status line and before the size choice,
    // written here where the markup holds none; one option a page, named as the status line names it
    var sel = box.querySelector('.oa-spreads-goto');
    if (!sel && t('goto') && controls) {
      var gw = make('div', 'oa-spreads-goto-w'), gl = make('label', 'oa-spreads-goto-l', t('goto')), gf = make('span', 'oa-spreads-goto-f');
      sel = make('select', 'oa-spreads-goto');
      sel.id = uid + '-goto';
      gl.htmlFor = sel.id;
      gf.appendChild(sel);
      gw.appendChild(gl);
      gw.appendChild(gf);
      controls.insertBefore(gw, sizes);
    }
    if (sel) {
      if (!sel.options.length) pages.forEach(function (p, i) { var o = make('option', '', label(i)); o.value = num[i]; sel.appendChild(o); });
      sel.addEventListener('change', function () { go(+sel.value); });
    }
    // the step a reader can take: a button under the line that says why a button waits
    var step = box.querySelector('.oa-spreads-step');
    if (!step && t('step') && +t('step-page') && why) {
      step = make('button', 'oa-spreads-step', fill(t('step'), { n: +t('step-page') }));
      step.type = 'button';
      step.setAttribute('data-oa-page', +t('step-page'));
      var sw = make('p', 'oa-spreads-step-w');
      sw.appendChild(step);
      why.parentNode.insertBefore(sw, why.nextSibling);
    }
    if (step) step.addEventListener('click', function () { go(+step.getAttribute('data-oa-page')); });
    // Previous page and Next page keep their names; under 48em the style takes the last word out of
    // sight, so each holds one line
    [prev, next].forEach(function (b) {
      var s = b.querySelector('span');
      var at = s && !s.firstElementChild ? s.textContent.lastIndexOf(' ') : -1;
      if (at > 0) { var w = s.textContent; s.textContent = w.slice(0, at); s.appendChild(make('span', 'oa-spreads-pg', w.slice(at))); }
    });
    // the line above the view: its words for a narrow window beside its words for a wide one, shown
    // by the style, and the sentence on full size, which the Full size choice points to
    if (above && t('above-narrow') && !above.firstElementChild) {
      var aw = make('span', 'oa-spreads-wide', above.textContent);
      above.textContent = '';
      above.appendChild(aw);
      above.appendChild(make('span', 'oa-spreads-narrow', t('above-narrow')));
    }
    var fnote = box.querySelector('.oa-spreads-above-full');
    if (!fnote && t('above-full') && sizes) {
      fnote = make('span', 'oa-spreads-above-full', ' ' + t('above-full'));
      if (!above) { above = make('p', 'oa-spreads-above'); view.parentNode.insertBefore(above, view); }
      above.appendChild(fnote);
    }
    var fullin = box.querySelector('.oa-spreads-size-input[value="full"]');
    if (fnote && fullin) { if (!fnote.id) fnote.id = uid + '-full'; fullin.setAttribute('aria-describedby', fnote.id); }
    // under 48em the page's words are open when the reader starts; after that the reader's choice holds
    var wbox = box.querySelector('details.oa-spreads-words-box');
    if (wbox && !wide.matches) wbox.open = true;
    // the strip of thumbnails as one toolbar, from 48em: a button over each thumbnail, one Tab stop,
    // Left and Right along the row, Home and End to its ends. Each button holds its page's number in
    // sight, on the line where the strip's drawing printed it, and keeps the page's full name; the
    // toolbar lies over the drawing and may run a little below it
    function bar() {
      var frame = strip && t('toolbar') ? (strip.closest('.oa-app-frame') || strip.parentNode.closest('div')) : null;
      if (!frame) return;
      var tb = frame.querySelector('.oa-spreads-thumbs');
      if (!wide.matches) { if (tb) tb.parentNode.removeChild(tb); frame.classList.remove('oa-spreads-strip'); thumbs = []; return; }
      if (tb) return;
      var vb = strip.viewBox.baseVal;
      var n0 = strip.querySelector('text');
      var line = n0 ? n0.y.baseVal.getItem(0).value - 1.3 * parseFloat(getComputedStyle(n0).fontSize) : 0;
      tb = make('div', 'oa-spreads-thumbs');
      tb.setAttribute('role', 'toolbar');
      tb.setAttribute('aria-label', t('toolbar'));
      tb.setAttribute('aria-orientation', 'horizontal');
      tb.style.marginTop = -vb.height / vb.width * 100 + '%';
      thumbs = pages.map(function (p, i) {
        var b = make('button', 'oa-spreads-thumb', String(num[i]));
        b.type = 'button';
        b.setAttribute('aria-label', label(i));
        strip.querySelectorAll('[data-oa-pages]').forEach(function (r) {
          var ns = r.getAttribute('data-oa-pages').split(' '), j = ns.indexOf(String(num[i]));
          if (j < 0) return;
          var w = r.width.baseVal.value / ns.length;
          b.style.marginLeft = (r.x.baseVal.value + j * w) / vb.width * 100 + '%';
          b.style.width = w / vb.width * 100 + '%';
          b.style.paddingTop = (line || r.y.baseVal.value) / vb.width * 100 + '%';
        });
        b.addEventListener('click', function () { go(num[i]); });
        tb.appendChild(b);
        return b;
      });
      tb.addEventListener('keydown', function (e) {
        var at = thumbs.indexOf(document.activeElement), to = at;
        if (at < 0) return;
        if (e.key === 'ArrowRight') to = Math.min(at + 1, N - 1);
        else if (e.key === 'ArrowLeft') to = Math.max(at - 1, 0);
        else if (e.key === 'Home') to = 0;
        else if (e.key === 'End') to = N - 1;
        else return;
        e.preventDefault();
        thumbs[to].focus();
      });
      frame.classList.add('oa-spreads-strip');
      frame.appendChild(tb);
    }
    // Full size is a choice only where the view can hold one page at its true width
    function room() {
      if (!sizes) return;
      var ok = view.clientWidth >= 816;
      if (!ok && full()) {
        var fitin = box.querySelector('.oa-spreads-size-input[value="fit"]');
        if (fitin) fitin.checked = true;
        resize('fit');
      }
      // a group that goes while it holds focus hands focus to Go to page, so focus never falls to the page
      if (!ok && sel && sizes.contains(document.activeElement)) sel.focus();
      sizes.hidden = !ok;
      if (fnote) fnote.hidden = !ok;
    }
    function resize(size) {
      var low = V[k][0];
      view.setAttribute('data-oa-size', size);
      if (full()) box.setAttribute('data-oa-full', ''); else box.removeAttribute('data-oa-full');
      // while the controls stay at the window's foot, nothing that takes focus hides under them
      document.documentElement.style.scrollPaddingBottom = full() && controls ? controls.offsetHeight + 'px' : '';
      V = views();
      for (var i = 0; i < V.length; i++) if (V[i].indexOf(low) >= 0) { k = i; break; }
      draw();
    }
    function off(button, unavailable) {
      if (unavailable) {
        button.setAttribute('aria-disabled', 'true');
        button.setAttribute('aria-describedby', why.id);
      } else {
        button.removeAttribute('aria-disabled');
        button.removeAttribute('aria-describedby');
      }
    }
    function fit() {
      var over = view.scrollWidth > view.clientWidth + 1;
      var cur = V[k];
      if (over) {
        view.setAttribute('tabindex', '0');
        view.setAttribute('role', 'group');
        view.setAttribute('aria-label', cur.length > 1 ? fill(t('full-two'), { a: num[cur[0]], b: num[cur[1]] }) : fill(t('full-one'), { n: num[cur[0]] }));
      } else {
        ['tabindex', 'role', 'aria-label'].forEach(function (a) { view.removeAttribute(a); });
      }
      if (hint) hint.hidden = !over;
    }
    function draw(turned) {
      var cur = V[k], two = cur.length > 1;
      pages.forEach(function (p, i) { p.hidden = cur.indexOf(i) < 0; });
      words.forEach(function (w, i) { w.hidden = cur.indexOf(i) < 0; });
      trues.forEach(function (w, i) { w.hidden = cur.indexOf(i) < 0; });
      view.setAttribute('data-oa-alone', wide.matches && !two ? (num[cur[0]] % 2 ? 'right' : 'left') : '');
      // a pacing strip the reader names (data-oa-strip) shows a bar under the view that holds the pages shown
      if (strip) strip.querySelectorAll('[data-oa-pages]').forEach(function (b) {
        var on = b.getAttribute('data-oa-pages').split(' ').some(function (n) { return cur.some(function (i) { return String(num[i]) === n; }); });
        if (on) b.setAttribute('data-oa-current', ''); else b.removeAttribute('data-oa-current');
      });
      status.textContent = two
        ? fill(t('status-two'), { a: num[cur[0]], b: num[cur[1]], N: total, name_a: name(cur[0]), name_b: name(cur[1]) })
        : fill(t('status-one'), { n: num[cur[0]], N: total, name: name(cur[0]) });
      if (sum) sum.textContent = two ? fill(t('words-two'), { a: num[cur[0]], b: num[cur[1]] }) : fill(t('words-one'), { n: num[cur[0]] });
      off(prev, k === 0);
      off(next, k === V.length - 1);
      why.textContent = k === 0 ? t('first') : (k === V.length - 1 ? t('last') : '');
      // the select and the thumbnails follow the view: the select names the lowest page in view, or the
      // page the reader chose while it is in view; the thumbnail of the lowest page is the Tab stop
      var held = chosen != null && cur.some(function (i) { return num[i] === chosen; });
      if (!held) chosen = null;
      if (sel) sel.value = String(held ? chosen : num[cur[0]]);
      thumbs.forEach(function (b, i) {
        if (cur.indexOf(i) >= 0) b.setAttribute('aria-current', 'true'); else b.removeAttribute('aria-current');
        b.tabIndex = i === cur[0] ? 0 : -1;
      });
      view.scrollLeft = 0;
      fit();
      // at full size a turn brings the new page's top to the top of the window, at once
      if (turned && full()) view.scrollIntoView({ block: 'start' });
    }
    prev.addEventListener('click', function () { if (k > 0) { k--; draw(true); } });
    next.addEventListener('click', function () { if (k < V.length - 1) { k++; draw(true); } });
    box.querySelectorAll('.oa-spreads-size-input').forEach(function (input) {
      input.addEventListener('change', function () {
        if (!input.checked) return;
        resize(input.value);
        // the page above the choice changes its height, so the choice that has focus comes back into the window
        input.scrollIntoView({ block: 'nearest' });
      });
    });
    var onwide = function () {
      var low = V[k][0];
      V = views();
      for (var i = 0; i < V.length; i++) if (V[i].indexOf(low) >= 0) { k = i; break; }
      bar();
      draw();
    };
    if (wide.addEventListener) wide.addEventListener('change', onwide); else if (wide.addListener) wide.addListener(onwide);
    box.setAttribute('data-oa-ready', '');
    bar();
    room();
    draw();
    if (window.ResizeObserver) new ResizeObserver(function () { room(); fit(); }).observe(view);
  }

  function all() {
    document.querySelectorAll('[data-oa-spreads]').forEach(start);
  }
  if (own) start(own);
  else if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', all);
  else all();
})();
