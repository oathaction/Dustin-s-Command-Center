"""Phase 3 parts of the guide build (round 0, November 11, 2026): the chart kit's hook, the weight gates and the projection.

guide_build.py imports this module. It never runs on its own except for its self-test:
    python3 -I work/build/scripts/phase-3/guide_charts.py --self-test

The chart hook (engineer notes, contract C7). A specimen fragment holds <div data-oa-chart="ID"></div> where a chart goes.
The build finds the spec ID.chart.json beside the fragment (the editor's plates, the pilot's specimens) or in
work/build/chart-kit/specs/, asks the kit (node work/build/chart-kit/oa-chart.mjs fragments) for the figure by the chosen
drawing method, runs the kit's checks, and puts the figure in place. Each fault is a build warning. The kit's script and
style go into the page once, marked data-oa-chart-kit, and weigh as their own part, "chart kit", charged to chapter 14.

Drawing methods (the round 0 pilot measures each):
  lean       lean inline SVG: the kit's desktop drawing and its phone drawing, written into the page, switched by CSS
  load       drawn when the page loads: the page carries the words, the table and a data island (the spec and the rows the
             chart draws, every column of the data file, as CSV); the kit's one script draws the SVG in the browser
  load-trim  as load, with the island's rows cut to the columns the spec's encode and table name
  load-table as load, with the rows read back from the chart's own table equivalent: the table is lean (a raw value only
             where its words cannot carry it), and the island holds the drawing's spec with no words and, as CSV, only the
             columns the chart draws that the table lacks

The weight gates (Phase 3 proposal, section 3, DR-227): chapter 13 at most 0.25 MB, chapter 15 at most 0.60 MB (warnings
that --strict turns into failures); chapter 14 with the chart kit at most 2,803,941 bytes (DR-238; 1.75 MB until board 1),
a hard stop in every mode; the fonts as their own part, checked against the font manifest's bytes; a projection of the
whole page, today's bytes plus the allocation of every chapter not yet built, against 15.5 MB (a note, the early
warning, since chat 10: the Gate 3 report's section 9 and DR-271); and each chapter 14
specimen against its tier's average.

The per-plate share (board 1 apply, item 3): the build report carries chapter 14's room under its stop, after the chart
renderer grown to every form and the parts of the chapter that are not plates, divided among the finished specimens still
to come (weight.projection.chapter_14_per_plate, and a note printed with the build), so each round sees what one plate
may weigh: its figure, words, table, compressed data and plate frame.
"""
import json
import re
import subprocess
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[4]
KIT = ROOT / "work/build/chart-kit"
MB = 1_000_000
# Board 1 (DR-238, Dustin, November 12, 2026): chapter 14's stop rises from 1.75 MB to 2,803,941 bytes, the projection of
# its 97 finished specimens with each chart's data carried compressed and every table kept live (D3-190's recommended
# figure, read by weight_options.py from a fresh strict build and pilot). It stays a hard stop in every mode, and the
# chapter's allocation in the page's projection moves with it.
CHAPTER_14_STOP = 2_803_941
CEILING = {"13": 0.25 * MB, "14": CHAPTER_14_STOP, "15": 0.60 * MB}
HARD_STOP = "14"
PAGE_BUDGET = 15.5 * MB
# DR-271 (November 13, 2026): the one fixed limit is the page, one file under 16 MB; past it the build writes no page, in
# every mode. Every allocation inside the page (chapter ceilings, chapter 14's stop, the chart kit and map geometry parts,
# the rules' allowance, a chart's tier average) is a figure the build reports as a note; the projection over 15.5 MB stays a
# warning, the page limit's early warning.
# Chat 10: the Gate 3 report Dustin approved (section 9) has the build report the projection past 15.5 MB and not stop on it,
# so it is a note marked as the early warning, and a strict build passes; the line stays at 15.5 MB.
PAGE_LIMIT = 16 * MB
# The allocation of each chapter not yet built (proposal section 3): Phase 3's three at their ceilings, Phase 4's seven
# at their own figures, Phase 5's two sharing 0.40 MB.
# Chat 10 (G3-07, the Gate 3 report's section 9, "Page weight"): Phase 4's seven chapters take the allocations Dustin
# approved, each sized from the built chapter nearest it in kind, 3,010,000 bytes in all, in place of a flat 2.54 MB / 7
# (362,857 bytes) each. The application kit's measured bytes re-size them later in chat 10 (PHASE_4_ALLOCATION's history is
# in work/handoffs/phase-4/20261121_Phase-4-Allocations.md). Each figure moves as its content needs; only 16 MB stops a build.
PHASE_4 = ("16", "20", "21", "22", "23", "24", "25")
PHASE_4_GATE_3 = {"16": 300_000, "20": 500_000, "21": 460_000, "22": 300_000, "23": 660_000, "24": 450_000, "25": 340_000}
# Re-sized later in chat 10 from the application kit's measured plates (one artboard plate 8,039 bytes as placed, an article
# page at four widths and two themes 187,145, a report page 11,355, a rule's words and frames 6,726 at today's median),
# counting what each chapter draws from the Gate 3 report's section 9 tables: 3,284,000 bytes in all, 274,000 more than
# Gate 3's. The counts and the arithmetic are in work/handoffs/phase-4/20261121_Phase-4-Allocations.md.
PHASE_4_CHAT_10 = {"16": 300_000, "20": 757_000, "21": 655_000, "22": 277_000, "23": 743_000, "24": 338_000, "25": 214_000}
# Chat 13b (DR-331, Phase 4 board 1 item 3, Engineer M's call): chapters 22 and 23 take 1b's mid figures, estimated from units
# measured on the page with C1 in place (work/build/scripts/phase-4/weight/forecast.py), rounded to the thousand, in place of chat
# 10's 277,000 and 743,000. The build prints the whole forecast (low, mid and high for chapters 22 to 25, 27 and 28) beside the
# projection. Chapters 24 and 25 keep chat 10's figures until their own chats measure them.
PHASE_4_CHAT_13B = {**PHASE_4_CHAT_10, "22": 386_000, "23": 875_000}
# Chat 15 (DR-405 to DR-407): chapters 24 and 25 re-sized from units measured on their first built plates: a report page as
# placed 5,593 bytes (page 3, text only) and an explainer face with its chart 12,641 (Engineers R and P, chat 15 notes). Chapter
# 24 at twenty pages (DR-407), about twelve of text at 5,600 and eight with a drawing at 12,600, each page's words beside it at
# 1,200, its style and the reader, then about 15 rules at the build's mid unit (7,777), a failure plate each (4,426) and two part
# crops each (about 4,000): about 510,000, held at 520,000. Chapter 25's seven pieces (the explainer's two faces at 28,756 as
# measured, the letterhead, three slides, the poster, the tent) and 9 rules with their failure plates: about 240,000.
PHASE_4_ALLOCATION = {**PHASE_4_CHAT_13B, "24": 520_000, "25": 240_000}
# Chat 11c (November 23, 2026): chapter 21 is placed, so the projection counts it at its built bytes (IN_PROGRESS holds a
# chapter at no less than its allocation): 1,096,989 bytes after round 2's weight steps (crops drawn from their part alone,
# the atlas style pruned to the rules its frames use, repeated drawings by <use> in a sprite of their own charged to
# chapter 21), from 1,539,423. The allocation stays the figure G3-07 approved; the overage is reported, never failed (DR-271).
ALLOCATION = {"13": 0.25 * MB, "14": CHAPTER_14_STOP, "15": 0.60 * MB,
              **PHASE_4_ALLOCATION,
              **{n: 0.40 * MB / 2 for n in ("27", "28")}}
