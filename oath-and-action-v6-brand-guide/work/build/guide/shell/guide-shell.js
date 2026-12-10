// Oath & Action Brand Guide, Edition 06: the guide shell's script. guide_build.py inlines it at the end of the page.
// Built from the Gate 1 wireframe's interaction model (work/boards/phase-1/navigation/wireframe.js):
// marks the current part, chapter and rule; moves focus to the heading a link lands on (or to the target itself when it
// holds none); offers a way back after a cross-reference, right after the heading that took focus; runs the phone menu
// as a modal dialog; makes a specimen frame or code block a named, keyboard-scrollable group only while it overflows;
// switches wide comparison frames between true size and fit to window; hides the rail once the full-width appendix
// reaches it; and drives the Copy buttons with a status line. Fix pass, November 6, 2026: AX-S1, AX-S3, AX-S11, AX-S12, D2-251.
// Apply fix pass, November 7, 2026: Fit to window is offered only where it keeps every text at 13 px or more (CA-M1, CA-N9).
// Q1 to Q4 pass, November 8, 2026: a frame takes 32 px sides where that holds its stage whole at true size (CD-S9).
// Round 3 fix pass, November 10, 2026: the tokens.css button saves a zip through the host where one answers (DR-192,
// D2-964); from 80em a fixed plate wider than its column breaks out over the rail where the page holds it whole (CA-S13).
// Gate 2, November 11, 2026: a step of the "Where to start" page offers the way back to itself (D2-1698); the fix pass
// snaps openers, the pillar row's icons and the colophon's lockmark onto whole device pixels.
// Phase 3 round 4, November 13, 2026: print opens every closed disclosure (Rule 18.8); a reform chooser's status line
// (Rule 15.20). Round 5, November 14, 2026: the local contents marks a labeled extra it lists (R5-2a); a link in the
// chart guide offers the way back to the form it left. Fix pass after rounds 4 and 5, November 16, 2026: every offset
// under the masthead follows its real height (AX-M1).
(function () {
  'use strict';
  var $ = function (s, r) { return (r || document).querySelector(s); };
  var $$ = function (s, r) { return Array.prototype.slice.call((r || document).querySelectorAll(s)); };

  var header = $('.masthead');
  var tracked = $$('[data-track]');
  var where = $('#where');
  var menuWhere = $('#menu-where-text');
  var rail = $('.rail');
  var menu = $('#menu');
  var menuBtn = $('#menubtn');
  var menuScroll = $('.menu-scroll');
  var appendix = $('#proofs');
  var current = null, currentRule = null;
  var pinnedUntil = 0;
  var pendingReturn = null;

  function keepInView(el, box, foot) {
    if (!el || !box) return;
    var e = el.getBoundingClientRect(), b = box.getBoundingClientRect(), f = foot || 8;
    if (e.top < b.top + 8) box.scrollTop -= (b.top + 8 - e.top);
    else if (e.bottom > b.bottom - f) box.scrollTop += (e.bottom - b.bottom + f);
  }
  function sectionFor(el) { return el && el.closest ? el.closest('[data-track]') : null; }

  // Apply 1 (FE6-05, under the accessibility lead's ruling R5): the loading aid. While the root carries oa-loading, the
  // stylesheet lets the browser skip the layout of a chapter far from the window (content-visibility: auto), which
  // about halves the time the page takes to parse. A skipped chapter is also left out of the accessibility tree, so
  // the rule never stays: once this script has started, it releases the chapters one at a time in idle time, nearest
  // the window first, each for good (oa-live), and when the last is out it takes both classes off, so the page stands
  // exactly as a page with no rule stands. A chapter the reader reaches before its turn (a jump, Tab, the browser's
  // find, a scroll) is released the moment the browser draws it. The shell measures a chapter's plates when it is
  // released, never before: a skipped chapter is laid out inside its stand-in height, and its figures there are not
  // its real ones. "waiting" holds the chapters not yet released; with no aid it is empty and everything is measured
  // at the start, as before.
  var rootEl = document.documentElement;
  var waiting = rootEl.classList.contains('oa-loading') ? $$('section.chapter') : [];
  function held(el) { return !!el.closest('section.chapter:not(.oa-live)'); }
  // the elements a measuring pass reads: inside one released chapter, or everything outside the chapters still waiting
  function scoped(sel, root) {
    if (root) return $$(sel, root);
    return waiting.length ? $$(sel).filter(function (el) { return !held(el); }) : $$(sel);
  }

  // AX-M1 (fix pass after rounds 4 and 5, DR-278 (a)): the masthead's real height, less its 1 px rule, goes on the root
  // as --head-real, which the stylesheet's --head-h takes in place of its two bars' sum. Where the part links wrap to a
  // second line (1024 to 1362 px), where the menu button drops under the wordmark (360 to 372 px) and with large text,
  // the sum fell short: a rail link that took focus could sit wholly under the masthead, and every group and way back a
  // link landed on sat partly under it. Read now, before the first landing, and again whenever the masthead changes
  // size. Where the masthead fits its two bars, the value equals the sum, so nothing there moves. A masthead that is not
  // drawn (print hides it) keeps the last value, which print's own --head-h does not read.
  var headReal = '';
  function headHeight() {
    if (!header) return;
    var r = header.getBoundingClientRect();
    if (!r.height) return;
    var cs = getComputedStyle(header);
    var v = Math.round((r.height - parseFloat(cs.borderTopWidth) - parseFloat(cs.borderBottomWidth)) * 100) / 100 + 'px';
    if (v !== headReal) { headReal = v; document.documentElement.style.setProperty('--head-real', v); }
  }
  headHeight();
  if (header && window.ResizeObserver) new ResizeObserver(function () { headHeight(); }).observe(header);

  function setCurrent(sec) {
    if (sec === current) return;
    current = sec;
    $$('[data-loc][aria-current]').forEach(function (a) { a.removeAttribute('aria-current'); });
    $$('[data-part-link][aria-current]').forEach(function (a) { a.removeAttribute('aria-current'); });
    var label = sec ? sec.getAttribute('data-label') : 'Cover';
    if (where) where.textContent = label;
    if (menuWhere) menuWhere.textContent = label;
    if (!sec) return;
    var loc = sec.id === 'proofs' ? ['proofs', 'proofs-item'] : [sec.id];
    loc.forEach(function (id) { $$('[data-loc="' + id + '"]').forEach(function (a) { a.setAttribute('aria-current', 'location'); }); });
    var part = sec.getAttribute('data-part') || (sec.id === 'contents' ? 'contents' : null);
    if (part) $$('[data-part-link="' + part + '"]').forEach(function (a) { a.setAttribute('aria-current', 'location'); });
    // CA-S8: clear of the rail's "More below" cue. Apply 1 (FE6-19): 160 px, up from 88, so the reader's own chapter,
    // a two-line title included, stands whole above the cue's fade and never at the rail's bottom edge
    keepInView($('.rail [data-loc="' + sec.id + '"]'), rail, 160);
    railMore();
  }

  // The current rule inside a chapter is marked in that chapter's "In this chapter" list. Phase 3 round 5 (R5-2a): so is a
  // labeled extra the list names, a figure with data-oa-contents and its id, such as chapter 14's "Choose a chart".
  function setRule(chapter, line) {
    var rules = chapter ? $$('.rule, .closer, [data-oa-contents][id]', chapter) : [];
    var cur = null;
    for (var i = 0; i < rules.length; i++) { if (rules[i].getBoundingClientRect().top <= line) cur = rules[i]; else break; }
    if (cur === currentRule) return;
    if (currentRule) $$('.local-toc a[aria-current]').forEach(function (a) { a.removeAttribute('aria-current'); });
    currentRule = cur;
    var toc = chapter ? $('.local-toc', chapter) : null;
    var a = cur && toc ? $('a[href="#' + cur.id + '"]', toc) : null;
    if (a) a.setAttribute('aria-current', 'true');
    // CD ST-S1, BC S19 (Phase 3 round 1 fix pass): a chapter with groups shows its groups, the one in view open, and the
    // list scrolls to keep the current rule in sight
    if (toc && toc.hasAttribute('data-groups')) {
      toc.setAttribute('data-collapse', '');
      var g = a ? a.closest('.toc-group') : null;
      $$('.toc-group.is-open', toc).forEach(function (x) { if (x !== g) x.classList.toggle('is-open', false); });
      if (g) g.classList.add('is-open');
    }
    if (a && toc && toc.scrollHeight > toc.clientHeight + 1) {
      // BC S17 (round 2 fix pass): the open group's head stays in sight with the current rule where both fit, and the list
      // never stops with a line cut under its top rule
      var head = g ? $('a', g) : null, tb = toc.getBoundingClientRect();
      if (head && head !== a && a.getBoundingClientRect().bottom - head.getBoundingClientRect().top <= toc.clientHeight - 24) {
        var ht = head.getBoundingClientRect().top;
        if (ht < tb.top + 8) toc.scrollTop -= (tb.top + 8 - ht);
        else keepInView(a, toc, 16);
      } else keepInView(a, toc, 16);
      snapTop(toc, a, 16);
    }
  }
  // the first line cut by a list's top edge comes into whole view; BC-S15 (round 3 fix pass): where that would push the
  // current rule (keep) under the list's foot, the cut line leaves the top instead, so the current rule stays whole
  function snapTop(box, keep, foot) {
    var top = box.getBoundingClientRect().top + box.clientTop, bottom = top + box.clientHeight, links = $$('a', box);
    for (var i = 0; i < links.length; i++) {
      var r = links[i].getBoundingClientRect();
      if (!r.height) continue;
      if (r.top < top && r.bottom > top) {
        var up = top - r.top, k = keep ? keep.getBoundingClientRect() : null;
        if (k && k.bottom + up > bottom - (foot || 0) && k.top - (r.bottom - top) >= top) box.scrollTop += (r.bottom - top);
        else box.scrollTop -= up;
        return;
      }
      if (r.top >= top) return;
    }
  }

  // From 90em the appendix spans the whole page and slides over the rail; once it reaches the rail, the rail is hidden,
  // so no link under the appendix can take focus out of sight. A plate frame that breaks out over the rail (CA-S13)
  // hides it the same way while the two overlap.
  // CA-S8 (round 2): the rail says "More below" at its foot while it can scroll further down
  function railMore() {
    if (!rail) return;
    rail.classList.toggle('can-scroll', rail.scrollHeight - rail.scrollTop - rail.clientHeight > 4);
  }
  if (rail) { rail.addEventListener('scroll', railMore, { passive: true }); window.addEventListener('resize', railMore); window.addEventListener('load', railMore); railMore(); }

  function railCover() {
    if (!rail) return;
    var rr = rail.getBoundingClientRect();
    var covered = !!appendix && window.matchMedia('(min-width: 90em)').matches && appendix.getBoundingClientRect().top < rr.bottom;
    if (!covered) covered = $$('.plate.is-breakout > .plate-scroll, .plate.is-breakout-head > .plate-head').some(function (b) {
      var r = b.getBoundingClientRect(); return r.top < rr.bottom && r.bottom > rr.top && r.left < rr.right;
    });
    rail.classList.toggle('is-covered', covered);
  }

  // The current section is the last one whose top has passed a line a quarter of the way down the window.
  function compute() {
    var line = header.getBoundingClientRect().bottom + window.innerHeight * 0.25;
    var cur = null;
    for (var i = 0; i < tracked.length; i++) { if (tracked[i].getBoundingClientRect().top <= line) cur = tracked[i]; else break; }
    setRule(cur && cur.classList.contains('chapter') ? cur : null, line);
    return cur;
  }
  var ticking = false, pinTimer = null;
  window.addEventListener('scroll', function () {
    if (ticking) return;
    ticking = true;
    requestAnimationFrame(function () {
      ticking = false;
      railCover();
      var wait = pinnedUntil - Date.now();
      if (wait > 0) { clearTimeout(pinTimer); pinTimer = setTimeout(function () { setCurrent(compute()); }, wait + 20); return; }
      setCurrent(compute());
    });
  }, { passive: true });

  // Cross-references remember where the reader came from. Phase 3 round 5 (the accessibility lead's 1.6): so does a link
  // marked data-oa-xref, which keeps its own look, and any block with an id and data-return-label is a place to return
  // to, such as a form's item in chapter 14's "Choose a chart".
  document.addEventListener('click', function (e) {
    var a = e.target.closest && e.target.closest('a.xref, a[data-oa-xref]');
    if (!a) return;
    // Gate 2 (D2-1698): a step of "Where to start" is its own origin, so the way back lands on that step
    var origin = a.closest('.route-step[id], .rule[id], .closer[id], .rule-group[id], [data-return-label][id], [data-track]');
    var sec = sectionFor(a);
    if (!origin || !sec) return;
    var what = '';
    if (origin.hasAttribute('data-return-label')) what = origin.getAttribute('data-return-label');
    else if (!origin.matches('[data-track]')) {
      var h = origin.querySelector('h3, .rg-head');
      what = h ? h.textContent.replace(/\s+/g, ' ').trim().replace(/[.:]$/, '') : '';
    }
    pendingReturn = { id: origin.id, label: (what ? what + ', ' : '') + sec.getAttribute('data-label') };
  });

  function onHash() {
    var id = decodeURIComponent(location.hash.slice(1));
    $$('.return').forEach(function (p) { p.hidden = true; p.textContent = ''; });
    if (!id) { pendingReturn = null; return; }
    var target = document.getElementById(id);
    if (!target) { pendingReturn = null; return; }
    // Apply 1 (B33, the fold of chapters 20 and 21): a target inside a closed disclosure opens it, so the page lands on
    // something drawn; the browser could not scroll to a part that was not drawn, so the script does
    var shut = target.parentElement && target.parentElement.closest('details:not([open])'), opened = !!shut;
    for (; shut; shut = shut.parentElement && shut.parentElement.closest('details:not([open])')) shut.open = true;
    if (opened) target.scrollIntoView();
    // a V5 alias such as #grid stands at the top of its new chapter
    var host = target.classList.contains('alias') ? target.parentElement : target;
    var sec = sectionFor(host);
    if (sec) { setCurrent(sec); pinnedUntil = Date.now() + 600; }
    // Focus moves to the heading the link points at, so the next Tab continues from there. A target with no heading
    // (a group block, a table row inside a specimen) takes focus itself (AX-S11).
    var h = host.matches('h1, h2, h3') ? host : host.querySelector('h1, h2, h3');
    if (host.id === 'main') h = host;
    if (!h && host !== document.body) h = host;
    if (h) { if (!h.hasAttribute('tabindex')) h.setAttribute('tabindex', '-1'); h.focus({ preventScroll: true }); }
    if (pendingReturn && sec && pendingReturn.id !== id) {
      // the way back sits right after the heading that took focus, so the next Tab reaches it (AX-S1)
      var own = host.matches('.rule, .closer, .rule-group, .proof-group') ? host.querySelector(':scope > .return') : null;
      // Gate 2 (D2-1698): a target inside a specimen, such as a house rule in a plate that "Where to start" opens, gets
      // its way back right after that plate, so the next Tabs reach it, rather than at the top of the chapter
      var plate = !own && host.closest('.plate');
      if (plate) {
        own = plate.nextElementSibling && plate.nextElementSibling.matches('.return--after') ? plate.nextElementSibling : null;
        if (!own) { own = document.createElement('p'); own.className = 'return return--after'; own.hidden = true; plate.insertAdjacentElement('afterend', own); }
      }
      var slot = own || $('.return', sec);
      if (slot) {
        var back = document.createElement('a');
        back.href = '#' + pendingReturn.id;
        back.textContent = 'Return to ' + pendingReturn.label;
        slot.appendChild(back);
        slot.hidden = false;
      }
    }
    pendingReturn = null;
  }
  window.addEventListener('hashchange', onHash);

  // Phone menu: a modal dialog with one navigation block, every part and chapter in it.
  // Apply 1 (FE6-07): the dialog stands straight after the masthead, and a short script written right after it opens it,
  // closes it (its button, the backdrop, a link inside) and returns focus to Menu, so Menu answers while the page is
  // still parsing. Its listeners run before these. Here the current place takes focus as the menu opens, and a link
  // lands as every hash does, with focus on its heading.
  if (menu && menuBtn) {
    menuBtn.addEventListener('click', function () {
      if (!menu.open) menu.showModal();
      var cur = $('a[aria-current]', menu);
      if (cur) { keepInView(cur, menuScroll); cur.focus(); } else { $('#menuclose').focus(); }
    });
    menu.addEventListener('click', function (e) {
      var a = e.target.closest && e.target.closest('a[href^="#"]');
      if (!a) return;
      e.preventDefault();
      menu.oaNav = 1;
      menu.oaLate = '';
      if (menu.open) menu.close();
      var href = a.getAttribute('href');
      if (location.hash === href) onHash(); else location.hash = href;
      var t = document.getElementById(href.slice(1));
      if (t && location.hash === href) t.scrollIntoView();
    });
    window.addEventListener('resize', function () { if (menu.open && window.matchMedia('(min-width: 64em)').matches) menu.close(); });
  }

  // A flowing stage whose content cannot shrink to the column (a wide table on a 360 px phone) grows to hold it, so the
  // keyline always encloses the content and the frame scrolls in its place (B1).
  // Q14d-7 (DR-400): content that runs past its specimen box (.sx-w) only into the inset's padding never makes the stage
  // overflow, so the stage also grows by the in-flow content's reach past its box, and the frame keeps both margins.
  // Marks placed absolutely (crop marks drawn outside a photograph by design), a drawing's inside and anything a box
  // clips are not counted.
  function inflowOver(box) {
    var cs = getComputedStyle(box), r = box.getBoundingClientRect();
    var edge = r.left + box.clientLeft + box.clientWidth - parseFloat(cs.paddingRight), max = edge;
    (function walk(el) {
      for (var i = 0; i < el.children.length; i++) {
        var c = el.children[i], cc = getComputedStyle(c);
        if (cc.position === 'absolute' || cc.position === 'fixed' || cc.display === 'none' || c.tagName === 'STYLE') continue;
        var cr = c.getBoundingClientRect();
        if (cr.width > 0 && cr.right > max) max = cr.right;
        if (c.namespaceURI !== 'http://www.w3.org/2000/svg' && cc.overflowX === 'visible') walk(c);
      }
    })(box);
    return max - edge;
  }
  function hugFlowing(root) {
    scoped('.plate-stage:not([data-width]):not([data-pending])', root).forEach(function (st) {
      st.style.minWidth = '';
      var over = st.scrollWidth - st.clientWidth;
      if (over > 1) st.style.minWidth = Math.ceil(st.offsetWidth + over + parseFloat(getComputedStyle(st).paddingRight)) + 'px';
      var inner = 0;
      $$('.sx-w', st).forEach(function (box) { if (box.scrollWidth > box.clientWidth + 1) inner = Math.max(inner, inflowOver(box)); });
      if (inner > 1) st.style.minWidth = Math.ceil(st.offsetWidth + inner) + 'px';
    });
  }

  // CD-S9 (Q1 to Q4 pass): a frame whose stage would scroll inside its usual sides (48 px from 48em) tries the narrower
  // sides of .is-snug (32 px, set in the stylesheet) and keeps them only where the stage then fits whole, so it sits
  // centered at true size with no hint and no tab stop. A frame that fits today keeps its sides, and one that still
  // overflows at 32 px keeps them too and scrolls as before. The stage's need is its layout width at true size, which a
  // Fit to window scale does not change. Where .is-snug narrows nothing (phones, the appendix), the frame keeps its sides.
  function snug(root) {
    var boxes = scoped('.plate-scroll', root);
    var sides = function (b) { var cs = getComputedStyle(b); return parseFloat(cs.paddingLeft) + parseFloat(cs.paddingRight); };
    var tries = [];
    boxes.forEach(function (b) {
      var st = $('.plate-stage', b); if (!st) return;
      var need = Math.max(st.offsetWidth, st.scrollWidth);
      if (need + sides(b) > b.clientWidth + 1) tries.push({ box: b, need: need });
    });
    tries.forEach(function (t) { t.box.classList.add('is-snug'); });
    tries.filter(function (t) { return t.need + sides(t.box) > t.box.clientWidth; })
      .forEach(function (t) { t.box.classList.remove('is-snug'); });
  }
  // CA-S13 (round 3): from 80em, a chapter plate whose fixed stage does not fit its column at true size, even inside
  // the narrow sides, takes the room to its left, over the rail, out to the page's own margin, where that holds the
  // stage whole. Its frame and stage move, centered in the wider frame; its head and caption stay on the text column.
  // The appendix spans the page already, and a stage too wide for the page keeps its frame and scrolls as before.
  function breakout(root) {
    var pageBox = $('.frame');
    var on = !!pageBox && window.matchMedia('(min-width: 80em)').matches;
    var edge = 0, side = 0;
    if (on) {
      edge = pageBox.getBoundingClientRect().left + parseFloat(getComputedStyle(pageBox).paddingLeft);
      var rs = getComputedStyle(document.documentElement), tok = rs.getPropertyValue('--oa-space-400').trim();
      side = /rem$/.test(tok) ? parseFloat(tok) * parseFloat(rs.fontSize) : (parseFloat(tok) || 32);
    }
    scoped('.chapter .plate > .plate-scroll[data-width]', root).forEach(function (b) {
      var fig = b.parentElement, st = $('.plate-stage', b);
      fig.classList.toggle('is-breakout', false); fig.style.setProperty('--bo', '0px');
      if (!on || !st) return;
      var reach = Math.floor(fig.getBoundingClientRect().left - edge);
      var need = Math.max(st.offsetWidth, st.scrollWidth) + 2 * side;
      if (reach >= 1 && need > b.clientWidth + 1 && need <= b.clientWidth + reach) {
        fig.style.setProperty('--bo', reach + 'px');
        fig.classList.toggle('is-breakout', true);
      }
    });
    // round 2 (call 13): a flowing stage marked data-breakout, such as chapter 26's token table, whose columns need the
    // room, takes all of it from 80em, out to the page's own margin
    // the creative director's R1 (DR-191's second pass): its label row and rule go out with it, so the stage never hangs
    // past its own head
    scoped('.chapter .plate > .plate-scroll[data-breakout]', root).forEach(function (b) {
      var fig = b.parentElement;
      fig.classList.toggle('is-breakout', false); fig.classList.toggle('is-breakout-head', false); fig.style.setProperty('--bo', '0px');
      if (!on) return;
      var reach = Math.floor(fig.getBoundingClientRect().left - edge);
      if (reach >= 1) { fig.style.setProperty('--bo', reach + 'px'); fig.classList.toggle('is-breakout', true); fig.classList.toggle('is-breakout-head', true); }
    });
  }
  // Every frame returns to its usual sides first, so the flowing stages and the tests above all measure from there.
  function sizeFrames(root) {
    scoped('.plate-scroll.is-snug', root).forEach(function (b) { b.classList.remove('is-snug'); });
    hugFlowing(root);
    breakout(root);
    snug(root);
  }

  // A frame or code block that overflows becomes a focusable group named for what it holds, so a keyboard can scroll
  // it; one that fits stays out of the Tab order (AX-S3). Groups stay out of the landmark list. A plate that scrolls
  // shows its hint in the plate head, before the specimen (AX-S12).
  function frames(root) {
    scoped('[data-plate-scroll]', root).forEach(function (box) {
      var wide = box.scrollWidth > box.clientWidth + 1;
      var tall = box.matches('pre') && box.scrollHeight > box.clientHeight + 1;
      var fig = box.closest('.plate');
      if (fig) {
        fig.classList.toggle('is-wide', wide);
        var hint = $('.plate-hint', fig);
        if (hint) hint.hidden = !wide;
      }
      var name = box.getAttribute('data-frame-name') || 'Frame';
      if (wide || tall) {
        box.setAttribute('tabindex', '0');
        box.setAttribute('role', 'group');
        // round 2 (CA-S2): the name says which way the frame scrolls; a code panel holds code, not a piece at true size
        var way = wide && tall ? 'down and sideways' : wide ? 'sideways' : 'down';
        box.setAttribute('aria-label', fig && !box.matches('pre') ? name + ', at true size. Scroll ' + way + ' to see all of it.' : name + '. Scroll ' + way + ' to see all of it.');
      } else if (box.hasAttribute('tabindex')) {
        ['tabindex', 'role', 'aria-label'].forEach(function (k) { box.removeAttribute(k); });
      }
    });
  }

  // True size or fit to window, for the wide comparison frames (D2-251). True size is the default; fit scales the whole
  // stage to the frame's inner width and says by how much.
  function applyFit(fig) {
    var box = $('.plate-scroll', fig), wrap = $('.plate-fit', fig), stage = $('.plate-stage', fig), size = $('.plate-size', fig);
    if (!box || !wrap || !stage) return;
    var on = fig.getAttribute('data-fit') === 'fit';
    stage.style.transform = ''; stage.style.transformOrigin = ''; wrap.style.width = ''; wrap.style.height = '';
    var cs = getComputedStyle(box);
    var avail = box.clientWidth - parseFloat(cs.paddingLeft) - parseFloat(cs.paddingRight);
    var w = stage.offsetWidth, hgt = stage.offsetHeight;
    var s = on ? Math.min(1, avail / w) : 1;
    if (on && s < 1) {
      stage.style.transformOrigin = '0 0'; stage.style.transform = 'scale(' + s + ')';
      wrap.style.width = (w * s) + 'px'; wrap.style.height = (hgt * s) + 'px';
    }
    if (size) size.textContent = on ? (s < 1 ? 'Fit to window, ' + Math.round(s * 100) + ' percent of true size' : 'Fits at true size, ' + w.toLocaleString('en-US') + ' px wide') : size.getAttribute('data-true');
  }
  // Apply 1 (FE10-15, FE13-09; the accessibility lead's ruling R1): the switch is Rule 18.3's radio group. A choice
  // applies at once, on the radio's change, and focus stays on the radio. The size line says the result, and it is a
  // status from the moment the switch first shows (offerFit), so a screen reader hears the new size after a choice.
  function setFit(fig, mode) {
    fig.setAttribute('data-fit', mode);
    $$('.fit-switch input', fig).forEach(function (x) { x.checked = x.value === mode; });
    applyFit(fig);
  }
  document.addEventListener('change', function (e) {
    var r = e.target;
    if (!r.matches || !r.matches('.fit-switch input') || !r.checked) return;
    setFit(r.closest('.plate'), r.value);
    frames();
    snapStages();
  });

  // Fix pass (CA-M1, CA-N9): every fixed-width plate carries the switch, hidden. It shows only where the stage is wider
  // than its frame and fitting it keeps the smallest text at 13 px or more, the guide's floor (Rule 06.1). Elsewhere
  // the frame scrolls at true size. The smallest text is measured at true size, SVG text at its drawn size.
  var FLOOR = 13;
  function smallestText(stage) {
    var keep = stage.style.transform; stage.style.transform = '';
    var min = Infinity;
    $$('*', stage).forEach(function (el) {
      if (/^(script|style|title|desc|defs)$/i.test(el.tagName) || el.closest('title, desc, defs, .vh')) return;
      var own = false;
      for (var n = el.firstChild; n; n = n.nextSibling) { if (n.nodeType === 3 && n.textContent.trim()) { own = true; break; } }
      if (!own) return;
      var r = el.getBoundingClientRect(); if (r.width === 0 && r.height === 0) return;
      var cs = getComputedStyle(el); if (cs.visibility === 'hidden') return;
      var size = parseFloat(cs.fontSize);
      if (el instanceof SVGElement) {
        var svg = el.closest('svg'), vb = svg && svg.viewBox && svg.viewBox.baseVal;
        if (vb && vb.width) size = size * svg.getBoundingClientRect().width / vb.width;
      }
      if (size < min) min = size;
    });
    stage.style.transform = keep;
    return min;
  }
  function offerFit(root) {
    scoped('.plate--fit', root).forEach(function (fig) {
      var sw = $('.fit-switch', fig), box = $('.plate-scroll', fig), stage = $('.plate-stage', fig);
      if (!sw || !box || !stage) return;
      var cs = getComputedStyle(box);
      var avail = box.clientWidth - parseFloat(cs.paddingLeft) - parseFloat(cs.paddingRight);
      var s = Math.min(1, avail / stage.offsetWidth);
      var ok = s < 0.999 && smallestText(stage) * s >= FLOOR - 0.05;
      // ruling R1: a switch that is withdrawn checks True size first; one that shows makes the size line a status
      // before any choice changes its words; and a radio the browser restored on a reload sets the plate to match it
      if (!ok && fig.getAttribute('data-fit') === 'fit') setFit(fig, 'true');
      var size = $('.plate-size', fig), on = $('input:checked', sw);
      if (ok && size && !size.hasAttribute('role')) size.setAttribute('role', 'status');
      sw.hidden = !ok;
      if (ok && on && on.value !== (fig.getAttribute('data-fit') || 'true')) setFit(fig, on.value);
    });
  }

  // Stage C, round 1 (D2-1332): a fixed-width plate's stage lands on a whole device pixel, so a piece shown at true size
  // draws sharp at 1x. The text above a plate sets fractional line heights, so its top can fall between pixels. One pass
  // reads every stage's place, a second sets the CSS translate property by the fraction: it moves the drawing alone,
  // never what follows it. A plate set to Fit to window is scaled, so it is left as it is.
  // Gate 2 fix pass (the identity designer's check): an opener's stage flows with the column, and lands between pixels as
  // often as a fixed one, so it snaps too; so do the front page's 24 px pillar icons and the colophon's 24 px lockmark,
  // each on its own, so every pixel-grid master sits on whole device pixels at 1x (Rule 08.2, DR-179).
  function snapStages() {
    var st = scoped('.plate-stage[data-width], .plate--opener .plate-stage, .prow-ic, .sign-mark');
    st.forEach(function (s) { s.style.translate = ''; });
    var d = window.devicePixelRatio || 1;
    var off = st.map(function (s) {
      if (s.closest('.plate--fit[data-fit="fit"]')) return null;
      var r = s.getBoundingClientRect(), x = (r.left + window.scrollX) * d, y = (r.top + window.scrollY) * d;
      return [(Math.round(x) - x) / d, (Math.round(y) - y) / d];
    });
    st.forEach(function (s, i) {
      var o = off[i];
      if (o && (Math.abs(o[0]) > 0.001 || Math.abs(o[1]) > 0.001)) s.style.translate = o[0].toFixed(3) + 'px ' + o[1].toFixed(3) + 'px';
    });
  }

  var rt = null;
  window.addEventListener('resize', function () {
    clearTimeout(rt);
    rt = setTimeout(function () { sizeFrames(); scoped('.plate--fit[data-fit="fit"]').forEach(applyFit); offerFit(); frames(); railCover(); snapStages(); }, 120);
  });

  // The token downloads (round 2, November 10, 2026; DR-192 and D2-964 in round 3; tokens.json in stage C round 1,
  // DR-214). The page carries each file once, as a link marked data-oa-file: tokens.css in the colophon, tokens.json in
  // Rule 26.8. Every button marked data-oa-download="<that link's id>" starts that file's download where the reader is.
  // Published, the page sits in a host that saves a file only through its own call, which refuses a .css or .json name.
  // Where window.claude reaches the host's downloads capability, every button offers the zip the build packed beside
  // its link, holding the one file, and says so. The host asks the reader before it saves. Declined: nothing more. Any
  // other refusal: the buttons go back to the plain links, and the one clicked starts. With no host, the links work.
  var dlFiles = $$('a[data-oa-file][id]');
  var dlHost = null;   // the host's downloads namespace, once it resolves
  function dlPlain(l) { return l.getAttribute('data-oa-file-words') || l.getAttribute('data-oa-css-words') || l.textContent; }
  function dlWords(zip) {
    dlFiles.forEach(function (l) {
      var w = zip && l.getAttribute('data-oa-zip') ? (l.getAttribute('data-oa-zip-words') || dlPlain(l)) : dlPlain(l);
      $$('a[data-oa-download="' + l.id + '"]').concat([l]).forEach(function (a) { a.textContent = w; });
    });
  }
  if (dlFiles.some(function (l) { return l.getAttribute('data-oa-zip'); }) && window.claude && typeof window.claude.use === 'function') {
    try {
      Promise.resolve(window.claude.use('downloads')).then(function (ns) {
        if (ns && typeof ns.save === 'function') { dlHost = ns; dlWords(true); }
      }, function () { /* no host save: the plain links stay */ });
    } catch (err) { /* no host save: the plain links stay */ }
  }
  function zipBytes(l) {
    var s = atob(l.getAttribute('data-oa-zip')), u = new Uint8Array(s.length);
    for (var i = 0; i < s.length; i++) u[i] = s.charCodeAt(i);
    return u;
  }
  function hostSave(l) {
    var req;
    try { req = dlHost.save({ filename: l.getAttribute('data-oa-zip-name'), data: zipBytes(l) }); } catch (err) { req = Promise.reject(err); }
    Promise.resolve(req).then(function () { /* the host saved it */ }, function (err) {
      var code = err && err.code;
      // declined: the reader said no. rate_limited: a prompt is already open, so the reader is already deciding.
      if (code === 'declined' || code === 'rate_limited') return;
      dlHost = null;
      dlWords(false);
      l.click();
    });
  }
  document.addEventListener('click', function (e) {
    var a = e.target.closest && e.target.closest('a[data-oa-download], a[data-oa-file]');
    if (!a) return;
    // round 2 (CA-M1): a live demo's link carries data-oa-file="<id>", the page's own copy of the file it names, since no
    // file sits beside the guide; a file's own link carries the attribute with no value
    var to = a.getAttribute('data-oa-file');
    var l = a.hasAttribute('data-oa-file') ? (to && to !== a.id ? document.getElementById(to) : a) : document.getElementById(a.getAttribute('data-oa-download'));
    if (!l || !l.hasAttribute('data-oa-file')) return;
    if (dlHost && l.getAttribute('data-oa-zip')) { e.preventDefault(); hostSave(l); return; }
    if (a === l) return;   // a file's own link downloads by itself
    e.preventDefault();
    l.click();
  });

  // Copy buttons write their result to the status line beside them (a polite live region).
  document.addEventListener('click', function (e) {
    var b = e.target.closest && e.target.closest('button.copy');
    if (!b) return;
    var src = document.getElementById(b.getAttribute('data-copy-from'));
    var value = src ? src.textContent : (b.getAttribute('data-copy') || '');
    // DR-203 (stage C): a code plate has one status line for its panels, and the line names what was copied
    var scope = b.closest('.plate--code, .closer, .rule, section');
    var st = scope ? $('.status[role="status"]', scope) : null;   // the shell's own line, never a live demo's
    var old = scope && $('.copy-fallback', scope);
    if (old) old.remove();
    // F-7 (stage C): the line shows the success or the error mark before its words, and an error starts "Error:"
    var say = function (t, err) {
      if (!st) return;
      var words = $('.st-t', st) || st;
      words.textContent = '';
      if (err) { var bold = document.createElement('b'); bold.textContent = 'Error:'; words.appendChild(bold); words.appendChild(document.createTextNode(' ' + t)); } else words.textContent = t;
      // an SVG has no hidden property, so the attribute itself is set
      $$('.st-ok', st).forEach(function (m) { m.toggleAttribute('hidden', !!err); });
      $$('.st-err', st).forEach(function (m) { m.toggleAttribute('hidden', !err); });
      st.classList.toggle('is-error', !!err); st.classList.toggle('is-ok', !err);
      if (err) { st.setAttribute('data-red', 'working'); st.setAttribute('data-red-job', 'error'); } else { st.removeAttribute('data-red'); st.removeAttribute('data-red-job'); }
    };
    var what = b.getAttribute('data-copy-what');
    var lines = value.replace(/\n$/, '').split('\n').length;
    var done = function () { say(what ? 'Copied ' + what + ', ' + lines + (lines === 1 ? ' line' : ' lines') + ', to the clipboard.' : 'Copied ' + value.split('\n').length + ' lines to the clipboard.'); };
    var fail = function () {
      say('The browser blocked copying. The text is selected below: press Control and C, or Command and C.', true);
      var ta = document.createElement('textarea');
      ta.className = 'copy-fallback'; ta.readOnly = true; ta.value = value; ta.rows = 6;
      ta.setAttribute('aria-label', 'Text to copy');
      st.insertAdjacentElement('afterend', ta);
      ta.focus(); ta.select();
    };
    if (navigator.clipboard && navigator.clipboard.writeText) navigator.clipboard.writeText(value).then(done, fail); else fail();
  });

  // D2-975 (round 3): the build writes every ID with an ASCII hyphen inside <span class="nw">, in place of U+2011, which
  // the page's fonts do not draw and a search for "CL-001" misses. A live specimen's script may still write U+2011 into
  // its text as it runs (a filtered list, a report page), so the same rule runs here on anything a script adds: in
  // text, each word that holds U+2011 goes in <span class="nw"> with an ASCII hyphen; in SVG, in a field and in a name
  // (aria-label, alt, title), U+2011 simply becomes an ASCII hyphen.
  var NBH = '\u2011', NBH_WORD = /[\w.]*\u2011[\w\u2011]*/g, NBH_ALL = /\u2011/g;
  function holdWhole(node) {
    var t = node.nodeValue, p = node.parentNode;
    if (!t || t.indexOf(NBH) < 0 || !p) return;
    if (p.namespaceURI === 'http://www.w3.org/2000/svg' || /^(SCRIPT|STYLE|TEXTAREA|OPTION|TITLE)$/.test(p.nodeName)) { node.nodeValue = t.replace(NBH_ALL, '-'); return; }
    var frag = document.createDocumentFragment(), last = 0, m;
    NBH_WORD.lastIndex = 0;
    while ((m = NBH_WORD.exec(t))) {
      if (m.index > last) frag.appendChild(document.createTextNode(t.slice(last, m.index)));
      var span = document.createElement('span'); span.className = 'nw'; span.textContent = m[0].replace(NBH_ALL, '-');
      frag.appendChild(span); last = m.index + m[0].length;
    }
    if (last < t.length) frag.appendChild(document.createTextNode(t.slice(last)));
    p.replaceChild(frag, node);
  }
  var NAMES = ['aria-label', 'alt', 'title'];
  function holdNames(el) {
    NAMES.forEach(function (k) { var v = el.getAttribute && el.getAttribute(k), nv = v && v.replace(NBH_ALL, '-'); if (v && nv !== v) el.setAttribute(k, nv); });
  }
  function sweep(root) {
    if (root.nodeType === 3) { holdWhole(root); return; }
    if (root.nodeType !== 1) return;
    holdNames(root);
    var found = [], w = document.createTreeWalker(root, NodeFilter.SHOW_TEXT, null);
    for (var n = w.nextNode(); n; n = w.nextNode()) if (n.nodeValue.indexOf(NBH) >= 0) found.push(n);
    found.forEach(holdWhole);
    $$('[aria-label], [alt], [title]', root).forEach(holdNames);
  }
  sweep(document.body);
  if (window.MutationObserver) {
    new MutationObserver(function (recs) {
      recs.forEach(function (r) {
        if (r.type === 'characterData') holdWhole(r.target);
        else if (r.type === 'attributes') holdNames(r.target);
        else for (var i = 0; i < r.addedNodes.length; i++) sweep(r.addedNodes[i]);
      });
    }).observe(document.body, { childList: true, subtree: true, characterData: true, attributes: true, attributeFilter: NAMES });
  }

  // AX S11 (round 2 fix pass): a plate taller than a printed page may break inside, so print never pushes it whole to a
  // fresh page and leaves the page before it blank (chapter 13's first plate, 1,622 px tall). 860 px is a Letter page's
  // text height less a margin, on the screen's layout; a shorter plate keeps whole.
  // Rule 18.8 (round 4): a printed page opens every disclosure. Each closed details opens before the plates are
  // measured, and after print the ones opened here close again, so the page comes back as the reader left it.
  var PRINT_TALL = 860, printOpened = [];
  window.addEventListener('beforeprint', function () {
    releaseAll();   // FE6-05: a page printed while chapters still wait prints them all, measured
    var shut = $$('details:not([open])');
    shut.forEach(function (d) { d.open = true; });
    printOpened = printOpened.concat(shut);
    $$('.plate').forEach(function (p) { p.classList.toggle('is-print-tall', p.getBoundingClientRect().height > PRINT_TALL); });
  });
  window.addEventListener('afterprint', function () {
    printOpened.forEach(function (d) { d.open = false; });
    printOpened = [];
  });

  // Rule 15.20 (round 4): a reform chooser, [data-oa-chooser], chooses by its radios and its own CSS, with or without
  // this script. On each change, and only then, its status line [data-oa-chooser-status] takes the words of the
  // [data-oa-say] line in the panel whose data-oa-panel is the checked radio's value. Nothing on load, nothing moves,
  // and focus stays on the radio.
  document.addEventListener('change', function (ev) {
    var r = ev.target, box = r.type === 'radio' && r.checked && r.closest && r.closest('[data-oa-chooser]');
    var line = box && $('[data-oa-chooser-status]', box);
    var panel = line && $$('[data-oa-panel]', box).filter(function (p) { return p.getAttribute('data-oa-panel') === r.value; })[0];
    var say = panel && $('[data-oa-say]', panel);
    if (say) line.textContent = say.textContent.replace(/\s+/g, ' ').trim();
  });

  // Apply 1 (B33, FE6-04; the accessibility lead's ruling R4, the design director's spec 3): "Find a rule", the guide's
  // own search. The page carries no list: this builds one at load from each rule's number and title and the token
  // names its chips and specifications print, read with textContent alone, so no chapter is laid out to build it. A
  // rule matches when every typed word is in its number, its title or one of its token names. Results and the status
  // line are written together, 200 ms after the last key, in one write each, and focus stays in the field. Escape or
  // Clear empties the field. The masthead's panel shows while its field holds text and focus is inside the search, and
  // closes on Escape, on Clear, when focus leaves and on a press outside. The shell takes no shortcut key.
  // Fix turn (the accessibility lead's check 2.3): the panel opens and closes with the class is-open and never carries
  // hidden, so its status region is in the accessibility tree from the start, as the menu's is. The no-match line
  // takes the editor's words (S3): it names what the search reads, since it has no list to show it.
  var findIndex = [];
  function fold(t) { return t.toLowerCase().replace(/[\u2018\u2019]/g, "'").replace(/[\u201c\u201d]/g, '"').replace(/\s+/g, ' ').trim(); }
  function buildFind() {
    $$('section.chapter').forEach(function (ch) {
      var name = $('.ch-title .t', ch);
      $$('.rule[id]', ch).forEach(function (r) {
        var n = $('.rid-n', r), t = $('.rt', r);
        if (!n || !t) return;
        var toks = $$('.tok-name, .spec-tok code', r).map(function (c) { return c.textContent.trim(); });
        var num = n.textContent.trim(), title = t.textContent.replace(/\s+/g, ' ').trim();
        findIndex.push({ id: r.id, num: num, title: title, label: ch.getAttribute('data-label') || '', chapter: name ? name.textContent.trim() : '',
          hay: fold('Rule ' + num + ' ' + title), toks: toks.map(fold) , names: toks });
      });
    });
  }
  function findRules(q) {
    var words = fold(q).split(' ').filter(Boolean), out = [];
    findIndex.forEach(function (x) {
      var by = '';
      var ok = words.every(function (w) {
        if (x.hay.indexOf(w) >= 0) return true;
        for (var i = 0; i < x.toks.length; i++) if (x.toks[i].indexOf(w) >= 0) { by = by || x.names[i]; return true; }
        return false;
      });
      if (ok) out.push({ x: x, by: by });
    });
    return out;
  }
  function span(cls, text) { var el = document.createElement('span'); if (cls) el.className = cls; if (text) el.textContent = text; return el; }
  function renderFind(f, q) {
    var list = $('.find-list', f), status = $('.find-status', f), hits = q ? findRules(q) : [], group = null, ul = null;
    list.textContent = '';
    hits.forEach(function (h) {
      var x = h.x;
      if (x.label !== group) {
        group = x.label;
        var li = document.createElement('li');
        li.appendChild(span('find-ch', x.label));
        ul = document.createElement('ul');
        li.appendChild(ul);
        list.appendChild(li);
      }
      // each link's own words give its rule's number, its title and its chapter, so it stands alone in a list of links
      var row = document.createElement('li'), a = document.createElement('a'), n = span('n'), t = span('t', x.title);
      a.href = '#' + x.id;
      n.appendChild(span('vh', 'Rule '));
      n.appendChild(document.createTextNode(x.num));
      t.appendChild(span('vh', ', ' + x.chapter));
      if (h.by) { t.appendChild(document.createTextNode(' ')); t.appendChild(span('find-tok', h.by)); }
      a.appendChild(n); a.appendChild(document.createTextNode(' ')); a.appendChild(t); row.appendChild(a); ul.appendChild(row);
    });
    list.hidden = !hits.length;
    status.textContent = !q ? '' : hits.length ? hits.length + (hits.length === 1 ? ' rule matches ' : ' rules match ') + '\u201c' + q + '\u201d.'
      : 'No rule number, title or token name matches \u201c' + q + '\u201d. Check the spelling or try one word.';
  }
  $$('search.find').forEach(function (f) {
    var input = $('input', f), clear = $('.find-clear', f), panel = $('.find-panel', f), box = f.closest('dialog'), timer = null, esc = false;
    function show(on) { if (panel) panel.classList.toggle('is-open', on); }
    function reset() { clearTimeout(timer); input.value = ''; clear.hidden = true; renderFind(f, ''); show(false); input.focus(); }
    input.addEventListener('input', function () {
      var q = input.value.replace(/\s+/g, ' ').trim();
      clear.hidden = !input.value;
      clearTimeout(timer);
      if (!q) { renderFind(f, ''); show(false); return; }
      show(true);   // the panel, and the status region in it, stand before their words arrive
      timer = setTimeout(function () { renderFind(f, q); }, 200);
    });
    // Escape empties a field that holds text; in the menu the dialog then stays open, and the next Escape closes it
    input.addEventListener('keydown', function (e) {
      if (e.key === 'Escape' && input.value) { e.preventDefault(); esc = true; setTimeout(function () { esc = false; }, 0); reset(); }
    });
    // (the dialog's own cancel is held back for that same press alone, since browsers differ on what the key event
    // stops; with the field empty, or with focus anywhere else in the menu, Escape closes it at once)
    if (box) box.addEventListener('cancel', function (e) {
      if (esc || (document.activeElement === input && input.value)) { e.preventDefault(); if (input.value) reset(); }
    });
    clear.addEventListener('click', reset);
    if (panel) {
      input.addEventListener('focus', function () { if (input.value.trim()) show(true); });
      f.addEventListener('focusout', function (e) { if (e.relatedTarget && !f.contains(e.relatedTarget)) show(false); });
      document.addEventListener('pointerdown', function (e) { if (!f.contains(e.target)) show(false); });
      // a chosen result closes the list and the page goes to the rule; the field keeps its words
      f.addEventListener('click', function (e) { if (e.target.closest && e.target.closest('.find-list a')) show(false); });
    }
  });

  // FE6-05 (ruling R5): one chapter leaves the loading rule for good, and its plates are measured. Everything under a
  // released chapter moves by a fraction of a pixel as its true height replaces the stand-in, so every released stage
  // is set on whole pixels again (D2-1332). The browser's scroll anchoring holds the reader's place; the build only
  // turns the aid on where the browser has it.
  function measure(root) { sizeFrames(root); offerFit(root); frames(root); }
  function release(ch) {
    var i = waiting.indexOf(ch);
    if (i < 0) return;
    waiting.splice(i, 1);
    ch.classList.add('oa-live');
    // sized twice, as a page with no aid sizes every frame (at the start, and again when the fonts are ready): a
    // flowing stage that breaks out over the rail gives back, on the second pass, the width it took on the first
    sizeFrames(ch);
    measure(ch);
    if (!waiting.length) {
      rootEl.classList.remove('oa-loading');
      $$('section.chapter.oa-live').forEach(function (c) { c.classList.remove('oa-live'); });
    }
    snapStages();
    railCover();
  }
  function releaseNext() {
    if (!waiting.length) return;
    var mid = window.innerHeight / 2, best = null, far = Infinity;
    waiting.forEach(function (ch) {
      var r = ch.getBoundingClientRect(), d = r.top > mid ? r.top - mid : r.bottom < mid ? mid - r.bottom : 0;
      if (d < far) { far = d; best = ch; }
    });
    release(best);
    if (waiting.length) idle(releaseNext);
  }
  function releaseAll() { while (waiting.length) release(waiting[0]); }
  function idle(f) { if (window.requestIdleCallback) window.requestIdleCallback(f, { timeout: 300 }); else setTimeout(f, 50); }
  if (waiting.length) {
    // a chapter the browser starts to draw before its turn is released at once
    document.addEventListener('contentvisibilityautostatechange', function (e) {
      if (!e.skipped && e.target.matches && e.target.matches('section.chapter')) release(e.target);
    }, true);
  }

  function start() {
    measure();
    railCover();
    // FE6-07: a menu link pressed before its target had parsed lands now that the page is whole, unless the reader has
    // scrolled or moved focus since the press (ruling R13, item 6): a page never jumps under a reader who has moved on
    if (menu && menu.oaLate) {
      var a = document.activeElement;
      var late = menu.oaLate === location.hash && window.scrollY === menu.oaY && (!a || a === menuBtn || a === document.body)
        && document.getElementById(menu.oaLate.slice(1));
      menu.oaLate = '';
      if (late) late.scrollIntoView();
    }
    if (location.hash) onHash(); else setCurrent(compute());
  }
  start();
  snapStages();
  // B33: the search shows once its list is built, so no reader meets a field that answers nothing
  buildFind();
  $$('search.find').forEach(function (f) { f.hidden = false; });
  if (document.fonts && document.fonts.ready) document.fonts.ready.then(function () { current = null; start(); snapStages(); });
  if (waiting.length) idle(releaseNext);
})();
