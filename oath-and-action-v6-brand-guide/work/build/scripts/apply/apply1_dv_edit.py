# DV, Apply 1: the word changes to the six chart specs, as exact replacements in the spec's own text (no reformatting).
#   python3 -I dv_edit.py <folder of specs> <group>[,<group>...]      groups: see EDITS
# Each old string must occur exactly once, or nothing is written for that file.
import sys, os, io

AWAY = 'Coded away from voters by the atlas'
TOWARD = 'Coded toward voters by the atlas'
GUIDE = ('People who support a change coded away from voters would describe it in other words. '
         'The table lists every entry, so you can count them another way.')

EDITS = {
 # B17, S03: the key, the table's headings, the key in words, and the reading guide
 's03-key': ('s03.json', [
   ('"label": "Away from voters",\n        "style": "solid"', '"label": "%s",\n        "style": "solid"' % AWAY),
   ('"label": "Toward voters",\n        "style": "open"', '"label": "%s",\n        "style": "open"' % TOWARD),
   ('"Key: away from voters, solid; toward voters, open; voters kept existing rules, gray; mixed, hatched; pending, dashed outline."',
    '"Key: coded away from voters by the atlas, solid; coded toward voters by the atlas, open; voters kept existing rules, gray; mixed, hatched; pending, dashed outline."'),
 ]),
 's03-headings': ('s03.json', [
   ('"label": "Away from voters",\n        "format": "integer"', '"label": "%s",\n        "format": "integer"' % AWAY),
   ('"label": "Toward voters",\n        "format": "integer"', '"label": "%s",\n        "format": "integer"' % TOWARD),
 ]),
 # B17 (b): the reading guide. S08's table lists every entry, so it takes the sentence as approved. S03's table holds
 # counts by instrument, so its second sentence points to the table that lists every entry (Rule 14.49's chart, S08).
 's03-guide': ('s03.json', [
   ('  "title": "The atlas codes nine of the 11 state statutes in its log as moving the rules away from voters.",\n',
    '  "title": "The atlas codes nine of the 11 state statutes in its log as moving the rules away from voters.",\n'
    '  "reading_guide": "People who support a change coded away from voters would describe it in other words. The table under Rule 14.49\u2019s chart lists every entry, so you can count them another way.",\n'),
 ]),
 's08-guide': ('s08.json', [
   ('  "title": "Of the 64 rule changes in its log, the atlas codes 24 as moving the rules toward voters and 24 as moving them away.",\n',
    '  "title": "Of the 64 rule changes in its log, the atlas codes 24 as moving the rules toward voters and 24 as moving them away.",\n'
    '  "reading_guide": "%s",\n' % GUIDE),
 ]),
 # B18, S30: the four labels name each law by its year and what it did (F5: confirmed as written); the labels in words
 # (chart_notes) and the phone's line of labels (phone_notes) follow them. The notes keep each law's number.
 's30': ('s30.json', [
   ('"text": "Public Law 115-97",', '"text": "2017 tax law",'),
   ('"text": "Public Law 117-2",', '"text": "2021 relief law",'),
   ('"text": "Public Law 119-21",', '"text": "2025 tax law",'),
   ('"Labels on the line: Public Law 115-97 at 2018, Public Law 117-2 at 2021, the 2021 rules lapsing at 2022 and Public Law 119-21 at 2025."',
    '"Labels on the line: the 2017 tax law at 2018, the 2021 relief law at 2021, the 2021 rules lapsing at 2022 and the 2025 tax law at 2025."'),
   ('"The line steps at 2018 (Public Law 115-97), 2021 (Public Law 117-2), 2022 (the 2021 rules lapsed) and 2025 (Public Law 119-21)."',
    '"The line steps at 2018 (the 2017 tax law), 2021 (the 2021 relief law), 2022 (the 2021 rules lapsed) and 2025 (the 2025 tax law)."'),
 ]),
 # B18, S02: the note on the drawing (F5: confirmed as written), the same note in words (chart_notes), and its
 # refundability terms as a note of their own, in the research lead's words (F5: confirmed with a change of words).
 's02': ('s02.json', [
   ('"text": "Both measures: 13.4% in 2025. In July 2025, Public Law 119-21 set the child tax credit at up to $2,200 per child, at most $1,700 of it refundable and only above $2,500 in earnings.",',
    '"text": "Both measures: 13.4% in 2025. A July 2025 law set the child tax credit at up to $2,200 per child.",'),
   ('"2025: both measures stood at 13.4 percent. In July 2025, Public Law 119-21 set the child tax credit at up to $2,200 per child, at most $1,700 of it refundable and only above $2,500 in earnings."',
    '"2025: both measures stood at 13.4 percent. A July 2025 law set the child tax credit at up to $2,200 per child."'),
   ('    "The 2025 law\u2019s credit amount comes from the atlas\u2019s repair log, entry RL35, snapshot of October 15, 2026."\n',
    '    "Under Public Law 119-21, at most $1,700 of the credit per child is refundable for 2025 and 2026, and only above $2,500 in earnings.",\n'
    '    "The 2025 law\u2019s credit amount comes from the atlas\u2019s repair log, entry RL35, snapshot of October 15, 2026."\n'),
 ]),
 # B19, S27: the title and a new first note (F6: both confirmed as written)
 's27': ('s27.json', [
   ('"title": "Home prices rose in every state and DC from 1991 to 2026, most in Montana and Utah, each more than seven times their level in early 1991.",',
    '"title": "In dollars not adjusted for inflation, home prices rose in every state and DC from 1991 to 2026.",'),
   ('  "notes": [\n    "Each line joins the second quarter of 1991,',
    '  "notes": [\n    "Montana\u2019s index reached 742 and Utah\u2019s 725, each more than seven times its level in early 1991, in dollars not adjusted for inflation.",\n    "Each line joins the second quarter of 1991,'),
 ]),
 # One line of record in each changed spec's notes_internal, which prints nowhere
 's03-internal': ('s03.json', [
   ('says how a referendum differs from a citizen initiative."\n  ]\n}',
    'says how a referendum differs from a citizen initiative.",\n'
    '    "Apply 1 (December 10, 2026; B17, FE11-03, DR-466): the key, the table\u2019s two headings and the key in words say whose codes they are, and the chart gains a reading guide. The guide\u2019s second sentence points to Rule 14.49\u2019s chart (S08), whose table lists every entry; this chart\u2019s table holds counts by instrument. The key takes one more line at 298 of the 465 widths the kit draws, so the bars sit 18 to 23 px lower there and none moves against another. The labels at the bars keep their words, since longer ones would shorten the bars."\n  ]\n}'),
 ]),
 's08-internal': ('s08.json', [
   ('Statistics P2-S10: the measure line glosses the repair log."\n  ]\n}',
    'Statistics P2-S10: the measure line glosses the repair log.",\n'
    '    "Apply 1 (December 10, 2026; B17, FE11-03, DR-466): the chart gains B17\u2019s reading guide. The key keeps its words: \u2018Coded toward voters by the atlas\u2019 and \u2018Coded away from voters by the atlas\u2019 widen the label column at every desk width from 480 px, which moves the squares and fails the layout guard from 480 to 548 px. The form needs a label column the words do not set; chat 17\u2019s chart pass holds it."\n  ]\n}'),
 ]),
 's30-internal': ('s30.json', [
   ('the words above already say so."\n  ]\n}',
    'the words above already say so.",\n'
    '    "Apply 1 (December 10, 2026; B18, FE5-13, DR-470): the three law labels on the line name each law by its year and what it did (the research lead\u2019s fact F5); the labels in words and the phone\u2019s line of labels follow them, and the notes keep each law\u2019s number. No mark moved at any width."\n  ]\n}'),
 ]),
 's02-internal': ('s02.json', [
   ('(510 px by the widened sweep, after the second pass)."\n  ],',
    '(510 px by the widened sweep, after the second pass).",\n'
    '    "Apply 1 (December 10, 2026; B18, FE5-13, DR-470): the 2025 note on the drawing names the law by its date and what it did, and its refundability terms are a note of their own in the research lead\u2019s words (fact F5: the $1,700 is the law\u2019s $1,400 after the yearly inflation step, so the note names 2025 and 2026). The note is two lines shorter, so the desk drawing is 20 px shorter from 620 px; every mark keeps its place against the scale."\n  ],'),
 ]),
 's27-internal': ('s27.json', [
   ('Connecticut 319.12 the lowest; every state and DC above 100; 416 rows drawn."\n  ]\n}',
    'Connecticut 319.12 the lowest; every state and DC above 100; 416 rows drawn.",\n'
    '    "Apply 1 (December 10, 2026; B19, FE5-14, DR-470): the title opens on \u2018In dollars not adjusted for inflation\u2019 and stops at its first finding, 18 words; Montana\u2019s and Utah\u2019s figures move to a new first note (the research lead\u2019s fact F6). The title no longer names the two states drawn in ink; the first note and the reading guide name them. Check 6 of maker_b_figure_checks.py reads the new note\u2019s words, \u2018each more than seven times its level in early 1991\u2019."\n  ]\n}'),
 ]),
 's08-key': ('s08.json', [
   ('"label": "Toward voters",\n        "style": "open"', '"label": "%s",\n        "style": "open"' % TOWARD),
   ('"label": "Away from voters",\n        "style": "solid"', '"label": "%s",\n        "style": "solid"' % AWAY),
 ]),
}

def apply(folder, groups):
    for g in groups:
        name, reps = EDITS[g]
        p = os.path.join(folder, name)
        t = io.open(p, encoding='utf-8', newline='').read()
        for old, new in reps:
            n = t.count(old)
            if n != 1:
                print('STOP %s %s: %d matches for %r' % (g, name, n, old[:70])); sys.exit(1)
            t = t.replace(old, new)
        io.open(p, 'w', encoding='utf-8', newline='').write(t)
        print('edited %s (%s): %d replacements' % (name, g, len(reps)))

if __name__ == '__main__':
    apply(sys.argv[1], sys.argv[2].split(','))
