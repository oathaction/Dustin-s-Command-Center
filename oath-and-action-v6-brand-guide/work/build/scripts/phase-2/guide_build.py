"""Assemble the Oath & Action Edition 06 guide page from chapter JSON and specimen fragments.

Usage:
  python3 -I work/build/scripts/phase-2/guide_build.py [--out PATH] [--demo] [--strict] [--quiet]
  python3 -I work/build/scripts/phase-2/guide_build.py --chapters DIR --specimens DIR [--code DIR] --out PATH   (fixtures and tests)
  python3 -I work/build/scripts/phase-2/guide_build.py --sprite-root DIR ...   (the sprite families from fixture folders)

Reads, from the repository root (found from this file's place, so the working folder does not matter):
  work/build/guide/chapters/NN-anchor.json        one per chapter, written by the makers (Stage A brief, content contract);
                                                  chapter 08 is 08-lockmark.json from the apply pass (D2-325)
  work/build/guide/chapters/proofs.json           optional: order, groups and captions for the identity proofs appendix
  work/build/guide/specimens/<id>.html            one self-contained fragment per specimen
  work/build/guide/specimens/manifest-*.json      { id: { chapter, rule, width_px, alt, illustrative, notes, ... } }
  work/build/guide/shell/guide-shell.css, guide-shell.js   the shell's own style and script (engineer)
  work/build/guide/code/c-NN-name.html, .css, .js   code to copy (DR-203): a rule shows a set with "code"; stage C
  work/build/tokens/tokens.css (inlined) and tokens.json (token names and values), when they exist;
  until then a provisional block generated from work/build/tokens/20261021_Token-Schema-Draft.json
  work/build/assets/identity/...                   the wordmark masters and ampersand B for the hinge divider
  work/build/assets/civic-line-v6/black/, pillar-icons/, civic-line-v6/fit-24/, utility/svg-24/ and svg-16/
                                                  the sprite's four families (the November 10 and 11 promotion briefs);
                                                  a page draws them by <use href="#oa-sym-...">; no _archive/ is read
  work/handoffs/phase-2/20261110_Stage-B-Ch10-Construction.md, section 10   the list of 41 that read at 24 px (DR-136)

Gate 2 (November 11, 2026) also reads:
  work/build/guide/front/where-to-start.json       the "Where to start" front page, written by the editor (D2-1698)
  work/build/guide/front/edition.json              the edition line, the colophon's type words and the license titles
  work/build/assets/fonts/20261111_Font-Manifest.json and its files   the three typefaces, embedded (D2-1697)

Writes work/boards/phase-2/gate-2/20261111_Gate-2-Preview.html: one page that stands alone, its fonts inside it. Version 7's
page, work/boards/phase-2/stage-a/20261106_Stage-A-Chapters.html, stays as that version's record and is never rebuilt.
Any chapter of 01 to 08 without a JSON file gets a placeholder that keeps its anchor and contents entry, so the page
builds with none, some or all chapters. A later chapter joins the page, under its part opener, once its file exists
(chapter 11 from the apply pass, D2-324); the other chapters of that part show as "Coming later". --demo fills the
placeholders with the shell's sample rules (work/build/guide/shell/fixtures/), labeled as a template demonstration.

Cross-references: every "Rule NN.n" (or "Rules NN.n and NN.m", "Rules NN.n to NN.m", "#rule-NN-n") in reader text,
specimens, captions and alt text must name a rule the page holds when chapter NN is in the page, and no sentence may
still carry one of chapter 08's numbers from before it became The lockmark (D2-325). Each miss is a warning, so
--strict fails until it is fixed. --self-test proves these and the other apply-pass checks on fixtures.

The build never stops on content problems. It prints each one as a warning and writes them, with counts, to
<out stem>-Build-Report.json beside the page. --strict exits 1 when there is any warning.
"""
import argparse
import base64
import datetime
import hashlib
import html
import html.parser
import io
import json
import re
import sys
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[4]
# Phase 3 (round 0, November 11, 2026): the chart kit's hook, the weight gates and the projection live in their own module
sys.path.insert(0, str(ROOT / "work/build/scripts/phase-3"))
import guide_charts  # noqa: E402
import weight_pass  # noqa: E402   Phase 3 weight pass: CSS white space and PNG compression, no change a reader sees
# Chat 10 (P4-5): the photographs the page carries once, which any plate shows by name (contract C1, engineer notes)
sys.path.insert(0, str(ROOT / "work/build/scripts/phase-4"))
import guide_photos  # noqa: E402
# Chat 13b (DR-331, Phase 4 board 1 item 3): C1's four build steps (3a plate styles once, 3b PNGs from the lossless cache,
# 3c chapter 20's repeated drawings by <use>, 3d three characters as themselves); --no-c1 builds the same tree without them
sys.path.insert(0, str(ROOT / "work/build/scripts/phase-4/weight"))
import c1 as c1_steps  # noqa: E402
import forecast as weight_forecast  # noqa: E402   1b: chapters 22 to 25, 27 and 28 from units measured on the page
# Chat 11 (contract C4): the application kit's plates, placed by the hook in the kit's own folder
sys.path.insert(0, str(ROOT / "work/build/app-kit/tools"))
import app_plates  # noqa: E402
GUIDE = ROOT / "work/build/guide"
SHELL = GUIDE / "shell"
TOKENS_CSS = ROOT / "work/build/tokens/tokens.css"
TOKENS_JSON = ROOT / "work/build/tokens/tokens.json"
TOKENS_DRAFT = ROOT / "work/build/tokens/20261021_Token-Schema-Draft.json"
# Token families that must each have a reader in the page (D2-402): the marks on the tracker's shapes and the utility icons
READ_FAMILIES = ("--oa-component-mark-", "--oa-component-icon-utility-")
ASSETS = ROOT / "work/build/assets"
# Apply 3b (December 29, 2026): the masters as Dustin approved them by name on December 16. C2 (DR-493): the 16 and 24 px
# wordmark masters redrawn on whole pixels. C4 (DR-495): the display wordmark and ampersand B's display master with the
# arm's inner edge straight. The files they replace stay beside them as the record (DR-181's form).
WORDMARK_24 = ASSETS / "identity/wordmark/20261229_Wordmark-24px-Master.svg"
WORDMARK_16 = ASSETS / "identity/wordmark/20261229_Wordmark-16px-Master.svg"
WORDMARK_DISPLAY = ASSETS / "identity/wordmark/20261229_Wordmark-Display-Master.svg"
AMP_B_24 = ASSETS / "identity/ampersand/20261028_Amp-B-24px-Master.svg"
AMP_B_DISPLAY = ASSETS / "identity/ampersand/20261229_Amp-B-Display-Master.svg"   # Apply 1 (B15, FE1-11): the cover's crop; C4's edge (DR-495)
# Gate 2 (D2-1702): the preview is the page Dustin sees from now on, republished as version 8 (DR-225). Version 7's page,
# work/boards/phase-2/stage-a/20261106_Stage-A-Chapters.html, stays as that version's record and is never rebuilt.
DEFAULT_OUT = ROOT / "work/boards/phase-2/gate-2/20261111_Gate-2-Preview.html"
KIT_SHARE = ROOT / "work/build/chart-kit/plate-share.json"   # D3-1497: chapter 14's share per plate, for the kit's weight line
EDITION_DATE = "November 7, 2026"   # the apply pass draft; a build without edition.json still prints it
FRONT = GUIDE / "front"
START_JSON = FRONT / "where-to-start.json"            # the editor's words (D2-1698)
START_DEMO = SHELL / "fixtures/where-to-start-demo.json"   # a --demo build's front page, linking only anchors the demo holds
EDITION_JSON = FRONT / "edition.json"                 # the edition line, the Type row and the license titles, in the editor's words
FONTS_DIR = ASSETS / "fonts"
FONT_MANIFEST = FONTS_DIR / "20261111_Font-Manifest.json"   # written by fonts_fetch.py (D2-1697)

e = html.escape

# ---------------------------------------------------------------------------------------------------------------
# The contents. Chapter list, parts and instruction lines as in work/ledger/20261021_Guide-Architecture-Map.md,
# section 2, and work/build/scripts/phase-1/build_navigation_wireframe.py (the Gate 1 wireframe). A chapter JSON's
# own title and instruction line win over these for the chapters it covers.
# ---------------------------------------------------------------------------------------------------------------
PARTS = [
    ("foundations", "Foundations", "The identity, its voice, color and type, the page grid and the lockmark."),
    ("symbols", "Symbols and graphics", "Pillar icons, topic symbols, status and utility icons, and the graphic devices that guide a reader."),
    ("evidence", "Evidence and media", "How a claim carries its source, then charts, systems graphics and imagery."),
    ("behavior", "Behavior", "How the guide and its products respond to readers who use a keyboard, a screen reader, zoom or touch."),
    ("applications", "Applications", "The system at exact sizes, from the website and the atlas to print."),
    ("production", "Production", "Tokens, files and the checklist that ships them."),
]
PART_NAME = {s: n for s, n, _ in PARTS}
PART_ANCHOR_ALIAS = {"applications": "in-use"}

CHAPTERS = [
    ("01", "purpose", "Purpose", "foundations", "Learn what Oath & Action does, and how its pillars and nonpartisan rules shape every piece."),
    ("02", "voice", "Voice", "foundations", "Write the way you’d explain a rule to a neighbor, and quote the brand lines exactly."),
    ("03", "identity", "Identity", "foundations", "Pick the lockup that fits the surface and size, and give it room on every side."),
    ("04", "ampersand", "The Ampersand and the hinge", "foundations", "Use the ampersand once per composition to join a commitment to what it produces."),
    ("05", "color", "Color", "foundations", "Choose a surface first, then the text and graphic colors that pass on it."),
    ("06", "type", "Type", "foundations", "Set every word at a readable size with the three faces and the type scale."),
    ("07", "layout", "Layout and spacing", "foundations", "Build each page on the column grid and spacing scale, readable at every width."),
    # D2-325, D2-326: chapter 08 is The lockmark, anchor "lockmark"; its instruction line is the identity designer's.
    ("08", "lockmark", "The lockmark", "foundations", "Draw the lockmark from its master, and place it only in its four fixed places."),
    # D2-415: chapter 09 is "Pillar icons", Dustin's term in DR-105 and DR-111. D2-446: its anchor becomes pillar-icons at
    # stage B, with no alias for pillar-marks, since no link to it reached a reader. 10 and 12 keep the map's anchors.
    ("09", "pillar-icons", "Pillar icons", "symbols", "Mark which pillar a piece serves, always in the order Explain, Track, Connect, Act."),
    ("10", "symbols", "Topic and atlas symbols", "symbols", "Find the symbol for a subject or an atlas element and set it with its label."),
    ("11", "icons", "Status and utility icons", "symbols", "Give each record state or interface action a glyph and a word that read without color."),
    ("12", "graphic-devices", "Graphic devices and patterns", "symbols", "Add dividers, frames, markers and watermarks only where they help someone read."),
    ("13", "evidence", "Evidence and sourcing", "evidence", "Name the kind of evidence behind each claim, with its source and any label beside it."),
    ("14", "data-visualization", "Data visualization", "evidence", "Start from the reader's question to choose a chart, then title it with the evidence it shows."),
    ("15", "systems-graphics", "Systems graphics", "evidence", "Draw Atlas V7's mechanisms so a reader can follow them one link at a time."),
    ("16", "photography", "Photography, illustration and video", "evidence", "Show public life as it happens, and label every placeholder and generated image."),
    ("17", "motion-and-states", "Motion and states", "behavior", "Keep motion under the reader's control, and give every state visible text."),
    ("18", "components", "Components and interaction", "behavior", "Build controls that work by keyboard and screen reader and announce every change."),
    ("19", "accessibility", "Accessibility", "behavior", "Check a page against WCAG 2.2 AA before you call it finished."),
    ("20", "web", "Web", "applications", "Build each web page from the system, opening on the reader's question."),
    ("21", "atlas", "The atlas", "applications", "Apply the system to the atlas, with typed IDs and evidence a step from every claim."),
    ("22", "newsletter-and-email", "Newsletter and email", "applications", "Build an email that reads well with images off and web fonts unavailable."),
    ("23", "social-and-video", "Social and video", "applications", "Size each post and video frame for its platform, with text clear of the app's buttons."),
    ("24", "reports", "Reports", "applications", "Lay out a report page by page, from the cover to the source notes."),
    ("25", "print", "Print and presentation", "applications", "Proof each slide and printed piece at its real size before it goes out."),
    ("26", "tokens", "Tokens and how to choose them", "production", "Choose a token step by step from its surface, and call it by name."),
    ("27", "assets", "Assets and downloads", "production", "Download the file for your size and surface, and see which chapter governs it."),
    ("28", "standards", "Standards checklist", "production", "Run the checklist before you publish anything."),
]
CHAPTER = {c[0]: c for c in CHAPTERS}
STAGE_A = [c[0] for c in CHAPTERS if c[3] == "foundations"]
OWNER = {"01": "editor", "02": "editor", "03": "identity designer", "04": "identity designer", "08": "identity designer",
         "05": "systems designer", "06": "systems designer", "07": "systems designer", "11": "systems designer"}

# A chapter file under an old name, read with a note while its new file is missing, so other makers keep building
# through a rename; once the new file exists, the old name is a warning. The apply pass used {"08": "signal-grid"}
# while 08-signal-grid.json became 08-lockmark.json (D2-325). That rename landed on November 7, 2026, so the map is
# empty and the build expects 08-lockmark.json: an 08-signal-grid.json is now a warning.
LEGACY_FILE = {}

# V5 anchors kept as aliases on their new homes (map section 4). V5's #grid now lands on The lockmark (D2-325).
ALIASES = {"lockmark": "grid", "symbols": "topic-icons", "data-visualization": "data",
           "motion-and-states": "motion", "systems-graphics": "atlas-system"}

# Chapter-level Related chapters, with reasons, from map section 10. A chapter JSON may replace them with
# "related_chapters": [ {"chapter": "06", "reason": "..."} ].
RELATED_DEFAULT = {
    "01": [("02", "The lines that state the purpose."), ("04", "The hinge in full."), ("09", "The pillar icons."), ("21", "The atlas as the purpose at work.")],
    "02": [("01", "What the voice serves."), ("04", "Hinge headlines."), ("13", "Sourcing and the Act label."), ("22", "The voice in email.")],
    "03": [("04", "The ampersand inside the wordmark."), ("05", "The approved surfaces."), ("07", "Clear space on the grid."), ("27", "The logo files.")],
    "04": [("03", "The wordmark the ampersand belongs to."), ("02", "Hinge headlines in copy."), ("12", "The divider index."), ("17", "Hinge motion.")],
    "05": [("06", "Which sizes count as large text."), ("08", "The lockmark and its red lever."), ("14", "The data palettes."), ("17", "States."), ("26", "The color tokens.")],
    "06": [("05", "The pairs that pass."), ("07", "Measure and rhythm."), ("19", "Reading size and zoom."), ("22", "The email stack.")],
    "07": [("06", "The type scale the grid carries."), ("08", "The four fixed places of the lockmark."), ("20", "Web pages on the grid."), ("25", "Print and slides on the grid.")],
    # DR-110: the lockmark keeps four fixed places and codes nothing, so trackers move to chapter 11
    "08": [("03", "The lockups that carry the lockmark."), ("07", "The page header and footer it sits in."), ("11", "Trackers, drawn as numbered steps."), ("14", "The lockmark in a chart’s footer.")],
}

FRONT_CONTENTS = "Jump to any chapter by its part or number."
LOCKED = {
    "tagline": "A country that answers to its people.",
    "pillars": ["Explain", "Track", "Connect", "Act"],
    "commitment": "Clarity is our duty. Action is our promise.",   # Apply 1 (FE13-01): the colophon's row quotes it
}

RULE_ID = re.compile(r"^(\d{2})\.(\d{1,3})$")

# ---------------------------------------------------------------------------------------------------------------
# Cross-references (apply pass, D2-325). A citation is "Rule 05.2", "Rules 05.3 and 05.5", "Rules 08.4 to 08.8" or a
# link to "#rule-05-2". When chapter NN is in the page, every rule it cites must exist there.
# ---------------------------------------------------------------------------------------------------------------
XREF = re.compile(r"\bRules?(?:\s| )+\d{2}\.\d{1,3}\b(?:\s*(?:,|and|or|to|through)\s*\d{2}\.\d{1,3}\b)*")
XREF_HREF = re.compile(r"#rule-(\d{2})-(\d{1,3})\b")
# Sentences that carried chapter 08's numbers before it became The lockmark, read from commit 3130c5b (the page before
# the apply pass). Each points at a rule that moved, changed or retired, so the build warns while one survives as written.
OLD_08_REFS = [
    "Rule 08.8 sets the grid and icon that may lead a kicker",
    "The composer after Rule 08.9 builds only the combinations",
    "40 px, bottom right, inside the margin (Rule 08.2)",
]
XREF_SKIP_KEYS = {"specimen", "id", "after_rule", "before_rule", "token", "tokens", "files", "number", "anchor", "part", "planned_rules",
                  "chapter", "related", "related_rules", "_legacy_file", "notes", "opener", "set"}


def cited_rules(text):
    """Every (chapter, rule) a string cites, with ranges expanded: "Rules 08.4 to 08.6" gives 08.4, 08.5 and 08.6."""
    out = []
    for m in XREF.finditer(text):
        toks = re.findall(r"(\d{2})\.(\d{1,3})|\b(to|through)\b", m.group(0))
        prev, rng = None, False
        for a, b, word in toks:
            if word:
                rng = True
                continue
            cur = (a, int(b))
            if rng and prev and prev[0] == cur[0] and cur[1] > prev[1]:
                out += [(a, k) for k in range(prev[1] + 1, cur[1])]
            out.append(cur)
            prev, rng = cur, False
    out += [(a, int(b)) for a, b in XREF_HREF.findall(text)]
    return out


def reader_text(s):
    """Markup as a reader meets it: styles, scripts and comments gone, tags as spaces, entities decoded, one space."""
    s = re.sub(r"<style\b.*?</style>|<script\b.*?</script>|<!--.*?-->", " ", str(s), flags=re.S | re.I)
    hrefs = " ".join(re.findall(r"#rule-\d{2}-\d{1,3}\b", s))   # links keep their targets, which tags would lose
    s = re.sub(r"<[^>]+>", " ", s)
    return re.sub(r"\s+", " ", html.unescape(s)).strip() + (" " + hrefs if hrefs else "")


def json_strings(node, where, out, path=()):
    if isinstance(node, str):
        out.append((where + (" " + ".".join(str(p) for p in path) if path else ""), node))
    elif isinstance(node, list):
        for i, x in enumerate(node):
            rid = x.get("id") if isinstance(x, dict) and isinstance(x.get("id"), str) else None
            json_strings(x, where, out, path + ((f"rule {rid}",) if rid else (i,)))
    elif isinstance(node, dict):
        for k, v in node.items():
            if k not in XREF_SKIP_KEYS:
                json_strings(v, where, out, path + (k,))


def check_cross_refs(chapters, pconf, specs):
    """Warn on a citation of a rule that the page's copy of its chapter does not hold, and on any sentence that still
    carries one of chapter 08's numbers from before the lockmark rename. Reads every reader string: chapter files,
    proofs.json, the placed specimens, and their alt text, captions and labels."""
    texts = []
    for n, d in sorted(chapters.items()):
        json_strings(d, d.get("_legacy_file") or f"{n}-{CHAPTER[n][1]}.json", texts)
    if pconf:
        json_strings(pconf, "proofs.json", texts)
    for sid in specs.used:
        p = specs.files.get(sid)
        if p:
            texts.append((f"specimen {sid}", p.read_text()))
        meta = specs.meta(sid)
        for k in ("alt", "caption", "label"):
            if meta.get(k):
                texts.append((f"{specs.origin.get(sid, 'manifest')} {sid}.{k}", str(meta[k])))
    held = {n: {str(r.get("id")) for r in (d.get("rules") or []) if isinstance(r, dict)} for n, d in chapters.items()}
    # Phase 3, round 1: a chapter built over several rounds (14) lists the numbers its plan fixes for later rounds; a
    # citation of one of them is no fault, and it prints unlinked until its rule is built
    for n, d in chapters.items():
        held[n] |= {str(x) for x in (d.get("planned_rules") or [])}
    renamed = "08" in chapters and not chapters["08"].get("_legacy_file")
    seen = set()
    for where, raw in texts:
        t = reader_text(raw)
        for ch, k in cited_rules(t):
            rid = f"{ch}.{k}"
            if ch in held and rid not in held[ch] and (where, rid) not in seen:
                seen.add((where, rid))
                tail = (" Chapter 08 renumbered from 08.1 when it became The lockmark (D2-325): point the sentence at the rule it now means."
                        if ch == "08" and renamed else "")
                R.warn(where, f"cites Rule {rid}, which chapter {ch} does not hold.{tail}")
        if renamed:
            for fp in OLD_08_REFS:
                if fp in t:
                    R.warn(where, f"still reads \"{fp}\", a chapter 08 number from before The lockmark (D2-325); "
                                  "check which rule it means now and edit the sentence")


# Apply 1 (FE6-25, December 10, 2026): the build stops when a chapter prints a token version other than the one in
# tokens.json. The record shows the drift twice: Rule 26.8 said the files carried 6.0.0-gate2.9 after gate3.1 shipped
# (D3-337), and chapter 26 printed 6.0.0-gate3.2 in three places beside a table that said gate3.3 (FE6-25).
# What counts as a printed token version: a version with a pre-release tag ("6.0.0-gate3.3"), in any reader string of a
# chapter file, a placed specimen, its manifest words or a shown code set, when it shares its first three numbers with
# tokens.json's version or is a version tokens.json's own change notes name; and the value of any data-token-version
# attribute, whatever its form. Each must be the version tokens.json carries. One kind of older version is honest and
# passes: the release a deprecated token names as the one it was renamed in or leaves with ("Since 6.0.0-gate2.8"),
# read from tokens.json's deprecation records. A plain release number in running words ("before 6.0.0", a made-up
# "6.1.0" in a failure plate) is not read, since nothing tells a stale one from an honest one; a generator that wants a
# plain number held marks its element data-token-version.
TOKEN_VERSION = re.compile(r"(?<![\w.])(\d+\.\d+\.\d+)[-\u2011]([A-Za-z][0-9A-Za-z]*(?:\.[0-9A-Za-z]+)*)")
TOKEN_VERSION_ATTR = re.compile(r"\bdata-token-version=\"([^\"]*)\"")


def token_versions(path=None):
    """(the version tokens.json carries, the older versions its deprecation records name, every version its change notes
    name), or (None, set(), set()) when the file is not there or gives no version."""
    try:
        tree = json.loads(Path(path or TOKENS_JSON).read_text())
    except Exception:
        return None, set(), set()
    ext = (tree.get("$extensions") or {}).get("org.oathandaction") or {}
    cur = ext.get("version")
    if not isinstance(cur, str) or not cur.strip():
        return None, set(), set()
    honest, history = set(), {str(n.get("version")) for n in ext.get("changeNotes") or [] if isinstance(n, dict) and n.get("version")}

    def walk(node):
        if isinstance(node, dict):
            d = node.get("deprecated")
            if isinstance(d, dict):
                honest.update(str(d[k]) for k in ("since", "removedIn") if d.get(k))
            for v in node.values():
                walk(v)
        elif isinstance(node, list):
            for v in node:
                walk(v)
    walk(tree)
    return cur.strip(), honest, history


def stale_token_versions(texts, cur, honest, history):
    """[(where, the version printed)] for each printed token version that is not cur, in the order met, once a place."""
    core = cur.split("-", 1)[0]
    out, seen = [], set()
    for where, raw in texts:
        raw = str(raw)
        if "." not in raw and "data-token-version" not in raw:
            continue
        found = [m.group(1) for m in TOKEN_VERSION_ATTR.finditer(raw)]
        for m in TOKEN_VERSION.finditer(raw.replace("\u2011", "-")):
            v = f"{m.group(1)}-{m.group(2)}"
            if v in honest:
                continue
            if m.group(1) == core or v in history:
                found.append(v)
        for v in found:
            v = v.replace("\u2011", "-").strip()
            if v != cur and (where, v) not in seen:
                seen.add((where, v))
                out.append((where, v))
    return out


def check_token_versions(chapters, pconf, specs, codes, path=None):
    """Raises TokenVersionStop when a chapter prints a token version other than tokens.json's (FE6-25)."""
    cur, honest, history = token_versions(path)
    if not cur:
        return None
    texts = []
    for n, d in sorted(chapters.items()):
        json_strings(d, d.get("_legacy_file") or f"{n}-{CHAPTER[n][1]}.json", texts)
    if pconf:
        json_strings(pconf, "proofs.json", texts)
    for sid in sorted(specs.used):
        p = specs.files.get(sid)
        if p:
            texts.append((f"specimen {sid}", p.read_text()))
        meta = specs.meta(sid)
        for k in ("alt", "caption", "label"):
            if meta.get(k):
                texts.append((f"{specs.origin.get(sid, 'manifest')} {sid}.{k}", str(meta[k])))
    for sid in sorted(codes.used):
        for kind, f in sorted((codes.files.get(sid) or {}).items()):
            texts.append((f"code set {sid}.{kind}", f.read_text()))
    stale = stale_token_versions(texts, cur, honest, history)
    if stale:
        raise TokenVersionStop(f"tokens.json carries version {cur}, and {len(stale)} place(s) print another: "
                               + "; ".join(f"{w} prints {v}" for w, v in stale[:8]) + ("; and more" if len(stale) > 8 else "")
                               + ". Run the generator that wrote each place again, so it reads the version from tokens.json (FE6-25)")
    return cur


class Report:
    def __init__(self):
        self.warnings = []
        self.notes = []

    def warn(self, where, msg):
        self.warnings.append({"where": where, "message": msg})

    def note(self, msg):
        self.notes.append(msg)


R = Report()


# ---------------------------------------------------------------------------------------------------------------
# Tokens
# ---------------------------------------------------------------------------------------------------------------
def kebab(seg):
    return re.sub(r"(?<=[a-z0-9])([A-Z])", r"-\1", seg).lower()


def css_name(token):
    """oa.color.text.secondary.onNewsprint -> --oa-color-text-secondary-on-newsprint (Token Architecture, section 1)."""
    t = token.strip()
    if t.startswith("--"):
        return t
    if t.startswith("var(") and t.endswith(")"):
        return t[4:-1].split(",")[0].strip()
    return "--" + "-".join(kebab(s) for s in t.split("."))


def flatten_dtcg(node, path, out):
    if isinstance(node, dict):
        if "$value" in node:
            out[".".join(path)] = node
            return
        for k, v in node.items():
            if not k.startswith("$"):
                flatten_dtcg(v, path + [k], out)


def resolve(flat, value, depth=0):
    if isinstance(value, str) and value.startswith("{") and value.endswith("}") and depth < 12:
        ref = flat.get(value[1:-1])
        return resolve(flat, ref["$value"], depth + 1) if ref else None
    return value


def css_value(flat, tok):
    v = resolve(flat, tok["$value"])
    t = tok.get("$type")
    if isinstance(v, dict) and "hex" in v:
        return v["hex"]
    if isinstance(v, dict) and "value" in v and "unit" in v:
        return f"{v['value']:g}{v['unit']}"
    if t == "fontFamily" and isinstance(v, list):
        return ", ".join(f'"{x}"' if " " in x else x for x in v)
    if t == "cubicBezier" and isinstance(v, list):
        return "cubic-bezier(" + ", ".join(f"{x:g}" for x in v) + ")"
    if isinstance(v, (int, float)) and not isinstance(v, bool):
        return f"{v:g}"
    if t == "typography" and isinstance(v, dict):
        # shown, not used as CSS (RP-S5): "Inter Tight 800, 56 to 110 px, line height 0.95, tracking −3%".
        # The CSS, clamp() included, is in the chapter's For builders block.
        fam = resolve(flat, v.get("fontFamily"))
        fam = fam[0] if isinstance(fam, list) and fam else fam
        wt = resolve(flat, v.get("fontWeight"))
        ext = (tok.get("$extensions") or {}).get("org.oathandaction", {})

        def px_of(d):
            return d["value"] * (16 if d.get("unit") == "rem" else 1) if isinstance(d, dict) and "value" in d else None
        hi = px_of(resolve(flat, v.get("fontSize")))
        lo = px_of(ext.get("minFontSize")) or hi
        size = (f"{lo:g} to {hi:g} px" if lo is not None and hi is not None and abs(lo - hi) > 1e-6 else f"{hi:g} px") if hi else "?"
        bits = [f"{fam} {wt}", size]
        lh = resolve(flat, v.get("lineHeight"))
        if isinstance(lh, (int, float)):
            bits.append(f"line height {lh:g}")
        tr = ext.get("trackingEm")
        if isinstance(tr, (int, float)) and tr:
            bits.append(f"tracking {'+' if tr > 0 else '\u2212'}{abs(tr) * 100:g}%")
        return ", ".join(bits)
    return None


class Tokens:
    """Token names and display values: tokens.json when it exists, else the Phase 1 schema draft."""

    def __init__(self):
        self.source = None
        self.flat = {}
        self.theme = {}
        src = TOKENS_JSON if TOKENS_JSON.exists() else TOKENS_DRAFT
        if src.exists():
            try:
                tree = json.loads(src.read_text())
                flatten_dtcg(tree, [], self.flat)
                self.theme = ((tree.get("$extensions") or {}).get("org.oathandaction") or {}).get("theme") or {}
                self.source = src
            except Exception as ex:  # a half-written file while the token engineer works
                R.warn("tokens", f"could not read {src.relative_to(ROOT)}: {ex}")
        self.by_css = {css_name(k): k for k in self.flat}
        self.css_text = TOKENS_CSS.read_text() if TOKENS_CSS.exists() else None
        self.css_names = set(re.findall(r"(--oa-[a-z0-9-]+)\s*:", self.css_text)) if self.css_text else set()
        self.tcss = TokenCSS(self.css_text)
        # tokens.css as a download from the page (RP-M3), with a dated, descriptive file name
        self.download_name = "20261106_Oath-And-Action-Tokens.css"
        self.download_uri = ("data:text/css;charset=utf-8;base64," + base64.b64encode(self.css_text.encode()).decode()) if self.css_text else ""
        # Round 3 (DR-192, D2-964): the published page saves through the host, whose save call refuses a .css name and
        # takes a .zip. The build packs tokens.css alone in a zip, byte for byte, dated as the file name is, so the same
        # tokens give the same bytes on every build; the shell's script hands those bytes to the host on a click.
        self.zip_name = "20261106_Oath-And-Action-Tokens.zip"
        self.zip_b64 = base64.b64encode(self.zip_bytes()).decode() if self.css_text else ""
        # F-10 (stage C): each download's words name the file, its type and its size, measured here
        self.css_words = f"{DL_CSS_WORDS}, CSS, {kb_words(len(self.css_text.encode()))}" if self.css_text else DL_CSS_WORDS
        self.zip_words = f"{DL_ZIP_WORDS}, ZIP, {kb_words(len(self.zip_bytes()))}" if self.css_text else DL_ZIP_WORDS

    def zip_bytes(self, name="tokens.css", data=None):
        buf = io.BytesIO()
        with zipfile.ZipFile(buf, "w", zipfile.ZIP_DEFLATED) as z:
            info = zipfile.ZipInfo(name, date_time=(2026, 11, 6, 0, 0, 0))
            info.compress_type = zipfile.ZIP_DEFLATED
            info.external_attr = 0o644 << 16
            info.create_system = 3
            z.writestr(info, data if data is not None else self.css_text.encode(), compresslevel=9)
        return buf.getvalue()

    def json_link(self):
        """Round 1 (DR-214): the page's one copy of tokens.json, a link Rule 26.8 places, with the zip the shell hands a
        host that refuses a .json name (D2-964), and words that name the file, its type and its size (F-10)."""
        if not TOKENS_JSON.exists():
            return ""
        data = TOKENS_JSON.read_bytes()
        z = self.zip_bytes("tokens.json", data)
        words = f"{DL_JSON_WORDS}, JSON, {kb_words(len(data))}"
        return (f'<a class="btn" id="tokens-json-download" data-oa-file href="data:application/json;charset=utf-8;base64,{base64.b64encode(data).decode()}" '
                f'download="{JSON_DOWNLOAD_NAME}" data-oa-zip="{base64.b64encode(z).decode()}" data-oa-zip-name="{JSON_ZIP_NAME}" '
                f'data-oa-file-words="{words}" data-oa-zip-words="{DL_JSON_ZIP_WORDS}, ZIP, {kb_words(len(z))}">{words}</a>')

    @property
    def final(self):
        return self.css_text is not None

    def known(self, token):
        n = css_name(token)
        return n in self.by_css or n in self.css_names

    def value(self, token):
        k = self.by_css.get(css_name(token))
        return css_value(self.flat, self.flat[k]) if k else None

    def theme_values(self, token):
        """A short name, such as --oa-color-surface, has no value of its own: the light and the dark theme each point it
        at one surface's token (DR-204). Returns [(theme, value or None, the surface token's CSS name)], or None for any
        other name (the chapter 18 makers' item 4, round 2)."""
        n = css_name(token)
        if n in self.by_css or not self.theme:
            return None
        out = []
        for which in ("light", "dark"):
            surf = (self.theme.get(which) or {}).get("surface")
            if not surf:
                return None
            full = f"--oa-color-surface-{surf}" if n == self.theme.get("shortSurface") else f"{n}-on-{surf}"
            out.append((which.capitalize(), self.value(full) if full in self.by_css else None, full))
        return out if any(v for _, v, _ in out) else None

    def shown(self, token):
        """The value a reader sees beside a token's name: its own, or each theme's for a short name."""
        v = self.value(token)
        if v is not None:
            return v
        tv = self.theme_values(token)
        return "; ".join(f"{w} theme {v or 'unset'}" for w, v, _ in tv) if tv else None

    def stylesheet(self):
        if self.css_text is not None:
            return f"/* work/build/tokens/tokens.css, inlined by guide_build.py */\n{self.css_text}"
        lines = []
        for k, tok in self.flat.items():
            v = css_value(self.flat, tok)
            if v is not None:
                lines.append(f"  {css_name(k)}: {v};")
        R.note("tokens.css not found: the page carries a provisional token block generated from the Phase 1 schema draft")
        return ("/* PROVISIONAL. work/build/tokens/tokens.css does not exist yet, so guide_build.py generated these custom properties\n"
                "   from work/build/tokens/20261021_Token-Schema-Draft.json. They are replaced by tokens.css when it lands. */\n:root {\n"
                + "\n".join(lines) + "\n}\n")


# ---------------------------------------------------------------------------------------------------------------
# Inline text: plain strings with a small allowed set of inline tags. Everything else is escaped.
# ---------------------------------------------------------------------------------------------------------------
ALLOWED_INLINE = re.compile(
    r"&lt;(/?)(em|strong|code|abbr|q|cite|br|sup|sub|span|a)((?:\s+(?:href|title|class|lang)=&quot;[^&]*?&quot;)*)\s*/?&gt;")
CODE_SPAN = re.compile(r"&lt;code&gt;(.*?)&lt;/code&gt;", re.S)


def inline(text, ctx=None):
    """Escape a JSON string, keep <em> <strong> <code> <abbr> <q> <cite> <sup> <sub> <br> <span class> <a href>,
    and link each "Rule NN.n" and "chapter NN" mention that the page holds.

    Entities are decoded once before escaping (RP-M4), so "&amp;" and "&" both print as "&", and "&amp;minus;" prints
    as "&minus;". Inside <code>, everything prints as written, tags included, and nothing is linked."""
    if text is None:
        return ""
    s = e(html.unescape(str(text)), quote=True)
    codes = []

    def stash(m):
        codes.append(m.group(1))
        return f"\x00{len(codes) - 1}\x00"

    s = CODE_SPAN.sub(stash, s)

    def keep(m):
        close, tag, attrs = m.group(1), m.group(2), m.group(3) or ""
        attrs = attrs.replace("&quot;", '"')
        if tag == "a" and not close:
            href = re.search(r'href="([^"]*)"', attrs)
            if not href or not (href.group(1).startswith("#") or href.group(1).startswith("https://")):
                return m.group(0)
            if href.group(1).startswith("https://"):
                return f'<a href="{href.group(1)}" rel="noopener">'
            return f'<a class="xref" href="{href.group(1)}">'
        if tag == "span" and not close:
            cls = re.search(r'class="([^"]*)"', attrs)
            return f'<span class="{cls.group(1)}">' if cls else "<span>"
        if tag == "abbr" and not close:
            t = re.search(r'title="([^"]*)"', attrs)
            return f'<abbr title="{t.group(1)}">' if t else "<abbr>"
        if tag == "br":
            return "<br>"
        return f"<{close}{tag}>"

    s = ALLOWED_INLINE.sub(keep, s)
    if ctx is not None:
        s = autolink(s, ctx)
    return re.sub("\x00(\\d+)\x00", lambda m: f"<code>{codes[int(m.group(1))]}</code>", s)


def plain(text):
    """A plain string for an attribute or a text node: entities decoded once, then escaped once."""
    return e(html.unescape(str(text or "")), quote=True)


def break_code(name, sep="-"):
    """A token name or path that may break only between its segments, never mid-segment (C-S5)."""
    parts = e(str(name)).split(sep)
    return (sep + "<wbr>").join(parts) if len(parts) > 1 else parts[0]


def autolink(s, ctx):
    """Link "Rule 05.2" to #rule-05-2 and "chapter 06" to #type, outside existing links and tags."""
    parts = re.split(r"(<a\b.*?</a>|<[^>]+>)", s, flags=re.S)
    out = []
    for p in parts:
        if p.startswith("<"):
            out.append(p)
            continue

        def rule_link(m):
            rid = f"rule-{m.group(1)}-{m.group(2)}"
            if rid in ctx["rule_anchors"] and rid != ctx.get("self_rule"):
                return f'<a class="xref" href="#{rid}">{m.group(0)}</a>'
            return m.group(0)

        p = re.sub(r"Rule (\d{2})\.(\d{1,3})\b", rule_link, p)

        def ch_link(m):
            num = m.group(2)
            if num in ctx["present"] and num != ctx.get("self_chapter"):
                return f'<a class="xref" href="#{CHAPTER[num][1]}">{m.group(0)}</a>'
            return m.group(0)

        p = re.sub(r"\b([Cc]hapter) (\d{2})\b", ch_link, p)
        out.append(p)
    return "".join(out)


def paras(items, ctx, cls=None):
    if isinstance(items, str):
        items = [items]
    c = f' class="{cls}"' if cls else ""
    return "".join(f"<p{c}>{inline(t, ctx)}</p>" for t in (items or []) if str(t).strip())


# ---------------------------------------------------------------------------------------------------------------
# SVG and assets
# ---------------------------------------------------------------------------------------------------------------
def svg_inline(path, label=None, cls=None, width=None, height=None, style=None):
    """An identity master as inline SVG. With a label it is an image with that name; without, it is hidden from
    assistive technology. Width and height default to the viewBox, so a pixel-grid master draws at its true size."""
    s = path.read_text()
    s = re.sub(r"<\?xml.*?\?>", "", s)
    s = re.sub(r"<title>.*?</title>", "", s, flags=re.S)
    vb = re.search(r'viewBox="([^"]+)"', s)
    vbw, vbh = (float(x) for x in vb.group(1).split()[2:4]) if vb else (None, None)
    attrs = []
    if label:
        attrs += ['role="img"', f'aria-label="{e(label)}"']
    else:
        attrs += ['aria-hidden="true"']
    attrs.append('focusable="false"')
    if cls:
        attrs.append(f'class="{cls}"')
    if width or height or vbw:
        w = width if width else (round(vbw * (height / vbh), 2) if height else vbw)
        h = height if height else round(vbh * (w / vbw), 2)
        attrs.append(f'width="{w:g}" height="{h:g}"')
    if style:
        attrs.append(f'style="{style}"')
    s = re.sub(r"<svg\b", "<svg " + " ".join(attrs), s, count=1)
    return s.strip()


MIME = {".svg": "image/svg+xml", ".png": "image/png", ".jpg": "image/jpeg", ".jpeg": "image/jpeg", ".webp": "image/webp",
        ".gif": "image/gif", ".pdf": "application/pdf"}


def data_uri(path):
    mime = MIME.get(path.suffix.lower(), "application/octet-stream")
    return f"data:{mime};base64," + base64.b64encode(path.read_bytes()).decode()


# ---------------------------------------------------------------------------------------------------------------
# Specimens
# ---------------------------------------------------------------------------------------------------------------
class Specimens:
    def __init__(self, spec_dir):
        self.dir = spec_dir
        self.manifest = {}
        self.origin = {}
        self.used = {}
        if spec_dir.exists():
            for mf in sorted(spec_dir.glob("manifest-*.json")):
                try:
                    data = json.loads(mf.read_text())
                except Exception as ex:
                    R.warn(mf.name, f"manifest does not parse: {ex}")
                    continue
                for sid, meta in data.items():
                    if sid in self.manifest:
                        R.warn(mf.name, f"specimen {sid} is also listed in {self.origin[sid]}")
                    self.manifest[sid] = meta if isinstance(meta, dict) else {}
                    self.origin[sid] = mf.name
        self.files = {p.stem: p for p in spec_dir.glob("*.html")} if spec_dir.exists() else {}

    def meta(self, sid):
        return self.manifest.get(sid, {})

    def fragment(self, sid, where):
        """The processed fragment, or None when the file is missing."""
        if sid in self.used:
            R.warn(where, f"specimen {sid} is used again (first in {self.used[sid]}); each specimen appears once")
        else:
            self.used[sid] = where
        p = self.files.get(sid)
        if not p:
            # Round 1 (chapter 17's maker, item 2): a specimen another maker still owes carries "pending_for" in its
            # manifest entry; the shell's pending plate stands in, with a note naming who owes it and no warning.
            owed = str((self.manifest.get(sid) or {}).get("pending_for") or "").strip()
            if owed:
                R.note(f"{sid} is pending: {owed} owes it")
                return None
            R.warn(where, f"specimen file work/build/guide/specimens/{sid}.html is missing")
            return None
        if sid not in self.manifest:
            R.warn(where, f"specimen {sid} has no manifest entry (manifest-<maker>.json), so it has no alt text or width")
        elif not str(self.manifest[sid].get("alt", "")).strip():
            R.warn(where, f"specimen {sid} has no alt in its manifest")
        return process_fragment(p.read_text(), sid, where, literal_ok="literal" in as_list(self.manifest.get(sid, {}).get("check_exempt")))


ID_REF_ATTRS = ("aria-labelledby", "aria-describedby", "aria-controls", "aria-owns", "aria-flowto", "aria-details",
                "aria-errormessage", "aria-activedescendant", "for", "headers", "list", "form",
                # round 1: the theme switch names the element it sets (c-18-theme-switch, D2-1203's contract)
                "data-oa-theme-for")


def process_fragment(src, sid, where, literal_ok=False):
    s = src
    if re.search(r"<body\b", s, re.I):
        R.warn(where, f"{sid}: the file is a whole document; the shell took the inside of its <body>")
        m = re.search(r"<body\b[^>]*>(.*)</body>", s, re.S | re.I)
        heads = re.findall(r"<style\b.*?</style>", re.search(r"<head\b.*?</head>", s, re.S | re.I).group(0), re.S | re.I) if re.search(r"<head\b", s, re.I) else []
        s = "".join(heads) + (m.group(1) if m else "")
    s = re.sub(r"<!doctype[^>]*>", "", s, flags=re.I)
    # Chat 11 (contract C4): a placeholder <div data-oa-app="A05"> becomes the frames the application kit drew; only the hook
    # writes a page frame, so a specimen that carries one in its own file is a fault
    if app_plates.raw_frames(s):
        R.warn(where, f"{sid}: carries the application kit's page frame markup (data-oa-page-frame) in its own file; ask for the "
                      "application with <div data-oa-app=\"A..\"></div> and the build places the kit's frames (contract C4)")
    s = app_plates.expand(s, sid, lambda m: R.warn(where, m))
    # Chat 15b (RS-1): an end tag with no element open to close moves the markup after it out of its box when the browser
    # parses the page (page 9's eight rail notes printed loose under the report reader); the strict build fails on one
    stray = stray_end_tags(s)
    if stray:
        R.warn(where, f"{sid}: {len(stray)} end tag(s) with no element open to close, first </{stray[0]}> (RS-1): the words after it "
                      "leave their box when the page is parsed")
    # heading rule: no h1 to h6 inside a specimen (map section 5); the one plate in HEADING_PLATES holds its own level only.
    # Chat 11 (contract C4): a page's own headings inside the kit's page frames, inert and hidden, are allowed
    allowed = HEADING_PLATES.get(sid, {}).get("fragment")
    allowed = set(allowed) if isinstance(allowed, (list, tuple)) else {allowed}
    hs = [h for h in re.findall(r"<h([1-6])\b", app_plates.outside_frames(s), re.I) if int(h) not in allowed]
    if hs:
        R.warn(where, f"{sid}: {len(hs)} heading element(s) inside the specimen; use styled text (heading rule)"
                      + (f"; this plate holds h{'/h'.join(str(a) for a in sorted(x for x in allowed if x))} headings only (board 3, reply 8)" if any(allowed) else ""))
    if "—" in re.sub(r"<[^>]+>", "", s) and "data-allow-emdash" not in s:
        R.warn(where, f"{sid}: an em dash in the text (DR-79); only W21's labeled specimen may show one, with data-allow-emdash")
    # colors only through var(--oa-...): look for literal colors outside var() fallbacks
    bare = re.sub(r"var\((?:[^()]|\([^()]*\))*\)", "", s)
    if sid in LITERAL_HALF:
        # DR-255: DR-64's one exception, the named half of an avoid pair alone (LITERAL_HALF)
        pair = re.findall(r"<svg\b.*?</svg>", bare, re.S)
        if len(pair) == 2:
            bare = bare.replace(pair[LITERAL_HALF[sid]], "", 1)
    bare = re.sub(r'\sd="[^"]*"', "", bare)          # path data
    bare = re.sub(r"data:[^\"')\s]+", "", bare)       # data URIs
    lits = re.findall(r"(?<![\w&])#(?:[0-9a-fA-F]{8}|[0-9a-fA-F]{6}|[0-9a-fA-F]{3})\b(?![\w-])|\brgba?\(|\bhsla?\(", bare)
    lits = [x for x in lits if not re.fullmatch(r"#\d{1,2}", x)]
    if lits and not literal_ok:
        R.warn(where, f"{sid}: {len(lits)} literal color value(s) ({', '.join(sorted(set(lits))[:4])}); use var(--oa-...) from tokens.css")
    # Call 14 (the fix pass after rounds 4 and 5, PR-S2): every plate style's braces balance, since one stray closing brace
    # ends the plate's @scope early and sends the rules after it to the whole page (D3-1893); and no plate script selects
    # through the whole document, since a class of the same name in another plate would be taken for its own (PR-S1)
    for i, css in enumerate(re.findall(r"<style\b[^>]*>(.*?)</style>", s, re.S | re.I)):
        why = brace_fault(css)
        if why:
            R.warn(where, f"{sid}: style block {i + 1}'s braces do not balance ({why}); the rules after a stray brace would reach "
                          "the whole page (PR-S2)")
    for name in page_selects(s):
        R.warn(where, f"{sid}: a plate script selects across the page (document.{name}); find the plate first with "
                      "document.currentScript.closest('[data-specimen]') and select inside it (PR-S1)")
    # Chat 10 (P4-5, contract C1): a photograph is asked for by name, <img data-oa-photo="..."> with no src, and drawn from
    # the page's one copy; one placed by its path would be carried again inside this plate
    for f in guide_photos.placed_by_path(s):
        R.warn(where, f"{sid}: places the photograph {Path(f).name} by its path; ask for it by name with <img data-oa-photo=\"...\">, "
                      "so the page carries it once (P4-5, contract C1)")
    s, _ = guide_photos.expand(s, where, lambda w, m: R.warn(w, f"{sid}: {m}"))
    s = inline_assets(s, sid, where)
    s = prefix_ids(s, sid)
    s = scope_styles(s, sid)
    return s.strip()


def brace_fault(css):
    """Call 14 (PR-S2): why a block of CSS does not balance its braces, or None. Comments, strings and unquoted url()
    values are set aside first, so a brace inside them is not counted."""
    s = re.sub(r"/\*.*?\*/", " ", css, flags=re.S)
    if "/*" in s:
        return "a comment that never closes"
    s = re.sub(r'"(?:[^"\\\n]|\\.)*"|\'(?:[^\'\\\n]|\\.)*\'', '""', s)
    s = re.sub(r"url\(\s*[^\s\"')][^)]*\)", "url()", s)
    depth = 0
    for i, ch in enumerate(s):
        if ch == "{":
            depth += 1
        elif ch == "}":
            depth -= 1
            if depth < 0:
                near = re.sub(r"\s+", " ", s[max(0, i - 40):i]).strip()
                return f"a closing brace with no block open, after \u201c{near}\u201d"
    if depth:
        return f"{depth} block{'s' if depth > 1 else ''} left open at the end"
    return None


PAGE_SELECT = re.compile(r"\bdocument\s*\.\s*(querySelectorAll|querySelector|getElementById|getElementsByClassName|getElementsByTagName"
                         r"|getElementsByName)\s*\(")
SCRIPT_TYPES = ("", "text/javascript", "application/javascript", "module")


def page_selects(s):
    """Call 14 (PR-S1, PR-S2): the document-wide selections a fragment's scripts make (a data island, such as a chart's
    text/plain table or a JSON block, is no script and is skipped)."""
    out = []
    for m in re.finditer(r"<script\b([^>]*)>(.*?)</script>", s, re.S | re.I):
        ty = re.search(r'\stype\s*=\s*["\']?([^"\'\s>]*)', m.group(1))
        if ty and ty.group(1).strip().lower() not in SCRIPT_TYPES:
            continue
        code = re.sub(r"/\*.*?\*/", " ", m.group(2), flags=re.S)
        code = re.sub(r"(?m)^\s*//.*$", "", code)
        out += PAGE_SELECT.findall(code)
    return out


def inline_assets(s, sid, where):
    """Repository paths in src and href become data URIs; <img data-inline src="...svg"> becomes inline SVG."""
    # DR-115, D2-328: today's width carries Edition 06; the condensed drawing leaves every page and its files stay only
    # as a record, so a placed specimen that draws from a condensed master is a warning.
    cond = sorted(set(re.findall(r'(?:work|source|deliverables)/[^"\'\s)]*condensed[^"\'\s)]*', s, re.I)))
    if cond:
        R.warn(where, f"{sid}: draws the condensed wordmark ({', '.join(Path(c).name for c in cond[:3])}); "
                      "it left every page when today's width was kept (DR-115)")

    def img_inline(m):
        tag = m.group(0)
        src = re.search(r'\ssrc="([^"]+)"', tag)
        if not src or not src.group(1).endswith(".svg"):
            return tag
        p = (ROOT / src.group(1)).resolve()
        if not p.exists() or ROOT not in p.parents:
            R.warn(where, f"{sid}: asset {src.group(1)} not found")
            return tag
        alt = re.search(r'\salt="([^"]*)"', tag)
        cls = re.search(r'\sclass="([^"]*)"', tag)
        sty = re.search(r'\sstyle="([^"]*)"', tag)
        w = re.search(r'\swidth="([\d.]+)"', tag)
        h = re.search(r'\sheight="([\d.]+)"', tag)
        # the attribute is HTML source, so decode it once before svg_inline escapes it (AX-M2)
        svg = svg_inline(p, label=html.unescape(alt.group(1)) if alt and alt.group(1) else None, cls=cls.group(1) if cls else None,
                         width=float(w.group(1)) if w else None, height=float(h.group(1)) if h else None,
                         style=sty.group(1) if sty else None)
        dr = re.search(r'\sdata-red="([^"]*)"', tag)
        if dr:
            svg = svg.replace("<svg ", f'<svg data-red="{dr.group(1)}" ', 1)
        return svg

    s = re.sub(r"<img\b[^>]*\sdata-inline\b[^>]*>", img_inline, s)

    # Stage B: <img data-oa-sheet="600" src="work/...png"> is a contact sheet shown 600 px wide, embedded as an image
    def sheet(m):
        tag = m.group(0)
        w = re.search(r'\sdata-oa-sheet="([\d.]+)"', tag)
        src = re.search(r'\ssrc="((?:work|source|deliverables)/[^"]+\.png)"', tag)
        if not (w and src):
            R.warn(where, f"{sid}: a contact sheet needs data-oa-sheet with its shown width in px and a repository PNG in src")
            return tag
        p = (ROOT / src.group(1)).resolve()
        if not p.exists() or ROOT not in p.parents:
            R.warn(where, f"{sid}: asset {src.group(1)} not found")
            return tag
        return tag.replace(src.group(0), f' src="{sheet_uri(p, float(w.group(1)), where, sid)}"')

    s = re.sub(r'<img\b[^>]*\sdata-oa-sheet="[^"]*"[^>]*>', sheet, s)

    def to_uri(m):
        attr, path = m.group(1), m.group(2)
        frag = ""
        if "#" in path:
            path, frag = path.split("#", 1)
            frag = "#" + frag
        p = (ROOT / path).resolve()
        if not p.exists() or ROOT not in p.parents:
            R.warn(where, f"{sid}: asset {path} not found")
            return m.group(0)
        return f'{attr}="{data_uri(p)}{frag}"'

    return re.sub(r'\b(src|href|xlink:href)="((?:work|source|deliverables)/[^"]+)"', to_uri, s)


def prefix_ids(s, sid):
    """Give every id in the fragment the prefix '<specimen id>--' and rewrite the references to it, so ids stay unique
    across the page however many specimens repeat a name."""
    ids = set(re.findall(r'\sid="([^"]+)"', s))
    if not ids:
        return s
    pre = sid + "--"
    s = re.sub(r'(\sid=")([^"]+)(")', lambda m: m.group(1) + pre + m.group(2) + m.group(3), s)

    def refs(m):
        vals = " ".join(pre + v if v in ids else v for v in m.group(2).split())
        return f'{m.group(1)}="{vals}"'

    # an attribute's whole name: "for" never matches the end of data-oa-theme-for, which is named for itself
    s = re.sub(r'(?<![\w:-])(' + "|".join(re.escape(a) for a in ID_REF_ATTRS) + r')="([^"]*)"', refs, s)
    s = re.sub(r'\b((?:xlink:)?href)="#([^"]+)"', lambda m: f'{m.group(1)}="#{pre + m.group(2) if m.group(2) in ids else m.group(2)}"', s)
    s = re.sub(r"url\(\s*(['\"]?)#([^)'\"]+)\1\s*\)", lambda m: f"url(#{pre + m.group(2) if m.group(2) in ids else m.group(2)})", s)

    def css_ids(block):
        return re.sub(r"#([A-Za-z_][\w-]*)", lambda m: "#" + pre + m.group(1) if m.group(1) in ids else m.group(0), block)

    s = re.sub(r"(<style\b[^>]*>)(.*?)(</style>)", lambda m: m.group(1) + css_ids(m.group(2)) + m.group(3), s, flags=re.S)
    s = re.sub(r"""(getElementById\(\s*['"])([^'"]+)(['"])""", lambda m: m.group(1) + (pre + m.group(2) if m.group(2) in ids else m.group(2)) + m.group(3), s)
    return s


def scope_styles(s, sid):
    """A specimen's <style> applies inside its own frame only (CSS @scope)."""
    return re.sub(r"(<style\b[^>]*>)(.*?)(</style>)",
                  lambda m: f'{m.group(1)}@scope ([data-specimen="{sid}"]) {{\n{m.group(2)}\n}}{m.group(3)}', s, flags=re.S)


# Apply 1 (FE13-03): the correct label's check is a shape the guide owns. The builder writes its span empty, and the shell
# draws the utility icon Selected check in it as a mask (guide-shell.css, --check-16). The embedded Inter files hold no
# U+2713, so each reader's device drew its own. The cross and the arrow stay characters: both are in our Inter files.
PLATE_LABEL = {"correct": ("Correct application", ""), "failure": ("Failure case", "×"),
               "corrective": ("Corrective example", "→"), "extra": (None, None), "proof": (None, None), "opener": (None, None),
               # Phase 3, round 1 (R-B12): chapter 14's sketches. An avoid entry's sketch draws the misleading form, so its
               # plate names the form as one to avoid and carries the do-not-publish bar; a reference sketch reads as a sketch
               "avoid": ("Form to avoid", "×"), "sketch": ("Sketch", None)}
# D2-965, D2-1134 (stage C): a chapter from 09 on may open with one figure under its intro, named by "opener". It fits
# the column at true size: a flowing specimen fits at every width, and a fixed one may be at most 328 px wide, the
# column of a 360 px screen. Gate 2's fix pass (call 3, CD-S1): every chapter may open with one, 01 to 08 included, and
# an opener's fragment, as the page places it, stays under 16 KB (OPENER_MAX_BYTES); a drawing the sprite holds is
# drawn by <use href="#oa-sym-...">, so the page carries it once.
WIDE_SWITCH_PX = 680   # D3-480: guide-shell.css's @container oa-frame (min-width: 680px)
FIT_LEGEND = "Size of this specimen"
# Apply 1 (FE6-13, contract C1): a long correct plate's manifest entry names its failure plate ("skip_to": "<specimen id>"),
# and the plate's head carries a link to it. The words are the shell's, the same on every plate.
SKIP_FAILURE_WORDS = "Skip to the failure case"
# Apply 1 (FE10-21, the accessibility lead's ruling R2, contract C3): a stage that holds more than 20 Tab stops as built
# takes a link, last in its plate's head and shown on focus, that lands on the plate's caption. "skip_link": true in a
# manifest entry asks for it where a specimen's own script makes its controls; false keeps it off.
SKIP_SPEC_WORDS = "Skip this specimen"
SKIP_SPEC_OVER = 20
PLATE_KINDS = {}    # specimen id -> the kind of plate that placed it, for the skip_to check
SKIP_TO = []        # (where, specimen id, the id its skip_to names)
SKIP_SPEC = []      # {"specimen", "stops", "folded", "asked"} for each plate that takes "Skip this specimen"


class _TabStops(html.parser.HTMLParser):
    """The Tab stops a fragment holds as built (FE10-21, ruling R2): links with an href, buttons, selects, text areas,
    fields other than hidden ones, summaries, audio and video with controls, and anything with a tabindex of 0 or more or
    contenteditable. The radios of one name count once. Nothing disabled, hidden or inert counts, nor anything inside
    such a part, nor anything with a negative tabindex. A control inside a closed disclosure is no Tab stop as built; it
    is counted apart (folded), since a reader who opens the disclosure meets it."""
    VOID = {"area", "base", "br", "col", "embed", "hr", "img", "input", "link", "meta", "source", "track", "wbr", "path", "rect",
            "circle", "line", "polyline", "polygon", "ellipse", "use", "stop"}

    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.stack, self.stops, self.folded, self.radios = [], 0, 0, set()

    def _open(self, tag, a, void):
        off = any(x[1] for x in self.stack) or "hidden" in a or "inert" in a
        shut = any(x[2] for x in self.stack)
        if not off and tag not in ("style", "script", "template"):
            ti = a.get("tabindex")
            try:
                ti = None if ti is None else int(ti)
            except ValueError:
                ti = None
            stop = False
            if ti is not None and ti < 0:
                stop = False
            elif "disabled" in a:
                stop = False
            elif tag == "a" and "href" in a:
                stop = True
            elif tag in ("button", "select", "textarea", "summary"):
                stop = True
            elif tag == "input" and (a.get("type") or "text").lower() != "hidden":
                stop = True
                if (a.get("type") or "").lower() == "radio" and a.get("name"):
                    key = (a["name"], shut)
                    stop = key not in self.radios
                    self.radios.add(key)
            elif tag in ("audio", "video") and "controls" in a:
                stop = True
            elif (ti is not None and ti >= 0) or ("contenteditable" in a and a.get("contenteditable") != "false"):
                stop = True
            if stop:
                if shut and tag != "summary":
                    self.folded += 1
                elif shut and sum(1 for x in self.stack if x[2]) > 1:
                    self.folded += 1    # the summary of a disclosure inside a closed one
                else:
                    self.stops += 1
        if not void and tag not in self.VOID:
            self.stack.append((tag, "hidden" in a or "inert" in a or tag in ("style", "script", "template"), tag == "details" and "open" not in a))

    def handle_starttag(self, tag, attrs):
        self._open(tag, dict(attrs), False)

    def handle_startendtag(self, tag, attrs):
        self._open(tag, dict(attrs), True)

    def handle_endtag(self, tag):
        for i in range(len(self.stack) - 1, -1, -1):
            if self.stack[i][0] == tag:
                del self.stack[i:]
                break


def tab_stops(fragment):
    """(the Tab stops as built, the controls inside closed disclosures) of a fragment."""
    if not fragment:
        return 0, 0
    c = _TabStops()
    c.feed(fragment)
    c.close()
    return c.stops, c.folded
OPENER_FROM = "01"
OPENER_MAX_PX = 328
OPENER_MAX_BYTES = 16 * 1024
# Round 1: "literal" lets a labeled failure plate draw a color no token holds, such as a rejected or a typed value
# Apply 3b, stage 3 (B26): "after-r" marks a failure plate whose subject is letters that touch (Rule 06.4's, an H3 at an
# early draft's tracking), so the guide check's afterR test asks it for no span
EXEMPT_KINDS = ("contrast", "size", "red", "locked", "scale", "literal", "after-r")
# DR-255 (board 2, November 13, 2026) records DR-64's one exception. DR-64 keeps red and blue off every election graphic;
# the one exception is sketch 14.124's misleading half, which draws a plain news red and blue that are none of the
# guide's inks, at sketch size, under its do-not-publish bar, so the form the entry warns against shows as it misleads.
# That half alone may draw literal colors: the drawing at this index of the named specimen's avoid pair (0, the first
# <svg>, the half the avoid plate sets under its bar). Its better half and every other specimen keep the literal color
# check, and nothing else in the check changes. The guide check needs no exemption: neither ink is a guide ink.
LITERAL_HALF = {"s-14-124-sketch": 0}
# Board 3, reply 8 (RP-14, A3): the one plate that holds headings. Chapter 14's "Choose a chart" sits at the head of its
# chapter with no frame (DD-G6), so its label prints as an h3 under the chapter's h2 and its fragment's question lines are
# h4s; every other plate's fragment holds no heading (map section 5), and guide_check.js holds the same one plate.
class _EndTagCheck(html.parser.HTMLParser):
    """Chat 15b (RS-1): counts end tags that close no open element, the fault that sends a plate's words out of its box."""
    VOID = {"area", "base", "br", "col", "embed", "hr", "img", "input", "link", "meta", "source", "track", "wbr", "path", "rect",
            "circle", "line", "polyline", "polygon", "ellipse", "use", "stop"}

    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.stack, self.stray = [], []

    def handle_starttag(self, tag, attrs):
        if tag not in self.VOID:
            self.stack.append(tag)

    def handle_startendtag(self, tag, attrs):
        pass

    def handle_endtag(self, tag):
        if tag in self.VOID:
            return
        if tag in self.stack:
            while self.stack and self.stack.pop() != tag:
                pass
        else:
            self.stray.append(tag)


def stray_end_tags(fragment):
    if not fragment:
        return []
    c = _EndTagCheck()
    c.feed(fragment)
    c.close()
    return c.stray


HEADING_PLATES = {"s-14-selection-guide": {"label": 3, "fragment": 4},
                  # Chat 15b (AX-2, D4-1184): the report reader's words, the text of Research brief 01's twenty pages, carry
                  # their own outline: the block's head at h3, each page's head at h4, its subheads at h5; the plate's label
                  # stays a paragraph
                  "s-24-opener": {"label": None, "fragment": [3, 4, 5]}}
# Call 11, as the main session ruled it (18:27): the words a stage's fragment holds and the words its alt carries, by the
# test that counted the 321 (the engineer's reach11.py): a run of letters and digits, case folded; text inside style, script
# or defs, or under an element marked aria-hidden="true" or hidden, is left out; an inner aria-label's words are counted.
# guide_check.js applies the same test in the browser (specimenPicture).
PICTURE_WORD = re.compile(r"[a-z0-9]+(?:[.,'\u2019][a-z0-9]+)*")
PICTURES = {"hidden": [], "open": []}


def alt_words(text):
    return set(PICTURE_WORD.findall(str(text or "").lower().replace("\u2011", "-").replace("\u00a0", " ")))


def picture_words(fragment):
    from html.parser import HTMLParser
    VOID = {"area", "base", "br", "col", "embed", "hr", "img", "input", "link", "meta", "param", "source", "track", "wbr"}

    class W(HTMLParser):
        def __init__(self):
            super().__init__(convert_charrefs=True)
            self.stack, self.words = [], set()

        def off(self):
            return any(s for _, s in self.stack)

        def handle_starttag(self, tag, attrs):
            a = dict(attrs)
            shut = tag in ("style", "script", "defs") or a.get("aria-hidden") == "true" or "hidden" in a
            if a.get("aria-label") and not shut and not self.off():
                self.words |= alt_words(a["aria-label"])
            if tag not in VOID:
                self.stack.append((tag, shut))

        def handle_startendtag(self, tag, attrs):
            a = dict(attrs)
            if a.get("aria-label") and a.get("aria-hidden") != "true" and "hidden" not in a and not self.off():
                self.words |= alt_words(a["aria-label"])

        def handle_endtag(self, tag):
            for i in range(len(self.stack) - 1, -1, -1):
                if self.stack[i][0] == tag:
                    del self.stack[i:]
                    break

        def handle_data(self, data):
            if not self.off():
                self.words |= alt_words(data)

    w = W()
    w.feed(fragment)
    w.close()
    return w.words


# Call 11 (fix pass after rounds 4 and 5): what an image stage's hidden picture may not hold, since aria-hidden would take it
# from a screen reader while a keyboard still reaches it
PICTURE_CONTROL = re.compile(r'<a\b[^>]*\shref=|<(?:button|select|textarea|summary|details|iframe)\b|<input\b(?![^>]*\stype="hidden")'
                             r'|\stabindex="(?!-)|\scontenteditable(?:=|\s|>)|<(?:video|audio)\b[^>]*\scontrols\b', re.I)
SCALE_WORDS = {0.5: "Half size", 0.25: "One quarter size", 0.2: "One fifth size", 0.125: "One eighth size", 0.1: "One tenth size",
               2: "Twice true size"}


def num(n):
    """1440 -> '1,440'; 0.5 -> '0.5'."""
    return f"{n:,g}" if isinstance(n, (int, float)) and not isinstance(n, bool) else str(n)


def scale_words(sc):
    for k, v in SCALE_WORDS.items():
        if abs(sc - k) < 1e-6:
            return v
    if abs(sc - 1 / 3) < 0.002:
        return "One third size"
    return f"{sc * 100:.0f} percent of true size"


def first_words(text, n=8):
    w = re.sub(r"\s+", " ", str(text or "")).strip().split(" ")
    return " ".join(w[:n]).rstrip(",.;:") + ("…" if len(w) > n else "")


def frame_words(text, n=6, least=3, most=8):
    """The name of a plate that has no label, from its description (Apply 1, fix turn; the accessibility lead's check
    7.6). A group says its name aloud on entry, and the first six words cut "The five steps that choose a token" before
    its last word. Where the description's first clause, up to its first comma, colon, semicolon or full stop, has three
    to eight words, the clause is the name, whole. A longer first clause still gives its first six words and an
    ellipsis."""
    t = re.sub(r"\s+", " ", str(text or "")).strip()
    m = re.match(r"(.+?)(?:[,;:](?=\s)|\.(?=\s|$))", t)
    if m and least <= len(m.group(1).split(" ")) <= most:
        return m.group(1)
    return first_words(t, n)


def plate(kind, spec_id, caption, specs, ctx, where, label=None, rule_id=None, frame_ctx=None, contents=False, bare=False):
    """One specimen in its frame. The frame, its label, size line and caption belong to the shell; the fragment is the
    maker's. Specimens do not count toward the page's red (D2-102), so the stage carries data-red="specimen".

    Manifest keys the shell reads (shell notes, section 0): width_px, height_px, surface, alt, illustrative, readable,
    interactive, scale, fit_switch, check_exempt, breakout (round 2: a flowing stage that takes the room over the rail
    from 80em, as a wide fixed stage does, such as chapter 26's token table), wide_px (Phase 3 round 1 fix pass, D3-480: a
    fixed stage that widens from width_px to wide_px where its frame's content box holds wide_px; the frame is the query
    container oa-frame, and the fragment's own @container oa-frame rules compose for each width; nothing scales),
    frame_container (true: the frame is the query container oa-frame with no second size, so a fragment's prose can follow
    the frame's width, AX S5)."""
    meta = specs.meta(spec_id) if spec_id else {}
    frag = specs.fragment(spec_id, where) if spec_id else None
    lab, glyph = PLATE_LABEL.get(kind, (None, None))
    lab = html.unescape(str(label or lab or "")) or None
    width = meta.get("width_px")
    height = meta.get("height_px")
    wide = meta.get("wide_px")
    if wide is not None and not (isinstance(wide, (int, float)) and not isinstance(wide, bool) and isinstance(width, (int, float)) and wide > width):
        R.warn(where, f"{spec_id}: wide_px {wide!r} needs a number above width_px ({width!r}); ignored")
        wide = None
    elif wide is not None and wide != WIDE_SWITCH_PX:
        R.warn(where, f"{spec_id}: wide_px is {wide:g}; the shell's container query switches at {WIDE_SWITCH_PX} px (D3-480)")
    alt = html.unescape(str(meta.get("alt", ""))).strip()
    illustrative = bool(meta.get("illustrative"))
    # Phase 3: a stage that holds a chart kit figure is a group, never an image: the figure carries its own title, drawing,
    # notes and a table a reader opens (contract C7)
    kit_fig = bool(frag and ("data-oa-chart=" in frag or "data-oa-static" in frag))
    interactive = bool(meta.get("interactive")) or kit_fig
    readable = bool(meta.get("readable")) and not interactive
    # CA-N9 and CA-M1 (fix pass): every plate with a fixed width carries the True size / Fit to window switch, hidden
    # until the shell's script finds the stage wider than its frame and finds that fitting keeps every text at 13 px or
    # more. "fit_switch": false leaves it out; "fit_switch": true without a width is still a warning.
    fit = meta.get("fit_switch") is not False and (isinstance(width, (int, float)) or bool(meta.get("fit_switch")))
    sc = meta.get("scale")
    if sc is not None and not (isinstance(sc, (int, float)) and not isinstance(sc, bool) and sc > 0):
        R.warn(where, f"{spec_id}: scale {sc!r} is not a positive number; ignored")
        sc = None
    if sc is not None and abs(sc - 1) < 1e-9:
        sc = None
    exempt = [x for x in as_list(meta.get("check_exempt")) if x in EXEMPT_KINDS]
    unknown = [x for x in as_list(meta.get("check_exempt")) if x not in EXEMPT_KINDS]
    if unknown:
        R.warn(where, f"{spec_id}: check_exempt {unknown} not known; the shell reads {', '.join(EXEMPT_KINDS)}")
    if kind != "failure" and set(exempt) & {"contrast", "red", "locked", "literal"}:
        R.warn(where, f"{spec_id}: check_exempt {exempt}: contrast, red, locked and literal exemptions are for failure cases only")
    if kind != "failure" and "after-r" in exempt:
        R.warn(where, f"{spec_id}: check_exempt \"after-r\" is for a failure case whose subject is letters that touch (B26)")
    if "size" in exempt and kind != "failure" and not re.search(r"true size|minimum size|actual size", str(caption or ""), re.I):
        R.warn(where, f"{spec_id}: exempt from the 13 px floor, so its caption must say it shows a mark or a minimum size at true size")
    if "scale" in exempt:
        notes = str(meta.get("notes") or "").strip()
        if not notes:
            R.warn(where, f"{spec_id}: check_exempt \"scale\" needs its reason in notes (D2-254)")
        elif kind != "failure" and not re.search(r"print|points|\bpt\b|historic|record|fifth edition|fourth edition|edition 05|edition 04|V5|V4", notes, re.I):
            R.warn(where, f"{spec_id}: check_exempt \"scale\" is for a labeled failure, a historical record or a print piece; notes give none of these")
    if fit and not isinstance(width, (int, float)):
        R.warn(where, f"{spec_id}: fit_switch needs width_px")
        fit = False
    surface = meta.get("surface")
    rule_bit = f", Rule {rule_id}" if rule_id else (f", {html.unescape(str(frame_ctx))}" if frame_ctx else "")
    frame_name = (lab or frame_words(alt) or "Specimen") + rule_bit
    head = []
    if lab:
        g = f'<span class="plate-glyph" aria-hidden="true">{glyph}</span>' if glyph is not None else ""
        # Stage C (D2-1103): the words sit in one span, so the label stays one flex item beside its glyph. Bare words
        # broke into one flex item per ID once D2-975 held IDs whole, which set a .6em gap for a space and kept the
        # label from wrapping at 200 percent text.
        # board 3, reply 8 (A3): the heading plate's label is a heading over its fragment's headings, in the same look
        ht = f'h{HEADING_PLATES[spec_id]["label"]}' if (HEADING_PLATES.get(spec_id) or {}).get("label") else "p"
        head.append(f'<{ht} class="plate-label">{g}<span class="plate-label-t">{e(lab)}</span></{ht}>')
    if spec_id:
        PLATE_KINDS[spec_id] = kind
    skip_to = str(meta.get("skip_to") or "").strip()
    if skip_to:
        # FE6-13 (contract C1): checked once every plate is placed (check_skip_to)
        SKIP_TO.append((where, spec_id, skip_to))
        head.append(f'<a class="plate-skip" href="#fig-{e(skip_to)}">{SKIP_FAILURE_WORDS}</a>')
    size_bits = []
    if width:
        size_bits.append(f"{num(width)} px wide" if isinstance(width, (int, float)) else f"{e(str(width))} wide")
    if height and isinstance(height, (int, float)):
        size_bits.append(f"{num(height)} px high")
    if sc is not None:
        head.append(f'<p class="plate-size">{e(scale_words(sc))}</p>')
    elif wide and not height:
        # D3-480, D3-485: a plate with two true sizes names both
        # BC S16 (round 2 fix pass, the systems designer's request): a number never leaves its unit, and the last words
        # hold together, so "680 px" never stands alone on a phone's second line
        words = f"True size, {num(wide)}\u00a0px wide; {num(width)}\u00a0px in a column under\u00a0{num(wide)}\u00a0px"
        head.append(f'<p class="plate-size" data-true="{words}">{words}</p>')
    elif size_bits:
        head.append(f'<p class="plate-size" data-true="True size, {", ".join(size_bits)}">True size, {", ".join(size_bits)}</p>')
    if fit:
        # Apply 1 (FE10-15, FE13-09 part 1; the accessibility lead's ruling R1, the design director's spec 1): the switch is
        # Rule 18.3's choice, two native radios in a fieldset whose legend names the group, the whole face the label. Each
        # plate's pair shares a name no other plate has, so the arrow keys never leave the plate. The shell's style reaches
        # the parts through .fit-switch, so each plate carries no class it can do without.
        fn = f"fit-{e(spec_id)}"
        head.append(f'<fieldset class="fit-switch" hidden><legend>{FIT_LEGEND}</legend>'
                    f'<label><input type="radio" name="{fn}" value="true" checked><span>True size</span></label>'
                    f'<label><input type="radio" name="{fn}" value="fit"><span>Fit to window</span></label></fieldset>')
    head.append('<p class="plate-hint" hidden>Wider than this column. Scroll the frame sideways to see all of it.</p>')
    surf = str(surface or "newsprint").lower()
    if surf not in ("newsprint", "white", "charcoal", "prussian"):
        R.warn(where, f"{spec_id}: surface {surface!r} is not newsprint, white, charcoal or prussian")
        surf = "newsprint"
    # DD-G6 (round 5, opt-in): a bare plate sits on the page's own ground, so its stage takes no surface class and follows the theme
    stage_attrs = [f'class="plate-stage{"" if bare else " oa-surface-" + surf}"', f'data-specimen="{e(spec_id or "pending")}"', 'data-red="specimen"']
    if isinstance(width, (int, float)):
        stage_attrs.append(f'style="--w:{width:g}px' + (f';--w2:{wide:g}px' if wide else '') + '"')
        stage_attrs.append(f'data-width="{width:g}"')
        if wide:
            stage_attrs.append(f'data-wide="{wide:g}"')
    if sc is not None:
        stage_attrs.append(f'data-scale="{sc:g}"')
    if exempt:
        stage_attrs.append(f'data-check-exempt="{" ".join(exempt)}"')
    if not bare:
        stage_attrs.append(f'data-surface="{surf}"')
    # R4-5 (round 4, the accessibility lead's request 2): a manifest entry's "keys" names a keyboard path file,
    # work/build/guide/specimens/<keys>.keys.json (oa-keys/1), that guide_check.js walks in this stage
    if meta.get("keys"):
        stage_attrs.append(f'data-oa-keys="{e(spec_id if meta.get("keys") is True else str(meta["keys"]))}"')
    alt_html = ""
    if frag is None:
        body = (f'<p class="plate-pending">Specimen <code>{e(spec_id or "(none named)")}</code> is not in '
                f'<code>work/build/guide/specimens/</code> yet.</p>')
        stage_attrs.append('data-pending="true"')
    else:
        body = frag
        sketch = kind in ("avoid", "sketch")
        if sketch:
            # AX S6 (round 2 fix pass): the caption is the alt's first sentence (R2-3), so a drawing whose <desc> holds that
            # sentence is named by its title alone and the sentence is heard once, as the figure's caption
            body = sketch_names(body, caption)
        if kind == "avoid":
            # BC S14 (round 2 fix pass): each bar on two fixed lines, "Form to avoid" over "Do not publish" and "Use instead"
            # over the better choice's name, so the two heads of a pair stand at one height at every width
            dnp = ('<p class="plate-dnp"><span aria-hidden="true">×</span><span class="plate-bar-l"><span>Form to avoid<span class="vh">:</span></span>'
                   '<span>Do not publish</span></span></p>')
            pair = re.findall(r"<svg\b.*?</svg>", body, re.S)
            if len(pair) == 2:
                # D3-486 (BC M4, CD SK-M1): the misleading form beside the better choice from the same data, the bar over
                # the misleading half only and "Use instead" over the other; each half at its drawing's true width
                m = re.search(r'\sdata-label="([^"]*)"', pair[1][:pair[1].find(">")])
                use = ('<span class="plate-bar-l"><span>Use instead' + ('<span class="vh">:</span>' if m and m.group(1).strip() else "") + '</span>'
                       + (f'<span>{m.group(1)}</span>' if m and m.group(1).strip() else "") + '</span>')
                body = ('<div class="sk-pair"><div class="sk-half sk-avoid">' + dnp + pair[0] + '</div>'
                        f'<div class="sk-half sk-use"><p class="plate-use"><span aria-hidden="true"></span>{use}</p>' + pair[1] + '</div></div>')
            else:
                body = dnp + body
        if interactive or readable:
            # D2-255, AX-S2: a group named by the plate, described once by the alt. The alt paragraph is hidden from
            # assistive technology, so it is heard only as the group's description.
            aid = f"{spec_id}--alt"
            stage_attrs.append('role="group"')
            if kit_fig:
                # access S3 (round 1 fix pass): a kit figure's drawing carries the alt as its own name, so the stage adds no
                # description and a reader hears it once; the stage is "interactive" only where the manifest says it holds
                # a control besides the table's disclosure (a lookup)
                stage_attrs.append(f'aria-label="{e(frame_name)}, {"interactive specimen" if meta.get("interactive") else "specimen"}"')
            else:
                alt_html = f'<p class="vh" id="{aid}" aria-hidden="true">{e(alt)}</p>' if alt else ""
                stage_attrs.append(f'aria-label="{e(frame_name)}, {"interactive specimen" if interactive else "specimen"}"')
                if alt:
                    stage_attrs.append(f'aria-describedby="{aid}"')
            stage_attrs.append(f'data-mode="{"interactive" if interactive else "readable"}"')
        elif sketch:
            # AX S6: a sketch stage is a group named for its plate, holding its drawings as images and its bars as words in
            # reading order, so a screen reader in reading mode hears "Form to avoid, do not publish" and "Use instead";
            # the alt's sentences after the caption's describe the group, and the caption is not heard twice
            stage_attrs.append('role="group"')
            stage_attrs.append(f'aria-label="{e(frame_name)}"')
            rest = str(alt or "")
            if caption and rest.startswith(str(caption)):
                rest = rest[len(str(caption)):].strip()
            if rest:
                aid = f"{spec_id}--alt"
                alt_html = f'<p class="vh" id="{aid}" aria-hidden="true">{e(rest)}</p>'
                stage_attrs.append(f'aria-describedby="{aid}"')
        else:
            stage_attrs.append('role="img"')
            # DR-278 (b), fix pass call 11 (CD-M3, AX-S3, AX-S6, RP-13), as the main session ruled it at 18:27: an image stage is
            # heard once, by its alt, where its alt carries every word its fragment holds. There the fragment sits in one
            # wrapper hidden from the accessibility tree; a stage whose alt lacks a word keeps its fragment in the tree, since
            # words heard twice are a lesser fault than words never heard (its alt waits for its owner, the deferred register).
            # The wrapper is a plain block with no class and no style, so no box moves (no page or plate selector reads a
            # stage's own children: the fix pass's scan), and data-oa-picture tells it apart, so guide_check.js still measures
            # the words inside for size and contrast. A stage that holds a control is never hidden, and the build warns on it.
            # DR-97 kept: where the alt lacks only the picture's own Illustrative label, it leads with "Illustrative." and the
            # stage is hidden; otherwise the alt stays as its maker wrote it.
            the_alt = alt or (lab or "Specimen")
            # chat 11 (contract C4): a page plate is a group of named pictures, never one image around them
            if app_plates.frames_in(body):
                R.warn(where, f"{spec_id}: holds the application kit's page frames; set \"readable\": true in its manifest entry, so "
                              "the stage is a group and each frame an image named by its own alt (contract C4)")
            control = PICTURE_CONTROL.search(re.sub(r"<(style|script)\b.*?</\1>", "", app_plates.outside_frames(body), flags=re.S | re.I))
            if control:
                R.warn(where, f"{spec_id}: an image stage holds a link, button, field or tab stop, which a role=\"img\" box takes "
                              "from a screen reader; mark it interactive or readable in its manifest")
            lacks = picture_words(body) - alt_words(the_alt)
            if alt and lacks == {"illustrative"} and re.search(r'class="[^"]*\billus\b', frag):
                the_alt, lacks = "Illustrative. " + alt, set()
            stage_attrs.append(f'aria-label="{e(the_alt)}"')
            if not lacks and not control:
                body = f'<div data-oa-picture aria-hidden="true">{body}</div>'
            PICTURES["hidden" if not lacks and not control else "open"].append(spec_id)
    stage = f'<div {" ".join(stage_attrs)}>{body}</div>'
    if fit:
        stage = f'<div class="plate-fit">{stage}</div>'
    cap = ""
    cap_text = inline(caption, ctx) if caption else ""
    # CD-N1, CA-N11 (fix pass): DR-97 asks for one Illustrative label at the head of a wholly invented piece. When the
    # piece draws the shell's label itself, the caption takes none; the caption carries it only for a piece that shows none.
    piece_has_label = frag is not None and re.search(r'class="[^"]*\billus\b', frag) is not None
    if illustrative and not piece_has_label and not re.search(r"\bIllustrative\b", str(caption or "")):
        cap_text = '<span class="illus">Illustrative</span> ' + cap_text
    # FE10-21 (ruling R2, contract C3): a stage with more than 20 Tab stops as built takes "Skip this specimen", last in the
    # plate's head, and its caption takes the id and the tabindex the link lands on
    stops, folded = tab_stops(frag) if frag is not None else (0, 0)
    asked = meta.get("skip_link")
    if asked is not None and not isinstance(asked, bool):
        R.warn(where, f"{spec_id}: skip_link {asked!r} is neither true nor false; ignored")
        asked = None
    skip_spec = bool(spec_id) and frag is not None and (stops > SKIP_SPEC_OVER if asked is None else asked)
    if skip_spec and not cap_text:
        R.warn(where, f"{spec_id}: takes \"{SKIP_SPEC_WORDS}\" ({stops} Tab stops), which lands on the plate's caption, and it has none")
        skip_spec = False
    if skip_spec:
        SKIP_SPEC.append({"specimen": spec_id, "stops": stops, "folded": folded, "asked": asked is True})
        head.append(f'<a class="skip-spec" href="#cap-{e(spec_id)}">{SKIP_SPEC_WORDS}</a>')
    if cap_text:
        cap = f'<figcaption class="plate-cap"' + (f' id="cap-{e(spec_id)}" tabindex="-1"' if skip_spec else "") + f'>{cap_text}</figcaption>'
    elif kind in ("correct", "failure", "corrective", "avoid", "sketch"):
        R.warn(where, f"{spec_id}: the {kind} specimen has no caption")
    fid = f' id="fig-{e(spec_id)}"' if spec_id else ""
    # R5-2a (Phase 3 round 5): an extra with a line in the chapter's local contents carries data-oa-contents, so the shell
    # can mark its line while a reader is in it
    # DD-G6 (the design director, round 5, opt-in by an extra's "frame": "none"): a plate that is the chapter's own navigation,
    # not an exhibit, prints with no gray field, no keyline and no small-caps label: its label in the group heads' style and
    # its piece on the page's ground. The rules are scoped to this figure's id, so no other plate moves.
    bare_css = ""
    if bare and spec_id:
        f_ = f"#fig-{spec_id}.plate--bare"
        bare_css = ("<style data-oa-bare>"
                    f"{f_}>.plate-head{{border-top:0;padding:0;margin-bottom:var(--oa-space-300)}}"
                    f"{f_} .plate-label{{font:var(--oa-type-h4);letter-spacing:var(--oa-type-h4-letter-spacing);text-transform:none}}"
                    f"{f_}>.plate-scroll{{background:none;padding:0;margin-inline:0;overflow:visible}}"
                    f"{f_} .plate-stage{{box-shadow:none;padding:0;background:none;forced-color-adjust:auto}}"
                    "</style>")
    return (bare_css + f'<figure class="plate plate--{kind}{" plate--fit" if fit else ""}{" plate--bare" if bare else ""}"{fid}{" data-oa-contents" if contents and spec_id else ""}>'
            + f'<div class="plate-head">{"".join(head)}</div>'
            + f'<div class="plate-scroll" data-plate-scroll data-frame-name="{e(frame_name)}"'
            + (f' data-width="{width:g}" style="--w:{width:g}px' + (f';--w2:{wide:g}px" data-wide="{wide:g}"' if wide else '"') if isinstance(width, (int, float)) else "")
            + (' data-breakout' if meta.get("breakout") and not isinstance(width, (int, float)) else "")
            + (' data-frame-container' if meta.get("frame_container") is True or wide else "")
            + f'>{alt_html}{stage}</div>'
            + cap + "</figure>")



def sketch_names(body, caption):
    """AX S6 (round 2 fix pass): in a sketch's drawings, drop from aria-labelledby the <desc> that holds the caption's own
    words, so a reader hears the sentence once, in the figure's caption, and the drawing by its title."""
    cap = re.sub(r"\s+", " ", html.unescape(str(caption or ""))).strip()
    if not cap:
        return body
    descs = {m.group(1): re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", "", m.group(2)))).strip()
             for m in re.finditer(r'<desc\b[^>]*\bid="([^"]+)"[^>]*>(.*?)</desc>', body, re.S)}
    def fix(m):
        ids = [i for i in m.group(2).split() if descs.get(i) != cap]
        return m.group(1) + " ".join(ids) + m.group(3) if ids else m.group(0)
    body = re.sub(r'(<svg\b[^>]*\baria-labelledby=")([^"]*)(")', fix, body)
    # AX-S2 (round 3 fix pass): a drawing named by its title and its desc together is heard as one run of words, so a
    # title that ends with no stop takes a period ("... the form to use instead. The same places ..."); the title is never
    # shown on the page, so the period changes only what a reader hears
    named = set()
    for m in re.finditer(r'<svg\b[^>]*\baria-labelledby="([^"]*)"', body):
        ids = m.group(1).split()
        named.update(i for k, i in enumerate(ids) if k + 1 < len(ids) and ids[k + 1] in descs)

    def stop(m):
        t = m.group(3).rstrip()
        if m.group(2) not in named or not t or re.search(r"[.?!:;\u201d\u2019\"')]$", t):
            return m.group(0)
        return m.group(1) + t + "." + m.group(4)
    return re.sub(r'(<title\b[^>]*\bid="([^"]+)"[^>]*>)(.*?)(</title>)', stop, body, flags=re.S)


# ---------------------------------------------------------------------------------------------------------------
# Code to copy (DR-203, stage C round 0). A rule attaches a code set with "code": "c-NN-name", or
# {"set": "c-NN-name", "name": "Primary button", "caption": "..."}. The set is two or three files in
# work/build/guide/code/: <set>.html (the markup a builder pastes into a page's body), <set>.css (its styles, which read
# only tokens.css) and, only where the component needs one, <set>.js (a plain script, no framework). The build shows the
# set live, built from those same files, in the light theme and in the dark theme (DR-204), then each file in its own
# panel with a Copy button. guide_check.js (codeMatch) pastes the panels' text into a page that holds tokens.css alone and
# fails any pixel that draws differently from the live demo, so the guide cannot show what the copied code does not do.
# ---------------------------------------------------------------------------------------------------------------
CODE_DIR = GUIDE / "code"
CODE_SET_ID = re.compile(r"^c-\d{2}-[a-z0-9]+(?:-[a-z0-9]+)*$")
CODE_LANGS = (("html", "HTML", "the HTML"), ("css", "CSS", "the CSS"), ("js", "Script", "the script"), ("head", "Head script", "the head script"))
# Round 1: a set may carry <set>.head.js, a script for the page's head (the theme switch's, which applies a stored choice
# before the first paint). It shows as a fourth panel with its own Copy button; the live stages never run it, since it
# sets the page's root.
CODE_FILE = re.compile(r"(c-[a-z0-9-]+?)(\.head)?\.(html|css|js)")
CODE_COLOR = re.compile(r"(?<![\w&-])#(?:[0-9a-fA-F]{8}|[0-9a-fA-F]{6}|[0-9a-fA-F]{3,4})\b(?![\w-])|\b(?:rgba?|hsla?|hwb|lab|lch|oklab|oklch|color)\(", re.I)
CODE_NAMED = re.compile(r"(?<![\w-])(?:white|black|red|blue|green|gray|grey|silver|navy|maroon|purple|orange|yellow|pink|brown)(?![\w-])", re.I)
CODE_TAGS = re.compile(r"<(html|head|body|style|script|link|meta|iframe)\b", re.I)
CODE_ROOTS = re.compile(r"(?:^|[\s>+~,(])(?::root|html|body)(?![\w-])")


def css_rules(css):
    """(selector list, inside @keyframes) for every style rule, at any depth of @media, @supports and @container."""
    text = re.sub(r"/\*.*?\*/", "", css, flags=re.S)
    out, stack, i, start = [], [], 0, 0
    while i < len(text):
        ch = text[i]
        if ch == "{":
            prelude = text[start:i].strip().split(";")[-1].strip()
            stack.append(prelude)
            if not prelude.startswith("@") and not any(x.startswith("@keyframes") for x in stack[:-1]):
                out.append(prelude)
            start = i + 1
        elif ch == "}":
            if stack:
                stack.pop()
            start = i + 1
        elif ch == ";":
            start = i + 1
        i += 1
    return out


def split_selectors(sel):
    parts, depth, cur = [], 0, ""
    for ch in sel:
        depth += {"(": 1, "[": 1, ")": -1, "]": -1}.get(ch, 0)
        if ch == "," and depth == 0:
            parts.append(cur.strip())
            cur = ""
        else:
            cur += ch
    return [x for x in parts + [cur.strip()] if x]


class CodeSets:
    """The code sets a page may show: work/build/guide/code/, plus the shell's fixture sets in a --demo build."""

    def __init__(self, dirs, token_names, shell_css):
        self.files = {}
        for d in dirs:
            if not d.exists():
                continue
            for f in sorted(d.glob("c-*.*")):
                m = CODE_FILE.fullmatch(f.name)
                if m and (not m.group(2) or m.group(3) == "js"):
                    self.files.setdefault(m.group(1), {}).setdefault("head" if m.group(2) else m.group(3), f)
        self.token_names = token_names
        self.shell_css = shell_css
        self.used = {}
        self.styled = {}    # round 1: each class a set's CSS styles, and the set that styled it first

    def load(self, sid, where):
        if sid in self.used:
            R.warn(where, f"code set {sid} is shown again (first in {self.used[sid]}); each set shows once, and a rule that needs it again links there")
            return None
        self.used[sid] = where
        if not CODE_SET_ID.match(sid or ""):
            R.warn(where, f"code set {sid!r} is not named c-NN-name")
        f = self.files.get(sid) or {}
        if "html" not in f or "css" not in f:
            R.warn(where, f"code set {sid} needs work/build/guide/code/{sid}.html and {sid}.css" + ("" if f else "; neither is there"))
            return None
        parts = {k: v.read_text() for k, v in f.items()}
        self.validate(sid, parts, where)
        return parts

    def validate(self, sid, parts, where):
        h, c, j = parts.get("html", ""), parts.get("css", ""), parts.get("js")
        w = lambda msg: R.warn(where, f"code set {sid}: {msg}")
        # AX-S8: the live stages draw each landmark as a group, so the CSS must reach it by its oa- class, never its tag
        tags = sorted({k for k, _ in landmarks_of(h) if k in CODE_LANDMARKS + CODE_NAMED_LANDMARKS})
        for sel in css_rules(c) if tags else ():
            for one in split_selectors(sel):
                hit = [t for t in tags if re.search(r"(?<![\w.#\[:\"'-])" + t + r"(?![\w-])", re.sub(r"\[[^\]]*\]", "", one))]
                if hit:
                    w(f"the selector \"{one[:50]}\" names <{hit[0]}> by its tag; the live demos draw that landmark as a group (AX-S8), so reach it by its oa- class")
        # the markup: what a builder pastes into a body, styled only by its own CSS
        tags = sorted({m.lower() for m in CODE_TAGS.findall(h)})
        if tags:
            w(f"the HTML holds <{'>, <'.join(tags)}>; it is the markup for a page's body, and its styles and script are their own files")
        if re.search(r"\sstyle\s*=", h, re.I):
            w("the HTML carries a style attribute; every style goes in the CSS file, where tokens.css reaches it")
        if re.search(r"\son[a-z]+\s*=", h, re.I):
            w("the HTML carries an event handler attribute; behavior goes in the script file")
        classes = {c2 for m in re.finditer(r'\sclass="([^"]*)"', h) for c2 in m.group(1).split()}
        css_sel = " ".join(css_rules(c))
        stray = sorted(x for x in classes | set(re.findall(r"\.(-?[_a-zA-Z][\w-]*)", css_sel)) if not x.startswith("oa-"))
        if stray:
            w(f"class(es) {', '.join(stray[:5])} do not start with oa-; a set's own names start with oa- so no page's styles reach them")
        # the styles: tokens.css only
        bare = re.sub(r"var\((?:[^()]|\([^()]*\))*\)", "", re.sub(r"/\*.*?\*/", "", c, flags=re.S))
        lits = sorted(set(CODE_COLOR.findall(bare))) + sorted({m.group(0).lower() for m in CODE_NAMED.finditer(re.sub(r"[.#\[][^{,]*?(?=[{,])", "", bare))})
        if lits:
            w(f"the CSS sets {len(lits)} literal color(s) ({', '.join(lits[:4])}); read them from tokens.css with var(--oa-...)")
        own = set(re.findall(r"(--[\w-]+)\s*:", c))
        unknown = sorted({n for n in re.findall(r"var\(\s*(--[\w-]+)", c) if n not in self.token_names and n not in own})
        if unknown:
            w(f"the CSS reads {', '.join(unknown[:5])}, which tokens.css does not define")
        for m in re.finditer(r"font(?:-size)?\s*:\s*[^;{}]*?(\d*\.?\d+)(px|rem)\b", c):
            v = float(m.group(1)) * (16 if m.group(2) == "rem" else 1)
            if "font-size" in m.group(0) or re.search(r"/|\b(?:Inter|serif|sans)", m.group(0)):
                if v < 13 - 1e-9:
                    w(f"the CSS sets type at {v:g} px ({m.group(0).strip()[:40]}); 13 px is the floor")
        for sel in css_rules(c):
            for one in split_selectors(sel):
                if not re.search(r"\.oa-[\w-]|\[data-oa-[\w-]", one):
                    w(f"the selector \"{one[:50]}\" names no oa- class or data-oa- attribute, so it would reach the page around the component")
                elif CODE_ROOTS.search(" " + one):
                    w(f"the selector \"{one[:50]}\" styles the page's root or body; tokens.css and the page own those")
        if re.search(r"@scope|:scope\b", c):
            w("the CSS uses @scope or :scope; code to copy uses plain class selectors, which every browser reads alike (F-16)")
        pinned = sorted({n for n in re.findall(r"var\(\s*(--oa-[\w-]+)", c)
                         if re.search(r"-on-(?:newsprint|white|charcoal|prussian)$|^--oa-color-surface-(?:newsprint|white|charcoal|prussian)$|^--oa-color-(?:palette|derived|tint)-", n)})
        if pinned:
            w(f"the CSS reads {', '.join(pinned[:4])}, named for one surface or a palette color; read the role's short name, such as "
              f"--oa-color-text-primary or --oa-color-surface, so a surface class and the dark theme reach it (F-1)")
        css_classes = set(re.findall(r"\.(oa-[\w-]+)", css_sel)) | classes
        # Round 1: in the guide every set's CSS is global, so two sets that style one class restyle each other's demos
        clash = sorted(c2 for c2 in set(re.findall(r"\.(oa-[\w-]+)", css_sel)) if not c2.startswith("oa-surface-")
                       and self.styled.setdefault(c2, sid) != sid)
        if clash:
            w(f"its CSS styles {', '.join('.' + x for x in clash[:4])}, which code set {self.styled[clash[0]]} also styles; on one page each "
              f"restyles the other, so give each set's classes its own root")
        shared = sorted(x for x in css_classes if not x.startswith("oa-surface-") and re.search(r"\." + re.escape(x) + r"(?![\w-])", self.shell_css))
        if shared:
            w(f"the guide's shell also styles {', '.join(shared[:5])}, so the guide would draw it differently from a copy")
        for key, text in (("script", j), ("head script", parts.get("head"))):
            if text is None:
                continue
            for pat, why in ((r"\bimport\s*[\w{*('\"]", "an import"), (r"\brequire\s*\(", "require()"), (r"\beval\s*\(", "eval()"),
                             (r"document\.write", "document.write"), (r"getElementById\(\s*['\"]", "an ID written into the script"),
                             (r"</?script", "a script tag")):
                if re.search(pat, text):
                    w(f"the {key} holds {why}; it is a plain script that finds each copy of its component and reads IDs from attributes")


# Round 1 (November 11, 2026): a form control's name groups it (a radio group is one name), so in each live stage every
# name takes the stage's prefix as ids do; otherwise the light and dark stages' radios would form one group. The copy
# panels keep the builder's own names.
CODE_NAMED_CONTROLS = ("input", "select", "textarea", "button", "fieldset", "output")
# AX-S8 (the accessibility lead's proposal, approved by the main session): a live stage adds no landmark to the guide's
# own list, so in the two live stages only, each landmark element is drawn as a <div role="group"> that keeps its name,
# class and id, with data-oa-landmark naming what it is. The panels, Copy and codeMatch's pasted page keep the real
# elements. A section or form is a landmark only when named, and an element with a landmark role is one whatever its tag.
CODE_LANDMARKS = ("header", "nav", "search", "footer", "aside", "main")
CODE_NAMED_LANDMARKS = ("section", "form")
CODE_LANDMARK_ROLES = ("banner", "navigation", "search", "contentinfo", "complementary", "main", "region", "form")


def landmarks_of(html_src):
    """The landmark elements a set's markup holds, as (tag or role, open tag), for the live stages' swap."""
    out = []
    for m in re.finditer(r"<([a-zA-Z][\w-]*)\b([^>]*)>", html_src):
        tag, attrs = m.group(1).lower(), m.group(2)
        role = (re.search(r'\srole="([^"]*)"', attrs) or [None, ""])[1].strip().lower()
        named = re.search(r'\saria-label(?:ledby)?="[^"]*\S[^"]*"|\stitle="[^"]*\S', attrs)
        if role in CODE_LANDMARK_ROLES:
            out.append((role, m))
        elif not role and (tag in CODE_LANDMARKS or (tag in CODE_NAMED_LANDMARKS and named)):
            out.append((tag, m))
    return out


def unlandmark(html_src):
    """Each landmark drawn as <div role="group" data-oa-landmark="..."> with its own attributes, closing tags matched by
    nesting; the kinds swapped, in order of first appearance."""
    swap = {m.start(): kind for kind, m in landmarks_of(html_src)}
    if not swap:
        return html_src, []
    out, stack, i = [], [], 0
    for m in re.finditer(r"<(/?)([a-zA-Z][\w-]*)\b([^>]*)>", html_src):
        out.append(html_src[i:m.start()])
        i = m.end()
        close, tag, attrs = m.group(1), m.group(2).lower(), m.group(3)
        if close:
            k = max((j for j, (t, _) in enumerate(stack) if t == tag), default=None)
            hit = stack[k][1] if k is not None else False
            if k is not None:
                del stack[k:]
            out.append("</div>" if hit else m.group(0))
            continue
        hit = m.start() in swap
        if not attrs.rstrip().endswith("/") and tag not in ("input", "img", "br", "hr", "meta", "link", "source", "wbr", "col", "area", "base", "embed", "track", "param"):
            stack.append((tag, hit))
        if hit:
            a = re.sub(r'\srole="[^"]*"', "", attrs)
            out.append(f'<div role="group" data-oa-landmark="{swap[m.start()]}"{a}>')
        else:
            out.append(m.group(0))
    out.append(html_src[i:])
    kinds = list(dict.fromkeys(swap.values()))
    return "".join(out), kinds


def code_instance(html_src, sid, theme):
    """The set's markup for one live stage: every id, and every reference to it, takes the stage's prefix, so the two
    stages hold unique ids while the copy panel keeps the builder's own; every form control's name takes it too, so each
    stage's radios are their own group; and each landmark is drawn as a named group (AX-S8). Round 2 (CA-M1, call 15): a
    link to tokens.css or tokens.json, a file no page sits beside, is marked data-oa-file with the id of the page's own
    copy, so the shell's download script serves that copy; the panel keeps the builder's href."""
    pre = f"{sid}--{theme}"
    s = prefix_ids(html_src, pre)
    s = re.sub(r"<(?:" + "|".join(CODE_NAMED_CONTROLS) + r")\b[^>]*>",
               lambda m: re.sub(r'(\sname=")([^"]*)(")', lambda n: f"{n.group(1)}{pre}--{n.group(2)}{n.group(3)}", m.group(0)), s, flags=re.I)
    s = re.sub(r'<a\b(?=[^>]*\shref="(tokens\.css|tokens\.json)")(?![^>]*\sdata-oa-file)',
               lambda m: f'<a data-oa-file="{LIVE_FILE_IDS[m.group(1)]}"', s)
    return unlandmark(s)[0]


# The page's own copy of each token file, by the id of its link (the colophon's tokens.css, Rule 26.8's tokens.json)
LIVE_FILE_IDS = {"tokens.css": "tokens-download", "tokens.json": "tokens-json-download"}


# Round 2 (call 17, CA-S3): from 80em the two live stages of these sets sit side by side, so a reader compares one state
# on both grounds; their content fits 32rem. The wide sets (masthead, table, tracker, report reader, loop stepper,
# diagram controls, filter bar, scroll region, code block) keep the stack. Chapter 26's four examples fit as well.
CODE_PAIRS = {"c-18-button", "c-18-toggle", "c-18-choice", "c-18-theme-switch", "c-18-link", "c-18-location", "c-18-disclosure",
              "c-18-copy", "c-18-download", "c-18-messages", "c-18-loading-empty", "c-18-id-chip", "c-18-search", "c-18-form",
              "c-26-caption", "c-26-download", "c-26-chart", "c-26-warning"}


def code_plate(rid, block, ctx, where):
    codes = ctx.get("codes")
    if isinstance(block, str):
        block = {"set": block}
    if not isinstance(block, dict) or not block.get("set"):
        R.warn(where, "\"code\" names no set: write \"code\": \"c-NN-name\", or an object with \"set\"")
        return ""
    sid = str(block["set"])
    parts = codes.load(sid, where) if codes else None
    name = html.unescape(str(block.get("name") or "")).strip()
    if not name:
        R.warn(where, f"code set {sid}: \"name\" is empty; the panels, buttons and live stages are named for the component")
        name = sid
    if parts is None:
        return (f'<figure class="plate plate--code" id="code-{e(sid)}"><div class="plate-head"><p class="plate-label"><span class="plate-label-t">Code to copy</span></p></div>'
                f'<p class="plate-pending">Code set <code>{e(sid)}</code> is not in <code>work/build/guide/code/</code> yet.</p></figure>')
    nid = f"code-{sid}-name"
    files = "the HTML, CSS and script" if "js" in parts else "the HTML and CSS"
    alt = html.unescape(str(block.get("alt") or "")).strip() or f"{name}, drawn live from {files} below, as a page that links tokens.css draws it."
    aid = f"code-{sid}-alt"
    stages = []
    for theme, words in (("light", "in the light theme, on Newsprint"), ("dark", "in the dark theme, on Charcoal")):
        stages.append(f'<div class="code-demo-item"><p class="code-demo-k">{e(words[0].upper() + words[1:])}</p>'
                      f'<div class="plate-stage code-stage" data-oa-theme="{theme}" data-specimen="{e(sid)}--{theme}" data-code-set="{e(sid)}" data-code-theme="{theme}" '
                      f'data-red="specimen" data-surface="{"newsprint" if theme == "light" else "charcoal"}" data-mode="interactive" role="group" aria-label="{e(name)}, live, {words}" aria-describedby="{aid}">'
                      f'<div class="code-root">{code_instance(parts["html"], sid, theme)}</div></div></div>')
    panels = []
    for lang, label, what in CODE_LANGS:
        if lang not in parts:
            continue
        pid = f"code-{sid}-{lang}"
        text = parts[lang].strip("\n") + "\n"
        note = ('<p class="code-note">This script goes in its own script element in the page\'s head, before the stylesheets, so a '
                'stored choice applies before the first paint. The live demos above never run it, since it sets the whole page.</p>'
                if lang == "head" else "")
        panels.append(f'<div class="code-panel" data-code-lang="{lang}"><div class="code-panel-head"><p class="code-lang" id="{pid}-t">{label}</p>'
                      f'<button type="button" class="btn btn--quiet copy" data-copy-from="{pid}" data-copy-what="{what} of the {e(name[0].lower() + name[1:])}" '
                      f'aria-describedby="{nid}">Copy {what}</button></div>{note}'
                      f'<pre class="code" id="{pid}" data-plate-scroll data-frame-name="{label} of the {e(name[0].lower() + name[1:])}"><code>{e(text)}</code></pre></div>')
    cap = inline(block.get("caption"), ctx) if block.get("caption") else ""
    # Apply 1 (FE10-21, as the main session ruled it on December 10): a code plate is one specimen. Its Tab stops as built
    # are the controls of its two live stages, one Copy button a panel, and one more a panel for the panel itself, which
    # takes a Tab stop whenever its code scrolls. Over 20, the plate's head ends on "Skip this specimen", which lands on
    # the caption under the whole plate. "skip_link" in the rule's code block asks for it or keeps it off.
    stops = tab_stops("".join(stages))[0] + 2 * len(panels)
    asked = block.get("skip_link") if isinstance(block.get("skip_link"), bool) else None
    skip_spec = stops > SKIP_SPEC_OVER if asked is None else asked
    if skip_spec and not cap:
        R.warn(where, f"code set {sid}: takes \"{SKIP_SPEC_WORDS}\" ({stops} Tab stops), which lands on the plate's caption, and it has none")
        skip_spec = False
    if skip_spec:
        SKIP_SPEC.append({"specimen": sid, "stops": stops, "folded": 0, "asked": asked is True})
    # AX-S8 in words: which landmarks the live demos draw as groups, and that the code keeps them
    kinds = unlandmark(parts["html"])[1]
    lm = ""
    if kinds:
        shown = [f"<code>&lt;{k}&gt;</code>" if k in CODE_LANDMARKS + CODE_NAMED_LANDMARKS else f"the {k} landmark" for k in kinds]
        both = shown[0] if len(shown) == 1 else ", ".join(shown[:-1]) + " and " + shown[-1]
        lm = (f'<p class="code-note" data-oa-landmarks="{e(" ".join(kinds))}">In the two live demos, {both} {"is" if len(kinds) == 1 else "are"} drawn as a '
              f'plain group, so this guide\'s own list of landmarks stays its own. The code below keeps {"it" if len(kinds) == 1 else "them"}, and a copy '
              f'draws {"it as a landmark" if len(kinds) == 1 else "them as landmarks"}.</p>')
    style = f'<style data-oa-code-css="{e(sid)}">\n{parts["css"]}\n</style>'
    script = f'<script data-oa-code-js="{e(sid)}">\n{parts["js"]}\n</script>' if "js" in parts else ""
    return (f'<figure class="plate plate--code" id="code-{e(sid)}" data-code-set="{e(sid)}">{style}'
            f'<div class="plate-head"><p class="plate-label"><span class="plate-label-t">Code to copy</span></p>'
            f'<p class="plate-size" id="{nid}">{e(name)}</p>'
            + (f'<a class="skip-spec" href="#cap-{e(sid)}">{SKIP_SPEC_WORDS}</a>' if skip_spec else "") + '</div>'
            f'<p class="vh" id="{aid}" aria-hidden="true">{e(alt)}</p><div class="code-demo{" code-demo--pair" if sid in CODE_PAIRS else ""}">{"".join(stages)}</div>{lm}'
            f'<div class="code-panels">{"".join(panels)}</div>'
            + status_line(f"code-{sid}-status", cls="status code-status")
            + (f'<figcaption class="plate-cap"' + (f' id="cap-{e(sid)}" tabindex="-1"' if skip_spec else "") + f'>{cap}</figcaption>' if cap else "")
            + f'{script}</figure>')


# ---------------------------------------------------------------------------------------------------------------
# Template blocks
# ---------------------------------------------------------------------------------------------------------------
def hinge(amp_svg):
    """The hinge divider (DR-96): ampersand B's 24 px master at 24 px, centered on a 1 px line as wide as the text block
    it divides, with 12 px of clear line on each side of B, in the surface's ink (D1-22, D1-26). It sits between a
    rule and its correct use (Gate 1 proposal item 4). Decorative, so hidden from assistive technology."""
    return f'<div class="hinge" aria-hidden="true"><span class="hinge-line"></span>{amp_svg}<span class="hinge-line"></span></div>'


def token_chip(tok, tokens, where):
    name = css_name(tok)
    if not tokens.known(tok):
        R.warn(where, f"token {tok} is not in {'tokens.json or tokens.css' if tokens.final else 'the token schema draft'}")
    val = tokens.value(tok)

    def swatch(v, var):
        if not (v and re.fullmatch(r"#[0-9A-Fa-f]{6}", v)):
            return ""
        red = ' data-red="swatch"' if v.upper() == "#E63946" else ""
        return f'<span class="tok-sw" style="background:var({var})"{red} aria-hidden="true"></span>'
    if val is None and tokens.theme_values(tok):
        # a short name: each theme's value, with the swatch of the surface token it points at
        parts = "".join(f'<span class="tok-th">{swatch(v, full)}<span class="tok-val">{w} theme {e(v) if v else "unset"}</span></span>'
                        for w, v, full in tokens.theme_values(tok))
        return f'<li class="tok"><code class="tok-name">{break_code(name)}</code>{parts}</li>'
    sw = swatch(val, name)
    # Apply 1 (FE13-09 part 3, register CR-S22): a one-value token's swatch and value are one unit, span.tok-v, so a long
    # name that fills its line takes both to the next line together. The unit is the value's own span with the swatch
    # inside it, so the chip gains no element; a value with no swatch keeps span.tok-val.
    shown = (f'<span class="tok-v">{sw}{e(val)}</span>' if sw else f'<span class="tok-val">{e(val)}</span>') if val else sw
    return f'<li class="tok"><code class="tok-name">{break_code(name)}</code>{shown}</li>'


def basis_tag(basis):
    b = str(basis or "").strip()
    if not b:
        return ""
    cls = "basis basis--judgment" if b.lower().startswith("design judgment") else "basis"
    return f'<p class="{cls}"><span class="basis-k">Basis</span> {plain(b)}</p>'


def related_inline(nums, ctx, where):
    items = []
    for n in nums or []:
        n = str(n).zfill(2)
        if n not in CHAPTER:
            R.warn(where, f"related chapter {n} is not a chapter number (01 to 28)")
            continue
        _, cid, cname, _, _ = CHAPTER[n]
        if n in ctx["present"]:
            items.append(f'<li><a class="xref" href="#{cid}"><span class="n">{n}</span> {e(cname)}</a></li>')
        else:
            items.append(f'<li><span class="later"><span class="n">{n}</span> {e(cname)}</span> <span class="later-note">Coming later</span></li>')
    return f'<ul class="rel-inline">{"".join(items)}</ul>' if items else ""


def related_rules_inline(ids, ctx, where, self_id):
    """Board 3, reply 22 (RS-5, A15): a rule's related_rules as links named by the rule, as every cross-reference in the
    guide is ("Rule 14.29"), each landing on its rule's block; one that names no rule on the page, or the rule itself,
    is a warning and prints nothing. No rule's words change: the list comes from the entry's own related_rules."""
    items, seen = [], set()
    for x in ids or []:
        m = re.fullmatch(r"(\d{2})\.(\d{1,3})", str(x).strip())
        if not m:
            R.warn(where, f"related rule {x!r} is not a rule number such as 14.29")
            continue
        rid, anchor = f"{m.group(1)}.{m.group(2)}", f"rule-{m.group(1)}-{m.group(2)}"
        if rid == self_id or rid in seen:
            R.warn(where, f"related rule {rid} is {'the rule itself' if rid == self_id else 'listed twice'}")
            continue
        seen.add(rid)
        if anchor not in ctx["rule_anchors"]:
            R.warn(where, f"related rule {rid} is not a rule on the page, so its link would land on nothing")
            continue
        items.append(f'<li><a class="xref" href="#{anchor}">Rule {rid}</a></li>')
    return f'<ul class="rel-rules">{"".join(items)}</ul>' if items else ""


def specs_list(specs_rows, tokens, where):
    rows = []
    for s in specs_rows or []:
        if not isinstance(s, dict):
            continue
        tok = s.get("token")
        tok_html = ""
        if tok:
            if not tokens.known(tok):
                R.warn(where, f"spec token {tok} is not in the token file")
            tok_html = f'<dd class="spec-tok"><code>{break_code(css_name(tok))}</code></dd>'
        rows.append(f'<div class="spec-row{" spec-row--tok" if tok else ""}"><dt>{inline(s.get("label"))}</dt><dd class="spec-val">{inline(s.get("value"))}</dd>{tok_html}</div>')
    return f'<dl class="spec-list">{"".join(rows)}</dl>' if rows else ""


# Gate 2 fix pass (DT-M1, call 1): a rule's Files list prints only what ships. An asset under work/build/assets/ prints by
# its file name alone, the name it carries into the asset package (a folder by its own name and its count of files);
# the two token files print as links to Rule 26.8's downloads. Studio sources (boards, handoffs, extracts, research,
# ledgers, build scripts) and the inventories and manifests beside the assets never reach a reader: each is dropped with
# a note, and a list left empty goes. Anything else is a warning, as is an asset path that does not exist.
SHIP_EXT = {".svg", ".png", ".jpg", ".jpeg", ".webp", ".pdf", ".woff2", ".ttf", ".otf", ".zip", ".mp4", ".webm", ".txt"}
STUDIO_PREFIX = ("work/boards/", "work/handoffs/", "work/extract/", "work/research/", "work/ledger/", "work/build/scripts/",
                 "work/build/tests/", "work/build/guide/", "work/build/tokens/src/", "brief/", "source/")
TOKEN_FILES = {"work/build/tokens/tokens.css": "tokens.css", "work/build/tokens/tokens.json": "tokens.json"}


def ship_files(files, where, ctx=None):
    """[(key, html, needs_note)] for a rule's files: what ships, by name, in order, once each (DT-M1)."""
    out, seen = [], set()
    for f in as_list(files):
        f = str(f).strip()
        if f in TOKEN_FILES:
            name = TOKEN_FILES[f]
            link = ctx is None or "26" in ctx.get("present", ())
            html_ = (f'<a class="xref" href="#rule-26-8"><code>{name}</code></a>, downloaded under Rule 26.8' if link else f"<code>{name}</code>")
            key, note = name, False
        elif f.startswith("work/build/assets/"):
            p = ROOT / f
            if not p.exists():
                R.warn(where, f"file {f} does not exist in the repository")
                continue
            if p.is_dir():
                n = sum(1 for x in p.iterdir() if x.is_file() and x.suffix.lower() in SHIP_EXT)
                key = p.name + "/"
                html_ = f"<code>{e(key)}</code>, {n:,} file{'s' if n != 1 else ''}"
            elif p.suffix.lower() in SHIP_EXT and not re.search(r"(?:^|/)(?:qa|_archive)/", f):
                key = p.name
                html_ = f"<code>{break_code(p.name)}</code>"
            else:
                R.note(f"{where}: Files leaves out {f}, an inventory or record beside the assets, which does not ship (DT-M1)")
                continue
            note = True
        elif f.startswith(STUDIO_PREFIX):
            R.note(f"{where}: Files leaves out {f}, a studio source, which stays off the page (DT-M1)")
            continue
        else:
            R.warn(where, f"Files names {f}, which is neither an asset under work/build/assets/, a token file, nor a studio source the build "
                          f"knows to leave out; list a file that ships, or remove it from the rule's files (DT-M1)")
            continue
        if key in seen:
            continue
        seen.add(key)
        out.append((key, html_, note))
    return out


def ship_files_quiet(files, ctx=None):
    keep = R.warnings[:], R.notes[:]
    items = ship_files(files, "", ctx)
    R.warnings[:], R.notes[:] = keep
    return items


def files_list(files, where, ctx=None):
    items = ship_files(files, where, ctx)
    if not items:
        return ""
    return f'<p class="label">Files</p><ul class="file-list">{"".join(f"<li>{h}</li>" for _, h, _ in items)}</ul>'


def as_list(v):
    if v is None:
        return []
    return list(v) if isinstance(v, (list, tuple)) else [v]


def normalize_rule(r):
    """Accept the small slips a hand-written file makes: a bare string where an object or a list belongs."""
    r = dict(r)
    for k in ("correct", "failure", "corrective"):
        if isinstance(r.get(k), str):
            r[k] = {"specimen": r[k]}
    for k in ("tokens", "files", "related", "specs"):
        r[k] = as_list(r.get(k))
    return r


def render_rule(ch_num, r, specs, tokens, ctx, amp_svg, demo=False):
    r = normalize_rule(r)
    rid = str(r.get("id", ""))
    where = f"Rule {rid}"
    m = RULE_ID.match(rid)
    if not m:
        R.warn(f"chapter {ch_num}", f"rule id {rid!r} is not of the form NN.n")
    elif m.group(1) != ch_num:
        R.warn(where, f"rule id {rid} does not start with its chapter number {ch_num}")
    anchor = "rule-" + rid.replace(".", "-")
    ctx = dict(ctx, self_rule=anchor)
    title = str(r.get("title", "")).strip()
    if not title:
        R.warn(where, "the rule has no title")
    # Phase 3, round 1 (DR-240): an entry is a form's rule in chapter 14; its specimen is its plate, it takes no failure
    # plate, and it says when to use the form and what to use instead. One whose specimen another entry shows names it.
    entry = bool(r.get("entry"))
    for k in ("rule", "why", "correct", "failure"):
        # round 1: a rule whose worked examples each carry a correct and a failure plate needs none of its own
        if not r.get(k) and not (k in ("correct", "failure") and r.get("examples")) \
                and not (entry and (k == "failure" or (k == "correct" and r.get("specimen_at")))):
            R.warn(where, f"the rule has no {k!r} block")
    if entry and r.get("failure"):
        R.warn(where, "an entry takes no failure plate of its own (DR-240)")
    if entry and not r.get("use_when"):
        R.warn(where, "the entry has no use_when: say when this form is the right choice")
    why = r.get("why") or {}
    if isinstance(why, str):
        why = {"text": why}
    out = [f'<div class="rule" id="{anchor}" data-rule="{e(rid)}">']
    demo_tag = '<p class="demo-tag">Template demonstration. Not chapter content.</p>' if demo else ""
    # C-M4: the Rule ID is one line tall, "Rule" hung above the number, so every title sits the same distance above
    # its text whatever its length.
    out.append(f'<h3 class="rule-h"><span class="rid"><span class="rid-w">Rule</span> <span class="rid-n">{e(rid)}</span></span> <span class="rt">{inline(title)}</span></h3>')
    out.append('<p class="return" hidden></p>')
    out.append('<div class="rule-body">' + demo_tag)
    out.append(paras(r.get("rule"), ctx, "rule-text"))
    if entry:
        if r.get("use_when"):
            out.append('<div class="use-when"><p class="label">Use it when</p>' + paras(r.get("use_when"), ctx) + "</div>")
        ui = [x for x in as_list(r.get("use_instead")) if isinstance(x, dict) and x.get("rule") and x.get("when")]
        if ui:
            out.append('<div class="use-instead"><p class="label">Use instead</p><ul class="use-list">'
                       + "".join(f'<li>{inline(str(x["when"]).rstrip(". "), ctx)}: {inline("Rule " + str(x["rule"]), ctx)}</li>' for x in ui)
                       + "</ul></div>")
        if r.get("specimen_at"):
            out.append(f'<p class="entry-shared">{inline("This form’s specimen is the one under Rule " + str(r["specimen_at"]) + ".", ctx)}</p>')
    if r.get("tokens"):
        out.append('<div class="tokens"><p class="label">Tokens</p><ul class="tok-list">'
                   + "".join(token_chip(t, tokens, where) for t in r["tokens"]) + "</ul></div>")
    if why:
        out.append('<div class="why"><p class="label">Why it works</p>' + basis_tag(why.get("basis")) + paras(why.get("text"), ctx) + "</div>")
        # BC S18 (round 1 fix pass): a chapter that states its basis once ("basis") lets a rule leave out a basis that is
        # the chapter's; the box then prints only where a rule names its own
        if not why.get("basis") and not ctx.get("chapter_basis"):
            R.warn(where, "why.basis is empty: name the source, or write \"Design judgment\"")
    if r.get("downloads"):
        out.append(downloads_block(r.get("downloads"), tokens, ctx, where))
    out.append("</div>")
    out.append(hinge(amp_svg))
    for kind in ("correct", "failure", "corrective"):
        blk = r.get(kind)
        if blk:
            # an entry's sketch names its own plate kind and label (R-B12): "avoid" or "sketch"
            pk = blk.get("kind") if entry and blk.get("kind") in ("avoid", "sketch") else kind
            out.append(plate(pk, blk.get("specimen"), blk.get("caption"), specs, ctx, where, label=blk.get("label") if pk != kind else None, rule_id=rid))
    # DR-203: the rule's code to copy, live in both themes, then each file with its Copy button
    if r.get("code"):
        out.append(code_plate(rid, r.get("code"), ctx, where))
    # Round 1 (chapter 26, Rule 26.4): worked examples, each its own correct plate, failure plate and code to copy,
    # under a line that numbers and names it
    for i, ex in enumerate(as_list(r.get("examples")), 1):
        if not isinstance(ex, dict) or not ex.get("title"):
            R.warn(where, f"example {i} needs a \"title\" and its plates")
            continue
        out.append(f'<p class="ex-head" id="{anchor}-ex-{i}"><span class="ex-n">Example {i}</span> <span class="ex-t">{inline(ex["title"])}</span></p>')
        for kind in ("correct", "failure"):
            blk = ex.get(kind)
            if isinstance(blk, str):
                blk = {"specimen": blk}
            if not blk:
                R.warn(where, f"example {i} has no {kind!r} plate")
                continue
            out.append(plate(kind, blk.get("specimen"), blk.get("caption"), specs, ctx, where, rule_id=rid))
        if ex.get("code"):
            out.append(code_plate(rid, ex.get("code"), ctx, where))
    # C-S5: the specifications run across the whole text column as one table, and Related chapters and For builders
    # share one row under it.
    foot = []
    sl = specs_list(r.get("specs"), tokens, where)
    fl = files_list(r.get("files"), where, ctx)
    if sl or fl:
        foot.append(f'<div class="foot-block foot-specs"><p class="label">Specifications</p>{sl}{fl}</div>')
    pair = []
    rel = related_inline(r.get("related"), ctx, where)
    # board 3, reply 22 (A15): the rule's related rules print as rule links under its related chapters, in the same block
    rrl = related_rules_inline(r.get("related_rules"), ctx, where, rid)
    if rel or rrl:
        pair.append('<div class="foot-block foot-related">' + (f'<p class="label">Related chapters</p>{rel}' if rel else "")
                    + (f'<p class="label">Related rules</p>{rrl}' if rrl else "") + '</div>')
    if r.get("builders"):
        pair.append(f'<div class="foot-block foot-builders"><p class="label">For builders</p>{paras(r.get("builders"), ctx)}</div>')
    if pair:
        foot.append(f'<div class="foot-pair">{"".join(pair)}</div>')
    if foot:
        out.append(f'<div class="rule-foot">{"".join(foot)}</div>')
    out.append("</div>")
    return "".join(out), anchor, title


# D2-328: the proofs appendix is "Identity proofs": today's width in use, and L2 beside S1. proofs.json may set its own
# instruction line; its title must stay this one.
APPENDIX_TITLE = "Identity proofs"
APPENDIX_LINE = "See today’s wordmark in use at actual size, and the new stacked lockup beside the one it replaces."
# The tokens.css button's words on each path (D2-964): the plain file where no host answers, the zip through the host
DL_CSS_WORDS = "Download tokens.css"
DL_ZIP_WORDS = "Download tokens.css in a zip file"
# Round 1 (DR-214): chapter 26 also ships tokens.json, dated as tokens.css is, with its own zip for the host
DL_JSON_WORDS = "Download tokens.json"
DL_JSON_ZIP_WORDS = "Download tokens.json in a zip file"
JSON_DOWNLOAD_NAME = "20261106_Oath-And-Action-Tokens.json"
JSON_ZIP_NAME = "20261106_Oath-And-Action-Tokens-Json.zip"


def kb_words(n):
    """A file's size as the download's words give it (F-10): kilobytes of 1,000 bytes, rounded, at least 1."""
    return f"{max(1, round(n / 1000)):,} KB"


TOKEN_TABLE_ID = "s-26-token-table"


def token_table_stale(placed):
    """Why the placed token table is not what tokens.json makes now, or None: token_table_build.py's own build, run here."""
    import importlib.util
    f = ROOT / "work/build/scripts/phase-2/token_table_build.py"
    try:
        spec = importlib.util.spec_from_file_location("oa_token_table_build", f)
        mod = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(mod)
        frag, n, version = mod.build(TOKENS_JSON)
    except SystemExit as ex:      # the script stops on a description that still carries a studio code
        return f"{TOKEN_TABLE_ID}: {ex}"
    except Exception as ex:
        return f"{TOKEN_TABLE_ID}: token_table_build.py could not run ({type(ex).__name__}: {ex})"
    if not placed or not Path(placed).exists() or Path(placed).read_text() != frag:
        return f"{TOKEN_TABLE_ID} is not what tokens.json {version} makes; run token_table_build.py"
    return None


PALETTE_SPEC_ID = "s-14-palette-spec"


def palette_spec_stale(placed):
    """Call 14 (the fix pass after rounds 4 and 5, PR-S5): why the placed palette plate is not what tokens.json makes now,
    or None. It runs palette_spec_build.py's own build, as `--check` does: the fragment and its meta file must be what the
    tokens make, and the script must list no fault, so a token release that leaves the plate stale stops a strict build."""
    import importlib.util
    f = ROOT / "work/build/scripts/phase-3/palette_spec_build.py"
    try:
        spec = importlib.util.spec_from_file_location("oa_palette_spec_build", f)
        mod = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(mod)
        frag, meta = mod.build()
    except SystemExit as ex:
        return f"{PALETTE_SPEC_ID}: palette_spec_build.py stopped ({ex})"
    except Exception as ex:
        return f"{PALETTE_SPEC_ID}: palette_spec_build.py could not run ({type(ex).__name__}: {ex})"
    p = Path(placed) if placed else None
    stale = []
    if not p or not p.exists() or p.read_text() != frag:
        stale.append(f"{PALETTE_SPEC_ID}.html")
    pm = p.with_name(f"{PALETTE_SPEC_ID}.meta.json") if p else None
    if not pm or not pm.exists() or pm.read_text() != meta:
        stale.append(f"{PALETTE_SPEC_ID}.meta.json")
    if stale:
        return f"{PALETTE_SPEC_ID} is not what tokens.json {mod.RELEASE} makes ({' and '.join(stale)}); run palette_spec_build.py"
    if mod.FAULTS:
        return f"{PALETTE_SPEC_ID}: palette_spec_build.py lists {len(mod.FAULTS)} fault(s), first: {mod.FAULTS[0]}"
    return None


def write_kit_share(path, pp, built):
    """Call 14 (PR-S11): record chapter 14's share per plate where the chart kit reads it, only when the share or the
    plates still to come change. A build that changes neither leaves the file, and the time of the build that set its
    figures, alone, so a build never dirties the repository for its time alone. Returns True when it wrote."""
    want = {"per_plate": pp["per_plate"], "plates_to_come": pp["plates_to_come"]}
    try:
        have = json.loads(Path(path).read_text())
        if {k: have.get(k) for k in want} == want and have.get("built"):
            return False
    except (OSError, ValueError):
        pass
    Path(path).write_text(json.dumps(dict(want, built=built, about="Written by guide_build.py from its weight report; "
                                          "oa-chart.mjs build prints per_plate on each spec's weight line. Never edit by hand."),
                                     indent=1, ensure_ascii=False) + "\n")
    return True


def downloads_block(items, tokens, ctx, where):
    """Round 1 (DR-214): a rule's downloads. "tokens.css" is a button for the colophon's copy, which the shell starts where
    the reader is; "tokens.json" is the page's one copy of that file, placed here once, and a button for it anywhere else."""
    btns = []
    for it in as_list(items):
        if it == "tokens.css" and tokens.final:
            btns.append(f'<a class="btn" href="#tokens-download" data-oa-download="tokens-download">{tokens.css_words}</a>')
        elif it == "tokens.json" and tokens.final:
            once = ctx.setdefault("once", {})
            if once.get("json"):
                btns.append(f'<a class="btn" href="#tokens-json-download" data-oa-download="tokens-json-download">{once["json"]}</a>')
            else:
                link = tokens.json_link()
                if link:
                    once["json"] = re.search(r'data-oa-file-words="([^"]+)"', link).group(1)
                    btns.append(link)
        else:
            R.warn(where, f"\"downloads\" names {it!r}; the page offers tokens.css and tokens.json (DR-214)")
    return f'<div class="downloads"><p class="label">Downloads</p><p class="btn-row">{"".join(btns)}</p></div>' if btns else ""


def status_line(sid, initial="", cls="status"):
    """A status line for Copy and its kin (F-7, Rules 11.14 and 11.17): the words, after the success mark or the error
    mark, which the shell's script shows with its result. Both marks are 16 px utility drawings, hidden until used."""
    mark = lambda k, name: (f'<svg class="st-mark st-{k}" viewBox="0 0 16 16" width="16" height="16" aria-hidden="true" focusable="false" '
                            f'data-icon="U-{name}" data-icon-family="utility" hidden><use href="#oa-sym-u-{name}-16px"/></svg>')
    return f'<p class="{cls}" role="status" id="{sid}">{mark("ok", "success")}{mark("err", "error")}<span class="st-t">{initial}</span></p>'
FILES_NOTE = "Download buttons arrive with the asset package. Until then, ask the editor for any file listed here."   # D2-252
LATER = "Coming later"   # CP-S3


def chapnav(i, order, ctx):
    nums = order
    prev_ = nums[i - 1] if i > 0 else None
    next_ = nums[i + 1] if i < len(nums) - 1 else None
    out = ['<div class="chapnav">']
    if prev_:
        out.append(f'<a href="#{CHAPTER[prev_][1]}" rel="prev"><span class="chapnav-k">Previous</span> <span class="n">{prev_}</span> {e(ctx["names"].get(prev_, CHAPTER[prev_][2]))}</a>')
    if next_:
        out.append(f'<a href="#{CHAPTER[next_][1]}" rel="next"><span class="chapnav-k">Next</span> <span class="n">{next_}</span> {e(ctx["names"].get(next_, CHAPTER[next_][2]))}</a>')
    elif ctx.get("has_proofs"):
        out.append(f'<a href="#proofs" rel="next"><span class="chapnav-k">Next</span> Appendix: {e(ctx.get("appendix_title", APPENDIX_TITLE))}</a>')
    out.append('<a class="to-contents" href="#contents">Back to contents</a></div>')
    return "".join(out)


TYPE_PARTS = ("font-family", "font-style", "font-weight", "font-size", "line-height", "letter-spacing", "text-transform", "font-variant-numeric")


class TokenCSS:
    """tokens.css read as data, so each chapter's For builders block shows exactly what tokens.css holds (RP-M3)."""

    def __init__(self, text):
        self.text = text or ""
        self.decl = {}
        root = re.search(r":root\s*\{(.*?)\n\}", self.text, re.S)
        if root:
            for m in re.finditer(r"(--oa-[a-z0-9-]+)\s*:\s*([^;]+);", root.group(1)):
                self.decl[m.group(1)] = m.group(2).strip()
        self.surfaces = []
        for m in re.finditer(r"(\.oa-surface-[a-z]+)\s*\{(.*?)\n\}", self.text, re.S):
            body = re.sub(r"/\*.*?\*/", "", m.group(2), flags=re.S)
            self.surfaces.append((m.group(1), [x.strip() for x in body.splitlines() if x.strip()]))
        rm = re.search(r"@media \(prefers-reduced-motion: reduce\)\s*\{\s*:root\s*\{(.*?)\}", self.text, re.S)
        self.reduced = re.findall(r"(--oa-[a-z0-9-]+)\s*:\s*([^;]+);", rm.group(1)) if rm else []

    def closure(self, names):
        have, todo = set(), list(names)
        while todo:
            n = todo.pop()
            if n in have or n not in self.decl:
                continue
            have.add(n)
            todo += re.findall(r"var\((--oa-[a-z0-9-]+)", self.decl[n])
        return [n for n in self.decl if n in have]   # in tokens.css order

    def block(self, names, num, targets=()):
        """Round 2 (call 6, PP-M2): the chapter's properties as tokens.css holds them, for reading. The block names what the
        chapter's rules name, each short name's light and dark targets, and every property those read. It holds no themes
        and no surface classes, and says so, so no reader takes it for tokens.css (D2-266 as amended in round 2)."""
        deps = set(names) | set(targets)
        # a type style brings all its parts, tracking and case included, not only the ones its shorthand reads
        for n in names:
            if re.fullmatch(r"--oa-type-[a-z-]+", n) and n in self.decl and "var(" in self.decl[n]:
                deps.update(f"{n}-{part}" for part in TYPE_PARTS if f"{n}-{part}" in self.decl)
        order = self.closure(deps)
        lines = [f"/* As tokens.css holds them: the custom properties chapter {num} names,",
                 "   and every property they read. This block holds no themes and no",
                 "   surface classes, so it cannot stand in for tokens.css. Link tokens.css,",
                 "   the one source, before your own styles. With it linked, the theme sets",
                 "   the page's ground and the body takes no surface class. */",
                 ":root {"]
        lines += [f"  {n}: {self.decl[n]};" for n in order] + ["}"]
        keep = set(order)
        red = [(n, v.strip()) for n, v in self.reduced if n in keep]
        if red:
            lines += ["", "@media (prefers-reduced-motion: reduce) {", "  :root {"] + [f"    {n}: {v};" for n, v in red] + ["  }", "}"]
        return "\n".join(lines), len(order)


def planned_attr(data):
    """Phase 3, round 1: a chapter built over several rounds names the rule numbers its plan file fixes for later rounds
    (chapter 14's planned_rules, written by phase3_ch14_build.py from the plan file), so guide_check.js reads a citation of
    one as planned, printed unlinked until its round builds it, and still fails a citation of a number outside the plan."""
    pr = [str(x) for x in ((data or {}).get("planned_rules") or []) if RULE_ID.match(str(x))]
    return f' data-oa-planned="{e(" ".join(pr))}"' if pr else ""


def chapter_groups(data, rules, num, where):
    """Validate the chapter's "groups" (shell notes, section 0). Returns the groups in rule order, keyed by the rule
    each opens, and each rule's group."""
    raw = (data or {}).get("groups")
    if not raw:
        return [], {}
    if not isinstance(raw, list):
        R.warn(where, '"groups" is not a list; it is ignored')
        return [], {}
    ids = [str(r.get("id")) for r in rules if isinstance(r, dict)]
    found = []
    for g in raw:
        if not isinstance(g, dict):
            R.warn(where, f"a group is not an object: {str(g)[:60]!r}")
            continue
        br = str(g.get("before_rule") or "")
        if br not in ids:
            R.warn(where, f"group {g.get('number')!r} opens before rule {br or '(none)'}, which this chapter does not have")
            continue
        if any(str(x["before_rule"]) == br for x in found):
            R.warn(where, f"two groups open before rule {br}; the first wins")
            continue
        if not str(g.get("title") or "").strip():
            R.warn(where, f"group {g.get('number')!r} has no title")
        if not str(g.get("line") or "").strip():
            R.warn(where, f"group {g.get('number')!r} has no line")
        found.append(g)
    found.sort(key=lambda g: ids.index(str(g["before_rule"])))
    if found and str(found[0]["before_rule"]) != ids[0]:
        R.warn(where, f"the first group opens before rule {found[0]['before_rule']}, so the rules ahead of it sit outside any group")
    nums = [g.get("number") for g in found]
    # Phase 3, round 1: a chapter built over several rounds (planned_rules) keeps its plan's group numbers, so they need
    # only rise in rule order until every group is built
    partial = bool((data or {}).get("planned_rules"))
    if (nums != list(range(1, len(found) + 1)) and not partial) or (partial and (nums != sorted(nums) or len(set(nums)) != len(nums))):
        R.warn(where, f"group numbers run {nums}; write 1, 2, 3 in rule order")
    member, cur = {}, None
    starts = {str(g["before_rule"]): g for g in found}
    for rid in ids:
        cur = starts.get(rid, cur)
        member[rid] = cur
    return found, member


def group_id(num, g):
    return f"group-{num}-{g.get('number')}"


def chapter_plate_css(data, cid, where):
    """D3-480 (Phase 3, round 1 fix pass): "plate_css" in a chapter file is CSS every plate of the chapter shares, printed
    once at the head of the chapter's section and scoped as each fragment's own style is (scope_styles), so :scope is each
    stage of the chapter. The fragment checks read it: colors only through var(--oa-...), no em dash. The weight report
    counts it with the chapter, since it sits in the chapter's section."""
    css = (data or {}).get("plate_css")
    if not css:
        return ""
    if not isinstance(css, str):
        R.warn(where, "\"plate_css\" is not one CSS string; ignored")
        return ""
    if "</" in css:
        R.warn(where, "\"plate_css\" holds markup; ignored")
        return ""
    if "\u2014" in css:
        R.warn(where, "\"plate_css\" holds an em dash (DR-79)")
    bare = re.sub(r"var\((?:[^()]|\([^()]*\))*\)", "", css)
    bare = re.sub(r"data:[^\"')\s]+", "", bare)
    lits = re.findall(r"(?<![\w&])#(?:[0-9a-fA-F]{8}|[0-9a-fA-F]{6}|[0-9a-fA-F]{3})\b(?![\w-])|\brgba?\(|\bhsla?\(", bare)
    if lits:
        R.warn(where, f"\"plate_css\": {len(lits)} literal color value(s) ({', '.join(sorted(set(lits))[:4])}); use var(--oa-...) from tokens.css")
    why = brace_fault(css)
    if why:
        # call 14 (PR-S2): the chapter's block is scoped as a plate's style is, so a stray brace would reach the whole page
        R.warn(where, f"\"plate_css\": its braces do not balance ({why}); the rules after a stray brace would reach the whole page (PR-S2)")
    return f'<style data-plate-css>@scope (#{cid} [data-specimen]) {{\n{css}\n}}</style>'


def render_chapter(num, data, specs, tokens, ctx, amp_svg, idx, order, demo=False):
    _, cid, cname, part, line = CHAPTER[num]
    where = f"chapter {num}"
    placeholder = data is None or demo
    if data is not None and not demo:
        if str(data.get("number", "")).zfill(2) != num:
            R.warn(where, f"\"number\" is {data.get('number')!r}, expected \"{num}\"")
        if data.get("anchor") != cid and not (data.get("_legacy_file") and data.get("anchor") == LEGACY_FILE.get(num)):
            R.warn(where, f"\"anchor\" is {data.get('anchor')!r}; the architecture map fixes it as \"{cid}\"")
        cname = data.get("title") or cname
        line = data.get("instruction") or line
        if not data.get("instruction"):
            R.warn(where, "no instruction line; the map's draft line is shown")
    alias = f'<span id="{ALIASES[cid]}" class="alias" aria-hidden="true"></span>' if cid in ALIASES else ""
    loc = (f'<p class="loc-line"><a href="#part-{part}">{e(PART_NAME[part])}</a> <span aria-hidden="true">·</span> '
           f'Chapter {num} of 28</p>')
    head = (f'<div class="ch-head">{loc}'
            f'<h2 class="ch-title" id="{cid}-h"><span class="n">{num}</span> <span class="t">{plain(cname)}</span></h2>'
            f'<p class="return" hidden></p><p class="instr">{inline(line)}</p>')
    rules = [r for r in ((data or {}).get("rules") or []) if isinstance(r, dict)]
    groups, member = chapter_groups(data, rules, num, where) if not placeholder else ([], {})
    out = [f'<section class="chapter{" chapter--placeholder" if placeholder else ""}{" chapter--grouped" if groups else ""}" id="{cid}" data-track="chapter" '
           f'data-part="{part}" data-label="{num} {plain(cname)}" data-chapter="{num}"{planned_attr(data)}>{alias}']
    if not placeholder:
        out.append(chapter_plate_css(data, cid, where))
    if placeholder:
        out.append(head + "</div>")
        out.append(f'<div class="pending-note"><p class="label">In progress</p><p>The {OWNER.get(num, "maker")} is writing this chapter. '
                   f'Its file will be <code>work/build/guide/chapters/{num}-{cid}.json</code>; until it lands, this placeholder keeps the '
                   f'chapter&#8217;s anchor, number and contents entry.'
                   + (' Below it, the shell&#8217;s sample rules show every template block (<code>--demo</code>).' if demo else '') + '</p></div>')
        if not demo:
            out.append(chapnav(idx, order, ctx) + "</section>")
            return "".join(out)
        rules = [r for r in ((data or {}).get("rules") or []) if isinstance(r, dict)]
        intro_html = ""
    else:
        intro_html = paras(data.get("intro"), dict(ctx, self_chapter=num), "intro")
        # BC S18: the chapter's own basis, stated once after its introduction
        if data.get("basis"):
            intro_html += basis_tag(data.get("basis")).replace('<p class="basis', '<p class="basis basis--chapter', 1)
        if len(data.get("intro") or []) > 2:
            R.warn(where, "intro has more than two paragraphs (content contract: at most two short paragraphs)")
    cctx = dict(ctx, self_chapter=num, chapter_basis=(data or {}).get("basis") if not placeholder else None)
    # D2-965, D2-1134: the opener figure, under the intro and before the rule index
    opener_html = ""
    op = None if placeholder else (data or {}).get("opener")
    if op is not None:
        sid, cap = (op, None) if isinstance(op, str) else ((op.get("specimen"), op.get("caption")) if isinstance(op, dict) else (None, None))
        if not sid:
            R.warn(where, "\"opener\" names no specimen: write \"opener\": \"s-NN-...\"")
        elif num < OPENER_FROM:
            R.warn(where, f"\"opener\" names {sid}, but chapters 01 to 08 open with words alone (D2-1134)")
        else:
            w = specs.meta(sid).get("width_px")
            if isinstance(w, (int, float)) and w > OPENER_MAX_PX:
                R.warn(where, f"the opener {sid} is {w:g} px wide; an opener fits the column at true size, {OPENER_MAX_PX} px at most on a 360 px screen, or flows with it")
            opener_html = plate("opener", sid, cap, specs, cctx, where, frame_ctx=f"opening figure of chapter {num}")
            # call 3 (CD-S1): an opener reuses a drawing the chapter has, light, under 16 KB as placed
            if len(opener_html.encode()) > OPENER_MAX_BYTES:
                # DR-271: a byte allocation is reported, never failed; the page's 16 MB is the one fixed limit
                R.note(f"[{where}] the opener {sid} weighs {len(opener_html.encode()):,} bytes as placed, with its frame, over its "
                       f"{OPENER_MAX_BYTES:,} (16 KB), reported (DR-271)")
            if not str(specs.meta(sid).get("alt") or "").strip():
                R.warn(where, f"the opener {sid} has no alt in its manifest; say what a reader learns from it")
    seen = set()
    extras = (data or {}).get("extras") or []
    extras_by = {}
    for x in extras:
        if not isinstance(x, dict):
            R.warn(where, f"an extra is not an object: {str(x)[:60]!r}")
            continue
        extras_by.setdefault(str(x.get("after_rule") or ""), []).append(x)
    known_rules = {str(r.get("id")) for r in rules}
    for k in extras_by:
        if k and k not in known_rules:
            R.warn(where, f"an extra sits after rule {k}, which this chapter does not have")
    body = []
    toc = []

    head_extras = []

    def extra_plate(x, rid=None):
        """An extra in its frame; one with "contents": true (R5-2a, opt-in: 35 labeled extras in chapters 01 to 17 keep no line)
        also takes a line in the local contents, its label linked to its figure, inside its rule's group where it has one.
        D3-1888 (the design director's DD-G5, opt-in): an extra with no after_rule and "placement": "head" stands in the chapter's
        head, after the introduction and the opener and before the rule index, so a chapter's front door comes first."""
        to_head = not rid and x.get("placement") == "head"
        if x.get("placement") not in (None, "head") or (x.get("placement") == "head" and rid):
            R.warn(where, f"an extra's placement is {x.get('placement')!r}; only \"head\" is known, for an extra with no after_rule")
        if x.get("frame") not in (None, "none"):
            R.warn(where, f"an extra's frame is {x.get('frame')!r}; only \"none\" is known")
        (head_extras if to_head else body).append(plate("extra", x.get("specimen"), x.get("caption"), specs, cctx, where, label=x.get("label"),
                                                        contents=bool(x.get("contents")), bare=x.get("frame") == "none"))
        if x.get("contents"):
            if not x.get("specimen") or not str(x.get("label") or "").strip():
                R.warn(where, f"an extra with a contents line needs a specimen and a label: {str(x)[:80]!r}")
            else:
                toc.append((f"fig-{x['specimen']}", f"Extra {rid}" if rid else "Extra", html.unescape(str(x["label"]))))
    for x in extras_by.get("", []):
        extra_plate(x)
    all_tokens, all_files, rule_related = [], [], []
    starts = {str(g["before_rule"]): g for g in groups}
    # board 3, reply 8 (RP-14, A3): a chapter file's "group_heading_level": 3 prints its group heads as h3 headings, at its
    # rules' level under the chapter's h2 (chapter 14, from phase3_ch14_build.py); without it a group head is a paragraph
    gl = None if placeholder else (data or {}).get("group_heading_level")
    if gl not in (None, 3):
        R.warn(where, f"\"group_heading_level\" is {gl!r}; only 3 is known, the rules' own level")
    gtag = "h3" if gl == 3 else "p"
    for r in rules:
        r = normalize_rule(r)
        rid = str(r.get("id"))
        if rid in seen:
            R.warn(where, f"rule id {rid} appears twice")
        seen.add(rid)
        g = starts.get(rid)
        if g:
            gid = group_id(num, g)
            body.append(f'<div class="rule-group" id="{gid}" data-group="{e(str(g.get("number")))}">'
                        f'<{gtag} class="rg-head"><span class="rg-n"><span class="rg-w">Group</span> {e(str(g.get("number")))}</span> '
                        f'<span class="rg-t">{inline(g.get("title"))}</span></{gtag}><p class="return" hidden></p>'
                        f'{paras(g.get("line"), cctx, "rg-line")}</div>')
            toc.append((gid, "group", f'{g.get("number")} {g.get("title")}'))
        h, anchor, title = render_rule(num, r, specs, tokens, cctx, amp_svg, demo=demo)
        body.append(h)
        toc.append((anchor, f"Rule {rid}", title))
        for x in extras_by.get(rid, []):
            extra_plate(x, rid)
        for t in r.get("tokens") or []:
            all_tokens.append((t, rid))
        for sp in r.get("specs") or []:
            if isinstance(sp, dict) and sp.get("token"):
                all_tokens.append((sp["token"], rid))
        for f in r.get("files") or []:
            all_files.append((f, rid))
        for n in r.get("related") or []:
            rule_related.append((str(n).zfill(2), rid))
    if not placeholder and not rules:
        R.warn(where, "the chapter has no rules")
    after = []   # the closers, for the rule index
    # sources
    srcs = (data or {}).get("sources") or []
    if srcs:
        body.append('<div class="sources" id="%s-sources"><p class="label">Sources</p><ol class="src-list">%s</ol></div>'
                    % (cid, "".join(f"<li>{inline(x, cctx)}</li>" for x in srcs)))
        after.append((f"{cid}-sources", "Sources"))
    # closers
    closers = []
    # Specifications: one index of every token and file the chapter's rules name
    tok_rows = {}
    for t, rid in all_tokens:
        tok_rows.setdefault(css_name(t), {"tok": t, "rules": []})["rules"].append(rid)
    if tok_rows or (all_files and ship_files_quiet([f for f, _ in all_files], ctx)):
        rows = []
        for name, d in tok_rows.items():
            val = tokens.shown(d["tok"])
            rules_cell = ", ".join(f'<a class="xref" href="#rule-{x.replace(".", "-")}">Rule {x}</a>' for x in dict.fromkeys(d["rules"]))
            rows.append(f'<tr><th scope="row"><code>{break_code(name)}</code></th><td data-k="Value">{e(val) if val else ""}</td>'
                        f'<td data-k="Rules">{rules_cell}</td></tr>')
        table = ""
        if rows:
            table = (f'<div class="table-wrap" data-plate-scroll data-frame-name="Tokens named in chapter {num}"><table class="tok-table"><caption>Tokens named in this chapter, with the rules that use them</caption>'
                     '<thead><tr><th scope="col">Token</th><th scope="col">Value</th><th scope="col">Rules</th></tr></thead>'
                     f'<tbody>{"".join(rows)}</tbody></table></div>')
        flist = ""
        if all_files:
            # DT-M1: the same rule as each rule's list, quietly (each rule's own list has already said what it left out);
            # D2-252's note stays only where a listed file has no download yet
            keep_r = R.warnings[:], R.notes[:]
            items = ship_files([f for f, _ in all_files], where, ctx)
            R.warnings[:], R.notes[:] = keep_r
            if items:
                flist = ('<p class="label">Files</p><ul class="file-list">' + "".join(f"<li>{h}</li>" for _, h, _ in items) + "</ul>"
                         + (f'<p class="closer-note">{e(FILES_NOTE)}</p>' if any(n for _, _, n in items) else ""))
        closers.append(f'<div class="closer" id="{cid}-specs"><h3>Specifications</h3><p class="return" hidden></p>{table}{flist}</div>')
        toc.append((f"{cid}-specs", None, "Specifications"))
        after.append((f"{cid}-specs", "Specifications"))
    # Related chapters: the map's list with reasons, then any further chapter a rule cites
    rel = [(n, reason) for n, reason in ((d.get("chapter"), d.get("reason")) for d in (data or {}).get("related_chapters", []))] \
        if (data or {}).get("related_chapters") else list(RELATED_DEFAULT.get(num, []))
    listed = {str(n).zfill(2) for n, _ in rel}
    for n, rid in rule_related:
        if n not in listed and n != num and n in CHAPTER:
            rel.append((n, f"Cited in Rule {rid}."))
            listed.add(n)
    if rel:
        items = []
        for n, reason in rel:
            n = str(n).zfill(2)
            if n not in CHAPTER:
                R.warn(where, f"related_chapters names {n}, which is not a chapter")
                continue
            _, rcid, rname, _, _ = CHAPTER[n]
            rname = ctx["names"].get(n, rname)
            if n in ctx["present"]:
                items.append(f'<li><a class="xref" href="#{rcid}"><span class="n">{n}</span> {e(rname)}</a><span class="rel-why">{inline(reason)}</span></li>')
            else:
                items.append(f'<li><span class="later"><span class="n">{n}</span> {e(rname)}</span><span class="rel-why">{inline(reason)} '
                             f'<span class="later-note">{LATER}.</span></span></li>')
        closers.append(f'<div class="closer" id="{cid}-related"><h3>Related chapters</h3><p class="return" hidden></p><ul class="related">{"".join(items)}</ul></div>')
        toc.append((f"{cid}-related", None, "Related chapters"))
        after.append((f"{cid}-related", "Related chapters"))
    # For builders: tokens.css itself (RP-M3), the one route, and the chapter's custom properties for reading (round 2, call 6)
    if tok_rows:
        if tokens.final:
            # round 2 (call 6, PP-M1, PP-M2): tokens.css is the one route; the block is for reading and says it holds no themes
            targets = [full for n in tok_rows for _, _, full in (tokens.theme_values(n) or [])]
            block, n_props = tokens.tcss.block(list(tok_rows), num, targets)
            intro_p = ("<p>" + inline("Link tokens.css before your own styles. It is the one source for every token in this guide, and it holds the "
                                      "light and dark themes, so with it linked the theme sets the page's ground and the body takes no surface class. "
                                      "Use a surface class only on a block that must keep one ground in both themes (Rule 26.6).", ctx) + "</p>"
                       f"<p>The block below shows, as tokens.css holds them, the {n_props} custom properties this chapter names and the ones "
                       f"they read. It holds no themes and no surface classes, so it cannot stand in for tokens.css.</p>")
            # Round 2 (November 10, 2026): the page carries tokens.css as a download once, in the colophon; each chapter's
            # button is a link to it, which the shell's script turns into the download (without script, it lands there)
            dl = f'<a class="btn" href="#tokens-download" data-oa-download="tokens-download">{tokens.css_words}</a>'
        else:
            css_lines = []
            for name, d in tok_rows.items():
                val = tokens.value(d["tok"])
                css_lines.append(f"  {name}: {val};" if val else f"  /* {name} */")
            block = "/* Provisional: tokens.css was not there when this page was built. */\n:root {\n" + "\n".join(css_lines) + "\n}"
            intro_p = "<p>Every custom property this chapter names. tokens.css replaces this block when it lands.</p>"
            dl = ""
        closers.append(f'<div class="closer" id="{cid}-builders"><h3>For builders</h3><p class="return" hidden></p>{intro_p}'
                       f'<p class="btn-row">{dl}<button type="button" class="btn btn--quiet copy" data-copy-from="{cid}-css">Copy this chapter&#8217;s properties</button></p>'
                       + status_line(f"{cid}-copy-status", "Nothing copied yet.") +
                       f'<pre class="code" id="{cid}-css" data-plate-scroll data-frame-name="CSS for chapter {num}"><code>{e(block)}</code></pre></div>')
        toc.append((f"{cid}-builders", None, "For builders"))
        after.append((f"{cid}-builders", "For builders"))
    # The rule index, after the intro, in a chapter with groups (C-S11, CP-S1)
    index_html = ""
    if groups:
        lis, cur = [], None
        loose = [t for t in toc if t[1] and t[1].startswith("Rule ") and member.get(t[1][5:]) is None]
        if loose:
            lis.append('<li class="ri-group"><ul class="ri-rules">' + "".join(
                f'<li><a href="#{a}"><span class="toc-rid">{e(l[5:])}</span> {inline(t)}</a></li>' for a, l, t in loose) + "</ul></li>")
        for g in groups:
            gid = group_id(num, g)
            mine = [t for t in toc if t[1] and t[1].startswith("Rule ") and member.get(t[1][5:]) is g]
            lis.append(f'<li class="ri-group"><a class="ri-g" href="#{gid}"><span class="rg-n">{e(str(g.get("number")))}</span> '
                       f'<span class="t">{inline(g.get("title"))}</span></a><ul class="ri-rules">'
                       + "".join(f'<li><a href="#{a}"><span class="toc-rid">{e(l[5:])}</span> {inline(t)}</a></li>' for a, l, t in mine)
                       + "</ul></li>")
        tail = ""
        if after:
            tail = ('<p class="ri-after"><span class="ri-after-k">After the rules</span> '
                    + ", ".join(f'<a href="#{a}">{e(t)}</a>' for a, t in after) + "</p>")
        index_html = (f'<div class="rule-index"><p class="label" id="{cid}-index-t">Rules in this chapter, by group</p>'
                      f'<ol class="ri-groups" aria-labelledby="{cid}-index-t">{"".join(lis)}</ol>{tail}</div>')
    if not placeholder:
        out.append(head + intro_html + opener_html + "".join(head_extras) + index_html + "</div>")
    if toc:
        items = []
        # CD ST-S1, BC S19 (Phase 3 round 1 fix pass): in a chapter with groups, each group holds its own rules in a list
        # under it; the shell's script closes every group but the one in view and keeps the current rule in view. With
        # scripts off every group stays open.
        open_group = None
        for a, lbl, t in toc:
            extra = bool(lbl) and (lbl == "Extra" or lbl.startswith("Extra "))
            item = (f'<li class="toc-extra"><a href="#{a}">{e(t)}</a></li>' if extra else
                    f'<li><a href="#{a}">' + (f'<span class="toc-rid">{e(lbl)}</span> ' if lbl else "") + f"{inline(t)}</a></li>")
            if extra and open_group is not None and member.get(lbl[6:]) is not None:
                items.append(item)
            elif lbl == "group":
                if open_group is not None:
                    items.append("</ul></li>")
                items.append(f'<li class="toc-group"><a href="#{a}">{inline(t)}</a><ul class="toc-rules">')
                open_group = a
            elif open_group is not None and lbl and lbl.startswith("Rule ") and member.get(lbl[5:]) is not None:
                items.append(item)
            else:
                if open_group is not None:
                    items.append("</ul></li>")
                    open_group = None
                items.append(item)
        if open_group is not None:
            items.append("</ul></li>")
        out.append(f'<div class="local-toc"{" data-groups" if groups else ""}><p class="local-toc-title" id="{cid}-toc-t">In this chapter</p>'
                   f'<ul aria-labelledby="{cid}-toc-t">{"".join(items)}</ul></div>')
    out.append('<div class="ch-body">' + "".join(body) + "".join(closers) + "</div>")
    out.append(chapnav(idx, order, ctx) + "</section>")
    return "".join(out)


def chapter_span(nums):
    """["01", ..., "08", "11"] -> "Chapters 01 to 08 and 11": runs of consecutive chapters as ranges, joined in words."""
    runs = []
    for n in sorted(nums):
        if runs and int(n) == int(runs[-1][-1]) + 1:
            runs[-1].append(n)
        else:
            runs.append([n])
    parts = [f"{r[0]} to {r[-1]}" if len(r) > 2 else (f"{r[0]} and {r[1]}" if len(r) == 2 else r[0]) for r in runs]
    words = parts[0] if len(parts) == 1 else ", ".join(parts[:-1]) + " and " + parts[-1]
    return ("Chapters " if len(nums) > 1 else "Chapter ") + words


def contents_section(present, has_proofs, ctx):
    out = ['<section class="contents" id="contents" data-track="front" data-label="Contents"><div class="ch-head">',
           '<h2 id="contents-h" class="front-title">Contents</h2><p class="return" hidden></p>', f'<p class="instr">{e(FRONT_CONTENTS)}</p></div>']
    # Gate 2 (D2-1698): the front page that follows, as the contents' first entry, with its own instruction line
    if ctx.get("start"):
        st = ctx["start"]
        out.append(f'<div class="toc-start"><a href="#start"><span class="t">{no_links(inline(st["title"]))}</span></a><p>{no_links(inline(st["instr"]))}</p></div>')
    out.append('<div class="toc-parts">')
    for slug, name, desc in PARTS:
        chs = [c for c in CHAPTERS if c[3] == slug]
        built = any(c[0] in present for c in chs)
        # C-S16: a link and plain text take the same box, so the part labels line up
        head = f'<a class="toc-part-k" href="#part-{slug}">{e(name)}</a>' if built else f'<span class="toc-part-k">{e(name)}</span>'
        status = "" if built else f'<span class="later-note">{LATER}</span>'
        out.append(f'<div class="toc-part{"" if built else " toc-part--later"}"><h3 class="toc-part-h">{head}</h3>{status}<ol class="toc-list">')
        for num, cid, cname, _, line in chs:
            if num in present:
                out.append(f'<li><a href="#{cid}"><span class="n">{num}</span> <span class="t">{e(ctx["names"].get(num, cname))}</span></a>'
                           f'<p>{inline(ctx["lines"].get(num, line))}</p></li>')   # C-S9: the chapter file's own line
            else:
                out.append(f'<li class="toc-later"><span class="toc-name"><span class="n">{num}</span> <span class="t">{e(cname)}</span></span></li>')
        out.append("</ol></div>")
    if has_proofs:
        out.append(f'<div class="toc-part"><h3 class="toc-part-h"><a class="toc-part-k" href="#proofs">Appendix</a></h3><ol class="toc-list toc-list--plain">'
                   f'<li><a href="#proofs"><span class="t">{e(ctx.get("appendix_title", APPENDIX_TITLE))}</span></a><p>{inline(ctx.get("appendix_line") or APPENDIX_LINE)}</p></li></ol></div>')
    out.append("</div></section>")
    return "".join(out)


def part_section(slug, name, desc, present, ctx):
    """A part opener lists every chapter of its part: the chapters in the page as links with their instruction lines,
    the rest as text marked "Coming later" (chapters 09, 10 and 12 while chapter 11 opens the Symbols part)."""
    alias = f'<span id="{PART_ANCHOR_ALIAS[slug]}" class="alias" aria-hidden="true"></span>' if slug in PART_ANCHOR_ALIAS else ""
    items = []
    for num, cid, cname, cpart, line in CHAPTERS:
        if cpart != slug:
            continue
        if num in present:
            items.append(f'<li><a href="#{cid}"><span class="n">{num}</span> <span class="t">{e(ctx["names"].get(num, cname))}</span></a>'
                         f'<p>{inline(ctx["lines"].get(num, line))}</p></li>')
        else:
            items.append(f'<li class="part-later"><span class="part-name"><span class="n">{num}</span> <span class="t">{e(cname)}</span></span>'
                         f'<p><span class="later-note">{LATER}</span></p></li>')
    return (f'<section class="part" id="part-{slug}" data-track="part" data-part="{slug}" data-label="Part: {e(name)}">{alias}'
            f'<div class="part-inner oa-surface-charcoal"><h2 id="part-{slug}-h" class="part-title"><span class="lbl">Part</span> {e(name)}</h2>'
            f'<p class="return" hidden></p><p class="instr">{e(desc)}</p><ol class="part-list">{"".join(items)}</ol></div></section>')


def proofs_section(chap_dir, specs, ctx):
    ids = [x for x in specs.manifest if x.startswith("s-proofs-")]
    ids += [x for x in specs.files if x.startswith("s-proofs-") and x not in ids]
    pj = chap_dir / "proofs.json"
    conf = {}
    if pj.exists():
        try:
            conf = json.loads(pj.read_text())
        except Exception as ex:
            R.warn("proofs.json", f"does not parse: {ex}")
    if not ids and not conf:
        return "", False
    title = conf.get("title") or APPENDIX_TITLE
    if html.unescape(str(title)).strip() != APPENDIX_TITLE:
        R.warn("proofs.json", f"the appendix is titled {title!r}; D2-328 names it \"{APPENDIX_TITLE}\"")
    ctx["appendix_title"] = title
    last = ctx["order"][-1]
    out = [f'<section class="appendix" id="proofs" data-track="appendix" data-part="appendix" data-label="Appendix: {plain(title)}">',
           f'<div class="ch-head"><p class="loc-line">After chapter {last}</p>',   # CD-S4: "Appendix" now stands in the title's number place
           # CD-S4 (Gate 2 fix pass): the chapter opener form, "Appendix" in the number's place, the title at the section size
           f'<h2 id="proofs-h" class="ch-title"><span class="n">Appendix</span> <span class="t">{plain(title)}</span></h2><p class="return" hidden></p>',
           f'<p class="instr">{inline(conf.get("instruction") or APPENDIX_LINE, ctx)}</p>',
           paras(conf.get("intro"), ctx, "intro"), "</div><div class=\"ch-body\">"]
    groups = conf.get("groups")
    if not groups:
        items = conf.get("items") or [{"specimen": x} for x in ids]
        groups = [{"label": None, "items": items}]
    placed = set()
    for g in groups:
        if g.get("label"):
            gid = "proofs-" + re.sub(r"[^a-z0-9]+", "-", html.unescape(g["label"]).lower()).strip("-")
            out.append(f'<div class="proof-group" id="{gid}"><h3 class="proof-h">{inline(g["label"])}</h3><p class="return" hidden></p>{paras(g.get("text"), ctx)}')
        else:
            out.append('<div class="proof-group">')
        pair = g.get("pair") or len(g.get("items") or []) == 2
        out.append(f'<div class="proof-row{" proof-row--pair" if pair else ""}">')
        for it in g.get("items") or []:
            sid = it.get("specimen")
            placed.add(sid)
            meta = specs.meta(sid)
            cap = it.get("caption") or meta.get("caption") or meta.get("notes")
            out.append(plate("proof", sid, cap, specs, ctx, f"proofs {sid}", label=it.get("label") or meta.get("label"), frame_ctx=g.get("label")))
        out.append("</div></div>")
    for sid in ids:
        if sid not in placed:
            R.warn("proofs", f"{sid} is in a manifest but not in proofs.json, so it is not shown")
    out.append(f'<div class="chapnav"><a href="#{CHAPTER[last][1]}" rel="prev"><span class="chapnav-k">Previous</span> <span class="n">{last}</span> {e(ctx["names"].get(last, CHAPTER[last][2]))}</a>'
               '<a class="to-contents" href="#contents">Back to contents</a></div></div></section>')
    return "".join(out), True


# ---------------------------------------------------------------------------------------------------------------
# Gate 2 (November 11, 2026): the "Where to start" front page (D2-1698), the typefaces inside the page with their
# licenses (D2-1697), and the edition line in the editor's words (D2-1702)
# ---------------------------------------------------------------------------------------------------------------
class BuildStop(Exception):
    """A fault that stops the build: the page is not written, and the run exits 2."""


class FrontStop(BuildStop):
    """A fault the Gate 2 brief says stops the build: the front page's file breaks its schema, or a step's href matches
    no id on the page. The page is not written."""


class TokenVersionStop(BuildStop):
    """Apply 1 (FE6-25): a chapter prints a token version other than the one tokens.json carries. The page is not written."""


# the schema's route ids, in the page's order. Apply 1 (FE13-11, B15): a fourth route, for a writer, printed last, so the
# three approved routes keep their places
START_ROUTES = ("newcomer", "designer", "builder", "writer")
START_KEYS, ROUTE_KEYS, STEP_KEYS = {"title", "instr", "routes"}, {"id", "label", "lede", "steps"}, {"text", "href", "later"}
HREF = re.compile(r"#[A-Za-z][\w:.-]*")


def load_start(path):
    """where-to-start.json, held to the schema the Gate 2 brief fixes: {"title", "instr", "routes": [{"id", "label",
    "lede", "steps": [{"text", "href": "#anchor" | null, "later": bool}]}]}. A break in the schema stops the build."""
    where = Path(path).name
    try:
        d = json.loads(Path(path).read_text())
    except Exception as ex:
        raise FrontStop(f"{where} does not parse: {ex}")
    bad = []
    words = lambda v: isinstance(v, str) and v.strip()
    if not isinstance(d, dict) or set(d) != START_KEYS:
        bad.append(f"its keys are {sorted(d) if isinstance(d, dict) else type(d).__name__}; the schema has instr, routes and title")
    else:
        bad += [f"{k} has no words" for k in ("title", "instr") if not words(d[k])]
        routes = d["routes"] if isinstance(d["routes"], list) else []
        ids = [r.get("id") if isinstance(r, dict) else None for r in routes]
        if sorted(map(str, ids)) != sorted(START_ROUTES):
            bad.append(f"its route ids are {ids}; the schema has newcomer, designer, builder and writer, once each")
        for r in routes:
            if not isinstance(r, dict) or set(r) != ROUTE_KEYS:
                bad.append(f"a route's keys are {sorted(r) if isinstance(r, dict) else type(r).__name__}; the schema has id, label, lede and steps")
                continue
            bad += [f"route {r['id']}: {k} has no words" for k in ("label", "lede") if not words(r[k])]
            if not isinstance(r["steps"], list) or not r["steps"]:
                bad.append(f"route {r['id']}: steps is not a list of steps")
                continue
            for j, st in enumerate(r["steps"], 1):
                if not isinstance(st, dict) or set(st) != STEP_KEYS:
                    bad.append(f"route {r['id']}, step {j}: its keys are {sorted(st) if isinstance(st, dict) else type(st).__name__}; the schema has href, later and text")
                    continue
                if not words(st["text"]):
                    bad.append(f"route {r['id']}, step {j}: text has no words")
                if not isinstance(st["later"], bool):
                    bad.append(f"route {r['id']}, step {j}: later is {st['later']!r}, not true or false")
                if st["href"] is not None and not (isinstance(st["href"], str) and HREF.fullmatch(st["href"])):
                    bad.append(f"route {r['id']}, step {j}: href {st['href']!r} is neither \"#anchor\" nor null")
    if bad:
        raise FrontStop(f"{where} breaks the schema the Gate 2 brief fixes: " + "; ".join(bad))
    for r in d["routes"]:
        n = len(r["steps"])
        if not 4 <= n <= 7:
            R.warn(where, f"route {r['id']} has {n} steps; the brief asks for four to seven")
        for j, st in enumerate(r["steps"], 1):
            if st["later"] and st["href"]:
                R.note(f"{where}: route {r['id']}, step {j} is marked later, so it prints as text and its href {st['href']} is not a link")
            if not st["later"] and not st["href"]:
                R.warn(where, f"route {r['id']}, step {j} has no href and is not marked later, so it links nowhere")
    return d


def no_links(s):
    """A step or label sits inside one link of its own, so any link its words carry is dropped to its text."""
    return re.sub(r"</?a\b[^>]*>", "", s)


DEST = "<!--oa-dest {}-->"

# Gate 2 fix pass (call 7, CD-A1): the 24 px pillar row of Rule 09.1, as s-09-1-correct draws it on Charcoal: each icon
# beside its word, in order, one color, the 24 px fit at 1x and the master from 2x (Rule 09.3), the side bearings that
# set each word 8 px from its icon's ink, and the arrows hidden from screen readers
PILLAR_ROW = (("CL-019", "Explain", "0 -3px 0 -2px"), ("CL-020", "Track", "0 -1px 0 -2px"), ("CL-021", "Connect", "0 -2px 0 -2px"),
              ("CL-022", "Act", "0 -3px 0 -1px"))


def pillar_row_24(surface="charcoal"):
    items = "".join(
        f'<li class="prow-pi"><svg viewBox="0 0 24 24" width="24" height="24" class="prow-ic" aria-hidden="true" focusable="false" data-icon="{cid}" '
        f'data-icon-family="pillar" style="color:var(--oa-component-icon-ink-on-{surface});margin:{m}"><use class="oa-at-1x" href="#oa-sym-{cid.lower()}-24px"/>'
        f'<use class="oa-at-2x" href="#oa-sym-{cid.lower()}"/></svg><span class="prow-w">{w}</span></li>' for cid, w, m in PILLAR_ROW)
    return f'<ol class="prow" aria-label="The four pillars, in order">{items}</ol>'


# Gate 2 fix pass (call 7, CD-A1): the colophon closes with the footer sign-off of Rule 08.2, the lockmark at 24 px from its
# 24 px master, 12 px of space and the tagline, on one line at the left edge, in Newsprint on Charcoal, the lever in
# signature red
# Apply 3b (C1, DR-492; rulings R-A and R-B): the sign-off carries two drawings and shows one. The 24 px pixel master
# draws where a CSS pixel is one device pixel (sign-mark-px), and the smooth small master on every other screen and in
# print (sign-mark-s), by the shell's rule beside .sign-mark. Both are decoration beside the tagline, as the one was.
LOCKMARK_24 = ASSETS / "identity/lockmark/20261109_Lockmark-24px-Master-Outline.svg"
LOCKMARK_SMOOTH_SMALL = ASSETS / "identity/lockmark/20261229_Lockmark-Smooth-Small-Master.svg"


def sign_off():
    style = ("color:var(--oa-color-text-primary-on-charcoal);--amp:var(--oa-color-identity-signature-on-charcoal);"
             "--lever:var(--oa-color-identity-signature-on-charcoal);--link:var(--oa-color-palette-newsprint);--line:var(--oa-color-palette-newsprint)")
    mark = (svg_inline(LOCKMARK_24, cls="sign-mark sign-mark-px", width=24, height=24, style=style)
            + svg_inline(LOCKMARK_SMOOTH_SMALL, cls="sign-mark sign-mark-s", width=24, height=24, style=style))
    return (f'<p class="colophon-sign"><span class="sign-red" data-red="signature">{mark}</span>'
            f'<span class="sign-t">{e(LOCKED["tagline"])}</span></p>')


def start_section(d, ctx):
    """The "Where to start" front page, between the contents and the first part (D2-1698): the title and instruction
    line in the contents' head; a line of the routes as links; then each route
    with its head (name and lede) and its numbered steps. A step is one link, its words and then the place it opens,
    which the build reads from the page once it is assembled (DEST). A step marked later is quiet text, never a link:
    its words say it comes later. Each step's id lets the reader return to it from the page it opens (xref)."""
    routes = sorted(d["routes"], key=lambda r: START_ROUTES.index(r["id"]))
    out = [f'<section class="start" id="start" data-track="front" data-label="{plain(d["title"])}"><div class="ch-head">',
           f'<h2 id="start-h" class="front-title">{no_links(inline(d["title"]))}</h2><p class="return" hidden></p>',
           f'<p class="instr">{no_links(inline(d["instr"]))}</p>',
           # CD-A2: the routes' line is a line of underlined links, as Rule 18.5 sets for a link
           # R2: a space between the items is the only place a line breaks, after the dot each link carries
           '<ul class="route-index">' + " ".join(f'<li><a href="#start-{r["id"]}">{no_links(inline(r["label"]))}</a></li>' for r in routes) + "</ul>",
           '</div><div class="routes">']
    for r in routes:
        rid, label = r["id"], plain(r["label"])
        # CD-A1: each route's head on the part opener's Charcoal panel; the newcomer's ends on the 24 px pillar row, since
        # its first step is the pillars (Rule 09.4 allows the row)
        prow = pillar_row_24() if rid == "newcomer" else ""
        out.append(f'<div class="route" id="start-{rid}" data-route="{rid}"><div class="route-head oa-surface-charcoal">'
                   f'<h3 class="route-h" id="start-{rid}-h">{no_links(inline(r["label"]))}</h3>'
                   f'<p class="return" hidden></p><p class="route-lede">{no_links(inline(r["lede"]))}</p>{prow}</div><ol class="steps">')
        for j, st in enumerate(r["steps"], 1):
            sid = f"start-{rid}-{j}"
            text = no_links(inline(st["text"]))
            if st["later"] or not st["href"]:
                out.append(f'<li class="route-step route-step--later" id="{sid}" data-later>'
                           f'<span class="step-n" aria-hidden="true">{j}</span><p class="step-t">{text}</p></li>')
            else:
                out.append(f'<li class="route-step" id="{sid}" data-return-label="step {j} of {label}">'
                           f'<span class="step-n" aria-hidden="true">{j}</span>'
                           f'<a class="xref step-go" href="{e(st["href"])}"><span class="step-t">{text}</span>'
                           f'<span class="step-to">{DEST.format(st["href"])}</span></a></li>')
        out.append("</ol></div>")
    out.append("</div></section>")
    return "".join(out)


SECTION_OPEN = re.compile(r'<(?:section|footer) class="(chapter|part|contents|appendix|start|cover|colophon)[^"]*" id="([^"]+)"')
BLOCK_OPEN = re.compile(r'<div class="(rule|closer|rule-group)[^"]*" id="([^"]+)"')


def resolve_start(page, d, ctx):
    """Every step's href must match an id on the assembled page, or the build stops (the Gate 2 brief). Each match
    fills the step's line that says where it leads: a rule, a chapter, a part, the appendix or the colophon."""
    ids = set(re.findall(r'\sid="([^"]+)"', page))
    missing = []
    for r in d["routes"]:
        for j, st in enumerate(r["steps"], 1):
            if st["later"] or not st["href"]:
                continue
            tid = st["href"][1:]
            if tid not in ids:
                missing.append(f"route {r['id']}, step {j}: {st['href']}")
                continue
            pos = page.find(f' id="{tid}"')
            end = pos + len(tid) + 6   # the opening tag that carries the id may itself be the section or the rule
            secs = [m for m in SECTION_OPEN.finditer(page, 0, end) if m.start() <= pos]
            kind, sec_id = (secs[-1].group(1), secs[-1].group(2)) if secs else ("page", "")
            words = None
            if kind == "chapter":
                num = next(c[0] for c in CHAPTER.values() if c[1] == sec_id)
                name = e(ctx["names"].get(num, CHAPTER[num][2]))
                blocks = [m for m in BLOCK_OPEN.finditer(page, secs[-1].start(), end) if m.start() <= pos]
                rule = blocks[-1] if blocks and blocks[-1].group(1) == "rule" else None
                m = rule and re.fullmatch(r"rule-(\d{2})-(\d{1,3})", rule.group(2))
                words = (f"Rule {m.group(1)}.{m.group(2)}" if m else f"Chapter {num}", name)
            elif kind == "appendix":
                words = ("Appendix", e(ctx.get("appendix_title", APPENDIX_TITLE)))
            elif kind == "part":
                words = ("Part", e(PART_NAME.get(sec_id[5:], "")))
            else:
                words = ({"contents": "Contents", "colophon": "Colophon", "cover": "Cover", "start": "Where to start"}.get(kind, ""), None)
            # R1 (the creative director's rescore): each part of the line is underlined alone, with the dot and the spaces
            # outside the underline, and the name's last two words held together, so no word stands alone on a line
            tail = re.sub(r" (\S+)$", "\u00a0\\1", words[1]) if words[1] else None
            head = words[0].replace(" ", "\u00a0")   # "Rule 26.8" and "Chapter 05" never break
            line = f'<span class="u">{head}</span>' + (f' <span aria-hidden="true">·</span> <span class="u">{tail}</span>' if tail else "")
            page = page.replace(DEST.format(st["href"]), line)
    if missing:
        raise FrontStop("the \"Where to start\" page links to " + str(len(missing)) + " id(s) the page does not hold: " + "; ".join(missing))
    return page


NUM_WORDS = {1: "one", 2: "two", 3: "three", 4: "four", 5: "five", 6: "six", 7: "seven", 8: "eight", 9: "nine"}


def load_edition():
    """The edition line, the colophon's Type row and the license titles, in the editor's words (edition.json). A build
    without the file keeps the draft wording it had before Gate 2."""
    if not EDITION_JSON.exists():
        return None
    try:
        return json.loads(EDITION_JSON.read_text())
    except Exception as ex:
        R.warn("edition.json", f"does not parse ({ex}); the draft wording stands")
        return None


class Fonts:
    """The guide's three typefaces inside the page (D2-1697): one @font-face per file in the font manifest, each a data
    URL of the file exactly as Google Fonts served it, with its unicode range and the weights Google declares for it.
    Google's stylesheet gives each weight its own rule pointing at the same variable file; one rule over the declared
    range draws every weight the page asks for the same way, and carries each file once. A file that no longer matches
    its manifest row is a warning, and the page then links Google Fonts as before."""

    def __init__(self, enabled=True):
        self.ok, self.css, self.rows, self.families, self.texts, self.bytes = False, "", [], {}, {}, 0
        if not enabled:   # a fixture build over test chapters keeps the link it always had
            return
        if not FONT_MANIFEST.exists():
            R.warn("fonts", f"no {FONT_MANIFEST.name}; run fonts_fetch.py. The page links Google Fonts until then")
            return
        import hashlib
        m = json.loads(FONT_MANIFEST.read_text())
        rules = []
        for row in m["files"]:
            p = FONTS_DIR / row["file"]
            b = p.read_bytes() if p.exists() else b""
            if hashlib.sha256(b).hexdigest() != row["sha256"]:
                R.warn("fonts", f"{row['file']} is missing or differs from its manifest row; the page links Google Fonts. Run fonts_fetch.py --check")
                return
            ws = sorted(row["weights"])
            weight = f"{ws[0]} {ws[-1]}" if ws[0] != ws[-1] else str(ws[0])
            rules.append(f"/* {row['family']} {row['style']}, {row['subset']}: {row['file']}, {row['bytes']:,} bytes, from {row['url']} */\n"
                         f"@font-face {{ font-family: '{row['family']}'; font-style: {row['style']}; font-weight: {weight}; font-display: {row['display']}; "
                         f"src: url(data:font/woff2;base64,{base64.b64encode(b).decode()}) format('woff2'); unicode-range: {row['unicode_range']}; }}")
            self.bytes += row["bytes"]
        for fam, f in m["families"].items():
            self.texts[fam] = (FONTS_DIR / f["ofl"]["file"]).read_text()
        self.rows, self.families, self.ok = m["files"], m["families"], True
        self.css = ("/* The guide's typefaces, unmodified Google Fonts files under the SIL Open Font License 1.1; licenses in the colophon. "
                    "Manifest: work/build/assets/fonts/20261111_Font-Manifest.json */\n" + "\n".join(rules))

    def head(self):
        if self.ok:
            return f'<style id="oa-fonts">\n{self.css}\n</style>'
        return ('<link rel="preconnect" href="https://fonts.googleapis.com">\n<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>\n'
                '<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Inter+Tight:wght@600;700;800&amp;family=Inter:wght@400;500;600;700'
                '&amp;family=Lora:ital,wght@1,400;1,500&amp;display=swap">')


LICENSE_ORDER = ("Inter Tight", "Inter", "Lora")   # the order the Type row names them
OFL_RULE = re.compile(r"^-{3,}$")


def license_text(txt):
    """An OFL.txt as the page prints it, every word in place: each paragraph of the file is a paragraph, its hard line
    ends joined; a line of hyphens becomes a hairline; a section's capital heading line opens its paragraph in bold."""
    out = []
    for block in re.split(r"\n\s*\n", txt.strip()):
        lines = [x.rstrip() for x in block.splitlines()]
        rules = [x for x in lines if OFL_RULE.match(x.strip())]
        lines = [x for x in lines if not OFL_RULE.match(x.strip())]
        if rules and not lines:
            out.append('<hr class="lic-rule">')
            continue
        if rules:   # the title between two hyphen lines
            out.append(f'<p class="lic-title">{e(" ".join(lines))}</p>')
            continue
        head = lines[0] if lines and re.fullmatch(r"[A-Z][A-Z &]+", lines[0].strip()) else None
        body = " ".join(x.strip() for x in (lines[1:] if head else lines))
        out.append(f'<p>{f"<b>{e(head.strip())}</b> " if head else ""}{e(body)}</p>')
    return "".join(out)


def license_block(fonts, ed):
    """The three licenses in full, each in a disclosure built on details and summary, as Rule 18.8 builds one: its
    words name what opens, a 44 px row, and a chevron that turns."""
    if not fonts.ok:
        return ""
    titles = (ed or {}).get("licenses") or {}
    items = []
    for fam in LICENSE_ORDER:
        if fam not in fonts.texts:
            continue
        slug = re.sub(r"[^a-z]+", "-", fam.lower())
        items.append(f'<details class="lic" id="license-{slug}"><summary class="lic-summary"><span class="lic-label">{inline(titles.get(fam) or f"The license for {fam}")}</span>'
                     '<svg class="lic-chevron" viewBox="0 0 24 24" aria-hidden="true" focusable="false" data-icon="U-chevron" data-icon-family="utility"><use href="#oa-sym-u-chevron-24px"/></svg>'
                     f'</summary><div class="lic-body" data-license="{e(fam)}">{license_text(fonts.texts[fam])}</div></details>')
    return f'<div class="lic-stack">{"".join(items)}</div>'


# ---------------------------------------------------------------------------------------------------------------
# Navigation
# ---------------------------------------------------------------------------------------------------------------
def proof_group_ids(chap_dir):
    """[(id, label)] of the appendix's proof groups, as proofs_section names them."""
    try:
        conf = json.loads((Path(chap_dir) / "proofs.json").read_text())
    except Exception:
        return []
    return [("proofs-" + re.sub(r"[^a-z0-9]+", "-", html.unescape(g["label"]).lower()).strip("-"), g["label"]) for g in conf.get("groups") or [] if g.get("label")]


def nav_list(prefix, present, has_proofs, menu=False, appendix_title=None, start_title=None, proof_groups=None):
    out = ["<ul>"]
    if menu:
        out.append('<li><a href="#top" data-loc="top">Cover</a></li>')
    out.append('<li><a href="#contents" data-loc="contents">Contents</a></li>')
    if start_title:   # Gate 2 (D2-1698): the front page after the contents
        out.append(f'<li><a href="#start" data-loc="start">{start_title}</a></li>')
    for slug, name, _ in PARTS:
        chs = [c for c in CHAPTERS if c[3] == slug and c[0] in present]
        if not chs:
            continue
        out.append(f'<li><a class="{prefix}-partlink" href="#part-{slug}" data-loc="part-{slug}">{e(name)}</a><ul>')
        for num, cid, cname, _, _ in chs:
            out.append(f'<li><a href="#{cid}" data-loc="{cid}"><span class="n">{num}</span> <span class="t">{e(cname)}</span></a></li>')
        out.append("</ul></li>")
    if has_proofs:
        # CD-S4: the appendix lists its proofs, as a part lists its chapters
        groups = [g for g in (proof_groups or []) if g[1]]
        sub = "".join(f'<li><a href="#{gid}" data-loc="{gid}"><span class="t">{inline(label)}</span></a></li>' for gid, label in groups)
        out.append(f'<li><a class="{prefix}-partlink" href="#proofs" data-loc="proofs">Appendix</a><ul>'
                   f'<li><a href="#proofs" data-loc="proofs-item"><span class="t">{e(appendix_title or APPENDIX_TITLE)}</span></a></li>{sub}</ul></li>')
    out.append(f'<li><a class="{prefix}-partlink" href="#colophon" data-loc="colophon">Colophon</a></li>')
    out.append("</ul>")
    return "".join(out)


# ---------------------------------------------------------------------------------------------------------------
# Page
# ---------------------------------------------------------------------------------------------------------------
def load_chapters(chap_dir):
    found = {}
    if not chap_dir.exists():
        return found
    files = sorted(chap_dir.glob("[0-9][0-9]-*.json"))
    canonical = {p.stem for p in files}
    for p in files:
        num = p.name[:2]
        if num not in CHAPTER:
            R.warn(p.name, "the file name does not start with a chapter number from 01 to 28")
            continue
        legacy = LEGACY_FILE.get(num)
        is_legacy = legacy is not None and p.stem == f"{num}-{legacy}"
        if is_legacy and f"{num}-{CHAPTER[num][1]}" in canonical:
            R.warn(p.name, f"the chapter's old file name; {num}-{CHAPTER[num][1]}.json replaces it and wins, so remove the old file")
            continue
        try:
            data = json.loads(p.read_text())
        except Exception as ex:
            R.warn(p.name, f"does not parse as JSON, so the chapter shows as a placeholder: {ex}")
            continue
        if not isinstance(data, dict):
            R.warn(p.name, "the file is not a JSON object, so the chapter shows as a placeholder")
            continue
        for key in ("rules", "extras", "sources", "intro", "related_chapters"):
            if key in data and not isinstance(data[key], list):
                if key == "intro" and isinstance(data[key], str):
                    data[key] = [data[key]]
                    continue
                R.warn(p.name, f'"{key}" is not a list; it is ignored')
                data[key] = []
        bad = [r for r in data.get("rules", []) if not isinstance(r, dict)]
        if bad:
            R.warn(p.name, (f"{len(bad)} rule entry is not an object; skipped" if len(bad) == 1 else f"{len(bad)} rule entries are not objects; skipped"))
            data["rules"] = [r for r in data["rules"] if isinstance(r, dict)]
        if is_legacy:
            # apply pass only: read under the old name and anchor, with a note, until the new file lands
            R.note(f"{p.name} read as chapter {num} under its old name during the apply pass; "
                   f"{num}-{CHAPTER[num][1]}.json replaces it, with the anchor \"{CHAPTER[num][1]}\"")
            data["_legacy_file"] = p.name
        elif p.stem != f"{num}-{CHAPTER[num][1]}":
            R.warn(p.name, f"expected the file name {num}-{CHAPTER[num][1]}.json")
        if num in found:
            R.warn(p.name, f"a second file for chapter {num}; the first one wins")
            continue
        found[num] = data
    return found


# ---------------------------------------------------------------------------------------------------------------
# Page weight (stage B, November 9, 2026): one sprite per icon family, contact sheets as images, a budget per chapter
# ---------------------------------------------------------------------------------------------------------------
# A family's folder holds its final, approved drawings only; a family joins when Dustin approves its drawings by name.
# A specimen draws a drawing as <svg viewBox="0 0 128 128" ...><use href="#oa-sym-cl-019"/></svg>, and the build puts
# the symbols the page references into one hidden sprite per family, once. Two-color use: set --oa-icon-accent on the
# <svg> (signature red); otherwise the accent draws in the ink, currentColor.
# DR-154: share, zoom, print and information stay words, so no family holds a glyph for them.
#
# Promotion (November 10, 2026, the promotion brief): three families, each read from its folder of finals. The symbol id
# comes from the file's root: data-id for Civic Line ("oa-sym-cl-025"); data-id and data-size for a pillar fit
# ("oa-sym-cl-019-24px"); data-icon and data-size for a utility icon ("oa-sym-u-close-24px"). A symbol carries the
# root's own paint and rendering attributes (a utility icon's line, caps and joins; a pillar fit's crisp edges) on a
# group around the drawing, so a <use> draws the file whatever the page's CSS sets on the <svg> around it.
#
# Pixel fits on 1x and 2x screens (DR-179, D2-634): a 24 px pillar icon draws its fit on screens under two device pixels
# per CSS pixel and the master from two up, in one <svg> with two <use>, which the shell switches by class:
#   <svg viewBox="0 0 24 24" width="24" height="24" aria-hidden="true" focusable="false" data-icon="CL-019"
#        data-icon-family="pillar"><use class="oa-at-1x" href="#oa-sym-cl-019-24px"/><use class="oa-at-2x"
#        href="#oa-sym-cl-019"/></svg>
# A 16 px pillar icon keeps its fit on every screen (one <use> of oa-sym-<id>-16px). Under 48 px a pillar icon is one
# color (R10, D2-497), so it sets no --oa-icon-accent. data-oa-res="fixed" on the <svg> marks a plate that shows one
# drawing on every screen on purpose, such as a fit enlarged to show its pixels.
#
# Promotion C (November 11, 2026, 20261111_Promotion-Stage-C-Brief.md): the switch covers all 41 drawings on the list
# of those that read at 24 px (DR-136, DR-209). The 37 fits that are not pillar icons form a fourth family, read from
# civic-line-v6/fit-24/ as oa-sym-<id>-24px (D2-1265), and a 24 px drawing of any of the 41 is the pattern above:
#   <svg viewBox="0 0 24 24" width="24" height="24" aria-hidden="true" focusable="false" data-icon="CL-048"
#        data-icon-family="topic"><use class="oa-at-1x" href="#oa-sym-cl-048-24px"/><use class="oa-at-2x"
#        href="#oa-sym-cl-048"/></svg>
# A 24 px drawing of one of the 41 without the pair is a warning, and only the 41 switch. CL-075 Housing joins the Civic
# Line family at 48 px and up (DR-207); it is off the list. No family reads a folder that starts with "_", so the
# utility files moved to utility/_archive/ (D2-1264) never reach the sprite.
SPRITE_ROOT = ASSETS          # --sprite-root moves it, for fixture runs while the makers' folders are on their way
SPRITE_FAMILIES = {
    # the 125 drawings in use, black edition (D2-716; CL-075 Housing from DR-207)
    "civic-line": {"name": "Civic Line", "dirs": ("civic-line-v6/black",), "deep": False, "pick": r"-Black\.svg$",
                   "key": "data-id", "key_re": r"(?:CL|R)-\d+", "sized": False, "ink": "#121212"},
    # the pillar fits in use, black edition only (D2-497); the red-black files beside them stay as the record.
    # Apply 3b (B35, DR-499): the family takes the four 48 px fits, 2 px line, for the pillar row on screens under 2x
    "pillar": {"name": "pillar fits", "dirs": ("pillar-icons",), "deep": True, "pick": r"(?<!-Red)-Black\.svg$",
               "key": "data-id", "key_re": r"CL-\d+", "sized": True, "sizes": (16, 24, 48), "ink": "#121212"},
    # the 24 px fits of the 37 other drawings on the list of 41, one color, black edition only (DR-209, D2-1132, D2-1265)
    "fit-24": {"name": "24 px fits", "dirs": ("civic-line-v6/fit-24",), "deep": False, "pick": r"(?<!-Red)-Black\.svg$",
               "key": "data-id", "key_re": r"(?:CL|R)-\d+", "sized": True, "sizes": (24,), "ink": "#121212"},
    # the utility set at its two sizes, drawn in currentColor with no red (DR-134, DR-161); DR-208's Pause and Filter in
    # svg-16, the files they replaced in utility/_archive/, which no family reads (D2-1264)
    "utility": {"name": "utility icons", "dirs": ("utility/svg-24", "utility/svg-16"), "deep": False, "pick": r"\.svg$",
                "key": "data-icon", "key_re": r"U-[a-z0-9]+(?:-[a-z0-9]+)*", "sized": True, "sizes": (16, 24), "ink": None},
}
# The list of 41 drawings that read at 24 px (DR-136, D2-587), read from the construction file chapter 10's generator
# reads, so the build, chapter 10 and guide_check.js's B-3 test name one list. Four of the 41 are the pillar icons.
CONSTRUCTION = ROOT / "work/handoffs/phase-2/20261110_Stage-B-Ch10-Construction.md"
PILLAR_IDS = ("CL-019", "CL-020", "CL-021", "CL-022")


def list_of_41():
    """The 41 IDs from the construction file's section 10, "The list, by ID"; None when it cannot be read whole."""
    try:
        m = re.search(r"\*\*The list, by ID\*\*.*?\n\n(.*?)\n", CONSTRUCTION.read_text(), re.S)
    except OSError:
        return None
    ids = re.findall(r"(?:CL|R)-\d+", m.group(1)) if m else []
    return tuple(ids) if len(ids) == 41 == len(set(ids)) and set(PILLAR_IDS) <= set(ids) else None
# The root attributes a symbol carries onto its drawing: the inherited paint and rendering properties. color stays
# behind, so currentColor follows the page; width, height and the data and aria attributes describe the file.
SPRITE_CARRY = ("fill", "fill-opacity", "fill-rule", "clip-rule", "stroke", "stroke-width", "stroke-linecap", "stroke-linejoin",
                "stroke-miterlimit", "stroke-dasharray", "stroke-dashoffset", "stroke-opacity", "shape-rendering", "paint-order",
                "opacity", "style")
# The token that sets a utility icon's line at each size; the 16 px line joins the token file with the first 16 px
# utility icon on a page (D2-577).
UTILITY_LINE = {24: "oa.component.icon.utility.line.medium", 16: "oa.component.icon.utility.line.small"}
FIT = re.compile(r"^oa-sym-((?:cl|r)-\d+)-(16|24|48)px$")  # a pixel fit: a pillar fit (16, 24, 48 px), or one of the 37 at 24 px
SWITCH_SIZES = (24, 48)        # the sizes at which a fit switches to its master from 2x: 24 px (DR-179), the pillar row's 48 px (DR-499)
ICON_LINE = "--oa-icon-line"   # Apply 3b (B35): the custom property a master of the 41 reads its line from (Sprites.symbol)
MASTER = re.compile(r"^oa-sym-((?:cl|r)-\d+)$")              # a Civic Line master
SPRITE_FROM_CHAPTER = "09"     # from this chapter on, a specimen that inlines a drawing a sprite holds is a warning
SHEET_COLORS = 16              # a contact sheet image is line art: a 16-color palette PNG at twice its shown width
MB = 1_000_000
WEIGHT_LIMIT = 16 * MB         # the artifact's limit
WEIGHT_PAGE = 15.5 * MB        # the page's budget: half a megabyte under the limit
# Budgets per chapter in MB: 01 to 08 and 11 at their stage A and B weight plus room to grow, 10 with its 122 drawings
# and contact sheets, and every later chapter at the default. The main session can move weight between chapters.
# Stage C (round 0, November 10, 2026): chapters 17, 18, 19 and 26 take their own budgets for Gate 2's preview. 18 holds
# about 24 components, each live in two themes with its code in two or three panels and its anatomy plate; 26 holds the
# generated token table (about 0.32 MB) and four worked examples; 19 is mostly words. The page budget is the one that
# binds: the chapter budgets are ceilings that catch one chapter's growth, and their sum (17.25 MB with the 12 chapters
# still to come at the default) runs past it. Measured on November 10: chapters 01 to 12 weigh 6.16 MB, so those, these
# four at their ceilings and the rest at the default come to about 14.6 MB with the shell, sprites and appendix.
WEIGHT_BUDGET = {"01": 2.7, "02": 0.85, "03": 0.65, "04": 0.45, "05": 0.45, "06": 0.35, "07": 0.3, "08": 0.3,
                 "09": 0.4, "10": 1.0, "11": 0.55, "12": 0.5, "17": 0.5, "18": 1.25, "19": 0.3, "26": 1.1}
# Phase 3, round 0: chapter 26 rises from 1.0 to 1.1 MB. Release 6.0.0-gate3.1 adds 40 chart tokens, and the chapter carries
# each token twice, in its table and in tokens.json as its download (1.03 MB measured on November 11).
# Round 1 (D2-1468): chapter 18's ceiling rises from 1.1 to 1.25 MB; it stood at 1.097 MB with all 24 sets and anatomy plates.
# Round 1: chapter 26 carries tokens.json once as its download (0.37 MB as a data URI) beside the token table (0.31 MB),
# so its budget rises from 0.6 to 1.0 MB.
WEIGHT_DEFAULT = 0.45          # chapters 13 to 16, 20 to 25, 27 and 28
WEIGHT_FIXED = {"head and shell": 0.22, "sprites": 0.35, "appendix": 0.2, "front matter and part openers": 0.1,
                "fonts": 0.5, "chart kit": 0.56, "map geometry": 0.25, "photographs": 0.5}
# Chat 10 (P4-5): the photographs weigh as their own part, carried once in the head (<style id="oa-photos">) and shown by any
# chapter; 0.5 MB holds chapter 01's two at 489,284 bytes of image data
# Round 4 (November 13, 2026, the main session's call): the chart kit's part rises from 0.55 to 0.56 MB once all 97 forms are
# registered (549,966 bytes on the 21:21 strict build); chapter 14's stop of 2,803,941 bytes and the 15.5 MB projection
# (15,050,450) do not move, as D3-345's rise from 0.22 MB reasoned. The four card forms (R4-3) ride on no page.
# Phase 3 (round 0): head and shell rise from 0.20 to 0.22 MB, since tokens.css, inlined in the head, carries the palette
# proposal's chart tokens (6.0.0-gate3.1, about 10 KB); the projection still holds the page under 15.5 MB.
# Phase 3 (the proposal's section 3, DR-227): chapters 13, 14 and 15 take their ceilings from guide_charts.CEILING, where
# chapter 14 with the chart kit is a hard stop; the chart kit weighs as its own part, allocated 0.22 MB inside chapter 14.
# Board 1 apply (November 12, 2026): the chart kit's part rises from 0.22 to 0.55 MB. DR-238's stop of 2,803,941 bytes was
# measured with the renderer grown to 97 forms (0.50 MB on board 1's pilot) beside the map geometry (45 KB today), all inside
# chapter 14's hard stop; round 1's forms took the kit past 0.22 MB at 35 forms (0.25 MB), as that projection expects.
# Round 3 (R3-2): the map geometry (geo.js, now the 2024 Census files) weighs as a part of its own, "map geometry", against
# the 0.25 MB chapter 14's projection reserves for it (guide_charts.NOT_PLATES); "chart kit" is the renderer and its style.
# Both still count inside chapter 14's hard stop (guide_charts.gates adds them back), and guide_charts warns past 0.25 MB.   # Gate 2: six WOFF2 files, 255,920 bytes after the fix pass (CD-M1), about 342 KB as base64 (D2-1697)


class Sprites:
    """The drawings a page may reference by <use>, read once from each family's folder of finals."""

    def __init__(self):
        self.symbols = {}      # symbol id -> (family, path, label)
        self.prints = {}       # symbol id -> set of path data, to find a drawing a specimen inlines
        self.missing = {}      # family -> its folders that do not exist
        self.placed = []       # the symbol ids the last page referenced and the sprite holds
        self.list41 = list_of_41()
        if self.list41 is None:
            R.warn("sprites", f"{self.rel(CONSTRUCTION)} gives no list of 41 IDs with the four pillar icons under \"The list, by ID\", "
                              "so the 1x and 2x check knows only the drawings whose 24 px fits it reads (DR-136)")
        for fam, cfg in SPRITE_FAMILIES.items():
            for sub in cfg["dirs"]:
                folder = SPRITE_ROOT / sub
                if not folder.is_dir():
                    self.missing.setdefault(fam, []).append(sub)
                    R.note(f"sprite family {fam}: {self.rel(folder)} does not exist yet")
                    continue
                # a folder that starts with "_" (_archive/, _templates/) holds no drawing in use (D2-1264)
                files = sorted(p for p in (folder.rglob("*.svg") if cfg["deep"] else folder.glob("*.svg"))
                               if re.search(cfg["pick"], p.name) and not any(d.startswith("_") for d in p.relative_to(folder).parts[:-1]))
                n = 0
                for p in files:
                    if self.read(fam, cfg, p):
                        n += 1
                if not n:
                    R.warn(f"sprite {fam}", f"{self.rel(folder)} holds no {cfg['name']} drawing the sprite can read")
        self.check_fits()
        # the drawings that switch by screen: the list of 41, or, when it cannot be read, those whose 24 px fit is read
        self.reads = set(self.list41 or ()) or {FIT.match(s).group(1).upper() for s, (f, _, _) in self.symbols.items()
                                                 if f in ("pillar", "fit-24") and s.endswith("-24px")}

    def check_fits(self):
        """The fits in use against the list of 41 (DR-136, DR-179, DR-209): the pillar folder holds the four pillar icons'
        fits at 16, 24 and 48 px (DR-499), fit-24/ holds a 24 px fit for each of the 37 others and nothing else, and each
        24 px fit, and each 48 px pillar fit, has its master in the Civic Line family for 2x screens. (read() leaves out a
        fit the list does not allow.)"""
        for sid, (fam, p, label) in self.symbols.items():
            f = FIT.match(sid)
            if fam not in ("pillar", "fit-24") or not f:
                continue
            cid, size = f.group(1).upper(), int(f.group(2))
            if size in SWITCH_SIZES and f"oa-sym-{f.group(1)}" not in self.symbols and "civic-line" not in self.missing:
                R.warn(f"sprite {fam}", f"{p.name}: {cid} has no master in {SPRITE_FAMILIES['civic-line']['dirs'][0]}/ to draw on 2x screens (DR-179, DR-209)")
        if self.list41 is None:
            return
        want = {"pillar": [(c, s) for c in PILLAR_IDS for s in SPRITE_FAMILIES["pillar"]["sizes"]], "fit-24": [(c, 24) for c in self.list41 if c not in PILLAR_IDS]}
        for fam, items in want.items():
            if fam in self.missing:
                continue
            gone = [c + (f" at {s} px" if fam == "pillar" else "") for c, s in items if f"oa-sym-{c.lower()}-{s}px" not in self.symbols]
            if gone:
                R.warn(f"sprite {fam}", f"{', '.join(SPRITE_FAMILIES[fam]['dirs'])} lacks {len(gone)} of the {len(items)} fits in use: "
                                        f"{', '.join(gone[:8])}{', ...' if len(gone) > 8 else ''} (DR-179, DR-209)")

    @staticmethod
    def rel(p):
        return p.relative_to(ROOT) if ROOT in p.parents else p

    def read(self, fam, cfg, p):
        t = p.read_text()
        root = re.search(r"<svg\b[^>]*>", t)
        where = f"sprite {fam}"
        key = root and re.search(rf'\s{cfg["key"]}="([^"]+)"', root.group(0))
        if not key:
            R.warn(where, f"{p.name} has no {cfg['key']} on its root, so the sprite cannot name it")
            return False
        key = key.group(1)
        if not re.fullmatch(cfg["key_re"], key):
            R.warn(where, f"{p.name}: {cfg['key']}=\"{key}\" is not a {cfg['name']} id")
            return False
        vb = re.search(r'\sviewBox="([^"]+)"', root.group(0))
        if not vb:
            R.warn(where, f"{p.name} has no viewBox on its root")
            return False
        sid, label = "oa-sym-" + key.lower(), key
        if cfg["sized"]:
            size = re.search(r'\sdata-size="(\d+)"', root.group(0)) or re.search(r"-(\d+)px\b", p.name)
            if not size:
                R.warn(where, f"{p.name} names no size (data-size on its root, or NNpx in its name)")
                return False
            size = int(size.group(1))
            if cfg.get("sizes") and size not in cfg["sizes"]:
                R.warn(where, f"{p.name} is sized {size} px, and the {cfg['name']} family takes "
                              f"{' and '.join(str(s) for s in cfg['sizes'])} px only; the sprite leaves it out")
                return False
            units = float(vb.group(1).split()[2])
            if abs(units - size) > 1e-6:
                R.warn(where, f"{p.name}: drawn on a {units:g}-unit grid but sized {size} px, so its pixels would miss the grid")
            sid, label = f"{sid}-{size}px", f"{key} at {size} px"
        why = self.not_in_use(fam, key)
        if why:
            R.warn(where, f"{p.name}: {why}; the sprite leaves it out")
            return False
        if sid in self.symbols:
            R.warn(where, f"{p.name} is a second drawing for {sid}; the sprite keeps {self.symbols[sid][1].name}")
            return False
        self.symbols[sid] = (fam, p, label)
        ds = set(re.findall(r'\sd="([^"]{20,})"', t))
        if ds:
            self.prints[sid] = ds
        return True

    def not_in_use(self, fam, key):
        """Why a fit the folder holds is not one the list of 41 puts in use (DR-136, DR-179, DR-209), or None."""
        if fam not in ("pillar", "fit-24"):
            return None
        if fam == "fit-24" and key in PILLAR_IDS:
            return f"{key} is a pillar icon, whose fits are read from pillar-icons/ (DR-179)"
        if fam == "pillar" and key not in PILLAR_IDS:
            return f"{key} is no pillar icon; a 24 px fit of the 37 others belongs in civic-line-v6/fit-24/ (D2-1265)"
        if self.list41 is not None and key not in self.list41:
            return f"{key} is off the list of 41 that read at 24 px (DR-136), so no fit of it is in use"
        return None

    def family_of(self, sid):
        """The family a symbol id belongs to by its form, for a reference the sprite cannot meet."""
        if sid.startswith("oa-sym-u-"):
            return "utility"
        f = FIT.match(sid)
        if f:
            return "pillar" if f.group(1).upper() in PILLAR_IDS else "fit-24"
        return "civic-line"

    def inlined(self, text):
        """Symbols whose drawing a fragment carries inline: half or more of its path data, character for character."""
        return sorted(sid for sid, ds in self.prints.items() if sum(1 for d in ds if d in text) * 2 >= len(ds))

    def use_tag(self, sid):
        """The markup a specimen writes for one symbol at its own size (or 48 px for a Civic Line drawing)."""
        fam, p, _ = self.symbols[sid]
        vb = re.search(r'\sviewBox="([^"]+)"', p.read_text()).group(1)
        px = 48 if fam == "civic-line" else int(re.search(r"-(\d+)px$", sid).group(1))
        return f'<svg viewBox="{vb}" width="{px}" height="{px}"><use href="#{sid}"/></svg>'

    @staticmethod
    def symbol(path, sid, ink):
        t = re.sub(r"<!--.*?-->", "", path.read_text(), flags=re.S)
        root = re.search(r"<svg\b[^>]*>", t)
        vb = re.search(r'viewBox="([^"]+)"', root.group(0)).group(1)
        inner = t[root.end():t.rindex("</svg>")]
        inner = re.sub(r"<title>.*?</title>|<desc>.*?</desc>", "", inner, flags=re.S)
        inner = re.sub(r'\sdata-id="[^"]*"', "", inner)
        # the root's paint and rendering attributes go on a group around the drawing, so the symbol draws as the file
        # does: presentation attributes on the group outrank anything the <svg> around a <use> passes down
        carry = [(k, v) for k, v in re.findall(r'\s([a-zA-Z:-]+)="([^"]*)"', root.group(0)) if k in SPRITE_CARRY]
        if carry:
            inner = "<g" + "".join(f' {k}="{v}"' for k, v in carry) + ">" + inner + "</g>"
        # ids nothing points at go; the rest (the masks) take the symbol's id as a prefix, so they stay unique beside a
        # specimen's own copy
        wanted = set(re.findall(r"url\(#([^)]+)\)", inner)) | set(re.findall(r'href="#([^"]+)"', inner))
        inner = re.sub(r'\sid="([^"]+)"', lambda m: m.group(0) if m.group(1) in wanted else "", inner)
        ids = set(re.findall(r'\sid="([^"]+)"', inner))
        inner = re.sub(r'(\sid=")([^"]+)"', lambda m: f'{m.group(1)}{sid}--{m.group(2)}"', inner)
        inner = re.sub(r"url\(#([^)]+)\)", lambda m: f"url(#{sid}--{m.group(1)})" if m.group(1) in ids else m.group(0), inner)
        inner = re.sub(r'href="#([^"]+)"', lambda m: f'href="#{sid}--{m.group(1)}"' if m.group(1) in ids else m.group(0), inner)
        if ink:
            inner = Sprites.accent(inner, ink)
            inner = inner.replace(f'"{ink}"', '"currentColor"')
        if Sprites.line_follows(sid):
            inner = Sprites.line(inner)
        inner = re.sub(r">\s+<", "><", inner).strip()
        return f'<symbol id="{sid}" viewBox="{vb}">{inner}</symbol>'

    _line_ids = None

    @staticmethod
    def line_follows(sid):
        """Whether a symbol reads its line from --oa-icon-line: the masters of the list of 41 alone (B35), the drawings a
        24 px or 48 px switch shows from 2x. Every other symbol keeps its strokes as its file writes them."""
        m = MASTER.match(sid)
        if not m:
            return False
        if Sprites._line_ids is None:
            Sprites._line_ids = frozenset(list_of_41() or ())
        return m.group(1).upper() in Sprites._line_ids

    @staticmethod
    def line(inner):
        """Apply 3b (B35, DR-466, DR-499; Engineer I's contract C3): each stroke's width moves from its attribute to
        style="stroke-width:var(--oa-icon-line,<the file's own>)". A shape's own attribute outranks anything a <use>
        passes down, and a custom property passes through <use>, so the shell's one 2x rule can set the line on the
        <use> that draws a master in a switch (4.3 units at 24 px, 5.33 at 48 px) and every other use of the symbol,
        which sets nothing, draws the file's own line."""
        def one(m):
            tag = m.group(0)
            w = re.search(r'\sstroke-width="([^"]+)"', tag)
            if not w:
                return tag
            prop = f"stroke-width:var({ICON_LINE},{w.group(1)})"
            tag = tag[:w.start()] + tag[w.end():]
            st = re.search(r'\sstyle="([^"]*)"', tag)
            if st:
                return tag[:st.start(1)] + st.group(1).rstrip(";") + ";" + prop + tag[st.end(1):]
            end = len(tag) - (2 if tag.endswith("/>") else 1)
            return tag[:end] + f' style="{prop}"' + tag[end:]
        return re.sub(r"<[a-zA-Z][^>]*>", one, inner)

    @staticmethod
    def accent(inner, ink):
        """Each accent part draws in --oa-icon-accent, and in the ink where a use sets none. The accent is a group
        (Civic Line) or a single shape (a pillar fit's path). The color goes on each element's own declared fill or
        stroke, so a filled part gains no stroke (a drawing may hold several accents)."""
        acc = "var(--oa-icon-accent,currentColor)"
        tag_re = r"<([a-zA-Z]+)\b([^>]*?)(/?)>"

        def paint(m):
            tag, attrs = m.group(1), m.group(2)
            props = [f"{k}:{acc}" for k in ("stroke", "fill") if f' {k}="{ink}"' in attrs]
            if not props:
                return m.group(0)
            attrs = re.sub(rf'\s(stroke|fill)="{re.escape(ink)}"', "", attrs)
            return f'<{tag}{attrs} style="{";".join(props)}"' + ("/>" if m.group(3) else ">")

        out, i = [], 0
        for a in re.finditer(r'<([a-zA-Z]+)\b[^>]*\sdata-part="accent"[^>]*?(/?)>', inner):
            if a.start() < i:
                continue
            head = re.sub(tag_re, paint, a.group(0), count=1)
            if a.group(1) != "g" or a.group(2):
                out.append(inner[i:a.start()] + head)
                i = a.end()
                continue
            depth, j = 1, a.end()
            while depth and j < len(inner):
                nxt = re.search(r"<g\b|</g>", inner[j:])
                if not nxt:
                    break
                depth += 1 if nxt.group(0) == "<g" else -1
                j += nxt.end()
            out.append(inner[i:a.start()] + head + re.sub(tag_re, paint, inner[a.end():j]))
            i = j
        return "".join(out) + inner[i:]

    def check_res(self, page):
        """DR-179, DR-209 and D2-634 in the page's markup. A 24 px drawing of one of the 41 on the list (DR-136) draws its
        fit on 1x screens with its master on 2x screens beside it in one <svg>; a 16 px pillar fit draws on every screen;
        only the 41 switch, each fit to its own master; a fit draws at its own size; and under 48 px a symbol sets no
        accent (R10, D2-497). A plate marked data-oa-res="fixed" shows one drawing on every screen on purpose. The size
        is the <svg>'s width attribute; guide_check.js's fitSwitch measures the drawn box, which CSS may set.
        Apply 3b (B35, DR-499): a pillar icon's 48 px fit switches to its master from 2x as a 24 px fit does, and may set
        its accent, since a pillar icon keeps its red from 48 px (Rule 09.2). A pillar master may still stand alone at
        48 px: inside a tile or a card it draws as it is (Rule 09.3), and the markup cannot tell a row from a card."""
        specs = [(m.start(), m.group(1)) for m in re.finditer(r'\sdata-specimen="([^"]+)"', page)]

        def where(pos):
            k = max((s for s in specs if s[0] < pos), default=None)
            return k[1] if k else "masthead and shell"

        def ref(tag):
            r = re.search(r'href="#(oa-sym-[a-z0-9-]+)"', tag)
            return r.group(1) if r else ""

        def on_list(sid):
            m = MASTER.match(sid)
            return bool(m) and m.group(1).upper() in self.reads

        def fit_of_41(sid):
            f = FIT.match(sid)
            return bool(f) and f.group(1).upper() in self.reads and (f.group(2) == "24" or (f.group(2) == "48" and f.group(1).upper() in PILLAR_IDS))

        uses = list(re.finditer(r"<use\b[^>]*>", page))
        seen = set()
        for u in uses:
            sid = ref(u.group(0))
            if not sid or not (FIT.match(sid) or on_list(sid) or "oa-at-" in u.group(0)):
                continue
            start = page.rfind("<svg", 0, u.start())
            end = page.find("</svg>", u.end())
            if start < 0 or end < 0 or start in seen:
                continue
            seen.add(start)
            open_tag = re.match(r"<svg\b[^>]*>", page[start:]).group(0)
            w = re.search(r'\swidth="(\d+(?:\.\d+)?)(?:px)?"', open_tag)
            width = float(w.group(1)) if w else None
            group = []
            for v in uses:
                if start < v.start() < end:
                    cls = (re.search(r'\sclass="([^"]*)"', v.group(0)) or [None, ""])[1].split()
                    group.append((ref(v.group(0)), "oa-at-1x" in cls, "oa-at-2x" in cls))
            fits = [(g, FIT.match(g[0])) for g in group if FIT.match(g[0])]
            masters = [g for g in group if on_list(g[0])]
            at = where(start)
            small = [g[0] for g, m in fits if int(m.group(2)) < 48] + ([g[0] for g in masters] if width is not None and width < 48 else [])
            if small and "--oa-icon-accent" in open_tag:
                cid = (FIT.match(small[0]) or MASTER.match(small[0])).group(1).upper()
                kind = "pillar icon" if cid in PILLAR_IDS else "topic or atlas symbol"
                R.warn(at, f"a {kind} under 48 px ({small[0]}) sets --oa-icon-accent; icons are one color under 48 px (R10, D2-497, DR-136)")
            if 'data-oa-res="fixed"' in open_tag:
                continue
            ones = [g for g in group if g[1]]
            twos = [g for g in group if g[2]]
            for (sid, one, two), m in fits:
                master, size = f"oa-sym-{m.group(1)}", int(m.group(2))
                if width is not None and abs(width - size) > 1e-6:
                    R.warn(at, f'{sid} is a {size} px fit drawn at {width:g} px; a fit serves its own size only, and data-oa-res="fixed" '
                               f"marks a plate that enlarges one on purpose")
                    continue
                if size in SWITCH_SIZES:
                    others = [t[0] for t in twos if t[0] != master]
                    drs = "DR-179 and DR-209" if size == 24 else "DR-499"
                    if one and others and not any(t[0] == master for t in twos):
                        R.warn(at, f"{sid} switches to {others[0]} on 2x screens; each fit switches to its own master, {master} ({drs.replace(' and ', ', ')})")
                    elif not one or not any(t[0] == master for t in twos):
                        R.warn(at, f'{sid} draws the {size} px fit on 2x screens too; {drs} give{"" if size == 24 else "s"} them the master: <use class="oa-at-1x" '
                                   f'href="#{sid}"/><use class="oa-at-2x" href="#{master}"/> in one <svg>, or data-oa-res="fixed" on a plate that shows the fit itself')
                elif twos:
                    R.warn(at, f"{sid} has a master on 2x screens beside it; a 16 px pillar icon keeps its fit on every screen (D2-634)")
            if width == 24:
                for sid, one, two in masters:
                    if not two:
                        cid = MASTER.match(sid).group(1).upper()
                        R.warn(at, f'{cid} at 24 px draws its master on 1x screens; {"DR-179" if cid in PILLAR_IDS else "DR-209"} gives 1x screens the fit: '
                                   f'<use class="oa-at-1x" href="#{sid}-24px"/><use class="oa-at-2x" href="#{sid}"/> in one <svg>, or '
                                   f'data-oa-res="fixed" on a plate that shows the master itself')
            if twos and not ones:
                R.warn(at, f"{twos[0][0]} draws only on 2x screens, so 1x screens show nothing; pair it with an oa-at-1x <use>")
            for sid, one, two in ones:
                if not fit_of_41(sid):
                    R.warn(at, f"{sid} is marked oa-at-1x but is no pixel fit of the 41; only the 24 px fit of a drawing on the list, "
                               f"or a pillar icon's 48 px fit, switches by screen (DR-179, DR-209, DR-499)")
            for sid, one, two in twos:
                if not on_list(sid):
                    R.warn(at, f"{sid} is marked oa-at-2x but is no master of the 41; only a drawing on the list switches by screen (DR-136, DR-209)")

    def parity(self, tokens):
        """Each utility icon the page draws carries the line, caps, joins and grid its size's token sets, and is that
        token's reader on the page (D2-402). Returns the custom property names read this way."""
        read = set()
        for sid in self.placed:
            fam, p, label = self.symbols[sid]
            if fam != "utility":
                continue
            size = int(re.search(r"-(\d+)px$", sid).group(1))
            tok = UTILITY_LINE.get(size)
            if not tok or not tokens.known(tok):
                R.note(f"{label} is on the page and the {size} px utility line has no token yet; the engineer adds it (D2-577)")
                continue
            root = re.search(r"<svg\b[^>]*>", p.read_text()).group(0)
            attr = lambda k: (re.search(rf'\s{k}="([^"]*)"', root) or [None, None])[1]
            want = tokens.value(tok)
            ext = ((tokens.flat[tokens.by_css[css_name(tok)]].get("$extensions") or {}).get("org.oathandaction") or {}) if css_name(tok) in tokens.by_css else {}
            off = []
            sw = attr("stroke-width")
            try:
                if sw is None or abs(float(sw) - float(re.sub(r"px$", "", want))) > 1e-6:
                    off.append(f"a line of {sw or 'no declared width'} where {tok} sets {want}")
            except ValueError:
                off.append(f"a line of {sw} that cannot be read against {tok} ({want})")
            for k, e in (("stroke-linecap", "linecap"), ("stroke-linejoin", "linejoin")):
                if ext.get(e) and attr(k) != ext[e]:
                    off.append(f"{k} {attr(k)} where the token's grid sets {ext[e]}")
            vb = attr("viewBox")
            if ext.get("grid") and vb and abs(float(vb.split()[2]) - float(ext["grid"])) > 1e-6:
                off.append(f"a {vb.split()[2]}-unit grid where the token sets a {ext['grid']}-unit grid")
            if off:
                R.warn("sprite utility", f"{p.name} ({label}) draws {'; '.join(off)}")
            read.add(css_name(tok))
        return read

    def inject(self, page):
        """One hidden sprite per family, after <body>, holding the symbols the page references; and the bytes it adds."""
        # A4-E1 (round 4): a chart kit figure names the symbols its drawing uses (data-oa-sym), since the page draws it later
        used = sorted(set(re.findall(r'href="#(oa-sym-[a-z0-9-]+)"', page)) | {x for v in re.findall(r'data-oa-sym="([^"]+)"', page) for x in v.split()})
        unknown = [u for u in used if u not in self.symbols]
        if unknown:
            gone = sorted({self.family_of(u) for u in unknown} & set(self.missing))
            why = "".join(f"; the {SPRITE_FAMILIES[f]['name']} folder {', '.join(str(self.rel(SPRITE_ROOT / d)) for d in self.missing[f])} does not exist"
                          for f in gone)
            R.warn("sprites", f"{len(unknown)} <use> reference(s) to no symbol: {', '.join(unknown[:6])}{why}")
        self.placed = [u for u in used if u in self.symbols]
        fams = {}
        for u in self.placed:
            fam, path, _ = self.symbols[u]
            fams.setdefault(fam, []).append(self.symbol(path, u, SPRITE_FAMILIES[fam]["ink"]))
        if not fams:
            return page, 0, {}
        sprite = "".join(f'<svg class="oa-sprite" data-sprite="{fam}" aria-hidden="true" focusable="false" width="0" height="0" '
                         f'style="position:absolute;width:0;height:0;overflow:hidden">{"".join(syms)}</svg>' for fam, syms in fams.items())
        page = re.sub(r"(<body\b[^>]*>)", lambda m: m.group(1) + "\n" + sprite, page, count=1)
        return page, len(sprite.encode()), {fam: len(syms) for fam, syms in fams.items()}


def sprite_sheet(out):
    """Every symbol of every family with its file, for sprite_check.js, which draws each through <use> beside its file."""
    s = Sprites()
    rows = {sid: {"family": fam, "file": str(p), "label": label, "symbol": Sprites.symbol(p, sid, SPRITE_FAMILIES[fam]["ink"])}
            for sid, (fam, p, label) in s.symbols.items()}
    Path(out).write_text(json.dumps({"root": str(SPRITE_ROOT), "missing": s.missing, "warnings": R.warnings, "notes": R.notes,
                                     "inks": {f: c["ink"] for f, c in SPRITE_FAMILIES.items()}, "symbols": rows}, indent=1))
    print(f"wrote {out}: {len(rows)} symbols, " + ", ".join(f"{f} {sum(1 for r in rows.values() if r['family'] == f)}" for f in SPRITE_FAMILIES)
          + "".join(f"\n  warning [{w['where']}] {w['message']}" for w in R.warnings) + "".join(f"\n  note: {n}" for n in R.notes))
    return 1 if R.warnings else 0


def sheet_uri(path, shown_px, where, sid):
    """A contact sheet as an image: resampled to twice the width it is shown at and kept to a small palette."""
    try:
        from PIL import Image
    except ImportError:
        R.warn(where, f"{sid}: Pillow is missing, so {path.name} is embedded as it is")
        return data_uri(path)
    im = Image.open(path).convert("RGB")
    w = int(round(2 * shown_px))
    if im.width > w:
        im = im.resize((w, max(1, round(im.height * w / im.width))), Image.LANCZOS)
    buf = io.BytesIO()
    im.quantize(colors=SHEET_COLORS, method=Image.Quantize.MEDIANCUT).save(buf, "PNG", optimize=True)
    return "data:image/png;base64," + base64.b64encode(buf.getvalue()).decode()


# ---------------------------------------------------------------------------------------------------------------
# IDs at line ends (D2-975, round 3 fix pass, November 10, 2026). D2-950 keeps an ID whole at a line end; the makers wrote
# IDs with U+2011, the non-breaking hyphen, which the Inter files this page loads do not draw (the browser borrows it
# from another font) and which a producer who copies "CL-001" or searches for it cannot match. The built page writes
# every ID with an ASCII hyphen and holds it whole with the shell's .nw: in text, each ID (and any other word a maker
# wrote with U+2011) goes in <span class="nw">; inside a tag's attributes, in SVG text and in raw text (scripts, styles,
# the title, a textarea), U+2011 turns into an ASCII hyphen and nothing is added. The makers' sources may keep U+2011.
# ---------------------------------------------------------------------------------------------------------------
NBH = "\u2011"
_H = "[-\u2011]"
_UTILITY_IDS = ("another-site", "selected-check", "view-full-size", "download", "chevron", "warning", "success", "filter",
                "search", "arrow", "close", "error", "pause", "reset", "menu", "copy", "play", "sort")
_STATUS_IDS = ("never-happened", "take-part", "not-yet", "stopped", "done", "now")
ID_PATTERN = re.compile(
    "(?<![\\w\u2011-])(?:"
    "CL" + _H + "\\d{3}(?:" + _H + "\\d+px)?"
    "|R" + _H + "\\d{2}"
    "|U" + _H + "(?:" + "|".join(n.replace("-", _H) for n in _UTILITY_IDS) + ")"
    "|S" + _H + "(?:" + "|".join(n.replace("-", _H) for n in _STATUS_IDS) + ")"
    "|E" + _H + "[a-z]+(?:" + _H + "[A-Za-z]+)*"
    ")(?![\\w\u2011]|-\\w)"
    "|[\\w.]*\u2011[\\w\u2011]*")
_TAG = re.compile(r"<!--.*?-->|<(/?)([A-Za-z][\w:-]*)((?:[^>\"']|\"[^\"]*\"|'[^']*')*)>", re.S)
_RAW = ("script", "style", "textarea", "title")


def keep_ids_whole(page, wrap=True, mark=""):
    """D2-975: IDs in text in <span class="nw"> with an ASCII hyphen; U+2011 out of attributes, SVG and raw text."""
    page = re.sub("&#(?:8209|x2011);", NBH, page, flags=re.I)
    out, pos, svg, n_ids = [], 0, 0, 0
    # round 2 (CA-S6): a live code stage holds the code a builder copies, element for element (DR-203), so nothing is
    # added inside .code-root; depth counts the elements open inside it
    code_depth = 0
    VOID = {"area", "base", "br", "col", "embed", "hr", "img", "input", "link", "meta", "param", "source", "track", "wbr"}

    def text(t):
        nonlocal n_ids
        if svg or not wrap or code_depth:
            return t.replace(NBH, "-")

        def one(m):
            nonlocal n_ids
            n_ids += 1
            return f'<span class="nw"{mark}>' + m.group(0).replace(NBH, "-") + "</span>"
        return ID_PATTERN.sub(one, t).replace(NBH, "-")

    while True:
        m = _TAG.search(page, pos)
        if not m:
            out.append(text(page[pos:]))
            break
        out.append(text(page[pos:m.start()]))
        tok = m.group(0)
        out.append(tok.replace(NBH, "-"))
        pos = m.end()
        if tok.startswith("<!--"):
            continue
        close, name = m.group(1), m.group(2).lower()
        if name == "svg" and not tok.endswith("/>"):
            svg += -1 if close else 1
        if code_depth and name not in VOID and not tok.endswith("/>"):
            code_depth += -1 if close else 1
        elif not close and name not in VOID and re.search(r'\sclass="[^"]*\bcode-root\b', tok):
            code_depth = 1
        if not close and name in _RAW:
            end = re.compile(rf"</{name}\s*>", re.I).search(page, pos)
            stop = end.start() if end else len(page)
            out.append(page[pos:stop].replace(NBH, "-"))
            pos = stop
    return "".join(out), n_ids


# ---------------------------------------------------------------------------------------------------------------
# Apply 3b, stage 3 (B26: DR-466, D5-757; the main session's Spec 17b, "the r alone"; the accessibility lead's ruling
# R15): the space after r. In every line the page sets in the title, section or figure style, each r that a letter
# follows stands alone in one span, cou<span class="kr4">r</span>y, whose one style is letter-spacing: the font's own
# kerning for that pair (0 before most letters), with none of the style's tracking. So the gap after the r is the
# font's own, and the letter after it keeps the style's tracking and its own kerning. A span is its own shaping run, so
# the font's kerning is lost at its edges: the gap after the r gets it back from the span's value, and where a
# letter that kerns with r stands before it (T, Y, W, F), that letter is wrapped too, with the style's tracking plus
# its kerning, so it stands as it does today. Where a mark that kerns with r stands before it (a closing quote), or a
# character that kerns with that letter stands before it, the r is left as written and counted, so no gap moves. The kerning comes from one table the kit writes from the font
# file (work/build/app-kit/kern-after-r.json, tools/kern_after_r.py), which the kit's renderers read too.
#
# One pass over the assembled page, last of the passes that add markup, so nothing that reads a specimen's words (the
# picture's alt check, the Tab stops, the IDs held whole) meets a span inside a word. It finds a line by the page's own
# CSS: a rule or a style attribute whose letter-spacing is the title, section or figure token, or the token's value in
# em beside the style's family token. A rule is read in the shell's style, in a chapter's plate_css and in a specimen's
# own style, each in its scope. It reads text between tags only, never an attribute, and never:
#   - the application kit's page frames ([data-oa-page-frame]), which the kit draws and wraps itself;
#   - a live code stage (.code-root, DR-203), which holds the code a builder copies, element for element;
#   - script, style, textarea, title, and code, kbd, samp and pre;
#   - SVG text (counted in the record, R15 item 4);
#   - a character reference (&rsquo; and &larr; would be cut), or an r with a tag or a soft hyphen before its letter;
#   - a run that is a date and nothing else (DR-425's precedent; Spec 17b).
# The build writes the spans' rules at the end of the shell's style block, one for each class the page uses. A line
# whose style holds only from 48em (the hinge headlines of chapters 01 and 02 set H3 on a phone) takes the kw classes,
# whose rules stand inside @media (min-width:48em): under 48em no rule names the span, so it inherits its line's
# tracking and is drawn with the line as if it were not there. Any other line whose tracking changes with the width,
# and any selector the pass cannot read that would decide a line, is a warning, so a strict build stops on it.
# ---------------------------------------------------------------------------------------------------------------
KR_TABLE = ROOT / "work/build/app-kit/kern-after-r.json"
KR_WEIGHT = "800"                               # the title, section and figure styles all set Inter Tight 800
KR_STYLE_KEY = {"title": "t", "section": "s", "figure": "f"}
KR_WIDE_AT = "@media(min-width:48em)"          # the one condition a line's style may hold under
KR_WIDE_CSS = "@media (min-width:48em)"
_KR_DATE = re.compile(r"(?:(?:Mon|Tues|Wednes|Thurs|Fri|Satur|Sun)day,?\s+)?(?:January|February|March|April|May|June|July|August|September|October|"
                      r"November|December)\s+\d{1,2}(?:,\s+\d{4})?\.?")


class KernTable:
    """The font's kerning round r, from the kit's table: after[x] for r then x, before[x] for x then r, and
    before_that[x], the characters that kern before x. Each distinct value has a number, which names its class."""

    def __init__(self, path=None):
        path = path or KR_TABLE
        d = json.loads(Path(path).read_text())
        w = d["weights"][KR_WEIGHT]
        self.after, self.before, self.before_that = w["after_r"], w["before_r"], w.get("before_that", {})
        self.font = d.get("font", {})
        self.after_no = {v: i + 1 for i, v in enumerate(sorted({v for v in self.after.values() if v}))}
        self.before_no = {v: i + 1 for i, v in enumerate(sorted({v for v in self.before.values() if v}))}
        self.after_no[0] = 0

    def stale(self):
        """Why the table no longer describes the font file it names, or None."""
        f = ROOT / str(self.font.get("file", ""))
        if not f.is_file():
            return f"the font file it names is missing ({self.font.get('file')})"
        if hashlib.sha256(f.read_bytes()).hexdigest() != self.font.get("sha256"):
            return "the font file has changed since the table was written; run work/build/app-kit/tools/kern_after_r.py --write"
        return None

    def r_class(self, nxt, wide):
        return ("kw" if wide else "kr") + str(self.after_no[self.after.get(nxt, 0)])

    def cap_class(self, ch, style, wide):
        return ("kwc-" if wide else "kc-") + KR_STYLE_KEY[style] + str(self.before_no[self.before[ch]])

    def css(self, used):
        """The rule for each class in used, the plain ones first, then the 48em ones inside their query."""
        em = lambda v: (f"{v:.4f}".rstrip("0").rstrip(".") + "em") if v else "0"
        val = {}
        for v, n in self.after_no.items():
            val["kr" + str(n)] = val["kw" + str(n)] = em(v)
        for v, n in self.before_no.items():
            for st, k in KR_STYLE_KEY.items():
                val[f"kc-{k}{n}"] = val[f"kwc-{k}{n}"] = f"calc(var(--oa-type-{st}-letter-spacing) + {em(v)})"
        plain = "".join(f".{c}{{letter-spacing:{val[c]}}}\n" for c in sorted(used) if not c.startswith("kw"))
        wide = "".join(f".{c}{{letter-spacing:{val[c]}}}" for c in sorted(used) if c.startswith("kw"))
        if not (plain or wide):
            return ""
        return ("\n/* B26 (Rule 06.4, After r): each r before a letter takes the font's own kerning and none of the style's tracking */\n"
                + plain + (f"{KR_WIDE_CSS}{{{wide}}}\n" if wide else ""))


_KR_REF = re.compile(r"&(?:#\d+|#[xX][0-9A-Fa-f]+|[A-Za-z][A-Za-z0-9]*);")
_KR_PAIR = re.compile(r"r(?=[^\W\d_](?![\u0300-\u036f]))")   # an r that a letter follows
_KR_DECL = re.compile(r"(?:^|[;{\s])letter-spacing\s*:\s*([^;}]+)", re.I)
_KR_VAR = re.compile(r"^var\(\s*--oa-type-(title|section|figure)-letter-spacing\s*\)$")
_KR_VOID = {"area", "base", "br", "col", "embed", "hr", "img", "input", "link", "meta", "param", "source", "track", "wbr"}
_KR_SKIP = {"code", "kbd", "samp", "pre", "template", "option", "select"}   # text the pass leaves as written
_KR_ENDS_P = {"address", "article", "aside", "blockquote", "details", "div", "dl", "fieldset", "figcaption", "figure", "footer",
              "form", "h1", "h2", "h3", "h4", "h5", "h6", "header", "hr", "main", "nav", "ol", "p", "pre", "section", "table", "ul"}
_KR_INLINE = {"a", "abbr", "b", "bdi", "cite", "em", "i", "mark", "q", "s", "small", "span", "strong", "sub", "sup", "u", "wbr"}
_KR_COMPOUND = re.compile(r"::?[A-Za-z-]+(?:\((?:[^()]|\((?:[^()]|\([^()]*\))*\))*\))?|\[[^\]]*\]|[.#]-?[A-Za-z_][\w-]*|\*|[A-Za-z][\w-]*")


_KR_FAMILY = re.compile(r"--oa-type-(title|section|figure)(?:-font-family)?\s*\)|--oa-font-family-display\s*\)")


def kr_track(value, em, block=""):
    """The style a letter-spacing value names (title, section or figure), or None: the style's own token, or the
    token's value written out in em in a block that also sets the display family by a token (a plate drawn at a fixed
    size). A written-out value beside another style's font, such as Rule 06.4's failure plate, an H3 at an early draft's
    tracking, names no style. Returns (style, !important, written out and not counted)."""
    v = value.strip()
    imp = v.endswith("!important")
    if imp:
        v = v[:-10].strip()
    m = _KR_VAR.match(v)
    if m:
        return m.group(1), imp, False
    m = re.fullmatch(r"(-?(?:\d+\.?\d*|\.\d+))em", v)
    if m:
        hits = [n for n in ("title", "section", "figure") if abs(float(m.group(1)) - em[n]) < 1e-9]
        if hits:
            fam = _KR_FAMILY.search(block)
            if fam and "--oa-type-h" not in block:
                return (fam.group(1) if fam.group(1) in hits else hits[0]), imp, False
            return None, imp, True
    return None, imp, False


def kr_selector(sel):
    """One complex selector as a list of (combinator, compound); a compound is a dict. None when it can never match text
    the markup holds (a pseudo-element)."""
    out, comb, i, s = [], " ", 0, sel.strip()
    while i < len(s):
        m = re.match(r"\s*([>+~])\s*|\s+", s[i:])
        if m and m.end():
            comb = m.group(1) or " "
            i += m.end()
            continue
        c = {"tag": None, "cls": set(), "id": None, "attr": [], "scope": False, "fuzzy": False, "spec": [0, 0, 0]}
        j = i
        while j < len(s):
            t = _KR_COMPOUND.match(s, j)
            if not t:
                break
            tok = t.group(0)
            if tok.startswith("::") or tok in (":before", ":after", ":first-line", ":first-letter"):
                return None
            if tok.startswith("."):
                c["cls"].add(tok[1:]); c["spec"][1] += 1
            elif tok.startswith("#"):
                c["id"] = tok[1:]; c["spec"][0] += 1
            elif tok.startswith("["):
                a = re.fullmatch(r"\[\s*([\w:-]+)\s*(?:([~|^$*]?=)\s*[\"']?([^\"'\]]*)[\"']?\s*)?\]", tok)
                c["attr"].append(a.groups() if a else None)
                c["fuzzy"] = c["fuzzy"] or not a or a.group(2) not in (None, "=", "~=")
                c["spec"][1] += 1
            elif tok == ":scope":
                c["scope"] = True; c["spec"][1] += 1
            elif tok.startswith(":"):
                c["fuzzy"] = True
                c["spec"][1] += 0 if tok.startswith(":where(") else 1
            elif tok != "*":
                c["tag"] = tok.lower(); c["spec"][2] += 1
            j = t.end()
        if j == i:
            return [(" ", {"tag": None, "cls": set(), "id": None, "attr": [], "scope": False, "fuzzy": True, "spec": [0, 0, 0], "bad": True})]
        if comb in "+~":
            c["fuzzy"] = True       # a sibling is not on the stack: taken as a match, and named if it decides a line
            comb = " "
        out.append((comb, c))
        comb, i = " ", j
    return out


_KR_SEQ = [0]


def kr_rules(css, rank, em):
    """Every style rule that sets letter-spacing, at any depth: dicts with the parsed selectors, the style the value
    names, the conditions round it (@media, @container, @supports) and its place in the cascade."""
    text = re.sub(r"/\*.*?\*/", "", css, flags=re.S)
    out, stack, i, start = [], [], 0, 0
    while i < len(text):
        ch = text[i]
        if ch in "\"'":
            j = text.find(ch, i + 1)
            i = (j if j > 0 else len(text)) + 1
            continue
        if ch == "{":
            prelude = text[start:i].strip().split(";")[-1].strip()
            stack.append(prelude)
            start = i + 1
            if not prelude.startswith("@") and not any(x.startswith(("@keyframes", "@font-face", "@property", "@page")) for x in stack[:-1]):
                end = text.find("}", i)
                body = text[i + 1:end if end > 0 else len(text)]
                d = _KR_DECL.findall(body) if "{" not in body else []
                if d:
                    _KR_SEQ[0] += 1
                    n = _KR_SEQ[0]
                    track, imp, lit = kr_track(d[-1], em, body)
                    cond = tuple(re.sub(r"\s+", "", x) for x in stack[:-1] if x.startswith("@") and not x.startswith(("@scope", "@layer")))
                    for sel in split_selectors(prelude):
                        parsed = kr_selector(sel)
                        if parsed:
                            spec = [sum(c["spec"][k] for _, c in parsed) for k in range(3)]
                            out.append({"sel": sel, "parts": parsed, "track": track, "imp": imp, "cond": cond,
                                        "key": (imp, spec[0], spec[1], spec[2], rank, n), "value": d[-1].strip(), "lit": lit,
                                        "fuzzy": any(c["fuzzy"] for _, c in parsed)})
        elif ch == "}":
            if stack:
                stack.pop()
            start = i + 1
        elif ch == ";":
            start = i + 1
        i += 1
    return out


def _kr_compound_hit(c, el):
    if c["scope"]:
        return el.get("root", False)
    if c["tag"] and c["tag"] != el["name"]:
        return False
    if c["id"] and c["id"] != el["id"]:
        return False
    if c["cls"] and not c["cls"] <= el["cls"]:
        return False
    for a in c["attr"]:
        if a and a[1] in (None, "=", "~="):
            v = el["attrs"].get(a[0])
            if v is None or (a[1] == "=" and v != a[2]) or (a[1] == "~=" and a[2] not in v.split()):
                return False
    return True


def kr_match(rule, stack, floor):
    """Does the rule's selector match the element on top of the stack? floor is the index of the scope's root (a scoped
    selector's compounds match inside it; :scope matches the root), or 0 for the shell's rules."""
    parts = rule["parts"]
    if not _kr_compound_hit(parts[-1][1], stack[-1]) or (floor and len(stack) - 1 == floor and not parts[-1][1]["scope"]):
        return False

    def up(pi, si):
        # parts[pi] must match an ancestor at or above stack index si, by the combinator that follows it
        if pi < 0:
            return True
        comb = parts[pi + 1][0]
        c = parts[pi][1]
        lo = floor if c["scope"] else floor + (1 if floor else 0)
        if comb == ">":
            return si >= lo and _kr_compound_hit(c, stack[si]) and up(pi - 1, si - 1)
        while si >= lo:
            if _kr_compound_hit(c, stack[si]) and up(pi - 1, si - 1):
                return True
            si -= 1
        return False

    return up(len(parts) - 2, len(stack) - 2)


def kr_wrap(text, style, wide, tab, before=None, wrap=True):
    """One run of text between two tags, in a line of the given style: each r that a letter follows alone in one span,
    and the character before it too where it kerns with r. A character reference is stepped over whole. before is the
    character that stands before the run in the same line, if any. Returns the new text, the count of r spans, the
    count of capitals wrapped, the words left as written for a kerning the spans would lose, the classes used, and the
    run's last character."""
    out, n, caps, left_out, used = [], 0, 0, [], set()
    letter = lambda c: bool(c) and re.fullmatch(r"[^\W\d_]", c) is not None
    span = lambda cls, ch: (f'<span class="{cls}">{ch}</span>' if wrap else ch)
    prev = before                       # the character before the piece being read; None where nothing or a block starts it
    pieces, pos = [], 0
    for m in _KR_REF.finditer(text):
        pieces.append((text[pos:m.start()], None))
        pieces.append((m.group(0), html.unescape(m.group(0))))
        pos = m.end()
    pieces.append((text[pos:], None))
    for t, ref in pieces:
        if ref is not None:             # a reference passes whole; its character still stands before what follows
            out.append(t)
            prev = ref[-1:] or prev
            continue
        i, L = 0, len(t)
        buf = []
        while i < L:
            ch = t[i]
            if ch == "r" and i + 1 < L and letter(t[i + 1]) and not (i + 2 < L and "\u0300" <= t[i + 2] <= "\u036f"):
                left = t[i - 1] if i else prev
                word = lambda: re.search(r"[^\s\u00a0]*$", t[:i]).group(0) + re.match(r"[^\s\u00a0]*", t[i:]).group(0)
                if left in tab.before:
                    # the character before the r kerns with it: it is wrapped too, unless it is no letter (a span holds a
                    # letter, ruling R15), is out of reach (in another element or a reference) or has a character that
                    # kerns with it before it. Then the r stays as written, so no gap differs from today's.
                    far = (t[i - 2] if i > 1 else prev) if i else None
                    if not letter(left) or not i or not buf or buf[-1] != left or far in tab.before_that.get(left, {}):
                        left_out.append(word())
                        buf.append(ch)
                        i += 1
                        continue
                    c = tab.cap_class(left, style, wide)
                    buf[-1] = span(c, left)
                    used.add(c)
                    caps += 1
                c = tab.r_class(t[i + 1], wide)
                buf.append(span(c, "r"))
                used.add(c)
                n += 1
            else:
                buf.append(ch)
            i += 1
        out.append("".join(buf))
        if t:
            prev = t[-1]
    return "".join(out), n, caps, left_out, used, prev


def pair_after_r(page, shell_css, em, wrap=True, tab=None):
    """The page with each r before a letter spanned in every title, section and figure line (see the note above), and
    the record: spans by style, by section of the page and by specimen, what was left out and why, the classes used
    with their rules, and what the pass was unsure of."""
    tab = tab or KernTable()
    rec = {"spans": 0, "capitals": 0, "by_style": {}, "by_section": {}, "by_specimen": {}, "by_class": {}, "wide_only": 0, "runs": 0,
           "left_out": {"tag_between": 0, "soft_hyphen": 0, "reference_between": 0, "svg_text": 0, "svg_text_in": [], "code": 0, "kit_frames": 0,
                        "dates": 0, "dates_in": [], "kerned_before": []},
           "written_out": [], "faults": [], "css": "", "bytes": 0}
    used = set()
    prev_char = None   # the last character of the line so far, while only inline tags have come since
    def index(rules):
        ix = {}
        for r in rules:
            c = r["parts"][-1][1]
            ix.setdefault(sorted(c["cls"])[0] if c["cls"] else ("<" + c["tag"] if c["tag"] else ""), []).append(r)
        return ix

    shell_ix = index(kr_rules(shell_css, 0, em))
    # the scoped style blocks: a specimen's own (@scope ([data-specimen="id"])) and a chapter's plate_css (@scope (#id [data-specimen]))
    by_spec, by_chapter, loose = {}, {}, []
    for m in re.finditer(r"<style\b([^>]*)>(.*?)</style>", page, re.S | re.I):
        attrs, css = m.group(1), m.group(2)
        if "letter-spacing" not in css or re.search(r'\sid="oa-(?:tokens|guide-shell|fonts|photos)"|\sdata-oa-app-kit', attrs):
            continue
        s1 = re.match(r'\s*@scope\s*\(\s*\[data-specimen="([^"]+)"\]\s*\)\s*\{', css)
        s2 = re.match(r"\s*@scope\s*\(\s*#([\w-]+)\s+\[data-specimen\]\s*\)\s*\{", css)
        if s1:
            by_spec.setdefault(s1.group(1), []).extend(kr_rules(css, 2, em))
        elif s2:
            by_chapter.setdefault(s2.group(1), []).extend(kr_rules(css, 1, em))
        else:
            loose.append((m.start(), kr_rules(css, 0.5, em)))
    for at, rules in loose:
        for r in rules:
            if r["track"]:
                rec["faults"].append(f"a style block with no scope sets a title, section or figure tracking ({r['sel']}); the pass reads the "
                                     "shell's style, a chapter's plate_css and a specimen's own style")
    spec_ix = {k: index(v) for k, v in by_spec.items()}
    chap_ix = {k: index(v) for k, v in by_chapter.items()}

    out, pos = [], 0
    stack = [{"name": "#root", "cls": set(), "id": None, "attrs": {}, "state": (None, False), "skip": None}]
    sec, spec, spec_floor, chap = "head and shell", None, 0, None
    pend_r = False    # the last tracked run ended with r, and only inline tags have come since

    def state_of(el_stack, inline_ls):
        """(style, wide only) for the element on top: the cascade's winner among the rules that set letter-spacing, read
        once with every condition off and once with every condition on."""
        el = el_stack[-1]
        parent = el_stack[-2]["state"]
        if inline_ls is not None:
            t, _, lit = kr_track(inline_ls, em, el["attrs"].get("style", ""))
            if lit:
                rec["written_out"].append(f"{spec or sec}: style attribute, {inline_ls.strip()}")
            return (t, False)
        keys = el["cls"] | {"", "<" + el["name"]}
        cands = [r for k in keys for r in shell_ix.get(k, ()) if kr_match(r, el_stack, 0)]
        if spec is not None:
            for ix in (chap_ix.get(chap), spec_ix.get(spec)):
                if ix:
                    cands += [r for k in keys for r in ix.get(k, ()) if kr_match(r, el_stack, spec_floor)]
        if not cands:
            return parent
        base = max((r for r in cands if not r["cond"]), key=lambda r: r["key"], default=None)
        full = max(cands, key=lambda r: r["key"])
        for r in (base, full):
            if r and r["lit"]:
                rec["written_out"].append(f"{spec or sec}: {r['sel']}, {r['value']}")
        b = (base["track"], False) if base else parent
        f = (full["track"], False)
        unsure = False
        for r in {id(x): x for x in (base, full) if x}.values():
            if r["fuzzy"] and (r["track"] or parent[0]):
                rec["faults"].append(f"{spec or sec}: the selector {r['sel']} decides a line and the pass cannot read all of it")
                unsure = True
        if unsure:
            return (None, False)   # the line stays as written, and the warning stops a strict build
        if b[0] == f[0]:
            return b if base else (f if not full["cond"] else b)
        if f[0] and not b[0] and full["cond"] == (KR_WIDE_AT,):
            return (f[0], True)
        rec["faults"].append(f"{spec or sec}: {full['sel']} changes a line's tracking under {' '.join(full['cond'])}; the pass knows one such form, "
                             f"a title, section or figure style from 48em over another style ({KR_WIDE_AT})")
        return (None, False)

    while True:
        m = _TAG.search(page, pos)
        text = page[pos:m.start()] if m else page[pos:]
        if text:
            top = stack[-1]
            style, wide = top["state"]
            skip = top["skip"]
            if style and text.strip():
                if skip == "svg":
                    k = len(_KR_PAIR.findall(_KR_REF.sub(" ", text)))
                    if k:
                        rec["left_out"]["svg_text"] += k
                        if spec not in rec["left_out"]["svg_text_in"]:
                            rec["left_out"]["svg_text_in"].append(spec)
                elif skip == "code":
                    rec["left_out"]["code"] += len(_KR_PAIR.findall(_KR_REF.sub(" ", text)))
                elif skip == "kit":
                    pass
                elif skip is None:
                    if pend_r and re.match(r"[^\W\d_]", text):
                        rec["left_out"]["tag_between"] += 1
                    rec["left_out"]["soft_hyphen"] += len(re.findall(r"r(?:\u00ad|&shy;|&#173;|&#[xX][aA][dD];)[^\W\d_]", text))
                    # an r with a letter written as a character reference after it (r&eacute;): left as written
                    rec["left_out"]["reference_between"] += sum(1 for x in re.findall(r"r(&(?:#\d+|#[xX][0-9A-Fa-f]+|[A-Za-z][A-Za-z0-9]*);)", text)
                                                                if re.fullmatch(r"[^\W\d_]", html.unescape(x)))
                    if _KR_DATE.fullmatch(html.unescape(text).replace("\u00a0", " ").strip()):
                        # a date set as a figure takes no span (DR-425's precedent; Spec 17b)
                        k = len(_KR_PAIR.findall(_KR_REF.sub(" ", text)))
                        rec["left_out"]["dates"] += k
                        if k and spec not in rec["left_out"]["dates_in"]:
                            rec["left_out"]["dates_in"].append(spec)
                        prev_char, k = text[-1], 0
                    else:
                        text, k, caps, lost, cls_used, prev_char = kr_wrap(text, style, wide, tab, before=prev_char, wrap=wrap)
                        used |= cls_used
                        rec["capitals"] += caps
                        rec["left_out"]["kerned_before"] += [f"{spec or sec}: {w}" for w in lost]
                        for c in cls_used:
                            rec["by_class"][c] = rec["by_class"].get(c, 0) + text.count(f'<span class="{c}">')
                    if k:
                        rec["spans"] += k
                        rec["wide_only"] += k if wide else 0
                        rec["by_style"][style] = rec["by_style"].get(style, 0) + k
                        rec["by_section"][sec] = rec["by_section"].get(sec, 0) + k
                        if spec:
                            rec["by_specimen"][spec] = rec["by_specimen"].get(spec, 0) + k
                    rec["runs"] += 1
                    pend_r = page[pos:m.start() if m else len(page)].endswith("r")
            elif text.strip():
                pend_r = False
                prev_char = None
            out.append(text)
        if not m:
            break
        tok = m.group(0)
        out.append(tok)
        pos = m.end()
        if tok.startswith("<!--"):
            continue
        close, name, rest = m.group(1), m.group(2).lower(), m.group(3)
        if name not in _KR_INLINE or name == "wbr":
            prev_char = None
        if name not in _KR_INLINE:
            pend_r = False
        if close:
            for i in range(len(stack) - 1, 0, -1):
                if stack[i]["name"] == name:
                    if spec is not None and i <= spec_floor:
                        spec, spec_floor = None, 0
                    del stack[i:]
                    break
            continue
        if name in _KR_ENDS_P and stack[-1]["name"] == "p":
            stack.pop()
        elif name in ("li", "dt", "dd", "tr", "td", "th") and stack[-1]["name"] in ({"dt", "dd"} if name in ("dt", "dd") else {"td", "th"} if name in ("td", "th") else {name}):
            stack.pop()
        attrs = {k.lower(): html.unescape(v1 if v1 is not None else v2 if v2 is not None else v3 or "")
                 for k, v1, v2, v3 in re.findall(r"""([^\s"'=<>/]+)(?:\s*=\s*(?:"([^"]*)"|'([^']*)'|([^\s"'>]+)))?""", rest)}
        el = {"name": name, "cls": set(attrs.get("class", "").split()), "id": attrs.get("id"), "attrs": attrs, "skip": stack[-1]["skip"]}
        if name == "section" and attrs.get("id") and re.match(r"(chapter|part|contents|appendix|cover|start)\b", attrs.get("class", "")):
            kind = attrs["class"].split()[0]
            sec = ("chapter " + attrs.get("data-chapter", attrs["id"])) if kind == "chapter" else ("appendix" if kind == "appendix" else "front matter and part openers")
            chap = attrs["id"] if kind == "chapter" else None
        elif name == "footer" and "colophon" in el["cls"]:
            sec, chap = "head and shell", None
        void = name in _KR_VOID or tok.endswith("/>")
        if "data-specimen" in attrs and not void:
            spec, spec_floor, el["root"] = attrs["data-specimen"], len(stack), True
        if FRAME_ATTR_KR in attrs:
            el["skip"] = "kit"
            rec["left_out"]["kit_frames"] += 1
        elif el["skip"] != "kit":
            if "code-root" in el["cls"] or name in _KR_SKIP:
                el["skip"] = "code"
            elif name == "svg":
                el["skip"] = "svg"
            elif name == "foreignobject" and el["skip"] == "svg":
                el["skip"] = None
        stack.append(el)
        if el["skip"] == "kit":
            el["state"] = (None, False)
        else:
            ls = _KR_DECL.findall(attrs.get("style", ""))
            own = ls[-1] if ls else (attrs.get("letter-spacing") if el["skip"] == "svg" and "letter-spacing" in attrs else None)
            el["state"] = state_of(stack, own)
        if void:
            stack.pop()
        elif name in _RAW:
            end = re.compile(rf"</{name}\s*>", re.I).search(page, pos)
            stop = end.start() if end else len(page)
            out.append(page[pos:stop])
            pos = stop
    new = "".join(out)
    # the rules for the classes the page uses, at the end of the shell's style block
    rec["css"] = tab.css(used) if wrap else ""
    if rec["css"]:
        at = new.find("</style>", new.find('<style id="oa-guide-shell">'))
        if new.find('<style id="oa-guide-shell">') < 0 or at < 0:
            rec["faults"].append("the page has no shell style block to take the spans' rules")
        else:
            new = new[:at] + rec["css"] + new[at:]
    rec["classes"] = sorted(used)
    rec["bytes"] = len(new.encode()) - len(page.encode())
    rec["faults"] = sorted(set(rec["faults"]))
    rec["written_out"] = sorted(set(rec["written_out"]))
    return new, rec


FRAME_ATTR_KR = "data-oa-page-frame"   # app_plates.FRAME_ATTR: the kit's page frames, drawn and wrapped by the kit


def place_photos(page):
    """Chat 10 (P4-5, contract C1): one rule per photograph the page names, in <style id="oa-photos"> in the head, which draws
    it through every <img data-oa-photo> that names it (CSS content replacement, no script). Each photograph's data must sit
    in the page once. Returns the page and a record: each photograph's uses, the plates that show it and its rule's bytes."""
    names = [n for n in guide_photos.PHOTOS if re.search(r'<img\b[^>]*\sdata-oa-photo="' + re.escape(n) + '"', page)]
    if not names:
        return page, {}
    page = page.replace("</head>", guide_photos.photo_style(names) + "\n</head>", 1)
    rec = {}
    for n in names:
        data = guide_photos.uri(n).split(",", 1)[1]
        probe = data[len(data) // 2:len(data) // 2 + 96]   # a run from the middle of its data, found wherever a copy sits
        copies = page.count(probe)
        if copies != 1:
            R.warn("photographs", f"{n} ({Path(guide_photos.PHOTOS[n]['file']).name}) sits in the page {copies} times; the page carries "
                                  "each photograph once and every plate draws that copy (P4-5, contract C1)")
        plates = []
        for m in re.finditer(r'<img\b[^>]*\sdata-oa-photo="' + re.escape(n) + '"', page):
            st = page.rfind('data-specimen="', 0, m.start())
            plates.append(page[st + 15:page.find('"', st + 15)] if st >= 0 else "?")
        rec[n] = {"file": guide_photos.PHOTOS[n]["file"], "rights": guide_photos.PHOTOS[n]["rights"], "uses": len(plates),
                  "plates": plates, "rule_bytes": len(guide_photos.rule(n).encode()), "copies": copies}
    return page, rec


def weigh(page, sprite_bytes):
    """Bytes by part of the page: head and shell, sprites, each chapter, the appendix and the rest, against the budgets."""
    size = lambda x: len(x.encode())
    parts = {"head and shell": size(page[:page.find("<body")]) + size(page[page.rfind("<script>"):]), "sprites": sprite_bytes}
    # Gate 2 (D2-1697): the embedded fonts weigh as a part of their own, out of the head's share
    fm = re.search(r'<style id="oa-fonts">.*?</style>', page, re.S)
    if fm:
        parts["fonts"] = size(fm.group(0))
        parts["head and shell"] -= parts["fonts"]
    # Chat 10 (P4-5): the photographs, carried once in the head, weigh as their own part, out of every chapter's share
    pm = re.search(r'<style id="oa-photos">.*?</style>', page, re.S)
    if pm:
        parts["photographs"] = size(pm.group(0))
        parts["head and shell"] -= parts["photographs"]
    # Phase 3: the chart kit's style (in the head) and script (before the closing script) weigh as their own part
    kb = guide_charts.kit_bytes(page)
    if kb:
        geo = (guide_charts.KIT_SIZES or {}).get("geo", 0)
        parts["chart kit"] = kb - geo
        if geo:
            parts["map geometry"] = geo
        parts["head and shell"] -= sum(size(m.group(0)) for m in guide_charts.KIT_RE.finditer(page[:page.find("<body")]))
    # Chat 11 (contract C4): the application kit's style for each renderer type sits once in the head and weighs against the
    # chapter whose section first draws a frame of that type (the frames' own style, against the first frame's chapter)
    app_kit = {}
    for m in app_plates.STYLE_RE.finditer(page[:page.find("<body")]):
        app_kit[m.group(1)] = {"bytes": size(m.group(0)), "chapter": None}
        parts["head and shell"] -= size(m.group(0))
    # chat 11 (step 4): the kit's identity sprite at the top of the body, charged with the frames' own style
    sp_ = app_plates.sprite_span(page)
    if sp_:
        app_kit["identity"] = {"bytes": size(page[sp_[0]:sp_[1]]), "chapter": None}
    # chat 11c (weight step c): the atlas pages' repeated drawings, one sprite, charged to the first atlas page's chapter
    sa_ = app_plates.sprite_span(page, "atlas")
    if sa_:
        app_kit["atlas"] = {"bytes": size(page[sa_[0]:sa_[1]]), "chapter": None}
    marks = [(m.start(), m.group(1), m.group(2)) for m in re.finditer(r'<section class="(chapter|part|contents|appendix|cover|start)[^"]*" id="([^"]+)"', page)]
    # chat 12b (Engineer M's find): the guide's own </main> is the page's last; chapter 20's kit frames hold pages with a
    # <main> of their own, and find() stopped at the first of those, so the proofs appendix after it weighed nothing
    end = page.rfind("</main>")
    anchors = {a: n for n, a, *_ in CHAPTERS}
    chapters = {}
    for (start, kind, anchor), nxt in zip(marks, [m[0] for m in marks[1:]] + [end]):
        b = size(page[start:nxt])
        if kind == "chapter" and anchor in anchors:
            for t, rec in app_kit.items():
                first = page.find('data-oa-page-frame=' if t in ("plate", "identity") else 'data-oa-app-type="atlas-page"' if t == "atlas"
                                  else f'data-oa-app-type="{t}"', start, nxt)
                if rec["chapter"] is None and first >= 0:
                    rec["chapter"] = anchors[anchor]
                    b += rec["bytes"]
                    what = {"identity": "its identity masters, drawn once for the page,", "atlas": "its atlas pages' repeated drawings, drawn once for the page,"}
                    R.note(f"application kit: {what.get(t, f'its {t} style,')} "
                           f"{rec['bytes']:,} bytes {'at the top of the body' if t in what else 'in the head'}, weighs in chapter "
                           f"{anchors[anchor]}, the first to draw it (contract C4)")
            chapters[anchors[anchor]] = b
        elif kind == "appendix":
            parts["appendix"] = parts.get("appendix", 0) + b
        else:
            parts["front matter and part openers"] = parts.get("front matter and part openers", 0) + b
    total = size(page)
    for n, b in sorted(chapters.items()):
        if n in guide_charts.CEILING or n in guide_charts.PHASE_4:
            continue   # Phase 3's and Phase 4's chapters: guide_charts.gates() reports them against their own figures (DR-271)
        budget = WEIGHT_BUDGET.get(n, WEIGHT_DEFAULT) * MB
        if b > budget:   # DR-271: reported, never failed
            R.note(f"chapter {n} weighs {b / MB:.2f} MB, over its budget of {budget / MB:.2f} MB, reported (DR-271)")
    for k, b in parts.items():
        if k == "map geometry":
            continue   # guide_charts.gates() weighs it against its allowance and warns past it (R3-2)
        if b > WEIGHT_FIXED.get(k, 0) * MB:   # DR-271: reported, never failed
            R.note(f"page weight: {k} weighs {b:,} bytes, over its budget of {WEIGHT_FIXED.get(k, 0) * MB:,.0f}, reported (DR-271)")
    if total > WEIGHT_PAGE:   # chat 10: reported as the early warning, never failed; past 16 MB guide_charts.gates() stops the build
        R.note(f"page weight: early warning: the page weighs {total / MB:.2f} MB, past the {WEIGHT_PAGE / MB:.1f} MB line "
               f"(the limit is {WEIGHT_LIMIT / MB:.0f} MB); reported, not failed (Gate 3 report, section 9; DR-271)")
    return {"bytes": total, "budget_page": WEIGHT_PAGE, "limit": WEIGHT_LIMIT, "parts": parts,
            "chapters": {n: {"bytes": b, "budget": guide_charts.CEILING.get(n, guide_charts.ALLOCATION[n] if n in guide_charts.PHASE_4
                                                                            else WEIGHT_BUDGET.get(n, WEIGHT_DEFAULT) * MB)} for n, b in sorted(chapters.items())},
            # call 4 (Phase 3 round 1 fix pass): chapter 14's rules with the opener, and its sketch entries whole
            "chapter_14_parts": guide_charts.chapter14_parts(page),
            # chat 11 (contract C4): the application kit's styles, each counted in the chapter named
            "application_kit": app_kit}


# Apply 1 (FE6-07, December 10, 2026): on a phone, Menu is the only way around the guide, and the shell's script runs only
# once 15 MB of page has parsed. So the menu's dialog stands straight after the masthead (a closed dialog draws nothing,
# and the reading order holds), and this short script, written right after it, opens it with showModal(), closes it from
# its button, from a press on the backdrop and from a link inside, and returns focus to Menu unless a link took the
# reader away. A link pressed before its target has parsed is kept in oaLate with the page's scroll place (oaY), and
# guide-shell.js lands on it once the page is whole, unless the reader has scrolled or moved focus since (the
# accessibility lead's ruling R13, item 6: the browser's own rule for a late fragment). guide-shell.js keeps the rest:
# focus on the current place as the menu opens, and each landing's focus.
MENU_JS = ('(function(){var d=document,m=d.getElementById("menu"),b=d.getElementById("menubtn");'
           'b.addEventListener("click",function(){if(!m.open)m.showModal();b.setAttribute("aria-expanded","true")});'
           'd.getElementById("menuclose").addEventListener("click",function(){m.close()});'
           'm.addEventListener("click",function(e){var a=e.target.closest("a[href]"),h=a&&a.getAttribute("href");'
           'if(a){m.oaNav=1;m.oaLate=d.getElementById(h.slice(1))?"":h;m.oaY=scrollY}if(a||e.target===m)m.close()});'
           'm.addEventListener("close",function(){b.setAttribute("aria-expanded","false");if(!m.oaNav)b.focus();m.oaNav=0})})();')


def js_min(src):
    """Apply 1 (the main session's weigh-in, December 10, 2026): the shell's script as the page carries it. Its whole-line
    comments, its indentation and its empty lines stay in guide-shell.js and do not reach the page; nothing else is
    touched, and every line break between statements is kept, so no statement joins another. That is sound only where
    no string or literal runs past a line's end, so a script that holds a template literal or a line ending in a
    backslash is carried as it is, with a warning. --no-weight-pass carries the file whole, to compare."""
    if "`" in src or "\\\n" in src:
        R.warn("shell", "guide-shell.js holds a template literal or a line ending in a backslash, so the page carries it whole, comments included")
        return src
    out = []
    for line in src.splitlines():
        t = line.strip()
        if t and not t.startswith("//"):
            out.append(t)
    return "\n".join(out)


def check_skip_to():
    """FE6-13 (contract C1): each skip_to names a failure plate the page places, other than the plate itself."""
    for where, sid, target in SKIP_TO:
        if target == sid:
            R.warn(where, f"{sid}: skip_to names the plate itself; name its failure plate")
        elif target not in PLATE_KINDS:
            R.warn(where, f"{sid}: skip_to names {target}, a specimen the page does not place, so \"{SKIP_FAILURE_WORDS}\" would land on nothing")
        elif PLATE_KINDS[target] not in ("failure", "avoid"):
            R.warn(where, f"{sid}: skip_to names {target}, a {PLATE_KINDS[target]} plate; \"{SKIP_FAILURE_WORDS}\" lands on a failure case")


# Apply 1 (B33, FE6-04, December 10, 2026): the guide's own search, "Find a rule", Rule 18.15's search in the shell's classes:
# a search landmark, a visible label, a field of type search, Clear the search, one status line and a list of links to
# rules. The page carries it twice, in the masthead's first row from 64em ("d") and at the top of the phone menu ("m"),
# and only one draws at a time. It holds no data: the shell's script builds its list at load from the rule headings and
# the token names already on the page, and takes hidden off once the list is built, so no reader meets a dead field.
# The words are the editor's (Apply 1 notes, "Words for ES", item 4); the list's name is the accessibility lead's (R4).
FIND_LABEL = "Find a rule"
FIND_HINT = "Type a word, a rule number or a token name."
FIND_CLEAR = "Clear the search"
FIND_LIST = "Rules that match"


def find_block(key, sprites):
    """One copy of the search. key "d": the masthead's, whose status line, results and hint sit in a panel under the
    field; key "m": the menu's, where they follow the field in the menu's own flow."""
    def icon(name, cls):
        sid = f"oa-sym-u-{name}-24px"
        if sid not in sprites.symbols:     # a fixture build whose sprite holds no such drawing draws none
            return ""
        return (f'<svg class="{cls}" viewBox="0 0 24 24" aria-hidden="true" focusable="false" data-icon="U-{name}" '
                f'data-icon-family="utility"><use href="#{sid}"/></svg>')
    fid = f"find-{key}"
    label = f'<label class="find-label" for="{fid}">{FIND_LABEL}</label>'
    box = (f'<div class="find-box">{icon("search", "find-ic")}'
           f'<input type="search" id="{fid}" autocomplete="off" spellcheck="false" aria-describedby="{fid}-hint">'
           f'<button type="button" class="find-clear" aria-label="{FIND_CLEAR}" hidden>{icon("close", "find-x")}</button></div>')
    status = f'<p class="find-status" id="{fid}-status" role="status"></p>'
    results = f'<ul class="find-list" id="{fid}-list" aria-label="{FIND_LIST}" hidden></ul>'
    hint = f'<p class="find-hint" id="{fid}-hint">{FIND_HINT}</p>'
    if key == "d":
        # fix turn (the accessibility lead's check 2.3): the panel carries no hidden, so its status region is in the
        # accessibility tree from the start; the shell's style draws nothing of it until the script sets is-open
        return f'<search class="find find--bar" hidden>{label}{box}<div class="find-panel oa-surface-white">{status}{results}{hint}</div></search>'
    return f'<search class="find find--menu" hidden>{label}{box}{hint}{status}{results}</search>'


# Apply 1 (FE6-05, under the accessibility lead's ruling R5, December 10, 2026): the loading aid's switch, in the head, so
# it is set before the first chapter parses. It puts oa-loading on the root only where the browser has both
# content-visibility and scroll anchoring (a browser with no anchoring would move the page under a reader as chapters
# are released), and never with no script, so a page whose script cannot run keeps every chapter in the accessibility
# tree. A browser driven by a test tool (navigator.webdriver) gets the page with no aid unless the tool sets
# window.oaAid first: the sixty-odd check and capture scripts written before the aid measure a page at load, and a
# chapter still waiting would hand them stand-in figures. guide_check.js sets oaAid, so it checks what a reader gets.
# Sixty seconds after the load event the class goes whatever happened, so no fault in a script can leave it on.
#
# FOR ANY SCRIPT THAT OPENS THE BUILT PAGE IN A BROWSER (the main session's ruling, December 10, 2026: the gate stays).
# A script written before the aid needs no change: its browser gets the page with no aid, as it always did.
# A script that wants the page as a reader's browser gets it needs two lines, as guide_check.js has them:
#     await context.addInitScript(() => { window.oaAid = 1; });          // before the page loads
#     await page.waitForFunction(() => !document.documentElement.classList.contains('oa-loading'));   // after each load
# and it measures or shoots only after the second line returns. At rest the page is the same either way.
AID_JS = ('(function(w,c){if(w.CSS&&CSS.supports("content-visibility","auto")&&CSS.supports("overflow-anchor","auto")'
          '&&(!navigator.webdriver||w.oaAid)){c.add("oa-loading");w.addEventListener("load",function(){'
          'setTimeout(function(){c.remove("oa-loading")},6e4)})}})(window,document.documentElement.classList);')


def build(args):
    PICTURES["hidden"].clear()
    PICTURES["open"].clear()
    PLATE_KINDS.clear()
    del SKIP_TO[:], SKIP_SPEC[:]
    app_plates.reset(getattr(args, "app_plates", None))   # chat 11 (contract C4)
    chap_dir = Path(args.chapters).resolve() if args.chapters else GUIDE / "chapters"
    spec_dir = Path(args.specimens).resolve() if args.specimens else GUIDE / "specimens"
    out_path = Path(args.out).resolve() if args.out else DEFAULT_OUT
    tokens = Tokens()
    sprites = Sprites()
    specs = Specimens(spec_dir)
    # DR-203: the code sets rules may show; a --demo build adds the shell's fixture set
    code_dirs = [Path(args.code).resolve()] if getattr(args, "code", None) else [CODE_DIR]
    if args.demo:
        code_dirs.append(SHELL / "fixtures/code")
    codes = CodeSets(code_dirs, tokens.css_names, (SHELL / "guide-shell.css").read_text())
    chapters = load_chapters(chap_dir)
    # Phase 3 (round 0): --pilot DIR adds DIR/chapters/*.json and DIR/specimens/* to the page, for the drawing-method pilot
    pilot = Path(args.pilot).resolve() if getattr(args, "pilot", None) else None
    if pilot:
        chapters.update(load_chapters(pilot / "chapters"))
        ps = Specimens(pilot / "specimens")
        specs.manifest.update(ps.manifest)
        specs.origin.update(ps.origin)
        specs.files.update(ps.files)
    # Gate 2: the fonts inside the page, the edition's words and the "Where to start" page. The front page comes from
    # --front, else from the editor's file on a run over the guide's own chapters, else (a --demo build) the shell's demo
    fonts = Fonts(enabled=not args.chapters or args.demo)
    ed = load_edition()
    front = getattr(args, "front", None)
    start_path = Path(front).resolve() if front else (START_JSON if not args.chapters and START_JSON.exists() else (START_DEMO if args.demo else None))
    start = load_start(start_path) if start_path else None
    demo_num, demo_data = None, None
    missing = [n for n in STAGE_A if n not in chapters]
    if args.demo and missing:
        # the shell's sample chapter fills the first missing chapter, renumbered to it
        demo_num = missing[0]
        fx = json.loads((SHELL / "fixtures/demo-chapter.json").read_text())
        remap = lambda rid: demo_num + "." + str(rid).split(".", 1)[1]
        fx["rules"] = [dict(r, id=remap(r["id"])) for r in fx["rules"]]
        fx["extras"] = [dict(x, after_rule=remap(x["after_rule"])) if x.get("after_rule") else x for x in fx.get("extras", [])]
        demo_data = fx
        specs_fx = Specimens(SHELL / "fixtures/specimens")
        for k, v in specs_fx.manifest.items():
            specs.manifest.setdefault(k, v)
        for k, v in specs_fx.files.items():
            specs.files.setdefault(k, v)

    # The page holds chapters 01 to 08 (placeholders where a file is missing) and any later chapter that has a file.
    order = sorted(set(STAGE_A) | set(chapters))
    present = set(order)
    lines = {n: (chapters.get(n) or {}).get("instruction") or CHAPTER[n][4] for n in order}
    names = {n: (chapters.get(n) or {}).get("title") or CHAPTER[n][2] for n in order}
    rule_anchors = set()
    for n, d in list(chapters.items()) + ([(demo_num, demo_data)] if demo_data else []):
        for r in d.get("rules") or []:
            rule_anchors.add("rule-" + str(r.get("id", "")).replace(".", "-"))
    has_proofs_ids = any(s.startswith("s-proofs-") for s in list(specs.manifest) + list(specs.files)) or (chap_dir / "proofs.json").exists()
    ctx = {"once": {}, "codes": codes, "present": present, "rule_anchors": rule_anchors, "lines": lines, "names": names, "has_proofs": has_proofs_ids,
           "appendix_title": APPENDIX_TITLE, "appendix_line": None, "order": order, "start": start}
    pconf = None
    try:
        pconf = json.loads((chap_dir / "proofs.json").read_text())
        ctx["appendix_title"] = pconf.get("title") or APPENDIX_TITLE
        ctx["appendix_line"] = pconf.get("instruction") or None
    except Exception:
        pass

    amp = svg_inline(AMP_B_24, cls="hinge-amp")
    body = []
    for slug, name, desc in PARTS:
        nums = [n for n in order if CHAPTER[n][3] == slug]
        if not nums:
            continue
        body.append(part_section(slug, name, desc, present, ctx))
        for n in nums:
            if n == demo_num:
                body.append(render_chapter(n, demo_data, specs, tokens, ctx, amp, order.index(n), order, demo=True))
            else:
                try:
                    body.append(render_chapter(n, chapters.get(n), specs, tokens, ctx, amp, order.index(n), order))
                except Exception as ex:  # one malformed file must not stop the page
                    R.warn(f"chapter {n}", f"could not render ({type(ex).__name__}: {ex}); shown as a placeholder")
                    body.append(render_chapter(n, None, specs, tokens, ctx, amp, order.index(n), order))
    proofs_html, has_proofs = proofs_section(chap_dir, specs, ctx)
    if not has_proofs:
        ctx["has_proofs"] = False
    # Round 1 (stage C): the token table chapter 26 places must be what tokens.json makes now (token_table_build.py --check)
    if TOKEN_TABLE_ID in specs.used:
        why = token_table_stale(specs.files.get(TOKEN_TABLE_ID))
        if why:
            R.warn(specs.used[TOKEN_TABLE_ID], why)
    # Call 14 (PR-S5): so must chapter 14's palette plate (palette_spec_build.py --check)
    if PALETTE_SPEC_ID in specs.used:
        why = palette_spec_stale(specs.files.get(PALETTE_SPEC_ID))
        if why:
            R.warn(specs.used[PALETTE_SPEC_ID], why)
    # PR-S5 (chat 12): a specimen a generator printed from the application kit's own outputs (a plate's figures, the exports
    # manifest, the atlas test's report) names each file it read with its SHA-256 in its manifest entry ("kit_inputs"); a
    # file that has changed since means the kit drew again after the generator ran, so the plate prints old figures
    for sid in sorted(specs.used):
        ki = (specs.manifest.get(sid) or {}).get("kit_inputs") or {}
        for rel, want in sorted(ki.items()):
            f = ROOT / rel
            have = hashlib.sha256(f.read_bytes()).hexdigest() if f.is_file() else None
            if have != want:
                R.warn(specs.used[sid], f"{sid} printed {rel} as it was before the kit's last build "
                                        f"({'missing now' if have is None else 'changed since'}); run its generator again (PR-S5)")
    for sid in specs.manifest:
        if sid not in specs.used and not sid.startswith("s-proofs-") and not sid.startswith("s-demo-"):
            R.warn(specs.origin.get(sid, "manifest"), f"specimen {sid} is listed but no chapter places it")
    check_cross_refs(chapters, pconf if isinstance(pconf, dict) else None, specs)
    check_skip_to()   # Apply 1 (FE6-13)
    # Apply 1 (FE6-25): a chapter that prints a token version other than tokens.json's stops the build
    if tokens.final:
        check_token_versions(chapters, pconf if isinstance(pconf, dict) else None, specs, codes)
    for sid in sorted(set(codes.files) - set(codes.used)):
        R.note(f"code set {sid} is in the code folder, and no rule shows it yet")
    # Stage B page weight: a drawing a sprite holds is drawn by <use>. From chapter 09 on, a specimen that inlines one is a
    # warning; earlier chapters' specimens are listed for their owners.
    for sid in sorted(specs.used):
        if sid not in specs.files:
            continue
        syms = sprites.inlined(specs.files[sid].read_text())
        if not syms:
            continue
        ch = re.match(r"s-(\d\d)-", sid)
        msg = (f"{sid} inlines {len(syms)} drawing(s) the sprite holds ({', '.join(sprites.symbols[s][2] for s in syms[:6])}); "
               f"draw each as {sprites.use_tag(syms[0])}")
        if ch and ch.group(1) >= SPRITE_FROM_CHAPTER:
            R.warn(specs.used[sid], msg)
        else:
            R.note(msg)

    css = (SHELL / "guide-shell.css").read_text()
    js = (SHELL / "guide-shell.js").read_text()
    if not getattr(args, "no_weight_pass", False):
        js = js_min(js)   # Apply 1: the script's comments stay in its file
    used_vars = set(re.findall(r"var\((--oa-[a-z0-9-]+)", css))
    tok_css = tokens.stylesheet()
    defined = set(re.findall(r"(--oa-[a-z0-9-]+)\s*:", tok_css))
    missing = sorted(used_vars - defined)
    if missing:
        R.warn("shell", f"the shell uses {len(missing)} custom properties the token stylesheet does not define: {', '.join(missing[:8])}")
    # D2-402, stage B: every token in the mark family and the utility icon family has a reader in the page, a var() in
    # the shell's or a placed specimen's CSS, so the guide and tokens.css cannot drift apart unseen. guide_check.js
    # then measures the drawn marks against the token values (markTokens). Promotion: a utility icon drawn from the
    # sprite reads its line token through the build's parity test (Sprites.parity), once the page is assembled below.
    readers = css + "".join(specs.files[s].read_text() for s in specs.used if s in specs.files)
    unread = sorted(n for n in defined if n.startswith(READ_FAMILIES) and f"var({n}" not in readers) if tokens.final else []
    # Round 2: chapter 11's plates read the mark tokens and the shell no longer does, so a page without chapter 11 asks
    # for no mark reader (as guide_check.js's markTokens asks only where chapter 11 is in the page)
    if "11" not in chapters:
        unread = [n for n in unread if not n.startswith("--oa-component-mark-")]

    wm24 = svg_inline(WORDMARK_24, label="Oath & Action", cls="wm wm-24")
    wm16 = svg_inline(WORDMARK_16, label="Oath & Action", cls="wm wm-16")
    # Apply 3b (B30, DR-500; rulings R-A and R11): the display master as the home link's third drawing, 24 px tall, each a
    # named image and one displayed at any width and density (the shell's rules beside .home .wm). A pixel master draws
    # where a CSS pixel is one device pixel; the display master draws on every other screen, but that at 16 px tall the
    # 16 px master keeps every screen under 2x (option a).
    wm_d = svg_inline(WORDMARK_DISPLAY, label="Oath & Action", cls="wm wm-d", height=24)
    # the cover's h1 names the guide in full, so the display wordmark above it is hidden from assistive technology
    wm_display = svg_inline(WORDMARK_DISPLAY, cls="cover-wm")
    # Apply 1 (B15, FE1-11; the design director's spec 4): ampersand B's display master, unchanged, in the cover's ink,
    # last in the cover. From 90em the shell's style stands it at the cover's right edge, 26rem tall, on the rule that
    # opens Contents, with its lowest quarter under that rule (32 percent of its ink, inside Rule 04.8's 25 to 40) and its
    # beak whole. Under 90em it does not draw. It is decoration, so it is hidden from assistive technology.
    cover_amp = f'<div class="cover-amp" aria-hidden="true">{svg_inline(AMP_B_DISPLAY)}</div>' if AMP_B_DISPLAY.exists() else ""
    # CD-A5 (Gate 2 fix pass): the build time in UTC, as chapter 19's results give theirs
    built = datetime.datetime.now(datetime.timezone.utc).strftime("%B %-d, %Y at %H:%M UTC")
    n_real = len(chapters)
    n_rules = sum(len(d.get("rules") or []) for d in chapters.values())
    n_specs = len(specs.used)
    appendix_title = ctx.get("appendix_title", APPENDIX_TITLE)
    # The page's scope in words, from the chapters it holds: "Chapters 01 to 08" or "Chapters 01 to 08 and 11"
    scope = chapter_span(order)
    only_foundations = all(CHAPTER[n][3] == "foundations" for n in order)
    scope_long = f"{scope}, the Foundations part" if only_foundations and order == STAGE_A else scope
    appendix_tail = ((", with an appendix of identity proofs." if appendix_title == APPENDIX_TITLE else f", with the appendix “{appendix_title}”.")
                     if has_proofs else ".")
    edition_line = f"{scope_long}, in draft, {EDITION_DATE}" + appendix_tail
    folio_right = f"Draft of {EDITION_DATE}"
    title_words = "Foundations draft" if only_foundations else "draft of " + scope[0].lower() + scope[1:]
    desc_words = f"{scope_long}, in draft."
    search_words = ""
    # Gate 2 (D2-1702): the edition line, the cover's folio and the title in the editor's words, with the build's date
    if ed:
        # CD-A4: month, day and year joined by no-break spaces, so the date never breaks across a line
        day = datetime.datetime.now(datetime.timezone.utc).strftime("%B %-d, %Y").replace(" ", "\u00a0")
        fill = lambda t: html.unescape(t).replace("{date}", day).replace("{scope}", scope).replace("{scope_lower}", scope[0].lower() + scope[1:])
        edition_line = fill(ed["edition"]) + appendix_tail
        folio_right = fill(ed["cover_folio"])
        title_words = fill(ed["title"])
        desc_words = fill(ed["description"])
        # MS15d-1 (chat 16): the host's search tag, two to four plain sentences on what the page is, in the editor's words
        search_words = fill(ed["search"]) if ed.get("search") else ""
    # Apply 1 (FE1-11 with FE12-11; FE13-01, B15): the cover's paragraph and the colophon's Editorial commitment row, in the
    # editor's words (edition.json's cover_purpose and commitment_row). A build without them keeps the cover's old sentence
    # and prints no row.
    cover_purpose = ("This guide holds the rules for everything Oath & Action publishes, for the staff, partners, designers and developers "
                     "who make it.")
    commitment = None
    if ed:
        cover_purpose = html.unescape(str(ed.get("cover_purpose") or cover_purpose))
        cr = ed.get("commitment_row")
        if isinstance(cr, dict) and str(cr.get("label") or "").strip() and str(cr.get("text") or "").strip():
            commitment = (html.unescape(str(cr["label"])).strip(), html.unescape(str(cr["text"])).strip())
            if LOCKED["commitment"] not in commitment[1]:
                R.warn("edition.json", f"commitment_row does not hold the editorial commitment word for word (“{LOCKED['commitment']}”)")
        elif cr is not None:
            R.warn("edition.json", "commitment_row needs a label and a text; the colophon prints no Editorial commitment row")
    type_row = ("Inter Tight for display, Inter for reading and interface, Lora Italic for quoted lines. All three are published under the SIL Open "
                "Font License 1.1 and load from Google Fonts in this draft.")
    if ed and fonts.ok:
        type_row = ed["type_row"]
    elif fonts.ok:
        R.warn("edition.json", "the page carries its fonts, and no edition.json gives the colophon's Type row new words, so it still says they load from Google Fonts")
    start_title = no_links(inline(start["title"])) if start else None
    n_found = sum(1 for n in STAGE_A if n in chapters)
    count_line = (f"{n_real} chapters, {n_rules} rules and {n_specs} specimens." if n_found == len(STAGE_A) else
                  f"{n_found} of {len(STAGE_A)} Foundations chapters written so far, with {n_rules} rules and {n_specs} specimens in all; placeholders hold the rest.")
    folio = f"Foundations, {scope[0].lower() + scope[1:]}" if only_foundations else scope
    # C-S10, RP-S10: each arrow stays with the pillar after it, so the line breaks whole
    arr = '<span class="arr" aria-hidden="true">→</span>'
    pillars = LOCKED["pillars"][0] + "".join(f' <span class="nw">{arr} {p}</span>' for p in LOCKED["pillars"][1:])
    # The colophon's link is the page's one copy of tokens.css. data-oa-zip holds the zip the shell offers through the
    # host where one answers (DR-192, D2-964), and the two data-oa-*-words say what the button gives on each path.
    dl_tokens = (f' <a id="tokens-download" data-oa-file data-oa-file-words="{tokens.css_words}" href="{tokens.download_uri}" download="{tokens.download_name}" data-oa-zip="{tokens.zip_b64}" '
                 f'data-oa-zip-name="{tokens.zip_name}" data-oa-css-words="{tokens.css_words}" data-oa-zip-words="{tokens.zip_words}">{tokens.css_words}</a>.' if tokens.final else "")

    # D2-1133 (stage C): the guide stays light whatever the device asks. tokens.css follows the device's dark setting
    # (DR-204), and data-oa-theme="light" on the root wins over it, so a plate shows a piece at its true colors.
    page = f"""<!doctype html>
<html lang="en" data-oa-theme="light">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="color-scheme" content="only light">
<title>Oath &amp; Action Brand Guide, Edition 06: {e(title_words)}</title>
{f'<meta name="claude:search" content="{e(search_words)}">' + chr(10) if search_words else ""}<meta name="description" content="Oath &amp; Action Brand Guide, Edition 06: the rules for everything Oath &amp; Action publishes. {e(desc_words)}">
<meta name="generator" content="work/build/scripts/phase-2/guide_build.py">
<meta name="guide-build" content="{e(json.dumps({"chapters": sorted(chapters), "placeholders": sorted(set(STAGE_A) - set(chapters)), "tokens": "tokens.css" if tokens.final else "draft", "demo": bool(args.demo), "fonts": "embedded" if fonts.ok else "google", "start": bool(start)}))}">
<script>{AID_JS}</script>
{fonts.head()}
<style id="oa-tokens">
{tok_css}
</style>
<style id="oa-guide-shell">
{css}
</style>
</head>
<body class="oa-surface-newsprint">
<a class="skip" href="#main">Skip to main content</a>
<a class="skip" href="#contents">Skip to contents</a>
<header class="masthead">
  <div class="mh-bar">
    <a class="home" href="#top" data-red="signature">{wm24}{wm16}{wm_d}</a>
    <span class="edition"><span class="edition-k">Brand Guide</span> Edition 06</span>
    {find_block("d", sprites)}
    <nav class="partnav" aria-label="Parts"><ul>
      <li><a href="#contents" data-part-link="contents">Contents</a></li>
      {"".join(f'<li><a href="#part-{s}" data-part-link="{s}">{e(n)}</a></li>' for s, n, _ in PARTS if any(CHAPTER[x][3] == s for x in order))}
      {'<li><a href="#proofs" data-part-link="appendix">Appendix</a></li>' if has_proofs else ''}
    </ul></nav>
    <button class="menubtn" id="menubtn" type="button" aria-haspopup="dialog" aria-expanded="false" aria-controls="menu"><svg class="bars" viewBox="0 0 24 24" aria-hidden="true" focusable="false" data-icon="U-menu" data-icon-family="utility"><use href="#oa-sym-u-menu-24px"/></svg>Menu</button>
  </div>
  <p class="where" id="where" aria-hidden="true">Cover</p>
</header>
<dialog class="menu" id="menu" aria-labelledby="menu-h">
  <div class="menu-inner">
    <div class="menu-head"><h2 id="menu-h" class="menu-title">Contents</h2><button type="button" class="menu-close" id="menuclose">Close the menu</button></div>
    <p class="menu-where">You are in <strong id="menu-where-text">Cover</strong>.</p>
    <div class="menu-scroll">
      {find_block("m", sprites)}
      <nav aria-label="Guide contents">{nav_list("menu", present, has_proofs, menu=True, appendix_title=appendix_title, start_title=start_title, proof_groups=proof_group_ids(chap_dir))}</nav>
    </div>
  </div>
</dialog>
<script>{MENU_JS}</script>
<div class="frame">
  <nav class="rail" aria-label="Chapters">{nav_list("rail", present, has_proofs, appendix_title=appendix_title, start_title=start_title, proof_groups=proof_group_ids(chap_dir))}<p class="rail-more" aria-hidden="true">More below</p></nav>
  <main id="main" tabindex="-1" data-view-root="overview">
    <section class="cover" id="top" data-track="front" data-label="Cover">
      <p class="cover-folio"><span>{e(folio)}</span> <span>{e(folio_right)}</span></p>
      <div class="cover-mark" data-red="signature">{wm_display}</div>
      <h1 class="cover-h1"><span class="vh">Oath &amp; Action </span>Brand Guide, Edition 06</h1>
      <p class="tagline">{e(LOCKED["tagline"])}</p>
      <p class="pillars">{pillars}</p>
      <p class="cover-purpose">{e(cover_purpose)}</p>
      <p class="cover-start"><a href="#contents">Open the contents</a>{f' <a href="#start">{start_title}</a>' if start else ''}</p>
      {cover_amp}
    </section>
    {contents_section(present, has_proofs, ctx)}
    {start_section(start, ctx) if start else ''}
    {"".join(body)}
    {proofs_html}
  </main>
</div>
<footer class="colophon oa-surface-charcoal" id="colophon" data-track="back" data-label="Colophon">
  <div class="colophon-inner">
    <p class="colophon-k">Colophon</p><p class="return" hidden></p>
    <dl class="colophon-list">
      <div><dt>Edition</dt><dd>Oath &amp; Action Brand Guide, Edition 06. {e(edition_line)}</dd></div>
      <div><dt>Contact</dt><dd>The editor. Ask the editor for any file this guide lists. Every co-branded piece goes to Dustin Cathcart, or an editor he names, before it prints or posts. An address follows once our web address is settled.</dd></div>
      {f'<div><dt>{e(commitment[0])}</dt><dd>{e(commitment[1])}</dd></div>' if commitment else ''}
      <div><dt>Approval</dt><dd>Dustin Cathcart, Founder and Editor, approves every change to these rules.</dd></div>
      <div><dt>Type</dt><dd><p class="colophon-p">{inline(type_row)}</p>{license_block(fonts, ed)}</dd></div>
      <div><dt>Tokens</dt><dd>{("Every color, size and space on this page comes from tokens.css, inlined when the page was built." + dl_tokens) if tokens.final else "This build carries a provisional token block, because tokens.css was not there yet."}</dd></div>
      <div><dt>Built</dt><dd>{e(built)}, from the guide&#8217;s source files: {e(count_line)}</dd></div>
    </dl>
    <p class="colophon-back"><a href="#contents">Back to contents</a></p>
    {sign_off()}
  </div>
</footer>
<script>
{js}
</script>
</body>
</html>
"""
    if start:
        page = resolve_start(page, start, ctx)   # stops the build on an href that matches no id (Gate 2 brief)
    # Phase 3: every chart placeholder becomes the kit's figure, by the chosen drawing method (contract C7)
    chart_dirs = [spec_dir] + ([pilot / "specimens"] if pilot else [])
    page, charts = guide_charts.expand(page, getattr(args, "chart_method", None) or guide_charts.DEFAULT_METHOD, chart_dirs, R.warn, note=R.note)
    sprites.check_res(page)
    page, sprite_bytes, sprite_counts = sprites.inject(page)
    page, photo_rec = place_photos(page)   # chat 10 (P4-5): each named photograph once, in the head
    # chat 11 (contract C4): the application kit's style for each renderer type the page placed, once, in the head
    app_styles = app_plates.head_styles()
    if app_styles:
        page = page.replace("</head>", app_styles + "\n</head>", 1)
    # chat 11 (step 4): the identity masters the kit's frames draw by <use>, once for the page, at the top of the body
    app_sprite = app_plates.body_sprite()
    if app_sprite:
        bi = page.find(">", page.find("<body")) + 1
        page = page[:bi] + app_sprite + page[bi:]
    page, n_whole = keep_ids_whole(page)   # D2-975
    # Apply 3b, stage 3 (B26): the pair after r in every title, section and figure line, last of the passes that add markup
    kr_em = {k: float(v) for k, v in re.findall(r"--oa-type-(title|section|figure)-letter-spacing:\s*(-?[\d.]+)em", tok_css)}
    kr_record = None
    if len(kr_em) == 3 and not getattr(args, "no_kr", False):
        try:
            kr_tab = KernTable()
        except Exception as ex:
            kr_tab = None
            R.warn("space after r", f"the kerning table work/build/app-kit/kern-after-r.json could not be read ({type(ex).__name__}: {ex}); "
                                    "the page is built without the spans")
        if kr_tab:
            why = kr_tab.stale()
            if why:
                R.warn("space after r", f"kern-after-r.json: {why}")
            page, kr_record = pair_after_r(page, css, kr_em, tab=kr_tab)
            for f in kr_record["faults"]:
                R.warn("space after r", f)
            for w in kr_record["left_out"]["kerned_before"]:
                R.note(f"space after r: left as written, since a span would lose a kerning before it: {w}")
    if tokens.final:
        unread = [n for n in unread if n not in sprites.parity(tokens)]
        if unread:
            R.warn("tokens", f"{len(unread)} token(s) in the mark or utility icon family have no reader in the page: {', '.join(unread[:6])}")
    # the weight pass (Phase 3, round 0): comments and ignorable white space out of every style block, and each shown PNG
    # compressed again with the same pixels; proved the same page by weight_pass_proof.js. --no-weight-pass skips it.
    pass_record = None
    if not getattr(args, "no_weight_pass", False):
        page, pass_record = weight_pass.run(page)
    # Chat 13b (DR-331, Phase 4 board 1 item 3): combination C1, four steps that take bytes off the page and change no pixel,
    # proved by work/build/scripts/phase-4/weight/run.sh --proof (C1 off and on from one tree). --no-c1 skips them.
    c1_record = None
    if not getattr(args, "no_c1", False) and (not C1_ASKED_ONLY or getattr(args, "c1", False)):
        page, c1_record = c1_steps.run(page, anchor=CHAPTER["20"][1])
        b = c1_record["3b"]
        if b["refused"]:
            R.warn("page weight", f"C1 3b: {len(b['refused'])} file(s) in work/build/cache/png/ decode to other pixels than the PNG they are "
                                  f"named for (first {b['refused'][0][:16]}...); the page keeps the PNG as it was. Fill the cache again "
                                  "(c1.py --fill-cache)")
        if b["not_in_cache"]:
            R.note(f"page weight: C1 3b: {len(b['not_in_cache'])} PNG(s) the page shows have no entry in work/build/cache/png/ and stay as the "
                   "weight pass left them; work/build/scripts/phase-4/weight/c1.py --fill-cache adds them")
        a = c1_record["3a"]
        R.note(f"page weight: C1 (DR-331) took {c1_record['bytes_saved']:,} bytes off the page: 3a plate styles drawn once "
               f"{a['bytes_saved']:,} ({a['blocks_dropped']} of {a['blocks']} blocks; {len(a['specimens_kept_whole_by_the_cascade_check'])} "
               f"specimen(s) keep their own, where moving a block would change the order of their scoped rules), 3b PNGs from the lossless "
               f"cache {b['bytes_saved']:,} ({b['images_replaced']} images), 3c chapter 20's repeated drawings by <use> "
               f"{c1_record['3c']['bytes_saved']:,} ({c1_record['3c']['groups']} drawings, {c1_record['3c']['copies_by_use']} copies), "
               f"3d three characters as themselves {c1_record['3d']['bytes_saved']:,}; --no-c1 builds without them")
    # Chat 15b (CR-M1): a word key a generator never filled prints as ⟦key⟧ (V33's tripwire); the page carries none, so the
    # strict build fails on the first one left, as the kit's own builds do
    stand_ins = sorted(set(re.findall("\u27e6[^\u27e7]{0,120}\u27e7", page)))
    if stand_ins:
        R.warn("word keys", f"{len(stand_ins)} word key stand-in(s) printed in the page, first {stand_ins[0]}: the generator that "
                            "wrote it printed a key in place of the editor's words (CR-M1)")
    weights = weigh(page, sprite_bytes)
    weights["pass"] = pass_record
    weights["c1"] = c1_record
    weights["sprites"] = sprite_counts
    weights["fonts_files"] = fonts.bytes
    # DR-271: allocations come back as notes; the page's 16 MB limit stops the build, and the projection still warns
    stop, projection = guide_charts.gates(weights, charts, fonts.bytes if fonts.ok else 0, present, R.warn, lambda w, m: R.note(f"{w}: {m}"))
    weights["projection"] = projection
    # Chat 13b (DR-331, option 1b): chapters 22 to 25, 27 and 28 estimated from units measured on this page, low, mid and high,
    # with the projection each gives, printed beside the build's projection (work/build/scripts/phase-4/weight/forecast.py)
    fc = weight_forecast.beside(page, weights, projection, guide_charts.ALLOCATION, guide_charts.IN_PROGRESS) if not stop else None
    if fc:
        R.note(weight_forecast.line(fc))
    weights["forecast"] = fc
    # board 1 apply (item 3): chapter 14's share per plate, printed with every build that carries the chart kit
    if projection.get("chapter_14_per_plate"):
        R.note(projection["chapter_14_per_plate"]["line"])
    for cid, v in sorted((projection.get("far_over_approved") or {}).items()):
        R.note(f"chart {cid} weighs {v['bytes']:,} bytes, over three times its tier's average of {v['tier_average']:,}; approved on board 1 "
               f"at up to {v['board_1_bytes']:,} bytes, so listed here and not failed")
    weights["charts"] = charts
    weights["chart_method"] = (getattr(args, "chart_method", None) or guide_charts.DEFAULT_METHOD) if charts else None
    out_path.parent.mkdir(parents=True, exist_ok=True)
    if stop:
        R.warn("page weight", stop)
    else:
        out_path.write_text(page)
    report = {
        "page": str(out_path.relative_to(ROOT)) if ROOT in out_path.parents else str(out_path),
        "built": datetime.datetime.now().isoformat(timespec="seconds"),
        "chapters": sorted(chapters), "placeholders": sorted(set(STAGE_A) - set(chapters)),
        "rules": n_rules, "specimens_placed": n_specs, "tokens": "tokens.css" if tokens.final else "provisional from the schema draft",
        "demo": bool(args.demo), "bytes": len(page.encode()), "weight": weights, "ids_held_whole": n_whole,
        "fonts": {"embedded": fonts.ok, "files": len(fonts.rows), "file_bytes": fonts.bytes, "page_bytes": weights["parts"].get("fonts", 0),
                  "manifest": str(FONT_MANIFEST.relative_to(ROOT)) if fonts.ok else None},
        "start": {"file": str(start_path.relative_to(ROOT)) if start_path and ROOT in start_path.parents else (str(start_path) if start_path else None),
                  "routes": [{"id": r["id"], "steps": len(r["steps"]), "later": sum(1 for x in r["steps"] if x["later"])} for r in start["routes"]] if start else None},
        "warnings": R.warnings, "notes": R.notes,
        # call 11: the image stages heard by their alt alone, and those whose alt lacks a word, whose words stay open
        "pictures": {"hidden": len(PICTURES["hidden"]), "open": len(PICTURES["open"]), "open_stages": sorted(PICTURES["open"])},
        # Apply 1 (FE10-21, FE6-13): the plates that take "Skip this specimen", each with its Tab stops as built and the
        # controls its closed disclosures hold, and the plates that link to their failure case
        "skip_links": {"over": SKIP_SPEC_OVER, "skip_this_specimen": list(SKIP_SPEC), "skip_to_failure": [{"specimen": a, "to": b} for _, a, b in SKIP_TO]},
        # chat 10 (P4-5): each photograph the page carries once, its uses and the plates that show it
        "photographs": photo_rec,
        # Apply 3b, stage 3 (B26): the pair after r, spans by style, by section and by specimen, and what the pass left out
        "pair_after_r": kr_record,
    }
    rep_path = out_path.with_name(out_path.stem + "-Build-Report.json")
    rep_path.write_text(json.dumps(report, indent=1, ensure_ascii=False))
    # D3-1497 (round 3 fix pass, second pass): a build of the guide's own chapters records chapter 14's share per plate
    # where the chart kit reads it, so `oa-chart.mjs build` prints the figure this report gives; fixture builds and the
    # self-test (--chapters) and demo builds leave it alone. Call 14 (PR-S11): only when its figures change
    pp = projection.get("chapter_14_per_plate")
    if pp and not args.chapters and not args.demo and not stop:
        write_kit_share(KIT_SHARE, pp, report["built"])
    if not args.quiet:
        rel = report["page"]
        print(f"wrote {rel} ({len(page.encode()):,} bytes): {n_real} chapter file(s), {len(report['placeholders'])} placeholder(s), "
              f"{n_rules} rules, {n_specs} specimens, tokens: {report['tokens']}")
        for w in R.warnings:
            print(f"  warning [{w['where']}] {w['message']}")
        for nt in R.notes:
            print(f"  note: {nt}")
        print(f"  report: {rep_path.relative_to(ROOT) if ROOT in rep_path.parents else rep_path}")
    if stop:
        print(f"STOPPED: {stop}; the page was not written", file=sys.stderr)
        return 3
    return 1 if (args.strict and R.warnings) else 0


# ---------------------------------------------------------------------------------------------------------------
# Self-test (apply pass, November 7, 2026): fixture chapters in a temporary folder, one scenario per check, each with
# the warnings it must raise and the ones it must not. The fixtures are throwaway; nothing in the repository changes.
# ---------------------------------------------------------------------------------------------------------------
# Chat 13b: the self-test's fixtures build without C1 unless a scenario asks for it ("c1": True), since their expectations
# read the page's markup as the build assembles it; C1 has its own self-test (c1.py --self-test) and its pixel proof
C1_ASKED_ONLY = False


def css_written(frag):
    """A fragment of CSS as the weight pass leaves it on the page; text that is no CSS comes back as it was."""
    try:
        return weight_pass.css_min(frag)
    except ValueError:
        return frag


def self_test():
    """The fixtures build without C1 unless a scenario asks for it (C1_ASKED_ONLY, above)."""
    global C1_ASKED_ONLY
    C1_ASKED_ONLY = True
    try:
        return _self_test()
    finally:
        C1_ASKED_ONLY = False


def _self_test():
    import shutil
    import tempfile
    global R, LEGACY_FILE, SPRITE_ROOT, CONSTRUCTION
    kept_legacy, kept_root, kept_list = LEGACY_FILE, SPRITE_ROOT, CONSTRUCTION

    def rule(rid, extra=None):
        r = {"id": rid, "title": f"Rule {rid} in a fixture.", "rule": "A fixture rule.", "why": {"text": "A fixture.", "basis": "Design judgment"}}
        r.update(extra or {})
        return r

    def chapter(num, anchor, title, rules, **more):
        return dict({"number": num, "anchor": anchor, "title": title, "instruction": f"Read the {title.lower()} fixture.",
                     "intro": ["A fixture chapter."], "rules": rules}, **more)

    ch01 = chapter("01", "purpose", "Purpose", [rule("01.1", {"builders": "Rule 08.8 sets the grid and icon that may lead a kicker, after Rule 01.1."})])
    old08 = chapter("08", "signal-grid", "The Signal Grid", [rule(f"08.{k}") for k in range(1, 10)])
    new08 = chapter("08", "lockmark", "The lockmark", [rule("08.1"), rule("08.2"), rule("08.3")])
    ch11 = chapter("11", "icons", "Status and utility icons", [rule("11.1"), rule("11.2")])
    gap08 = chapter("08", "lockmark", "The lockmark", [rule("08.1"), rule("08.3", {"correct": {"specimen": "s-test-old", "caption": "A fixture."}}),
                                                       rule("08.4", {"failure": {"specimen": "s-test-condensed", "caption": "A fixture."}})])
    xref01 = chapter("01", "purpose", "Purpose", [rule("01.1", {"rule": "Rules 08.1 to 08.3 place it. Rule 08.3 holds. See <a href=\"#rule-08-7\">the old composer</a>."})])
    specs = {"s-test-old.html": "<p>Lockmark 40 px, bottom right, inside the margin (Rule 08.2)</p>",
             "s-test-condensed.html": '<img data-inline src="work/build/assets/identity/wordmark-condensed/20261028_Wordmark-Condensed-24px-Master.svg" alt="Oath &amp; Action">'}
    manifest = {"s-test-old": {"chapter": "08", "rule": "08.3", "alt": "A lockmark drawn as Rule 08.5 sets it, at true size.", "notes": "fixture"},
                "s-test-condensed": {"chapter": "08", "rule": "08.4", "alt": "The condensed wordmark, a fixture at true size.", "notes": "fixture"}}
    # While LEGACY_FILE holds chapter 08 (the apply pass), the old name alone is read with a note; once the map is
    # emptied, the build expects 08-lockmark.json and the old name alone is a warning.
    legacy_on = LEGACY_FILE.get("08") == "signal-grid"
    lab_specs = {"s-lab-own.html": '<p><span class="illus">Illustrative</span> A notice.</p>', "s-lab-none.html": "<p>A notice.</p>",
                 "s-lab-flow.html": "<p>A notice that flows.</p>"}
    lab_manifest = {"s-lab-own": {"chapter": "08", "rule": "08.1", "width_px": 1400, "alt": "A wholly invented notice, a fixture.", "illustrative": True, "notes": "fixture"},
                    "s-lab-none": {"chapter": "08", "rule": "08.1", "width_px": 360, "fit_switch": False, "alt": "A wholly invented notice, a fixture.", "illustrative": True, "notes": "fixture"},
                    "s-lab-flow": {"chapter": "08", "rule": "08.2", "alt": "A notice that flows with the page, a fixture.", "notes": "fixture"}}
    lab08 = chapter("08", "lockmark", "The lockmark", [rule("08.1", {"correct": {"specimen": "s-lab-own", "caption": "A fixture."}, "failure": {"specimen": "s-lab-none", "caption": "A fixture."}}),
                                                       rule("08.2", {"correct": {"specimen": "s-lab-flow", "caption": "A fixture."}})])

    # Sprite families as fixtures (promotion, November 10, 2026), named and rooted as the promotion brief sets the finals,
    # made from the October set and the approved option files, which stay as the record (D2-718). Every scenario reads
    # the full set unless it names another; the faulty set lacks the pillar folder and holds the faults the build names.
    # Promotion C (November 11, 2026): the full set adds the masters of all 41 on the list, CL-075 Housing from the
    # approved option A, the fourth family (fit-24/, the 37 fits from the approved option files under their in-use
    # names), DR-208's Pause and Filter in svg-16 with the files they replace in utility/_archive/, and a superseded
    # pillar fit in pillar-icons/_archive/; no file in an _archive/ may reach the sprite. "fits" holds the new family's
    # faults: a fit missing, one off the list, a pillar fit in fit-24/, a 16 px file, a second file, a red-black file
    # and a fit whose master is missing.
    list41 = list_of_41() or ()
    fit_src = ASSETS / "civic-line-24-fit/svg"

    def families(root, kind="full"):
        faulty = kind == "faulty"
        cl = root / "civic-line-v6/black"
        cl.mkdir(parents=True)
        october = ASSETS / "civic-line/black"
        ids = ("CL-019", "CL-024") if faulty else tuple(sorted(set(list41) | {"CL-025", "CL-029"}))
        for cid in ids:
            if kind == "fits" and cid == "R-45":
                continue   # a fit whose master is missing
            src = next(october.glob(f"*-{cid}-*-Black.svg"))
            shutil.copyfile(src, cl / src.name)
        if not faulty:   # CL-075 Housing, as the icon designer names and keys it (DR-207, D2-1262)
            s = (ASSETS / "civic-line-new-topics/svg/20261110_Housing-Option-A-Black.svg").read_text()
            (cl / "20261111_Oath-And-Action-Civic-Line-CL-075-Housing-Black.svg").write_text(s.replace(' data-id="Housing"', ' data-id="CL-075"', 1))
        # Apply 1 (B33): the full set holds Search, the magnifier of the guide's own search; the faulty set does not, and
        # the search then draws no magnifier
        utility = {"24": [("Menu", "A"), ("Close", "A")] + ([] if faulty else [("Success", "A"), ("Search", "A")]), "16": [] if faulty else [("Close", "A")]}
        for size, names in utility.items():
            d = root / f"utility/svg-{size}"
            d.mkdir(parents=True)
            for nm, opt in names:   # Success option A for its mask, the one utility drawing that carries one
                s = re.sub(r'\sdata-option="[^"]*"', "", (ASSETS / f"utility-icons/svg-{size}/20261109_Utility-{nm}-Option-{opt}-{size}px.svg").read_text(), count=1)
                if faulty and nm == "Close":
                    s = s.replace('stroke-width="2"', 'stroke-width="2.5"', 1)
                (d / f"20261110_Utility-{nm}-{size}px.svg").write_text(s)
        if faulty:   # a file with no data-id, and a second file for CL-019
            (cl / "20261110_Oath-And-Action-Civic-Line-No-Id-Black.svg").write_text('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 128 128"><path d="M0 0h1"/></svg>')
            shutil.copyfile(next(cl.glob("*-CL-019-*")), cl / "20261110_Oath-And-Action-Civic-Line-CL-019-Explain-Copy-Black.svg")
            return
        # DR-208: the redraws in use under their new names, the files they replace in utility/_archive/ (D2-1264)
        arch = root / "utility/_archive/svg-16"
        arch.mkdir(parents=True)
        for nm, redraw in (("Pause", "Redraw"), ("Filter", "Redraw-A")):
            (root / f"utility/svg-16/20261111_Utility-{nm}-16px.svg").write_text((ASSETS / f"utility-16-redraw/svg/20261110_Utility-{nm}-16px-{redraw}.svg").read_text())
            s = re.sub(r'\sdata-option="[^"]*"', "", (ASSETS / f"utility-icons/svg-16/20261109_Utility-{nm}-Option-A-16px.svg").read_text(), count=1)
            (arch / f"20261110_Utility-{nm}-16px.svg").write_text(s)
        pf = root / "pillar-icons"
        (pf / "svg").mkdir(parents=True)
        (pf / "_archive/svg").mkdir(parents=True)
        for src in sorted((ASSETS / "pillar-pixel-fit/svg").glob("*.svg")):
            m = re.match(r"20261109_(CL-\d+)-(\w+)-(16|24)px-Fit-([AB])-(Black|Red-Black)\.svg$", src.name)
            if not m:
                continue
            cid, word, size, opt, ed = m.groups()
            s = src.read_text().replace(f' data-id="{cid}"', f' data-id="{cid}" data-size="{size}"', 1)
            if size == "24" and opt != "B":   # fit A, not approved, kept in an _archive/ the sprite never reads
                if ed == "Black":
                    (pf / f"_archive/svg/20261110_Pillar-Icon-{cid}-{word}-{size}px-{ed}.svg").write_text(s)
                continue
            # the black edition one folder down, the red-black beside it, so the sprite must look down and pick black
            (pf / ("svg" if ed == "Black" else "") / f"20261110_Pillar-Icon-{cid}-{word}-{size}px-{ed}.svg").write_text(s)
        # Apply 3b (B35, DR-499): the four 48 px fits, read from the folder in use, since they were approved as candidates
        # and have no option files; the red-black edition beside them, which the sprite must pass over
        for src in sorted((ASSETS / "pillar-icons/svg").glob("20261229_Pillar-Icon-CL-*-48px-*Black.svg")):
            shutil.copyfile(src, pf / ("" if src.name.endswith("-Red-Black.svg") else "svg") / src.name)
        ft = root / "civic-line-v6/fit-24"
        ft.mkdir(parents=True)
        for src in sorted(fit_src.glob("20261110_Civic-Line-24px-Fit-*-Black.svg")):
            m = re.match(r"20261110_Civic-Line-24px-Fit-((?:CL|R)-\d+)-(.+)-Black\.svg$", src.name)
            if kind == "fits" and m.group(1) == "CL-072":
                continue   # a fit missing from the folder
            shutil.copyfile(src, ft / f"20261111_Civic-Line-{m.group(1)}-{m.group(2)}-24px-Fit-Black.svg")
        if kind != "fits":
            return
        one = (ft / "20261111_Civic-Line-CL-001-Voting-24px-Fit-Black.svg").read_text()
        (ft / "20261111_Civic-Line-CL-075-Housing-24px-Fit-Black.svg").write_text(one.replace('data-id="CL-001"', 'data-id="CL-075"', 1))
        (ft / "20261111_Civic-Line-CL-019-Explain-24px-Fit-Black.svg").write_text((pf / "svg/20261110_Pillar-Icon-CL-019-Explain-24px-Black.svg").read_text())
        (ft / "20261111_Civic-Line-CL-004-Petition-16px-Fit-Black.svg").write_text(
            (ft / "20261111_Civic-Line-CL-004-Petition-24px-Fit-Black.svg").read_text().replace('data-size="24"', 'data-size="16"', 1).replace('viewBox="0 0 24 24"', 'viewBox="0 0 16 16"', 1))
        (ft / "20261111_Civic-Line-CL-001-Voting-24px-Fit-Copy-Black.svg").write_text(one)
        (ft / "20261111_Civic-Line-CL-006-Civic-Ties-24px-Fit-Red-Black.svg").write_text(one.replace('data-id="CL-001"', 'data-id="CL-006"', 1))

    # stage B page weight fixtures (November 9, 2026)
    cl24 = next((ASSETS / "civic-line/black").glob("*CL-024-*-Black.svg")).read_text()
    sheet = next((ASSETS / "civic-line/contact-sheets").glob("*-01-*-Black-2x.png")).relative_to(ROOT)
    use = lambda i, extra="": f'<svg viewBox="0 0 128 128" width="48" height="48" aria-hidden="true" focusable="false"{extra}><use href="#oa-sym-{i}"/></svg>'
    hide = 'aria-hidden="true" focusable="false"'
    # the pattern specimen makers write: a 24 px pillar icon, fit on 1x screens and master on 2x (DR-179); a 16 px one
    pair = lambda i, extra="": (f'<svg viewBox="0 0 24 24" width="24" height="24" {hide} data-icon="{i.upper()}" data-icon-family="pillar"{extra}>'
                                f'<use class="oa-at-1x" href="#oa-sym-{i}-24px"/><use class="oa-at-2x" href="#oa-sym-{i}"/></svg>')
    fit16 = lambda i: f'<svg viewBox="0 0 16 16" width="16" height="16" {hide} data-icon="{i.upper()}" data-icon-family="pillar"><use href="#oa-sym-{i}-16px"/></svg>'
    util = lambda n, px: (f'<svg viewBox="0 0 {px} {px}" width="{px}" height="{px}" {hide} data-icon="U-{n}" data-icon-family="utility">'
                          f'<use href="#oa-sym-u-{n}-{px}px"/></svg>')
    wt_specs = {"s-10-use.html": f"<p>{use('cl-019')} Explain</p><p>{use('cl-025', ' style=\"--oa-icon-accent:var(--oa-color-identity-signature-on-newsprint)\"')} Congress</p>",
                "s-10-inline.html": f"<p>{cl24} Feedback loop</p>",
                "s-10-sheet.html": f'<img data-oa-sheet="600" src="{sheet}" alt="Civic Line sheet 01, a fixture." width="600">',
                "s-10-badref.html": f"<p>{use('cl-999')} No such symbol</p>",
                "s-09-big.html": "<p>" + "Weight. " * 56000 + "</p>"}
    wt_manifest = {k[:-5]: {"chapter": k[2:4], "rule": f"{k[2:4]}.1", "alt": f"A page weight fixture, {k[:-5]}.", "notes": "fixture"} for k in wt_specs}
    wt10 = chapter("10", "symbols", "Topic and atlas symbols", [rule("10.1", {"correct": {"specimen": "s-10-use", "caption": "A fixture."}, "failure": {"specimen": "s-10-inline", "caption": "A fixture."}}),
                                                                rule("10.2", {"correct": {"specimen": "s-10-sheet", "caption": "A fixture."}, "failure": {"specimen": "s-10-badref", "caption": "A fixture."}})])
    wt09 = chapter("09", "pillar-icons", "Pillar icons", [rule("09.1", {"correct": {"specimen": "s-09-big", "caption": "A fixture."}})])
    wt_manifest = {k: dict(v, rule={"s-10-use": "10.1", "s-10-inline": "10.1", "s-10-sheet": "10.2", "s-10-badref": "10.2", "s-09-big": "09.1"}[k]) for k, v in wt_manifest.items()}

    # promotion fixtures (November 10, 2026): three families in one page, the faults, and the 1x and 2x pattern
    def plates(num, anchor, title, sids):
        rules, pairs = [], [sids[k:k + 2] for k in range(0, len(sids), 2)]
        for n, two in enumerate(pairs, 1):
            r = {"correct": {"specimen": two[0], "caption": "A fixture."}}
            if len(two) > 1:
                r["failure"] = {"specimen": two[1], "caption": "A fixture."}
            rules.append(rule(f"{num}.{n}", r))
        man = {s: {"chapter": num, "rule": f"{num}.{k // 2 + 1}", "alt": f"A sprite fixture, {s}.", "notes": "fixture"} for k, s in enumerate(sids)}
        return chapter(num, anchor, title, rules), man

    accent = ' style="--oa-icon-accent:var(--oa-color-identity-signature-on-newsprint)"'
    fam_specs = {"s-09-px.html": f"<p>{pair('cl-019')} Explain</p><p>{fit16('cl-019')} Explain</p>",
                 "s-10-two.html": f"<p>{use('cl-025', accent)} Congress</p><p>{use('cl-029')} Public services</p>",
                 "s-11-ui.html": f"<p>{util('close', 24)}Close</p><p>{util('success', 24)}Saved</p><p>{util('close', 16)}Close</p>"}
    f09, m09 = plates("09", "pillar-icons", "Pillar icons", ["s-09-px"])
    f10, m10 = plates("10", "symbols", "Topic and atlas symbols", ["s-10-two"])
    f11, m11 = plates("11", "icons", "Status and utility icons", ["s-11-ui"])
    bad_specs = {"s-10-bad.html": f"<p>{use('cl-999')} No such drawing</p><p>{pair('cl-019')} Explain</p><p>{util('nothing', 24)}Nothing</p><p>{util('close', 24)}Close</p>"}
    b10, b10m = plates("10", "symbols", "Topic and atlas symbols", ["s-10-bad"])
    pair48 = lambda i, extra="", to=None: (f'<svg viewBox="0 0 48 48" width="48" height="48" {hide} data-icon="{i.upper()}" data-icon-family="pillar"{extra}>'
                                           f'<use class="oa-at-1x" href="#oa-sym-{i}-48px"/><use class="oa-at-2x" href="#oa-sym-{to or i}"/></svg>')
    res_specs = {"s-09-good.html": f"<p>{pair('cl-019')} Explain</p><p>{fit16('cl-020')} Track</p><p>{pair48('cl-021')} Connect</p><p>{pair48('cl-022', accent)} Act</p>"
                                   f"<p>{use('cl-019')} Explain, the master alone at 48 px, as a tile draws it</p>",
                 "s-09-48alone.html": f'<p><svg viewBox="0 0 48 48" width="48" height="48" {hide} data-icon="CL-019" data-icon-family="pillar"><use href="#oa-sym-cl-019-48px"/></svg> Explain</p>',
                 "s-09-48wrong.html": f"<p>{pair48('cl-020', to='cl-021')} Track</p>",
                 "s-09-48big.html": (f'<p><svg viewBox="0 0 48 48" width="96" height="96" {hide} data-icon="CL-022" data-icon-family="pillar"><use class="oa-at-1x" '
                                     f'href="#oa-sym-cl-022-48px"/><use class="oa-at-2x" href="#oa-sym-cl-022"/></svg> Act</p>'),
                 "s-09-alone.html": f'<p><svg viewBox="0 0 24 24" width="24" height="24" {hide} data-icon="CL-020" data-icon-family="pillar"><use href="#oa-sym-cl-020-24px"/></svg> Track</p>',
                 "s-09-sixteen.html": (f'<p><svg viewBox="0 0 16 16" width="16" height="16" {hide} data-icon="CL-021" data-icon-family="pillar"><use class="oa-at-1x" '
                                       f'href="#oa-sym-cl-021-16px"/><use class="oa-at-2x" href="#oa-sym-cl-021"/></svg> Connect</p>'),
                 "s-09-twoonly.html": f'<p><svg viewBox="0 0 24 24" width="24" height="24" {hide} data-icon="CL-022" data-icon-family="pillar"><use class="oa-at-2x" href="#oa-sym-cl-022"/></svg> Act</p>',
                 "s-09-accent.html": f"<p>{pair('cl-022', accent)} Act</p>",
                 "s-09-wrongone.html": (f'<p><svg viewBox="0 0 24 24" width="24" height="24" {hide} data-icon="CL-020" data-icon-family="pillar"><use class="oa-at-1x" '
                                        f'href="#oa-sym-cl-020"/><use class="oa-at-2x" href="#oa-sym-cl-020"/></svg> Track</p>'),
                 "s-09-fixed.html": f'<p><svg viewBox="0 0 24 24" width="96" height="96" {hide} data-oa-res="fixed"><use href="#oa-sym-cl-019-24px"/></svg> The fit, enlarged four times</p>'}
    r09, r09m = plates("09", "pillar-icons", "Pillar icons", [k[:-5] for k in res_specs])

    def sprites_of(pg):
        return re.findall(r'<svg class="oa-sprite" data-sprite="([^"]+)"[^>]*>(.*?)</svg>', pg, re.S)

    def symbols_of(pg):
        return re.findall(r'<symbol id="([^"]+)"[^>]*>(.*?)</symbol>', "".join(b for _, b in sprites_of(pg)), re.S)

    def figure_of(pg, sid):
        m = re.search(r'<figure[^>]*id="fig-' + re.escape(sid) + r'".*?</figure>', pg, re.S)
        return m.group(0) if m else ""

    def caption_of(pg, sid):
        m = re.search(r'<figcaption class="plate-cap"[^>]*>(.*?)</figcaption>', figure_of(pg, sid), re.S)
        return m.group(1) if m else ""

    scenarios = [
        (("old file name alone: read silently, old numbers still valid" if legacy_on else
          "old file name alone: a warning, since the build expects 08-lockmark.json"),
         {"01-purpose.json": ch01, "08-signal-grid.json": old08}, {},
         ({"note": ["under its old name"], "absent": ["expected the file name", "\"anchor\" is", "cites Rule", "still reads"],
           "html": ['<section class="chapter" id="lockmark"', '<span id="grid" class="alias"']} if legacy_on else
          {"warn": ["expected the file name 08-lockmark.json", "\"anchor\" is 'signal-grid'"], "absent": ["under its old name"]})),
        ("renamed file: an old 08 number fails until the sentence changes", {"01-purpose.json": ch01, "08-lockmark.json": new08}, {},
         {"warn": ["cites Rule 08.8, which chapter 08 does not hold", "still reads \"Rule 08.8 sets the grid"],
          "absent": ["under its old name", "cites Rule 01.1", "expected the file name"],
          "html": ['<section class="chapter" id="lockmark"', '<span id="grid" class="alias"']}),
        ("both file names: the new one wins and the old one is a warning", {"08-lockmark.json": new08, "08-signal-grid.json": old08}, {},
         {"warn": ["the chapter's old file name" if legacy_on else "expected the file name 08-lockmark.json"],
          # Apply 3b (B26): a chapter title is a section line, so its r before a letter stands in its span
          "html": ['<span class="t">The lockma<span class="kr0">r</span>k</span></h2>']}),
        ("cross-references: ranges, links, specimens, alt text and the condensed drawing",
         {"01-purpose.json": xref01, "08-lockmark.json": gap08}, {"specimens": specs, "manifest": manifest},
         {"warn": ["cites Rule 08.2, which chapter 08", "cites Rule 08.7, which chapter 08", "cites Rule 08.5, which chapter 08",
                   "still reads \"40 px, bottom right, inside the margin (Rule 08.2)\"", "draws the condensed wordmark"],
          "absent": ["cites Rule 08.1,", "cites Rule 08.3,"]}),
        ("chapter 11 under its part opener; 09, 10 and 12 coming later; the appendix follows it",
         {"08-lockmark.json": new08, "11-icons.json": ch11, "proofs.json": {"title": "Identity proofs", "items": []}}, {},
         {"absent": ["expected the file name", "D2-328"],
          "order": ['id="part-foundations"', 'id="lockmark"', 'id="part-symbols"', 'id="icons"', 'id="proofs"'],
          "html": ['<li class="part-later"><span class="part-name"><span class="n">09</span>', '<span class="n">10</span> <span class="t">Topic and atlas symbols</span></span>',
                   '<span class="n">12</span> <span class="t">Graphic devices and patterns</span></span>', 'href="#icons" rel="next"',
                   'After chapter 11</p>', '<a href="#icons" rel="prev">', 'Chapters 01 to 08 and 11']}),
        ("a rename in progress: with the old name in LEGACY_FILE, it is read with a note and old numbers stay valid",
         {"01-purpose.json": ch01, "08-signal-grid.json": old08}, {"legacy": {"08": "signal-grid"}},
         {"note": ["under its old name"], "absent": ["expected the file name", "\"anchor\" is", "cites Rule", "still reads"],
          "html": ['<section class="chapter" id="lockmark"', '<span id="grid" class="alias"']}),
        ("fix pass: one Illustrative label per plate, and the switch on every fixed-width plate unless the manifest opts out",
         {"08-lockmark.json": lab08}, {"specimens": lab_specs, "manifest": lab_manifest},
         {"absent": ["fit_switch needs width_px"],
          "tests": [("the piece with its own label gets none in its caption", lambda pg: '<span class="illus">' not in caption_of(pg, "s-lab-own")),
                    ("the piece with no label gets the caption's", lambda pg: '<span class="illus">Illustrative</span>' in caption_of(pg, "s-lab-none")),
                    # Apply 1 (FE10-15, ruling R1): the switch is a fieldset of two radios under its legend
                    ("a fixed-width plate carries the switch, hidden until the shell offers it", lambda pg:
                     '<fieldset class="fit-switch" hidden><legend>Size of this specimen</legend>' in figure_of(pg, "s-lab-own")),
                    ("its two radios share a name no other plate has, True size checked", lambda pg:
                     '<input type="radio" name="fit-s-lab-own" value="true" checked>' in figure_of(pg, "s-lab-own")
                     and '<input type="radio" name="fit-s-lab-own" value="fit">' in figure_of(pg, "s-lab-own") and pg.count('name="fit-s-lab-own"') == 2),
                    ("no pressed button is left", lambda pg: "aria-pressed" not in figure_of(pg, "s-lab-own") and "fit-btn" not in pg),
                    # Apply 1 (FE13-03): the correct label's check is an empty span the shell draws; the failure's cross stays
                    ("the correct label's check is an empty span, and no U+2713 prints", lambda pg:
                     '<span class="plate-glyph" aria-hidden="true"></span><span class="plate-label-t">Correct application</span>' in figure_of(pg, "s-lab-own")
                     and "\u2713" not in pg),
                    ("the failure label keeps its cross", lambda pg: '<span class="plate-glyph" aria-hidden="true">×</span>' in figure_of(pg, "s-lab-none")),
                    ("a plate with no width carries none", lambda pg: "fit-switch" not in figure_of(pg, "s-lab-flow")),
                    ("\"fit_switch\": false leaves it out", lambda pg: "fit-switch" not in figure_of(pg, "s-lab-none")),
                    ("the hint names the column", lambda pg: "Wider than this column." in figure_of(pg, "s-lab-own"))]}),
        ("appendix title: anything but Identity proofs is a warning", {"proofs.json": {"title": "Wordmark width proofs", "items": []}}, {},
         {"warn": ["D2-328 names it \"Identity proofs\""], "html": ['After chapter 08</p>', 'Foundations, chapters 01 to 08']}),
        ("stage B page weight: one sprite of the symbols referenced, a contact sheet as an image, inlined drawings and budgets",
         {"09-pillar-icons.json": wt09, "10-symbols.json": wt10}, {"specimens": wt_specs, "manifest": wt_manifest},
         {"warn": ["s-10-inline inlines 1 drawing(s) the sprite holds (CL-024)", "<use> reference(s) to no symbol: oa-sym-cl-999"],
          "note": ["over its budget of 0.40 MB, reported (DR-271)"],
          "absent": ["s-10-use inlines", "s-10-sheet inlines", "chapter 10] weighs"],
          "html": ['<section class="chapter" id="pillar-icons"', 'data-sprite="civic-line"', '<symbol id="oa-sym-cl-019" viewBox="0 0 128 128">',
                   'var(--oa-icon-accent,currentColor)', 'href="#oa-sym-cl-025"'],
          "tests": [("the sprite holds the two symbols referenced, the masthead's menu glyph and the search's two glyphs (Apply 1), and only those",
                     lambda pg: sorted(s for s, _ in symbols_of(pg)) == ["oa-sym-cl-019", "oa-sym-cl-025", "oa-sym-u-close-24px", "oa-sym-u-menu-24px", "oa-sym-u-search-24px"]),
                    ("one sprite for the family, placed once", lambda pg: [f for f, _ in sprites_of(pg)].count("civic-line") == 1),
                    ("the sprite draws in currentColor, never the master's ink", lambda pg: all("#121212" not in b for _, b in sprites_of(pg))),
                    ("the contact sheet is an image under 150 KB", lambda pg: 0 < len((re.search(r'data:image/png;base64,([A-Za-z0-9+/=]+)', pg) or [None, ""])[1]) * 3 / 4 < 150_000)]}),
        ("promotion: three families, each symbol the page references once, after <body>, drawing as its file",
         {"09-pillar-icons.json": f09, "10-symbols.json": f10, "11-icons.json": f11},
         {"specimens": fam_specs, "manifest": {**m09, **m10, **m11}},
         {"absent": ["reference(s) to no symbol", "draws the 24 px fit", "--oa-component-icon-utility-", "[sprite ", "inlines", "sets --oa-icon-accent"],
          "html": ['data-sprite="civic-line"', 'data-sprite="pillar"', 'data-sprite="utility"',
                   '<symbol id="oa-sym-cl-019-24px" viewBox="0 0 24 24"><g shape-rendering="crispEdges">',
                   '<symbol id="oa-sym-cl-019-16px" viewBox="0 0 16 16"><g shape-rendering="crispEdges">',
                   '<symbol id="oa-sym-u-close-24px" viewBox="0 0 24 24"><g fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">',
                   '<symbol id="oa-sym-u-close-16px" viewBox="0 0 16 16"><g fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round">',
                   '<use href="#oa-sym-u-menu-24px"/></svg>Menu</button>', 'mask="url(#oa-sym-u-success-24px--', 'mask="url(#oa-sym-cl-029--'],
          "tests": [("one sprite per family, three in all, right after <body> and before the skip links",
                     lambda pg: sorted(f for f, _ in sprites_of(pg)) == ["civic-line", "pillar", "utility"]
                     and re.search(r'<body\b[^>]*>\s*(<svg class="oa-sprite".*?</svg>){3}\s*<a class="skip"', pg, re.S) is not None),
                    ("the sprite holds each symbol the page references, once, and no other",
                     lambda pg: sorted(s for s, _ in symbols_of(pg)) == sorted(set(re.findall(r'href="#(oa-sym-[a-z0-9-]+)"', pg)))),
                    ("every id inside a symbol starts with the symbol's own id",
                     lambda pg: all(i.startswith(s + "--") for s, b in symbols_of(pg) for i in re.findall(r'\sid="([^"]+)"', b))),
                    ("no symbol keeps the files' ink, red or comment", lambda pg: all("#121212" not in b and "#E63946" not in b and "<!--" not in b for _, b in sprites_of(pg))),
                    ("the pillar fit's accent shape draws through --oa-icon-accent",
                     lambda pg: re.search(r'<path data-part="accent"[^>]*\sstyle="fill:var\(--oa-icon-accent,currentColor\)"', dict(symbols_of(pg)).get("oa-sym-cl-019-24px", ""))),
                    ("a utility symbol carries no accent", lambda pg: "oa-icon-accent" not in dict(symbols_of(pg)).get("oa-sym-u-close-24px", "x")),
                    ("the masthead's old inline bars are gone", lambda pg: "M3 7h18" not in pg),
                    ("both utility line tokens are read, the 16 px one by the 16 px Close (round 2)", lambda pg: not any("16 px utility line has no token" in n for n in R.notes))]}),
        ("promotion: a missing family folder, an empty one, unreadable files, a line off its token and unknown references",
         {"10-symbols.json": b10}, {"specimens": bad_specs, "manifest": b10m, "sprites": "faulty"},
         {"note": ["sprite family pillar:", "pillar-icons does not exist yet"],
          "warn": ["reference(s) to no symbol: oa-sym-cl-019-24px, oa-sym-cl-999, oa-sym-u-nothing-24px", "the pillar fits folder",
                   "utility/svg-16 holds no utility icons drawing", "has no data-id on its root", "is a second drawing for oa-sym-cl-019",
                   "draws a line of 2.5 where oa.component.icon.utility.line.medium sets 2px"],
          "absent": ["draws the 24 px fit"],
          "tests": [("the page still builds, with the symbols that exist", lambda pg: sorted(f for f, _ in sprites_of(pg)) == ["civic-line", "utility"]
                     and {"oa-sym-cl-019", "oa-sym-u-menu-24px", "oa-sym-u-close-24px"} <= {s for s, _ in symbols_of(pg)})]}),
        ("promotion: the 1x and 2x pillar pattern (DR-179, D2-634) and one color under 48 px",
         {"09-pillar-icons.json": r09}, {"specimens": res_specs, "manifest": r09m},
         {"warn": ["[s-09-alone] oa-sym-cl-020-24px draws the 24 px fit on 2x screens too", "[s-09-sixteen] oa-sym-cl-021-16px has a master on 2x screens beside it",
                   "[s-09-twoonly] oa-sym-cl-022 draws only on 2x screens", "[s-09-accent] a pillar icon under 48 px (oa-sym-cl-022-24px) sets --oa-icon-accent",
                   "[s-09-wrongone] oa-sym-cl-020 is marked oa-at-1x but is no pixel fit",
                   "[s-09-48alone] oa-sym-cl-019-48px draws the 48 px fit on 2x screens too; DR-499 gives them the master",
                   "[s-09-48wrong] oa-sym-cl-020-48px switches to oa-sym-cl-021 on 2x screens; each fit switches to its own master, oa-sym-cl-020 (DR-499)",
                   "[s-09-48big] oa-sym-cl-022-48px is a 48 px fit drawn at 96 px"],
          "absent": ["[s-09-good]", "[s-09-fixed]", "reference(s) to no symbol", "lacks"],
          "html": [".oa-at-2x { display: none }", "@media (min-resolution: 2dppx) { .oa-at-1x { display: none } .oa-at-2x { display: inline; --oa-icon-line: 4.3 } .oa-at-1x[href$=\"-48px\"] + .oa-at-2x { --oa-icon-line: 5.33 } .oa-at-2x[href$=\"-cl-051\"] { --oa-icon-line: initial } }",
                   '<use class="oa-at-1x" href="#oa-sym-cl-019-24px"/><use class="oa-at-2x" href="#oa-sym-cl-019"/></svg>'],
          "tests": [("the sprite holds the fit and the master the pattern names", lambda pg: {"oa-sym-cl-019-24px", "oa-sym-cl-019", "oa-sym-cl-020-16px"} <= {s for s, _ in symbols_of(pg)}),
                    ("the 16 px fit draws alone, on every screen", lambda pg: '<use href="#oa-sym-cl-020-16px"/>' in figure_of(pg, "s-09-good")),
                    # Apply 3b (B35, DR-499)
                    ("the pillar sprite holds the 48 px fits the page names, on their own grid, with the accent part through --oa-icon-accent",
                     lambda pg: all(re.match(r'<g shape-rendering="crispEdges">', dict(symbols_of(pg)).get(f"oa-sym-cl-{n}-48px", "")) and "var(--oa-icon-accent,currentColor)" in dict(symbols_of(pg))[f"oa-sym-cl-{n}-48px"]
                                    and f'<symbol id="oa-sym-cl-{n}-48px" viewBox="0 0 48 48">' in pg for n in ("019", "020", "021", "022"))),
                    ("the red-black edition of a 48 px fit never reaches the sprite", lambda pg: "#E63946" not in "".join(b for _, b in symbols_of(pg))),
                    ("a master of the 41 reads each stroke's width from --oa-icon-line, with the file's own as the fallback",
                     lambda pg: all("stroke-width=" not in dict(symbols_of(pg))[f"oa-sym-cl-{n}"] and dict(symbols_of(pg))[f"oa-sym-cl-{n}"].count("stroke-width:var(--oa-icon-line,3.3508)") >= 3
                                    for n in ("019", "020", "021", "022"))),
                    ("an accent stroke keeps its accent beside the line: one style, two properties",
                     lambda pg: 'style="stroke:var(--oa-icon-accent,currentColor);stroke-width:var(--oa-icon-line,3.3508)"' in dict(symbols_of(pg))["oa-sym-cl-019"]),
                    ("a pixel fit reads no line", lambda pg: all("--oa-icon-line" not in b for sid, b in symbols_of(pg) if sid.endswith("px")))]}),
        ("IDs held whole (D2-975): an ASCII hyphen inside span.nw in text, no U+2011 anywhere",
         {"01-purpose.json": chapter("01", "purpose", "Purpose", [rule("01.1", {"rule": "Draw CL\u2011001 and R\u201102 beside the take\u2011part mark, and U-close at 24 px.",
                                                                                "correct": {"specimen": "s-test-ids", "caption": "Reforms R\u201101 to R\u201125."}})])},
         {"specimens": {"s-test-ids.html": '<p>CL\u2011019 <b>S\u2011not\u2011yet</b></p><svg viewBox="0 0 80 20" width="80" height="20" aria-hidden="true"><text x="0" y="14">CL\u2011020</text></svg><script>var t = "two\u2011lane";</script>'},
          "manifest": {"s-test-ids": {"chapter": "01", "rule": "01.1", "alt": "A list of reforms, R\u201101 to R\u201125, at true size.", "width_px": 320, "notes": "fixture"}}},
         {"html": ['<span class="nw">CL-001</span>', '<span class="nw">R-02</span>', '<span class="nw">take-part</span>', '<span class="nw">U-close</span>',
                   '<span class="nw">CL-019</span>', '<span class="nw">S-not-yet</span>', '<text x="0" y="14">CL-020</text>', 'var t = "two-lane"',
                   'A list of reforms, R-01 to R-25, at true size.', '.nw { white-space: nowrap }'],
          "tests": [("no U+2011 is left anywhere in the page", lambda pg: "\u2011" not in pg),
                    ("SVG text takes no span", lambda pg: '<text x="0" y="14"><span' not in pg)]}),
    ]
    # stage C, round 0 (November 10, 2026): the opener figure (D2-965, D2-1134) and code to copy (DR-203)
    op_specs = {"s-09-op.html": "<p>An opening figure that flows with the column.</p>", "s-10-wide.html": "<p>A wide opener.</p>",
                "s-03-op.html": "<p>An opener in chapter 03.</p>", "s-04-heavy.html": "<p>" + "A heavy opener. " * 1100 + "</p>"}
    op_manifest = {"s-09-op": {"chapter": "09", "alt": "An opening figure that flows, a fixture.", "notes": "fixture"},
                   "s-10-wide": {"chapter": "10", "width_px": 600, "alt": "A 600 px opening figure, a fixture at true size.", "notes": "fixture"},
                   "s-03-op": {"chapter": "03", "alt": "An opening figure for chapter 03, a fixture.", "notes": "fixture"},
                   "s-04-heavy": {"chapter": "04", "alt": "An opening figure over 16 KB, a fixture.", "notes": "fixture"}}
    op09 = chapter("09", "pillar-icons", "Pillar icons", [rule("09.1")], opener="s-09-op", intro=["The intro of chapter 09."])
    op10 = chapter("10", "symbols", "Topic and atlas symbols", [rule("10.1")], opener={"specimen": "s-10-wide", "caption": "A fixture."})
    op03 = chapter("03", "identity", "Identity", [rule("03.1")], opener="s-03-op")
    op04 = chapter("04", "ampersand", "The Ampersand and the hinge", [rule("04.1")], opener="s-04-heavy")

    def ch09(pg):
        m = re.search(r'<section class="chapter[^"]*" id="pillar-icons".*?</section>', pg, re.S)
        return m.group(0) if m else ""

    code_files = {
        "c-01-good.html": '<div class="oa-good"><button type="button" class="oa-good-btn" aria-controls="panel">Show</button><p id="panel" class="oa-good-note">Shown.</p></div>\n',
        "c-01-good.css": ".oa-good { font: var(--oa-type-body); color: var(--oa-color-text-primary); background: var(--oa-color-surface) }\n"
                         ".oa-good-btn { font: var(--oa-type-ui); background: var(--oa-color-action-primary-fill); color: var(--oa-color-action-primary-label) }\n",
        "c-01-good.js": "document.querySelectorAll('.oa-good').forEach(function (box) { var b = box.querySelector('.oa-good-btn');"
                        " b.addEventListener('click', function () { document.getElementById(b.getAttribute('aria-controls')).hidden = false; }); });\n",
        "c-01-bad.html": '<div class="oa-bad sx-card" style="color:red"><button onclick="go()">Go</button><span class="oa-at-2x">2x</span></div>\n',
        "c-01-bad.css": ":scope { color: #E63946 } .oa-bad { color: var(--oa-color-text-primary-on-newsprint); background: white; font-size: 11px }\n"
                        "button { padding: 0 } .oa-bad .btn { color: var(--oa-no-such-token) } body .oa-bad { margin: 0 }\n",
        "c-01-bad.js": "import x from './x.js'; document.getElementById('panel');\n",
        # Apply 1 (FE10-21): nine buttons, so the plate's two live stages hold 18 Tab stops and its two panels 4 more
        "c-01-many.html": '<div class="oa-many">' + "".join(f'<button type="button" class="oa-many-btn">Step {k}</button>' for k in range(1, 10)) + '</div>\n',
        "c-01-many.css": ".oa-many { font: var(--oa-type-body); color: var(--oa-color-text-primary); background: var(--oa-color-surface) }\n"
                         ".oa-many-btn { font: var(--oa-type-ui); background: var(--oa-color-action-primary-fill); color: var(--oa-color-action-primary-label) }\n",
    }
    code01 = chapter("01", "purpose", "Purpose", [rule("01.1", {"code": {"set": "c-01-good", "name": "Show button", "caption": "A fixture."}}),
                                                  rule("01.2", {"code": {"set": "c-01-bad", "name": "Bad button"}}),
                                                  rule("01.3", {"code": "c-01-missing"}), rule("01.4", {"code": {"set": "c-01-good", "name": "Show button"}}),
                                                  rule("01.5", {"code": {"set": "c-01-many", "name": "Many buttons", "caption": "A fixture."}})])
    scenarios += [
        ("opener (D2-1134, call 3): chapter 09's figure under its intro and before its rules; 03's is placed too; a 600 px opener is too wide",
         {"03-identity.json": op03, "04-ampersand.json": op04, "09-pillar-icons.json": op09, "10-symbols.json": op10}, {"specimens": op_specs, "manifest": op_manifest},
         {"warn": ["the opener s-10-wide is 600 px wide"], "note": ["the opener s-04-heavy weighs"],
          "absent": ["s-09-op is listed but no chapter places it", "[chapter 09] the opener", "the opener s-03-op weighs"],
          "tests": [("chapter 09 holds its opener in the chapter head, after the intro and before the first rule",
                     lambda pg: 0 < ch09(pg).find('class="intro"') < ch09(pg).find('id="fig-s-09-op"') < ch09(pg).find('<div class="rule"')
                     and ch09(pg).find('id="fig-s-09-op"') < ch09(pg).find('<div class="ch-body">')),
                    ("the opener carries no label and the plate--opener class",
                     lambda pg: re.search(r'<figure class="plate plate--opener" id="fig-s-09-op"><div class="plate-head"><p class="plate-hint" hidden>', pg) is not None),
                    ("chapter 03 shows its opener, in its head, before its first rule (call 3)",
                     lambda pg: 'id="fig-s-03-op"' in pg and pg.find('id="fig-s-03-op"') < pg.find('id="rule-03-1"'))]}),
        ("code to copy (DR-203): a set live in both themes with its panels; a faulty set warned on each fault; a missing set pending",
         {"01-purpose.json": code01}, {"code": code_files},
         {"warn": ["code set c-01-bad: the HTML carries a style attribute", "c-01-bad: the HTML carries an event handler attribute",
                   "literal color(s)", "reads --oa-no-such-token, which tokens.css does not define",
                   "type at 11 px", "the selector \"button\" names no oa- class", "styles the page's root or body", "uses @scope or :scope",
                   "reads --oa-color-text-primary-on-newsprint, named for one surface", "the guide's shell also styles", "the script holds an import",
                   "the script holds an ID written into the script", "code set c-01-missing needs work/build/guide/code/c-01-missing.html",
                   "class(es) btn, sx-card do not start with oa-", "the guide's shell also styles oa-at-2x",
                   "code set c-01-good is shown again", "\"name\" is empty"],
          "absent": ["code set c-01-good: ", "Rule 01.1] code set"],
          "html": ['<figure class="plate plate--code" id="code-c-01-good" data-code-set="c-01-good">', 'data-oa-theme="light" data-specimen="c-01-good--light"',
                   'data-oa-theme="dark" data-specimen="c-01-good--dark"', 'id="c-01-good--light--panel"', 'aria-controls="c-01-good--dark--panel"',
                   '>Copy the HTML</button>', '>Copy the CSS</button>', '>Copy the script</button>', '<style data-oa-code-css="c-01-good">',
                   '<script data-oa-code-js="c-01-good">', 'Code set <code>c-01-missing</code> is not in'],
          "tests": [("the HTML panel keeps the builder's own ids", lambda pg: 'aria-controls=&quot;panel&quot;' in pg and 'id=&quot;panel&quot;' in pg),
                    ("the status line carries the success and the error marks, hidden", lambda pg: 'id="code-c-01-good-status"><svg class="st-mark st-ok"' in pg),
                    # Apply 1 (FE10-21, the main session's ruling): a code plate is one specimen
                    ("a code plate of 22 Tab stops (two live stages of 9, two panels) ends its head on Skip this specimen, which lands on its caption", lambda pg:
                     '<p class="plate-size" id="code-c-01-many-name">Many buttons</p><a class="skip-spec" href="#cap-c-01-many">Skip this specimen</a></div>' in pg
                     and '<figcaption class="plate-cap" id="cap-c-01-many" tabindex="-1">A fixture.</figcaption>' in pg),
                    ("a code plate of 8 Tab stops takes none", lambda pg: 'href="#cap-c-01-good"' not in pg and '<figcaption class="plate-cap">A fixture.</figcaption>' in pg)]}),
    ]
    # round 1 (November 11, 2026): names per live stage, color words, the theme switch's target, the head script, AX-S8
    r1_code = {
        "c-01-r1.html": ('<nav class="oa-r1-nav" aria-label="Sections"><a class="oa-r1-link" href="#oa-r1-a">A</a></nav>\n'
                         '<fieldset class="oa-r1-set"><legend class="oa-r1-legend">View</legend><input class="oa-r1-in" type="radio" name="oa-r1-view" value="a" checked id="oa-r1-a">'
                         '<label class="oa-r1-l" for="oa-r1-a">A</label><select class="oa-r1-sel" name="oa-r1-pick"><option>One</option></select></fieldset>\n'
                         '<section class="oa-r1-sec" aria-label="A named part"><p class="oa-r1-p">Named.</p></section>\n'
                         '<section class="oa-r1-plain"><p class="oa-r1-p">Not named.</p></section>\n'
                         '<div class="oa-r1-more" role="navigation" aria-label="More"><p class="oa-r1-p">More.</p></div>\n'
                         '<div class="oa-r1-page" id="oa-r1-page"></div><div class="oa-r1-switch" data-oa-theme-for="oa-r1-page"></div>\n'),
        "c-01-r1.css": ".oa-r1-p { white-space: normal; color: var(--oa-color-text-primary) }\n.oa-r1-nav, .oa-r1-sec { display: block }\n",
        "c-01-r1.head.js": "try { var t = localStorage.getItem('oa-theme'); if (t === 'light' || t === 'dark') document.documentElement.setAttribute('data-oa-theme', t); } catch (e) {}\n",
        "c-01-r1bad.html": '<nav class="oa-r1b" aria-label="Bad"><p class="oa-r1b-p">Bad.</p></nav>\n',
        "c-01-r1bad.css": ".oa-r1b nav, .oa-r1b-p { color: white }\n.oa-r1b > search { display: block }\n",
        "c-01-r1bad.head.js": "import x from './x.js';\n",
        "c-01-r1clash.html": '<p class="oa-r1-p">A second set that styles the first set\'s class.</p>\n',
        "c-01-r1clash.css": ".oa-r1-p { color: var(--oa-color-text-secondary) }\n",
    }
    r1_01 = chapter("01", "purpose", "Purpose", [rule("01.1", {"code": {"set": "c-01-r1", "name": "Round 1 fixture"}}),
                                                 rule("01.2", {"code": {"set": "c-01-r1bad", "name": "Round 1 faults"}}),
                                                 rule("01.3", {"code": {"set": "c-01-r1clash", "name": "A class clash"}})])

    def stage_of(pg, theme):
        m = re.search(r'data-specimen="c-01-r1--' + theme + r'".*?<div class="code-root">(.*?)</div></div></div>', pg, re.S)
        return m.group(1) if m else ""

    # round 1 (November 11, 2026): chapter 26's worked examples, its downloads, the literal exemption and the table's freshness
    c26_specs = {"s-26-a.html": "<p>Example one, correct.</p>", "s-26-b.html": "<p>Example one, failing.</p>",
                 "s-26-c.html": "<p>Example two, correct.</p>", "s-26-d.html": "<p>Example two, failing.</p>",
                 "s-26-token-table.html": "<p>A table that tokens.json no longer makes.</p>",
                 "s-26-lit.html": '<p><span style="background:#DA3843">A rejected red, shown as a fault.</span></p>',
                 "s-26-litc.html": '<p><span style="background:#DA3843">The same red on a correct plate.</span></p>',
                 "s-26-e.html": "<p>A plate.</p>"}
    c26_man = {k[:-5]: {"chapter": "26", "rule": r, "alt": f"A chapter 26 fixture, {k[:-5]}.", "notes": "fixture"}
               for k, r in (("s-26-a.html", "26.1"), ("s-26-b.html", "26.1"), ("s-26-c.html", "26.1"), ("s-26-d.html", "26.1"),
                            ("s-26-token-table.html", "26.2"), ("s-26-lit.html", "26.2"), ("s-26-litc.html", "26.3"), ("s-26-e.html", "26.3"))}
    c26_man["s-26-lit"]["check_exempt"] = ["literal"]
    # a specimen another maker still owes (pending_for) and one that is simply missing
    c26_man["s-26-owed"] = {"chapter": "26", "rule": "26.4", "alt": "A plate another maker owes, a fixture.", "pending_for": "the identity designer"}
    c26_man["s-26-gone"] = {"chapter": "26", "rule": "26.4", "alt": "A plate nobody wrote, a fixture."}
    c26_man["s-26-litc"]["check_exempt"] = ["literal"]
    c26_code = {"c-26-x.html": '<p class="oa-x">A worked example.</p>\n', "c-26-x.css": ".oa-x { color: var(--oa-color-text-secondary) }\n"}
    c26 = chapter("26", "tokens", "Tokens and how to choose them", [
        rule("26.1", {"examples": [{"title": "One", "correct": {"specimen": "s-26-a", "caption": "A fixture."}, "failure": {"specimen": "s-26-b", "caption": "A fixture."},
                                    "code": {"set": "c-26-x", "name": "Example"}},
                                   {"title": "Two", "correct": "s-26-c", "failure": "s-26-d"}]}),
        rule("26.2", {"downloads": ["tokens.css", "tokens.json"], "correct": {"specimen": "s-26-token-table", "caption": "A fixture."},
                      "failure": {"specimen": "s-26-lit", "caption": "A fixture."}}),
        rule("26.3", {"downloads": ["tokens.json", "a.pdf"], "correct": {"specimen": "s-26-litc", "caption": "A fixture."},
                      "failure": {"specimen": "s-26-e", "caption": "A fixture."}}),
        rule("26.4", {"correct": {"specimen": "s-26-owed", "caption": "A fixture."}, "failure": {"specimen": "s-26-gone", "caption": "A fixture."}})])

    # round 2 (November 11, 2026): the live stages keep their markup (CA-S6), a live link to tokens.css serves the page's
    # copy (CA-M1), a flowing plate may break out (call 13), the paired stages (call 17) and the For builders block (call 6)
    r2_code = {"c-26-caption.html": '<p class="oa-r2-p">Symbol CL-001 and reform R-04, words a builder copies.</p>\n'
                                    '<p class="oa-r2-p"><a class="oa-r2-a" href="tokens.css" download="x.css">Download tokens.css</a></p>\n',
               "c-26-caption.css": ".oa-r2-p { color: var(--oa-color-text-primary) }\n.oa-r2-a { color: var(--oa-color-text-primary) }\n"}
    r2_specs = {"s-26-wide.html": "<p>A flowing plate that breaks out, CL-001.</p>", "s-26-fixed.html": "<p>A fixed plate.</p>"}
    r2_man = {"s-26-wide": {"chapter": "26", "rule": "26.1", "alt": "A flowing plate, a fixture.", "breakout": True, "interactive": True, "fit_switch": False, "notes": "fixture"},
              "s-26-fixed": {"chapter": "26", "rule": "26.1", "alt": "A fixed plate, a fixture.", "width_px": 360, "breakout": True, "notes": "fixture"}}
    r2 = chapter("26", "tokens", "Tokens and how to choose them", [
        rule("26.1", {"correct": {"specimen": "s-26-wide", "caption": "A fixture."}, "failure": {"specimen": "s-26-fixed", "caption": "A fixture."},
                      "code": {"set": "c-26-caption", "name": "Round 2 fixture"}, "tokens": ["oa.color.text.primary.onNewsprint", "--oa-color-surface"]})])

    def r2_stage(pg, theme):
        m = re.search(r'data-specimen="c-26-caption--' + theme + r'".*?<div class="code-root">(.*?)</div></div></div>', pg, re.S)
        return m.group(1) if m else ""

    def r2_block(pg):
        m = re.search(r'<pre class="code" id="[^"]*-css" data-plate-scroll data-frame-name="CSS for chapter \d+"><code>(.*?)</code></pre>', pg, re.S)
        return html.unescape(m.group(1)) if m else ""

    def json_link(pg):
        m = re.search(r'<a class="btn" id="tokens-json-download" data-oa-file href="data:application/json;charset=utf-8;base64,([^"]+)"[^>]*data-oa-zip="([^"]+)"', pg)
        return m

    def zip_holds(b64, name, data):
        import base64 as b
        import io as i
        z = zipfile.ZipFile(i.BytesIO(b.b64decode(b64)))
        return z.namelist() == [name] and z.read(name) == data

    # promotion C (November 11, 2026): the fourth family, the switch for all 41, CL-075 at 48 px and the archive folders
    sw = lambda i, fam, extra="": (f'<svg viewBox="0 0 24 24" width="24" height="24" {hide} data-icon="{i.upper()}" data-icon-family="{fam}"{extra}>'
                                   f'<use class="oa-at-1x" href="#oa-sym-{i}-24px"/><use class="oa-at-2x" href="#oa-sym-{i}"/></svg>')
    m24 = lambda i, fam, extra="": (f'<svg viewBox="0 0 128 128" width="24" height="24" {hide} data-icon="{i.upper()}" data-icon-family="{fam}"{extra}>'
                                    f'<use href="#oa-sym-{i}"/></svg>')
    first_d = lambda f: re.search(r'\sd="([^"]+)"', f.read_text()).group(1)
    fit_a20, fit_b20 = (first_d(ASSETS / f"pillar-pixel-fit/svg/20261109_CL-020-Track-24px-Fit-{o}-Black.svg") for o in "AB")
    c_four = {"s-10-c-four.html": (f"<p>{sw('cl-048', 'topic')} Public records</p><p>{sw('r-06', 'atlas')} On-cycle elections</p>"
                                   f"<p>{pair('cl-020')} Track</p><p>{use('cl-075', accent)} Housing</p>"),
              "s-11-c-redraw.html": f"<p>{util('pause', 16)}Pause</p><p>{util('filter', 16)}Filter</p>"}
    c4, c4m = plates("10", "symbols", "Topic and atlas symbols", ["s-10-c-four"])
    c11, c11m = plates("11", "icons", "Status and utility icons", ["s-11-c-redraw"])
    c_faults = {"s-10-c-faults.html": f"<p>{sw('cl-072', 'topic')} Reform</p><p>{sw('r-45', 'atlas')} Paper ballots</p><p>{sw('cl-001', 'topic')} Voting</p>"
                                      f'<p><svg viewBox="0 0 24 24" width="24" height="24" {hide} data-oa-res="fixed"><use href="#oa-sym-cl-075-24px"/></svg> Housing</p>'}
    cf, cfm = plates("10", "symbols", "Topic and atlas symbols", ["s-10-c-faults"])
    one24 = lambda body, extra="": f'<svg viewBox="0 0 24 24" width="24" height="24" {hide}{extra}>{body}</svg>'
    c_res = {"s-10-c-good.html": f"<p>{sw('cl-048', 'topic')} Public records</p><p>{sw('r-06', 'atlas')} On-cycle elections</p><p>{sw('cl-001', 'topic')} Voting</p><p>{pair('cl-021')} Connect</p>",
             "s-10-c-master.html": f"<p>{m24('cl-001', 'topic')} Voting</p>",
             "s-10-c-pillar.html": f"<p>{m24('cl-019', 'pillar')} Explain</p>",
             "s-10-c-alone.html": f"<p>{one24('<use href=\"#oa-sym-cl-004-24px\"/>')} Petition</p>",
             "s-10-c-mismatch.html": f"<p>{one24('<use class=\"oa-at-1x\" href=\"#oa-sym-cl-006-24px\"/><use class=\"oa-at-2x\" href=\"#oa-sym-cl-010\"/>')} Civic ties</p>",
             "s-10-c-offlist.html": (f'<p><svg viewBox="0 0 128 128" width="48" height="48" {hide}><use class="oa-at-1x" href="#oa-sym-cl-025"/>'
                                     f'<use class="oa-at-2x" href="#oa-sym-cl-029"/></svg> Congress</p>'),
             "s-10-c-housing.html": f"<p>{sw('cl-075', 'topic')} Housing</p>",
             "s-10-c-utility.html": f"<p>{one24('<use class=\"oa-at-1x\" href=\"#oa-sym-u-close-24px\"/>')}Close</p>",
             "s-10-c-accent.html": f"<p>{sw('cl-048', 'topic', accent)} Public records</p>",
             "s-10-c-accent-fixed.html": f"<p>{m24('r-06', 'atlas', ' data-oa-res=\"fixed\"' + accent)} On-cycle elections</p>",
             "s-10-c-big.html": f'<p><svg viewBox="0 0 24 24" width="48" height="48" {hide}><use href="#oa-sym-cl-048-24px"/></svg> Public records</p>',
             "s-10-c-twoonly.html": f"<p>{one24('<use class=\"oa-at-2x\" href=\"#oa-sym-cl-048\"/>')} Public records</p>",
             "s-10-c-fixed.html": (f'<p><svg viewBox="0 0 24 24" width="96" height="96" {hide} data-oa-res="fixed"><use href="#oa-sym-cl-048-24px"/></svg> The fit, enlarged</p>'
                                   f'<p>{m24("cl-048", "topic", " data-oa-res=\"fixed\"")} The master at 24 px on every screen</p>'),
             "s-10-c-big48.html": f"<p>{use('cl-048')} Public records</p><p>{use('cl-075')} Housing</p>"}
    cr, crm = plates("10", "symbols", "Topic and atlas symbols", [k[:-5] for k in c_res])
    c_nolist = {"s-10-c-nolist.html": f"<p>{sw('cl-048', 'topic')} Public records</p><p>{m24('cl-001', 'topic')} Voting</p>"}
    cn, cnm = plates("10", "symbols", "Topic and atlas symbols", ["s-10-c-nolist"])
    scenarios += [
        ("round 1, code to copy: names per stage, color words, the switch's target, the head script, and landmarks drawn as groups (AX-S8)",
         {"01-purpose.json": r1_01}, {"code": r1_code},
         {"warn": ["c-01-r1bad: the selector \".oa-r1b nav\" names <nav> by its tag", "c-01-r1bad: the head script holds an import",
                   "c-01-r1bad: the CSS sets 1 literal color(s) (white)",
                   "c-01-r1clash: its CSS styles .oa-r1-p, which code set c-01-r1 also styles"],
          "absent": ["code set c-01-r1:", "c-01-r1bad: the selector \".oa-r1b > search\""],
          "html": ['name="c-01-r1--light--oa-r1-view"', 'name="c-01-r1--dark--oa-r1-view"', 'name="c-01-r1--dark--oa-r1-pick"',
                   'data-oa-theme-for="c-01-r1--light--oa-r1-page"', 'data-oa-theme-for="c-01-r1--dark--oa-r1-page"',
                   '<div role="group" data-oa-landmark="nav" class="oa-r1-nav" aria-label="Sections">',
                   '<div role="group" data-oa-landmark="section" class="oa-r1-sec" aria-label="A named part">',
                   '<div role="group" data-oa-landmark="navigation" class="oa-r1-more" aria-label="More">',
                   'In the two live demos, <code>&lt;nav&gt;</code>, <code>&lt;section&gt;</code> and the navigation landmark are drawn as a plain group',
                   '<div class="code-panel" data-code-lang="head">', '>Copy the head script</button>', 'name=&quot;oa-r1-view&quot;'],
          "tests": [("no landmark element and no landmark role is left in a live stage", lambda pg: all(
                         s and not re.search(r"<(?:nav|header|footer|aside|main|search)\b|role=\"(?:navigation|banner|search|contentinfo|complementary|main|region)\"", s)
                         for s in (stage_of(pg, "light"), stage_of(pg, "dark")))),
                    ("the unnamed section stays a section, and the closing tags pair up", lambda pg: '<section class="oa-r1-plain">' in stage_of(pg, "light")
                     and stage_of(pg, "light").count("<section") == stage_of(pg, "light").count("</section>")
                     and stage_of(pg, "light").count("<div") == stage_of(pg, "light").count("</div>") + 0),
                    ("the copy keeps its landmarks and its own names", lambda pg: "&lt;nav class=&quot;oa-r1-nav&quot;" in pg and "&lt;section class=&quot;oa-r1-sec&quot;" in pg),
                    ("the head script runs nowhere: it is no script element and the live stages hold none of it",
                     lambda pg: "getItem('oa-theme')" not in pg and 'data-oa-code-js="c-01-r1"' not in pg and "localStorage" not in stage_of(pg, "light"))]}),
        ("round 1, chapter 26: worked examples, the tokens.json download once, the literal exemption and the token table's freshness",
         {"26-tokens.json": c26}, {"specimens": c26_specs, "manifest": c26_man, "code": c26_code},
         {"note": ["s-26-owed is pending: the identity designer owes it"],
          "warn": ["s-26-token-table is not what tokens.json", "\"downloads\" names 'a.pdf'", "specimen file work/build/guide/specimens/s-26-gone.html is missing",
                   "s-26-litc: check_exempt ['literal']: contrast, red, locked and literal exemptions are for failure cases only"],
          "absent": ["[Rule 26.1] the rule has no", "s-26-lit: 1 literal color", "example 1 has no", "example 2 has no", "s-26-owed.html is missing"],
          "html": ['<p class="ex-head" id="rule-26-1-ex-1"><span class="ex-n">Example 1</span> <span class="ex-t">One</span></p>',
                   '<span class="ex-n">Example 2</span>', 'id="tokens-json-download" data-oa-file', '<a class="btn" href="#tokens-json-download" data-oa-download="tokens-json-download">Download tokens.json, JSON, ',
                   '<a class="btn" href="#tokens-download" data-oa-download="tokens-download">Download tokens.css, CSS, ', 'id="tokens-download" data-oa-file data-oa-file-words="Download tokens.css',
                   'data-oa-zip-words="Download tokens.json in a zip file, ZIP, ', 'download="20261106_Oath-And-Action-Tokens.json"'],
          "tests": [("the page carries tokens.json once, byte for byte, and its zip holds it alone",
                     lambda pg: pg.count('id="tokens-json-download"') == 1 and json_link(pg) is not None
                     and base64.b64decode(json_link(pg).group(1)) == TOKENS_JSON.read_bytes() and zip_holds(json_link(pg).group(2), "tokens.json", TOKENS_JSON.read_bytes())),
                    ("each example's line, then its correct plate, failure plate and code, in order",
                     lambda pg: 0 < pg.find('id="rule-26-1-ex-1"') < pg.find('id="fig-s-26-a"') < pg.find('id="fig-s-26-b"') < pg.find('id="code-c-26-x"')
                     < pg.find('id="rule-26-1-ex-2"') < pg.find('id="fig-s-26-c"') < pg.find('id="fig-s-26-d"'))]}),
        ("round 2: live stages keep their markup, a live tokens.css link serves the page's copy, a flowing plate breaks out, paired stages, the For builders block",
         {"26-tokens.json": r2}, {"specimens": r2_specs, "manifest": r2_man, "code": r2_code},
         {"html": ['data-breakout>', '<div class="code-demo code-demo--pair">', '<a data-oa-file="tokens-download" class="oa-r2-a" href="tokens.css"',
                   'It holds no themes and no surface classes, so it cannot stand in for tokens.css.', 'the body takes no surface class'],
          "tests": [("no span.nw inside either live stage, and the ID text stays as the builder wrote it",
                     lambda pg: all(st and 'class="nw"' not in st and "CL-001" in st for st in (r2_stage(pg, "light"), r2_stage(pg, "dark")))),
                    ("the panel keeps the builder's link, with no data-oa-file", lambda pg: "href=&quot;tokens.css&quot;" in pg and "data-oa-file=&quot;" not in pg),
                    ("a fixed-width plate never takes data-breakout", lambda pg: pg.count(" data-breakout>") == 1),
                    ("the For builders block holds no surface class, no theme and no claim that it works alone",
                     lambda pg: r2_block(pg) and ".oa-surface-" not in r2_block(pg) and "data-oa-theme" not in r2_block(pg) and "works on its own" not in pg),
                    ("a short name's light and dark targets join the block", lambda pg: "--oa-color-surface-newsprint:" in r2_block(pg) and "--oa-color-surface-charcoal:" in r2_block(pg)),
                    ("a short name's chip prints each theme's value", lambda pg: 'class="tok-val">Light theme #' in pg and 'class="tok-val">Dark theme #' in pg)]}),
        ("promotion C: four families; the 37 fits as oa-sym-<id>-24px; CL-075 at 48 px; DR-208's 16 px files, never _archive/",
         {"10-symbols.json": c4, "11-icons.json": c11}, {"specimens": c_four, "manifest": {**c4m, **c11m}},
         {"absent": ["reference(s) to no symbol", "draws the 24 px fit", "draws its master on 1x", "[sprite ", "switches to", "is marked oa-at-",
                     "sets --oa-icon-accent", "is a second drawing", "fit drawn at", "lacks", "gives no list"],
          "html": ['data-sprite="fit-24"', '<symbol id="oa-sym-cl-048-24px" viewBox="0 0 24 24"><g shape-rendering="crispEdges">',
                   '<symbol id="oa-sym-r-06-24px" viewBox="0 0 24 24"><g shape-rendering="crispEdges">', '<symbol id="oa-sym-cl-075" viewBox="0 0 128 128">',
                   '<use class="oa-at-1x" href="#oa-sym-r-06-24px"/><use class="oa-at-2x" href="#oa-sym-r-06"/></svg>'],
          "tests": [("one sprite per family, four in all, right after <body> and before the skip links",
                     lambda pg: sorted(f for f, _ in sprites_of(pg)) == ["civic-line", "fit-24", "pillar", "utility"]
                     and re.search(r'<body\b[^>]*>\s*(<svg class="oa-sprite".*?</svg>){4}\s*<a class="skip"', pg, re.S) is not None),
                    ("the sprite holds each symbol the page references, once, and no other",
                     lambda pg: sorted(s for s, _ in symbols_of(pg)) == sorted(set(re.findall(r'href="#(oa-sym-[a-z0-9-]+)"', pg)))),
                    ("a fit draws in currentColor, one color, with no ink, accent, id or comment of its file",
                     lambda pg: all('fill="currentColor"' in b and "#121212" not in b and "oa-icon-accent" not in b and " id=" not in b and "<!--" not in b
                                    for s, b in symbols_of(pg) if s in ("oa-sym-cl-048-24px", "oa-sym-r-06-24px"))),
                    ("CL-075's accent draws through --oa-icon-accent", lambda pg: "var(--oa-icon-accent,currentColor)" in dict(symbols_of(pg)).get("oa-sym-cl-075", "")),
                    # Apply 3b (B35): only the masters of the 41 read --oa-icon-line; CL-075 is off the list and keeps its strokes as attributes
                    ("a master off the list of 41 keeps its line as its file writes it", lambda pg: "--oa-icon-line" not in dict(symbols_of(pg))["oa-sym-cl-075"] and 'stroke-width="' in dict(symbols_of(pg))["oa-sym-cl-075"]),
                    ("R-06, on the list, reads the line with its own 2.9674 units as the fallback", lambda pg: "stroke-width:var(--oa-icon-line,2.9674)" in dict(symbols_of(pg))["oa-sym-r-06"]),
                    ("the 16 px Pause is DR-208's redraw, 5 px bars", lambda pg: "M10.5 2.75 L12.5 2.75" in dict(symbols_of(pg)).get("oa-sym-u-pause-16px", "")),
                    ("the 16 px Filter is DR-208's option A", lambda pg: "L10.414 6.295" in dict(symbols_of(pg)).get("oa-sym-u-filter-16px", "")),
                    ("no drawing in an _archive/ folder reaches the sprite: Pause, Filter and the superseded pillar fit",
                     lambda pg: "L11.5 2.75" not in pg and "L9.414 7.545" not in pg and fit_a20 != fit_b20 and fit_b20 in pg and fit_a20 not in pg)]}),
        ("promotion C: the 24 px fits folder's faults (a fit missing, off the list, a pillar fit, 16 px, a second file, no master)",
         {"10-symbols.json": cf}, {"specimens": c_faults, "manifest": cfm, "sprites": "fits"},
         {"warn": ["20261111_Civic-Line-CL-075-Housing-24px-Fit-Black.svg: CL-075 is off the list of 41 that read at 24 px (DR-136), so no fit of it is in use; the sprite leaves it out",
                   "20261111_Civic-Line-CL-019-Explain-24px-Fit-Black.svg: CL-019 is a pillar icon, whose fits are read from pillar-icons/",
                   "20261111_Civic-Line-CL-004-Petition-16px-Fit-Black.svg is sized 16 px, and the 24 px fits family takes 24 px only",
                   "20261111_Civic-Line-CL-001-Voting-24px-Fit-Copy-Black.svg is a second drawing for oa-sym-cl-001-24px",
                   "civic-line-v6/fit-24 lacks 1 of the 37 fits in use: CL-072 (DR-179, DR-209)",
                   "20261111_Civic-Line-R-45-Paper-Ballots-And-Audits-24px-Fit-Black.svg: R-45 has no master in civic-line-v6/black/ to draw on 2x screens",
                   "reference(s) to no symbol: oa-sym-cl-072-24px, oa-sym-cl-075-24px, oa-sym-r-45"],
          "absent": ["Red-Black", "_archive", "pillar-icons lacks", "[s-10-c-faults] oa-sym-cl-001-24px"],
          "tests": [("the page still builds, with the fits that exist and none the folder may not hold",
                     lambda pg: {"oa-sym-cl-001-24px", "oa-sym-r-45-24px", "oa-sym-cl-001"} <= {s for s, _ in symbols_of(pg)}
                     and "oa-sym-cl-075-24px" not in {s for s, _ in symbols_of(pg)})]}),
        ("promotion C: the 1x and 2x pattern for all 41 (DR-179, DR-209): each 24 px drawing pairs its fit and master, and only the 41 switch",
         {"10-symbols.json": cr}, {"specimens": c_res, "manifest": crm},
         {"warn": ["[s-10-c-master] CL-001 at 24 px draws its master on 1x screens; DR-209 gives 1x screens the fit",
                   "[s-10-c-pillar] CL-019 at 24 px draws its master on 1x screens; DR-179 gives 1x screens the fit",
                   "[s-10-c-alone] oa-sym-cl-004-24px draws the 24 px fit on 2x screens too",
                   "[s-10-c-mismatch] oa-sym-cl-006-24px switches to oa-sym-cl-010 on 2x screens; each fit switches to its own master, oa-sym-cl-006",
                   "[s-10-c-offlist] oa-sym-cl-025 is marked oa-at-1x but is no pixel fit of the 41",
                   "[s-10-c-offlist] oa-sym-cl-029 is marked oa-at-2x but is no master of the 41",
                   "[s-10-c-housing] oa-sym-cl-075-24px is marked oa-at-1x but is no pixel fit of the 41",
                   "[s-10-c-housing] oa-sym-cl-075 is marked oa-at-2x but is no master of the 41",
                   "[s-10-c-utility] oa-sym-u-close-24px is marked oa-at-1x but is no pixel fit of the 41",
                   "[s-10-c-accent] a topic or atlas symbol under 48 px (oa-sym-cl-048-24px) sets --oa-icon-accent",
                   "[s-10-c-accent-fixed] a topic or atlas symbol under 48 px (oa-sym-r-06) sets --oa-icon-accent",
                   "[s-10-c-big] oa-sym-cl-048-24px is a 24 px fit drawn at 48 px",
                   "[s-10-c-twoonly] oa-sym-cl-048 draws only on 2x screens"],
          "absent": ["[s-10-c-good]", "[s-10-c-fixed]", "[s-10-c-big48]", "[s-10-c-accent-fixed] R-06 at 24 px", "[s-10-c-big] oa-sym-cl-048-24px draws"],
          "html": [".oa-at-2x { display: none }", "@media (min-resolution: 2dppx) { .oa-at-1x { display: none } .oa-at-2x { display: inline; --oa-icon-line: 4.3 } .oa-at-1x[href$=\"-48px\"] + .oa-at-2x { --oa-icon-line: 5.33 } .oa-at-2x[href$=\"-cl-051\"] { --oa-icon-line: initial } }"],
          "tests": [("the sprite holds each fit and master the good pattern names",
                     lambda pg: {"oa-sym-cl-048-24px", "oa-sym-cl-048", "oa-sym-r-06-24px", "oa-sym-r-06", "oa-sym-cl-021-24px", "oa-sym-cl-021"} <= {s for s, _ in symbols_of(pg)})]}),
        ("promotion C: with no list of 41 to read, a warning, and the drawings whose 24 px fits are read still switch",
         {"10-symbols.json": cn}, {"specimens": c_nolist, "manifest": cnm, "no_list": True},
         {"warn": ["gives no list of 41 IDs with the four pillar icons", "[s-10-c-nolist] CL-001 at 24 px draws its master on 1x screens"],
          "absent": ["[s-10-c-nolist] oa-sym-cl-048", "lacks", "off the list"]}),
    ]
    # Phase 3, round 1 fix pass (D3-480): a plate with two true sizes, and a chapter's shared plate CSS printed once
    w2_specs = {"s-26-w2.html": "<p>A plate composed for two widths.</p>", "s-26-w2b.html": "<p>A second.</p>"}
    w2_specs["s-26-w2c.html"] = "<p>A plate whose frame is a container, one true size.</p>"
    w2_man = {"s-26-w2": {"chapter": "26", "rule": "26.1", "alt": "A plate with two true sizes, a fixture.", "width_px": 328, "wide_px": 680, "fit_switch": False, "notes": "fixture"},
              "s-26-w2c": {"chapter": "26", "rule": "26.2", "alt": "A plate whose frame is a query container, a fixture.", "width_px": 328, "frame_container": True, "fit_switch": False, "notes": "fixture"},
              "s-26-w2b": {"chapter": "26", "rule": "26.1", "alt": "A plate with a wide size under its narrow one, a fixture.", "width_px": 328, "wide_px": 300, "fit_switch": False, "notes": "fixture"}}
    w2 = chapter("26", "tokens", "Tokens and how to choose them", [rule("26.1", {"correct": {"specimen": "s-26-w2", "caption": "A fixture."},
                                                                              "failure": {"specimen": "s-26-w2b", "caption": "A fixture."}}),
                                                                    rule("26.2", {"correct": {"specimen": "s-26-w2c", "caption": "A fixture."}})],
                 plate_css=".oa-w2 { color: var(--oa-color-text-primary) }\n.oa-w2-bad { color: #E63946 }")
    sk_specs = {"s-26-skp.html": '<svg class="oac-svg oac-sketch" width="200" height="100" viewBox="0 0 200 100" role="img" aria-label="A"><rect x="1" y="1" width="9" height="9" class="oac-f-subject"/></svg>\n'
                                 '<svg class="oac-svg oac-sketch" width="180" height="100" viewBox="0 0 180 100" role="img" aria-label="B" data-label="Grouped bars"><rect x="1" y="1" width="9" height="9" class="oac-f-subject"/></svg>',
                "s-26-sk1.html": '<svg class="oac-svg oac-sketch" width="230" height="100" viewBox="0 0 230 100" role="img" aria-label="C"><rect x="1" y="1" width="9" height="9" class="oac-f-subject"/></svg>'}
    sk_man = {"s-26-skp": {"chapter": "26", "rule": "26.1", "alt": "A misleading form beside the better one, a fixture.", "illustrative": True, "notes": "fixture"},
              "s-26-sk1": {"chapter": "26", "rule": "26.2", "alt": "One misleading form, a fixture.", "illustrative": True, "width_px": 230, "fit_switch": False, "notes": "fixture"}}
    sk = chapter("26", "tokens", "Tokens and how to choose them", [
        {"id": "26.1", "entry": True, "use_when": ["A fixture."], "title": "Rule 26.1 in a fixture.", "rule": "A fixture rule.", "why": {"text": "A fixture with the chapter's basis."},
         "correct": {"specimen": "s-26-skp", "caption": "A fixture.", "kind": "avoid", "label": "Radar chart, a form that misleads"}},
        {"id": "26.2", "entry": True, "use_when": ["A fixture."], "title": "Rule 26.2 in a fixture.", "rule": "A fixture rule.", "why": {"text": "A fixture.", "basis": "WCAG 2.2"},
         "correct": {"specimen": "s-26-sk1", "caption": "A fixture.", "kind": "avoid", "label": "Streamgraph, a form that misleads"}}],
        basis="Design judgment, from a fixture's chart system")
    scenarios += [
        ("round 1 fix pass: an avoid pair under its bar and Use instead (D3-486); a chapter's basis stated once (BC S18)",
         {"26-tokens.json": sk}, {"specimens": sk_specs, "manifest": sk_man},
         {"absent": ["why.basis is empty"],
          "html": ['<div class="sk-pair"><div class="sk-half sk-avoid"><p class="plate-dnp">',
                   '<p class="plate-use"><span aria-hidden="true"></span><span class="plate-bar-l"><span>Use instead<span class="vh">:</span></span><span>Grouped bars</span></span></p>',
                   '<span class="plate-bar-l"><span>Form to avoid<span class="vh">:</span></span><span>Do not publish</span></span>',
                   'role="group" aria-label="Radar chart, a form that misleads, Rule 26.1"',
                   'class="basis basis--chapter basis--judgment"><span class="basis-k">Basis</span> Design judgment, from a fixture',
                   '<span class="basis-k">Basis</span> WCAG 2.2'],
          "tests": [("one drawing keeps the bar over it and no pair", lambda pg: re.search(r'data-specimen="s-26-sk1"[^>]*><p class="plate-dnp">', pg) is not None),
                    ("the chapter's basis prints once, and the rule that shares it prints no box", lambda pg: pg.count('class="basis basis--chapter') == 1
                     and pg.count('<span class="basis-k">Basis</span>') == 2)]}),
        ("round 1 fix pass: a plate with two true sizes (wide_px) and a chapter's shared plate CSS (D3-480)",
         {"26-tokens.json": w2}, {"specimens": w2_specs, "manifest": w2_man},
         {"warn": ["s-26-w2b: wide_px 300 needs a number above width_px (328); ignored", "\"plate_css\": 1 literal color value(s) (#E63946)"],
          "absent": ["s-26-w2: wide_px"],
          "html": ['style="--w:328px;--w2:680px" data-width="328" data-wide="680"', 'data-width="328" style="--w:328px;--w2:680px" data-wide="680"',
                   'True size, 680\u00a0px wide; 328\u00a0px in a column under\u00a0680\u00a0px',
                   '<style data-plate-css>@scope (#tokens [data-specimen]) {'],
          "tests": [("the shared plate CSS prints once, at the head of its chapter", lambda pg: pg.count("data-plate-css") == 1
                     and pg.find('id="tokens"') < pg.find("data-plate-css") < pg.find('id="fig-s-26-w2"')),
                    ("the shell switches the stage by its frame's container", lambda pg: "container:oa-frame/inline-size" in pg.replace(" ", "")
                     and "@container oa-frame (min-width: 680px)" in pg or "@container oa-frame (min-width:680px)" in pg),
                    ("RS-S1 (round 2): from 48em a frame with two true sizes narrows its mat to as little as 8 px to hold the wide stage",
                     lambda pg: re.search(r"\.plate-scroll\[data-wide\]\s*\{\s*--room2:\s*calc\(100% - var\(--w2\)\)", pg) is not None
                     and "(2 * var(--oa-space-100) + 2px - var(--room2)) * 1000" in pg),
                    ("a plate whose wide_px is ignored keeps one true size", lambda pg: 'data-specimen="s-26-w2b"' in pg
                     and not re.search(r'data-specimen="s-26-w2b"[^>]*data-wide', pg)),
                    ("frame_container makes the frame a container with one true size; wide_px does too; a plain plate's frame is none",
                     lambda pg: re.search(r'data-frame-name="Correct application, Rule 26\.2" data-width="328" style="--w:328px" data-frame-container>', pg) is not None
                     and re.search(r'data-frame-name="Correct application, Rule 26\.1"[^>]*data-wide="680" data-frame-container>', pg) is not None
                     and re.search(r'data-frame-name="Failure case, Rule 26\.1"[^>]*data-frame-container', pg) is None
                     and "True size, 328 px wide" in pg)]}),
    ]
    # DR-255 (board 2): DR-64's one exception is sketch 14.124's misleading half alone. Its red passes; a literal in the
    # same file's better half, and the same red in another avoid sketch's misleading half, still warn
    half = lambda fill, extra="": (f'<svg class="oac-svg oac-sketch" width="200" height="100" viewBox="0 0 200 100" role="img" aria-label="A"{extra}>'
                                   f'<rect x="1" y="1" width="9" height="9" {fill}/></svg>')
    ex_specs = {"s-14-124-sketch.html": half('fill="#CC0000"') + "\n" + half('fill="#2C7BB6"', ' data-label="Panels by party"'),
                "s-26-skx.html": half('fill="#CC0000"') + "\n" + half('class="oac-f-subject"', ' data-label="Panels by party"')}
    ex_man = {"s-14-124-sketch": {"chapter": "26", "rule": "26.1", "alt": "A party-colored map beside two panels, a fixture.", "illustrative": True, "notes": "fixture"},
              "s-26-skx": {"chapter": "26", "rule": "26.2", "alt": "Another misleading form beside the better one, a fixture.", "illustrative": True, "notes": "fixture"}}
    ex = chapter("26", "tokens", "Tokens and how to choose them", [
        {"id": "26.1", "entry": True, "use_when": ["A fixture."], "title": "Rule 26.1 in a fixture.", "rule": "A fixture rule.", "why": {"text": "A fixture.", "basis": "WCAG 2.2"},
         "correct": {"specimen": "s-14-124-sketch", "caption": "A fixture.", "kind": "avoid", "label": "Party-colored map, a form that misleads"}},
        {"id": "26.2", "entry": True, "use_when": ["A fixture."], "title": "Rule 26.2 in a fixture.", "rule": "A fixture rule.", "why": {"text": "A fixture.", "basis": "WCAG 2.2"},
         "correct": {"specimen": "s-26-skx", "caption": "A fixture.", "kind": "avoid", "label": "Party-colored map, a form that misleads"}}])
    scenarios += [
        ("board 2: DR-64's one exception, sketch 14.124's misleading half alone, may draw literal colors (DR-255)",
         {"26-tokens.json": ex}, {"specimens": ex_specs, "manifest": ex_man},
         {"warn": ["s-14-124-sketch: 1 literal color value(s) (#2C7BB6)", "s-26-skx: 1 literal color value(s) (#CC0000)"],
          "absent": ["#CC0000, ", "(#2C7BB6, #CC0000)"],
          "html": ['<div class="sk-pair"><div class="sk-half sk-avoid"><p class="plate-dnp">'],
          "tests": [("the exempt half still draws its red, under the do-not-publish bar", lambda pg: re.search(
              r'data-specimen="s-14-124-sketch".*?<div class="sk-half sk-avoid"><p class="plate-dnp">.*?fill="#CC0000"', pg, re.S) is not None)]}),
    ]
    # R5-2a (Phase 3 round 5): an extra with "contents": true takes a line in the local contents, at the head of the list when
    # it sits before the rules, inside its rule's group when it sits after one; an extra without it keeps no line, as today
    ct_specs = {f"s-26-{k}.html": f"<p>A {k} plate, a fixture.</p>" for k in ("front", "mid", "plain")}
    ct_man = {f"s-26-{k}": {"chapter": "26", "rule": None, "alt": f"A {k} plate that names what it shows, a fixture.", "notes": "fixture"} for k in ("front", "mid", "plain")}
    ct = chapter("26", "tokens", "Tokens and how to choose them", [rule(f"26.{k}") for k in range(1, 5)],
                 groups=[{"number": 1, "before_rule": "26.1", "title": "First", "line": "A fixture group."},
                         {"number": 2, "before_rule": "26.3", "title": "Second", "line": "A fixture group."}],
                 extras=[{"specimen": "s-26-front", "label": "Choose one", "caption": "A fixture.", "contents": True, "placement": "head", "frame": "none"},
                         {"specimen": "s-26-mid", "after_rule": "26.2", "label": "A reference plate", "caption": "A fixture.", "contents": True},
                         {"specimen": "s-26-plain", "after_rule": "26.3", "label": "No line", "caption": "A fixture."}])
    scenarios += [
        ("round 5: a contents extra takes a line in the local contents, before the groups or inside its rule's group (R5-2a)",
         {"26-tokens.json": ct}, {"specimens": ct_specs, "manifest": ct_man},
         {"absent": ["an extra", "contents line"],
          "html": ['<figure class="plate plate--extra plate--bare" id="fig-s-26-front" data-oa-contents>', '<figure class="plate plate--extra" id="fig-s-26-plain">'],
          "tests": [("the front extra's line opens the list, before group 1", lambda pg: re.search(
                        r'<p class="local-toc-title" id="tokens-toc-t">In this chapter</p><ul aria-labelledby="tokens-toc-t"><li class="toc-extra"><a href="#fig-s-26-front">Choose one</a></li><li class="toc-group">', pg) is not None),
                    ("the mid extra's line sits in group 1's list, after Rule 26.2", lambda pg: re.search(
                        r'<span class="toc-rid">Rule 26\.2</span>[^<]*</a></li><li class="toc-extra"><a href="#fig-s-26-mid">A reference plate</a></li></ul></li><li class="toc-group">', pg) is not None),
                    ("an extra without contents takes no line", lambda pg: 'href="#fig-s-26-plain"' not in pg),
                    ("the plate sits where it did: the front extra before group 1's head", lambda pg: 0 <= pg.find('id="fig-s-26-front"') < pg.find('id="tokens-g-1"') if 'id="tokens-g-1"' in pg else 0 <= pg.find('id="fig-s-26-front"') < pg.find('data-group="1"')),
                    ("D3-1888: a head extra stands in the chapter's head, after the introduction and before the rule index", lambda pg: 0 <= pg.find('<p class="intro') < pg.find('id="fig-s-26-front"') < pg.find('<div class="rule-index"') if '<p class="intro' in pg else 0 <= pg.find('id="fig-s-26-front"') < pg.find('<div class="rule-index"')),
                    ("an extra after a rule stays in the chapter's body", lambda pg: pg.find('<div class="ch-body">') < pg.find('id="fig-s-26-mid"')),
                    ("DD-G6: a bare extra prints with its own scoped rules, its stage on the page's ground; a framed one keeps its surface", lambda pg:
                        '<style data-oa-bare>#fig-s-26-front.plate--bare>.plate-head{' in pg and 'class="plate plate--extra plate--bare" id="fig-s-26-front"' in pg
                        and re.search(r'class="plate-stage" data-specimen="s-26-front"', pg) is not None
                        and re.search(r'class="plate-stage oa-surface-newsprint" data-specimen="s-26-mid"', pg) is not None and pg.count('data-oa-bare') == 1)]}),
    ]
    # The fix pass after rounds 4 and 5 (November 16, 2026): call 11, an image stage's words in one hidden picture (DR-278 (b)),
    # and call 14's guards: braces that balance in every plate style, no plate script that selects across the page, and a
    # palette plate that tokens.json still makes
    fx_specs = {"s-14-pic.html": "<p>Words a sighted reader sees in the picture.</p>",
                "s-14-picbtn.html": '<p>A picture that holds a <button type="button">button</button>.</p>',
                "s-14-live.html": "<p>A readable plate.</p>",
                "s-14-brace.html": "<style>.a { color: var(--oa-color-text-primary) } } .b { color: var(--oa-color-text-primary) }</style><p>A stray brace.</p>",
                "s-14-open.html": "<style>.a { color: var(--oa-color-text-primary) </style><p>A block left open.</p>",
                "s-14-strings.html": ("<style>/* { */ .a::before { content: \"}\" } .b::after { content: '{' } .c { background: url(data:image/gif;base64,R0lG) }</style>"
                                      "<p>Braces in a comment and strings.</p>"),
                "s-14-sel.html": '<div class="tt"></div><script>document.querySelectorAll(".tt").forEach(function (b) { b.hidden = true; });</script>',
                "s-14-own.html": ('<div class="tt"></div><script>(function () { var S = document.currentScript.closest("[data-specimen]"); if (!S) return; '
                                  'S.querySelectorAll(".tt").forEach(function (b) { b.hidden = true; }); })();</script>'
                                  '<script type="text/plain">document.querySelector(".tt")</script>'),
                "s-14-palette-spec.html": "<p>A palette plate that tokens.json no longer makes.</p>",
                "s-14-ill.html": '<p><span class="illus">Illustrative</span> A notice for a hearing.</p>'}
    fx_ids = [k[:-5] for k in fx_specs]
    fx_man = {sid: {"chapter": "14", "rule": f"14.{i + 1}", "alt": f"A fix pass fixture, {sid}, at true size.", "notes": "fixture"} for i, sid in enumerate(fx_ids)}
    fx_man["s-14-live"]["readable"] = True
    fx_man["s-14-sel"]["interactive"] = True
    fx_man["s-14-own"]["interactive"] = True
    fx_man["s-14-pic"]["alt"] = "Words a sighted reader sees in the picture, a fixture."
    fx_man["s-14-ill"]["alt"] = "A notice for a hearing, a fixture."
    fx14 = chapter("14", "data-visualization", "Data visualization", [rule(f"14.{i + 1}", {"correct": {"specimen": sid, "caption": "A fixture."}})
                                                                       for i, sid in enumerate(fx_ids)])
    scenarios += [
        ("the fix pass after rounds 4 and 5: an image stage heard once (call 11), and the build's guards (call 14)",
         {"14-data-visualization.json": fx14}, {"specimens": fx_specs, "manifest": fx_man},
         {"warn": ["s-14-palette-spec is not what tokens.json", "s-14-brace: style block 1's braces do not balance (a closing brace with no block open",
                   "s-14-open: style block 1's braces do not balance (1 block left open", "s-14-sel: a plate script selects across the page (document.querySelectorAll)",
                   "s-14-picbtn: an image stage holds a link, button"],
          "absent": ["s-14-strings: style block", "s-14-own: a plate script", "s-14-pic: an image stage", "s-14-live: an image stage", "s-14-pic: style block"],
          "tests": [("an image stage's fragment sits in one picture hidden from the accessibility tree", lambda pg: re.search(
                        r'data-specimen="s-14-pic"[^>]*role="img" aria-label="Words a sighted reader sees in the picture, a fixture\."><div data-oa-picture aria-hidden="true"><p>Words a sighted', pg) is not None),
                    ("the picture closes where the stage does, so nothing in the stage stands beside it", lambda pg: re.search(
                        r'<div data-oa-picture aria-hidden="true"><p>Words a sighted reader sees in the picture\.</p></div></div>', pg) is not None),
                    ("a readable stage keeps its words open to a screen reader", lambda pg: re.search(r'data-specimen="s-14-live"[^>]*role="group"[^>]*><p>A readable', pg) is not None),
                    ("an interactive stage keeps its controls and words open", lambda pg: re.search(r'data-specimen="s-14-own"[^>]*role="group"[^>]*><div class="tt">', pg) is not None),
                    ("the main session's ruling: only the two stages whose alt carries every word are hidden, of seven image stages", lambda pg:
                        len(re.findall(r'data-specimen="[^"]+"[^>]*role="img"', pg)) == 7 and pg.count('<div data-oa-picture aria-hidden="true">') == 2),
                    ("a stage whose alt lacks a word keeps its fragment open, heard twice and never lost", lambda pg:
                        'data-specimen="s-14-open"' in pg and re.search(r'data-specimen="s-14-open"[^>]*><div data-oa-picture', pg) is None),
                    ("a stage that holds a control is never hidden, whatever its alt", lambda pg: re.search(r'data-specimen="s-14-picbtn"[^>]*><div data-oa-picture', pg) is None),
                    ("an alt that lacks only the picture's Illustrative label leads with it, and that stage is hidden (DR-97)", lambda pg:
                        re.search(r'data-specimen="s-14-ill"[^>]*role="img" aria-label="Illustrative\. A notice for a hearing, a fixture\."><div data-oa-picture aria-hidden="true">', pg) is not None
                        and pg.count('aria-label="Illustrative. ') == 1)]}),
    ]
    # Chat 10 (P4-5, contract C1): a photograph two plates name is carried once, in the head; a tight crop takes its frame;
    # a photograph placed by its path, an unknown name and a request with no alt warn, and a second copy is found; chapter 16
    # builds in place of its placeholder, under Evidence and media
    lake = guide_photos.uri("lake-isabella-2014").split(",", 1)[1]
    ph_specs = {"s-16-1-correct.html": '<img data-oa-photo="lake-isabella-2014" alt="An official at a map, a fixture." class="ph">',
                "s-16-1-failure.html": '<img data-oa-photo="lake-isabella-2014" data-oa-crop="24 0 600 400" alt="A tight crop, a fixture." class="ph">',
                "s-16-2-correct.html": f'<img src="{guide_photos.PHOTOS["rotunda-2005"]["file"]}" alt="Placed by its path, a fixture.">',
                "s-16-3-correct.html": '<img data-oa-photo="nowhere" alt="An unknown name, a fixture.">',
                "s-16-4-correct.html": '<img data-oa-photo="rotunda-2005" class="ph">'}
    ph_ids = [k[:-5] for k in ph_specs]
    ph_man = {sid: {"chapter": "16", "rule": f"16.{sid.split('-')[2]}", "alt": f"A photograph fixture, {sid}, at true size.", "notes": "fixture"} for sid in ph_ids}
    ph16 = chapter("16", "photography", "Photography, illustration and video", [
        rule("16.1", {"correct": {"specimen": "s-16-1-correct", "caption": "A fixture."}, "failure": {"specimen": "s-16-1-failure", "caption": "A fixture."}}),
        rule("16.2", {"correct": {"specimen": "s-16-2-correct", "caption": "A fixture."}}),
        rule("16.3", {"correct": {"specimen": "s-16-3-correct", "caption": "A fixture."}}),
        rule("16.4", {"correct": {"specimen": "s-16-4-correct", "caption": "A fixture."}})], part="evidence")
    scenarios += [
        ("chat 10: each photograph carried once for the page and drawn by name (P4-5, contract C1); chapter 16 in its place",
         {"16-photography.json": ph16}, {"specimens": ph_specs, "manifest": ph_man},
         {"warn": ["s-16-2-correct: places the photograph 20261112_Photo-Rule-01-6-Rosa-Parks-Lying-In-Honor-Capitol-Rotunda-2005-1200-Wide.jpg by its path",
                   's-16-3-correct: a photograph request names "nowhere"', "s-16-4-correct: the request for rotunda-2005 has no alt",
                   "rotunda-2005 (20261112_Photo-Rule-01-6-Rosa-Parks-Lying-In-Honor-Capitol-Rotunda-2005-1200-Wide.jpg) sits in the page 2 times"],
          "absent": ["lake-isabella-2014 (", "s-16-1-correct:", "s-16-1-failure:"],
          "tests": [("one style block in the head carries the photographs", lambda pg: pg.count('<style id="oa-photos">') == 1
                     and pg.find('<style id="oa-photos">') < pg.find("</head>")),
                    ("the photograph two plates name sits in the page once", lambda pg: pg.count(lake[len(lake) // 2:len(lake) // 2 + 96]) == 1
                     and pg.count('img[data-oa-photo="lake-isabella-2014"]{content:url(data:image/jpeg;base64,') == 1),
                    ("each request keeps its <img>, its alt and its class, with no src", lambda pg: re.search(
                        r'<img data-oa-photo="lake-isabella-2014" alt="An official at a map, a fixture\." class="ph">', pg) is not None),
                    ("a tight crop takes a frame of its ratio, with the request's class, the photograph placed by percent", lambda pg: re.search(
                        r'<span class="oa-photo-crop ph" style="display:block;position:relative;overflow:hidden;aspect-ratio:600/400"><img data-oa-photo="lake-isabella-2014" '
                        r'data-oa-crop="24 0 600 400" alt="A tight crop, a fixture\." style="position:absolute;[^"]*width:200%;height:auto;left:-4%;top:0%"></span>', pg) is not None),
                    ("chapter 16 builds in place of its placeholder", lambda pg: re.search(r'<section class="chapter[^"]*" id="photography"', pg) is not None
                     and 'data-rule="16.1"' in pg)]}),
    ]
    # Chat 11 (contract C4): a specimen asks for an application by id and the build places the kit's frames; a page's own
    # headings and links inside those inert, hidden frames are allowed; a frame copied into a specimen's file, a plate older
    # than its inputs, an unknown view, a heading outside the frames and a page plate left as one image all warn; the
    # kit's style sits once in the head and weighs in the chapter that first draws a frame
    import hashlib
    tok_rel = "work/build/tokens/tokens.css"
    tok_hash = hashlib.sha256((ROOT / tok_rel).read_bytes()).hexdigest()

    def app_frame(app_id, key, w, h):
        return (f'<div class="oa-app-frame" data-oa-page-frame="{app_id} {key}" data-oa-app-type="web-page" data-w="{w}" data-h="{h}">'
                f'<svg class="oa-app-scale" viewBox="0 0 {w} {h}" role="img" aria-label="A fixture page at {w} px, on Newsprint.">'
                f'<foreignObject x="0" y="0" width="{w}" height="{h}"><div xmlns="http://www.w3.org/1999/xhtml" class="oa-app-art" inert '
                f'aria-hidden="true" data-oa-picture style="width:{w}px;height:{h}px"><div class="wa" id="{app_id.lower()}-{key}"><a href="#{app_id.lower()}-{key}-main">Skip</a>'
                f'<main id="{app_id.lower()}-{key}-main"><h1>A page title</h1><h2>A section</h2><p>Words of the page.</p></main></div></div>'
                f'</foreignObject></svg></div>')

    def app_plate(app_id, stale=False):
        return json.dumps({"id": app_id, "type": "web-page", "css": "web-page.css",
                           "symbols": {"oa-app-id-fixture-mark": '<symbol id="oa-app-id-fixture-mark" viewBox="0 0 4 4"><rect width="4" height="4"/></symbol>'},
                           "views": [{"key": k, "w": w, "h": h, "theme": "light", "alt": f"A fixture page at {w} px.", "html": app_frame(app_id, k, w, h)}
                                     for k, w, h in (("1440-light", 1440, 900), ("390-light", 390, 1200))],
                           "inputs": {tok_rel: "0" * 64 if stale else tok_hash}})
    app_specs = {"s-20-1-correct.html": '<p>The page at two widths.</p><div data-oa-app="A90" data-oa-app-views="390-light"></div>',
                 "s-20-1-failure.html": '<div data-oa-app="A90"></div>',
                 "s-20-2-correct.html": app_frame("A90", "390-light", 390, 1200),
                 "s-20-2-failure.html": '<h2>A loose heading</h2><div data-oa-app="A91"></div>',
                 "s-20-3-correct.html": '<div data-oa-app="A90" data-oa-app-views="768-light"></div>'}
    app_man = {sid[:-5]: {"chapter": "20", "rule": f"20.{sid.split('-')[2]}", "alt": f"A web page fixture, {sid[:-5]}, at two widths.",
                          "notes": "fixture", **({} if sid == "s-20-1-failure.html" else {"readable": True})} for sid in app_specs}
    web20 = chapter("20", "web", "Web", [
        rule("20.1", {"correct": {"specimen": "s-20-1-correct", "caption": "A fixture."}, "failure": {"specimen": "s-20-1-failure", "caption": "A fixture."}}),
        rule("20.2", {"correct": {"specimen": "s-20-2-correct", "caption": "A fixture."}, "failure": {"specimen": "s-20-2-failure", "caption": "A fixture."}}),
        rule("20.3", {"correct": {"specimen": "s-20-3-correct", "caption": "A fixture."}})], part="applications")
    scenarios += [
        ("chat 11: the application kit's page plates (contract C4): frames by id, their own headings allowed inside, the kit's style once",
         {"20-web.json": web20}, {"specimens": app_specs, "manifest": app_man,
                                  "plates": {"a90.json": app_plate("A90"), "a91.json": app_plate("A91", stale=True), "web-page.css": ".wa{display:block}"}},
         {"warn": ["s-20-1-failure: holds the application kit's page frames; set \"readable\": true",
                   "s-20-2-correct: carries the application kit's page frame markup",
                   "s-20-2-failure: 1 heading element(s) inside the specimen",
                   "s-20-2-failure: the kit's plate A91 is older than 1 of its inputs (work/build/tokens/tokens.css)",
                   "s-20-3-correct: A90 has no view 768-light"],
          "absent": ["s-20-1-correct:", "s-20-1-failure: 1 heading", "s-20-1-failure: 2 heading", "s-20-1-failure: an image stage holds a link",
                     "s-20-2-failure: 2 heading", "s-20-2-failure: 3 heading"],
          "note": ["application kit: its web-page style", "weighs in chapter 20, the first to draw it", "application kit: its identity masters, drawn once for the page,"],
          "tests": [("the kit's style for each type sits once in the head, with the frames' own", lambda pg: pg.count('<style data-oa-app-kit="web-page">') == 1
                     and pg.count('<style data-oa-app-kit="plate">') == 1 and pg.find('data-oa-app-kit="web-page"') < pg.find("</head>")),
                    ("a placeholder becomes the chosen frame in a row, at its true width's share", lambda pg: re.search(
                        r'<div class="oa-app-row" data-oa-app="A90"><div class="oa-app-frame" style="flex:390 1 0;max-width:390px" data-oa-page-frame="A90 390-light"', pg) is not None),
                    ("the frame's page stays inert and hidden, its ids prefixed by the specimen", lambda pg: re.search(
                        r'class="oa-app-art" inert aria-hidden="true" data-oa-picture[^>]*><div class="wa" id="s-20-1-correct--a90-390-light"><a href="#s-20-1-correct--a90-390-light-main"', pg) is not None),
                    ("the readable page plate is a group, the frame one image inside it", lambda pg: re.search(
                        r'data-specimen="s-20-1-correct"[^>]*role="group"', pg) is not None),
                    ("the identity masters the frames draw sit once in the page, hidden, at the top of the body", lambda pg:
                        pg.count('<symbol id="oa-app-id-fixture-mark"') == 1 and re.search(r'<body[^>]*><svg data-oa-app-kit="identity" aria-hidden="true"', pg) is not None)]}),
    ]
    # chat 13b (DR-331): C1 on a fixture page: two plates with the same style draw it once from a scope list, a text's quotation
    # marks are written as themselves, and the build notes the bytes; the same fixture without "c1" keeps both blocks
    c1_specs = {"s-c1-a.html": '<style>.k { color: var(--oa-color-text-primary) }</style><p class="k">One &quot;quoted&quot; line.</p>',
                "s-c1-b.html": '<style>.k { color: var(--oa-color-text-primary) }</style><p class="k">Another line.</p>'}
    c1_man = {"s-c1-a": {"chapter": "08", "rule": "08.1", "alt": "A fixture line in quotation marks.", "notes": "fixture"},
              "s-c1-b": {"chapter": "08", "rule": "08.1", "alt": "Another fixture line.", "notes": "fixture"}}
    c1_08 = chapter("08", "lockmark", "The lockmark", [rule("08.1", {"correct": {"specimen": "s-c1-a", "caption": "A fixture."},
                                                                       "failure": {"specimen": "s-c1-b", "caption": "A fixture."}})])
    scenarios += [
        ("chat 13b: C1 draws a repeated plate style once from a scope list and writes a text's quotation marks as themselves (DR-331)",
         {"08-lockmark.json": c1_08}, {"specimens": c1_specs, "manifest": c1_man, "c1": True},
         {"note": ["C1 (DR-331) took", "3a plate styles drawn once"],
          "tests": [("one block carries both plates' scope", lambda pg: pg.count('@scope ([data-specimen="s-c1-a"],[data-specimen="s-c1-b"])') == 1
                     and '@scope ([data-specimen="s-c1-b"])' not in pg),
                    ("the text's quotation marks are written as themselves", lambda pg: 'One "quoted" line.' in pg and "&quot;quoted" not in pg)]}),
        ("chat 13b: the same fixture without C1 keeps each plate's own style block",
         {"08-lockmark.json": c1_08}, {"specimens": c1_specs, "manifest": c1_man},
         {"absent": ["C1 (DR-331) took"],
          "tests": [("each plate keeps its own block", lambda pg: '@scope ([data-specimen="s-c1-a"])' in pg and '@scope ([data-specimen="s-c1-b"])' in pg),
                    ("the reference stays", lambda pg: "&quot;quoted&quot;" in pg)]}),
    ]
    # Apply 1 (December 10, 2026): the shell pass (FE6-07, FE10-15, FE10-21, FE13-03, FE13-09), the front pages (B15), the
    # guide's own search (B33), the loading aid's switch (FE6-05 under ruling R5) and the skip links (FE6-13, FE10-21)
    ed_now = json.loads(EDITION_JSON.read_text()) if EDITION_JSON.exists() else {}
    links = lambda n: "<p>" + " ".join(f'<a href="#top">Link {k}</a>' for k in range(n)) + "</p>"
    sk_specs = {"s-sk-long.html": links(21),
                "s-sk-fail.html": "<p>A fault, a fixture.</p>",
                "s-sk-fold.html": ("<details><summary>More</summary>" + links(30) + "</details>" + links(2)
                                   + '<label><input type="radio" name="one" checked>A</label><label><input type="radio" name="one">B</label>'
                                     '<label><input type="radio" name="one">C</label>'),
                "s-sk-off.html": links(25),
                "s-sk-ask.html": links(2),
                "s-sk-self.html": "<p>A plate that names itself, a fixture.</p>"}
    sk_man = {k[:-5]: {"chapter": "08", "rule": "08.1", "alt": f"A skip link fixture, {k[:-5]}, at true size.", "notes": "fixture", "interactive": True}
              for k in sk_specs}
    sk_man["s-sk-long"]["skip_to"] = "s-sk-fail"
    sk_man["s-sk-off"]["skip_link"] = False
    sk_man["s-sk-ask"]["skip_link"] = True
    sk_man["s-sk-ask"]["skip_to"] = "s-sk-none"
    sk_man["s-sk-self"]["skip_to"] = "s-sk-self"
    sk_man["s-sk-fold"]["skip_to"] = "s-sk-long"
    sk08 = chapter("08", "lockmark", "The lockmark", [
        rule("08.1", {"correct": {"specimen": "s-sk-long", "caption": "A fixture."}, "failure": {"specimen": "s-sk-fail", "caption": "A fixture."}}),
        rule("08.2", {"correct": {"specimen": "s-sk-fold", "caption": "A fixture."}, "failure": {"specimen": "s-sk-off", "caption": "A fixture."}}),
        rule("08.3", {"correct": {"specimen": "s-sk-ask", "caption": "A fixture."}, "failure": {"specimen": "s-sk-self", "caption": "A fixture."},
                      "tokens": ["oa.color.text.primary.onNewsprint", "oa.space.300"]})])
    head_of = lambda pg, sid: (re.search(r'<div class="plate-head">(.*?)</div><div class="plate-scroll"', figure_of(pg, sid), re.S) or re.search("()", "")).group(1)
    scenarios += [
        ("Apply 1: the menu's dialog after the masthead with its short script, the search twice with no data, the aid's switch, the front pages (FE6-07, B33, FE6-05, B15)",
         {"08-lockmark.json": lab08}, {"specimens": lab_specs, "manifest": lab_manifest},
         {"absent": ["commitment_row", "<use> reference"],
          "order": ["<script>" + AID_JS[:40], "</head>", "</header>\n<dialog class=\"menu\" id=\"menu\"", "<script>" + MENU_JS[:40], '<div class="frame">'],
          "tests": [("the long script is still the page's last", lambda pg: pg.rstrip().endswith("</script>\n</body>\n</html>") and pg.count("<dialog") == 1),
                    ("the short script opens with showModal, closes and returns focus", lambda pg: all(x in MENU_JS for x in ("showModal()", "m.close()", "b.focus()", "aria-expanded"))),
                    ("the search stands in the masthead and in the menu, each with its own ids, both hidden until the script builds the list", lambda pg:
                     pg.count('<search class="find') == 2 and '<search class="find find--bar" hidden><label class="find-label" for="find-d">Find a rule</label>' in pg
                     and '<search class="find find--menu" hidden><label class="find-label" for="find-m">Find a rule</label>' in pg),
                    ("each copy: a field of type search described by its hint, an empty status region, a named and empty list, Clear the search", lambda pg: all(
                        f'<input type="search" id="find-{k}" autocomplete="off" spellcheck="false" aria-describedby="find-{k}-hint">' in pg
                        and f'<p class="find-status" id="find-{k}-status" role="status"></p>' in pg
                        and f'<ul class="find-list" id="find-{k}-list" aria-label="Rules that match" hidden></ul>' in pg
                        and f'<p class="find-hint" id="find-{k}-hint">Type a word, a rule number or a token name.</p>' in pg for k in "dm")
                     and pg.count('aria-label="Clear the search" hidden>') == 2),
                    ("fix turn (check 2.3): the masthead's status region stands in a panel that carries no hidden, so it is in the tree from the start", lambda pg:
                     '<div class="find-panel oa-surface-white"><p class="find-status" id="find-d-status" role="status"></p>' in pg
                     and 'find-panel oa-surface-white" hidden' not in pg),
                    ("fix turn (check 7.6): a plate with no label takes its description's first clause whole, where that has three to eight words", lambda pg:
                     frame_words("The five steps that choose a token, for a caption on a Charcoal panel.") == "The five steps that choose a token"
                     and frame_words("Five steps to a token. Change a step to see the token it leads to.") == "Five steps to a token"
                     and frame_words("A line before and after Rule 02.19, then our four locked lines.") == "A line before and after Rule 02.19"
                     and frame_words("The 20 pages of Research brief 01 in a row, small.") == "The 20 pages of Research brief…"
                     and frame_words("Left, a phone and a desktop side by side.") == "Left, a phone and a desktop…"
                     and frame_words("") == ""),
                    ("the search holds no placeholder, no heading and no list of rules", lambda pg: all(
                        "placeholder" not in m and "<h" not in m and "<li" not in m for m in re.findall(r"<search.*?</search>", pg, re.S))),
                    ("the masthead's copy stands between the edition and the part links, the menu's first in the menu's scroller", lambda pg:
                     -1 < pg.find('class="edition"') < pg.find('<search class="find find--bar"') < pg.find('class="partnav"') and '<div class="menu-scroll">\n      <search class="find find--menu"' in pg),
                    ("the aid's switch is set from the head, never in the markup, and stays off for a test tool unless it asks", lambda pg:
                     '<html lang="en" data-oa-theme="light">' in pg and "navigator.webdriver||w.oaAid" in pg.split("</head>")[0]
                     and 'CSS.supports("overflow-anchor","auto")' in pg.split("</head>")[0]),
                    ("the cover carries the editor's sentence and the cropped ampersand, hidden from a screen reader", lambda pg:
                     f'<p class="cover-purpose">{html.escape(ed_now.get("cover_purpose", "?"), quote=False)}</p>' in pg.replace("&#x27;", "'")
                     and '<div class="cover-amp" aria-hidden="true"><svg aria-hidden="true" focusable="false"' in pg),
                    ("the colophon's Editorial commitment row stands straight above Approval, the line word for word", lambda pg:
                     '<div><dt>Editorial commitment</dt><dd>“Clarity is our duty. Action is our promise.” Our staff answer to this standard.</dd></div>\n      <div><dt>Approval</dt>' in pg)]}),
        ("Apply 1: Skip this specimen by the count of Tab stops, Skip to the failure case by the manifest, and a token chip's swatch and value as one unit (FE10-21, FE6-13, FE13-09)",
         {"08-lockmark.json": sk08}, {"specimens": sk_specs, "manifest": sk_man},
         {"warn": ["s-sk-self: skip_to names the plate itself", "s-sk-ask: skip_to names s-sk-none, a specimen the page does not place",
                   "s-sk-fold: skip_to names s-sk-long, a correct plate"],
          "absent": ["s-sk-long: skip_to", "takes \"Skip this specimen\""],
          "tests": [("a stage with 21 Tab stops takes the link, last in its head, landing on its caption", lambda pg:
                     head_of(pg, "s-sk-long").endswith('<a class="skip-spec" href="#cap-s-sk-long">Skip this specimen</a>')
                     and '<figcaption class="plate-cap" id="cap-s-sk-long" tabindex="-1">' in figure_of(pg, "s-sk-long")),
                    ("its link to the failure case stands straight after its label", lambda pg:
                     '</p><a class="plate-skip" href="#fig-s-sk-fail">Skip to the failure case</a>' in head_of(pg, "s-sk-long")),
                    ("30 links in a closed disclosure, three radios of one name and two links are four Tab stops: no link", lambda pg:
                     "skip-spec" not in figure_of(pg, "s-sk-fold") and tab_stops(sk_specs["s-sk-fold.html"]) == (4, 30)),
                    ("\"skip_link\": false keeps the link off a stage of 25 Tab stops", lambda pg: "skip-spec" not in figure_of(pg, "s-sk-off")),
                    ("\"skip_link\": true asks for it on a stage of two", lambda pg: 'href="#cap-s-sk-ask">Skip this specimen</a>' in figure_of(pg, "s-sk-ask")),
                    ("a caption no link lands on carries no id and no tabindex", lambda pg: '<figcaption class="plate-cap">' in figure_of(pg, "s-sk-off")),
                    ("the counter leaves out what a keyboard cannot reach", lambda pg: tab_stops(
                        '<a href="#x">a</a><a>no href</a><button disabled>b</button><input type="hidden"><input type="text"><div tabindex="0"></div><div tabindex="-1"></div>'
                        '<div hidden><a href="#y">h</a></div><div inert><button>i</button></div><select><option>o</option></select><summary>s</summary>') == (5, 0)),
                    ("a swatch and its value are one unit, the swatch inside the value's own span", lambda pg:
                     re.search(r'<span class="tok-v"><span class="tok-sw" style="background:var\(--oa-color-text-primary-on-newsprint\)" aria-hidden="true"></span>#[0-9A-F]{6}</span></li>', pg) is not None),
                    ("a value with no swatch keeps its own span", lambda pg: '</code><span class="tok-val">1.5rem</span></li>' in pg)]}),
    ]
    # Apply 3b, stage 3 (B26, Spec 17b, ruling R15): the space after r. One plate with every case the pass must take or leave, and
    # one with the two faults that stop a strict build.
    krt = KernTable()
    krs = lambda nxt, wide=False: f'<span class="{krt.r_class(nxt, wide)}">r</span>'
    kr_css = (".kh{font-family:var(--oa-type-title-font-family);letter-spacing:var(--oa-type-title-letter-spacing)}"
              ".kl{letter-spacing:var(--oa-type-label-letter-spacing)}"
              ".kq{font-family:var(--oa-type-section-font-family);letter-spacing:-0.025em}"
              ".k3{font:var(--oa-type-h3);letter-spacing:-0.03em}"
              ".hh{letter-spacing:var(--oa-type-h3-letter-spacing)}@media (min-width:48em){.hh{letter-spacing:var(--oa-type-section-letter-spacing)}}")
    kr_specs = {"s-10-kr.html": f"<style>{kr_css}</style>"
                                '<p class="kh" title="hours" data-x="rent">Tracker hours <span class="kl">Part</span> chart&larr;s ove<b>r</b>time '
                                'we&#8217;re ATrium inter\u00adnal <code>error</code> carry</p><p class="kq">Reports</p><p class="k3">hours</p>'
                                '<p class="hh">The bus rider</p><p class="kh">Thursday, November 5</p><div class="code-root"><p class="kh">hours</p></div>'
                                '<svg width="10" height="10" aria-hidden="true"><text class="kh">hours</text></svg>',
                "s-10-kr2.html": "<style>.kx{letter-spacing:var(--oa-type-section-letter-spacing)}@media (max-width:30em){.kx{letter-spacing:0}}"
                                 ".ky:nth-child(2){letter-spacing:var(--oa-type-title-letter-spacing)}</style><p class=\"kx\">hours</p><p class=\"ky\">hours</p>"}
    kr10, kr10m = plates("10", "symbols", "Topic and atlas symbols", ["s-10-kr", "s-10-kr2"])
    kr_shell = lambda pg: pg[pg.find('<style id="oa-guide-shell">'):pg.find("</style>", pg.find('<style id="oa-guide-shell">'))]
    kr_plate = lambda pg: pg[pg.find('data-specimen="s-10-kr"'):pg.find('data-specimen="s-10-kr2"')]
    KR_SPAN = r'k(?:r|w|c-[tsf]|wc-[tsf])\d+'
    scenarios += [
        ("Apply 3b (B26): the space after r, what the pass takes and what it leaves (Spec 17b, ruling R15)",
         {"10-symbols.json": kr10}, {"specimens": kr_specs, "manifest": kr10m},
         {"warn": ["[space after r] s-10-kr2: .kx changes a line's tracking under @media(max-width:30em)",
                   "[space after r] s-10-kr2: the selector .ky:nth-child(2) decides a line and the pass cannot read all of it"],
          "absent": ["kern-after-r.json"],
          "note": ["space after r: left as written, since a span would lose a kerning before it: s-10-kr: re",
                   "space after r: left as written, since a span would lose a kerning before it: s-10-kr: ATrium"],
          "tests": [("the r alone, the capital before it with the style's tracking and its kerning, and no attribute read", lambda pg:
                     f'<p class="kh" title="hours" data-x="rent"><span class="{krt.cap_class("T", "title", False)}">T</span>{krs("a")}acker hou{krs("s")}s ' in pg),
                    ("a child with its own tracking stays, a reference is not cut, a tag between r and its letter stays", lambda pg:
                     f'<span class="kl">Part</span> cha{krs("t")}t&larr;s ove<b>r</b>time ' in pg),
                    ("a reference before r and a kerning before the capital: both words stay; a soft hyphen after r stays; code stays; a doubled r is two spans", lambda pg:
                     f'we&#8217;re ATrium inter\u00adnal <code>error</code> ca{krs("r")}{krs("y")}y</p>' in pg),
                    ("a value written out beside the style's family is in; beside the H3 font it is out", lambda pg:
                     f'<p class="kq">Repo{krs("t")}ts</p><p class="k3">hours</p>' in pg),
                    ("a style that holds from 48em takes the kw class, whose rule stands inside the query alone", lambda pg:
                     f'<p class="hh">The bus {krs("i", True)}ider</p>' in pg and "@media (min-width:48em){.kw0{letter-spacing:0}}" in kr_shell(pg)
                     and kr_shell(pg).count(".kw0{") == 1),
                    ("a date, a code stage and SVG text take no span", lambda pg:
                     '<p class="kh">Thursday, November 5</p><div class="code-root"><p class="kh">hours</p></div>' in pg and '<text class="kh">hours</text>' in pg),
                    ("a line whose tracking changes another way, or that a selector the pass cannot read decides, stays as written", lambda pg:
                     '<p class="kx">hours</p><p class="ky">hours</p>' in pg),
                    ("the shell's style holds one rule for each class the page uses, letter-spacing alone, and none for a class it does not use", lambda pg:
                     set(re.findall(r"\.(" + KR_SPAN + r")\{", kr_shell(pg))) == set(re.findall(r'<span class="(' + KR_SPAN + ')">', pg))
                     and all(re.fullmatch(r"letter-spacing:[^;{}]+", d) for d in re.findall(r"\.(?:" + KR_SPAN + r")\{([^{}]*)\}", kr_shell(pg)))),
                    ("every span holds one letter and one attribute, its class; the plate holds seven r spans, one for each r before a letter it may take", lambda pg:
                     all(re.fullmatch(r'<span class="' + KR_SPAN + '">[^<]</span>', x) for x in re.findall(r'<span class="k(?:r|w|c-|wc-)[^>]*>.*?</span>', pg))
                     and len(re.findall(r'<span class="k[rw]\d+">r</span>', kr_plate(pg))) == 7)]}),
    ]
    results, ok_all = [], True
    with tempfile.TemporaryDirectory(prefix="oa-guide-build-") as tmp:
        roots = {k: Path(tmp) / f"families-{k}" for k in ("full", "faulty", "fits")}
        for k, root in roots.items():
            families(root, k)
        (Path(tmp) / "no-list.md").write_text("**The list, by ID** (a fixture that names too few):\n\nCL-001, CL-019.\n")
        for i, (name, files, extra, expect) in enumerate(scenarios):
            base = Path(tmp) / f"s{i}"
            (base / "chapters").mkdir(parents=True)
            (base / "specimens").mkdir()
            for fn, data in files.items():
                (base / "chapters" / fn).write_text(json.dumps(data))
            for fn, text in (extra.get("specimens") or {}).items():
                (base / "specimens" / fn).write_text(text)
            if extra.get("manifest"):
                (base / "specimens" / "manifest-test.json").write_text(json.dumps(extra["manifest"]))
            if extra.get("code"):
                (base / "code").mkdir()
                for fn, text in extra["code"].items():
                    (base / "code" / fn).write_text(text)
            # chat 11 (contract C4): the scenario's own application kit plates, or an empty folder
            (base / "plates").mkdir()
            for fn, text in (extra.get("plates") or {}).items():
                (base / "plates" / fn).write_text(text)
            R = Report()
            LEGACY_FILE = extra.get("legacy", kept_legacy)
            SPRITE_ROOT = roots[extra.get("sprites", "full")]
            CONSTRUCTION = Path(tmp) / "no-list.md" if extra.get("no_list") else kept_list
            out = base / "page.html"
            try:
                build(argparse.Namespace(chapters=str(base / "chapters"), specimens=str(base / "specimens"), out=str(out),
                                         code=str(base / "code"), demo=False, strict=False, quiet=True, app_plates=str(base / "plates"),
                                         c1=extra.get("c1", False)))
            finally:
                LEGACY_FILE, SPRITE_ROOT, CONSTRUCTION = kept_legacy, kept_root, kept_list
            warns = [f"[{w['where']}] {w['message']}" for w in R.warnings]
            page = out.read_text()
            checks = []
            for frag in expect.get("warn", []):
                checks.append((f"warns: {frag}", any(frag in w for w in warns)))
            for frag in expect.get("note", []):
                checks.append((f"notes: {frag}", any(frag in n for n in R.notes)))
            for frag in expect.get("absent", []):
                checks.append((f"no warning: {frag}", not any(frag in w for w in warns)))
            for frag in expect.get("html", []):
                # CSS as written, or as the weight pass writes it (comments and ignorable white space gone)
                checks.append((f"page holds: {frag}", frag in page or css_written(frag) in page))
            for desc, fn in expect.get("tests", []):
                checks.append((desc, bool(fn(page))))
            if expect.get("order"):
                pos = [page.find(x) for x in expect["order"]]
                checks.append(("page order: " + " < ".join(expect["order"]), all(p >= 0 for p in pos) and pos == sorted(pos)))
            ok = all(c for _, c in checks)
            ok_all &= ok
            results.append({"scenario": name, "pass": ok, "checks": [{"check": c, "pass": p} for c, p in checks]})
            print(f"{'pass' if ok else 'FAIL'}  {name}")
            for c, p in checks:
                if not p:
                    print(f"        missed: {c}")
            if not ok:
                for w in warns:
                    print(f"        warning {w}")
    # Gate 2 (November 11, 2026): the "Where to start" page and the fonts, on --demo builds in a folder of their own
    with tempfile.TemporaryDirectory(prefix="oa-guide-build-g2-") as tmp:
        base = Path(tmp)
        demo = json.loads(START_DEMO.read_text())

        def g2(name, front, expect_stop=None, tests=()):
            global R
            R = Report()
            fp = base / f"{len(results)}-front.json"
            fp.write_text(json.dumps(front))
            out = base / f"{len(results)}-page.html"
            stopped = None
            try:
                build(argparse.Namespace(chapters=str(base / "no-chapters"), specimens=str(base / "no-specimens"), out=str(out), code=None,
                                         demo=True, strict=False, quiet=True, front=str(fp)))
            except FrontStop as ex:
                stopped = str(ex)
            checks = []
            if expect_stop:
                checks.append((f"stops: {expect_stop}", bool(stopped) and expect_stop in stopped))
                checks.append(("writes no page", not out.exists()))
            else:
                checks.append(("builds without a stop", stopped is None))
                page = out.read_text() if out.exists() else ""
                for desc, fn in tests:
                    checks.append((desc, bool(fn(page))))
            ok = all(c for _, c in checks)
            results.append({"scenario": name, "pass": ok, "checks": [{"check": c, "pass": p} for c, p in checks]})
            print(f"{'pass' if ok else 'FAIL'}  {name}")
            for c, p in checks:
                if not p:
                    print(f"        missed: {c}" + (f" ({stopped})" if stopped else ""))
            return ok

        sec = lambda pg: (re.search(r'<section class="start".*?</section>', pg, re.S) or re.search("$^", "")) and re.search(r'<section class="start".*?</section>', pg, re.S).group(0)
        order = lambda pg, *xs: all(p >= 0 for p in [pg.find(x) for x in xs]) and [pg.find(x) for x in xs] == sorted(pg.find(x) for x in xs)
        later_bad = json.loads(json.dumps(demo))
        later_bad["routes"][1]["steps"][3]["href"] = "#color"
        ok_all &= g2("Gate 2: the front page between the contents and the first part, linked from the cover, the contents, the rail and the menu", demo, tests=[
            ("page order: contents, Where to start, the Foundations part", lambda pg: order(pg, 'id="contents"', 'id="start"', 'id="part-foundations"')),
            ("the cover links to it", lambda pg: '<a href="#start">Where to start</a>' in re.search(r'<section class="cover".*?</section>', pg, re.S).group(0)),
            ("the contents link to it", lambda pg: 'class="toc-start"><a href="#start">' in pg),
            ("the rail and the menu each link to it once", lambda pg: pg.count('<a href="#start" data-loc="start">') == 2),
            # Apply 1 (FE13-11): four routes, the writer's last
            ("four routes in the schema's order", lambda pg: order(sec(pg), 'id="start-newcomer"', 'id="start-designer"', 'id="start-builder"', 'id="start-writer"')),
            ("every step a link but the later one", lambda pg: sec(pg).count('class="xref step-go"') == 15 and sec(pg).count("data-later") == 1),
            ("the later step holds no link", lambda pg: "<a" not in re.search(r'<li class="route-step route-step--later".*?</li>', sec(pg), re.S).group(0)),
            # R1: a step's head holds its words with a no-break space ("Rule 01.1", "Chapter 05"), so neither part breaks
            ("each step says where it leads", lambda pg: '<span class="u">Rule\u00a001.1</span> <span aria-hidden="true">·</span>' in sec(pg)
             and '<span class="u">Chapter\u00a005</span>' in sec(pg) and '<span class="u">Part</span> <span aria-hidden="true">·</span> <span class="u">Foundations</span>' in sec(pg)
             and '<span class="u">Colophon</span>' in sec(pg) and "oa-dest" not in pg),
            ("a target's last two words are held together (R1)", lambda pg: '<span class="u">Layout and\u00a0spacing</span>' in sec(pg)),
            ("each step carries its way back", lambda pg: 'id="start-newcomer-2" data-return-label="step 2 of New to the demonstration"' in sec(pg)),
        ])
        ok_all &= g2("Gate 2: a later step with an href prints as text, and its href is not checked", later_bad, tests=[
            ("still fifteen links", lambda pg: sec(pg).count('class="xref step-go"') == 15)])
        bad = json.loads(json.dumps(demo))
        bad["routes"][2]["steps"][1]["href"] = "#no-such-anchor"
        ok_all &= g2("Gate 2: a step whose href matches no id stops the build", bad, expect_stop="route builder, step 2: #no-such-anchor")
        bad = json.loads(json.dumps(demo))
        bad["routes"][0]["steps"][0]["later"] = "no"
        del bad["routes"][1]["lede"]
        bad["routes"][2]["id"] = "reader"
        ok_all &= g2("Gate 2: a file that breaks the schema stops the build", bad, expect_stop="breaks the schema")
        if FONT_MANIFEST.exists():
            man = json.loads(FONT_MANIFEST.read_text())
            ok_all &= g2("Gate 2: the fonts embedded from the manifest, each file once, no font link, the three licenses in full", demo, tests=[
                ("one @font-face per manifest file, each a data URL", lambda pg: len(re.findall(r"@font-face ?\{[^}]*url\(data:font/woff2;base64,", pg)) == len(man["files"])),
                ("no link to Google Fonts", lambda pg: "fonts.googleapis.com/css2" not in pg.split("</head>")[0]),
                ("the build report counts the fonts as their own part", lambda pg: json.loads((base / f"{len(results)}-page-Build-Report.json").read_text())["weight"]["parts"].get("fonts", 0) > 0),
                ("three license disclosures, each with its copyright line", lambda pg: pg.count('<details class="lic"') == 3
                 and all(html.escape(f["copyright"]) in pg for f in man["families"].values())),
            ])
    # Apply 1 (FE6-25): a chapter that prints a token version other than tokens.json's stops the build
    print("Apply 1: the token version stop (FE6-25)")
    cur, honest, history = token_versions()
    if cur:
        core = cur.split("-", 1)[0]
        other = core + "-gate0.1"
        with tempfile.TemporaryDirectory(prefix="oa-guide-build-tv-") as tmp:
            tj = Path(tmp) / "tokens.json"
            tj.write_text(json.dumps({"$extensions": {"org.oathandaction": {"version": "7.1.0", "changeNotes": [{"version": "7.1.0"}, {"version": "7.1.0-rc2"}, {"version": "7.0.0"}]}},
                                      "a": {"$value": 1, "$extensions": {"org.oathandaction": {"deprecated": {"since": "7.0.0-rc1", "removedIn": "7.2.0"}}}}}))
            rel = token_versions(tj)

            def stop_of(text):
                """The stop a build raises over a chapter 26 whose first rule's text is this, or None."""
                global R
                R = Report()
                base = Path(tmp) / f"b{abs(hash(text))}"
                (base / "chapters").mkdir(parents=True)
                (base / "specimens").mkdir()
                (base / "chapters" / "26-tokens.json").write_text(json.dumps(chapter("26", "tokens", "Tokens", [rule("26.1", {"rule": text})])))
                out = base / "page.html"
                try:
                    build(argparse.Namespace(chapters=str(base / "chapters"), specimens=str(base / "specimens"), out=str(out), code=str(base / "code"),
                                             demo=False, strict=False, quiet=True, app_plates=str(base / "plates")))
                except TokenVersionStop as ex:
                    return str(ex), out.exists()
                return None, out.exists()
            stale = stop_of(f"The files in this draft carry <code>{other}</code>.")
            fresh = stop_of(f"The files in this draft carry <code>{cur}</code>. Before {core}, every change raises the number after the hyphen.")
            checks = [
                ("tokens.json's version is read, with the versions its deprecations name", bool(cur) and rel == ("7.1.0", {"7.0.0-rc1", "7.2.0"}, {"7.1.0", "7.1.0-rc2", "7.0.0"})),
                ("a chapter that prints another draft's number stops the build, and no page is written",
                 stale[0] is not None and f"tokens.json carries version {cur}" in stale[0] and f"prints {other}" in stale[0] and "rule 26.1" in stale[0] and not stale[1]),
                ("a chapter that prints today's version builds", fresh == (None, True)),
                ("the same number written with U+2011 is caught", stale_token_versions([("x", "version 6.0.0\u2011gate3.2.")], "6.0.0-gate3.3", set(), set()) == [("x", "6.0.0-gate3.2")]),
                ("the release a deprecated token names is honest and passes", stale_token_versions([("x", "Since 6.0.0-gate2.8, the old name is deprecated.")], "6.0.0-gate3.3", {"6.0.0-gate2.8"}, {"6.0.0-gate2.8"}) == []),
                ("an older version tokens.json's notes name, printed as if current, is caught", stale_token_versions([("x", "The change note for 7.1.0-rc2.")], *rel) == [("x", "7.1.0-rc2")]),
                ("once the release ships, a draft's number left in a caption is caught", stale_token_versions([("x", "Every token in tokens.json, version 6.0.0-gate3.3.")], "6.0.0", set(), set()) == [("x", "6.0.0-gate3.3")]),
                ("a data-token-version attribute is held to the version whatever its form", stale_token_versions([("x", '<div data-token-version="6.0.0">')], "6.0.1", set(), set()) == [("x", "6.0.0")]
                 and stale_token_versions([("x", '<div data-token-version="6.0.1">')], "6.0.1", set(), set()) == []),
                ("a plain release number in running words is not read, nor is another tool's version", stale_token_versions(
                    [("x", "Before 6.0.0, and a made-up 6.1.0. axe-core 4.10.2-beta, Semantic Versioning 2.0.0.")], "6.0.0-gate3.3", set(), {"6.0.0-gate3.2"}) == []),
                ("each place is named once", stale_token_versions([("x", "6.0.0-gate3.2 and again 6.0.0-gate3.2"), ("y", "6.0.0-gate3.2")], "6.0.0-gate3.3", set(), set())
                 == [("x", "6.0.0-gate3.2"), ("y", "6.0.0-gate3.2")]),
            ]
        ok = all(c for _, c in checks)
        ok_all &= ok
        results.append({"scenario": "Apply 1: the token version stop (FE6-25)", "pass": ok, "checks": [{"check": c, "pass": p_} for c, p_ in checks]})
        print(f"{'pass' if ok else 'FAIL'}  Apply 1: a chapter that prints another token version stops the build")
        for c, p_ in checks:
            if not p_:
                print(f"        missed: {c}")
    # DR-271 (November 13, 2026; it replaces board 1's hard stop, DR-238): chapter 14 over its 2,803,941 bytes is reported and
    # its page written, with --strict and without; a page over 16 MB, the one fixed limit, writes no page and exits 3 in every mode.
    # Call 14 (the fix pass after rounds 4 and 5): the brace guard, the page-select guard and the kit share file, case by case
    print("call 14: the brace guard, the page-select guard and the kit share file")
    with tempfile.TemporaryDirectory(prefix="oa-guide-build-c14-") as tmp:
        ks = Path(tmp) / "plate-share.json"
        pp1, pp2 = {"per_plate": None, "plates_to_come": 0}, {"per_plate": 14500, "plates_to_come": 2}
        w1 = write_kit_share(ks, pp1, "2026-11-16T10:00:00")
        first = ks.read_text()
        w2 = write_kit_share(ks, pp1, "2026-11-16T11:00:00")
        second = ks.read_text()
        w3 = write_kit_share(ks, pp2, "2026-11-16T12:00:00")
        checks = [("a missing file is written", w1 and '"built": "2026-11-16T10:00:00"' in first),
                  ("a build that changes only the time leaves the file as it was", not w2 and second == first),
                  ("a change of share is written with its build's time", w3 and json.loads(ks.read_text()) == {
                      "per_plate": 14500, "plates_to_come": 2, "built": "2026-11-16T12:00:00", "about": json.loads(first)["about"]}),
                  ("braces that balance pass", brace_fault(".a { color: red } @media (min-width: 1px) { .b { color: red } }") is None),
                  ("a stray closing brace is found", (brace_fault(".a { color: red } } .b { color: red }") or "").startswith("a closing brace with no block open")),
                  ("a block left open is found", brace_fault(".a { color: red } @media x { .b { color: red }") == "1 block left open at the end"),
                  ("braces in comments, strings and url() are not counted", brace_fault('/* } */ .a::before { content: "}{" } .b { background: url(x{y}.png) }') is None),
                  ("a comment that never closes is found", brace_fault(".a { color: red } /* } ") == "a comment that never closes"),
                  ("a plate script that selects through the document is found", page_selects(
                      '<script>document.getElementById("x"); document.querySelector(".y")</script>') == ["getElementById", "querySelector"]),
                  ("a script that finds its plate first, a data island and a comment pass", page_selects(
                      '<script>var S = document.currentScript.closest("[data-specimen]"); S.querySelector(".y");\n// document.querySelectorAll(".x")\n</script>'
                      '<script type="application/json">{"a": "document.querySelector(1)"}</script><script type="text/plain">document.querySelector(".x")</script>') == [])]
        ok = all(c for _, c in checks)
        ok_all &= ok
        results.append({"scenario": "call 14: the brace guard, the page-select guard and the kit share file", "pass": ok,
                        "checks": [{"check": c, "pass": p} for c, p in checks]})
        print(f"{'pass' if ok else 'FAIL'}  call 14's helpers")
        for c, p in checks:
            if not p:
                print(f"        missed: {c}")
    print("DR-271: chapter 14's stop reported, the page's 16 MB limit stopping, in a real build")
    with tempfile.TemporaryDirectory(prefix="oa-guide-build-ch14-") as tmp:
        for name, size, strict, want_stop in (
                ("chapter 14 over its 2,803,941 byte stop: reported, the page written, without --strict", 2_900_000, False, "note"),
                ("chapter 14 over its 2,803,941 byte stop: reported, the page written, with --strict", 2_900_000, True, "note"),
                ("a page over 16 MB: no page, exit 3, without --strict", 16_100_000, False, True),
                ("a page over 16 MB: no page, exit 3, with --strict", 16_100_000, True, True),
                ("chapter 14 over the old 1.75 MB stop and under the new one: the page is written", 2_000_000, False, False)):
            base = Path(tmp) / f"c{len(results)}"
            (base / "chapters").mkdir(parents=True)
            (base / "specimens").mkdir()
            ch14 = chapter("14", "data-visualization", "Data visualization", [rule("14.1", {"correct": {"specimen": "s-14-big", "caption": "A fixture."}})])
            (base / "chapters" / "14-data-visualization.json").write_text(json.dumps(ch14))
            (base / "specimens" / "s-14-big.html").write_text("<p>" + "words " * (size // 6) + "</p>")
            (base / "specimens" / "manifest-test.json").write_text(json.dumps({"s-14-big": {"chapter": "14", "rule": "14.1", "alt": "A fixture of a given weight.", "notes": "fixture"}}))
            R = Report()
            out = base / "page.html"
            code = build(argparse.Namespace(chapters=str(base / "chapters"), specimens=str(base / "specimens"), out=str(out),
                                            code=str(base / "code"), demo=False, strict=strict, quiet=True))
            rep = json.loads(out.with_name(out.stem + "-Build-Report.json").read_text())
            c14 = rep["weight"]["projection"]["chapter_14_with_kit"]
            checks = [(f"chapter 14 weighs {c14:,} bytes, on the intended side of 2,803,941", (c14 > 2_803_941) == bool(want_stop))]
            if want_stop is True:
                checks += [("exits 3", code == 3), ("writes no page", not out.exists()),
                           ("the warning names the page's limit", any("over the one fixed limit of 16,000,000" in w["message"] for w in R.warnings))]
            elif want_stop == "note":
                checks += [("writes the page", out.exists()), ("never stops (no exit 3)", code != 3),
                           ("a note names the stop's figure", any("over its stop of 2,803,941 bytes" in n for n in R.notes)),
                           ("no warning names it", not any("2,803,941" in w["message"] for w in R.warnings))]
            else:
                checks += [("writes the page", out.exists()), ("no stop", code != 3 and not any("2,803,941" in w["message"] for w in R.warnings))]
            ok = all(c for _, c in checks)
            ok_all &= ok
            results.append({"scenario": name, "pass": ok, "checks": [{"check": c, "pass": p} for c, p in checks]})
            print(f"{'pass' if ok else 'FAIL'}  {name}")
            for c, p in checks:
                if not p:
                    print(f"        missed: {c}")
    # Phase 3 (round 0): the weight gates and the chart hook, each planted fault caught
    print("Phase 3: the weight gates and the chart hook (guide_charts.self_test)")
    if guide_charts.self_test():
        ok_all = False
    n = sum(len(r["checks"]) for r in results)
    print(f"{'PASS' if ok_all else 'FAIL'} guide_build.py self-test: {sum(r['pass'] for r in results)} of {len(results)} scenarios, "
          f"{sum(c['pass'] for r in results for c in r['checks'])} of {n} expectations")
    return 0 if ok_all else 1


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--out", help="output HTML path (default: the Stage A board page)")
    ap.add_argument("--chapters", help="folder of chapter JSON (default work/build/guide/chapters)")
    ap.add_argument("--specimens", help="folder of specimens and manifests (default work/build/guide/specimens)")
    ap.add_argument("--code", help="folder of code sets (default work/build/guide/code; --demo adds the shell's fixture set)")
    ap.add_argument("--front", help="the \"Where to start\" file (default work/build/guide/front/where-to-start.json on a run over the guide's "
                                    "own chapters; a --demo build over fixture chapters takes the shell's demo file)")
    ap.add_argument("--demo", action="store_true", help="fill placeholder chapters with the shell's sample rules")
    ap.add_argument("--strict", action="store_true", help="exit 1 when there is any warning")
    ap.add_argument("--quiet", action="store_true")
    ap.add_argument("--sprite-root", help="folder that holds the sprite families' folders (default work/build/assets)")
    ap.add_argument("--sprite-sheet", metavar="JSON", help="write every symbol of every family, with its file, for sprite_check.js, and stop")
    ap.add_argument("--self-test", action="store_true", help="prove the build's checks on fixtures in a temporary folder")
    ap.add_argument("--pilot", help="Phase 3: a folder whose chapters/ and specimens/ join the page (the drawing-method pilot)")
    ap.add_argument("--no-weight-pass", action="store_true", help="Phase 3: build without the weight pass, to compare (it changes no pixel)")
    ap.add_argument("--no-c1", action="store_true", help="chat 13b (DR-331): build without C1's four steps (3a, 3b, 3c, 3d), the proof's "
                                                         "other page (they change no pixel)")
    ap.add_argument("--chart-method", choices=guide_charts.METHODS, help=f"Phase 3: how charts are drawn (default {guide_charts.DEFAULT_METHOD})")
    ap.add_argument("--no-kr", action="store_true", help="Apply 3b (B26): build without the spans after r, the proof's other page")
    ap.add_argument("--app-plates", help="chat 11: the folder of the application kit's plates (default work/build/app-kit/plates)")
    args = ap.parse_args()
    if args.sprite_root:
        global SPRITE_ROOT
        SPRITE_ROOT = Path(args.sprite_root).resolve()
    if args.sprite_sheet:
        sys.exit(sprite_sheet(args.sprite_sheet))
    if args.self_test:
        sys.exit(self_test())
    try:
        sys.exit(build(args))
    except BuildStop as ex:   # Gate 2 brief, and Apply 1's token version check (FE6-25): the build stops, and writes no page
        print(f"STOPPED: {ex}", file=sys.stderr)
        sys.exit(2)


if __name__ == "__main__":
    main()