# A chapter 14 specimen's average by tier (proposal section 3: words, table equivalent and data); "far over" is three times it
TIER_AVERAGE = {"core": 8 * 1024, "extended": 8 * 1024, "reference": 4 * 1024, "avoid": 2 * 1024}
FAR_OVER = 3.0
# Round 0's specimens Dustin approved on board 1 at their measured bytes (DR-237's board, D3-190's projection, which set
# chapter 14's stop with them in it): the far-over test lists them by name with their bytes instead of failing them, up to
# the bytes board 1 measured (the pilot with JSON islands); every other specimen keeps the test
BOARD_1_APPROVED = {"s-14-s05": 31_961, "s-14-s13": 47_212}
# The per-plate share (item 3 of the board 1 apply brief). Chapter 14 holds 97 finished specimens (the proposal's core and
# extended forms, section 3), and its renderer grows to one module per form at today's average. The parts of the chapter
# that are not plates keep the proposal's allocation, as the pilot projects them (chart_pilot.py), until a round builds and
# measures one: then that round sets its entry here to 0, since its bytes now sit in chapter 14's measured section.
# Round 5 (the main session, 05:16): the 97 core and extended forms are served by 95 specimens, since S06 and S13 each serve two
# forms (14.76 and 14.127, 14.34 and 14.128), so 95 plates finish the chapter; counted as 97, the share showed two plates
# "still to come" that never would be. (Reserved S97 and S98 are no entry plates and were never counted.)
PLATES = 95
FORMS = 97
NOT_PLATES = {"reference sketches (22 at 4 KB) and avoid entries (8 at 2 KB)": 22 * 4096 + 8 * 2048,
              # round 1 built rules 14.1 to 14.14 with their plates and the opener, now measured in chapter 14's section;
              # round 5's selection guide and palette specification keep their 0.10 MB (round 1 brief, Editor)
              "selection guide and palette specification": 100_000,
              "three complex examples": 90_000,
              "shared map geometry": 250_000}
# Call 4 (D3-479, round 1 fix pass): rules 14.1 to 14.14 with the opener take 0.20 MB and 12,288 bytes more, moved from
# chapter 14's room, so the eight narrow plates draw at their partner's width; the build measures them and warns past it.
# The sketch entries count whole (the creative director's weight paragraph): each one still to come is reserved at its
# sketch's cap (4,096 bytes for both tiers since D3-486) plus the words and frame the built sketch entries measure.
RULES_ALLOWANCE = 200_000 + 12_288
# R3-2 (round 3): the map geometry (geo.js, every layer every map shares) is carried once and weighed apart, against its
# own allowance; past it the build warns (and --strict fails)
GEOMETRY_ALLOWANCE = NOT_PLATES["shared map geometry"]
SKETCH_ENTRIES = {"reference": 22, "avoid": 8}
SKETCH_CAP = 4096
SKETCH_WORDS_DEFAULT = 3_800     # the creative director's measure of the four built, before the page measures its own
RULE_START = re.compile(r'<div class="rule" id="rule-14-(\d+)" data-rule="14\.\d+">')
NEXT_BLOCK = re.compile(r'<div class="rule"|<div class="rule-group"|<div class="closer"|<nav class="chapnav"|</section>')


def chapter14_parts(page):
    """Chapter 14's measured parts on a built page: rules 14.1 to 14.14 (each block with its plates), the opener's plate,
    and every sketch entry whole (its block with its plate) with its sketch's bytes. None when chapter 14 is not there."""
    i = page.find('id="data-visualization"')
    if i < 0:
        return None
    start = page.rfind("<section", 0, i)
    end = page.find("</section>", i)
    sec = page[start:end]
    size = lambda x: len(x.encode())
    rules, sketches, complex_ = 0, [], {}
    # round 5 (R5-1): the extras (the selection guide, the palette specification) are weighed each on its own, never with
    # the rule they follow, and Rules 14.142 to 14.144 (group 18) each whole with its plates
    extras = {}
    for m in EXTRA_START.finditer(sec):
        extras[m.group(1)] = size(element_at(sec, m.start(), "figure"))
    for m in RULE_START.finditer(sec):
        n = m.group(m.lastindex)
        nx = NEXT_BLOCK.search(sec, m.end())
        blk = sec[m.start():nx.start() if nx else len(sec)]
        inner = sum(size(element_at(blk, x.start(), "figure")) for x in EXTRA_START.finditer(blk))
        if int(n) <= 14:
            rules += size(blk) - inner
        if int(n) in COMPLEX_RULES:
            complex_["14." + n] = size(blk) - inner
        k = re.search(r'<figure class="plate plate--(avoid|sketch)\b', blk)
        if k:
            st = re.search(r'data-specimen="s-14-\d+-sketch"[^>]*>(.*?)</div></div><figcaption', blk, re.S)
            sk = sum(size(x) for x in re.findall(r"<svg\b.*?</svg>", st.group(1), re.S)) if st else 0
            sketches.append({"rule": "14." + n, "kind": k.group(1), "bytes": size(blk), "sketch_bytes": sk})
    op = re.search(r'<figure class="plate plate--opener[^"]*"[^>]*>.*?</figure>', sec, re.S)
    opener = size(op.group(0)) if op else 0
    # ED-E13 (round 2): the rule plates' shared style, printed once at the chapter's head, counts with the rules it serves
    pc = re.search(r'<style data-plate-css>.*?</style>', sec, re.S)
    css = size(pc.group(0)) if pc else 0
    return {"rules_1_to_14": rules, "opener": opener, "plate_css": css, "rules_and_opener": rules + opener + css, "allowance": RULES_ALLOWANCE,
            "sketch_entries": sketches, "extras": extras, "complex_examples": complex_}


