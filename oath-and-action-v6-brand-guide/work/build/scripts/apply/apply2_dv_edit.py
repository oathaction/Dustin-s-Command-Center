# DV, Apply 2 (DR-481): the four chart changes, as exact replacements in each spec's own text (no reformatting).
#   python3 -I apply2_dv_edit.py <folder of specs> <group>[,<group>...]      groups: see EDITS
#   python3 -I apply2_dv_edit.py --list
# Each old string must occur exactly once, or nothing is written for that file. After apply1_dv_edit.py.
import sys, os, io

# B19, S10 and S39: the titles in one form, the editor's repair P-3 ("as documented"), in the editor's final words
# (Apply 2 editor's notes, "Words for DV", D1 and D2). S10's count: 321 of 433 claims, 74.1 percent (v7-claims-by-grade.json
# and the atlas extract). S10's alt keeps its words, on the editor's ruling in D1. S39's alt holds the title's own
# construction ("grades 10 documented"), so it takes the same word.
S10_TITLE_OLD = 'About three in four claims behind the atlas’s 16 everyday answers are documented on the public record.'
S10_TITLE_NEW = 'The atlas grades about three in four of the claims behind its 16 everyday answers as documented.'
S39_TITLE_OLD = 'about drug middlemen and prices documented, and the eleventh, on generic competition, well supported.'
S39_TITLE_NEW = 'about drug middlemen and prices as documented, and the eleventh, on generic competition, as well supported.'
S39_ALT_OLD = 'The atlas grades 10 documented, among them'
S39_ALT_NEW = 'The atlas grades 10 as documented, among them'
# B19, S76: the note LinkedIn's card answers to (FE11-15; the editor's D3). The card's source band prints the second
# sentence's first clause, "Spending by outside groups is a separate record."
S76_NOTE = ('The chart counts money given to candidates’ own committees. Spending by outside groups is a separate record, '
            'and it is left out here.')
# B23, S95 (FE5-03 part 2): what the application kit changes when it places the card. The chart kit never reads card.placed.
S95_PLACED = ('    "placed": {\n      "labels": {\n        "card_title": [\n          48,\n          40\n        ]\n      }\n    }\n')

EDITS = {
 's10': ('s10.json', [
   ('"title": "%s",' % S10_TITLE_OLD, '"title": "%s",' % S10_TITLE_NEW),
 ]),
 's39': ('s39.json', [
   (S39_TITLE_OLD, S39_TITLE_NEW),
   (S39_ALT_OLD, S39_ALT_NEW),
 ]),
 's76': ('s76.json', [
   (' "notes": [\n  "The chart traces no dollar received to a dollar spent,',
    ' "notes": [\n  "%s",\n  "The chart traces no dollar received to a dollar spent,' % S76_NOTE),
 ]),
 's95': ('s95.json', [
   ('prisons and jails form one system, so their rates include jail populations."\n  },\n  "notes_internal": [',
    'prisons and jails form one system, so their rates include jail populations.",\n' + S95_PLACED + '  },\n  "notes_internal": ['),
 ]),
 # One line of record in each changed spec's notes_internal, which prints nowhere
 's10-internal': ('s10.json', [
   ('Board 2 lists S10 among the board 1 drawings that changed."\n  ]\n}',
    'Board 2 lists S10 among the board 1 drawings that changed.",\n'
    '    "Apply 2 (December 10, 2026; B19, FE11-13, DR-470, DR-481): the title names who graded, in the editor’s repaired form (P-3), 17 words. 321 of 433 claims is 74.1 percent, counted again from v7-claims-by-grade.json and from the atlas extract. The alt, the key, the dashed line’s label and the notes keep their words, with ‘documented’ as the grade’s name (the editor’s ruling for the alt). No mark moved at any width."\n  ]\n}'),
 ]),
 's39-internal': ('s39.json', [
   ('Figures checked by script (round-1-fix tools/figs.py s39)."\n  ],',
    'Figures checked by script (round-1-fix tools/figs.py s39).",\n'
    '    "Apply 2 (December 10, 2026; B19, DR-481): the title takes ‘as’ before each grade and the alt before ‘documented’, so S10 and S39 keep one form (the editor’s repair P-3). The title holds 24 words, two more than before; its length waits for chat 17’s title pass."\n  ],'),
 ]),
 's76-internal': ('s76.json', [
   ('one of them leaving $1,500,000.00 of the remainder (the sidecar\'s notes)."\n ]\n}',
    'one of them leaving $1,500,000.00 of the remainder (the sidecar\'s notes).",\n'
    '  "Apply 2 (December 10, 2026; B19, FE11-15, DR-470, DR-481): a new first note says the chart counts candidates’ own committees and leaves out spending by outside groups, a separate record at the Federal Election Commission (the kit’s S36 draws it from fec-independent-expenditures-2024). LinkedIn’s card (A33) prints ‘Spending by outside groups is a separate record.’ in its source band, and the application kit checks those words against this note. No mark moved at any width."\n ]\n}'),
 ]),
 's95-internal': ('s95.json', [
   ('python3 -I work/build/scripts/phase-3/maker_i_round4_derive.py --figures S95."\n  ]\n}',
    'python3 -I work/build/scripts/phase-3/maker_i_round4_derive.py --figures S95.",\n'
    '    "Apply 2 (December 10, 2026; B23, FE5-03 part 2, DR-481): card.placed holds what the application kit changes when it places this card (A34, and A32’s grid cell): labels.card_title [48, 40], so the portrait’s title takes four lines and the plot stands 333 px from the 600 line to the zero line, where it stood 192 px. The chart kit never reads card.placed, so chapter 14’s plate and the kit’s own build of this spec draw the card as approved, with the title at 56 px. Chat 17 moves the value into labels.card_title when it redraws chapter 14’s plate. FE5-03 part 1, the key’s words, is not made here."\n  ]\n}'),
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
    if sys.argv[1:] == ['--list']:
        print(' '.join(EDITS)); sys.exit(0)
    apply(sys.argv[1], sys.argv[2].split(','))
