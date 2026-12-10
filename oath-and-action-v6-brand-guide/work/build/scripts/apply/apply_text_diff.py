"""The words a reader sees or hears, in two builds of the guide page, compared unit by unit (Apply 1, December 10, 2026).

Usage, from anywhere:
  python3 -I work/build/scripts/apply/apply_text_diff.py OLD.html NEW.html --json OUT.json [--quiet]
  python3 -I work/build/scripts/apply/apply_text_diff.py --self-test

What it reads. Each page is cut into units by id: the shell's parts (the page's head, the masthead, the rail, the menu, the
cover, the contents, Where to start and each of its routes, each part opener, the appendix and its groups, the colophon),
each chapter, each rule, rule group and closer, and each figure (a plate, "fig-...", or a code plate, "code-..."). A word
belongs to the innermost unit that holds it, so a rule's words leave out its plates', and a chapter's leave out its rules'.

For each unit it reads four kinds of words:
  text    every text node a reader can meet, in page order: visible text, text a script may show later (hidden parts,
          closed panels), option and text area text, and an SVG's title and desc
  alt     every alt attribute
  label   every aria-label, aria-description, aria-roledescription and aria-valuetext
  title   every title attribute, and a field's placeholder
and two things beside them: the strings of each JSON data island in the unit (data), since a script may print them, and
one hash for the unit's other inline scripts (scripts), so a change of code shows as a change of code and never as words.
Styles are not read: a word a style sheet prints with "content" is outside this tool, and so is any word a script makes
when the page runs. Both limits are printed in the result.

What it writes. OUT.json holds, for each unit whose words differ, the words that left and the words that arrived, kind by
kind, each run with the three words before it; the ids only one page holds; the units that stand in another order (a plate
moved with its words unchanged is listed there and nowhere else); "patterns", each change met in more than one unit with
its count and its units (a shell change, such as a check mark that left every correct label, is one line there); and
the counts. The summary goes to the screen: the patterns first, then each change met in one unit alone. White
space, a no-break space included, counts as one space, so a change of spacing alone is no change of words; "nbsp_only"
lists the units where only the kind of space moved.

It reads the two files and writes OUT.json. It changes nothing else. No regular expression runs over a whole page (V43).
"""
import argparse
import difflib
import hashlib
import html.parser
import json
import sys
from pathlib import Path

VOID = {"area", "base", "br", "col", "embed", "hr", "img", "input", "link", "meta", "param", "source", "track", "wbr"}
SVG_VOID = {"path", "rect", "circle", "line", "polyline", "polygon", "ellipse", "use", "stop", "image"}
# An inline element joins the text on its two sides ("<span class="nw">CL-001</span>," is one word); every other element's
# edge is a space, so a heading's last word never runs into the paragraph under it
INLINE = {"a", "span", "em", "strong", "b", "i", "u", "s", "code", "abbr", "q", "cite", "sup", "sub", "small", "mark", "wbr", "tspan",
          "kbd", "var", "time", "bdi", "bdo", "font", "ins", "del", "dfn", "samp", "textpath"}
LABEL_ATTRS = ("aria-label", "aria-description", "aria-roledescription", "aria-valuetext")
TITLE_ATTRS = ("title", "placeholder")
KINDS = ("text", "alt", "label", "title", "data")
SECTION_KIND = {"chapter": "chapter", "part": "part", "contents": "front", "start": "front", "cover": "front", "appendix": "appendix",
                "colophon": "front"}
BLOCK_KIND = {"rule": "rule", "closer": "closer", "rule-group": "group", "proof-group": "group", "route": "route"}
WS = "".join(chr(c) for c in (9, 10, 11, 12, 13, 32, 0x85, 0xA0, 0x1680, 0x2000, 0x2001, 0x2002, 0x2003, 0x2004, 0x2005, 0x2006, 0x2007,
                              0x2008, 0x2009, 0x200A, 0x2028, 0x2029, 0x202F, 0x205F, 0x3000))
