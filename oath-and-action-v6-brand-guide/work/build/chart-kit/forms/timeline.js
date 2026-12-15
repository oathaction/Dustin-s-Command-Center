/* Timeline (coverage plan 3.3, core; S09). Dated events on lanes along one true time scale, each event's date and name
 * printed; shaded bands mark stretches the notes explain. On a phone each lane becomes a dated list (DR-64).
 * encode: date (date), lane (category), label (text), key (id).
 * labels: lanes ([{value, label, question}]), bands ([{from, to, label, note}]), axis_years ([years]).
 * labels.listed (true; Apply 3, FE8-04 and FE5-15): the page that places the drawing sets the events' words as a numbered
 * list in date order, so the wide drawing holds each lane's line and its numbered discs alone, with no label and no
 * leader, and the axis gains a tick at each January 1 it names. Each disc's number is its event's place in date order
 * within its lane, from 1, the number the list gives it. The phone drawing is already a dated list and does not change.
 * A spec that sets it must be placed by a page that prints the list (Research brief 01's page 13 prints S110's). */
(function (K) {
  'use strict';
  K.register_chart({
    form: 'timeline', name: 'Timeline', family: 'change-over-time',
    encode: { date: 'date', lane: 'category', label: 'text', key: 'id' },
    labels: ['lanes', 'bands', 'axis_years', 'cut_at', 'domain', 'date_format', 'numbered', 'compact', 'dot_numbers', 'listed'],
    phone: 'differs',
    draw: function (c) {
      var rows = c.rows, ed = c.field('date'), el = c.field('lane'), et = c.field('label'), ek = c.field('key'), L = c.labels, W = c.width;
      var lanes = L.lanes || [], size = c.size('label'), small = c.size('tick');
      if (c.phone) {
        var y = 0;
        lanes.forEach(function (ln) {
          y += size + 4;
          c.text(0, y, ln.label, { role: 'label', weight: 700 });
          if (ln.question) { var q = c.text(0, y + small + 4, ln.question, { role: 'tick', max: W, fill: 'secondary' }); y = q.y + q.h; }
          y += 12;
          var evs = rows.filter(function (r) { return r[el] === ln.value; }).sort(function (a, b) { return a[ed] < b[ed] ? -1 : 1; });
          var y_first = y;
          evs.forEach(function (r, i) {
            c.circle(4, y + 6, c.t('dot-vertex-radius'), { fill: 'subject', data: { key: r[ek], field: ed, value: r[ed] } });
            // chat 15: a whole date (labels.date_format) is wider than a year, so the words start after it; labels.numbered
            // sets each event's place in date order before its date (the creative director's second look, S110)
            var dt = (L.numbered ? (i + 1) + '\u2002' : '') + K.fmt(r[ed], L.date_format || 'year'), nx = L.date_format ? 16 + Math.ceil(c.measure(dt, 'tick', 700)) + 8 : 58;
            c.text(16, y + small, dt, { role: 'tick', weight: 700 });
            var b = c.text(nx, y + small, r[et], { role: 'tick', max: W - nx });
            y = b.y + b.h + 8;
          });
          if (evs.length) c.line(4, y_first + 6, 4, y - 14, { stroke: 'baseline', width: c.t('line-hairline'), mark: false });
          y += 18;
        });
        c.height(y);
        return;
      }
      var ts = rows.map(function (r) { return K.time(r[ed]); });
      // chat 15 (the data lead's request): labels.domain [from, to] (dates or years) sets the scale's ends, for a span of months
      var lo = L.domain ? K.time(L.domain[0]) : Math.floor(Math.min.apply(null, ts) / 25) * 25, hi = L.domain ? K.time(L.domain[1]) : Math.ceil(Math.max.apply(null, ts));
      var lw = 0;
      lanes.forEach(function (ln) { lw = Math.max(lw, c.measure(ln.label, 'label', 700)); });
      var x0 = Math.min(Math.ceil(lw + 30), 120), x1 = W - 8, xs = K.scale.linear([lo, hi], [x0, x1]);
      var top = (L.bands || []).some(function (b) { return b.note; }) ? 42 : 26;
      // chat 15 (S110 on page 13): labels.compact drops the room kept above the lanes for band labels where there are none
      if (L.compact && !(L.bands || []).length) top = 10;
      // a band's label and note sit over its right end; one that would touch the band before it moves up a row
      var brow = [], rows_used = 1, prev = [];
      (L.bands || []).forEach(function (b, bi) {
        var z = Math.min(xs(b.to + 1) - 4, W), bw = Math.max(b.label ? c.measure(b.label, 'tick', 700) : 0, b.note ? c.measure(b.note, 'tick') : 0);
        var row = 0;
        while (prev.some(function (q) { return q[2] === row && z - bw < q[1] + 10 && q[0] < z + 10; })) row++;
        prev.push([z - bw, z, row]);
        brow[bi] = row;
        rows_used = Math.max(rows_used, row + 1);
      });
      top += (rows_used - 1) * 34;
      var y = top;
      var start_i = c._els.length;
      // bands
      var bands = L.bands || [];
      var laneTops = [], discs = [];   // chat 15b (CD-S4): numbered discs, drawn last
      function place_lane(evs, maxw, end_first) {
        var slots = [];
        var fit = function (it, mw) {
          // the words wrap at the width they are drawn at (c.text's max below), so the box holds the lines drawn (D3-904)
          var lines = K.wrap(it.nm, small, mw - it.yw + 1, 400), nw = 0;
          lines.forEach(function (l) { nw = Math.max(nw, c.measure(l, 'tick', 400) + 4); });
          it.mw = mw; it.lines = lines.length; it.w = it.yw + nw;
          var right = it.x + 3 + it.w <= x1, leftok = it.x - it.w >= x0;
          it.anchor = (end_first || it.force_end) && leftok ? 'end' : right ? 'start' : 'end';
          it.a0 = it.anchor === 'start' ? it.x + 3 : Math.max(x0, it.x - it.w);
          return it;
        };
        // each label's words and box: the year prints once, in bold, before the name (E29), and a name that begins with
        // its own year drops it
        var items = evs.map(function (r, i) {
          var nm = String(r[et]), yr = K.fmt(r[ed], L.date_format || 'year');   // chat 15: labels.date_format 'date' prints the whole date
          if (L.numbered) yr = (i + 1) + '\u2002' + yr;   // chat 15: each event's place in date order, before its date
          if (L.cut_at && nm.indexOf(L.cut_at) > 0) nm = nm.slice(0, nm.indexOf(L.cut_at)).replace(/\s+$/, '');
          if (nm.indexOf(yr + ' ') === 0) nm = nm.slice(yr.length + 1);
          // an abbreviation stays on the line with the word after it: "P.L. 119-21", "v. FEC" (CD KR4)
          nm = nm.replace(/(^|\s)(P\.L\.|v\.|No\.|U\.S\.)\s+/g, '$1$2\u00a0');
          return fit({ r: r, x: xs(K.time(r[ed])), yr: yr, nm: nm, yw: c.measure(yr, 'tick', 700) + 4 }, maxw);
        });
        // a label whose words cover another event's leader sits above that event's label: the covered ones go first,
        // nearest the line, latest first among those free to go; where labels cover each other, the widest wraps narrower
        var covers = function (a, b) { return a !== b && b.x > a.a0 - 3 && b.x < a.a0 + a.w + 3; };
        var order = [], left = items.slice();
        while (left.length) {
          var free = left.filter(function (a) { return !left.some(function (b) { return covers(a, b); }); });
          if (!free.length) {
            var wide = left.filter(function (a) { return a.mw > 90 && left.some(function (b) { return covers(a, b); }); });
            if (wide.length) { var wd = wide.reduce(function (m, a) { return a.w > m.w ? a : m; }); fit(wd, Math.max(90, wd.mw * 0.8)); continue; }
          }
          var pick = (free.length ? free : left).reduce(function (m, a) { return a.r[ed] > m.r[ed] ? a : m; });
          order.push(pick);
          left.splice(left.indexOf(pick), 1);
        }
        var bad = 0;
        var placed = order.map(function (it) {
          var x = it.x, a0 = it.a0, w = it.w, s = 0;
          // a slot is free when the label touches no label in it, its leader runs through no label nearer the line, and no
          // leader from a label farther out runs through it
          var clear = function (k) {
            if ((slots[k] || []).some(function (iv) { return a0 < iv[1] + 8 && iv[0] < a0 + w + 8; })) return false;
            for (var j = 0; j < k; j++) if ((slots[j] || []).some(function (iv) { return x > iv[0] - 3 && x < iv[1] + 3; })) return false;
            for (var m = k + 1; m < slots.length; m++) if ((slots[m] || []).some(function (iv) { return iv[2] > a0 - 3 && iv[2] < a0 + w + 3; })) return false;
            return true;
          };
          while (s <= slots.length && !clear(s)) s++;
          if (s > slots.length) { bad++; s = 0; while ((slots[s] || []).some(function (iv) { return a0 < iv[1] + 8 && iv[0] < a0 + w + 8; })) s++; }
          (slots[s] = slots[s] || []).push([a0, a0 + w, x]);
          it.slot = s;
          return it;
        });
        return { slots: slots, placed: placed, bad: bad };
      }
      lanes.forEach(function (ln) {
        var evs = rows.filter(function (r) { return r[el] === ln.value; }).sort(function (a, b) { return a[ed] < b[ed] ? -1 : 1; });
        if (L.listed) {
          // Apply 3 (FE8-04, FE5-15): labels.listed. The page lists the events' words under the drawing, so the lane keeps
          // its name where it has one, its line and a numbered disc at each event; no label and no leader is drawn. Where
          // two events stand too close for discs, plain dots are drawn and a warning says the list's numbers have no disc
          var llhL = Math.round(small * 1.25);
          var qhL = ln.question ? K.wrap(ln.question, small, x0 - 12, 400).length * llhL + size + 10 : ln.label ? size + 6 : 0;
          var laneHL = Math.max(12, qhL), baseL = y + laneHL;
          laneTops.push([y, laneHL]);
          if (ln.label) c.text(0, y + size, ln.label, { role: 'label', weight: 700 });
          if (ln.question) c.text(0, y + size + small + 6, ln.question, { role: 'tick', fill: 'secondary', max: x0 - 12 });
          var ptsL = evs.map(function (r) { return { x: xs(K.time(r[ed])), r: r }; }), dnL = true;
          for (var li = 1; li < ptsL.length; li++) if (ptsL[li].x - ptsL[li - 1].x < 2 * 8 + 2) dnL = false;
          if (!dnL) c.warn('labels.listed: two events stand too close for numbered discs; plain dots drawn, so the list\u2019s numbers have no disc to match');
          c.line(x0, baseL, x1, baseL, { stroke: 'gridline', width: c.t('line-hairline'), mark: false });
          ptsL.forEach(function (p, i) {
            if (dnL) discs.push([p, baseL, i + 1]);
            else c.circle(p.x, baseL, c.t('dot-vertex-radius'), { fill: 'subject', data: { key: p.r[ek], field: ed, value: p.r[ed] } });
          });
          y = baseL + 26;
          return;
        }
        // stack labels in rows above the lane's line so none overlap and no leader runs through a label (D3-93). A few
        // layouts are tried (labels right of their event where they fit, or left first; three wrap widths) and the first
        // with no leader through a label is kept, else the one with fewest
        var lh = small + 6, llh = Math.round(small * 1.25), best = null;
        [[0.45, false], [0.45, true], [0.35, false], [0.35, true], [0.28, false], [0.28, true], [0.4, false], [0.4, true], [0.32, false], [0.32, true], [0.24, false], [0.24, true]].some(function (v) {
          var r = place_lane(evs, Math.min(260, (x1 - x0) * v[0]), v[1]);
          if (!best || r.bad < best.bad || (r.bad === best.bad && r.slots.length < best.slots.length)) best = r;
          return r.bad === 0;
        });
        var slots = best.slots, placed = best.placed;
        var nslot = Math.max(1, slots.length);
        var sh = [];
        placed.forEach(function (p) { sh[p.slot] = Math.max(sh[p.slot] || 1, p.lines); });
        var off = [], acc = 0;
        for (var si = 0; si < nslot; si++) { off[si] = acc; acc += (sh[si] || 1) * llh + 6; }   // slot 0 sits nearest the line
        var qh = ln.question ? K.wrap(ln.question, small, x0 - 12, 400).length * llh + size + 10 : size + 6;
        var laneH = Math.max(acc + 16, qh);
        laneTops.push([y, laneH]);
        c.text(0, y + size, ln.label, { role: 'label', weight: 700 });
        if (ln.question) c.text(0, y + size + small + 6, ln.question, { role: 'tick', fill: 'secondary', max: x0 - 12 });
        var base = y + laneH;
        void lh;
        // chat 15b (CD-S4, S110): labels.dot_numbers sets each event's place in date order on its dot, a disc in the subject
        // ink with the figure in its label ink, where every two dots in the lane stand a disc and 2 px apart; else plain dots
        var R = 8, dn = !!L.dot_numbers;
        if (dn) { var xs_ = placed.map(function (p) { return p.x; }).sort(function (a, b) { return a - b; }); for (var di = 1; di < xs_.length; di++) if (xs_[di] - xs_[di - 1] < 2 * R + 2) dn = false; if (!dn) c.warn('labels.dot_numbers: two events stand too close for numbered dots; plain dots drawn'); }
        placed.forEach(function (p) {
          var ty = base - 12 - off[p.slot] - (p.lines - 1) * llh;
          c.line(p.x, ty + (p.lines - 1) * llh + 4, p.x, base, { stroke: 'leader', width: c.t('line-hairline'), mark: false });
          c.text(p.a0, ty, p.yr, { role: 'tick', weight: 700, halo: true });
          c.text(p.a0 + p.yw, ty, p.nm, { role: 'tick', halo: true, max: p.lines > 1 ? p.mw - p.yw + 1 : undefined });
          if (!dn) c.circle(p.x, base, c.t('dot-vertex-radius'), { fill: 'subject', data: { key: p.r[ek], field: ed, value: p.r[ed] } });
        });
        c.line(x0, base, x1, base, { stroke: 'gridline', width: c.t('line-hairline'), mark: false });
        // the numbered discs paint last, over the lane's line and the axis, so no line crosses a figure
        if (dn) placed.slice().sort(function (a, b) { return a.x - b.x; }).forEach(function (p) { discs.push([p, base, evs.indexOf(p.r) + 1]); });
        y = base + 26;
      });
      // the bands sit under every lane: drawn now, then moved to the start of the drawing so the events paint over them
      var n0 = c._els.length;
      bands.forEach(function (b) {
        var a = xs(b.from), z = xs(b.to + 1);
        c.rect(a, top - 6, z - a, y - top - 14, { fill: 'band', mark: false });
      });
      var under = c._els.splice(n0);
      c._els.splice.apply(c._els, [start_i, 0].concat(under));
      bands.forEach(function (b, bi) {
        var z = xs(b.to + 1), up = brow[bi] * 34;
        if (b.label) c.text(Math.min(z - 4, W), top - 10 - (b.note ? 16 : 0) - up, b.label, { role: 'tick', weight: 700, anchor: 'end' });
        if (b.note) c.text(Math.min(z - 4, W), top - 10 - up, b.note, { role: 'tick', fill: 'secondary', anchor: 'end' });
      });
      var ay = y - 4;
      var draw_discs = function () {
        discs.forEach(function (d) {
          c.circle(d[0].x, d[1], 8, { fill: 'subject', data: { key: d[0].r[ek], field: ed, value: d[0].r[ed] } });
          c.text(d[0].x, d[1] + small * 0.35, String(d[2]), { role: 'tick', weight: 700, anchor: 'middle', fill: 'label-on-subject', tnum: true });
        });
      };
      (L.axis_years || K.ticks(lo, hi, 6)).forEach(function (yr) {
        if (yr < lo || yr > hi) return;
        var yw = c.measure(String(yr), 'tick');
        c.text(Math.min(xs(yr), W - yw / 2), ay, String(yr), { role: 'tick', anchor: 'middle' });
        // labels.listed: a tick at each January 1 the axis names, from the axis toward its year
        if (L.listed) c.line(xs(yr), ay - small - 6, xs(yr), ay - small + 1, { stroke: 'baseline', width: c.t('line-baseline'), mark: false });
      });
      c.line(x0, ay - small - 6, x1, ay - small - 6, { stroke: 'baseline', width: c.t('line-baseline'), mark: false });
      draw_discs();
      c.height(ay + 6);
    }
  });
})(globalThis.OAChart);
