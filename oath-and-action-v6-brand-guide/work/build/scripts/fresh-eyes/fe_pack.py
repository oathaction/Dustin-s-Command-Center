"""Build the fresh-eyes evidence pack's still parts from the captures and the repository (DR-458, D5-04).

Usage, from the project folder:
  python3 -I work/build/scripts/fresh-eyes/fe_pack.py <pack folder> <step> [<step> ...]
Steps:
  text      each chapter's reader words as work text (rules, reasons, captions, alts, specifications), from the chapter JSON
  exports   every export in work/build/exports/phase-4: a copy that fits 1,568 px for reading, contact sheets by family,
            each PDF's pages drawn at 144 dots an inch
  v5        V5's twelve report pages as board 3 drew them
  guide     the reading tiles and chapter contact sheets, from fe_capture.cjs's pictures in <pack>/guide/<mode>/
  web       the reading tiles of fe_capture_web.cjs's pictures in <pack>/web/zoom/
  identity  the reading tiles of the identity sheet
  cold      each reviewer's cold-read list, from fe_slices.json; fails on a glob that matches nothing
  index     INDEX.md and index.json: every picture's source and scale

A picture for reading never passes 1,568 px on a side, so a reviewer sees it as drawn; anything larger is cut into tiles
or kept whole under zoom/ for the crop tool (<pack>/tools/crop.py). Nothing here opens a browser.
"""
import glob
import html
import json
import os
import re
import shutil
import subprocess
import sys
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

Image.MAX_IMAGE_PIXELS = None
ROOT = Path(__file__).resolve().parents[4]
EXP = ROOT / 'work/build/exports/phase-4'
MAXSIDE = 1568
FONT = '/usr/share/fonts/opentype/inter/Inter-Medium.otf'


def font(size):
    try:
        return ImageFont.truetype(FONT, size)
    except OSError:
        return ImageFont.load_default()


def tiles(im, out_stem, max_h=1500, overlap=40):
    """Write im whole if it fits, or as tiles _t1, _t2, ... of max_h with a small overlap. Returns the files."""
    w, h = im.size
    if h <= MAXSIDE:
        p = f'{out_stem}.png'
        im.save(p)
        return [p]
    out, y, n = [], 0, 1
    while y < h:
        y2 = min(h, y + max_h)
        p = f'{out_stem}_t{n}.png'
        im.crop((0, y, w, y2)).save(p)
        out.append(p)
        if y2 >= h:
            break
        y = y2 - overlap
        n += 1
    return out


def fit(im, side=MAXSIDE):
    w, h = im.size
    s = min(1.0, side / max(w, h))
    if s < 1.0:
        im = im.resize((max(1, round(w * s)), max(1, round(h * s))), Image.LANCZOS)
    return im, s