WS_TABLE = {ord(c): " " for c in WS}


def words(s):
    """A string as its words: every kind of white space is one space."""
    return str(s).translate(WS_TABLE).split()


def json_leaves(node, out):
    if isinstance(node, str):
        if any(ch.isalpha() for ch in node):
            out.append(node)
    elif isinstance(node, list):
        for x in node:
            json_leaves(x, out)
    elif isinstance(node, dict):
        for v in node.values():
            json_leaves(v, out)


class Unit:
    __slots__ = ("id", "kind", "chapter", "parent", "order", "text", "alt", "label", "title", "data", "scripts", "raw_text")

    def __init__(self, uid, kind, chapter, parent, order):
        self.id, self.kind, self.chapter, self.parent, self.order = uid, kind, chapter, parent, order
        self.text, self.alt, self.label, self.title, self.data = [], [], [], [], []
        self.scripts = hashlib.sha256()
        self.raw_text = []


class Reader(html.parser.HTMLParser):
    """One pass over a page. The stack holds (tag, unit id or None); a unit closes with the tag that opened it."""

    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.units, self.order = {}, []
        self.stack = []            # (tag, unit id or None)
        self.cur = [self._open("page", "shell", None)]
        self.raw = None            # ("script", type) or ("style", None) while inside one
        self.buf = []
        self.twice = []

    def _open(self, uid, kind, chapter):
        if uid in self.units:
            self.twice.append(uid)
            return self.units[uid]
        parent = self.cur[-1].id if getattr(self, "cur", None) else None
        u = Unit(uid, kind, chapter, parent, len(self.order))
        self.units[uid] = u
        self.order.append(uid)
        return u

    def _unit_for(self, tag, a):
        cls = (a.get("class") or "").split()
        uid = a.get("id")
        here = self.cur[-1]
        if tag in ("section", "footer") and cls and cls[0] in SECTION_KIND and uid:
            return self._open(uid, SECTION_KIND[cls[0]], uid if cls[0] == "chapter" else None)
        if tag == "div" and cls and cls[0] in BLOCK_KIND and uid:
            return self._open(uid, BLOCK_KIND[cls[0]], here.chapter)
        if tag == "figure" and "plate" in cls and uid:
            return self._open(uid, "figure", here.chapter)
        if tag == "header" and "masthead" in cls:
            return self._open("masthead", "shell", None)
        if tag == "nav" and "rail" in cls:
            return self._open("rail", "shell", None)
        if tag == "dialog" and uid == "menu":
            return self._open("menu", "shell", None)
        if tag == "head":
            return self._open("head", "shell", None)
        return None

    def _attrs(self, tag, a):
        u = self.cur[-1]
        if a.get("alt"):
            u.alt.append(a["alt"])
        for k in LABEL_ATTRS:
            if a.get(k):
                u.label.append(a[k])
        for k in TITLE_ATTRS:
            if a.get(k):
                u.title.append(a[k])
        if tag == "input" and (a.get("type") or "").lower() in ("button", "submit", "reset") and a.get("value"):
            u.raw_text.append(" " + a["value"] + " ")
        if tag == "meta" and (a.get("name") or "") in ("description", "claude:search") and a.get("content"):
            u.raw_text.append(" " + a["content"] + " ")

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if tag in ("script", "style", "template"):
            self.raw, self.buf = (tag, (a.get("type") or "").lower()), []
            self.stack.append((tag, None))
            return
        unit = self._unit_for(tag, a)
        if tag not in INLINE:
            self.cur[-1].raw_text.append(" ")
        if unit is not None:
            self.cur.append(unit)
        self._attrs(tag, a)
        if tag in VOID or tag in SVG_VOID:
            if unit is not None:
                self.cur.pop()
            return
        self.stack.append((tag, unit.id if unit is not None else None))

    def handle_startendtag(self, tag, attrs):
        a = dict(attrs)
        if tag not in INLINE:
            self.cur[-1].raw_text.append(" ")
        self._attrs(tag, a)

    def handle_endtag(self, tag):
        if self.raw and tag == self.raw[0]:
            body = "".join(self.buf)
            u = self.cur[-1]
            if self.raw[0] == "script":
                if "json" in self.raw[1]:
                    try:
                        json_leaves(json.loads(body), u.data)
                    except Exception:
                        u.scripts.update(body.encode())
                elif body.strip():
                    u.scripts.update(body.encode())
            self.raw, self.buf = None, []
        if tag not in INLINE:
            self.cur[-1].raw_text.append(" ")
        for i in range(len(self.stack) - 1, -1, -1):
            if self.stack[i][0] == tag:
                for _, uid in reversed(self.stack[i:]):
                    if uid is not None and len(self.cur) > 1 and self.cur[-1].id == uid:
                        self.cur.pop()
                del self.stack[i:]
                break

    def handle_data(self, data):
        if self.raw:
            self.buf.append(data)
            return
        if data:
            self.cur[-1].raw_text.append(data)


