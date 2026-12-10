"""Write the Apply 1 board's report panels as data: work/boards/apply-1/board-data.json.

Usage, from anywhere:  python3 -I work/build/scripts/apply/apply1_board_data.py

Reads the owners' notes in work/handoffs/apply-1/ (each "Not made" table, in the register's seven columns), the measures
ledger (20261210_Apply-1-Measures.json) and the lists this script holds: the changes made in a nearest form, what moved to
a later chat, and Tested and Not tested. The board's script (apply1_board_build.py) places what this file gives. The main
session owns the words here; every figure comes from a file.
"""
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[4]
NOTES = ROOT / "work/handoffs/apply-1"
OUT = ROOT / "work/boards/apply-1/board-data.json"

DECISIONS = {
    "reply_line": "Apply 1: by name, B37 as built: yes; Rules 14.20 and 18.15 take the new words: yes; and the short titles as recommended.",
    "items": [
        {"code": "B37", "title": "Chapter 26’s token tools, as built (B37)",
         "asks": "Do chapter 26’s token tools stay in the guide as built? You asked to see them built before they stay in. We saved this work apart from the rest of the pass, so if you say no, we take it out and the rest stays as it is."},
        {"code": "Rule 14.20", "title": "Rule 14.20, to match Rule 14.10",
         "today": "Choose the two years for a reason the measure line states, and when a longer record would change how a reader sees the move, give that record in a note (Rule 14.10).",
         "proposed": "Choose the two years for a reason the notes state, and when a longer record would change how a reader sees the move, give that record in a note (Rule 14.10).",
         "asks": "May Rule 14.20 take the same change? You approved moving the reason for a chart’s first and last dates from the measure line to the notes (B21). Rule 14.20 still says the measure line, and your answer did not name it. If you say yes, chat 17 makes the change with the chart pass."},
        {"code": "Rule 18.15", "title": "Rule 18.15, a label to the left of its field in the masthead",
         "today": "It has a visible label above its field and a field of type search; a placeholder never stands in for the label.",
         "proposed": "It has a visible label above its field, or to the field’s left where the search stands in one row of a masthead, and a field of type search; a placeholder never stands in for the label.",
         "more": [{"label": "Why it works, its first sentence",
                   "today": "A placeholder vanishes at the first letter typed, so the label sits above the field, where it stays in view.",
                   "proposed": "A placeholder vanishes at the first letter typed, so the label sits above the field or beside it, where it stays in view."}],
         "asks": "May Rule 18.15 let a label stand to the left of its field in the masthead? The guide’s own search, which you approved as B33, sets “Find a rule” there, where it stays in view, and the rule’s words say above. In the phone menu, which has the room, the label stands above. The creative director and the accessibility lead both accept the built form. If you say no, the label moves above its field and the masthead’s first row grows taller."},
        {"code": "DR-473", "title": "Short titles outside the places you named (DR-473)",
         "asks": "Do seven rows of the list of short titles change, and do the other eight stand? The editor found fifteen groups of places, outside the ones your answer to B18 named, where a bill’s or a law’s short title stands as its name. The studio recommends that rows 1 to 5, 7 and 8 follow house rule H12’s new sentence, quoted below, each in the chat that next opens its files: H.R. 7008 in chapters 01, 02 and 20 and S. 146, the law the carousel follows, in Apply 2, and charts S01, S61 and S62 in chat 17. Rows 6 and 9 to 15 would stay as they are.",
         "h12": "A bill’s or a law’s short title is the name its sponsors chose. Give the number and say in plain words what the measure does. Print the short title once, as the measure’s own title, when a reader would search for it."},
    ],
}

