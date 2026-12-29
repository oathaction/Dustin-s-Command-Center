// Chat 13b (DR-330, board 1's item 2, locked identity approved by name): on Newsprint, ampersand B in a hinge headline
// takes Rule 05.3's keyline, a 1 px Charcoal edge drawn inside the mark. B keeps its Pillar Red, its shape and its size;
// on White and Charcoal it takes none, and B in the wordmark, the lockmark, the favicon, the avatars and the badge never
// does. keyline(svg, id) takes B as lib.mark() draws it and draws the master's own outline stroked 2 px wide at any scale
// and clipped to the mark, so the inner pixel shows: the method of board 1's pictures (DD10-NF1) and of the guide's
// stage_a_identity_s04.keyline_b. The outline is placed once and drawn by <use> for the fill, the clip and the edge.
// Not a renderer of its own: the share card and the social post import it.
//
// Apply 3b (C6: DR-497, which changes DR-330, and DR-498; Rule 04.3; the guide's stage_a_identity_s04.hinge_red is the
// same floor). The floor is by type style. On Newsprint, B keeps Pillar Red and its keyline in the title and section
// styles; in H3 and every smaller style it takes the headline's ink and no keyline. On White and Charcoal B stays red
// in every style and takes no keyline. Under large text (18.66 px in the headline's bold face) B takes the headline's
// ink on every ground. So every caller names its headline's type style and size, { style, size, ground }, and
// keyline() returns B as the floor gives it: with the keyline, as lib.mark() drew it, or in the headline's ink
// (hinge_ink). Every hinge headline the kit sets today is in the title style at 110 px or the section style at 80 px,
// on Newsprint, so each takes the keyline as before.
export const KEYLINE = 'var(--oa-color-border-strong-on-newsprint)';   // Rule 05.3: Charcoal, the control edge that keylines red
export const RED_ON_NEWSPRINT = ['title', 'section'];
export const LARGE_BOLD_PX = 18.66;

// Whether B may take the view's working red in a hinge headline of a type style at a size (px) on a ground
export function hinge_red(style, size, ground = 'newsprint') {
  if (!(size >= LARGE_BOLD_PX)) return false;
  if (ground === 'newsprint' && !RED_ON_NEWSPRINT.includes(style)) return false;
  return true;
}

// B in the headline's ink: no working red is declared on it, and its color is the line's own, whatever its class sets
export function hinge_ink(svg) {
  const root = (svg.match(/<svg\b[^>]*>/) || [''])[0];
  let r = root.replace(/ data-red(?:-job)?="[^"]*"/g, '');
  r = / style="/.test(r) ? r.replace(/ style="([^"]*)"/, (m, st) => ` style="${st.replace(/;?\s*$/, '')};color:inherit"`) : r.replace(/>$/, ' style="color:inherit">');
  return svg.replace(root, () => r);
}

export function keyline(svg, id, { style, size, ground = 'newsprint' } = {}) {
  if (!style || !(size > 0)) throw new Error('hinge keyline: the caller names its headline\'s type style and size (C6, DR-497)');
  if (!hinge_red(style, size, ground)) return hinge_ink(svg);
  if (ground !== 'newsprint') return svg;
  const paths = svg.match(/<path\b[^>]*\/>/g) || [];
  if (paths.length !== 1) throw new Error(`hinge keyline: B should hold one outline, found ${paths.length}`);
  const d = (paths[0].match(/\sd="([^"]+)"/) || [])[1];
  if (!d) throw new Error('hinge keyline: B\'s outline has no path data');
  return svg.replace(paths[0], `<defs><path id="${id}" d="${d}" vector-effect="non-scaling-stroke"/>`
    + `<clipPath id="${id}-c"><use href="#${id}"/></clipPath></defs><use href="#${id}" fill="currentColor"/>`
    + `<use href="#${id}" fill="none" clip-path="url(#${id}-c)" stroke-width="2" style="stroke:${KEYLINE}"/>`);
}