def read_page(path):
    r = Reader()
    r.feed(Path(path).read_text(encoding="utf-8"))
    r.close()
    for u in r.units.values():
        joined = "".join(u.raw_text)
        u.text = [joined] if joined.strip() else []
        u.raw_text = []
    return r


def runs(old, new, context=3):
    """The words that left and arrived between two word lists, run by run, each with the words before it."""
    out = []
    if len(old) * len(new) > 4_000_000_00:
        return [{"before": "", "left": " ".join(old[:60]) + " ...", "arrived": " ".join(new[:60]) + " ...", "note": "too long to align; first 60 words of each"}]
    sm = difflib.SequenceMatcher(None, old, new, autojunk=False)
    for op, i1, i2, j1, j2 in sm.get_opcodes():
        if op == "equal":
            continue
        out.append({"before": " ".join(old[max(0, i1 - context):i1]), "left": " ".join(old[i1:i2]), "arrived": " ".join(new[j1:j2])})
    return out


def unit_words(u, kind):
    if kind == "text":
        return words(" ".join(u.text))
    return [" ".join(words(x)) for x in getattr(u, kind)]


def list_runs(old, new):
    """For attribute lists and data strings: each string is one item; a changed item prints its own word runs."""
    out = []
    sm = difflib.SequenceMatcher(None, old, new, autojunk=False)
    for op, i1, i2, j1, j2 in sm.get_opcodes():
        if op == "equal":
            continue
        a, b = old[i1:i2], new[j1:j2]
        if op == "replace" and len(a) == len(b):
            for x, y in zip(a, b):
                out.append({"was": x, "is": y, "runs": runs(x.split(), y.split())})
        else:
            for x in a:
                out.append({"was": x, "is": None})
            for y in b:
                out.append({"was": None, "is": y})
    return out


def moved_ids(old_order, new_order):
    """Ids both pages hold that stand in another order: those outside the longest run of ids the two orders share."""
    both = set(old_order) & set(new_order)
    a, b = [x for x in old_order if x in both], [x for x in new_order if x in both]
    if a == b:
        return []
    sm = difflib.SequenceMatcher(None, a, b, autojunk=False)
    kept = set()
    for blk in sm.get_matching_blocks():
        kept.update(a[blk.a:blk.a + blk.size])
    return [x for x in b if x not in kept]


PLAIN_WS = {ord(c): " " for c in "\t\n\x0b\x0c\r "}


def spaced(u):
    """A unit's text with plain white space as one space and every other kind of space (a no-break space, a thin space)
    kept as it is, so two units with the same words can still differ here."""
    return " ".join(" ".join(u.text).translate(PLAIN_WS).split(" ")).replace("  ", " ")


def nbsp_differs(a, b):
    """True when two units hold the same words and differ only in the kind of white space between them."""
    return [x for x in spaced(a).split(" ") if x] != [x for x in spaced(b).split(" ") if x]


