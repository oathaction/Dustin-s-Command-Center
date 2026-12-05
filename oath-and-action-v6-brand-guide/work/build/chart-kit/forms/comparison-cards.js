/* Comparison cards (coverage plan 3.16, core; S91). Two or three options side by side, one card each, every card one
 * width and one height with a hairline edge and no fill, its name first and then the same fields in the same order, as
 * live HTML text (R4-3): a list of cards whose fields are a term and its value. One card a row on a phone. No ink by
 * option (the data lead's round 4 ruling (b)). A field the law leaves empty prints the file's own words.
 * encode: key (the row's key), name (text: the option's name).
 * labels: fields ([{field, label, format (a kit format, default text), notes ({key: a line printed under that card's
 * value})}]), in the order every card prints them; rows (true: each field on one line across the cards that stand side
 * by side, kit.css .oac-h-rows). A "lines" field with key: true sets each line's opening figure in the numeral key, a
 * square in the subject ink (.oac-h-key, its line .oac-h-keyed), as the process explainer numbers its steps (chat 15b,
 * CR-S14); kit.css stays as approved, so the page that places the card carries the two rules (report-page.css for S103). */
(function (K) {
  'use strict';
  K.register_chart({
    form: 'comparison-cards', name: 'Comparison Cards', family: 'infographics',
    encode: { key: 'id', name: 'text' },
    labels: ['fields', 'rows'],
    phone: 'same',
    html: function (h) {
      var ek = h.field('key'), en = h.field('name'), fs = h.labels.fields || [];
      // labels.rows: each field on one line across the cards where they stand side by side (kit.css .oac-h-rows, DD-I12)
      return '<ul class="oac-h-cards' + (h.labels.rows ? ' oac-h-rows' : '') + '" role="list">' + h.rows.map(function (r, i) {
        return '<li class="oac-h-item"' + h.row(i) + '><p class="oac-h-name">' + h.words(r[en]) + '</p><dl class="oac-h-fields">' +
          fs.map(function (f) {
            var v = r[f.field], note = (f.notes || {})[String(r[ek])];
            // chat 15 (the data lead's request): format "lines" sets a value's "; " parts one to a line, each after the
            // first in its own paragraph of the value's style
            // chat 15b (CR-S14): with key, each line its own paragraph, its figure in the numeral key and its words hung after it
            var keyed = function (x) { var m = /^(\d+) (.*)$/.exec(x); return '<p class="oac-h-v oac-h-keyed">' + (m ? '<span class="oac-h-key">' + m[1] + '</span> ' + h.words(m[2]) : h.words(x)) + '</p>'; };
            var val = f.format === 'lines' && f.key ? String(v === null || v === undefined ? '' : v).split('; ').map(keyed).join('')
              : f.format === 'lines' ? String(v === null || v === undefined ? '' : v).split('; ').map(function (x, j) { return j ? '<p class="oac-h-v">' + h.words(x) + '</p>' : h.words(x); }).join('')
              : h.words(h.fmt(v, f.format || 'text'));
            return '<dt class="oac-h-k">' + h.words(f.label) + '</dt><dd class="oac-h-v">' + val +
              (note ? '<p class="oac-h-small">' + h.words(note) + '</p>' : '') + '</dd>';
          }).join('') + '</dl></li>';
      }).join('') + '</ul>';
    }
  });
})(globalThis.OAChart);