EXTRA_START = re.compile(r'<figure class="plate plate--extra[^"]*" id="fig-(s-14-[\w-]+)"')
COMPLEX_RULES = (142, 143, 144)
EXTRAS_PLANNED = ("s-14-selection-guide", "s-14-palette-spec")
COMPLEX_SPECS = ("s-14-s96", "s-14-s97", "s-14-s98")   # the complex examples' kit figures (R5-1): not among the 97 entry plates


def element_at(text, start, tag):
    """The element that opens at start, through its matching close tag (nested ones of the same name counted)."""
    depth, i = 0, start
    pat = re.compile(rf"<{tag}\b|</{tag}>")
    for m in pat.finditer(text, start):
        depth += 1 if m.group(0) != f"</{tag}>" else -1
        if depth == 0:
            return text[start:m.end()]
    return text[start:]
# Chapters Phase 3 is still building: the projection counts each at no less than its allocation until its round ends.
# Chat 10: Phase 4's seven join them, since each is built across chats and reviewed at a board; a chapter in place counts
# at its bytes or its allocation, whichever is more, until Gate 4
# Chat 13b (DR-329, board 1 item 1, option 1a): a chapter Dustin has approved leaves the list and counts at its bytes. Chapters
# 16, 20 and 21 were approved as built on Phase 4 board 1 (DR-329); chapters 14 and 15 at Gate 3, so chapter 15's hold goes, and
# chapter 14 leaves with it (it weighs more than its allocation with the chart kit, so it held nothing; its stop is still reported
# against 2,803,941 bytes above). Chapters 22 to 25 stay until their boards.
# Chat 15: chapters 22 and 23 were approved as built on Phase 4 board 2 (DR-371), so they leave the list and count at their
# bytes; the 113,661 bytes the projection held for them return to the page's room.
APPROVED = ("14", "15", "16", "20", "21", "22", "23")
IN_PROGRESS = tuple(n for n in ("14", "15") + PHASE_4 if n not in APPROVED)
ENTRY_PLATE = re.compile(r"^s-14-s\d+$")   # an entry's specimen (R1-C3); a chapter-wide rule's plates (s-14-1-line) count under NOT_PLATES
KIT_SIZES = {}                   # set by expand(): the kit's parts as the page carries them, from oa-chart.mjs fragments
METHODS = ("lean", "load", "load-trim", "load-table")
DEFAULT_METHOD = "load-table"    # chosen by the round 0 pilot (engineer notes, "The drawing method")
CHART_RE = re.compile(r'<div data-oa-chart="([a-z0-9][a-z0-9-]*)"(?:\s+data-oa-ground="(newsprint|charcoal)")?\s*>\s*</div>')
KIT_RE = re.compile(r'<(style|script) data-oa-chart-kit>.*?</\1>', re.S)
FONT_TOLERANCE = 0.02            # base64 adds a third; the part may differ from 4/3 of the files by the @font-face text


def spec_for(cid, spec_dirs):
    for d in spec_dirs:
        p = Path(d) / f"{cid}.chart.json"
        if p.exists():
            return p
    p = KIT / "specs" / f"{cid}.json"
    # round 1 (contract R1-C3): chapter 14 places a maker's spec sNN as s-14-sNN, so its weight counts as chapter 14's plate
    m = re.match(r"^s-14-(s\d+)$", cid)
    if not p.exists() and m:
        p = KIT / "specs" / f"{m.group(1)}.json"
    return p if p.exists() else None


def expand(page, method, spec_dirs, warn, where_of=None, note=None):
    """Replace every chart placeholder in the page with the kit's figure; return the page and a record of each chart."""
    hits = list(CHART_RE.finditer(page))
    if not hits:
        return page, {}
    if method not in METHODS:
        warn("chart kit", f"drawing method {method!r} is not one of {', '.join(METHODS)}; {DEFAULT_METHOD} is used")
        method = DEFAULT_METHOD
    items, seen = [], {}
    for m in hits:
        cid, ground = m.group(1), m.group(2) or "newsprint"
        if cid in seen:
            warn(f"chart {cid}", "the chart is placed twice; each chart appears once")
            continue
        p = spec_for(cid, spec_dirs)
        if not p:
            warn(f"chart {cid}", f"no spec: write {cid}.chart.json beside the specimen, or work/build/chart-kit/specs/{cid}.json")
            seen[cid] = None
            continue
        seen[cid] = p
        it = {"key": cid, "spec": str(p), "ground": ground, "fid": f"oac-{cid}", "widths": [1440, 390]}
        # D3-487 (BC S3): a chapter 14 entry whose form changes on a phone also shows its phone drawing at a desk
        if re.match(r"^s-14-s\d+$", cid):
            try:
                if json.loads(Path(p).read_text()).get("phone") == "differs":
                    it["phone_view"] = True
            except (OSError, ValueError):
                pass
        items.append(it)
    out = {}
    if items:
        with tempfile.TemporaryDirectory() as td:
            lp, op = Path(td) / "in.json", Path(td) / "out.json"
            lp.write_text(json.dumps({"method": method, "items": items}))
            r = subprocess.run(["node", str(KIT / "oa-chart.mjs"), "fragments", "--in", str(lp), "--out", str(op)],
                               capture_output=True, text=True, cwd=str(ROOT))
            if r.returncode != 0 or not op.exists():
                warn("chart kit", f"the kit did not draw the charts: {(r.stderr or r.stdout).strip()[:400]}")
                return page, {}
            out = json.loads(op.read_text())
    KIT_SIZES.clear()
    KIT_SIZES.update(out.get("kit_sizes") or {})
    figs = out.get("items", {})
    rec = {}

    def repl(m):
        cid = m.group(1)
        it = figs.get(cid)
        if not it or not it.get("html"):
            return m.group(0)
        for f in it.get("faults", []):
            warn(f"chart {cid}", f)
        # round 2 fix pass: the kit's own gate faults (words crossed, red past its share) print as notes here; the kit's
        # build fails them
        for f in it.get("notes", []):
            (note or (lambda m: None))(f"chart {cid}: kit build fault, listed here: {f}")
        rec[cid] = {"id": it.get("id"), "form": it.get("form"), "tier": it.get("tier"), "rows": it.get("rows"),
                    "bytes": len(it["html"].encode()), "spec": (str(Path(seen[cid]).relative_to(ROOT)) if ROOT in Path(seen[cid]).parents else str(seen[cid])) if seen.get(cid) else None}
        return it["html"]

    page = CHART_RE.sub(repl, page)
    if rec:
        style = f"<style data-oa-chart-kit>\n{out['kit_css']}\n</style>"
        page = page.replace("</head>", style + "\n</head>", 1)
        if method in ("load", "load-trim", "load-table"):
            script = f"<script data-oa-chart-kit>\n{out['kit_js']}\nOAChart.words = {json.dumps(out['words'], ensure_ascii=False)};\n</script>"
            i = page.rfind("<script>")
            page = page[:i] + script + "\n" + page[i:]
    return page, rec