def compare(old_path, new_path):
    A, B = read_page(old_path), read_page(new_path)
    res = {"old": str(old_path), "new": str(new_path),
           "reads": "text nodes, alt, aria-label (with aria-description, aria-roledescription, aria-valuetext), title (with placeholder), "
                    "the strings of JSON data islands, and a hash of each unit's other inline scripts",
           "does_not_read": ["a word a style sheet prints with content", "a word a script makes when the page runs",
                             "a change of white space alone, which is listed under nbsp_only"],
           "units": {"old": len(A.units), "new": len(B.units)},
           "ids_twice": {"old": sorted(set(A.twice)), "new": sorted(set(B.twice))},
           "removed_ids": [x for x in A.order if x not in B.units], "added_ids": [x for x in B.order if x not in A.units],
           "moved_ids": moved_ids(A.order, B.order), "changed": [], "scripts_changed": [], "nbsp_only": []}
    for uid in B.order:
        if uid not in A.units:
            continue
        a, b = A.units[uid], B.units[uid]
        kinds = {}
        for k in KINDS:
            wa, wb = unit_words(a, k), unit_words(b, k)
            if wa != wb:
                kinds[k] = runs(wa, wb) if k == "text" else list_runs(wa, wb)
        if kinds:
            res["changed"].append({"id": uid, "kind": b.kind, "chapter": b.chapter, "in": b.parent, "kinds": kinds})
        if "text" not in kinds and nbsp_differs(a, b):
            res["nbsp_only"].append(uid)
        if a.scripts.hexdigest() != b.scripts.hexdigest():
            res["scripts_changed"].append(uid)
    for label, R_, ids in (("added", B, res["added_ids"]), ("removed", A, res["removed_ids"])):
        res[label] = [{"id": x, "kind": R_.units[x].kind, "chapter": R_.units[x].chapter, "in": R_.units[x].parent,
                       "text": " ".join(unit_words(R_.units[x], "text"))[:600],
                       "alt": unit_words(R_.units[x], "alt")[:6], "label": unit_words(R_.units[x], "label")[:6]} for x in ids]
    n_runs = sum(len(v) for c in res["changed"] for v in c["kinds"].values())
    res["counts"] = {"units_compared": len(set(A.units) & set(B.units)), "units_changed": len(res["changed"]), "runs": n_runs,
                     "added": len(res["added_ids"]), "removed": len(res["removed_ids"]), "moved": len(res["moved_ids"]),
                     "scripts_changed": len(res["scripts_changed"]), "nbsp_only": len(res["nbsp_only"])}
    by_ch = {}
    for c in res["changed"]:
        by_ch.setdefault(c["chapter"] or "(shell and front)", []).append(c["id"])
    res["changed_by_chapter"] = by_ch
    # one change met in many units (a shell change: the check mark that left 437 labels) is one pattern with its units
    pat = {}
    for c in res["changed"]:
        for k, rs in c["kinds"].items():
            for r in rs:
                key = (k, r.get("left", r.get("was")) or "", r.get("arrived", r.get("is")) or "")
                pat.setdefault(key, []).append(c["id"])
    res["patterns"] = [{"kind": k, "left": a, "arrived": b, "count": len(ids), "units": ids}
                       for (k, a, b), ids in sorted(pat.items(), key=lambda kv: (-len(kv[1]), kv[0])) if len(ids) > 1]
    res["counts"]["patterns"] = len(res["patterns"])
    res["counts"]["runs_in_patterns"] = sum(x["count"] for x in res["patterns"])
    return res