# The change, what was specified, what was built, why. One row for each place the built form differs from its finding.
NEAREST = [
    ["B33, the load-time style rule (FE6-05)", "One style rule on every chapter, `content-visibility: auto`",
     "A loading aid: the rule applies while the page loads, and the shell’s script releases each chapter in idle time until the page stands as it does today. Safari and a browser a test tool drives get the page with no aid",
     "The accessibility lead measured the rule as specified in this container’s Chromium: every far chapter left the tree a screen reader reads, 3 headings of 13 on its test page. With the aid, the rail and the search work 13 to 19 seconds sooner than today, and the whole tree is back when the last chapter is released, 15 to 20 seconds after the load starts"],
    ["B33, the fold of chapters 20 and 21’s full-length frames (FE6-13)", "Each page’s first screen at the six sizes, with the full-length frames folded under a disclosure",
     "A crop in place: each frame stays once and is cropped to its page’s first window until the reader opens the row “Each page at full length”",
     "The kit holds first-screen views for three of a page’s six sizes at most, a new view changes a kit spec (DR-470), and placing each long frame twice would add 100,000 to 200,000 bytes"],
    ["B15, the cover’s cropped ampersand B (FE1-11)", "B cropped at the cover’s foot, with 78 px showing on a 1440 by 900 px first screen (the board’s sketch, 37.1 percent of its ink outside)",
     "B stands on the 2 px rule that opens Contents, with 32 percent of its ink outside and its beak whole. From 1440 px wide, 79 px of it show on a 1440 by 900 px first screen and 247 px at 1728 by 1117 px. From 1024 to 1439 px wide a smaller B stands on the same rule and arrives with the first scroll. On a phone it does not draw",
     "The cover’s own foot is an unmarked line, and a letter cut flat there would read as a fault, so the rule that opens Contents is the frame. The first build showed none of B on a 1440 by 900 px first screen. The creative director ruled that the first screen must show it, and the space between the cover and Contents closed by 88 px"],
    ["B33, the search’s label in the masthead (FE6-04)", "Rule 18.15 sets a label above its field",
     "“Find a rule” stands left of its field on one line in the masthead, and above it in the phone menu",
     "A label above the field would raise the masthead’s first row. The label stays visible at all times, which is the rule’s reason. The creative director and the accessibility lead accept the built form, and panel 1 asks you for one clause in Rule 18.15"],
    ["B33, the search’s bytes (FE6-04)", "3,000 to 5,000 bytes of script and style",
     "9,071 bytes: style 3,191, two copies of its markup 1,825, script 4,055",
     "The finding counted one field and a list. What is built is Rule 18.15’s whole pattern in both places: a label, a hint, Clear the search, a status line, the panel, Escape, rows grouped by chapter and the token name that matched"],
    ["B37, chapter 26’s opener (FE6-26)", "Five choices and one answer line, 2,500 to 4,000 bytes",
     "Five choices and one to four answer lines, each with its own Copy; four of the 104 choices lead to no token, and the plate says so. 9,270 bytes, and 10,398 for all of B37",
     "A choice of surface, role, emphasis, state and component can end at a family of two to four tokens (a warning’s words and its mark, a button’s label and its edge), as Rule 26.4’s own examples do"],
    ["B17 on chart S08 (FE11-03)", "The key says “Coded toward voters by the atlas” and “Coded away from voters by the atlas”",
     "The reading guide gains its sentence. The key keeps today’s words",
     "The longer words widen the unit chart’s label column from 166 to 302 px, move the squares and fail the kit’s overlap check from 480 to 548 px. The fix is in the kit’s form, so the key joins chat 17’s chart pass"],
    ["B17 on chart S09 (FE11-03)", "The same key and sentence", "No change",
     "S09 draws the atlas’s history of 24 events and prints “toward voters” and “away from voters” nowhere"],
    ["B17 on chart S03, the reading guide’s second sentence", "“The table lists every entry, so you can count them another way.”",
     "“The table under Rule 14.49’s chart lists every entry, so you can count them another way.”",
     "S03’s own table holds counts, so the sentence as approved would be false there"],
    ["B21, Rule 14.2’s measure-line row (FE5-01)", "A measure line gives the measure, unit, place and period and stops",
     "“The measure, its unit, the place and the period, and what another rule sets there, such as an interval’s level. The window’s reason goes to the notes (Rule 14.10)”",
     "“Stops at the measure” would fail the kit’s own interval check and reads against Rules 14.19, 14.60 and 14.74 to 14.77"],
    ["B21, where the window’s reason prints (FE5-01, FE5-02)", "Rule 14.10: in the first note. Rule 14.2: a second finding takes the first note",
     "One order: a second finding first, then the window’s reason",
     "Two rows had each given the first note to a different thing"],
    ["Chapter 14’s sentence on the atlas’s own counts (FE5-22)", "“Eight of the worked charts count our atlas’s own records, to show a form.”",
     "“Eight of the worked charts count what our atlas itself holds, such as the claims behind an answer, to show a form.”",
     "“Our atlas’s own records” also fits charts S03 and S08, and the trust reviewer counted thirteen; the count of eight is true under the narrower words"],
    ["Rule 01.16’s source line (FE11-17)", "“a standing analysis by a think tank that lists labor unions among its funders”",
     "“an analysis by a think tank that labor unions helped found”",
     "The institute’s site would not serve its pages to the research lead’s tool, so its list of funders is not confirmed. Its own published history, read in full, supports the founding"],
    ["Two civic glosses on the vocabulary sheet (FE3-10)", "“public comment: the part of a meeting when residents may speak”; “primary: the election that chooses each party’s candidate”",
     "“public comment: the part of a meeting when members of the public may speak”; “primary: the election that narrows the field before the general election, in most states by choosing each party’s candidate”",
     "The research lead read each gloss against a public body’s own definition"],
    ["The Windows device script (FE10-12)", "“Then choose Desert, a light theme”",
     "“Then choose each of the other themes in turn, Aquatic, Desert and Dusk, press Apply and look again, since a mark drawn in a pale color can vanish on a light ground.”",
     "No Microsoft page the research lead reached calls Desert a light theme"],
    ["The tagline’s last two words (FE13-15)", "A no-break space, U+00A0, between “its” and “people.”",
     "A span that does not wrap",
     "A tagline copied from the brand lines table keeps the locked line’s own characters"],
    ["Chapter 01’s two plates on the hinge (FE1-10)", "Move both plates up, to sit before Rule 01.1",
     "Both plates stand in the chapter’s head",
     "They already stood before Rule 01.1, after the rule index; the head is the place a newcomer meets first"],
    ["The new plate’s opening line (FE4-06)", "“Six things a reader can use, each asked for by a rule in this guide and shown in our own words.”",
     "“Six things a reader can use.” over the table, and a caption that says each row names the rule to read and where its line stands",
     "No rule asks for a person in a piece, so the line may not say one does (the creative director’s reading). Two quoted lines come from other places than the finding named"],
    ["The tracker’s name in chapter 01 (B18, DR-473)", "Rule 01.24’s plate",
     "All four chapter 01 plates that print the name, and the deck on the tracker card",
     "One product cannot carry two names in one chapter, and Rule 01.24’s plate holds no deck"],
    ["Chapter 11’s table of marks (FE13-19)", "Token names kept whole with `white-space: nowrap`, the table scrolling in its frame",
     "The names stay whole, the words column keeps its width, and from 1280 px the plate takes the room to its left as Rule 26.7’s table does",
     "As written the plate grew from 1,871 to 5,022 px with one or two words a line"],
    ["“Skip this specimen” (FE10-21)", "Before any specimen with more than 20 Tab stops, about 15 specimens",
     "The build counts Tab stops and places the link. Six plates take it on this build, two of them code plates, since a code plate counts as one specimen",
     "The finding says “any specimen”, so a code plate takes the link too. Its figure of about 15 was a guess at the count, which is six"],
    ["Three small faults in chapter 23’s plates (FE13-17)", "One legend line, the overlay’s stroke inside its box, the band snapped to whole pixels",
     "None of the three is made",
     "The kit’s own check asks one legend line for each note a frame draws, so it refused the one line for two; the stroke and the band live in kit files. This chat changes no kit file (DR-470), so all three go to Apply 2"],
]

