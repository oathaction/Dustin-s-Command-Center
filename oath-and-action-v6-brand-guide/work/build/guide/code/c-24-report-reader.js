// Report reader, spreads. Each reader with data-oa-spreads shows facing pages as the booklet opens
// from 48em (a page alone, the cover or the back cover, centred in the opening's frame) and one page
// under it. Only Previous page and Next page turn,
// and a turn is instant. One status line names the pages shown. At either end the button keeps its
// place and focus, takes aria-disabled and points to the line that says why. Fit width or Full
// size, and the words disclosure's open state, hold across turns. Crossing 48em keeps the lowest
// page of the view in view. The words come from the reader's data-oa- attributes, so the script
// holds none of its own. A copy inside a reader reaches that reader alone; a copy outside every
// reader reaches each one on the page once.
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
    var wide = window.matchMedia('(min-width: 48em)');
    var N = pages.length;
    var total = +box.getAttribute('data-oa-total') || N;
    var t = function (k) { return box.getAttribute('data-oa-' + k) || ''; };
    var fill = function (s, o) { return s.replace(/\{(\w+)\}/g, function (m, k) { return o[k] != null ? o[k] : m; }); };
    var name = function (i) { return pages[i].getAttribute('data-oa-title'); };
    var num = pages.map(function (p) { return +p.getAttribute('data-oa-page'); });
    // the views: single pages, or the openings by page number ([1], [2, 3], [4, 5] ...): an even
    // page and the odd page after it share a view
    function views() {
      var v = [], i;
      for (i = 0; i < N; i++) {
        var last = v[v.length - 1];
        if (wide.matches && last && Math.floor(num[last[0]] / 2) === Math.floor(num[i] / 2)) last.push(i); else v.push([i]);
      }
      return v;
    }
    var V = views(), k = 0;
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
    function draw() {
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
      view.scrollLeft = 0;
      fit();
    }
    prev.addEventListener('click', function () { if (k > 0) { k--; draw(); } });
    next.addEventListener('click', function () { if (k < V.length - 1) { k++; draw(); } });
    box.querySelectorAll('.oa-spreads-size-input').forEach(function (input) {
      input.addEventListener('change', function () {
        view.setAttribute('data-oa-size', input.value);
        view.scrollLeft = 0;
        fit();
      });
    });
    var onwide = function () {
      var low = V[k][0];
      V = views();
      for (var i = 0; i < V.length; i++) if (V[i].indexOf(low) >= 0) { k = i; break; }
      draw();
    };
    if (wide.addEventListener) wide.addEventListener('change', onwide); else if (wide.addListener) wide.addListener(onwide);
    box.setAttribute('data-oa-ready', '');
    draw();
    if (window.ResizeObserver) new ResizeObserver(fit).observe(view);
  }

  function all() {
    document.querySelectorAll('[data-oa-spreads]').forEach(start);
  }
  if (own) start(own);
  else if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', all);
  else all();
})();