def show(res, limit=400):
    c = res["counts"]
    print(f"{c['units_compared']:,} units compared: {c['units_changed']} with words that moved ({c['runs']} runs), {c['added']} ids added, "
          f"{c['removed']} removed, {c['moved']} in another order, {c['scripts_changed']} with a changed script, {c['nbsp_only']} with a change of space alone")
    for ch, ids in sorted(res["changed_by_chapter"].items()):
        print(f"  {ch}: {len(ids)} unit(s): {', '.join(ids[:12])}{' ...' if len(ids) > 12 else ''}")
    repeated = set()
    if res.get("patterns"):
        print(f"  {len(res['patterns'])} change(s) that repeat across units ({c['runs_in_patterns']} runs):")
    for x in res.get("patterns", []):
        repeated.add((x["kind"], x["left"], x["arrived"]))
        print(f"    {x['count']} units [{x['kind']}] left: {x['left'][:120]!r} | arrived: {x['arrived'][:120]!r} | first {', '.join(x['units'][:3])}")
    if limit:
        print("  each change met in one unit alone:")
    shown = 0
    for u in res["changed"]:
        for k, rs in u["kinds"].items():
            for r in rs:
                if (k, r.get("left", r.get("was")) or "", r.get("arrived", r.get("is")) or "") in repeated:
                    continue
                if shown >= limit:
                    print(f"  ... more in the JSON file")
                    return
                shown += 1
                if "left" in r:
                    print(f"  {u['id']} [{k}] ...{r['before'][-40:]} | left: {r['left'][:160]!r} | arrived: {r['arrived'][:160]!r}")
                else:
                    print(f"  {u['id']} [{k}] was: {(r['was'] or '')[:160]!r} | is: {(r['is'] or '')[:160]!r}")
    for key in ("added_ids", "removed_ids", "moved_ids", "scripts_changed"):
        if res[key]:
            print(f"  {key.replace('_', ' ')}: {', '.join(res[key][:40])}{' ...' if len(res[key]) > 40 else ''}")