MOVED = [
    ["Apply 2", "“The atlas’s words” on How to read (A16) and the loop stepper’s step 1 (B12); the tracker’s name on the home page (B18); chart S10’s title with S39’s, and S76’s note with the LinkedIn card (B19); the frame alts in A06’s and A11’s specs (FE12-17); the ID chip’s 44 px hit area (FE10-13); DR-379’s two producer file types; how H.R. 7008 came to hold both parts (FE11-08 part c); three small faults in chapter 23’s plates (FE13-17); the footer’s navigation, which is named “Site map” and would clash with the new Site map link", "DR-470"],
    ["Apply 3", "The first labels on the brief, the explainer and the poster (B11); chart S106’s reading guide (B19)", "DR-470"],
    ["Chat 17", "The small spacing in seven charts (FE5-21); four estimate lines (FE5-18); the kit’s new check and the title guard’s list (B21); chart S08’s key (B17)", "DR-471, and the kit’s overlap check"],
]

TESTED = []       # filled at the close
NOT_TESTED = []   # filled at the close


def not_made():
    rows = []
    for f in sorted(NOTES.glob("20261210_Apply-1-*-Notes.md")):
        owner = f.name.replace("20261210_Apply-1-", "").replace("-Notes.md", "")
        t = f.read_text(encoding="utf-8")
        m = re.search(r"^## Not made\b.*?(?=^## )", t, re.S | re.M)
        if not m:
            continue
        for line in m.group(0).splitlines():
            line = re.sub(r"^\d+\.\s+(?=\S+ \|)", "| ", line)      # a numbered row, as one owner wrote them
            if not line.startswith("|") or set(line) <= set("|- "):
                continue
            cells = [c.strip() for c in line.strip().strip("|").split("|")]
            if len(cells) < 7 or cells[0] == "Code":
                continue
            rows.append({"owner": owner, "code": cells[0], "source": cells[1], "where": cells[2], "wrong": cells[3],
                         "fix": cells[4], "why": "|".join(cells[5:-1]), "status": cells[-1]})
    return rows


