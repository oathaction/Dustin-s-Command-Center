// Report reader, spreads (chapter 24; DD15a-3, AL15a-1 to AL15a-7). Opt-in: a reader with data-oa-reader-spreads shows
// facing pages as the booklet opens from 48em (the cover alone at the right, the back cover alone at the left) and one page
// under it; only Previous page and Next page turn; one status line names the pages; at either end the button keeps its
// place and focus, takes aria-disabled and points to the line that says why; Fit width or Full size, and the words
// disclosure's open state, hold across turns; crossing 48em keeps the lowest page in view; a turn is instant.
// The script sits at the end of its own reader and reaches only that reader (the guide's specimen rule: no page-wide
// selection), so chapter 18's reader script and its specimen are untouched.
(function () {
  var me = document.currentScript;
  var box = me && me.closest('[data-oa-reader-spreads]');
  if (!box) return;
  [box].forEach(function (box) {
    var view = box.querySelector('.oa-reader-view');
    var pages = Array.prototype.slice.call(view.querySelectorAll('.oa-reader-page'));
    var words = Array.prototype.slice.call(box.querySelectorAll('.oa-reader-words'));
    var trues = Array.prototype.slice.call(box.querySelectorAll('.oa-reader-true'));
    var prev = box.querySelector('.oa-reader-prev');
    var next = box.querySelector('.oa-reader-next');
    var status = box.querySelector('.oa-reader-status');
    var why = box.querySelector('.oa-reader-why');
    var hint = box.querySelector('.oa-reader-hint');
    var sum = box.querySelector('.oa-reader-words-sum');
    var wide = window.matchMedia('(min-width: 48em)');
    var N = pages.length;
    var t = function (k) { return box.getAttribute('data-oa-' + k) || ''; };
    var fill = function (s, o) { return s.replace(/\{(\w+)\}/g, function (m, k) { return o[k] != null ? o[k] : m; }); };
    var name = function (i) { return pages[i].getAttribute('data-oa-title'); };
    var num = pages.map(function (p) { return +p.getAttribute('data-oa-page'); });
    var total = +box.getAttribute('data-oa-total') || N;
    // the views: single pages, or the booklet's openings by page number ([1], [2, 3], ..., [20]): a verso and the recto
    // after it share a view
    function views() {
      var v = [], i;
      for (i = 0; i < N; i++) {
        var last = v[v.length - 1];
        if (wide.matches && last && Math.floor(num[last[0]] / 2) === Math.floor(num[i] / 2)) last.push(i); else v.push([i]);
      }
      return v;
    }
    var V = views(), k = 0;
    box.setAttribute('data-oa-spreads', wide.matches ? 'on' : 'off');
    function off(button, unavailable) {
      if (unavailable) { button.setAttribute('aria-disabled', 'true'); button.setAttribute('aria-describedby', why.id); }
      else { button.removeAttribute('aria-disabled'); button.removeAttribute('aria-describedby'); }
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
      hint.hidden = !over;
    }
    function draw() {
      var cur = V[k], two = cur.length > 1;
      pages.forEach(function (p, i) { p.hidden = cur.indexOf(i) < 0; });
      words.forEach(function (w, i) { w.hidden = cur.indexOf(i) < 0; });
      trues.forEach(function (w, i) { w.hidden = cur.indexOf(i) < 0; });
      // a page alone in a spread view keeps its side: the cover at the right, the back cover at the left
      view.setAttribute('data-oa-alone', wide.matches && !two ? (num[cur[0]] % 2 ? 'right' : 'left') : '');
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
    box.querySelectorAll('.oa-reader-size-input').forEach(function (input) {
      input.addEventListener('change', function () { view.setAttribute('data-oa-size', input.value); view.scrollLeft = 0; fit(); });
    });
    // crossing 48em keeps the lowest page of the view in view; focus stays where it is; the status line rewrites once
    var onwide = function () {
      var low = V[k][0];
      V = views();
      box.setAttribute('data-oa-spreads', wide.matches ? 'on' : 'off');
      for (var i = 0; i < V.length; i++) if (V[i].indexOf(low) >= 0) { k = i; break; }
      draw();
    };
    if (wide.addEventListener) wide.addEventListener('change', onwide); else if (wide.addListener) wide.addListener(onwide);
    box.setAttribute('data-oa-ready', '');
    draw();
    if (window.ResizeObserver) new ResizeObserver(fit).observe(view);
  });
})();