def self_test():
    """Two small pages with planted changes, and what the tool must say about each."""
    import tempfile
    page = lambda body: ("<!doctype html><html><head><title>T</title><meta name=\"description\" content=\"A page.\"><style>.x{content:\"no\"}</style></head><body>"
                         "<header class=\"masthead\"><a href=\"#top\">Home</a></header><nav class=\"rail\"><a href=\"#one\">One</a></nav>"
                         f"<main>{body}</main><footer class=\"colophon\" id=\"colophon\"><p>Built <span class=\"nw\">CL-001</span>, today.</p></footer><script>var a = 1;</script></body></html>")
    fig = lambda fid, alt, cap: (f'<figure class="plate plate--correct" id="fig-{fid}"><div class="plate-stage" role="img" aria-label="{alt}">'
                                 f'<p>Inside {fid}</p></div><figcaption class="plate-cap">{cap}</figcaption></figure>')
    rule = lambda rid, words_, figs="": f'<div class="rule" id="rule-{rid}"><h3>Rule {rid.replace("-", ".")} {words_}</h3><p>Body of {rid}.</p>{figs}</div>'
    old = page('<section class="chapter" id="one"><h2>01 One</h2><p>An intro of five words.</p>'
               + rule("01-1", "Keep red off every party.", fig("a", "A red card.", "A caption.") + fig("b", "A blue card.", "B caption."))
               + rule("01-2", "Say it plainly.") + '<script type="application/json">{"t": "Homes per person"}</script>'
               + '<script>var n = 1;</script></section>'
               + '<section class="chapter" id="two"><h2>02 Two</h2>' + rule("02-1", "Write short.", fig("c", "A line.", "C caption.")) + "</section>")
    new = page('<section class="chapter" id="one"><h2>01 One</h2><p>An intro of five words.</p>'
               + rule("01-1", "Keep red off every party.", fig("b", "A blue card.", "B caption.") + fig("a", "A red card, cropped.", "A caption."))
               + rule("01-2", "Say it plainly, in short words.") + '<script type="application/json">{"t": "Homes for each person"}</script>'
               + '<script>var n = 2;</script></section>'
               + '<section class="chapter" id="two"><h2>02 Two</h2>' + rule("02-1", "Write short.") + rule("02-2", "A new rule.") + "</section>")
    with tempfile.TemporaryDirectory(prefix="oa-text-diff-") as tmp:
        a, b = Path(tmp) / "old.html", Path(tmp) / "new.html"
        a.write_text(old, encoding="utf-8")
        b.write_text(new, encoding="utf-8")
        res = compare(a, b)
        same = compare(a, a)
        units_a = read_page(a).units
    by = {c["id"]: c for c in res["changed"]}
    checks = [
        ("a page against itself: nothing changed, added, removed or moved",
         same["counts"]["units_changed"] == 0 and not same["added_ids"] and not same["removed_ids"] and not same["moved_ids"]),
        ("a rule's changed title is in that rule alone, with the words that arrived",
         "rule-01-2" in by and by["rule-01-2"]["kinds"]["text"][0]["arrived"] == "plainly, in short words." and by["rule-01-2"]["kinds"]["text"][0]["left"] == "plainly."),
        ("a rule whose words stand is not listed, though its plates moved", "rule-01-1" not in by),
        ("a changed alt is in its figure alone, under label (the stage's aria-label), with its words",
         "fig-a" in by and list(by["fig-a"]["kinds"]) == ["label"] and by["fig-a"]["kinds"]["label"][0]["is"] == "A red card, cropped."),
        ("two plates that changed places are listed as moved, and the one whose words stand is not listed as changed",
         res["moved_ids"] in (["fig-a"], ["fig-b"]) and "fig-b" not in by),
        ("a plate that left and a rule that arrived are listed by id", res["removed_ids"] == ["fig-c"] and res["added_ids"] == ["rule-02-2"]),
        ("the arrived rule's words are printed", res["added"][0]["text"].startswith("Rule 02.2 A new rule.")),
        ("a JSON data island's changed string is listed under data, in its chapter",
         "one" in by and "data" in by["one"]["kinds"] and by["one"]["kinds"]["data"][0]["is"] == "Homes for each person"),
        ("a no-break space that became a space is no change of words, and is listed apart",
         "text" not in by.get("one", {"kinds": {}})["kinds"] and res["nbsp_only"] == ["one"]),
        ("a changed inline script is listed as a script, never as words", res["scripts_changed"] == ["one"]),
        ("the chapter that only lost a plate and gained a rule has no changed words of its own", "two" not in by),
        ("the head's and the shell's words are read", {"head", "masthead", "rail", "colophon", "page"} <= set(units_a)
         and unit_words(units_a["head"], "text") == ["T", "A", "page."] and unit_words(units_a["masthead"], "text") == ["Home"]),
        ("a heading's last word does not run into the paragraph under it, and an inline element joins its two sides",
         unit_words(units_a["rule-01-2"], "text") == ["Rule", "01.2", "Say", "it", "plainly.", "Body", "of", "01-2."]
         and unit_words(units_a["colophon"], "text") == ["Built", "CL-001,", "today."]),
        ("a style's content string is not read", all("no" not in unit_words(u, "text") for u in units_a.values())),
        ("a change met in one unit alone makes no pattern", res["patterns"] == [] and res["counts"]["patterns"] == 0),
    ]
    ok = all(p for _, p in checks)
    for name, p in checks:
        print(f"{'pass' if p else 'FAIL'}  {name}")
    print(f"{'PASS' if ok else 'FAIL'} apply_text_diff.py self-test: {sum(1 for _, p in checks if p)} of {len(checks)} checks")
    return 0 if ok else 1


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("old", nargs="?")
    ap.add_argument("new", nargs="?")
    ap.add_argument("--json", help="where to write the full result")
    ap.add_argument("--quiet", action="store_true", help="print the counts alone")
    ap.add_argument("--self-test", action="store_true")
    a = ap.parse_args()
    if a.self_test:
        sys.exit(self_test())
    if not (a.old and a.new and a.json):
        ap.error("give OLD.html, NEW.html and --json OUT")
    res = compare(Path(a.old), Path(a.new))
    out = Path(a.json)
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(json.dumps(res, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
    show(res, limit=0 if a.quiet else 400)
    print(f"wrote {out}")


if __name__ == "__main__":
    main()