def main():
    led = json.loads((NOTES / "20261210_Apply-1-Measures.json").read_text(encoding="utf-8"))
    pages = led.get("pages", [])
    last = pages[-1] if pages else {}
    by_owner = {}
    for r in led.get("rows", []):
        by_owner[r["owner"]] = by_owner.get(r["owner"], 0) + r["bytes"]
    data = {
        "decisions": DECISIONS,
        "nearest_form": [dict(zip(("change", "specified", "built", "why"), r)) for r in NEAREST],
        "moved": [dict(zip(("to", "what", "by"), r)) for r in MOVED],
        "not_made": not_made(),
        "bytes": {"base_page": led.get("base_page_bytes"), "stop_net": led.get("stop_net_bytes"), "page": last.get("page_bytes"),
                  "net": last.get("net_bytes"), "under_16_mb": last.get("under_16_mb"), "label": last.get("label"), "time": last.get("time"),
                  "chapters_moved": last.get("chapters_moved", {}), "parts_moved": last.get("parts_moved", {}),
                  "weigh_ins": [{k: p.get(k) for k in ("time", "label", "page_bytes", "net_bytes", "warnings")} for p in pages],
                  "rows_by_owner": by_owner, "row_count": len(led.get("rows", []))},
        "tested": TESTED, "not_tested": NOT_TESTED,
    }
    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text(json.dumps(data, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
    print(f"wrote {OUT.relative_to(ROOT)}: {len(data['nearest_form'])} nearest-form rows, {len(data['not_made'])} not-made rows, "
          f"{len(data['moved'])} moved rows, page {data['bytes']['page']:,} net {data['bytes']['net']:+,}")


if __name__ == "__main__":
    main()