def kit_bytes(page):
    return sum(len(m.group(0).encode()) for m in KIT_RE.finditer(page))


def gates(weights, charts, fonts_file_bytes, present, warn, note=None):
    """The Phase 3 weight gates on a weighed page. Returns (stop message or None, the projection record). DR-271: the page's
    16 MB limit stops the build; an allocation past its figure goes to note(where, message), reported and never failing;
    the projection and the fonts' agreement with their manifest still warn."""
    note = note or (lambda w, m: None)
    ch = {n: v["bytes"] for n, v in weights["chapters"].items()}
    # R3-2: the page weighs the map geometry apart from the renderer; inside chapter 14's stop they count together
    kit = weights["parts"].get("chart kit", 0) + weights["parts"].get("map geometry", 0)
    for n in ("13", "15"):
        if n in ch and ch[n] > CEILING[n]:
            note(f"chapter {n}", f"weighs {ch[n] / MB:.3f} MB, over its Phase 3 ceiling of {CEILING[n] / MB:.2f} MB (proposal section 3), reported (DR-271)")
    # Chat 10 (G3-07): each Phase 4 chapter in place, against its own allocation, every build; past it, reported (DR-271)
    p4_built = {}
    for n in PHASE_4:
        if n in ch:
            a = ALLOCATION[n]
            p4_built[n] = {"bytes": ch[n], "allocation": round(a), "room": round(a - ch[n])}
            note(f"chapter {n}", f"weighs {ch[n]:,} bytes against its allocation of {a:,.0f} ({ch[n] / a * 100:.0f} percent)"
                                 + (", over it, reported (DR-271)" if ch[n] > a else f", {a - ch[n]:,.0f} bytes to spare"))
    stop = None
    if weights["bytes"] > PAGE_LIMIT:
        stop = (f"the page weighs {weights['bytes']:,} bytes, over the one fixed limit of {PAGE_LIMIT:,} (one file under 16 MB, DR-271); "
                "the build stops in every mode")
    c14 = ch.get("14", 0) + (kit if charts or "14" in ch else 0)
    if c14 > CEILING[HARD_STOP]:
        note("chapter 14", f"with the chart kit weighs {c14:,} bytes ({c14 / MB:.3f} MB), over its stop of {CEILING[HARD_STOP]:,.0f} bytes "
                           "(DR-227, raised by DR-238), reported; the studio raises it and logs the raise (DR-271)")
    # the fonts as their own part, against the manifest's files
    fp = weights["parts"].get("fonts", 0)
    if fonts_file_bytes:
        want = fonts_file_bytes * 4 / 3
        if abs(fp - want) > want * FONT_TOLERANCE + 4096:
            warn("page weight", f"the fonts part weighs {fp:,} bytes; the font manifest's files come to {want:,.0f} as embedded data")
    # each chapter 14 specimen against its tier's average
    approved = {}
    for cid, r in sorted(charts.items()):
        if not cid.startswith("s-14-"):
            continue
        avg = TIER_AVERAGE.get(r.get("tier") or "core", TIER_AVERAGE["core"])
        if r["bytes"] > FAR_OVER * avg and cid in BOARD_1_APPROVED and r["bytes"] <= BOARD_1_APPROVED[cid]:
            approved[cid] = {"bytes": r["bytes"], "board_1_bytes": BOARD_1_APPROVED[cid], "tier_average": avg}
        elif r["bytes"] > FAR_OVER * avg:
            note(f"chart {cid}", f"weighs {r['bytes']:,} bytes, far over its tier's average of {avg:,} ({FAR_OVER:g} times is {FAR_OVER * avg:,.0f}), "
                                 "reported (DR-271)")
    # the projection: today's bytes plus every unbuilt chapter's allocation
    unbuilt = {n: a for n, a in ALLOCATION.items() if n not in present}
    built14 = "14" in present
    # a chapter still being built (IN_PROGRESS) counts at no less than its allocation: round 1 places part of chapter 15,
    # and its measured bytes alone would hand the rest of its allocation to the page's room
    held = {}
    for n in IN_PROGRESS:
        if n in present:
            now = ch.get(n, 0) + (kit if n == "14" else 0)
            if now < ALLOCATION[n]:
                held[n] = ALLOCATION[n] - now
    proj = weights["bytes"] + sum(unbuilt.values()) - (kit if not built14 and kit else 0) + sum(held.values())
    rec = {"page_bytes": weights["bytes"], "unbuilt": {n: round(a) for n, a in sorted(unbuilt.items())},
           "held_to_allocation": {n: round(v) for n, v in sorted(held.items())},
           "projected_bytes": round(proj), "budget": PAGE_BUDGET, "chapter_14_with_kit": c14, "chart_kit": kit,
           "far_over_approved": approved, "phase_4_built": p4_built}
    parts14 = weights.get("chapter_14_parts")
    if parts14:
        rec["chapter_14_rules"] = {k: parts14.get(k, 0) for k in ("rules_1_to_14", "opener", "plate_css", "rules_and_opener", "allowance")}
        if parts14["rules_and_opener"] > RULES_ALLOWANCE:
            note("chapter 14", f"rules 14.1 to 14.14 with the opener weigh {parts14['rules_and_opener']:,} bytes, over their {RULES_ALLOWANCE:,} "
                               "(0.20 MB and the 12,288 bytes call 4 moved to them), reported (DR-271)")
        # round 5 (DR-271: each new plate's bytes are reported): the extras and the three complex examples, as placed
        r5 = {**{k: v for k, v in (parts14.get("extras") or {}).items()}, **{f"Rule {k}": v for k, v in (parts14.get("complex_examples") or {}).items()}}
        if r5:
            rec["chapter_14_round_5"] = r5
            note("chapter 14", "round 5's plates as placed, with their frames: " + "; ".join(f"{k} {v:,} bytes" for k, v in r5.items()))
    geo = weights["parts"].get("map geometry") or ((KIT_SIZES or {}).get("geo", 0) if kit else 0)
    if geo:
        rec["map_geometry"] = {"bytes": geo, "allowance": GEOMETRY_ALLOWANCE, "room": GEOMETRY_ALLOWANCE - geo}
        if geo > GEOMETRY_ALLOWANCE:
            note("chart kit", f"the shared map geometry (geo.js) weighs {geo:,} bytes, over its {GEOMETRY_ALLOWANCE:,} byte allowance (R3-2), reported (DR-271)")
    share = per_plate(ch.get("14", 0), kit, charts, KIT_SIZES, parts14)
    if share:
        rec["chapter_14_per_plate"] = share
    # ST-S10 (the fix pass after rounds 4 and 5): the room Phase 4 has, beside the projection. Phase 4's chapters not yet built
    # are counted at their allocation; the break-even is what each may weigh, on average, for the page to stay under 16 MB
    # and under the 15.5 MB warning with every other figure as projected, and the built chapters' median and mean (chapter
    # 14 aside, which carries the chart kit) say how near today's chapters run to it
    p4 = sorted(n for n in unbuilt if n in PHASE_4)
    if p4:
        rest = proj - sum(unbuilt[n] for n in p4)
        others = sorted(v for n, v in ch.items() if n != "14")
        mid = (others[len(others) // 2] if len(others) % 2 else (others[len(others) // 2 - 1] + others[len(others) // 2]) / 2) if others else None
        # chat 10 (G3-07): each at its own allocation, so the note gives each figure and their sum
        rec["phase_4"] = {"chapters": p4, "allocations": {n: round(unbuilt[n]) for n in p4}, "allocated": round(sum(unbuilt[n] for n in p4)),
                          "break_even_each_16mb": round((PAGE_LIMIT - rest) / len(p4)),
                          "break_even_each_15_5mb": round((PAGE_BUDGET - rest) / len(p4)),
                          "room_under_16mb": round(PAGE_LIMIT - proj), "room_under_15_5mb": round(PAGE_BUDGET - proj),
                          "built_chapters_median": round(mid) if mid is not None else None,
                          "built_chapters_mean": round(sum(others) / len(others)) if others else None, "built_chapters_counted": len(others)}
        r4 = rec["phase_4"]
        note("page weight", f"Phase 4's {len(p4)} chapters still to build are projected at their own allocations ("
                            + "; ".join(f"{n}: {r4['allocations'][n]:,}" for n in p4) + f"), {r4['allocated']:,} bytes in all; for the page to stay "
                            f"under 16 MB they may average {r4['break_even_each_16mb']:,} bytes each, and {r4['break_even_each_15_5mb']:,} to stay under "
                            f"the 15.5 MB warning"
                            + (f"; today's {r4['built_chapters_counted']} built chapters other than 14 weigh {r4['built_chapters_median']:,} bytes at the "
                               f"median and {r4['built_chapters_mean']:,} on average" if others else "") + " (ST-S10)")
    # Chat 10: the Gate 3 report Dustin approved (section 9, "Page weight") has the build report a projection past the 15.5 MB
    # line and not stop on it (DR-271); so it prints as a note, marked as the early warning, and a strict build passes. The
    # line stays at 15.5 MB, and only the page itself past 16 MB stops a build (above)
    rec["past_15_5mb"] = proj > PAGE_BUDGET
    if proj > PAGE_BUDGET:
        note("page weight", f"early warning: the projected page weighs {proj / MB:.2f} MB (today's {weights['bytes'] / MB:.2f} MB plus "
                            f"{sum(unbuilt.values()) / MB:.2f} MB for the chapters not yet built and {sum(held.values()) / MB:.2f} MB still to come in "
                            f"chapters being built), past the {PAGE_BUDGET / MB:.1f} MB line, {proj - PAGE_BUDGET:,.0f} bytes over it and "
                            f"{PAGE_LIMIT - proj:,.0f} under the 16 MB limit; reported, not failed (Gate 3 report, section 9; DR-271)")
    return stop, rec


def not_plates(parts14):
    """The reserve for chapter 14's parts that are not finished core and extended plates. With the page's measure (call 4):
    the sketch entries still to come whole, and what rules 14.1 to 14.14 have not yet spent of their allowance; without
    it, the proposal's figures."""
    if not parts14:
        return dict(NOT_PLATES)
    built = parts14.get("sketch_entries") or []
    words = (sum(x["bytes"] - x["sketch_bytes"] for x in built) / len(built)) if built else SKETCH_WORDS_DEFAULT
    to_come = max(0, sum(SKETCH_ENTRIES.values()) - len(built))
    out = {k: v for k, v in NOT_PLATES.items() if not k.startswith("reference sketches")}
    out[f"sketch entries whole ({to_come} to come at {SKETCH_CAP:,} bytes of sketch and {words:,.0f} of words and frame)"] = round(to_come * (SKETCH_CAP + words))
    out["rules 14.1 to 14.14 with the opener, unspent of their allowance (call 4)"] = max(0, RULES_ALLOWANCE - parts14["rules_and_opener"])
    # round 5: each extra and each complex example, once placed, is weighed in the chapter; its part of the reserve goes
    ex = parts14.get("extras") or {}
    left = [x for x in EXTRAS_PLANNED if x not in ex]
    out["selection guide and palette specification"] = round(NOT_PLATES["selection guide and palette specification"] * len(left) / len(EXTRAS_PLANNED))
    cx = parts14.get("complex_examples") or {}
    out["three complex examples"] = round(NOT_PLATES["three complex examples"] * (len(COMPLEX_RULES) - len(cx)) / len(COMPLEX_RULES))
    return out


def per_plate(ch14, kit, charts, sizes, parts14=None):
    """Chapter 14's room under its stop, divided among the finished specimens still to come.

    room = the stop, less the renderer grown to FORMS forms (the kit in the page without its map geometry, plus a module at
    today's average for each form still to come), less the parts that are not plates (NOT_PLATES), less what chapter 14's
    section weighs now; plates to come = PLATES less the core and extended charts placed in chapter 14. Each plate's share
    covers its figure, words, table equivalent, compressed data and plate frame. None while the page carries no kit."""
    if not kit or not sizes or not sizes.get("registered"):
        return None
    forms_bytes = sum((sizes.get("forms") or {}).values())
    avg = forms_bytes / sizes["registered"]
    renderer = kit - sizes.get("geo", 0) + max(0, FORMS - sizes["registered"]) * avg
    placed = sum(1 for cid, r in charts.items() if ENTRY_PLATE.match(cid) and cid not in COMPLEX_SPECS
                 and (r.get("tier") or "core").split(",")[0] in ("core", "extended"))
    to_come = max(0, PLATES - placed)
    reserve = not_plates(parts14)
    reserved = sum(reserve.values())
    room = CEILING[HARD_STOP] - renderer - reserved - ch14
    after = (f"{room:,.0f} bytes of room under its {CEILING[HARD_STOP]:,.0f} byte stop, after the renderer grown to {FORMS} forms, "
             f"{renderer:,.0f}, the parts that are not plates, {reserved:,}, and the chapter as built, {ch14:,}")
    if to_come:
        share = room / to_come
        line = (f"chapter 14's share per plate: {share:,.0f} bytes for each of the {to_come} finished specimens still to come "
                f"({after}); a plate's share covers its figure, words, table, compressed data and plate frame")
    else:
        # every plate placed: no share to give, the room is reported as it stands (DR-271)
        share = None
        line = f"chapter 14's plates: all {PLATES} finished specimens are placed, none still to come; {after}"
    return {"per_plate": round(share) if share is not None else None, "plates_to_come": to_come, "plates_placed": placed, "room": round(room),
            "stop": CEILING[HARD_STOP], "renderer_grown": round(renderer), "renderer_now": kit - sizes.get("geo", 0),
            "forms_registered": sizes["registered"], "form_average": round(avg), "not_plates": reserve,
            "chapter_14_now": ch14, "line": line}


def self_test():
    """Plant chapter 14 one byte over, a specimen far over its form's average and a projection over the budget; each
    must be caught. Also: chapters 13 and 15 over their ceilings, and a fonts part that disagrees with the manifest."""
    bad = 0

    def run(weights, charts, fonts, present):
        got, noted = [], []
        stop, rec = gates(weights, charts, fonts, present, lambda w, m: got.append(f"{w}: {m}"), lambda w, m: noted.append(f"{w}: {m}"))
        run.noted = noted
        return stop, rec, got

    base = {"bytes": 9_500_000, "parts": {"chart kit": 100_000, "fonts": int(300_000 * 4 / 3)}, "chapters": {}}
    cases = []
    w = json.loads(json.dumps(base)); w["chapters"]["14"] = {"bytes": int(CEILING["14"]) - 100_000 + 1}
    cases.append(("DR-271: chapter 14 one byte over its stop is reported, never stopped", w, {}, 300_000, {"14"}, "note", "over its stop of 2,803,941"))
    w = json.loads(json.dumps(base)); w["chapters"]["14"] = {"bytes": int(CEILING["14"]) - 100_000}
    cases.append(("chapter 14 exactly at its stop passes", w, {}, 300_000, {"14"}, "no stop", None))
    cases.append(("DR-271: a specimen far over its form's average is reported", base, {"s-14-s99": {"tier": "core", "bytes": 3 * 8 * 1024 + 1}}, 300_000, set(), "note", "far over"))
    cases.append(("a specimen just under three times passes", base, {"s-14-s98": {"tier": "core", "bytes": 3 * 8 * 1024}}, 300_000, set(), "none", "far over"))
    w = json.loads(json.dumps(base)); w["bytes"] = int(PAGE_BUDGET - sum(ALLOCATION.values()) + 1 + 100_000)
    cases.append(("chat 10: a projection past 15.5 MB is reported as the early warning, never failed (Gate 3 report section 9, DR-271)", w, {}, 300_000, set(), "note", "early warning: the projected page"))
    w = json.loads(json.dumps(base)); w["chapters"]["13"] = {"bytes": int(CEILING["13"]) + 1}
    cases.append(("DR-271: chapter 13 over its ceiling is reported", w, {}, 300_000, {"13"}, "note", "chapter 13"))
    w = json.loads(json.dumps(base)); w["chapters"]["15"] = {"bytes": int(CEILING["15"]) + 1}
    cases.append(("DR-271: chapter 15 over its ceiling is reported", w, {}, 300_000, {"15"}, "note", "chapter 15"))
    w = json.loads(json.dumps(base)); w["bytes"] = PAGE_LIMIT + 1
    cases.append(("DR-271: a page one byte over 16 MB stops", w, {}, 300_000, set(), "stop", None))
    w = json.loads(json.dumps(base)); w["bytes"] = PAGE_LIMIT
    cases.append(("DR-271: a page at 16,000,000 bytes is not stopped by the limit", w, {}, 300_000, set(), "no stop", None))
    cases.append(("fonts that disagree with the manifest", base, {}, 200_000, set(), "warn", "fonts part"))
    # board 1 (DR-238): the stop is 2,803,941 bytes, a hard stop at that figure; the old 1.75 MB stop no longer stops
    w = json.loads(json.dumps(base)); w["chapters"]["14"] = {"bytes": 2_803_941 - 100_000 + 1}
    cases.append(("DR-271: chapter 14 at 2,803,942 bytes with the kit is reported, never stopped", w, {}, 300_000, {"14"}, "no stop", None))
    w = json.loads(json.dumps(base)); w["chapters"]["14"] = {"bytes": 2_803_941 - 100_000}
    cases.append(("chapter 14 at 2,803,941 bytes with the kit passes", w, {}, 300_000, {"14"}, "no stop", None))
    w = json.loads(json.dumps(base)); w["chapters"]["14"] = {"bytes": 1_750_000 - 100_000 + 1}
    cases.append(("chapter 14 one byte over the old 1.75 MB stop passes now", w, {}, 300_000, {"14"}, "no stop", None))
    w = json.loads(json.dumps(base)); w["bytes"] = int(PAGE_BUDGET - sum(ALLOCATION.values()) + 100_000)
    cases.append(("a projection exactly at 15.5 MB, chapter 14 at its new allocation, passes", w, {}, 300_000, set(), "none", "projected page"))
    for name, weights, charts, fonts, present, want, text in cases:
        stop, rec, got = run(weights, charts, fonts, present)
        if want == "stop":
            ok = stop is not None
        elif want == "no stop":
            ok = stop is None
        elif want == "warn":
            ok = any(text in g for g in got)
        elif want == "note":
            ok = stop is None and any(text in g for g in run.noted) and not any(text in g for g in got)
        else:
            ok = not any(text in g for g in got)
        print(f"{'pass' if ok else 'FAIL'} {name}")
        bad += not ok
    # the hook's pattern and the kit's marks
    page = '<html><head></head><body><div data-oa-chart="s-14-s01"></div><script>x</script></body></html>'
    ok = [m.group(1) for m in CHART_RE.finditer(page)] == ["s-14-s01"]
    print(f"{'pass' if ok else 'FAIL'} the hook finds a placeholder")
    bad += not ok
    ok = spec_for("s-14-s03", []) == KIT / "specs" / "s03.json" and spec_for("s-14-s999", []) is None
    print(f"{'pass' if ok else 'FAIL'} chapter 14's s-14-sNN finds the maker's spec sNN.json")
    bad += not ok
    ok = kit_bytes('<style data-oa-chart-kit>abc</style><script data-oa-chart-kit>de</script>') == len('<style data-oa-chart-kit>abc</style>') + len('<script data-oa-chart-kit>de</script>')
    print(f"{'pass' if ok else 'FAIL'} the chart kit weighs as its own part")
    bad += not ok
    # board 1's approved specimens are listed, not failed, up to the bytes board 1 measured; a new one over keeps failing
    _, rec, got = run(base, {"s-14-s05": {"tier": "core", "bytes": 30_524}, "s-14-s99": {"tier": "core", "bytes": 30_524}}, 300_000, set())
    ok = "s-14-s05" in rec["far_over_approved"] and not any("s-14-s05" in g for g in got + run.noted) and any("s-14-s99" in g for g in run.noted)
    print(f"{'pass' if ok else 'FAIL'} S05, approved on board 1, is listed with its bytes; a new specimen as heavy is reported (DR-271)")
    bad += not ok
    _, rec, got = run(base, {"s-14-s13": {"tier": "core", "bytes": 47_213}}, 300_000, set())
    ok = any("s-14-s13" in g for g in run.noted) and not rec["far_over_approved"]
    print(f"{'pass' if ok else 'FAIL'} S13 one byte over its board 1 weight is reported again (DR-271)")
    bad += not ok
    # ST-S10 (fix pass after rounds 4 and 5): Phase 4's room beside the projection, by its own arithmetic
    w = json.loads(json.dumps(base)); w["chapters"]["01"] = {"bytes": 300_000}; w["chapters"]["02"] = {"bytes": 500_000}; w["chapters"]["03"] = {"bytes": 400_000}
    _, rec, _ = run(w, {}, 300_000, {"01", "02", "03"})
    p4 = rec.get("phase_4") or {}
    rest = rec["projected_bytes"] - sum(PHASE_4_ALLOCATION.values())
    ok = (p4.get("chapters") == sorted(PHASE_4) and p4.get("allocations") == PHASE_4_ALLOCATION and p4.get("allocated") == sum(PHASE_4_ALLOCATION.values()) == 3_733_000
          and abs(p4["break_even_each_16mb"] - (PAGE_LIMIT - rest) / 7) <= 1
          and abs(p4["break_even_each_15_5mb"] - (PAGE_BUDGET - rest) / 7) <= 1 and p4["built_chapters_median"] == 400_000 and p4["built_chapters_mean"] == 400_000
          and any("Phase 4's 7 chapters" in n and "(ST-S10)" in n and "24: 520,000" in n and "3,733,000 bytes in all" in n for n in run.noted))
    print(f"{'pass' if ok else 'FAIL'} ST-S10: Phase 4's seven allocations, their sum, the break-even under 16 MB and 15.5 MB, and the built chapters' median and mean, reported")
    bad += not ok
    # chat 10 (G3-07): the seven figures the Gate 3 report approved, and each built Phase 4 chapter reported against its own
    ok = (sum(PHASE_4_GATE_3.values()) == 3_010_000 and sum(PHASE_4_CHAT_10.values()) == 3_284_000
          and PHASE_4_CHAT_13B == {"16": 300_000, "20": 757_000, "21": 655_000, "22": 386_000, "23": 875_000, "24": 338_000, "25": 214_000}
          and PHASE_4_ALLOCATION == {"16": 300_000, "20": 757_000, "21": 655_000, "22": 386_000, "23": 875_000, "24": 520_000, "25": 240_000}
          and all(ALLOCATION[n] == PHASE_4_ALLOCATION[n] for n in PHASE_4) and IN_PROGRESS == ("24", "25"))
    print(f"{'pass' if ok else 'FAIL'} G3-07, chat 13b and chat 15: Phase 4's seven allocations, 3,733,000 bytes in all, chapters 24 and 25 from their measured "
          "units (chat 13b's 3,525,000, chat 10's 3,284,000 and Gate 3's 3,010,000 kept as the record); chapters 24 and 25 held while built, 22 and 23 approved (DR-371)")
    bad += not ok
    w = json.loads(json.dumps(base)); w["chapters"]["24"] = {"bytes": 470_000}; w["chapters"]["25"] = {"bytes": 240_001}
    _, rec, got = run(w, {}, 300_000, {"24", "25"})
    ok = (rec["phase_4_built"] == {"24": {"bytes": 470_000, "allocation": 520_000, "room": 50_000}, "25": {"bytes": 240_001, "allocation": 240_000, "room": -1}}
          and any(n.startswith("chapter 24: weighs 470,000 bytes against its allocation of 520,000 (90 percent), 50,000 bytes to spare") for n in run.noted)
          and any(n.startswith("chapter 25: weighs 240,001 bytes against its allocation of 240,000") and "over it, reported (DR-271)" in n for n in run.noted)
          and not any("chapter 25" in g for g in got) and rec["held_to_allocation"].get("24") == 50_000 and "25" not in rec["held_to_allocation"]
          and rec["phase_4"]["chapters"] == ["16", "20", "21", "22", "23"])
    print(f"{'pass' if ok else 'FAIL'} G3-07: a Phase 4 chapter being built is reported against its own allocation (under it, and one byte over), and held to it in the projection")
    bad += not ok
    # DR-329 (chat 13b): an approved chapter counts at its bytes, under its allocation or not; one still being built at no less
    w = json.loads(json.dumps(base))
    for n, b in (("14", 1_000_000), ("15", 200_000), ("16", 250_000), ("20", 700_000), ("21", 600_000), ("24", 100_000)):
        w["chapters"][n] = {"bytes": b}
    _, rec, _ = run(w, {}, 300_000, {"14", "15", "16", "20", "21", "24"})
    ok = (rec["held_to_allocation"] == {"24": 420_000}
          and rec["projected_bytes"] == round(w["bytes"] + sum(a for n, a in ALLOCATION.items() if n not in ("14", "15", "16", "20", "21", "24")) - 0 + 420_000))
    print(f"{'pass' if ok else 'FAIL'} DR-329: chapters 14, 15, 16, 20 and 21, approved, count at their bytes under their allocations; chapter 24, being built, is held to its own")
    bad += not ok
    # the stop's figure, its allocation in the projection, and the per-plate share's arithmetic
    ok = CEILING[HARD_STOP] == 2_803_941 and ALLOCATION["14"] == 2_803_941 and HARD_STOP == "14"
    print(f"{'pass' if ok else 'FAIL'} chapter 14's stop and allocation are 2,803,941 bytes (DR-238)")
    bad += not ok
    sz = {"registered": 10, "geo": 5_000, "forms": {"a.js": 30_000, "b.js": 10_000}}
    sh = per_plate(0, 105_000, {"s-14-s01": {"tier": "core"}, "s-14-s02": {"tier": "reference"}, "s-13-1-correct": {"tier": "core"},
                                "s-14-3-correct": {"tier": "core"}, "s-14-1-line": {"tier": "core"}}, sz)
    want = (2_803_941 - (100_000 + 87 * 4_000) - sum(NOT_PLATES.values())) / (PLATES - 1)
    ok = sh is not None and sh["plates_to_come"] == PLATES - 1 and sh["renderer_grown"] == 448_000 and abs(sh["per_plate"] - want) < 1
    print(f"{'pass' if ok else 'FAIL'} the per-plate share: the stop less the grown renderer and the parts that are not plates, over the core and extended plates to come")
    bad += not ok
    ok = per_plate(0, 0, {}, {}) is None
    print(f"{'pass' if ok else 'FAIL'} no per-plate share on a page with no chart kit")
    bad += not ok
    # round 5: with every plate placed (95 specimens for the 97 core and extended forms) the note says none is to come and
    # gives the room, and a complex example's kit figure (S96) is not counted as an entry plate
    full = {f"s-14-s{k:02d}": {"tier": "core"} for k in range(1, PLATES + 1)}
    full["s-14-s96"] = {"tier": "core"}
    sh = per_plate(0, 105_000, full, sz)
    ok = sh is not None and sh["plates_to_come"] == 0 and sh["per_plate"] is None and "none still to come" in sh["line"] and sh["plates_placed"] == PLATES
    print(f"{'pass' if ok else 'FAIL'} every plate placed: no share and none to come, the room reported; S96 counts as no entry plate")
    bad += not ok
    # call 4 (round 1 fix pass): the rules' allowance and the sketch entries counted whole, from the page's measure
    p14 = {"rules_1_to_14": 190_000, "opener": 4_000, "rules_and_opener": 194_000, "allowance": RULES_ALLOWANCE,
           "sketch_entries": [{"rule": "14.24", "kind": "avoid", "bytes": 6_000, "sketch_bytes": 2_000}, {"rule": "14.43", "kind": "sketch", "bytes": 7_000, "sketch_bytes": 3_000}]}
    rs = not_plates(p14)
    want = 28 * (4096 + 4_000) + (RULES_ALLOWANCE - 194_000) + 100_000 + 90_000 + 250_000
    ok = abs(sum(rs.values()) - want) <= 1
    print(f"{'pass' if ok else 'FAIL'} call 4: 28 sketch entries to come whole at the built ones' words, and the rules' unspent 18,288 bytes, reserved")
    bad += not ok
    w = json.loads(json.dumps(base)); w["chapter_14_parts"] = dict(p14, rules_and_opener=RULES_ALLOWANCE + 1)
    _, rec, got = run(w, {}, 300_000, set())
    ok = any("over their 212,288" in g for g in run.noted) and not any("212,288" in g for g in got)
    print(f"{'pass' if ok else 'FAIL'} rules 14.1 to 14.14 with the opener one byte over 212,288 are reported (DR-271)")
    bad += not ok
    pg = ('<section class="chapter" id="data-visualization"><figure class="plate plate--opener" id="fig-s-14-opener"><p>Op</p></figure>'
          '<div class="rule" id="rule-14-1" data-rule="14.1"><p>One</p></div><div class="rule" id="rule-14-24" data-rule="14.24"><p>W</p></div>'
          '<figure class="plate plate--avoid" id="fig-s-14-24-sketch"><div class="plate-scroll"><div class="plate-stage" data-specimen="s-14-24-sketch">'
          '<svg class="oac-svg oac-sketch">x</svg></div></div><figcaption>c</figcaption></figure><div class="closer" id="x"></div></section>')
    m = chapter14_parts(pg)
    ok = m is not None and m["rules_1_to_14"] == len('<div class="rule" id="rule-14-1" data-rule="14.1"><p>One</p></div>') and m["opener"] > 0 \
        and len(m["sketch_entries"]) == 1 and m["sketch_entries"][0]["sketch_bytes"] == len('<svg class="oac-svg oac-sketch">x</svg>')
    print(f"{'pass' if ok else 'FAIL'} the page's measure finds rules 14.1 to 14.14, the opener and each sketch entry whole")
    bad += not ok
    css = '<style data-plate-css>@scope (#data-visualization [data-specimen]) {\n.a { color: var(--x) }\n}</style>'
    m2 = chapter14_parts(pg.replace('<figure class="plate plate--opener"', css + '<figure class="plate plate--opener"', 1))
    ok = m2 is not None and m2["plate_css"] == len(css) and m2["rules_and_opener"] == m["rules_and_opener"] + len(css)
    print(f"{'pass' if ok else 'FAIL'} ED-E13: the chapter's shared plate style counts with rules 14.1 to 14.14 and the opener")
    bad += not ok
    # round 5 (R5-1): an extra after Rule 14.5 is weighed on its own and leaves the rules' measure; a group 18 rule is weighed
    # whole; each placed extra and complex example takes its part out of the reserve
    ext = '<figure class="plate plate--extra" id="fig-s-14-palette-spec" data-oa-contents><div><figure class="oac-fig">k</figure></div></figure>'
    r5 = '<div class="rule" id="rule-14-5" data-rule="14.5"><p>Five</p></div>'
    r142 = '<div class="rule" id="rule-14-142" data-rule="14.142"><p>Full</p></div>'
    pg5 = pg.replace('<div class="rule" id="rule-14-24"', r5 + ext + r142 + '<div class="rule" id="rule-14-24"', 1)
    m5 = chapter14_parts(pg5)
    rest = not_plates(m5)
    ok = (m5 is not None and m5["rules_1_to_14"] == m["rules_1_to_14"] + len(r5) and m5["extras"] == {"s-14-palette-spec": len(ext)}
          and m5["complex_examples"] == {"14.142": len(r142)} and rest["selection guide and palette specification"] == 50_000
          and rest["three complex examples"] == 60_000 and not_plates(m)["selection guide and palette specification"] == 100_000)
    print(f"{'pass' if ok else 'FAIL'} round 5: an extra and a group 18 rule are weighed apart, and each takes its part out of the reserve")
    bad += not ok
    # R3-2: the map geometry is weighed apart, against its 250,000 bytes
    KIT_SIZES.clear(); KIT_SIZES.update({"geo": GEOMETRY_ALLOWANCE + 1, "registered": 1, "forms": {"a.js": 1}})
    _, rec, got = run(base, {}, 300_000, set())
    over = any("shared map geometry" in g for g in run.noted) and rec["map_geometry"]["room"] == -1
    KIT_SIZES.update({"geo": GEOMETRY_ALLOWANCE})
    _, rec, got = run(base, {}, 300_000, set())
    ok = over and not any("shared map geometry" in g for g in got + run.noted) and rec["map_geometry"]["bytes"] == 250_000
    KIT_SIZES.clear()
    print(f"{'pass' if ok else 'FAIL'} R3-2: map geometry one byte over its 250,000 bytes is reported (DR-271), and at them nothing")
    bad += not ok
    print("guide_charts self-test: " + ("every planted fault caught" if not bad else f"{bad} failed"))
    return bad


if __name__ == "__main__":
    if "--self-test" in sys.argv:
        sys.exit(1 if self_test() else 0)
    print(__doc__)