def sheet(items, out_stem, cols, cell_w, cell_h, title):
    """items: [(label, path)]. Writes contact sheets of cols columns, each at most 1,568 px tall. Returns files."""
    pad, lab_h, head = 12, 34, 40
    rows_per = max(1, (MAXSIDE - head) // (cell_h + lab_h + pad))
    per = cols * rows_per
    files = []
    f_lab, f_head = font(13), font(18)
    for k in range(0, len(items), per):
        chunk = items[k:k + per]
        rows = -(-len(chunk) // cols)
        W = cols * (cell_w + pad) + pad
        H = head + rows * (cell_h + lab_h + pad) + pad
        im = Image.new('RGB', (W, H), (245, 245, 245))
        d = ImageDraw.Draw(im)
        d.text((pad, 10), f'{title}  ·  sheet {k // per + 1} of {-(-len(items) // per)}  ·  contact sheet, not true size', fill=(20, 20, 20), font=f_head)
        for i, (label, path) in enumerate(chunk):
            r, c = divmod(i, cols)
            x = pad + c * (cell_w + pad)
            y = head + r * (cell_h + lab_h + pad)
            try:
                t = Image.open(path).convert('RGB')
                t.thumbnail((cell_w, cell_h), Image.LANCZOS)
                im.paste(t, (x + (cell_w - t.width) // 2, y))
                d.rectangle([x - 1, y - 1, x + cell_w, y + cell_h], outline=(190, 190, 190))
            except Exception as e:  # a picture that will not open is named on the sheet
                d.text((x + 4, y + 4), f'unreadable: {e}'[:60], fill=(160, 0, 0), font=f_lab)
            lab = label if len(label) <= 2 * cell_w // 7 else label[:2 * cell_w // 7 - 1] + '…'
            line1, line2 = lab[:cell_w // 7], lab[cell_w // 7:]
            d.text((x, y + cell_h + 3), line1, fill=(20, 20, 20), font=f_lab)
            if line2:
                d.text((x, y + cell_h + 18), line2, fill=(20, 20, 20), font=f_lab)
        p = f'{out_stem}_{k // per + 1:02d}.png'
        im.save(p)
        files.append(p)
    return files


def strip(s):
    if isinstance(s, (list, tuple)):
        s = '\n'.join(strip(x) for x in s)
    elif isinstance(s, dict):
        s = '; '.join(f'{k}: {strip(v)}' for k, v in s.items())
    elif not isinstance(s, str):
        s = '' if s is None else str(s)
    s = re.sub(r'<(br|/p|/li|/div|/tr)[^>]*>', '\n', s or '')
    s = re.sub(r'<[^>]+>', '', s)
    return html.unescape(s).replace('\xa0', ' ').strip()


def step_text(pack):
    out = pack / 'text'
    out.mkdir(parents=True, exist_ok=True)
    alts = {}
    for f in glob.glob(str(ROOT / 'work/build/guide/specimens/manifest-*.json')):
        for k, v in json.load(open(f, encoding='utf-8')).items():
            if isinstance(v, dict):
                alts[k] = v

    def spec_line(sp, role):
        if not sp:
            return []
        if isinstance(sp, str):
            sp = {'specimen': sp}
        if isinstance(sp, list):
            return [l for x in sp for l in spec_line(x, role)]
        sid = sp.get('specimen') or ''
        if not isinstance(sid, str):
            sid = str(sid)
        m = alts.get(sid, {})
        lines = [f'- **{role} plate** `{sid}`' + (' (Illustrative)' if str(m.get('illustrative')) == 'True' else '')]
        if sp.get('caption'):
            lines.append(f'  - Caption: {strip(sp["caption"])}')
        if m.get('alt'):
            lines.append(f'  - Alt: {strip(str(m["alt"]))}')
        return lines

    for f in sorted(glob.glob(str(ROOT / 'work/build/guide/chapters/[0-9][0-9]-*.json'))):
        d = json.load(open(f, encoding='utf-8'))
        L = [f'# Chapter {d["number"]}: {d["title"]}', '', f'Part: {d.get("part", "")}. Source file: `{Path(f).relative_to(ROOT)}` (written by its generator; see the brief\'s table).', '',
             f'**Opener sentence:** {strip(d.get("instruction", ""))}', '']
        L += spec_line(d.get('opener'), 'Opener')
        for p in d.get('intro') or []:
            L += ['', strip(p if isinstance(p, str) else json.dumps(p, ensure_ascii=False))]
        for r in d.get('rules') or []:
            L += ['', f'## Rule {r.get("id")}: {strip(r.get("title", ""))}', '', strip(r.get('rule', ''))]
            why = r.get('why') or {}
            if why:
                L += ['', f'*Why:* {strip(why.get("text", ""))} *Basis:* {strip(why.get("basis", ""))}']
            L += [''] + spec_line(r.get('correct'), 'Correct') + spec_line(r.get('failure'), 'Failure')
            for extra in ('second', 'more', 'plates'):
                v = r.get(extra)
                if isinstance(v, dict):
                    L += spec_line(v, extra.title())
                elif isinstance(v, list):
                    for x in v:
                        if isinstance(x, dict):
                            L += spec_line(x, extra.title())
            if r.get('specs'):
                L += ['', '| Specification | Value |', '|---|---|'] + [f'| {strip(s.get("label", ""))} | {strip(str(s.get("value", "")))} |' for s in r['specs']]
            if r.get('files'):
                L += ['', 'Files: ' + '; '.join(strip(json.dumps(x, ensure_ascii=False)) if not isinstance(x, str) else strip(x) for x in r['files'])]
            if r.get('builders'):
                L += ['', f'*For builders:* {strip(r["builders"])}']
        for e in d.get('extras') or []:
            L += ['', f'## Extra: {strip(str(e.get("label", "")))}', ''] + spec_line(e, 'Extra')
            if e.get('contents'):
                L.append(strip(json.dumps(e['contents'], ensure_ascii=False))[:6000])
        if d.get('sources'):
            L += ['', '## Sources', ''] + [f'- {strip(json.dumps(s, ensure_ascii=False))}' for s in d['sources']]
        (out / f'ch{d["number"]}.md').write_text('\n'.join(L) + '\n', encoding='utf-8')
    front = []
    for name in ('where-to-start.json', 'edition.json'):
        p = ROOT / 'work/build/guide/front' / name
        front += [f'# {name}', '', '```json', strip(p.read_text(encoding='utf-8')), '```', '']
    (out / 'front.md').write_text('\n'.join(front), encoding='utf-8')
    print('text:', len(list(out.glob('*.md'))), 'files')


FAMILIES = [
    ('web', r'^(Web-|Studio-Sample-Article)'), ('atlas', r'^Atlas-'), ('video', r'^Video-'), ('youtube', r'^YouTube-'), ('tiktok', r'^TikTok-'),
    ('linkedin', r'^LinkedIn-'), ('instagram', r'^(Instagram-|Carousel-|Studio-Sample-Instagram|Avatar-)'), ('x-and-threads', r'^(X-|Threads-)'),
    ('substack-and-email', r'^(Substack-|Email-|Share-Image-)'), ('report', r'^Research-Brief-'), ('print-and-slides', r'^(Explainer-|Letterhead-|Poster-|Slides-|Table-Tent-)'),
]


def family(name):
    bare = re.sub(r'^\d{8}_', '', name)
    for fam, rx in FAMILIES:
        if re.search(rx, bare):
            return fam
    return 'other'


def step_exports(pack):
    out = pack / 'exports'
    for sub in ('read', 'sheets', 'pdf'):
        (out / sub).mkdir(parents=True, exist_ok=True)
    link = out / 'true'
    if not link.exists():
        os.symlink(EXP, link)
    rec = {}
    groups = {}
    for p in sorted(EXP.iterdir()):
        ext = p.suffix.lower()
        fam = family(p.name)
        if ext in ('.png', '.webp'):
            im = Image.open(p).convert('RGB')
            small, s = fit(im)
            rp = out / 'read' / (p.stem + '.png')
            small.save(rp)
            rec[str(rp.relative_to(pack))] = {'source': f'work/build/exports/phase-4/{p.name}', 'true_px': list(im.size), 'scale': round(s, 4)}
            groups.setdefault(fam, []).append((f'{re.sub(r"^[0-9]{8}_", "", p.stem)} · {im.width}x{im.height}', str(rp)))
        elif ext == '.pdf':
            stem = re.sub(r'^\d{8}_', '', p.stem)
            d = out / 'pdf' / stem
            d.mkdir(parents=True, exist_ok=True)
            subprocess.run(['pdftoppm', '-r', '144', '-png', str(p), str(d / 'p')], check=True)
            for pg in sorted(d.glob('p-*.png')):
                im = Image.open(pg).convert('RGB')
                small, s = fit(im)
                rp = d / (pg.stem + '_read.png')
                small.save(rp)
                rec[str(pg.relative_to(pack))] = {'source': f'work/build/exports/phase-4/{p.name}, page {pg.stem.split("-")[-1]}', 'scale': '144 dpi, twice a 72 dpi screen', 'px': list(im.size)}
                rec[str(rp.relative_to(pack))] = {'source': f'work/build/exports/phase-4/{p.name}, page {pg.stem.split("-")[-1]}', 'scale': f'144 dpi x {round(s, 4)}', 'px': list(small.size)}
                groups.setdefault(fam + '-pdf', []).append((f'{stem} · {pg.stem}', str(rp)))
    for fam, items in groups.items():
        for f in sheet(items, str(out / 'sheets' / fam), 4, 372, 330, f'Exports: {fam}'):
            rec[str(Path(f).relative_to(pack))] = {'source': f'contact sheet of the {fam} exports', 'scale': 'thumbnails'}
    json.dump(rec, open(out / 'index-exports.json', 'w'), indent=1)
    print('exports:', len(rec), 'pictures;', {k: len(v) for k, v in groups.items()})


def step_v5(pack):
    out = pack / 'v5'
    out.mkdir(parents=True, exist_ok=True)
    rec = {}
    for p in sorted((ROOT / 'work/boards/phase-4/board-3/img').glob('*V5-Report-Page-*.webp')):
        im = Image.open(p).convert('RGB')
        small, s = fit(im)
        rp = out / (re.sub(r'^\d{8}_', '', p.stem) + '.png')
        small.save(rp)
        rec[str(rp.relative_to(pack))] = {'source': str(p.relative_to(ROOT)), 'file_px': list(im.size), 'scale': round(s, 4)}
    json.dump(rec, open(out / 'index-v5.json', 'w'), indent=1)
    print('v5:', len(rec))


MODES = {'newsprint-2x-1440': ('1440-light', 0.5, 'true size at a 1,440 px window, light theme'),
         'newsprint-2x-390': ('390-light', 1.0, 'twice size at a 390 px window, light theme'),
         'charcoal-1x-1440': ('1440-dark', 1.0, 'true size at a 1,440 px window, dark theme')}


def step_guide(pack):
    g = pack / 'guide'
    rec = {}
    order = json.load(open(g / 'index.json'))
    for mode, (name, scale, words) in MODES.items():
        src = g / mode
        if not src.is_dir():
            print('guide: no', mode)
            continue
        rd = g / 'read' / name
        rd.mkdir(parents=True, exist_ok=True)
        by_ch = {}
        for key in order:
            if not key.startswith(mode + '/'):
                continue
            p = g / key
            if not p.exists():
                continue
            sid = p.stem
            im = Image.open(p).convert('RGB')
            if scale != 1.0:
                im = im.resize((max(1, round(im.width * scale)), max(1, round(im.height * scale))), Image.LANCZOS)
            if im.width > MAXSIDE:
                im, _ = fit(im, MAXSIDE) if im.height <= MAXSIDE else (im.resize((MAXSIDE, round(im.height * MAXSIDE / im.width)), Image.LANCZOS), 0)
            files = tiles(im, str(rd / sid))
            for f in files:
                rec[str(Path(f).relative_to(pack))] = {'source': f'version 21 page, plate #fig-{sid}', 'scale': words, 'zoom': f'guide/{key}'}
            by_ch.setdefault(sid.split('-')[1], []).append((sid.replace('s-', '', 1), files[0]))
        (g / 'sheets').mkdir(exist_ok=True)
        cols, cw, ch_ = (8, 180, 330) if name.startswith('390') else (4, 372, 300)
        for ch, items in sorted(by_ch.items()):
            for f in sheet(items, str(g / 'sheets' / f'ch{ch}_{name}'), cols, cw, ch_, f'Chapter {ch} plates, {words}'):
                rec[str(Path(f).relative_to(pack))] = {'source': f'contact sheet of chapter {ch}', 'scale': 'thumbnails'}
    json.dump(rec, open(g / 'index-guide.json', 'w'), indent=1)
    print('guide:', len(rec), 'reading pictures and sheets')


def step_web(pack):
    w = pack / 'web'
    rec = {}
    meta = json.load(open(w / 'index.json')) if (w / 'index.json').exists() else {}
    (w / 'read').mkdir(parents=True, exist_ok=True)
    for p in sorted((w / 'zoom').glob('*.png')):
        m = meta.get(p.name, {})
        im = Image.open(p).convert('RGB')
        dpr = m.get('dpr', 2)
        width = m.get('width', 1440)
        scale = 0.5 if (dpr == 2 and width >= 1024) else 1.0
        words = f'true size at {width} px' if scale == 0.5 or dpr == 1 else f'twice size at {width} px'
        if scale != 1.0:
            im = im.resize((max(1, round(im.width * scale)), max(1, round(im.height * scale))), Image.LANCZOS)
        for f in tiles(im, str(w / 'read' / p.stem)):
            rec[str(Path(f).relative_to(pack))] = {'source': m.get('source', p.name), 'scale': words + (', ' + m['state'] if m.get('state') else ''), 'zoom': f'web/zoom/{p.name}'}
    json.dump(rec, open(w / 'index-web.json', 'w'), indent=1)
    print('web:', len(rec), 'reading pictures')


def step_identity(pack):
    d = pack / 'identity'
    rec = json.load(open(d / 'index-identity.json')) if (d / 'index-identity.json').exists() else {}
    (d / 'read').mkdir(parents=True, exist_ok=True)
    for stale in (d / 'read').glob('identity-masters-2x*.png'):
        stale.unlink()
    rec = {k: v for k, v in rec.items() if 'read/identity-masters-2x' not in k}
    for p in sorted(d.glob('identity-masters-1x.png')):  # the twice-size sheet is 2,800 px wide: crop it, do not read it whole
        im = Image.open(p).convert('RGB')
        for f in tiles(im, str(d / 'read' / p.stem)):
            rec[str(Path(f).relative_to(pack))] = {'source': 'work/build/assets/identity masters, drawn by fe_capture_web.cjs', 'scale': 'true size' if '-1x' in p.name else 'twice size', 'zoom': f'identity/{p.name}'}
    json.dump(rec, open(d / 'index-identity.json', 'w'), indent=1)
    print('identity:', len(rec))


def step_cold(pack):
    slices = json.load(open(Path(__file__).with_name('fe_slices.json'), encoding='utf-8'))
    (pack / 'cold').mkdir(exist_ok=True)
    bad = 0
    for who, globs in slices.items():
        if who.startswith('_'):
            continue
        lines, seen = [], set()
        for g in globs:
            hits = sorted(glob.glob(str(pack / g)))
            if not hits:
                print(f'cold: {who}: nothing matches {g}')
                bad += 1
            for h in hits:
                if h not in seen:
                    seen.add(h)
                    lines.append(h)
        (pack / 'cold' / f'{who}.txt').write_text('\n'.join(lines) + ('\n' if lines else ''), encoding='utf-8')
        print(f'cold: {who}: {len(lines)} pictures')
    if bad:
        sys.exit(f'{bad} cold-read globs match nothing')


INDEX_HEAD = """# The fresh-eyes evidence pack: index

Built December 9, 2026 from version 21's page of record (`work/boards/phase-4/chat-16/20261209_Guide-Preview-V21.html`,
15,400,150 bytes) and the 192 exports in `work/build/exports/phase-4/`, by `work/build/scripts/fresh-eyes/` (`fe_capture.cjs`,
`fe_capture_web.cjs`, `fe_pack.py`). `index.json` beside this file names every reading picture's source and scale, and the
larger picture to crop from (`zoom`).

A picture under a `read/` folder never passes 1,568 px on a side, so you see it as drawn. A tall picture is cut into tiles
`_t1`, `_t2` and so on, top to bottom, with 40 px of overlap. To look closer, crop the `zoom` picture with `tools/crop.py`.

| Folder | What it holds | Scale |
|---|---|---|
| `guide/read/1440-light/` | Every plate of the guide (`s-<chapter>-<rule>-<kind>.png`; `opener` is the chapter's opening plate), with its caption | True size at a 1,440 px window, light theme |
| `guide/read/390-light/` | The same plates on a phone | Twice size at a 390 px window, light theme |
| `guide/read/1440-dark/` | The same plates in the guide's dark theme | True size at a 1,440 px window |
| `guide/newsprint-2x-1440/`, `guide/newsprint-2x-390/`, `guide/charcoal-1x-1440/` | The captures the reading pictures come from, whole | Twice size (light), true size (dark); crop these to zoom |
| `guide/sheets/` | Contact sheets, `ch<NN>_<mode>_<k>.png`, each plate labeled with its id | Thumbnails, for finding your way |
| `shell/` | The guide's own first screens as a reader meets them, masthead and rail in place: the top, the contents, Where to start, each part and chapter; the phone menu open; forced colors; 320 px. Light theme only: the guide's own page stays on Newsprint whatever the device asks (D2-1133), and the plates' dark theme is `guide/read/1440-dark/` | True size at 1440 by 900; twice size at 390 by 780 and 320 |
| `web/read/` | The website's and the atlas's nine pages, whole, at 1440, 1024, 390 and 360 px in both themes; five pages' states (forced colors, 320 px, root type doubled, the third Tab stop, the menu open) | True size at 1440 and 1024; twice size at 390, 360 and 320 |
| `web/zoom/` | The same pages uncut | Twice size |
| `exports/true/` | The 192 export files themselves (a link to `work/build/exports/phase-4/`): PNG and WebP at their platform's pixel size, PDFs, HTML pages, captions, the slide file | True size |
| `exports/read/` | Each export picture fitted to 1,568 px; `index.json` gives each one's scale | Fitted; crop `exports/true/` for true size |
| `exports/pdf/<piece>/` | Each PDF's pages at 144 dots an inch (`p-NN.png`) and fitted for reading (`p-NN_read.png`) | Twice a 72 dpi screen |
| `exports/sheets/` | Contact sheets by family | Thumbnails |
| `v5/` | The fifth edition's twelve report pages, as board 3 drew them | Fitted to 1,568 px |
| `identity/read/` | The identity masters drawn from their files at 16, 24, 48, 96 px and display size, Charcoal on Newsprint and Newsprint on Charcoal | True size (`-1x`) and twice size (`-2x`) |
| `text/` | Each chapter's reader words: rules, reasons, captions, alts, specifications (`ch<NN>.md`), and the front pages (`front.md`) | Text |
| `record/` | Today's scores for every chapter and item (`scores.md`); the register's standing rows by group with their line numbers (`register-groups.json`, `register-counts.txt`) | Text |
| `cold/` | Each reviewer's cold-read list (`FE<n>.txt`) | Paths |
| `tools/crop.py` | Cut and enlarge a region of any picture | |

## The boards and pages (private; addresses for the record, not for opening)

- The chapters page, version 21: https://claude.ai/artifact/9pWY47rkVa8N2SFwAPExTF
- The Gate 4 board: https://claude.ai/artifact/1TgBrykzDaJeQCViP6CVn3
- Board 3 (chapters 24 and 25): https://claude.ai/artifact/Swyxo6jZyLVRgiCKGWygs1
- Board 2 (chapters 22 and 23): https://claude.ai/artifact/1MKuzzmfofDuT9LA2pZ1k8
- Board 1 (chapters 16, 20 and 21): https://claude.ai/artifact/51DCjuwjxqj4RNisSFuFfd
- The work tracker: https://claude.ai/artifact/57na3V5WrhNayPNYxXLaHA
- Their files: `work/boards/phase-4/` (`board-1/`, `board-2/`, `board-3/`, `gate-4/`), `work/boards/phase-3/`, `work/boards/phase-2/`.

## Counts

"""


def step_index(pack):
    allrec = {}
    for f in ('exports/index-exports.json', 'v5/index-v5.json', 'guide/index-guide.json', 'web/index-web.json', 'shell/index-shell.json', 'identity/index-identity.json'):
        p = pack / f
        if p.exists():
            allrec.update(json.load(open(p)))
    json.dump(allrec, open(pack / 'index.json', 'w'), indent=1)
    counts = {}
    for k in allrec:
        counts[k.split('/')[0] + '/' + k.split('/')[1] if k.count('/') > 1 else k.split('/')[0]] = counts.get(k.split('/')[0] + '/' + k.split('/')[1] if k.count('/') > 1 else k.split('/')[0], 0) + 1
    print('index:', len(allrec), 'pictures')
    lines = ['| Pictures | Folder |', '|---|---|']
    for k, v in sorted(counts.items()):
        print(f'  {v:5d}  {k}')
        lines.append(f'| {v} | `{k}/` |')
    cap = json.load(open(pack / 'guide/index.json')) if (pack / 'guide/index.json').exists() else {}
    plates = {k: v for k, v in cap.items() if not k.startswith('_')}
    failed = [k for k, v in plates.items() if not v.get('w')]
    cut = [k for k, v in plates.items() if v.get('truncated')]
    lines += ['', f'The plate capture took {len(plates)} pictures in {len({k.split("/")[0] for k in plates})} modes: {len(failed)} failed, {len(cut)} cut at the 16,000 px limit.']
    if failed or cut:
        lines += ['', 'Failed: ' + ', '.join(failed) if failed else '', 'Cut: ' + ', '.join(cut) if cut else '']
    (pack / 'INDEX.md').write_text(INDEX_HEAD + '\n'.join(lines) + '\n', encoding='utf-8')


if __name__ == '__main__':
    pack = Path(sys.argv[1]).resolve()
    for step in sys.argv[2:]:
        {'text': step_text, 'exports': step_exports, 'v5': step_v5, 'guide': step_guide, 'web': step_web, 'identity': step_identity, 'cold': step_cold, 'index': step_index}[step](pack)
