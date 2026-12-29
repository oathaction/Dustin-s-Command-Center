"""Chapter 23, Social and video (design director), Phase 4, chat 13b, November 25, 2026: X, Threads and Instagram.

Chat 14 (December 1, 2026), the design director's layout turn: YouTube, TikTok, LinkedIn and the video frames as Rules
23.11 to 23.24 in groups 5 to 8 (DD-4a to DD-4e of the specs file), from the kit's A38 to A43 and A22's, A33's and A37's
new views (Engineer V's contract EV-C2). A new group joins the chapter only when the kit has drawn every plate it needs,
after the groups before it; until then the chapter writes as before and the build lists what waits. Chapter 23 stays in
IN_PROGRESS until the main session says otherwise.

Usage:
    python3 -I work/build/scripts/phase-4/phase4_ch23_build.py                  write the chapter, specimens and manifest
    python3 -I work/build/scripts/phase-4/phase4_ch23_build.py --check          build everything in memory and report
    python3 -I work/build/scripts/phase-4/phase4_ch23_build.py --page-words A35 print one application's words as JSON
                                                                                 (A30 to A37, or "all"); writes nothing

Writes:
    work/build/guide/chapters/23-social-and-video.json   the chapter, in the content contract chapters 16, 20 and 21 follow
    work/build/guide/specimens/s-23-*.html               one fragment per specimen this generator owns
    work/build/guide/specimens/manifest-social.json      this chapter's manifest, written whole

Reads, never writes: the chart kit's specs for S95, S62, S17, S84 and S24 (and from chat 14, S04, S20, S18 and S76) (work/build/chart-kit/specs/) and their data
files and sidecars (work/build/data/), for every figure, step and source line the posts carry; the application kit's
plates once the kit has drawn them; and tokens.json and tokens.css (through the stage A helpers).

The layout of every application is work/handoffs/phase-4/20261125_Chapter-22-23-Specs.md, sections 8 to 14 (DD-2), and
the rule plan is its section 15. The applications are drawn by the application kit (A22 and A30 to A37, Engineer S's
contract): a correct plate holds only its words around a placeholder, <div data-oa-app="A35" data-oa-app-views="...">, and
the guide build sets the kit's frames in its place. Rule 23.3's plate is a table this file writes from the words below.
Failure plates are small drawings this file makes from the tokens, each showing one fault.

Words. Every word a reader sees sits in the WORDS section near the top of this file, so the editor writes them there:
    W            the chapter's title, instruction, intro, group lines, opener caption and alt, related chapters, sources
    FRAME        the words the kit draws on a platform's own parts in every frame ("X's buttons" and the rest)
    PROFILE      the name, handle, bio and address each profile prints
    PAGES        each application's words: A30 X's header, A33 the one-figure cards, A34 the chart card's post, A35 the
                 slides and squares, A36 the story, A37 the text post with the link card; each with its two alts and its
                 post words
    R['23.1'] to R['23.10']   each rule's title, rule, why, basis, specs, builders, captions and alts, then the words drawn
                 inside its failure plate
The kit reads FRAME, PROFILE and PAGES by running this file with --page-words. Every figure, date and source line is read
from its chart's files below and checked, never typed twice; a fact that moves stops the build.
"""
import argparse
import csv
import hashlib
import importlib.util
import json
import pathlib
import re
import sys

sys.dont_write_bytecode = True
HERE = pathlib.Path(__file__).resolve().parent
P2 = HERE.parent / 'phase-2'


def _load(name, folder):
    spec = importlib.util.spec_from_file_location(name, folder / f'{name}.py')
    mod = importlib.util.module_from_spec(spec)
    sys.modules[name] = mod
    spec.loader.exec_module(mod)
    return mod


B = _load('stage_a_systems_build', P2)
C = sys.modules['stage_a_systems_core']
ROOT = C.ROOT
OUT_CH = ROOT / 'work/build/guide/chapters/23-social-and-video.json'
OUT_SP = ROOT / 'work/build/guide/specimens'
MANIFEST = OUT_SP / 'manifest-social.json'
KIT_PLATES = ROOT / 'work/build/app-kit/plates'
CK_SPECS = ROOT / 'work/build/chart-kit/specs'
DATA = ROOT / 'work/build/data'
CH = '23'
NB = C.NBSP
T = C.Tokens(C.TOKENS_JSON, C.TOKENS_CSS)
ctx = B.Ctx(T, {}, 'final')


# ================================================================================================ FACTS, read from files
def chart(sid):
    spec = json.loads((CK_SPECS / f'{sid}.json').read_text())
    ds = spec['dataset'] if isinstance(spec['dataset'], str) else spec['dataset'][0]
    meta = json.loads((DATA / f'{ds}.meta.json').read_text())
    return {'id': spec['id'], 'label': spec['evidence_label'], 'grade': spec['grade_line'], 'title': spec['title'],
            'measure': spec['measure_line'], 'alt': spec['alt'], 'domain': spec.get('domain'),
            'source': spec.get('source_line') or meta['printed_source_line'], 'spec': spec, 'meta': meta}


def stop(where, what):
    raise SystemExit(f'{where}: {what}; reread the chart’s files and the words that quote them')


S95 = chart('s95')      # Instagram's chart card (D05)
S62 = chart('s62')      # the carousel and X's four squares (D01)
S17 = chart('s17')      # X's one-figure card (D04)
S84 = chart('s84')      # Threads' one-figure card (D07)
S24 = chart('s24')      # the text post beside the link card (D06)

# S17: the 118th Congress's public laws, and that no other of the ten charted enacted fewer
_LAWS = {int(r['congress']): r for r in csv.DictReader(open(DATA / 'congress-gov-laws-by-congress.csv'))}
LAWS_118 = int(_LAWS[118]['public_laws'])
if LAWS_118 != min(int(_LAWS[c]['public_laws']) for c in range(109, 119)):
    stop('congress-gov-laws-by-congress.csv', 'the 118th Congress is no longer the fewest of the ten charted')

# S84: states and DC above the federal $7.25 on January 1 of 2010 and 2024
_WAGE = list(csv.DictReader(open(DATA / 'dol-state-minimum-wage-classes.csv')))


def _above(year):
    rows = [r for r in _WAGE if r['year'] == str(year) and r['class'] == 'above $7.25']
    return len([r for r in rows if r['code'] != 'DC']), any(r['code'] == 'DC' for r in rows)


ABOVE_2024, ABOVE_2010 = _above(2024), _above(2010)
if ABOVE_2024 != (30, True) or ABOVE_2010 != (14, True):
    stop('dol-state-minimum-wage-classes.csv', f'the counts read {ABOVE_2024} and {ABOVE_2010}, not 30 and 14 with DC')

# S62: the bill's record, step by step, from Congress.gov's actions (DD-2, section 12.3)
_ACTS = list(csv.DictReader(open(DATA / 'congress-gov-take-it-down-act-actions.csv')))


def _act(code):
    rows = [r for r in _ACTS if r['action_code'] == code]
    if not rows:
        stop('congress-gov-take-it-down-act-actions.csv', f'no action {code}')
    return rows[0]


MONTHS = ['January', 'February', 'March', 'April', 'May', 'June', 'July', 'August', 'September', 'October', 'November',
          'December']


def in_words(iso):
    y, m, d = iso.split('-')
    return f'{MONTHS[int(m) - 1]} {int(d)}, {y}'


STEPS = {
    'filed': in_words(_act('10000')['date']),
    'senate': in_words(_act('17000')['date']),
    'house': in_words(_act('8000')['date']),
    'signed': in_words(_act('36000')['date']),
}
_HOUSE = re.search(r'(\d+) - (\d+)', _act('8000')['action'])
HOUSE_VOTE = (int(_HOUSE.group(1)), int(_HOUSE.group(2)))
_LAW = re.search(r'Public Law No: (\d+-\d+)', ' '.join(r['action'] for r in _ACTS))
LAW_NO = _LAW.group(1)
if 'Unanimous Consent' not in _act('14500')['action'] or 'Unanimous Consent' not in _act('17000')['action']:
    stop('congress-gov-take-it-down-act-actions.csv', 'the Senate’s discharge and passage are no longer by unanimous consent')

# S95: the story's two figures (DL13b-8, SO-6), read from the data with a stop: Mississippi the highest of the 50 states at
# the end of 2023 and Massachusetts the lowest, as the words say
_PRISON = [r for r in csv.DictReader(open(DATA / 'bjs-imprisonment-rate-by-state.csv')) if r['code'] not in ('US', 'FED', 'STATE')]
_RATE = {r['name']: int(r['rate_2023']) for r in _PRISON}
if (len(_PRISON) != 50 or max(_RATE, key=_RATE.get) != 'Mississippi' or min(_RATE, key=_RATE.get) != 'Massachusetts'):
    stop('bjs-imprisonment-rate-by-state.csv', 'Mississippi and Massachusetts are no longer the highest and lowest of 50 states')
RATE_MS, RATE_MA = str(_RATE['Mississippi']), str(_RATE['Massachusetts'])

# chat 14 (DD-4, the design director's layout turn, December 1, 2026): the charts chapter 23's new channels quote, read from
# their files with a stop, and the end frames' step (DD-4a; the research lead's FU1, chat 14), read from its notes
S04 = chart('s04')      # the video (D10): its frames, the thumbnail and both covers (DL14-3 to DL14-5)
S20 = chart('s20')      # TikTok's carousel (D09, DL14-6)
S18 = chart('s18')      # LinkedIn's document (D08, DL14-8)
S76 = chart('s76')      # LinkedIn's one-figure card (D03, DL14-7)
_GAP = re.search(r'grew from (\d+) points in 2020 to (\d+) in 2024', S04['title'])
if not _GAP:
    stop('s04.json', 'the title no longer names the gap in 2020 and 2024')
GAP_2024 = _GAP.group(2)
# Apply 2 (B23 with B21's unit, DR-466; the data lead's contract C1 and sign-off 1): the card's figure is worked out from
# the data file and rounded last, in the largest unit that leaves 1 or more before the point (Rule 14.2). S76's title
# keeps the same sum in millions until chat 17's title pass, and the stop holds the two to one sum
_S76_IND = [float(r['dollars']) for r in csv.DictReader(open(DATA / 'fec-house-campaigns-2024-money-in-out.csv'))
            if r['side'] == 'in' and r['line_id'] == 'individuals']
if len(_S76_IND) != 1 or f'${_S76_IND[0] / 1e6:,.1f}\u00a0million' not in S76['title']:
    stop('fec-house-campaigns-2024-money-in-out.csv', 'the individuals’ dollars are no longer the sum S76’s title names')
S76_FIGURE = f'${_S76_IND[0] / 1e9:.2f} billion'
S20_GROUPS = list(S20['spec']['labels']['categories'].values())
if len(S20_GROUPS) != 5:
    stop('s20.json', 'the chart no longer draws five age groups')


def _words(s):
    return re.findall(r'[\w$.,−+%]+', s.replace('’', '\'').lower())


def phrases_in(line, whole, where):
    """DL14-10: every phrase of a short or record line (cut at its periods, commas and semicolons) has its words, in
    order, in the chart's whole source line (Engineer V's reading of DL14-7's band line)."""
    w = _words(whole)
    for ph in re.split(r'[.;,:]\s+', line.replace('Source: ', '').replace('Record: ', '')):
        it = iter(w)
        if ph.strip() and not all(x.strip('.,') in (y.strip('.,') for y in it) for x in _words(ph)):
            stop(where, f'the phrase “{ph}” is not in the chart’s whole source line (DL14-10)')
    return line


def _read(rel):
    return (ROOT / rel).read_text(encoding='utf-8')


STEP_FILE = 'work/handoffs/phase-4/20261201_Chat-14-Research-Lead-Notes.md'
_STEP_TEXT = _read(STEP_FILE)
STEP = {'agency': 'Census Bureau', 'survey': 'American Community Survey', 'closes': 'January 4, 2027',
        'fr_doc': '2026-22322', 'docket': 'USBC-2026-0760', 'email': 'acso.pra@census.gov', 'portal': 'regulations.gov'}
for _k, _v in STEP.items():
    if _v.lower() not in _STEP_TEXT.lower():
        stop(STEP_FILE, f'the step’s {_k} ({_v}) is no longer in the research lead’s notes (FU1)')

# the step's notice, for the sources line (the editor, chat 14), read from FU1 with a stop
_STEP_NOTICE = ('Agency Information Collection Activities; Submission to the Office of Management and Budget (OMB) for '
                'Review and Approval; Comment Request; American Community Survey and Puerto Rico Community Survey')
_STEP_CITE = '91 FR 68928, November 2, 2026'
for _x in (_STEP_NOTICE, 'page 68928', 'November 2, 2026'):
    if _x.lower() not in _STEP_TEXT.lower():
        stop(STEP_FILE, f'FU1 no longer gives “{_x}” for the step’s notice')

TAGLINE = 'A country that answers to its people.'
PROMISE = 'We explain how a decision is made and give you a practical way to take part.'      # the reader promise (Rule 02.23)
HANDLE = '@oathandaction'          # DR-302: a stand-in, labeled Illustrative
ADDRESS = 'oathandaction.org'      # DR-308: a stand-in, labeled Illustrative


def short_source(c, period):
    """A card's short source line (Rule 14.141): the publisher and the title or table from the sidecar, and the period."""
    m = c['meta']
    return f'Source: {m["publisher"]}, {m["title_or_table"]}, {period}.'


# ================================================================================================ WORDS
# Everything a reader sees. The editor's fields: turn 1 by the design director, rewritten by editor 2, November 28, 2026,
# under chapter 02's rules. Every figure, date and source line stays as read above; the words around them are the
# editor's. Keys the renderers will read once Engineer S wires them (contract ES-C3, Engineer S's "Composed" list):
# FRAME['overlay'], and in PAGES each application's 'view_alts' (one full alt a view key), 'view_alts_short' where a view
# is an export a platform posts (AL-45's short alt), and 'tags' (the size and measure lines a frame prints); A35's
# 'square_place' for X's four squares. A tag that holds {h} takes the number the renderer draws.
W = {
    'title': 'Social and video',
    'instruction': 'Size each post and video frame for its platform, with text clear of the app’s buttons.',
    'intro': [
        'This chapter sets how Oath & Action posts on X, Threads, Instagram, YouTube, TikTok and LinkedIn, and how our '
        'video frames sit inside each app. Each platform shows a post inside its own buttons and crops, so every rule here '
        'starts from where a platform cuts or covers a picture. Where a public page opened to us we measured it, and '
        'elsewhere we give our estimate and label it so.',
        'One card at 1,080 by 1,350 px posts whole on X, Threads, Instagram and LinkedIn, so most posts are drawn once, '
        'and one video runs in two shapes, 1,920 by 1,080 and 1,080 by 1,920. Every statistic in our posts and frames is '
        'real and carries its source. A place or size labeled our estimate is our drawing of something we could not '
        'measure and no platform page states; where we had a basis, its rule or legend names it, and we replace it once we '
        'can measure it. Our handle, our web address '
        'and the video’s script are stand-ins, each labeled Illustrative beside it. Each plate’s switch, such as Show the '
        'safe areas, draws numbered boxes over the picture for the sizes this chapter gives, among them the safe area, the '
        'part no app cuts or covers, and the legend under the plate names each box. The numbers run across every view of '
        'one application, so a view’s legend can start past 1. A dashed edge marks where our words and marks stay, the '
        'ground dimmed outside an edge shows what a platform cuts away, a solid edge marks a size, a hatched box marks a '
        'platform’s own controls, captions or marks, and a dashed circle is the circle an app cuts from the avatar.'],
    'groups': [
        ('23.1', 'What the platforms share', 'One avatar on all seven, one card size for X, Threads and Instagram, and two '
                                              'alts for every picture, with its words carried again in the post.'),
        ('23.4', 'X', 'A header clear of the crops and the avatar, and posts X shows whole.'),
        ('23.6', 'Threads', 'A profile with no banner, posts at Instagram’s sizes and a carousel a step at a time.'),
        ('23.8', 'Instagram', 'The grid’s cut, the chart card and the story.'),
        # chat 14 (DD-4e), drafts for the editor; a group's line prints only once its group is placed
        ('23.11', 'Video frames', 'Title, chart, host and end frames at 1,920 by 1,080 and 1,080 by 1,920 px, every word '
                                  'clear of each app’s buttons and of the captions.'),
        ('23.15', 'YouTube', 'A banner in the band every screen shows, and a thumbnail and a Shorts cover that say only '
                             'the video’s question.'),
        ('23.18', 'TikTok', 'The title frame as the cover, and a carousel a photo at a time with its words in the '
                            'description.'),
        ('23.21', 'LinkedIn', 'Two covers, one card at 4:5, a tagged document and a link card.'),
    ],
    'opener_alt': 'An Instagram profile on a desktop with four of our posts in its grid, and an X profile on a phone with '
                  'our header and the Charcoal avatar.',
    'opener_caption': 'Four of our posts in Instagram’s grid and our X profile on a phone: one avatar on both, and every '
                      'word clear of the crops.',
    'related_chapters': [
        ('01', 'Content labels and the spread of examples across issues and places.'),
        ('03', 'L8, which never serves as an avatar (Rule 03.7).'),
        ('04', 'Ampersand B on the Charcoal tile (Rule 04.7).'),
        ('05', 'Newsprint, one dark panel and one working red in each card.'),
        ('08', 'The 96 px sign-off on every card (Rule 08.2).'),
        ('11', 'The step tracker the carousel carries.'),
        ('14', 'The social data card (Rule 14.141) and the charts the posts quote.'),
        ('02', 'One step with its date at the end of every piece (Rule 02.24), and the tagline word for word.'),
        # DR-392 (Q14d-1): L8 signs landscape frames alone (DR-382)
        ('12', 'L8, the monogram that signs a corner of every landscape video frame (Rule 12.3).'),
        ('16', 'The video’s question, captions, transcript and card (Rules 16.10 to 16.13), and the generated-image labels '
               'each platform takes.'),
        ('19', 'The WCAG map this chapter adds to.'),
        ('20', 'The share preview a link card shows.'),
        ('22', 'The same avatar as Substack’s logo.'),
    ],
    'sources': [
        'Source: X’s developer documentation (docs.x.com), media upload and character counting, read November 25 and 28, '
        '2026; X’s help center pages on profiles, pictures, names and image descriptions, from a search on both days, since '
        'the pages refused an automated reader. Behind Rules 23.1 to 23.5.',
        'Source: Meta for Developers, the Threads API’s overview, posts, publishing and accessibility pages, and the '
        'Instagram Graph API’s media reference, read November 25 and 28, 2026; Instagram’s help center pages on photo '
        'sizes, bios and names, read November 28, 2026; Meta’s ads guide for the story’s safe areas, read November 28, '
        '2026; our measure of a public Threads profile, November 25 and 28, 2026. Behind Rules 23.1, 23.3 and '
        '23.6 to 23.10.',
        'Source: W3C, Understanding pages for WCAG 2.2’s criteria 1.1.1, 1.3.2 and 1.4.3, retrieved November 25, 2026. '
        'Behind Rules 23.2, 23.3 and 23.7.',
        S95['source'] + ' Instagram’s chart card and the story.',
        S62['source'] + ' The carousel and X’s four squares.',
        S17['source'] + ' X’s card.',
        S84['source'] + ' Threads’ card.',
        S24['source'] + ' The text post and its link card.',
        # chat 14, the editor: the pages read for the new channels (F1 to F7, FU1, FU2), the step and the charts' lines
        'Source: YouTube Help, the pages on channel branding, thumbnails, video sizes, Shorts, end screens, titles and '
        'descriptions, and caption files, read December 1, 2026; Google’s YouTube Data API reference for a channel’s '
        'description, read the same day; our measures of a public YouTube channel at 1440, 1024 and 390 px windows, '
        'December 1, 2026. Behind Rules 23.1 and 23.11 to 23.17.',
        'Source: TikTok’s ads help center on in-feed ads and its creative templates, TikTok for Developers, the content '
        'posting pages, and TikTok’s help center on bios, read December 1, 2026; our measure of a public TikTok profile, '
        'December 1, 2026. Behind Rules 23.1, 23.11 and 23.18 to 23.20.',
        'Source: LinkedIn Help, the pages on profile photos and cover images, Page logos and covers, posts, image, '
        'document, link and video posts, and caption files, and LinkedIn’s developer pages on images and documents, read '
        'December 1, 2026; our measure of a public company page, December 1, 2026. A personal profile would not open to '
        'us. Behind Rules 23.1, 23.11 and 23.21 to 23.24.',
        'Source: European Broadcasting Union, EBU R 95, “Safe areas for 16:9 television production”, version 1.1, June '
        '2017, and ITU-R BT.1848-1, October 2015, read December 1, 2026; the vertical safe areas in Google’s Shorts ad '
        'overlay, TikTok’s in-feed ad template and Meta’s ads guide for Reels, read December 1, 2026. Behind Rules 23.11 '
        'to 23.14.',
        'Source: W3C, Understanding pages for WCAG 2.2’s criteria 1.2.1, 1.2.2, 1.2.3, 1.2.5, 1.4.2, 2.2.2 and 2.3.1, and '
        'the W3C’s PDF techniques for alt text on images (PDF1), reading order (PDF3), headings (PDF9), the document’s '
        'language (PDF16) and its title (PDF18), retrieved December 1, 2026. Behind Rules 23.11 to 23.14 '
        'and 23.23.',
        'Source: Federal Register, document ' + STEP['fr_doc'] + ', ' + STEP['agency'] + ', “' + _STEP_NOTICE + '”, '
        + _STEP_CITE + ', docket ' + STEP['docket'] + ', read in the Government Publishing Office’s edition, December 1, '
        '2026. The step in the video and in TikTok’s photos; comments close ' + STEP['closes'] + '.',
        S04['source'] + ' The video.',
        S20['source'] + ' TikTok’s carousel.',
        S18['source'] + ' LinkedIn’s document.',
        S76['source'] + ' LinkedIn’s card.',
    ],
}

FRAME = {
    'x_buttons': 'X’s buttons and counts',
    'x_name': 'Typed by X',
    'threads_buttons': 'Threads’ buttons',
    'threads_name': 'Typed by Threads',
    'instagram_buttons': 'Instagram’s buttons and counts',
    'instagram_name': 'Typed by Instagram',
    'reply_bar': 'Instagram’s reply bar',
    'estimate': 'our estimate',
    'measured': 'measured on a public Threads profile, November 25 and 28, 2026',
    'illustrative': 'Illustrative',
    'overlay': {
        'A30': {'crop': 'X may crop 60 px', 'footprint': 'The avatar’s footprint, our estimate',
                'box': 'The footprint box'},
        'A34': {'grid': 'Profile grid crop, 3:4, centered', 'cell': 'What a 3:4 grid cell would keep'},
        'A35': {'grid': 'Profile grid crop, 3:4, centered', 'margin': 'Margin, 64 px',
                'band': 'The centered 2:1 band a grid may keep'},
        'A36': {'top': 'Kept clear: top 269 px', 'bottom': 'Kept clear: bottom 672 px', 'sides': 'Kept clear: sides 65 px'},
    },
}
_EST = FRAME['estimate']

PROFILE = {
    'name': 'Oath & Action',
    'handle': HANDLE,
    # Apply 2 (B04, DR-466): the reader promise first, then the tagline, both locked lines word for word, 114 characters
    'bio': {'x': PROMISE + ' ' + TAGLINE, 'threads': PROMISE + ' ' + TAGLINE, 'instagram': PROMISE + ' ' + TAGLINE},
    'address': ADDRESS,
}

# The one-figure cards (A33): every word the card prints, then what it draws (AL-45)
# LinkedIn's card (chat 14, the editor; DL14-7, and the data lead's band line of SO-8, EV14-3), each phrase checked
_L_KICK = ['Explainer', ' · Campaign money']      # CE1: Rule 01.21 keeps "Finding" off a kicker
_L_HEAD = ['Individuals gave', 'House campaigns', 'the most.']      # Apply 2 (B19, FE11-15): three lines, each inside the live box
_L_COUNTS = 'given by individuals to the campaigns of all 1,926 House candidates, 2023 to 2024'
_L_CONTEXT = '61 percent of all they took in, more than any other source.'
# Apply 2 (FE11-15, the editor's S25): the band's new sentence, "Spending by outside groups is a separate record.", is not
# printed. With it the band runs five lines at 36 px, past Rule 23.2's three, covers the card's last line, and Newsprint
# falls to 53.4 percent, under Rule 05.1's 60 (the kit's measure on December 10, 2026). The band keeps its words,
# and the sentence waits for a form of three lines (Engineer S's notes, Requests and register row A2-ES-1)
_L_SRC = ('Federal Election Commission, current campaigns for House and Senate file, 2023 to 2024 cycle. Summed by Oath '
          '& Action.')
_X_SRC = ('Library of Congress, Congress.gov, laws by Congress, 109th to 118th Congress (2005 to 2024). A count of laws, '
          'short or long.')
_X_CONTEXT = 'The fewest of the ten Congresses from 2005 to 2024.'
_X_COUNTS = 'public laws from the 118th Congress, 2023 to 2024'      # ST-1: 65 of the 274 became law in January 2025
_T_SRC = ('U.S. Department of Labor, state minimum wages, January 1, 2010 and 2024. Some state rates cover only larger '
          'employers.')
_T_COUNTS = 'states and DC with a minimum wage above the federal $7.25 on January 1, 2024'
_T_CONTEXT = 'Up from ' + str(ABOVE_2010[0]) + ' states and DC on January 1, 2010.'


# Apply 2 (B05, B08; the accessibility lead's R24): a posted alt reads the card's words in the order the eye takes them,
# the place in a series first, and ends on the name, once, since the wordmark is the card's sign-off. It never describes
# a mark, a band or a color. S95's card ends on its own sign line, which names Oath & Action (AL13b-8)
NAME_END = 'Oath & Action.'


def _named(alt):
    return alt if alt.rstrip().endswith(('Oath & Action', NAME_END)) else f'{alt} {NAME_END}'


def _card_alt(kicker, head, figure, counts, context, source):
    return _named(f'{kicker[0]}{kicker[1]}. {" ".join(head)} {figure}: {counts}. {context} Source: {source}')


# S62's record (A35): the slides' and squares' words, every date, vote and number read above
_A35_KICKER = ['Tracker', ' · Congress']
_A35_HEAD = ['From bill to law', 'in four months.']
# Apply 2 (FE12-05, DR-477 row 7; the research lead's F3 and the main session's ruling "on this bill"): slide 1 names its
# bill, and this is the one place the slides print the short title, as the law's own
_A35_NEVER = (f'S. 146, titled the TAKE IT DOWN Act, became law on {STEPS["signed"]}. The Senate took it from committee and '
              'passed it by unanimous consent, so on this bill steps 2 and 3, the hearing and the committee vote, never '
              'happened.')
_A35_RECORD = 'Record: Congress.gov, S. 146, 2025'
_A35_SOURCE = ('Library of Congress, Congress.gov, S. 146, actions, January 16 to May 19, 2025. The Senate passed it with no '
               'recorded vote.')
# Apply 2 (FE4-12, FE4-08 with FE9-03; F3): each step slide's head says what happened, and the step's name stands in the
# line under it; slide 2 says what the law does, from Public Law 119-12's text as the research lead read it
_A35_STEPS = [
    {'name': 'Filed', 'n': 1, 'date': STEPS['filed'], 'head': 'A senator introduces the bill.',
     'what': 'The bill makes it a federal crime to knowingly publish online an intimate image of a person without their '
             'consent, real or computer-made. It gives platforms 48 hours to remove one after a valid request.'},
    {'name': 'First chamber', 'n': 4, 'date': STEPS['senate'], 'head': 'The Senate passes it with no hearing.',
     'what': 'The Senate took the bill from its Committee on Commerce, Science, and Transportation, which held no hearing '
             'and no vote, and passed it by unanimous consent, with no senator objecting.'},      # the editor's S29, for the design director's F5: four lines on X's square
    {'name': 'Second chamber', 'n': 5, 'date': STEPS['house'], 'head': f'The House votes {HOUSE_VOTE[0]} to {HOUSE_VOTE[1]}.',
     'what': f'The House passed it {HOUSE_VOTE[0]} to {HOUSE_VOTE[1]} under a suspension of the rules, which needs '
             'two-thirds of those voting.'},
    {'name': 'President', 'n': 6, 'date': STEPS['signed'], 'head': 'The President signs it into law.',
     'what': f'The President signed it, and it became Public Law {LAW_NO}.'},
]
# Apply 2 (DR-477 row 7): the slide's finding names the bill by its number; chart S62's own title keeps its words until
# chat 17, so the two differ in their first words alone, and the stop holds the rest to one sentence
if not S62['title'].startswith('The TAKE IT DOWN Act went from introduction'):
    stop('s62.json', 'the title no longer opens “The TAKE IT DOWN Act went from introduction”, which slide 6 recasts')
_A35_FINDING = 'S. 146' + S62['title'][len('The TAKE IT DOWN Act'):]
# Apply 2 (B08; F3): the series ends on one step, with the date the record gives
_A35_STEP = f'See how your representative voted on {STEPS["house"]}, under Actions for S. 146 at Congress.gov.'
DO_LABEL = 'What you can do'      # the label over the step on a series' last slide, page or photo
# DQ-6 (chat 14): the tracker's states in chapter 11's words (the editor's, 20:36 UTC)
_TRACKER = ('the bill’s path as six numbered steps: steps 1, 4, 5 and 6 done; steps 2 and 3, the hearing and the committee '
            'vote, never happened on this bill')      # Apply 2, the editor's S35 as corrected (the research lead's T4)
_TRACKER_DONE = 'the bill’s path as six numbered steps, with steps 1, 4, 5 and 6 done'
_cap = lambda t: t[0].upper() + t[1:]


def _slide_alts():
    # Apply 2 (R24, the editor's S35): the place first, the slide's words in the eye's order, the step whole after
    # "What you can do:", the name once at the end
    full, short = {}, {}
    h = ' '.join(_A35_HEAD)
    full['slide-1'] = _named(f'1 of 6. {_A35_KICKER[0]}{_A35_KICKER[1]}. {h} {_cap(_TRACKER_DONE)}. {_A35_NEVER} '
                             f'{_A35_RECORD}.')
    short['slide-1'] = f'{h[:-1]}: the record of S. 146, titled the TAKE IT DOWN Act, in six slides.'
    for i, st in enumerate(_A35_STEPS):
        step = f'{st["head"]} Step {st["n"]} · {st["name"]} · {st["date"]}. {st["what"]}'
        full[f'slide-{i + 2}'] = _named(f'{i + 2} of 6. {_cap(_TRACKER)}. {step} {_A35_RECORD}.')
        full[f'x-{i + 1}'] = _named(f'{i + 1} of 4. {_cap(_TRACKER)}. {step} {_A35_RECORD}.')
        short[f'slide-{i + 2}'] = short[f'x-{i + 1}'] = f'Step {st["n"]}, {st["date"]}: {st["head"]} {st["what"]}'
    full['slide-6'] = _named(f'6 of 6. {S62["label"]} · {S62["grade"]}. {_A35_FINDING} Source: {_A35_SOURCE} '
                             f'{DO_LABEL}: {_A35_STEP}')
    short['slide-6'] = _A35_FINDING
    return full, short


_A35_FULL, _A35_SHORT = _slide_alts()

# S95's card (A34), its own words as the chart kit prints them on both crops, then what it draws (AL-45, DL13b-5)
# DR-386 (board 2, W5b; E1 PASS): the card's line gains its qualification after "Table 7."
_S95_SIGN = ('Every state’s rate: Bureau of Justice Statistics, Prisoners in 2023, Table 7. States count prisoners in '
             'different ways. Chart: Oath & Action')
# the all-states line the card labels, read with the two figures (DL13b-11), and checked against the card's post words
RATE_STATES = [r['rate_2023'] for r in csv.DictReader(open(DATA / 'bjs-imprisonment-rate-by-state.csv'))
               if r['code'] == 'STATE'][0]
if f'{RATE_STATES} per 100,000' not in S95['spec']['card']['post']:
    stop('bjs-imprisonment-rate-by-state.csv', 'the all-states rate no longer matches S95’s card')
_A34_ALT = (f'{S95["label"]} · {S95["grade"]}. {S95["title"]} A dot for each of the 50 states on a scale of '
            'sentenced prisoners per 100,000 marked 0, 200, 400 and 600, highest at the left: Mississippi '
            f'{RATE_MS} and Massachusetts {RATE_MA} are labeled, and a dashed line marks All states together: '
            f'{RATE_STATES}. Open dots mark states where prisons and jails form one system, so the rate includes jail '
            f'populations. Each dot is a state, highest at the left. {_S95_SIGN}.')
_A34_ALT = _named(_A34_ALT)      # S95's own sign line names Oath & Action, so the alt ends there (AL13b-8)
_A34_SHORT = S95['title']

# S24 (A37): the post's words carry the finding, its qualification and its publisher (DL13b-9, AL-46); its figures are the
# chart's own title's
if not S24['title'].startswith('Applications to start a business rose in every state and DC from 2019 to 2025'):
    stop('S24’s spec', 'its title no longer opens with the finding the post words quote')
if 'most in Wyoming, where they quadrupled' not in S24['title']:
    stop('S24’s spec', 'its title no longer ends on Wyoming’s quadrupling, which the post words recast to fit X')
_A37_FINDING = (S24['title'].replace('Applications to start a business', 'Business applications', 1)
                .replace('most in Wyoming, where they quadrupled', 'fourfold in Wyoming, the most', 1))
_A37_POST = (_A37_FINDING + ' Each is a filing for a tax ID; many never hire. Source: Census Bureau, Business Formation '
             'Statistics, September 2026 release.')
_A37_KICKER = ['Explainer', 'Business applications']
_A37_HEAD = ['Applications rose', 'in every state.']

# Apply 2 (B23: FE9-07, FE9-09; F7 row 7.3): one line says what both figures count, and each figure stands over its state
_STORY_COUNT = 'Sentenced prisoners per 100,000 residents at the end of 2023'
_STORY_LINES = [[RATE_MA, 'Massachusetts'], [RATE_MS, 'Mississippi']]
_STORY_HEAD = ['State prison rates', f'ran from {RATE_MA} to {RATE_MS}.']

# chat 14, the editor's turn (December 1, 2026): the facts the new channels' words carry, each read from its file with a
# stop, so no figure is typed twice (DL14-10)
# the video's question is Rule 16.10's own (chapter 16's generator prints it), so the two chapters never differ
_QUESTION = 'Which age groups reported voting in 2024?'
# Apply 2, B06 (FE12-10; the editor's M9 and M13): the host's name plate, one constant for every place that quotes it
_NAME_PLATE = {'name': 'Dustin Cathcart', 'role': 'Founder and Editor', 'org': 'Oath & Action'}
_PLATE = f'{_NAME_PLATE["name"]}, {_NAME_PLATE["role"]}, {_NAME_PLATE["org"]}'


def _cue_list(rows):
    """Apply 2, B32 (FE7-07): a cut's cue list from rows of (start, end, line 1, line 2 or None, frame). Each cue keeps
    the editor's own lines, and the speaker's name stands on the first."""
    out = []
    for i, (a, b, l1, l2, frame) in enumerate(rows):
        lines = [l1] + ([l2] if l2 else [])
        c = {'start': a, 'end': b, 'text': ' '.join(lines), 'lines': lines, 'frame': frame}
        if i == 0:
            c['speaker'] = 'Dustin Cathcart'
        out.append(c)
    return out
if f"'question': '{_QUESTION}'" not in _read('work/build/scripts/phase-4/phase4_ch16_build.py'):
    stop('phase4_ch16_build.py', 'Rule 16.10’s question is no longer the video’s')
# S04's rates (census-cps-reported-voting.csv through S04's filter) and its row words, for the cues and the transcript
_S04_RATES = {r['age_group']: r['voted_pct'] for r in csv.DictReader(open(DATA / 'census-cps-reported-voting.csv'))
              if r['election_type'] == 'presidential' and r['base'] == 'citizen_voting_age_population'
              and r['year'] in ('2020', '2024') and r['age_group'] in S04['spec']['where']['age_group'] and r['year'] == '2024'}
_S04_RATES_2020 = {r['age_group']: r['voted_pct'] for r in csv.DictReader(open(DATA / 'census-cps-reported-voting.csv'))
                   if r['election_type'] == 'presidential' and r['base'] == 'citizen_voting_age_population'
                   and r['year'] == '2020' and r['age_group'] in S04['spec']['where']['age_group']}
_f1 = lambda v: f'{float(v):.1f}'
_Y24, _Y44, _Y64 = _f1(_S04_RATES['18_to_24']), _f1(_S04_RATES['25_to_44']), _f1(_S04_RATES['45_to_64'])
_D24 = _f1(float(_S04_RATES_2020['18_to_24']) - float(_S04_RATES['18_to_24']))
_D44 = _f1(float(_S04_RATES_2020['25_to_44']) - float(_S04_RATES['25_to_44']))
_D64 = _f1(float(_S04_RATES_2020['45_to_64']) - float(_S04_RATES['45_to_64']))
_GAP_2020 = _GAP.group(1)
_ROWW = S04['spec']['labels']['row_words']
if (f'Down {_D24} points' != _ROWW['18_to_24'] or f'Down {_D44} points' != _ROWW['25_to_44']
        or f'({chr(0x2212)}{_D64})' not in _ROWW['45_to_64'] or 'Too close to call' not in _ROWW['45_to_64']):
    stop('census-cps-reported-voting.csv', 'the rates no longer give S04’s row words (Down 3.7, Down 2.4, too close to call)')
_S04_SCALE = re.search(r'the scale runs from \d+ to \d+ percent', S04['measure'])
if not _S04_SCALE:
    stop('s04.json', 'the measure line no longer names the scale')
_S04_SCALE = _S04_SCALE.group(0)
_S04_LABELS = '; '.join(f'{S04["spec"]["labels"]["categories"][a]}, {_f1(_S04_RATES_2020[a])} in 2020 and '
                        f'{_f1(_S04_RATES[a])} in 2024, {_ROWW[a]}' for a in S04['spec']['where']['age_group'])
# S20's ten rates (census-hvs-homeownership-by-age.csv through S20's filter), in the chart's order
_S20_W = S20['spec']['where']
_S20_RATES = {}
for _r in csv.DictReader(open(DATA / 'census-hvs-homeownership-by-age.csv')):
    if (_r['grouping'] == _S20_W['grouping'] and int(_r['year']) in _S20_W['year']
            and _r['series_variant'] not in _S20_W['series_variant']['not'] and _r['age_group'] in S20['spec']['labels']['categories']):
        _S20_RATES.setdefault(S20['spec']['labels']['categories'][_r['age_group']], {})[_r['year']] = _f1(_r['rate_pct'])
if list(_S20_RATES) != S20_GROUPS or any(len(v) != 2 for v in _S20_RATES.values()):
    stop('census-hvs-homeownership-by-age.csv', 'S20’s five groups no longer each have a 2015 and a 2025 rate')
_S20_FROM, _S20_TO = S20['spec']['labels']['from'], S20['spec']['labels']['to']
_S20_CHART = '; '.join(f'{g}, {v[_S20_FROM]} and {v[_S20_TO]}' for g, v in _S20_RATES.items())
_S20_LEAD = S20['title'].split(', up ')[0]
if _S20_LEAD == S20['title'] or len(_S20_LEAD.encode('utf-16-le')) // 2 > 90:
    stop('s20.json', 'the title no longer opens with a finding of 90 UTF-16 units or fewer before “, up”')
# S76's counts and share, as the card prints them (DL14-7); the renderer reads the same from the data with its own stop
_S76_N = '1,926'
_S76_PCT = '61'
if f'all {_S76_N} House candidates' not in ' '.join(S76['spec']['notes']) or f'{_S76_PCT} percent' not in S76['title'].replace('\u00a0', ' '):
    stop('s76.json', 'the notes or the title no longer give 1,926 campaigns and 61 percent')
_S76_FIG = S76_FIGURE
# S18's note on the top 5 percent, for the post and page 3 (DL14-8)
if '23.1 percent' not in S18['spec']['notes'][0] or 'before taxes' not in S18['spec']['notes'][1]:
    stop('s18.json', 'the notes no longer give the top 5 percent’s 23.1 percent and money income before taxes')

# AL14-7 (chat 14b, the editor): the step with the ways to take it, in words, as the video's description and its
# transcript both print it (A38 transcript.step, A39 video_description)
# RP1 (chat 14b, the editor): the step says it concerns a different survey from the one the video charts
_STEP_WAY = (f'The step: the {STEP["agency"]} also runs the {STEP["survey"]}, a different survey from the one charted here, '
             f'and asks the public about its questions. Comment by {STEP["closes"]}, by email to {STEP["email"]}, naming the '
             f'American Community Survey and the Puerto Rico Community Survey in the subject line, or at Regulations.gov, '
             f'docket {STEP["docket"]}. Comments are a matter of public record.')

# A40's photos (chat 14b, the editor): CR-10's short headline with the figure, read from S20's data; CD-S5's heads for
# photos 3 and 4; ST-7's note on the 2015 start beside the October gap; RP1's step
if S20_GROUPS[0] != 'Under 35':
    stop('s20.json', 'the first age group is no longer “Under 35”, which photo 1’s headline names')
_A40_HEAD = f'Homeownership under 35: {_S20_RATES[S20_GROUPS[0]][_S20_TO]} percent.'
# Apply 2 (FE9-06, FE4-14): each head says its photo's one thought
_A40_HEADS = {'photo-3': 'The rise is larger than its margin of error.', 'photo-4': '2015 sits near the low.'}
# photo 3's body (FE9-06; F7 row 7.7): S20's own gloss, word for word, then the margin and the rise for the first group,
# each read from S20's note and title with a stop
_S20_GLOSS = 'A margin of error is the range around a survey figure that sampling allows.'
_S20_MARGIN = re.search(r'passes its margin of error, (about [\d.]+ points at 90 percent confidence)\.', S20['spec']['notes'][0])
_S20_RISE = re.search(r'up ([\d.]+) points from', S20['title'])
if _S20_GLOSS not in S20['spec']['notes'][0] or not _S20_MARGIN or not _S20_RISE:
    stop('s20.json', 'the first note or the title no longer gives the gloss, the margin and the rise photo 3 prints')
_A40_BODY3 = (f'{_S20_GLOSS} For householders under 35 it is {_S20_MARGIN.group(1)}, and the rise is '
              f'{_S20_RISE.group(1)} points.')
_A40_MEASURE = 'Homeownership rate, percent of households, by age of the householder'
_A40_REC = phrases_in('Record: Census Bureau, Housing Vacancy Survey, 2015 and 2025', S20['source'], 'A40 record')
_A40_NOTE4 = S20['spec']['notes'][1] + ' ' + S20['spec']['notes'][2]
# CD-M6 (turn 3): photo 2's record line fits two lines below the chart's whole box; the chart's own column heads print the
# years, so its line names the publisher and the record alone
_A40_REC_CHART = phrases_in('Record: Census Bureau, Housing Vacancy Survey', S20['source'], 'A40 record_chart')
# Apply 2 (B08, FE9-06, FE4-11; F2): photo 5 leads with the step as its headline, and the how says why it follows
_A40_STEP_HEAD = f'Comment by {STEP["closes"]}.'
_A40_STEP = (f'The {STEP["survey"]}, another {STEP["agency"]} survey, also asks whether a home is owned or rented. '
             f'Comment on its questions by email to {STEP["email"]}, or at Regulations.gov, docket {STEP["docket"]}.')
_A40_SRC = phrases_in('Source: U.S. Census Bureau, Current Population Survey/Housing Vacancy Survey, Tables 17 and B-5, '
                      '2015 and 2025, United States. Survey estimates; margins of the changes computed by Oath & Action.',
                      S20['source'], 'A40 source_short')

PAGES = {
    'A30': {
        'tagline': [TAGLINE.split(' to ')[0], 'to ' + TAGLINE.split(' to ')[1]],
        'view_alts': {
            'header': 'X’s header, 1,500 by 500 px, on Newsprint: the tagline “' + TAGLINE + '” at the right in two lines, '
                      'over a thin Charcoal strip at the foot, and the lower left kept clear for the avatar.',
            'profile-1440': 'Oath & Action’s profile on X at a 1440 px window, as we drew it: the header across X’s '
                            'column, the avatar, ampersand B on the Charcoal tile, in a 134 px circle over its lower left, '
                            'the name typed by X, the handle and the address labeled Illustrative, the bio, which repeats '
                            'the tagline, and X’s buttons as labeled boxes.',
            'profile-390': 'Oath & Action’s profile on X at a 390 px window, as we drew it: the header across the '
                           'screen, the avatar, ampersand B on the Charcoal tile, in an 80 px circle over its lower left, '
                           'the name typed by X, the handle and the address labeled Illustrative, the bio, which repeats '
                           'the tagline, and X’s buttons as labeled boxes.',
        },
        'tags': {'profile': 'Every place and size here: ' + _EST},
    },
    'A31': {
        'view_alts': {
            'profile-1440': 'Oath & Action’s profile on Threads at a 1440 px window, with no banner: the name typed by '
                            'Threads and the handle labeled Illustrative at the left, the avatar in an 84 px circle at the '
                            'right, the bio, the address labeled Illustrative, Threads’ buttons as a labeled box, then one '
                            'post with the minimum wage card.',
            'profile-390': 'Oath & Action’s profile on Threads at a 390 px window, with no banner: the name typed by '
                           'Threads and the handle labeled Illustrative at the left, the avatar in a 64 px circle at the '
                           'right, the bio, the address labeled Illustrative, Threads’ buttons as a labeled box, then one '
                           'post with the minimum wage card.',
        },
        'tags': {'card': 'A portrait card {h} px tall: ' + _EST,
                 'measured': 'The column, the avatar and the landscape image: ' + FRAME['measured']},
    },
    'A32': {
        'view_alts': {
            'profile-1440': 'Oath & Action’s profile on Instagram at a 1440 px window, as we drew it: the avatar in '
                            'a 150 px circle, the handle and the address labeled Illustrative, the name typed by Instagram, '
                            'the bio, Instagram’s buttons as a labeled box, then a grid of four posts, each cut to its '
                            'centered 3:4: the carousel’s first slide, whose tracker shows steps 1, 4, 5 and 6 done and '
                            'steps 2 and 3 never happened; the prison rates card; the laws card; and the minimum wage card.',
            'profile-390': 'Oath & Action’s profile on Instagram at a 390 px window, as we drew it: the avatar in a '
                           '77 px circle, the handle and the address labeled Illustrative, the name typed by Instagram, the '
                           'bio, Instagram’s buttons as a labeled box, then a grid of four posts, each cut to its centered '
                           '3:4: the carousel’s first slide, whose tracker shows steps 1, 4, 5 and 6 done and steps 2 and '
                           '3 never happened; the prison rates card; the laws card; and the minimum wage card.',
        },
        'tags': {'profile': 'The grid’s 3:4 cut and every size here: ' + _EST},
    },
    'A33': {
        'x': {
            'kicker': ['Explainer', ' · Congress'],
            'headline': ['Fewest laws in', 'ten Congresses.'],
            'figure': str(LAWS_118),
            'counts': _X_COUNTS,
            'context': _X_CONTEXT,
            'source': _X_SRC,
            'alt': _card_alt(['Explainer', ' · Congress'], ['Fewest laws in', 'ten Congresses.'], str(LAWS_118), _X_COUNTS,
                             _X_CONTEXT, _X_SRC),
            'alt_short': f'The 118th Congress, which sat in 2023 and 2024, produced {LAWS_118} public laws, the '
                         'fewest of the ten from 2005 to 2024.',
            'post': (f'The 118th Congress, which sat in 2023 and 2024, produced {LAWS_118} public laws, the fewest of the ten '
                     'Congresses from 2005 to 2024. A count of laws, short or long. Source: Library of Congress, '
                     'Congress.gov, laws by Congress, 2005 to 2024.'),
        },
        'threads': {
            'kicker': ['Explainer', ' · Wages'],
            'headline': ['More states top', 'the federal $7.25.'],
            'figure': str(ABOVE_2024[0]),
            'counts': _T_COUNTS,
            'context': _T_CONTEXT,
            'source': _T_SRC,
            'alt': _card_alt(['Explainer', ' · Wages'], ['More states top', 'the federal $7.25.'], str(ABOVE_2024[0]),
                             _T_COUNTS, _T_CONTEXT, _T_SRC),
            'alt_short': f'More states top the federal $7.25: {ABOVE_2024[0]} states and DC had a minimum wage above it on '
                         f'January 1, 2024, up from {ABOVE_2010[0]} states and DC in 2010.',
            'post': (S84['title'] + ' Some state rates cover only larger employers. Source: U.S. Department of Labor, '
                     'Wage and Hour Division, Changes in Basic Minimum Wages in Non-Farm Employment Under State Law, '
                     'January 1 of 2010 and 2024.'),
        },
        'view_alts': {
            'x-feed': 'The laws card in X’s feed at a 390 px phone width, under the post’s words, with X’s own parts as '
                      'labeled boxes: ' + _card_alt(['Explainer', ' · Congress'], ['Fewest laws in', 'ten Congresses.'],
                                                    str(LAWS_118), _X_COUNTS, _X_CONTEXT, _X_SRC),
            'threads-feed': 'The minimum wage card in Threads’ feed at a 390 px phone width, under the post’s words, with '
                            'Threads’ own parts as labeled boxes: ' + _card_alt(
                                ['Explainer', ' · Wages'], ['More states top', 'the federal $7.25.'], str(ABOVE_2024[0]),
                                _T_COUNTS, _T_CONTEXT, _T_SRC),
            'linkedin-feed': 'The House campaigns card in LinkedIn’s feed at 552 px, our estimate of the desktop column, and '
                             'at a 390 px phone width, each under the post’s words, with LinkedIn’s own parts as labeled '
                             'boxes: ' + _card_alt(_L_KICK, _L_HEAD, _S76_FIG, _L_COUNTS, _L_CONTEXT, _L_SRC),
        },
        # chat 14 (DL14-7, SO-8 to SO-12): S76's one-figure card for LinkedIn, A01's layout as X's and Threads' cards
        'linkedin': {
            'kicker': _L_KICK,
            'headline': _L_HEAD,
            'counts': _L_COUNTS,
            'context': _L_CONTEXT,
            'source': _L_SRC,
            'alt': _card_alt(_L_KICK, _L_HEAD, _S76_FIG, _L_COUNTS, _L_CONTEXT, _L_SRC),
            'alt_short': (f'Individuals gave the campaigns of all {_S76_N} House candidates {_S76_FIG} in 2023 and 2024, '
                          f'{_S76_PCT} percent of all they took in and more than any other source.'),
            # AL-70: the finding, its qualification, the publisher and the period, the link last on its own line (DD-4f)
            'post': (S76['title'] + f' That counts the committees of all {_S76_N} House candidates together, primary losers '
                     'included, and traces no dollar received to a dollar spent. Spending by outside groups is a separate '
                     'record. Source: Federal Election Commission, current '
                     f'campaigns for House and Senate file, 2023 to 2024 cycle.\n{ADDRESS}/charts/house-campaign-money '
                     '(Illustrative)'),
        },
    },
    'A34': {
        'post': S95['spec']['card']['post'],
        'alt': _A34_ALT,
        'alt_short': _A34_SHORT,
        'view_alts': {'feed': 'The prison rates card in Instagram’s feed at a 390 px phone width, with the post’s words and '
                              'Instagram’s own parts as labeled boxes: ' + _A34_ALT},
    },
    'A35': {
        'kicker': _A35_KICKER,
        'headline': _A35_HEAD,
        'slides': [{'name': s['name'], 'date': s['date'], 'what': s['what'], 'head': s['head']} for s in _A35_STEPS],
        'finding': _A35_FINDING,
        'source': _A35_SOURCE,
        'record': _A35_RECORD,
        'never': _A35_NEVER,
        'place': '{n} of {total}',      # Apply 2 (FE9-12): one form across the series
        'square_place': '{n} of {total}',
        'step_place': 'Step {n}',      # CD-S6: the slide's place is its one counter
        'step_line': 'Step {n} · {name} · {date}',      # Apply 2 (FE4-12): the step's name stands in the line under the head
        'do_label': DO_LABEL,
        'step': _A35_STEP,      # Apply 2 (B08): the last slide's one step
        'alt': _A35_FULL['slide-1'],
        'alt_short': _A35_SHORT['slide-1'],
        'view_alts': {**_A35_FULL,
                      'x-grid': 'X’s four-picture post as a two by two grid, each square cut to its centered 2:1 band, '
                                'our assumption: each cell keeps the tracker row, with steps 1, 4, 5 and 6 done and steps '
                                '2 and 3 never happened, and the step’s name, number, date and what happened.'},
        'view_alts_short': _A35_SHORT,
        'tags': {'x-grid': 'Each square cut to 2:1 in X’s grid: ' + _EST},
        # Apply 2 (DR-477 row 7, B08, Rule 23.3): the short title once, as the law's own; S62's first note word for word;
        # the series' one step last, inside Threads' 500 characters
        'post': ('S. 146, titled the TAKE IT DOWN Act, went from introduction to law in four months, after the Senate took '
                 'it from committee and passed it with no senator objecting. ' + S62['spec']['notes'][0]
                 + ' Source: Library of Congress, Congress.gov, S. 146, actions, January 16 to May 19, 2025. ' + _A35_STEP),
        # AL13b-2 (chat 14b, the editor): X's four-picture post (x-1 to x-4) takes words of its own inside X's 280: the
        # finding and its source's publisher, title and period in 256 characters or fewer, then the link on its own line,
        # which X counts as 23 (Rule 23.3; check_limits())
        'x_post': ('S. 146, titled the TAKE IT DOWN Act, went from introduction to law in four months. Source: Library of '
                   'Congress, Congress.gov, S. 146, actions, January 16 to May 19, 2025. See how your representative voted on '
                   f'{STEPS["house"]}, at Congress.gov.\n{ADDRESS}/charts/take-it-down-act (Illustrative)'),      # the editor's RB4: the step names its place
    },
    'A36': {
        'kicker': ['Explainer', ' · Prisons'],
        'headline': _STORY_HEAD,
        'counts': _STORY_COUNT,
        'figures': _STORY_LINES,
        'view_alts': {'story': f'Explainer · Prisons. {" ".join(_STORY_HEAD)} {_STORY_COUNT}: {_STORY_LINES[0][0]} in '
                               f'{_STORY_LINES[0][1]}, {_STORY_LINES[1][0]} in {_STORY_LINES[1][1]}. Every state’s rate: '
                               'Bureau of Justice Statistics, Prisoners in 2023, Table 7. States count prisoners in different '
                               'ways. Oath & Action.'},  # DR-386 (W5b); R24
    },
    'A37': {
        'post': _A37_POST,
        'link_words': 'Our chart page on business applications',
        'card_kicker': _A37_KICKER,
        'card_headline': _A37_HEAD,
        'card_alt': f'{_A37_KICKER[0]}, {_A37_KICKER[1]}: {_A37_HEAD[0]} {_A37_HEAD[1]} Oath & Action.',
        # R-9 (turn 5): the share image's short alt, S24's finding as its title gives it, read
        'card_alt_short': (S24['title'].split(' and most in Wyoming')[0] + ': the share image of our chart page on business '
                           'applications.'),
        'view_alts': {
            'x-card': 'A post linking to our chart page on business applications, as X’s large card draws it, cut to '
                      f'2:1: the post’s words, then the page’s share image, “{_A37_KICKER[0]} · {_A37_KICKER[1]}” over '
                      f'“{_A37_HEAD[0]} {_A37_HEAD[1]}”, the address labeled Illustrative and X’s buttons as a labeled '
                      'box.',
            'threads-card': 'A post linking to our chart page on business applications, as Threads draws its link '
                            f'preview, whole: the post’s words, then the page’s share image, “{_A37_KICKER[0]} · '
                            f'{_A37_KICKER[1]}” over “{_A37_HEAD[0]} {_A37_HEAD[1]}”, the address labeled Illustrative '
                            'and Threads’ buttons as a labeled box.',
            'linkedin-card': 'A post linking to our chart page on business applications, as LinkedIn draws its link '
                             'preview, whole at 1.91:1, at 552 px and at 390 px: the post’s words, then the page’s share '
                             f'image, “{_A37_KICKER[0]} · {_A37_KICKER[1]}” over “{_A37_HEAD[0]} {_A37_HEAD[1]}”, then '
                             'LinkedIn’s title line and domain and its buttons as labeled boxes.',
        },
        'tags': {'x-card': 'The card cut to 2:1 at X’s column, 506 px: ' + _EST,
                 'threads-card': 'The card whole at 537.5 px, the landscape width ' + FRAME['measured'] + '; that Threads '
                                 'draws a link card so: ' + _EST,
                 'linkedin-card': 'The card whole at 1.91:1, at 552 px and 390 px: ' + _EST},
        # chat 14 (DD-4d, Rule 23.24): the link post on LinkedIn, the link alone with its words, the address last
        'linkedin': {
            'post': (_A37_FINDING + ' Each application is a filing for a tax ID; many never hire. Source: U.S. Census '
                     'Bureau, Business Formation Statistics, 2019 and 2025, September 2026 release.'
                     + f'\n{ADDRESS}/charts/business-applications-by-state (Illustrative)'),
        },
    },
    # chat 14, the editor (DD-4a to DD-4f, AL-53 to AL-71, DL14-1 to DL14-12, SO-8 to SO-12; Engineer V's EV-C3 and R-V4)
    # A38: the video's frames. The video is planned and its script is ours (Illustrative); every figure is S04's, read above.
    'A38': {
        'question': _QUESTION,
        'step': f'Comment on the {STEP["survey"]} by {STEP["closes"]}.',
        'name_plate': _NAME_PLATE,
        'placeholder': {'landscape': ['Placeholder', 'Dustin Cathcart on camera, from the chest up', '16:9, the whole frame'],
                        'vertical': ['Placeholder', 'Dustin Cathcart on camera, from the chest up', '9:16, the whole frame']},
        # Apply 2, B32 (the main session's ruling of December 10, 2026; the design director's Spec 9.2; the editor's M39 as
        # corrected by the research lead's T3): the upright frame's short line, the publisher, the supplement and its
        # table, and the period, on three lines; the build checks each phrase against S04's whole line
        'source_short': phrases_in('Source: U.S. Census Bureau, Voting and Registration Supplement, Table A-1, November 2020 '
                                   'and 2024.', S04['source'], 'A38 source_short'),
        # Apply 2, B07 (FE7-05, the editor's repair P-1; the research lead's F2, row 2.2): the end frame's line that names
        # where to act, two runs that each stay whole on a line
        'place': ['Go to Regulations.gov,', f'docket {STEP["docket"]}.'],
        # Apply 2, B32 (FE4-04, FE3-13, FE7-02, FE7-07, FE10-08, FE10-09; DR-466): the script trimmed to 172 spoken words
        # in 65 seconds, and a cue list for each cut, the editor's set 3 as final at 17:11 UTC. Apply 3 (DR-487, which
        # changes DR-466's 65 seconds by name; the editor's V1): the voice says the end frame's place line whole, the
        # docket number included, so the script holds 183 spoken words in 69 seconds; every cue before 0:59.5 keeps its
        # times and words, and the place line is one cue of two lines in both cuts. The upright cut: two lines
        # of 26 characters or fewer. Each cue runs 1 to 7 seconds at 20 characters a second or fewer and stays up 0.3
        # seconds or longer for each spoken word; the kit checks every figure, and that both lists say the same words
        'cues': _cue_list([
            (0.0, 1.7, 'Dustin Cathcart:', 'Which age groups', 'title'),
            (1.7, 3.2, 'reported voting in 2024?', None, 'title'),
            (3.2, 4.4, 'The Census Bureau asks', None, 'host'),
            (4.4, 6.5, 'a sample of citizens', 'whether they voted', 'host'),
            (6.5, 8.0, 'after each', 'federal election.', 'host'),
            (8.0, 9.9, 'Citizens 18 to 24', 'reported voting', 'chart'),
            (9.9, 11.4, f'at {_Y24} percent,', None, 'chart'),
            (11.4, 13.8, f'down {_D24} points', 'from 2020.', 'chart'),
            (13.8, 16.3, 'Those 65 and over', 'stayed near 75 percent.', 'chart'),
            (16.3, 18.4, 'So the gap', 'between the youngest', 'chart'),
            (18.4, 21.3, 'and the oldest', f'grew from {_GAP_2020} points to {GAP_2024}.', 'chart'),
            (21.3, 24.4, 'Citizens 25 to 44', f'fell {_D44} points,', 'chart'),
            (24.4, 27.0, f'to {_Y44} percent.', None, 'chart'),
            (27.0, 30.2, 'Those 45 to 64', f'fell {_D64} point,', 'chart'),
            (30.2, 32.3, 'too close to call.', None, 'chart'),
            (32.3, 36.0, 'Too close to call means', 'at our margin of error,', 'chart'),
            (36.0, 39.3, 'and no clear change', 'means inside it.', 'chart'),
            (39.3, 42.6, 'The figures are', 'the Bureau’s Table A-1,', 'chart'),
            (42.6, 45.1, 'November 2020 and 2024.', None, 'chart'),
            (45.1, 46.6, 'Surveys often show', None, 'chart'),
            (46.6, 48.5, 'more voting', 'than ballots do.', 'chart'),
            (50.0, 51.6, 'The Bureau', 'is taking comments', 'host'),
            (51.6, 52.8, 'on another survey,', None, 'host'),
            (52.8, 54.4, 'one that reports', 'every year', 'host'),
            (54.4, 56.0, 'on jobs, housing', 'and schooling.', 'host'),
            (56.0, 58.1, 'Comment on the American', 'Community Survey', 'end'),
            (58.1, 59.6, f'by {STEP["closes"]}.', None, 'end'),
            (59.6, 65.5, 'Go to Regulations.gov,', f'docket {STEP["docket"]}.', 'end'),
            # the locked line whole in one cue (H01), its two lines broken after "answers" as the end frame breaks it
            (65.5, 69.0, 'A country that answers', 'to its people.', 'end'),
        ]),
        # the wide cut's own list: two lines of 42 characters or fewer, the limit in Netflix's Timed Text Style Guide
        'cues_landscape': _cue_list([
            (0.0, 3.0, 'Dustin Cathcart: Which age groups', 'reported voting in 2024?', 'title'),
            (3.0, 5.5, 'The Census Bureau asks', 'a sample of citizens', 'host'),
            (5.5, 8.0, 'whether they voted', 'after each federal election.', 'host'),
            (8.0, 11.4, 'Citizens 18 to 24', f'reported voting at {_Y24} percent,', 'chart'),
            (11.4, 13.8, f'down {_D24} points from 2020.', None, 'chart'),
            (13.8, 16.3, 'Those 65 and over', 'stayed near 75 percent.', 'chart'),
            (16.3, 21.3, 'So the gap between the youngest', f'and the oldest grew from {_GAP_2020} points to {GAP_2024}.', 'chart'),
            (21.3, 27.0, f'Citizens 25 to 44 fell {_D44} points,', f'to {_Y44} percent.', 'chart'),
            (27.0, 32.3, f'Those 45 to 64 fell {_D64} point,', 'too close to call.', 'chart'),
            (32.3, 36.0, 'Too close to call means', 'at our margin of error,', 'chart'),
            (36.0, 39.3, 'and no clear change', 'means inside it.', 'chart'),
            (39.3, 45.1, 'The figures are the Bureau’s Table A-1,', 'November 2020 and 2024.', 'chart'),
            (45.1, 48.5, 'Surveys often show more voting', 'than ballots do.', 'chart'),
            (50.0, 53.0, 'The Bureau is taking comments', 'on another survey,', 'host'),
            (53.0, 56.0, 'one that reports every year', 'on jobs, housing and schooling.', 'host'),
            (56.0, 59.5, f'Comment on the {STEP["survey"]}', f'by {STEP["closes"]}.', 'end'),
            (59.5, 65.5, 'Go to Regulations.gov,', f'docket {STEP["docket"]}.', 'end'),
            (65.5, 69.0, 'A country that answers', 'to its people.', 'end'),
        ]),
        # each frame shows the cue its own cut holds at its moment; the chart frames' alts are set under this table (they
        # were the kit's, built from the words it draws, until the frames took a build state). Apply 2: the captions follow the two lists, and the end frames' alts are the editor's M31
        'frames': {
            '1920-title': {'time': '0:00', 'caption': ['Dustin Cathcart: Which age groups', 'reported voting in 2024?'],
                           'alt': ('The video’s title frame at 0:00, 1,920 by 1,080 px, on Newsprint: the L8 monogram at its top '
                                   f'right; the question “{_QUESTION}” in large type; and on a Charcoal band at its foot, the '
                                   'player’s closed captions, drawn to show where they land: “Dustin Cathcart: Which age '
                                   'groups reported voting in 2024?”.')},
            '1080-title': {'time': '0:00', 'caption': ['Dustin Cathcart:', 'Which age groups'],
                           # DR-392: an upright frame carries no L8 (DR-382)
                           'alt': ('The video’s title frame at 0:00, an upright frame 1,080 by 1,920 px, on Newsprint: '
                                   f'the question “{_QUESTION}” in large type; and under it a '
                                   'Charcoal band with the app’s closed captions, drawn to show where they land: “Dustin '
                                   'Cathcart: Which age groups”.')},
            '1920-s04': {'time': '0:08', 'caption': ['Citizens 18 to 24', f'reported voting at {_Y24} percent,']},
            '1080-s04-whole': {'time': '0:08', 'caption': ['Citizens 18 to 24', 'reported voting']},
            '1080-s04-short': {'time': '0:08', 'caption': ['Citizens 18 to 24', 'reported voting']},
            '1920-host': {'time': '0:03', 'caption': ['The Census Bureau asks', 'a sample of citizens'],
                          'alt': ('A still from the video at 0:03, 1,920 by 1,080 px. A placeholder with corner crop marks '
                                  'fills the picture and reads “Placeholder”, “Dustin Cathcart on camera, from the chest up” '
                                  'and “16:9, the whole frame”. The L8 monogram sits at the top right. A Newsprint name plate '
                                  f'reads “{_PLATE}”, and a Charcoal band fitted to its lines holds '
                                  'the player’s closed captions: “The Census Bureau asks a sample of citizens”.')},
            '1080-host': {'time': '0:03', 'caption': ['The Census Bureau asks'],
                          'alt': ('A still from the video at 0:03, an upright frame 1,080 by 1,920 px. A placeholder with '
                                  'corner crop marks fills the picture and reads “Placeholder”, “Dustin Cathcart on camera, '
                                  'from the chest up” and “9:16, the whole frame”. A '
                                  f'Newsprint name plate reads “{_PLATE}” in three lines, and a '
                                  'Charcoal band fitted to its line holds the app’s closed captions: “The Census Bureau '
                                  'asks”.')},
            '1920-end': {'time': '1:00', 'caption': ['Go to Regulations.gov,', f'docket {STEP["docket"]}.'],
                         'alt': ('The video’s end frame at 1:00, 1,920 by 1,080 px, on Newsprint: the L8 monogram at its top '
                                 f'right; at the left the step “Comment on the {STEP["survey"]} by {STEP["closes"]}.” in large '
                                 f'type, under it the place line “Go to Regulations.gov, docket {STEP["docket"]}.”, and under '
                                 f'that the tagline “{TAGLINE}”; on a Charcoal band at its foot, the player’s '
                                 f'closed captions: “Go to Regulations.gov, docket {STEP["docket"]}.”. The right part stays empty for YouTube’s end '
                                 'screen.')},
            '1080-end': {'time': '1:00', 'caption': ['Go to Regulations.gov,', f'docket {STEP["docket"]}.'],
                         'alt': ('The video’s end frame at 1:00, an upright frame 1,080 by 1,920 px, on Newsprint: '
                                 f'the step “Comment on the {STEP["survey"]} by {STEP["closes"]}.” '
                                 f'in large type, under it the place line “Go to Regulations.gov, docket {STEP["docket"]}.” on '
                                 f'two lines, and the tagline “{TAGLINE}”; under them a Charcoal band with the Oath & Action '
                                 f'wordmark and the app’s closed captions: “Go to Regulations.gov, docket {STEP["docket"]}.”.')},
        },
        'transcript': {
            'title': _QUESTION,
            'date': 'December 2026 (Illustrative)',
            'finding': (f'Citizens 18 to 24 reported voting at {_Y24} percent in 2024, down {_D24} points from 2020, in '
                        'the Census Bureau’s survey.'),
            'table_link': f'https://{ADDRESS}/charts/reported-voting-by-age#table',
            'table_words': 'The table behind the chart of reported voting by age, 2020 and 2024',
            # CE3 and ST-3: the label under the transcript's title, and the caption files' NOTE block (the engineer's)
            'illustrative': ('The video is not yet made, so its script is Illustrative. Every figure in it is real and '
                             'sourced.'),
            # RP2: what plays where no one speaks
            # DR-390: the run on S04's labels fills the pause at 0:27
            # Apply 2 (the editor's set 3): one pause in the trimmed script; the end frame follows the host's last word
            'pauses': [{'at': '0:48', 'words': 'No speech for a second and a half; the chart stays on screen.'}],
            # AL14-7: the transcript's last paragraph, whole, in place of "The step: " and the end frame's short step
            'step': _STEP_WAY,
            # AL-59 and AL-73: an "On screen" line for every word a frame shows that nobody says, at its time, with S04's
            # whole source line word for word from s04.json at 0:08 and the table's link beside it (the data lead, SO-8)
            'on_screen': [
                {'at': '0:00', 'words': 'The Oath & Action monogram at the top right of every landscape frame.'},  # DR-392
                {'at': '0:03', 'words': f'The name plate: {_PLATE}.'},
                # Apply 2 (the editor's M42): the question over the wide chart, and the end frame's place line and wordmark.
                # Apply 3 (DR-487; the editor's V5): the voice now says the place line, so the line at 0:56 keeps the wordmark alone
                {'at': '0:08', 'words': f'Above the chart on the wide frame, the video’s question: {_QUESTION}'},
                {'at': '0:08', 'words': ('The chart of reported voting by age, 2020 and 2024, as our chart kit draws it '
                                         + _S04_SCALE.replace('the scale runs from', 'on a scale from') + ': '
                                         + _S04_LABELS + '. Under it, its source line: “' + S04['source'] + '”'),
                 'link': 'table'},
                {'at': '0:56', 'words': 'On the upright end frame, the Oath & Action wordmark.'},
            ],
        },
        # DQ-4: each overlay layer's words in the live legend, with its figures and basis
        'legend': {
            'title_safe': ('The safe area: 96 px in from each side and 54 px from the top and foot, the graphics-safe area '
                           'of EBU R 95, the broadcast standard.'),
            'caption_zone_landscape': 'The caption zone, x 96 to 1,824, y 848 to 972, for the player’s captions alone.',
            'controls': 'The player’s controls, y 972 to 1,080: our estimate.',
            'watermark': 'YouTube’s watermark, x 1,632 to 1,824, y 780 to 972: our estimate.',
            # AX-11 (turn 5): the same box on the end frame, numbered with its kin
            'watermark_end': ('YouTube’s watermark, x 1,632 to 1,824, y 780 to 972, hidden while the end screen shows: our '
                              'estimate.'),
            'end_screen': ('The part we keep for YouTube’s end screen, x 1,152 to 1,824, y 54 to 824: our choice, since YouTube '
                           'lets a creator place its elements anywhere.'),
            'shared_safe': ('The safe area: 288 px from the top, 672 px from the foot, 120 px from the left and 192 px '
                            'from the right, the largest margin YouTube, TikTok or Instagram publishes for each side of a '
                            'vertical video ad, which we use for organic posts.'),
            'tiktok_buttons': 'TikTok’s buttons, x 780 to 960 from y 840.',
            'caption_zone_vertical': 'The caption zone, x 120 to 780, y 1,128 to 1,248, for the app’s captions alone.',
        },
        'switch': 'Show the safe areas',
    },
    # A39: YouTube. The video's title and both pictures' words are A38's question.
    'A39': {
        'measured': 'measured December 1, 2026',
        'channel_description': (TAGLINE + ' We explain how a decision is made and give you a practical way to take part. '
                                'Each video answers one question from the public record, names its source and links its '
                                'transcript.'),
        'video_title': _QUESTION,
        'video_description': (
            f'{_QUESTION} {S04["title"]} Citizens 18 to 24 reported voting at {_Y24} percent in 2024, down {_D24} points from 2020. '
            'Source: U.S. Census Bureau, Current Population Survey Voting and Registration Supplement, November 2020 and '
            f'2024.\nRead the transcript: {ADDRESS}/video/which-age-groups-reported-voting-in-2024 (Illustrative)\n\n'
            'These rates are what people told a Census survey, which runs higher than counted ballots.\n\n'
            f'{S04["source"]}\n\n' + _STEP_WAY),
        'view_alts': {
            'banner': ('YouTube’s channel banner, 2,560 by 1,440 px, on Newsprint: the tagline “' + TAGLINE + '” '
                       'right-aligned in two lines in the middle band, over a thin Charcoal strip, and the rest of the '
                       'file empty.'),
            'banner-devices': ('The banner’s middle band as YouTube’s web pages draw it, at true size: 1,070 by 172.5 px at '
                               'a 1,440 px window, 856 by 138 at 1,024 and 374 by 60.3 at 390, the tagline “' + TAGLINE
                               + '” whole in each.'),
            'channel-1440': ('Oath & Action’s YouTube channel at a 1440 px window, as we drew it: the banner’s middle band '
                             'in a rounded box across the top with the tagline at its right; under it the B avatar in a '
                             '160 px circle; the name typed by YouTube, the handle labeled Illustrative and the '
                             'description’s first line, the tagline; YouTube’s buttons and tabs as labeled boxes; then '
                             'our thumbnail in YouTube’s grid, its size our estimate.'),
            'channel-390': ('Oath & Action’s YouTube channel at a 390 px window, as we drew it: the banner’s middle band '
                            'across the screen with the tagline at its right; under it the B avatar in a 72 px circle; '
                            'the name typed by YouTube, the handle labeled Illustrative and the tagline; YouTube’s '
                            'buttons and tabs as labeled boxes; then our thumbnail, its size our estimate.'),
            'thumbnail': (f'A Newsprint thumbnail, 3,840 by 2,160 px, with the question “{_QUESTION}” in large type over a '
                          'Charcoal band at the foot, which holds the Oath & Action wordmark at its left.'),
            'thumbnail-feed-360': (f'The thumbnail 360 px wide, as a phone’s feed draws it, with the title “{_QUESTION}” '
                                   'and our channel’s name typed under it by YouTube.'),
            'shorts-cover': (f'A tall Newsprint cover, 2,160 by 3,840 px, with the question “{_QUESTION}” in large type '
                             'over a Charcoal band at the foot.'),
            'shorts-cover-4x5': f'The Shorts cover cut to 4:5, as we read YouTube’s lists, with “{_QUESTION}” whole.',
        },
        'tags': {'devices-1070': 'At a 1,440 px window and wider, drawn 1,070 by 172.5 px: measured December 1, 2026',
                 'devices-856': 'At a 1,024 px window, drawn 856 by 138 px: measured December 1, 2026',
                 'devices-374': 'At a 390 px window, drawn 374 by 60.3 px: measured December 1, 2026',
                 'grid': 'The thumbnail’s size in YouTube’s grid: ' + _EST,
                 'feed': 'The title’s and the channel line’s sizes: ' + _EST},
        'legend': {
            'safe': ('YouTube’s safe area, which YouTube states as 1,235 by 338 px on its 2,048 px minimum and we scale to '
                     '1,544 by 423 px at the file’s center.'),
            'band': 'The band every web window shows, y 514 to 926 across the whole width: measured December 1, 2026.',
            'words': 'The word box, where the safe area and the band meet.',
            'title_safe': 'The safe area, 192 px from each side and 108 px from the top and foot of the 3,840 px file.',
            'thumb_band': 'The Charcoal band, 496 px, under YouTube’s length and progress bar.',
            'kept_clear': 'Kept clear: the lower right 768 by 432 px, where YouTube prints the length: ' + _EST + '.',
            'shorts_band': 'The Charcoal band, the 1,080 px at the foot of the 3,840 px file.',
        },
    },
    # A40: TikTok, S20 in five photos (DL14-6); photo 1 and 2 print S20's own title, grade and drawing
    'A40': {
        # DF6 (chat 14b, the editor): the tagline, then one line on what we post, inside TikTok's 80 characters
        'profile': {'bio': {'tiktok': TAGLINE + ' Every post ends on a step to take.'}},
        # CD-M7 and CE1: photo 1 carries no kicker; its first line is S20's own evidence line (DL14-6), and a "Finding"
        # kicker breaks Rule 01.21. CR-10: a short headline with the figure, then S20's title in the reading style
        'headline': _A40_HEAD,
        'heads': _A40_HEADS,
        'chart_measure': _A40_MEASURE,
        'record': _A40_REC,
        'record_chart': _A40_REC_CHART,
        # Apply 2 (the design director's Spec 3.7): six lines at most; the qualifier on October 2025 stands whole on photo 4
        'source_short': _A40_SRC,
        # ST-7: photo 4 carries S20's note on the 2015 start beside the October gap, both word for word
        'notes': [_A40_BODY3, _A40_NOTE4],
        'place': '{n} of {total}',
        'step_head': _A40_STEP_HEAD,
        'step': _A40_STEP,
        'post_title': _S20_LEAD,
        # Rule 23.20's table prints each photo's words in the order the photo draws them, record lines included (CE2,
        # CD-M7); the description carries every one of them
        'photos': [
            [f'{S20["label"]} · {S20["grade"]}', _A40_HEAD, S20['title'], _A40_REC, '1 of 5'],
            [f'{S20["label"]} · {_A40_MEASURE}', f'{_S20_FROM} and {_S20_TO}', _S20_CHART, _A40_REC_CHART, '2 of 5'],
            [_A40_HEADS['photo-3'], _A40_BODY3, _A40_REC, '3 of 5'],
            [_A40_HEADS['photo-4'], _A40_NOTE4, _A40_REC, '4 of 5'],
            [_A40_STEP_HEAD, _A40_STEP, _A40_SRC, '5 of 5'],
        ],
        'post_description': '\n\n'.join([
            f'Photo 1 of 5. {S20["label"]} · {S20["grade"]}. {_A40_HEAD} {S20["title"]} {_A40_REC}.',
            f'Photo 2 of 5. {S20["label"]} · {_A40_MEASURE}, {_S20_FROM} and {_S20_TO}: {_S20_CHART}. {_A40_REC_CHART}.',
            f'Photo 3 of 5. {_A40_HEADS["photo-3"]} {S20["spec"]["notes"][0]} {_A40_REC}.',
            f'Photo 4 of 5. {_A40_HEADS["photo-4"]} {_A40_NOTE4} {_A40_REC}.',
            (f'Photo 5 of 5. {_A40_STEP_HEAD} {_A40_STEP} In the email’s subject line, name the American Community Survey '
             f'and the Puerto Rico Community Survey. {S20["source"]}'),
            'The chart and its table are on our site, linked from our profile.']),
        'alt_short': {'photo-1': S20['title'], 'photo-2': f'A slope chart of the homeownership rate by age, {_S20_FROM} and '
                                                         f'{_S20_TO}: {_S20_CHART}.',
                      'photo-3': f'{_A40_HEADS["photo-3"]} {_A40_BODY3}', 'photo-4': _A40_NOTE4,
                      'photo-5': f'The step: comment on the {STEP["survey"]}, another {STEP["agency"]} survey, by '
                                 f'{STEP["closes"]}. Then the source line.'},
        'view_alts': {
            'photo-2-app-390': ('The chart’s photo full screen on a 390 px phone in TikTok, with TikTok’s buttons and its '
                                'caption drawn as labeled boxes over the right edge and the Charcoal band, and every word of '
                                'the photo clear of them.'),
        },
        'tags': {'profile': ('The avatar’s circle and place: measured December 1, 2026 on TikTok’s web page at a 390 px '
                             'window; the grid’s 3:4 cut: ' + _EST)},
        'legend': {
            'safe': ('TikTok’s safe area: 120 px from each side, 240 px from the top and 660 px from the foot, from '
                     'TikTok’s in-feed ad template, which we use for organic posts.'),
            'buttons': 'TikTok’s buttons, x 780 to 960 from y 840.',
            'bottom': 'The bottom 660 px, where TikTok prints its caption and its own words, with our band under them.',
        },
    },
    # A41: LinkedIn's company page and the founder's profile (P4-1)
    'A41': {
        'company': {'name': 'Oath & Action', 'tagline_field': TAGLINE,
                    'about': ('Our mission: “Help people understand and improve the rules that shape their lives.” We’ll '
                              'explain the rules and track what happens to them. When a decision is coming, we’ll connect '
                              'you with the people making it, so you can act in time.')},
        'personal': {'name': 'Dustin Cathcart', 'headline': 'Founder and Editor, Oath & Action',
                     'placeholder': ['Placeholder', 'Dustin Cathcart’s photograph']},
        'view_alts': {
            'company-cover': ('LinkedIn’s company cover, 1,512 by 256 px, on Newsprint: the tagline “' + TAGLINE + '” in '
                              'two lines at the right, over a thin Charcoal strip, and the lower left kept clear for the '
                              'logo.'),
            'personal-cover': ('LinkedIn’s profile cover, 1,584 by 396 px, on Newsprint: the tagline “' + TAGLINE + '” in '
                               'two lines at the right, over a Charcoal strip, and the lower left kept clear for the '
                               'photograph.'),
        },
        'tags': {'company-1440': 'The cover, the logo and their places: measured December 1, 2026; the column’s parts: ' + _EST,
                 'company-390': 'The cover, the logo and their places: measured December 1, 2026; the column’s parts: ' + _EST,
                 'personal-1440': 'Every place and size here: ' + _EST,
                 'personal-390': 'Every place and size here: ' + _EST},
        'legend': {
            'footprint': 'The logo’s footprint, x 55 to 564, y 111 to 256: measured December 1, 2026 at 1440 and 390 px windows.',
            'trim': 'About 9 px LinkedIn trims at each side: measured.',
            'lower_right': 'The lower right, which LinkedIn asks page owners to keep free of key details.',
            'photo': ('The photograph’s box, x 0 to 600, y 180 to 396: ' + _EST + ', since a personal profile would not '
                      'open to us.'),
        },
    },
    # A43: LinkedIn's document, a tagged PDF of S18 (DL14-8, AL-67, AL-68); figures, labels and lines are S18's own
    'A43': {
        'title': 'Household income by fifth of households, 2025',
        'kicker': ['Explainer', ' · Household income'],
        'headline': ['Household income', 'by fifth, 2025.'],
        'pages': [{'heading': ''}, {'heading': 'Each fifth’s share of income, 2025'}, {'heading': 'What the shares count'},
                  {'heading': S18['spec']['table']['caption']}, {'heading': 'Source'},
                  {'heading': DO_LABEL}],
        # Apply 2 (B08; the design director's Spec 3.5; F2): page 6 opens with the step, on the piece's own survey, and the
        # tagline closes it as the sign-off
        'step': f'Comment on the {STEP["survey"]} by {STEP["closes"]}.',
        'step_how': ('The Census Bureau is taking comments on this survey’s questions. Email '
                     f'{STEP["email"]}, or go to Regulations.gov, docket {STEP["docket"]}.'),
        'record': phrases_in('Record: Census Bureau, American Community Survey, 2025', S18['source'], 'A43 record'),
        'place': '{n} of {total}',
        'site': ['The chart, its table and this document as a web page:', f'{ADDRESS}/charts/household-income-by-fifth',
                 FRAME['illustrative']],
        'alt_short': 'Household income by fifth of households, 2025: ' + S18['title'],
        # AL-68: the title, the finding, the source's three parts, the pages, and the link to the same document last
        'post': (S18['title'] + ' The figures count money income before taxes and leave out noncash benefits such as '
                 'food aid. Source: U.S. Census Bureau, American Community Survey 1-year estimates, Table B19082, 2025.\n\n'
                 'Six pages step through the finding, the chart, what the shares count, the table, the source and one step. '
                 f'The Census Bureau is taking comments on this survey, the {STEP["survey"]}, until {STEP["closes"]}: email '
                 f'{STEP["email"]} or go to Regulations.gov, docket {STEP["docket"]}.\n\n'
                 f'The same document as a tagged PDF and a web page:\n{ADDRESS}/charts/household-income-by-fifth '
                 '(Illustrative)'),
        'legend': {'margin': 'The margin, 64 px on every side.',
                   'band': 'The Charcoal band, 224 px, holding our wordmark, the page’s place and the sign-off.'},
    },
}

# R-5 with AL13b-2 (turn 5): X's four-picture post draws the name, the handle and the post's words over its grid
# Apply 2, B32 (the main session's answer to Engineer M's row EM2-2, December 10, 2026): a frame draws the chart as it
# stands at the frame's own time, so A38's two chart frames at 0:08 show one row built, as the storyboard's 0:08 cell
# does. Their alts take the editor's form for that state (M44, signed for the storyboard's frame in chapter 16), with
# each figure read from S04's rows. The joining is Engineer M's, for the editor to read (Engineer M's notes, Requests).
if 'from 40 to 80 percent' not in _S04_SCALE:
    stop('s04.json', 'the scale is no longer 40 to 80 percent, which the chart frames’ alts name')
_R20 = {a: _f1(_S04_RATES_2020[a]) for a in S04['spec']['where']['age_group']}
_S04_BUILT_1 = ('reported voting by age group on a scale from 40 to 80 percent, as the voice has built it so far: 18 to '
                f'24, an open dot at {_R20["18_to_24"]} for 2020 and a solid dot at {_Y24} for 2024, down {_D24} points; '
                f'and the open dot for 2020 alone at {_R20["25_to_44"]} for 25 to 44, {_R20["45_to_64"]} for 45 to 64 and '
                f'{_R20["65_and_over"]} for 65 and over')
_A38F = PAGES['A38']['frames']
_A38F['1920-s04']['alt'] = (
    'A still from the video at 0:08, 1,920 by 1,080 px, with the L8 monogram at its top right. Above the chart, the '
    f'video’s question reads “{_QUESTION}” Chart S04 shows {_S04_BUILT_1}. Under the chart, its source line reads '
    f'“{S04["source"]}” On a Charcoal band at its foot, the player’s closed captions, drawn to show where they land: '
    f'“{" ".join(_A38F["1920-s04"]["caption"])}”.')
_A38F['1080-s04-short']['alt'] = (
    'A still from the video at 0:08, an upright frame 1,080 by 1,920 px. '
    f'Chart S04 shows {_S04_BUILT_1}. Under the chart, a Charcoal band holds a short source line and then the app’s '
    'closed captions, drawn to show where they land. The short source line reads '
    f'“{PAGES["A38"]["source_short"]}” The captions read “{" ".join(_A38F["1080-s04-short"]["caption"])}”.')

# Apply 2, B32 (the editor's M52, December 10, 2026): an alt for each build-state frame of each cut, by the count of rows
# built. Each clause follows "Chart S04 shows" in M44's form, rows in the chart's order, each figure read from S04's
# rows; the whole chart takes the chart's own alt, as the chart kit's spec holds it. The frame's time, size, question
# and source line go round the clause as in the captioned frames' alts; {at} is the time the kit reads from the cue
# list. A state frame draws no caption, so its alt names none (Engineer M's joining of the editor's sentences).
if 'No clear change' not in _ROWW['65_and_over']:
    stop('s04.json', 'the 65 and over row no longer reads “No clear change”, which the build states’ alts say')
_R24 = {a: _f1(_S04_RATES[a]) for a in S04['spec']['where']['age_group']}
_B_HEAD = 'reported voting by age group on a scale from 40 to 80 percent, '
_B_FIRST = (f'18 to 24, an open dot at {_R20["18_to_24"]} for 2020 and a solid dot at {_R24["18_to_24"]} for 2024, down '
            f'{_D24} points')
# the research lead's U1: the row's label whole, as the frame prints it ("No clear change (+0.2)"), read from S04's row words
_B_OLD = (f'65 and over, {_R20["65_and_over"]} for 2020 and {_R24["65_and_over"]} for 2024, '
          + _ROWW['65_and_over'][0].lower() + _ROWW['65_and_over'][1:])
_S04_STATES = {
    '0': (_B_HEAD + f'before the voice has built a row: the open dot for 2020 alone at {_R20["18_to_24"]} for 18 to 24, '
          f'{_R20["25_to_44"]} for 25 to 44, {_R20["45_to_64"]} for 45 to 64 and {_R20["65_and_over"]} for 65 and over'),
    '1': _S04_BUILT_1,
    '2': (_B_HEAD + f'as the voice has built it so far: {_B_FIRST}; {_B_OLD}; and the open dot for 2020 alone at '
          f'{_R20["25_to_44"]} for 25 to 44 and {_R20["45_to_64"]} for 45 to 64'),
    '3': (_B_HEAD + f'as the voice has built it so far: {_B_FIRST}; 25 to 44, {_R20["25_to_44"]} for 2020 and '
          f'{_R24["25_to_44"]} for 2024, down {_D44} points; {_B_OLD}; and the open dot for 2020 alone at '
          f'{_R20["45_to_64"]} for 45 to 64'),
}
_WIDE_LEAD = ('A still from the video at {at}, 1,920 by 1,080 px, with the L8 monogram at its top right. Above the chart, '
              f'the video’s question reads “{_QUESTION}” ')
_WIDE_FOOT = f' Under the chart, its source line reads “{S04["source"]}”'
_TALL_LEAD = 'A still from the video at {at}, an upright frame 1,080 by 1,920 px. '
_TALL_FOOT = (' Under the chart, a Charcoal band holds a short source line. The short source line reads '
              f'“{PAGES["A38"]["source_short"]}”')
PAGES['A38']['build_alts'] = {
    'landscape': {**{n: _WIDE_LEAD + f'Chart S04 shows {c}.' + _WIDE_FOOT for n, c in _S04_STATES.items()},
                  '4': _WIDE_LEAD + S04['alt'] + _WIDE_FOOT},
    'vertical': {**{n: _TALL_LEAD + f'Chart S04 shows {c}.' + _TALL_FOOT for n, c in _S04_STATES.items()},
                 '4': _TALL_LEAD + S04['alt'] + _TALL_FOOT},
}


def a38_chart_state(time='0:08', cut='cues_landscape'):
    """How many rows of S04 the video has built at a time, read as the application kit reads it: a row is built from the
    second the first cue that names it starts, in the build order A38's content file holds."""
    order = json.loads((ROOT / 'work/build/app-kit/specs/a38-video-frames.json').read_text())['build_order']
    cats = S04['spec']['labels']['categories']
    m, sec = time.split(':')
    t = int(m) * 60 + int(sec)
    land = []
    for k in order:
        hit = [c['start'] for c in PAGES['A38'][cut] if cats[k] in (c.get('text') or ' '.join(c.get('lines', [])))]
        if not hit:
            stop('phase4_ch23_build.py', f'no cue of A38’s {cut} names the row {k}, so the chart’s build has no time for it')
        land.append(hit[0])
    return order, sum(1 for x in land if x <= t)


_XW, _, _XL = PAGES['A35']['x_post'].rpartition('\n')
PAGES['A35']['view_alts']['x-grid'] = (
    f'X’s four-picture post at X’s column, as we drew it: the name, {PROFILE["name"]}, typed by X; the handle {HANDLE}, '
    f'labeled Illustrative; the post’s words, “{_XW}”, and its link, {_XL.replace(" (Illustrative)", "")}, labeled '
    'Illustrative; then the four squares as a two by two grid, each cut to its centered 2:1 band, our assumption: each '
    'cell keeps the tracker row, with steps 1, 4, 5 and 6 done and steps 2 and 3 never happened, and the step’s name, '
    'number, date and what happened.')

# AX-1 (chat 14b, the editor): a frame that prints our estimate says so in its alt too, in the label's own words, so a reader
# who cannot see the picture never takes an estimate for a measure (1.1.1, AL-63). A31's label holds the card's height,
# which only the kit knows, and the kit's alts for A40's profile and A41's pages are the engineer's ("Words for")
for _app, _views, _tag in [('A30', ('profile-1440', 'profile-390'), 'profile'),
                           ('A32', ('profile-1440', 'profile-390'), 'profile'),
                           ('A35', ('x-grid',), 'x-grid'), ('A37', ('x-card',), 'x-card'),
                           ('A37', ('linkedin-card',), 'linkedin-card'), ('A39', ('thumbnail-feed-360',), 'feed')]:
    for _v in _views:
        PAGES[_app]['view_alts'][_v] = f"{PAGES[_app]['view_alts'][_v]} {PAGES[_app]['tags'][_tag]}."

# AL14-9 (turn 3, the engineer's request): the page PNGs' short alts
PAGES['A39'].setdefault('view_alts_short', {})['channel-1440'] = ('Oath & Action’s YouTube channel at a 1440 px window, as '
                                                                  'we drew it, with the tagline on its banner.')
PAGES['A41'].setdefault('view_alts_short', {}).update({
    'company-1440': 'Oath & Action’s LinkedIn company page at a 1440 px window, with the tagline on its cover.',
    'personal-1440': 'Dustin Cathcart’s LinkedIn profile at a 1440 px window, as we drew it, with the tagline on its cover.'})

# DR-378 (board 2, A8; W3): each note a frame shown below true size draws becomes a line under the frame, its own words
# with the period, in the order the frame draws them (the design director's contract L); a note that names no part gains
# the part's name before its words. The kit drops the note from the guide's frame alone, and every export keeps it.
_A39T, _A41T = PAGES['A39']['tags'], PAGES['A41']['tags']
PAGES['A39']['legend_lines'] = {
    'banner-devices': ['The web band ' + _A39T[k][0].lower() + _A39T[k][1:] + '.'
                       for k in ('devices-1070', 'devices-856', 'devices-374')],
    'channel-1440': [f'The channel’s name, {PROFILE["name"]}: typed by YouTube.', _A39T['grid'] + '.']}
PAGES['A41']['legend_lines'] = {
    'company-1440': [f'The page’s name, {PAGES["A41"]["company"]["name"]}: typed by LinkedIn.', _A41T['company-1440'] + '.'],
    'personal-1440': [f'The profile’s name, {PAGES["A41"]["personal"]["name"]}: typed by LinkedIn.',
                      _A41T['personal-1440'] + '.']}
# the main session's ruling on the design director's R1 (19:27 UTC): DR-378 reaches the three frames the brief left out;
# A33's and A37's frames each draw two posts, at 552 px and 390 px, left to right, each with LinkedIn's typed name
_NAME_IG = FRAME['instagram_name'][0].lower() + FRAME['instagram_name'][1:]
PAGES['A32']['legend_lines'] = {
    'profile-1440': [f'The profile’s name, {PROFILE["name"]}: {_NAME_IG}.', PAGES['A32']['tags']['profile'] + '.']}
# Apply 2, FE13-17 (register row A1-EC-3): one line names both widths. The kit's check L3d now lets one legend line
# serve the two notes that draw the same words (renderers/kit-frame.mjs)
_LI_POSTS = [f'The page’s name at 552 and 390 px, {PROFILE["name"]}: typed by LinkedIn.']
PAGES['A33']['legend_lines'] = {'linkedin-feed': list(_LI_POSTS)}
PAGES['A37']['legend_lines'] = {'linkedin-card': _LI_POSTS + [PAGES['A37']['tags']['linkedin-card'] + '.']}

R = {}

# ---- Group 1, what the three share
R['23.1'] = {
    'title': 'Use one avatar on every platform: B on the Charcoal tile, whole inside the circle or square each app cuts.',
    'rule': ['Upload ampersand B on the Charcoal tile, a full-bleed square at 1,080 px, to X, Threads, Instagram, YouTube and '
             'TikTok, the same file Substack takes as our logo, and use it as YouTube’s watermark, the small mark YouTube can '
             'show over a landscape video. YouTube’s profile picture takes the same drawing at 800 by 800 px, our upload size, '
             'and LinkedIn’s company logo takes it at 400 by 400 px, the size LinkedIn recommends. Each app cuts its own '
             'circle, or LinkedIn its square, and B stays inside it, so the one drawing reads at 32 px beside a post and at '
             '172 px on a profile.'],
    'why': 'A reader who meets us on seven platforms sees one mark. B alone stays readable at the small sizes a feed draws '
           'an avatar, where a lockup’s words would not.',
    'basis': 'Rules 03.7 and 04.7; the avatar our founder and editor approved on November 7, 2026; our measures '
             'of Threads’ avatar, November 25 and 28, 2026, of Substack’s logo, November 28, 2026, and of YouTube’s, '
             'TikTok’s and LinkedIn’s, December 1, 2026; YouTube Help and LinkedIn Help, read December 1, 2026',
    'specs': [('File', '1,080 by 1,080 px, B 58 percent of the tile’s height'),
              ('Circle', 'B’s corners 423 px from the center, inside the 540 px circle'),
              ('Threads', '84 px on a desktop profile, 64 px on a phone, 36 px beside a post (measured)'),
              ('Substack', '40 px with 8 px corners in a desktop header, 32 px on a phone (measured)'),
              ('YouTube', '160 px on a channel page at 1440 and 1024 px and 72 px at 390 px (measured); 98 px, the size '
                          'YouTube states; uploaded at 800 by 800 px'),
              ('Watermark', 'The 1,080 px file; YouTube shows it on landscape videos only and does not say where'),
              ('TikTok', '172 px on a profile at 1440 px and 140 px at 390 px (measured)'),
              ('LinkedIn', 'A square tile, 128 px on the company page, 64 px and 48 px in its lists (measured); uploaded at '
                           '400 by 400 px, opaque, so LinkedIn never sets it on White'),
              ('X and Instagram', 'Estimated, since neither profile page opened to a capture'),
              ('Smallest', 'At 32 px, B stands 18.6 px tall, over its 16 px minimum')],
    'builders': ['Upload the one file everywhere, and check it beside a post at the smallest size the app draws it.'],
    'correct_caption': 'The avatar cut to each app’s circle or LinkedIn’s square, at the sizes Threads, YouTube, TikTok '
                       'and LinkedIn draw it and the sizes we estimate for X and Instagram.',
    'correct_alt': 'Ampersand B on a Charcoal tile at 17 sizes: in circles for Threads, X, Instagram, YouTube and TikTok, '
                   'and as a square for LinkedIn.',
    'failure_caption': '<strong>Fails Rule 23.1.</strong> L8, the monogram, as an avatar: the circle cuts its O and its A, '
                       'and Rule 03.7 keeps L8 for squares where the name must show.',
    'failure_alt': 'The monogram L8 on a Charcoal square, with the dashed circle an app cuts drawn over it: the circle cuts off '
                   'its O and its A at both sides.',
}
R['23.2'] = {
    'title': 'Draw a post at 1,080 by 1,350 px, its words inside the 3:4 box and over the 36 px floor, signed off at 96 px.',
    'rule': ['Draw every card at 1,080 by 1,350 px, the size X, Threads and Instagram all show whole. Keep every word and '
             'mark inside the centered 3:4 box, 1,012 px wide, which Instagram’s grid may cut to. Set no word under 36 px, '
             'since a feed shows the card at about a third of its size, and sign off on the Charcoal foot band with our '
             'wordmark at its left and the lockmark at 96 px at its right.'],
    'why': 'One card posted whole on three platforms is one file to check. A feed draws it about 390 px wide, where 36 px '
           'words read at 13 px.',
    'basis': 'Rules 04.3, 06.3, 08.2 and 14.141; the platforms’ pages, read or searched November 25 and 28, 2026',
    'specs': [('Size', '1,080 by 1,350 px, 4:5'),
              ('Safe box', 'The centered 1,012 by 1,350 px'),
              ('Floor', '36 px; a headline 56 px bold or more, so a hinge headline’s B passes as large text'),
              ('Figure', 'The card’s largest type, 106 to 240 px, on one line'),
              ('Margin', '64 px'),
              ('Foot band', 'Charcoal, with our wordmark, a short source line and the 96 px sign-off'),
              ('Name', 'L1 in its Newsprint drawing with the red ampersand, at the band’s top left, 456 px wide or more, so '
                       'a 360 px feed still draws it at L1’s 152 px minimum'),
              ('Short source line', 'The publisher, the record, the period and the one qualification that matters, in '
                                    'three lines or fewer'),
              ('B on Newsprint', 'A 1 px Charcoal keyline inside the mark')],
    'builders': ['Check the card at 390 px wide, the size a phone’s feed draws it, before you post it.',
                 'To make a card for another finding, follow the application kit’s README, <code>work/build/app-kit/README.md</code>, section “A one-figure '
                 'card”, which names the content file’s keys, the command and both checks.'],
    'correct_caption': 'The one-figure cards for X and Threads, each at true size and in the 390 px feed a phone draws.',
    'correct_alt': 'Two Newsprint cards, each with a kicker, a two-line headline, a figure in the card’s largest type and '
                   'a Charcoal foot band with our wordmark, the source and the lockmark, shown large and in a phone’s feed.',
    'failure_caption': '<strong>Fails Rule 23.2.</strong> The source line sets at 24 px and runs to the card’s edge, '
                       'where the grid cuts it and a phone draws it at 9 px.',
    'failure_alt': ('The X card drawn whole, its source line set at 24 px across the band’s whole width, past the dashed '
                    '3:4 box at both sides.'),
}
R['23.3'] = {
    'title': 'Give every picture two alts, and carry its words again in the post.',
    'rule': ['Write a full alt, the text a screen reader reads in the picture’s place (Rule 16.7), giving every word on the picture in reading order and then what the drawing shows, in '
             '1,000 characters or fewer, and a short one in a sentence for a field with a lower limit. Put the finding and '
             'its source’s publisher, title and period in the post’s own words, inside each platform’s limit, with the '
             'link last on its own line. A series’ post adds its one step before the link, with its date where the '
             'record gives one.'],
    'why': 'A screen reader meets a picture only through its alt, and a reader who cannot see the card still needs the '
           'finding and where it came from.',
    'basis': 'Rules 14.141, 16.7 and 19.4; WCAG 2.2 success criterion 1.1.1; each platform’s pages, read or searched '
             'November 25 and 28, 2026',
    'specs': [('Full alt', 'Every word in reading order, then what the drawing shows; 1,000 characters or fewer'),
              ('Short alt', 'The headline and the finding in one sentence'),
              ('B', 'Written “and”'),
              ('X', '280 characters a post; a link counts as 23'),
              ('Threads', '500 characters and five links'),
              ('Instagram', '2,200 characters, 30 hashtags and 20 tags; a carousel’s words sit on the carousel'),
              ('A story', 'No alt field, so it holds only words its post carries'),
              ('Hashtags', 'In capitalized words, as #PublicRecords')],
    'builders': ['Paste the full alt into each platform’s alt field before you post, read the post’s words without the '
                 'picture, and check that the release the source line names is still the latest.'],
    'correct_caption': 'Each post’s two alts and its words, from the cards in this chapter.',
    'correct_alt': 'A table of each post’s short alt, full alt and post words.',
    'failure_caption': '<strong>Fails Rule 23.3.</strong> The alt names the kind of picture and nothing on it, and the '
                       'post’s words leave out the source.',
    'failure_alt': 'An alt reading Image of a chart, beside post words with no source.',
    'table_head': ['Post', 'Short alt', 'Full alt', 'Post words'],
    'fail_alt': 'Image of a chart',
    'fail_post': 'Big news on prisons. Read our new post.',
}

# ---- Group 2, X
R['23.4'] = {
    'title': 'Set the header’s words clear of the crop bands and the avatar, and repeat them in the bio.',
    'rule': ['Set the tagline at the header’s right, between the 60 px bands X may cut from its top and its foot, and keep the '
             'lower left clear for the avatar. Repeat the tagline word for word in the bio, since the header takes no '
             'alt text.'],
    'why': 'X cuts the header differently by screen and sets the avatar over its lower left. A line a reader cannot reach '
           'any other way belongs in the bio, where it is text.',
    'basis': 'Rules 02.23 and 04.7; X’s help center, from a search, November 25 and 28, 2026',
    'specs': [('Size', '1,500 by 500 px'),
              ('Crop bands', '60 px at the top and the foot'),
              ('Avatar’s box', 'The lower left, 400 by 200 px, our estimate'),
              ('Tagline', 'The section style at 80 px, right-aligned, two lines broken after “answers”'),
              ('Foot strip', 'Charcoal, 60 px, inside the bottom crop band'),
              ('Bio', '160 characters at most on X, 150 on Instagram and 80 on TikTok (Rule 23.18); ours gives the reader '
                      'promise, then the tagline, both word for word, in 114 characters')],
    'builders': ['Look at the profile on a phone and a desktop after you upload the header.'],
    'correct_caption': 'The X header at true size, and the profile on a desktop and a phone, every position estimated.',
    'correct_alt': 'A Newsprint header with the tagline at the right over a thin Charcoal strip, and two X profiles with '
                   'the B avatar at the header’s lower left.',
    'failure_caption': '<strong>Fails Rule 23.4.</strong> The tagline sits at the header’s lower left, under the avatar.',
    'failure_alt': 'A header whose tagline is covered by a Charcoal avatar circle at the lower left.',
}
R['23.5'] = {
    'title': 'On X, post one card whole, four pictures each with its words inside a 2:1 band, and a link with its page’s card.',
    'rule': ['Post a single card at 1,080 by 1,350 px, which X shows whole. For four pictures, keep each square’s words '
             'and marks inside its centered 2:1 band, since X does not say how its grid crops four, and number each '
             'square among the four. A link to a page on our site shows that page’s share image, cut to 2:1.'],
    'why': 'X shows one picture whole between 2:1 and 3:4, and crops four to fit its grid. Words kept in the band survive '
           'any cut from 2:1 to a square.',
    'basis': 'X’s developer documentation, read November 25 and 28, 2026; X’s help center, from a search; Rule 20.10',
    'specs': [('One picture', '1,080 by 1,350 px, shown whole'),
              ('Four pictures', '1,080 by 1,080 px each; the tracker with its caret (Rule 23.7), the step’s head and its '
                                'words inside y 270 to 810'),
              ('Foot band', 'Charcoal from y 758, a carousel slide’s band (Rule 23.7), with our wordmark and the square’s '
                            'place on one row, the record line under them and the sign-off. A grid that cuts a square to '
                            '2:1 keeps the step and may cut the band’s words'),
              ('Place', 'On a square, “2 of 4”, its place among the pictures; each step keeps its own number'),
              ('Link card', 'The page’s 1,200 by 630 px share image, cut to 1,200 by 600, our estimate'),
              ('Words', '280 characters a post')],
    'builders': ['Open the four-picture post on a phone and check each square’s words in the grid.'],
    'correct_caption': 'The four squares of S. 146’s record as X’s grid may cut them, and a link to our chart page on '
                       'business applications.',
    'correct_alt': 'Four Newsprint squares in a two by two grid, each with a step’s name and date in its middle band, and '
                   'a post linking to our chart page on business applications with the page’s share card.',
    'failure_caption': '<strong>Fails Rule 23.5.</strong> Each square’s words run to its edges, and the grid cuts them.',
    'failure_alt': 'A two by two grid of squares whose words are cut at the cells’ edges.',
}

# ---- Group 3, Threads
R['23.6'] = {
    'title': 'Set the Threads profile without a banner, and post at Instagram’s sizes.',
    'rule': ['Threads shows a profile without a banner: the name, the handle, the bio and the avatar at the right. Post '
             'the same 1,080 by 1,350 px card as Instagram, since Threads takes any picture up to 10:1.'],
    'why': 'With no banner, the avatar and the bio carry the profile. One card size for two platforms of the same company '
           'keeps one file to check.',
    'basis': 'Meta for Developers, the Threads API pages, read November 25 and 28, 2026; our measure of a public '
             'Threads profile, November 25 and 28, 2026',
    'specs': [('Avatar', '84 px on a desktop, 64 px on a phone, 36 px beside a post (measured)'),
              ('Column', '638 px wide on a desktop (measured)'),
              ('Post', '1,080 by 1,350 px; up to 8 MB; drawn about 430 px tall on a desktop, our estimate'),
              ('Words', '500 characters and five links'),
              ('Alt', '1,000 characters')],
    'builders': ['Post the card you made for Instagram, with its own alt.'],
    'correct_caption': 'The Threads profile on a desktop and a phone, with the minimum wage card in the first post.',
    'correct_alt': 'A Threads profile with the name and handle at the left and the B avatar at the right, and under it a '
                   'post with the minimum wage card.',
    'failure_caption': '<strong>Fails Rule 23.6.</strong> A 1,600 by 900 px card drawn at Threads’ 318 px on a phone: '
                       'its words land at 10 px.',
    'failure_alt': 'A wide card shown small, its words too small to read.',
}
R['23.7'] = {
    'title': 'Carry a sequence in a carousel, one whole step a slide.',
    'rule': ['A carousel is one post of up to 20 pictures a reader swipes through. Give each slide one whole step: its '
             'name, its number, its date and what happened, under the tracker, drawn as the record ends, so a reader who stops on any slide sees where the bill finished. Say on every slide where it '
             'sits in the set. Begin with the headline and end with the finding, its source and one step a reader can '
             'take, and never run a sentence from one slide to the next.'],
    'why': 'A reader may stop on any slide, and a screen reader reads each picture by its own alt. A slide that holds a '
           'whole thought makes sense alone.',
    'basis': 'Rules 11.2, 11.4 and 14.141; WCAG 2.2 success criterion 1.3.2',
    'specs': [('Slides', 'Six at 1,080 by 1,350 px; Threads and Instagram take up to 20'),
              ('Each slide', 'One step, its number, its date, what happened, and its place in the set, as “2 of 6”'),
              ('Tracker', 'The guide’s six-step bill tracker at the record’s end, steps that never happened under a '
                          'slash and none marked now, drawn at 2.769 times its 390 px layout. On slides 2 to 5 a caret, a '
                          'solid triangle 24 px wide with its point up, stands under the disc of the slide’s own step. It '
                          'claims no status, and the first and the last slide carry none'),
              ('First slide', 'The headline, the tracker and a line saying which steps never happened'),
              ('Foot band', 'Charcoal, 367 px, with our wordmark and the slide’s place on one row, the record line under '
                            'them and the 96 px sign-off; on the last slide the short source line stands in '
                            'the record line’s place'),
              ('Last slide', 'The finding and the short source line, then the hinge divider, “What you can do” and one '
                             'step, with its date where the record gives one (Rule 02.24)')],
    'builders': ['Read each slide alone, then read its alt alone.'],
    'correct_caption': 'The six slides of S. 146’s path to law, from the headline to the finding and the step.',
    'correct_alt': 'Six Newsprint slides: a headline with the bill’s tracker and a line on the two steps that never '
                   'happened, four slides each naming one step with its date, and a last slide with the finding and '
                   'source, then the hinge divider and one step under the words What you can do.',
    'failure_caption': '<strong>Fails Rule 23.7.</strong> A sentence starts on one slide and ends on the next.',
    'failure_alt': 'Two slides side by side, a sentence broken across them.',
    'fail_words': [f'The House passed it {HOUSE_VOTE[0]} to {HOUSE_VOTE[1]} under a',
                   'suspension of the rules, which needs two-thirds of those voting.'],
}

# ---- Group 4, Instagram
R['23.8'] = {
    'title': 'Keep a row of posts readable in the grid’s 3:4 cut.',
    'rule': ['Keep every word and mark of a 1,080 by 1,350 px post inside its centered 3:4 box, so the profile’s grid, '
             'reported to cut posts to 3:4, leaves them whole. A carousel takes one cell, shown by its first slide.'],
    'why': 'A new visitor often meets the grid first, in our design judgment, and words cut at a card’s sides read as a '
           'mistake.',
    'basis': 'Rule 14.141; Instagram’s grid as press reports of January 2025 give it, unconfirmed by Instagram',
    'specs': [('Grid cell', '3:4, reported; we keep to it either way'),
              ('Safe box', 'The centered 1,012 by 1,350 px of each post'),
              ('A carousel', 'One cell, its first slide'),
              ('Profile', 'Avatar, name, handle and bio as Instagram sets them; the bio 150 characters at most; positions '
                          'estimated')],
    'builders': ['Look at the profile’s grid on a phone after each post.'],
    'correct_caption': 'The Instagram profile on a desktop and a phone, with four of our posts in its grid.',
    'correct_alt': 'An Instagram profile with the B avatar and a grid of four of our posts, each cut to 3:4: the '
                   'carousel’s first slide, the prison rates card, the laws card and the minimum wage card.',
    'failure_caption': '<strong>Fails Rule 23.8.</strong> The card’s words start 8 px from its left edge and its counts '
                       'line runs to its right, so the grid’s 3:4 cut takes both ends.',
    'failure_alt': ('The Threads card, its words starting 8 px from the left edge and its counts line running to the right '
                    'edge, with the dashed 3:4 box cutting both ends.'),
}
R['23.9'] = {
    'title': 'Post a chart as the kit’s social card, the portrait on Instagram.',
    'rule': ['Post a chart as the chart kit’s social card, which redraws it at card scale. On Instagram post the 1,080 by '
             '1,350 px portrait, whose words all sit inside the grid’s 3:4 cut. The 1,080 by 1,080 px square is the kit’s '
             'second crop, for a feed that shows a square whole. Each crop carries the chart’s evidence word, its title, a '
             'short source line and the sign-off, and on the portrait the title sets one step smaller, so the plot stands '
             '320 px tall or more.'],
    'why': 'A chart drawn for a page holds 13 px words, which a feed draws at about 5 px. The card sets every word at 36 px '
           'or more, and a 3:4 cell would cut the square’s words at both sides.',
    'basis': 'Rule 14.141; the social data card our founder and editor approved in two crops on November 13, 2026',
    'specs': [('Crops', 'Portrait 1,080 by 1,350 px, posted; square 1,080 by 1,080 px, the second crop'),
              ('Files', 'The chart kit’s own, copied as they are'),
              ('Words', 'The card’s own post words, from its spec'),
              ('Alt', 'A full alt with every word on the card, and a short one')],
    'builders': ['Export the card with the chart kit, and post the file it writes.'],
    'correct_caption': 'The kit’s social card for state imprisonment rates in both crops, with the grid’s cut over each, '
                       'and the portrait as a phone’s feed draws it.',
    'correct_alt': 'Two Newsprint cards, portrait and square, each with a dot chart of state imprisonment rates and its '
                   'source line, and the portrait card in a phone’s feed.',
    'failure_caption': '<strong>Fails Rule 23.9.</strong> The chart’s page drawing posted as it is: its words land at about '
                       '7 px in a feed.',
    'failure_alt': 'A small chart in a feed, its labels too small to read.',
}
R['23.10'] = {
    'title': 'Keep a story’s words inside Meta’s safe areas, and put nothing in it the post does not carry.',
    'rule': ['Keep every word and mark of a 1,080 by 1,920 px story out of the top 269 px, the bottom 672 px and 65 px at '
             'each side, where Instagram sets its own parts. A story takes no alt text, so it carries only words its post '
             'already holds, with the card’s source line in the picture.'],
    'why': 'Instagram covers a story’s top and foot with its own controls, and a reader who cannot see the story reaches '
           'its words only in the post it points to.',
    'basis': 'Meta’s ads guide for the story placement, read November 28, 2026, which we use for organic posts; '
             'the Instagram Graph API’s media reference, read November 25 and 28, 2026',
    'specs': [('Size', '1,080 by 1,920 px'),
              ('Kept clear', 'Top 269 px, bottom 672 px, 65 px each side'),
              ('Safe box', 'x 65 to 1,015, y 269 to 1,248'),
              ('Figures', 'Each with its place, under one line that says what both count and when'),
              ('Source', 'The card’s source line, in three lines or fewer at 36 px, inside the safe box'),
              ('Sign-off', 'Our wordmark and the 96 px lockmark on one row on Newsprint, inside the safe box'),
              ('Foot band', 'Charcoal, 540 px, inside the bottom zone, carrying nothing'),
              ('Words', 'Only those its post carries')],
    'builders': ['Hold the story up on a phone with Instagram’s reply bar showing, and check that nothing hides.'],
    'correct_caption': 'The story shown at 65 percent on a 1440 px screen, with its safe areas, pointing to the imprisonment '
                       'rates post.',
    'correct_alt': 'A tall Newsprint story with a kicker, a headline, two figures with what they count and the '
                   'source line in its middle, over a Charcoal band at its foot.',
    'failure_caption': '<strong>Fails Rule 23.10.</strong> The figures sit in the bottom 672 px, under Instagram’s reply '
                       'bar.',
    'failure_alt': 'A tall story whose figures sit low, under an outlined box marked as the reply bar.',
}

# ---- Group 5, the video frames (chat 14; DD-4a and DD-4e). Drafts by the design director for the editor's turn: every
# key below is the editor's to rewrite; facts read above (the step, the figures, S04's line) stay as read.
_Q = _QUESTION      # Rule 16.10's own example question, read above with a stop; A38's key, never typed twice
R['23.11'] = {
    'title': 'Keep a video frame’s words inside the area every app leaves clear, and leave the caption zone to the captions.',
    'rule': ['Set every word and mark of a video frame inside its safe area, the part of the frame no app’s buttons or '
             'crops cover. On a 1,920 by 1,080 px frame, that is the graphics-safe area of EBU R 95, the broadcast '
             'standard: 96 px in from each side and 54 px from the top and foot. On a 1,080 by 1,920 px frame, it takes on '
             'each side the largest margin YouTube, TikTok or Instagram publishes for its vertical video ads, which we use for organic posts too; YouTube calls its vertical videos '
             'Shorts and Instagram calls them Reels. The margins are 288 px at the top, 672 px at the foot, 120 px at the left and 192 px at the '
             'right, with TikTok’s buttons at the right from 840 px down. LinkedIn publishes no figure.',
             'Leave the caption zone, where a player’s or an app’s captions land, to the captions alone, and lay '
             'the frame’s one Charcoal band under it, so captions in any style a viewer sets land on a dark ground. '
             # DR-392 (Q14d-1): the L8 sentence in its approved words (DR-392 says "Rule 23.12's"; the words are this rule's)
             # Apply 2, B06 (FE7-04; the editor's M26): DR-392's sentence, changed by Dustin's answer (DR-466)
             'L8 signs a landscape frame’s top right corner, the one mark outside the safe area. An upright frame carries '
             'no corner mark, since each app shows our avatar and handle beside it, and its end frame signs off with the '
             'wordmark inside the safe area (Rule 12.3).'],
    'why': 'A feed plays a video muted and lays its buttons and words over the frame’s edges. Captions cover whatever sits '
           'under them, and a viewer who reads captions needs every other word on the frame too.',
    'basis': 'Rules 12.3 and 16.11; EBU R 95, version 1.1, June 2017; Google’s, TikTok’s and Meta’s ad safe areas, read '
             'December 1, 2026, which we use for organic posts; WCAG 2.2 success criterion 1.2.2',
    'specs': [('Landscape safe area', 'x 96 to 1,824, y 54 to 1,026; our words above the caption zone, to y 824'),
              ('Landscape caption zone', 'x 96 to 1,824, y 848 to 972, captions alone'),
              ('Player’s controls', 'y 972 to 1,080, our estimate'),
              ('YouTube’s watermark', 'x 1,632 to 1,824, y 780 to 972, kept clear, our estimate'),
              ('Vertical safe area', 'x 120 to 888, y 288 to 1,248; below y 840, x 120 to 780'),
              ('Vertical caption zone', 'x 120 to 780, y 1,128 to 1,248, captions alone'),
              ('Band', 'Charcoal, full bleed: from y 848 to the foot on a landscape frame; to y 1,248 on a vertical one, '
                       'with Newsprint under it'),
              ('Captions', 'Inter 600 in Newsprint, two lines at most: 40 px on 46 px landscape, 47 px on 54 px '
                           'vertical (Rule 16.11)'),
              # DR-392 (Q14d-1): the Signature row in its approved words
              ('Signature', 'Landscape: L8, 96 px wide, 24 px in from the right edge, from y 18; upright: no corner mark, and the wordmark on the end frame (Rules 12.3 and 23.12)')],
    'builders': ['Switch the safe areas on over each frame before you export it, then play the cut on a phone with '
                 'captions on.'],
    'correct_caption': ('The title frame in both shapes, and the upright end frame, with their safe areas showing: every '
                        'word inside the area every app leaves clear, and the captions alone in their zone on the Charcoal '
                        'band.' + ' The video is not yet made, so its script is Illustrative.'),
    'correct_alt': ('Two upright frames and one wide one on Newsprint: the title frames with the question ' + _Q + ' in '
                    'large type, and the upright end frame with the step and the tagline, each with captions on a '
                    'Charcoal band at the foot, and L8 at the top right of the wide one. The safe areas show: a dashed '
                    'safe area, a solid caption '
                    'zone, and on the upright frames a hatched box for TikTok’s buttons.'),
    'failure_caption': ('<strong>Fails Rule 23.11.</strong> The question sits low, so its last lines fall in the caption '
                        'zone, where the app’s captions cover them, and under TikTok’s buttons.'),
    'failure_alt': ('A tall title frame whose question runs down into the caption zone and under a box marked TikTok’s '
                    'buttons, with the captions over its last line.'),
    'fail_question': _Q,
    'fail_caption': 'Dustin Cathcart: Which age groups',
    'fail_buttons': 'TikTok’s buttons',
}
R['23.12'] = {
    'title': 'End on the step to take, in large words the voice reads aloud, clear of YouTube’s end screen.',
    # Apply 2, B07 (FE7-05; the editor's M27 and M28). Apply 3 (DR-487; the editor's V6 and V7): the voice says a docket number too
    'rule': ['Close every video on an end frame that holds the step in one sentence, with its date, then the place to take '
             'it, and under them the tagline, “A country that answers to its people.”, word for word. Say every word on the '
             'frame aloud while it shows, a docket number included, and hold '
             'the frame for three seconds, or a second for every three words if that is longer. Give the other ways to '
             'take the step in the description.',
             'On a 1,920 by 1,080 px frame, leave the right part empty, x 1,152 to 1,824, for YouTube’s end screen, the '
             'up to four elements a creator places over a video’s last 5 to 20 seconds; YouTube lets a creator place them anywhere, so that part is our choice. Print no web address or handle of ours on '
             'the frame. The frame names the public body’s own place for the step in words a viewer can type, and the '
             'description gives the step’s link.'],
    'why': 'YouTube’s end screen covers what sits under its elements, does not show in a phone’s web browser, and lets a '
           'viewer hide it, so the step has to stand whole in the frame’s words and the voice. A viewer who cannot see the '
           'frame hears every word on it.',
    'basis': 'Rules 02.23, 02.24, 12.3 and 16.10; YouTube Help on end screens, read December 1, 2026; the Census Bureau’s '
             'notice in the Federal Register of November 2, 2026; WCAG 2.2 success criteria 1.2.5 and 2.3.1',
    # Apply 2, B07 and B06 (DR-466's measures; the design director's Spec 7.1 and 7.2; the editor's M29 and M30)
    'specs': [('Step', 'One sentence with its date (Rule 02.24): the title style’s face at 112 px landscape, the section style’s face at '
                       '72 px vertical'),
              ('Place line', f'Under the step, “Go to Regulations.gov, docket {STEP["docket"]}.”: 40 px landscape, on one line; 36 px '
                             'vertical, on two lines broken after the comma'),
              ('Tagline', '“A country that answers to its people.”, broken after “answers”: 64 px landscape, 48.75 px '
                          'vertical'),
              ('End screen', 'x 1,152 to 1,824, y 54 to 824, kept empty on a landscape frame; our choice, since YouTube '
                             'states no zone'),
              ('On screen', 'Three seconds, or a second for every three words if that is longer'),
              ('Spoken', 'Every word on the frame. Say a docket number so a listener can type it: each letter by its name, the '
                         'year as a year and every other figure one at a time, with a pause at each hyphen'),
              ('Address and handle', 'Our own address and handle stay in the description. The frame names the public body’s '
                                     'own place for the step in words a viewer can type'),
              ('Sign-off', 'Upright: the wordmark on the Charcoal band above the caption zone, 56 px tall at x 120, its foot at '
                           'y 1,072, where the hinge plays once after the step is spoken (Rule 17.6). Landscape: L8 in the '
                           'corner and no wordmark (Rule 12.3)'),
              ('Flashes', 'None: no two cuts between a light full frame, Newsprint or White, and a dark one, Charcoal, '
                          'inside one second, counting the cut where a Short or a TikTok loops from the end frame back to '
                          'the title frame')],
    'builders': ['Read the end frame aloud at the cut’s pace, and time it.',
                 # Apply 1, FE13-04 (DR-379): the same line stands in Rule 22.5
                 'Find a dated step in the Federal Register’s list of documents open for comment, and check its closing '
                 'date on the day the piece goes out.'],
    # Apply 3 (DR-487; the editor's twin T3, made on the main session's ruling): the caption and the alt name the place line
    'correct_caption': ('The wide end frame: the step with its date, the place to take it and the tagline, each word spoken, and the right part '
                        'left to YouTube’s end screen.' + ' The video is not yet made, so its script is Illustrative.'),
    'correct_alt': ('A wide end frame on Newsprint: L8 at the top right, the step Comment on the ' + STEP['survey']
                    + ' by ' + STEP['closes'] + '. in large type at the left, the place to take it and the tagline ' + TAGLINE + ' under it, '
                    'captions on a Charcoal band at the foot, and the right part empty.'),
    'failure_caption': ('<strong>Fails Rule 23.12.</strong> The step sits in the right part, where a video from YouTube’s '
                        'end screen covers its date.'),
    'failure_alt': 'A wide end frame whose step sits at the right, half under a box marked A video YouTube suggests.',
    'fail_step': f'Comment on the {STEP["survey"]} by {STEP["closes"]}.',
    'fail_element': 'A video YouTube suggests',
}
R['23.13'] = {
    # DR-397 (chat 14d, the batch's Q14d-3): "whole" leaves the title, since version B shows a short line (ED14d-3)
    'title': 'Show a chart with its source line on screen, across the width the frame allows.',
    # DR-373 (board 2, A3): version B on the upright frame, the short line on screen, the source spoken, S04's whole line
    # in the description, the transcript and the chart's page (W8's facts)
    # Apply 2, B32 (FE7-06, FE7-01; the editor's M32, M33 and M40): the question over a wide chart, the chart built as the
    # voice reads it (signed by the data visualization lead), and the upright frame's short line on three lines
    'rule': ['Draw a chart in a video with the chart kit, as wide as the safe area allows, with the video’s question above '
             'it on a wide frame and no measure line or notes on screen, since the voice reads the finding. Build the chart '
             'as the voice reads it. Open on the scale, the row names and the earlier year’s dots, and bring each row’s '
             'later dot on when the voice says its figure. Where the chart’s label reports a change, the later dot slides '
             'from the earlier dot’s place and draws its line behind it. Where the label says the change is too close to '
             'call or shows no clear change, the later dot lands in its own place and nothing slides. The last frame is '
             'the chart kit’s drawing, pixel for pixel.',
             'Set a source line under the chart for as long as the '
             'chart shows, and keep both clear of the caption zone and YouTube’s watermark. On a 1,920 by 1,080 px frame '
             'the chart spans the safe area’s whole 1,728 px over its whole source line. On a 1,080 by 1,920 px frame it '
             'runs 660 px wide, over a short source line that keeps the publisher, the table and the period, on three '
             'lines in a column 660 px wide on the band; the voice names the source and gives its qualification, and the '
             'whole line runs word for word in the video’s description, in its transcript and on the chart’s page.'],
    'why': 'A figure without its source is a claim a viewer cannot check, and a video offers no page to scroll to. A '
           'viewer who pauses on the chart finds where its figures come from on the same frame.',
    'basis': 'Rules 13.6, 14.141 and 16.10; EBU R 95; WCAG 2.2 success criterion 1.2.5',
    'specs': [('Chart', 'The chart kit’s own drawing, nothing redrawn; the video’s question above it on a wide frame, at 48 px on '
                        'one line; no measure line or notes on screen'),
              ('Landscape', 'Laid out at 800 by 450 px and drawn 2.4 times: the chart 720 px wide on the layout, 1,728 px '
                            'exported, from x 96; its smallest word 31.2 px, 6.3 px on an upright 390 px phone, so post '
                            'the upright cut wherever a phone is the likely screen'),   # Apply 1, FE7-17: 31.2 x 390 / 1,920
              # DR-373: version B's figures (specs/a38-video-frames.json, 1080-s04-short: layout 468 by 832, scale
              # 2.3077, the chart 286 layout px from x 120); the chart kit's smallest word, 13 px, drawn 2.3077 times
              ('Vertical', 'Laid out at 468 by 832 px and drawn 2.31 times: the chart 286 px wide on the layout, 660 px '
                           'exported, from x 120; its smallest word 30 px, 10.8 px on a 390 px phone'),
              ('Source line', 'Landscape: the whole line, all six parts of Rule 13.6, under the chart. Upright: a short line '
                              'on the band with three of them, the publisher, the table and the period, on three lines; '
                              'the voice names the source and gives its qualification, and the whole line runs in the video’s description, its '
                              'transcript and the chart’s page'),
              ('Voice', 'Reads each figure, what it measures and whose source it is (Rule 16.12)'),
              ('A reported change', 'The later dot slides over 10 frames with the standard easing, and its line draws behind it'),
              ('No reported change', 'The later dot lands over 6 frames with the enter easing'),
              ('Labels', 'A row’s figure and its label land one frame after its dot'),
              ('Order', 'The voice’s order'),
              ('Description', 'Opens with the question, then the finding in one sentence')],
    'builders': ['Pause the cut on each chart frame at a phone’s width and read the source line.',
                 'To make the frames for another video, follow the application kit’s README, <code>work/build/app-kit/README.md</code>, section “Video '
                 'frames, captions and a transcript”, which gives the video its own words and chart.'],
    # DR-373: the caption and alt follow version B's upright frame
    'correct_caption': ('Chart S04, reported voting by age, across the whole safe area of the wide frame over its whole '
                        'source line, and at the top of the upright one over a short source line, with the captions in '
                        'their zone. Each is a still at 0:08, when the voice has built one row.'   # the editor's M54
                        + ' The video is not yet made, so its script is Illustrative.'),
    'correct_alt': ('Two video frames of chart S04, reported voting by age in 2020 and 2024: the wide frame with the chart '
                    'across its width and four lines of source under it, the upright frame with the chart at the top and '
                    'a short source line on the Charcoal band, each at 0:08 with the 18 to 24 row built and the other '
                    'three rows showing 2020 alone, and each with captions at the foot.'),
    # DR-373 (W8): the line under the upright frame; the design director places it
    'upright_line': ('This upright frame shows a shorter source line, and the voice names the source. The chart’s whole '
                     'source line runs word for word in the video’s description, in its transcript and on the chart’s '
                     'page.'),
    'failure_caption': ('<strong>Fails Rule 23.13.</strong> The chart shows with no source line, so a viewer who pauses on '
                        'it cannot tell where its figures come from.'),
    'failure_alt': ('A wide frame with chart S04 drawn across it, L8 at the top right and the captions on a Charcoal band '
                    'at the foot, and no source line anywhere.'),
    # Apply 2 (the editor's M47): the wide list's cue at 0:08, both lines; the plate draws the frame as the kit now does
    'fail_caption': 'Citizens 18 to 24',
    'fail_caption_2': f'reported voting at {_Y24} percent,',
    'fail_chart': 'Chart S04, drawn by the chart kit',
}
R['23.14'] = {
    'title': 'Name the host once, on a plate of its own, clear of the captions.',
    'rule': [f'The first time Dustin appears on camera, set “{_PLATE}” on an opaque Newsprint '
             'plate with a 1 px Charcoal edge, his name in Inter 600 and his title and our name in Inter 400, above the caption zone and '
             'clear of YouTube’s watermark. Over footage, fit the captions’ Charcoal band to their lines, so the picture '
             'around them stays in view.'],
    'why': 'Words set on the footage itself would change contrast with every shot, and a plate in the caption zone sits '
           'under the player’s captions. A viewer meets the host’s name and role once, where nothing covers them.',
    'basis': 'Rule 16.10; WCAG 2.2 success criteria 1.2.2 and 1.4.3',
    'specs': [('Words', f'“{_PLATE}”, exactly'),
              ('Plate', 'Newsprint, opaque, with a 1 px Charcoal edge, padded 24 by 32 px exported'),
              ('Type', 'The name in Inter 600 and the title in Inter 400, Charcoal: 48 px landscape, 37.5 px vertical'),
              ('Place', 'Landscape: x 96, its foot at y 800; vertical: its words at x 120, on the captions’ own edge, its foot at y 1,080, broken after each comma'),
              ('Captions over footage', 'On a Charcoal band as wide as the longer line plus 48 px'),
              ('Until we film', 'A frame that says Placeholder holds the camera’s place (Rule 16.8)')],
    'builders': ['Pause on the host’s first shot and check that the captions and the watermark leave the plate whole.'],
    'correct_caption': ('The host frames in both shapes, a placeholder where the footage will go: the name plate on '
                        'Newsprint above the captions.' + ' The video is not yet made, so its script is Illustrative.'),
    'correct_alt': ('Two video frames, each filled by a placeholder with crop marks that reads Placeholder and Dustin '
                    'Cathcart on camera, from the chest up; L8 at the top right of the wide one; a Newsprint name plate '
                    f'reading {_PLATE}; and captions on a fitted Charcoal band.'),
    'failure_caption': ('<strong>Fails Rule 23.14.</strong> The name plate sits in the caption zone, and the player’s '
                        'captions cover the host’s title.'),
    'failure_alt': 'A host frame whose name plate sits at the foot, half covered by a line of captions.',
    'fail_name': _PLATE,
    'fail_caption': 'The Census Bureau asks',
    'fail_placeholder': 'Placeholder: Dustin Cathcart on camera',
}

# ---- Group 6, YouTube
R['23.15'] = {
    'title': 'Set the banner’s words in the band every screen shows, inside YouTube’s safe area.',
    'rule': ['Upload the banner at 2,560 by 1,440 px, and set the tagline in its middle band, the band 412 px tall across the file’s '
             'full width that YouTube shows in every web window we measured, inside YouTube’s safe area, which YouTube '
             'states as 1,235 by 338 px on its 2,048 px minimum and we scale to 1,544 by 423 px. '
             'Right-align it in two lines broken after “answers”, over a Charcoal strip at the band’s foot, and open the '
             'channel’s description with the same words.'],
    'why': 'YouTube shows the same band of the file at every web width and crops the rest. A banner takes no alt text, so '
           'its words must live in the description too.',
    'basis': 'Rules 02.23 and 23.4; YouTube Help on channel branding, read December 1, 2026; our measures of a public '
             'channel at 1440, 1024 and 390 px windows, December 1, 2026; WCAG 2.2 success criterion 1.1.1',
    'specs': [('File', '2,560 by 1,440 px, 6 MB or less'),
              ('Web band', 'y 514 to 926 across the whole width, what every web window shows (measured)'),
              ('Word box', 'x 508 to 2,052, y 514 to 926: YouTube’s safe area cut to the band'),
              ('Tagline', 'The section style’s face at 131.3 px, right-aligned to x 2,028, two lines broken after '
                          '“answers”'),
              ('Foot strip', 'Charcoal, the band’s last 56 px, carrying nothing'),
              ('On a TV', 'Not measured; a TV may show the whole file'),
              ('Description', 'Opens with the tagline, word for word; 1,000 characters at most')],
    'builders': ['Look at the channel at a phone’s width and a desktop’s after you upload the banner.'],
    'correct_caption': ('The banner at true size with YouTube’s safe area and the web band over it, the band as three '
                        'window widths draw it, and our channel on a phone and a desktop, with every place we did not '
                        'measure labeled as our estimate.'),
    'correct_alt': ('A wide Newsprint banner with the tagline ' + TAGLINE + ' at the right of its middle band, over a thin '
                    'Charcoal strip; the same band at three widths; and two YouTube channel pages with the banner, the B '
                    'avatar under it, our name and the handle labeled Illustrative.'),
    'failure_caption': ('<strong>Fails Rule 23.15.</strong> The tagline sits at the banner’s top left, outside the band '
                        'YouTube shows on the web, so no computer or phone shows it.'),
    'failure_alt': 'A banner whose tagline sits in its top left corner, above a dashed band marked What the web shows.',
    'fail_band': 'What the web shows',
}
R['23.16'] = {
    'title': 'Make the thumbnail the video’s question in large words, and put nothing on it the title does not say.',
    'rule': ['Set the video’s question on the thumbnail, the picture YouTube shows for a video in its lists, and nothing '
             'else, in the section style’s face at 216.6 px on a 1,920 by '
             '1,080 px layout, exported at 3,840 by 2,160 px, inside the safe area and out of the lower right corner, where '
             'YouTube prints the video’s length. Lay a Charcoal band across its foot, with our wordmark at its left. Use the same question as the video’s '
             'title, so the words beside the thumbnail say what it says, and leave charts and figures off it.'],
    'why': 'YouTube gives a thumbnail no alt text and prints the title beside it, so a word on the picture that the title '
           'lacks never reaches a screen reader. In a list YouTube draws the thumbnail at a fraction of its width, where no '
           'source line could be read beside a figure.',
    'basis': 'Rule 16.10; YouTube Help on thumbnails, titles and descriptions, read December 1, 2026; WCAG 2.2 success '
             'criteria 1.1.1 and 1.4.3',
    'specs': [('File', '3,840 by 2,160 px from a 1,920 by 1,080 px layout; 50 MB or less'),
              ('Question', 'The section style’s face at 216.6 px on the layout, balanced, three lines at most, its last line '
                           'ending at y 776'),
              ('Band', 'Charcoal, y 832 to 1,080, with the wordmark at its left from x 96, its capitals 80 px tall and the '
                       'mark 783 px wide, so a 390 px phone draws it at L1’s minimum or more'),
              ('Kept clear', 'The lower right 384 by 216 px on the 1,920 by 1,080 layout, where YouTube prints the length, '
                             'our estimate'),
              ('Title', 'The same question, 100 characters or fewer'),
              ('Left off', 'Any chart or figure')],
    'builders': ['Look at the thumbnail at 360 px wide, the width a phone’s feed gives it, beside its title.'],
    'correct_caption': 'The thumbnail at true size, and at 360 px in a phone’s feed with YouTube’s title and channel line '
                       'under it.',
    'correct_alt': ('A Newsprint thumbnail with the question ' + _Q + ' in large type over a Charcoal band that holds our '
                    'wordmark, and the same thumbnail small in a phone’s feed above the video’s title and our channel’s name.'),
    'failure_caption': ('<strong>Fails Rule 23.16.</strong> The thumbnail carries a figure and its source line, which a '
                        'phone’s feed draws at about 2 px, and the title beside it says neither.'),
    'failure_alt': 'A thumbnail with a large figure and a line of tiny type under it, shown at a phone feed’s width.',
    'fail_figure': f'{GAP_2024} points',
    'fail_counts': 'the gap in reported voting between citizens 18 to 24 and those 65 and over, 2024',
    'fail_source': phrases_in('Source: U.S. Census Bureau, Current Population Survey, Table A-1, November 2020 and 2024. '
                              'Self-reported voting; margins of error computed by Oath & Action.', S04['source'],
                              'R 23.16 fail_source'),
}
R['23.17'] = {
    'title': 'Keep a Short’s cover inside the 4:5 box YouTube may cut it to.',
    'rule': ['Draw the cover for a Short at 2,160 by 3,840 px from a 1,080 by 1,920 px layout, and set the question inside '
             'the centered 4:5 box, 1,080 by 1,350 px on the layout, with 64 px at each side. Lay the story’s Charcoal band '
             '(Rule 23.10) across its foot, so part of it falls inside the box too.'],
    'why': 'YouTube draws some vertical videos with a 4:5 thumbnail in its lists, and no page says where it cuts a 9:16 '
           'cover. Words inside the centered box survive the cut wherever it falls.',
    'basis': 'Rules 23.10 and 23.16; YouTube Help on thumbnails, read December 1, 2026',
    'specs': [('File', '2,160 by 3,840 px from a 1,080 by 1,920 px layout; 50 MB or less'),
              ('4:5 box', 'y 285 to 1,635 on the layout, the full width, with 64 px at each side'),
              ('Question', 'The section style’s face at 121.8 px, four lines at most, its last line ending at y 1,316'),
              ('Band', 'Charcoal, y 1,380 to 1,920, carrying nothing'),
              ('Words', 'The question alone, the same as the title')],
    'builders': ['Crop the cover to its centered 4:5 box and read every word in the crop.'],
    'correct_caption': 'The Shorts cover at true size with the 4:5 box over it, and the cover cut to 4:5 as we read '
                       'YouTube’s lists.',
    'correct_alt': ('A tall Newsprint cover with the question ' + _Q + ' over a Charcoal band, and the same cover cut to '
                    '4:5 with every word kept.'),
    'failure_caption': '<strong>Fails Rule 23.17.</strong> The question starts at the cover’s top, and the 4:5 cut takes '
                       'its first line.',
    'failure_alt': 'A tall cover whose first line sits above a dashed box marked YouTube’s 4:5 cut.',
    'fail_box': 'YouTube’s 4:5 cut',
}

# ---- Group 7, TikTok
R['23.18'] = {
    'title': 'Take the title frame as the video’s cover, its words clear of TikTok’s buttons and caption.',
    'rule': ['TikTok takes a video’s cover from a moment of the video, so choose the title frame’s moment, whose question '
             'sits clear of TikTok’s buttons and above its caption. Keep every word of a TikTok photo, or of a video made for TikTok '
             'alone, 120 px from each side, 240 px from the top and 660 px from the foot, and left of TikTok’s buttons from '
             '840 px down. A cut shared with other apps keeps Rule 23.11’s wider margins.'],
    'why': 'A profile’s grid shows each video by its cover. A moment from mid-video puts a chart’s small words or the '
           'captions under TikTok’s own caption, and the grid shows them cut short.',
    'basis': 'TikTok for Developers, the content posting pages, and TikTok’s in-feed ad template, read December 1, 2026; '
             'our measure of a public profile, December 1, 2026',
    'specs': [('Cover', 'The title frame’s moment, chosen when you post; no file of its own'),
              ('Safe area', '120 px at each side, 240 px at the top, 660 px at the foot; TikTok’s buttons from x 780 and '
                            'y 840'),
              ('Grid cell', 'A centered 3:4 cut, our estimate; TikTok states none'),
              ('Profile', 'No banner; the avatar a 140 px circle in a phone’s browser (measured)'),
              ('Bio', 'The tagline, word for word, then one line on what we post; 80 characters at most'),
              ('Caption', '2,200 characters, counted in UTF-16 units, TikTok’s count, in which one emoji can count as two '
                          'or more')],
    'builders': ['Choose the cover in TikTok before you post, then look at the profile’s grid on a phone.'],
    'correct_caption': 'Our TikTok profile on a phone, with the title frame as the video’s cover and the carousel’s first '
                       'photo in the grid, each cut as we estimate TikTok cuts a cell.',
    'correct_alt': ('A TikTok profile at 390 px: the B avatar in a circle, the name typed by TikTok, the handle labeled '
                    'Illustrative, the bio with the tagline, TikTok’s buttons as a labeled box, and a grid holding the '
                    'video’s title frame and the carousel’s first photo.'),
    'failure_caption': ('<strong>Fails Rule 23.18.</strong> The cover is a moment with its question in the bottom 660 px, '
                        'under TikTok’s own caption and buttons.'),
    'failure_alt': 'A tall cover whose question sits low, under a dashed box marked TikTok’s caption and buttons.',
    'fail_box': 'TikTok’s caption and buttons',
}
R['23.19'] = {
    'title': 'Carry a chart in a photo carousel, one whole thought a photo, the chart drawn at the 36 px floor.',
    'rule': ['Post a chart on TikTok as five photos at 1,080 by 1,920 px, each holding one whole thought: the finding, the '
             'chart, what it means, what it leaves out, and the step to take with the source. Draw the chart with the chart kit at '
             '236 px on a 387 px layout, so its smallest words land at 36 px and read at 13 px on a phone, and set a record '
             'line under it, so the photo saved alone keeps where its figures come from. Print each photo’s place, “2 of '
             '5”, and sign off with our wordmark and the lockmark at 96 px, clear of TikTok’s buttons.'],
    'why': 'A reader may stop on any photo, and TikTok gives a photo no alt text, so each photo has to make sense alone and '
           'say where its figures come from.',
    'basis': 'Rules 02.24, 08.2, 14.141 and 23.7; TikTok for Developers, the photo post pages, read December 1, 2026',
    'specs': [('Photos', 'Five at 1,080 by 1,920 px, JPEG or WebP, 20 MB each at most'),
              ('Layout', '387 by 688 px drawn 2.7907 times, so 13 px words land at 36.3 px'),
              ('Chart', 'The chart kit’s own drawing at 236 px on the layout, nothing redrawn; its red line the photo’s one '
                        'working red'),
              ('Record line', 'Under the chart, two lines, clear of the sign-off by 14 px or more'),
              # Apply 2 (the editor's S67; the design director's ruling L4): the chart's photo keeps the lockmark alone
              ('Place', '“2 of 5”, in the label style, 48 px over the wordmark; on the chart’s photo, at the safe area’s foot'),
              ('Band', 'Charcoal, y 1,380 to 1,920, carrying nothing'),
              ('Sign-off', 'The 96 px lockmark at x 684, y 1,164, clear of TikTok’s buttons, with our wordmark on its row at '
                           'x 120. The chart’s photo keeps the lockmark alone, since its record line leaves the wordmark’s '
                           'row no room')],
    'builders': ['Read each photo alone at 390 px wide, then read the description without the photos.',
                 'For another chart, follow the application kit’s README, <code>work/build/app-kit/README.md</code>, section “A photo carousel”, which names the '
                 'content file’s keys, the command and both checks.'],
    'correct_caption': ('Five photos on homeownership for householders under 35, each at a quarter of its size, and the '
                        'chart’s photo full screen on a phone with TikTok’s buttons and caption over it.'),
    'correct_alt': ('Five tall Newsprint photos, each with its place in words: the finding as a headline, a slope chart of '
                    'homeownership by age with its record line, two photos of notes, and one with the step and the source '
                    'line; then the chart’s photo on a phone with TikTok’s buttons as a labeled box.'),
    'failure_caption': ('<strong>Fails Rule 23.19.</strong> The chart drawn for a page’s 722 px column sits on the photo '
                        'whole, so its labels read at about 5 px on a phone.'),
    'failure_alt': 'A tall photo with a wide chart shrunk across its middle, its labels too small to read.',
}
R['23.20'] = {
    'title': 'Write the description to carry every photo’s words and the whole source line, since TikTok takes no alt '
             'text.',
    'rule': ['Give the photo post a title, the finding in 90 characters or fewer, and a description that carries every '
             'photo’s words in order, the chart’s whole source line and, in words, where to find the chart and its table. '
             'TikTok counts both in UTF-16 units: 90 for the title, 4,000 for the description.'],
    'why': 'A reader who cannot see the photos reaches them only through the description, and no TikTok page we read says '
           'a description takes a working link.',
    'basis': 'Rules 14.141 and 23.3; TikTok for Developers, the photo post reference, read December 1, 2026; WCAG 2.2 '
             'success criterion 1.1.1',
    'specs': [('Title', 'The finding, 90 UTF-16 units or fewer'),
              ('Description', 'Every photo’s words in order, the whole source line and the way to the chart’s page; 4,000 '
                              'units or fewer'),
              ('Photos', 'No word the description lacks'),
              ('Hashtags', 'In capitalized words, as #PublicRecords'),
              ('Links', 'Named in words; the profile’s link reaches our site')],
    'builders': ['Read the description aloud without the photos, and check it holds every word they print.'],
    'correct_caption': 'Each photo’s words, then the description that carries them all, from the carousel in Rule 23.19.',
    'correct_alt': ('A table of five rows, each photo’s words in order, and a last row with the post’s description, which '
                    'carries every one of them, the whole source line and the way to the chart’s page.'),
    'failure_caption': ('<strong>Fails Rule 23.20.</strong> The description says “Swipe to see” and nothing more, so a '
                        'reader who cannot see the photos gets no finding, no source and no way to the chart’s page.'),
    'failure_alt': 'A post’s description reading Swipe to see.',
    'table_head': ['Photo', 'Its words'],
    'fail_label': 'Description',
    'fail_desc': 'Swipe to see.',
}

# ---- Group 8, LinkedIn
R['23.21'] = {
    'title': 'Give the company page and the founder’s profile each its own cover, the tagline clear of the logo and the '
             'photo.',
    'rule': ['Make two covers: 1,512 by 256 px for the company page and 1,584 by 396 px for Dustin’s profile. On each, set '
             'the tagline at the right in two lines broken after “answers”, over a Charcoal strip at the foot, and keep the '
             'lower left clear, where the company page’s logo covers x 55 to 564 and the profile’s photo takes about the '
             'lower left 600 by 216 px, our estimate. Upload the avatar’s drawing at 400 by 400 px as the logo, and repeat '
             'the tagline in the page’s tagline field.'],
    'why': 'LinkedIn lays the logo and the photo over each cover’s lower left and asks for key details away from the '
           'edges, the lower right most of all. A cover takes no alt text, so its words must also live in the page’s own '
           'text.',
    'basis': 'Rules 02.23, 23.1 and 23.4; LinkedIn Help on Page logos and covers and on profile cover images, read December '
             '1, 2026; our measure of a public company page, December 1, 2026; WCAG 2.2 success criterion 1.1.1',
    'specs': [('Company cover', '1,512 by 256 px; the tagline at 77.5 px, right-aligned to x 1,440; a 40 px strip'),
              ('Logo’s footprint', 'x 55 to 564, y 111 to 256, measured at 1440 and 390 px windows'),
              ('Personal cover', '1,584 by 396 px; the tagline at 81.2 px, right-aligned to x 1,512; a 56 px strip'),
              ('Photo’s box', 'x 0 to 600, y 180 to 396, our estimate'),
              ('Logo', 'The avatar’s drawing at 400 by 400 px, opaque'),
              ('Page text', 'The tagline field repeats the tagline, in 120 characters or fewer, the limit a LinkedIn Learning course gives; '
                            'the About text gives our mission and voice line'),
              ('Headline', '“Founder and Editor, Oath & Action”')],
    'builders': ['Look at both pages at a phone’s width and a desktop’s after you upload the covers.'],
    'correct_caption': ('Both covers at true size, and the company page and Dustin’s profile on a phone and a desktop, '
                        'with the profile’s places our estimate.'),
    'correct_alt': ('Two Newsprint covers, a short one for the company page and a taller one for the founder’s profile, '
                    'each with the tagline at the right over a Charcoal strip and its lower left clear; then four LinkedIn '
                    'pages showing them, with the B logo and a placeholder for the founder’s photograph.'),
    'failure_caption': ('<strong>Fails Rule 23.21.</strong> The tagline sits at the company cover’s lower left, where '
                        'LinkedIn lays the logo over it.'),
    'failure_alt': 'A cover whose tagline is half hidden by the square B logo at the lower left.',
}
R['23.22'] = {
    'title': 'Post one card whole at 4:5, with its full alt in LinkedIn’s ALT field.',
    'rule': ['Post a single image at 1,080 by 1,350 px, 4:5, the tallest shape LinkedIn shows whole, and paste the full alt '
             'into the ALT field. Carry the finding, its qualification, the publisher and the period in the post’s words, '
             'with the link to our chart page last on its own line.'],
    'why': 'LinkedIn cuts an image taller than 4:5 to fit, and its ALT field takes 4,086 characters, room for every word on '
           'the card.',
    'basis': 'Rules 14.141, 23.2 and 23.3; LinkedIn Help on image posts and LinkedIn’s developer page on images, read '
             'December 1, 2026; WCAG 2.2 success criterion 1.1.1',
    'specs': [('Size', '1,080 by 1,350 px, 4:5; 5 MB or less'),
              ('Card', 'The one-figure card of Rule 23.2, every word 36 px or more'),
              ('Alt', 'The full alt in the ALT field, which takes 4,086 characters; LinkedIn suggests under 120, and the '
                      'short alt serves only if the field refuses the full one'),
              ('Post words', 'The finding, its qualification, the publisher and the period, the link last; 3,000 '
                             'characters at most')],
    'builders': ['Paste the full alt, then preview the post at a phone’s width and check the card is whole.',
                 'For another finding, follow the same recipe in the application kit’s README, <code>work/build/app-kit/README.md</code>, section “A '
                 'one-figure card”.'],
    'correct_caption': 'The House campaigns card at true size, and in LinkedIn’s feed at 552 px and at 390 px, the feed’s '
                       'widths our estimate.',
    'correct_alt': ('A Newsprint card with a headline, the figure ' + _S76_FIG + ' and what it counts, and a '
                    'Charcoal band with our wordmark, the source and the lockmark, shown large and in LinkedIn’s feed on a '
                    'desktop and a phone.'),
    'failure_caption': ('<strong>Fails Rule 23.22.</strong> The card is 1,080 by 1,920 px, so LinkedIn cuts it to 4:5, and '
                        'its source line and sign-off fall away.'),
    'failure_alt': 'A tall card whose foot band with the source lies below a dashed line marked LinkedIn’s 4:5 cut.',
    'fail_cut': 'LinkedIn’s 4:5 cut',
    # the card's band line (DL14-7, SO-8's EV14-3), word for word; the build checks each phrase against S76's whole line
    'fail_source': _L_SRC,
}
R['23.23'] = {
    'title': 'Post a document as a tagged PDF, one whole thought a page, and carry its reading in the post.',
    'rule': ['Post a document as a PDF of pages at 1,080 by 1,350 px, tagged, which means it holds a structure a screen '
             'reader follows: a title LinkedIn also shows, its language, real text, headings, the page’s reading order and '
             'alt text on each chart. Give each page one whole thought and its place in words, “2 of 6”, and run no '
             'sentence onto the next page.',
             'LinkedIn shows each page as a picture with no alt text, so the post carries the reading too: the finding, '
             'the source’s publisher, title and period, the number of pages and what they step through, the one step a '
             'reader can take, and last the link to the same document on our site.'],
    'why': 'A reader may meet the document in LinkedIn’s viewer, which shows pictures, or download it as a PDF, so the '
           'file and the post each carry the whole reading.',
    'basis': 'Rules 14.141 and 23.7; LinkedIn Help on document posts, read December 1, 2026; WCAG 2.2 success criteria '
             '1.1.1, 1.3.1, 1.3.2, 2.4.2 and 3.1.1, and the W3C’s PDF techniques for alt text on images (PDF1), reading order (PDF3), headings (PDF9), the document’s language (PDF16) and its title (PDF18)',
    'specs': [('Pages', 'Six at 1,080 by 1,350 px, one page size; 100 MB and 300 pages at most'),
              ('Layout', '384 by 480 px drawn 2.8125 times, so 13 px words land at 36.6 px'),
              ('Tags', 'A title shown in the viewer, the language en-US, real text, headings, the reading order and alt '
                       'text on the chart'),
              ('Decoration', 'Bands and rules tagged as artifacts, the parts a screen reader skips'),
              ('Each page', 'One whole thought, its place in words in the foot band, our wordmark and the 96 px sign-off'),
              ('Chart', 'The chart kit’s own drawing at 338 px on the layout, with its table as text on its own page'),
              ('Post words', 'The document’s title, the finding, the source’s publisher, title and period, the page count, '
                             'the step, and the link last; 3,000 characters at most')],
    'builders': ['Read the PDF start to finish with a screen reader before you upload it.'],
    'correct_caption': 'The six pages of the household income document, each at a quarter of its size, with a line that '
                       'opens the tagged PDF.',
    'correct_alt': ('Six Newsprint pages, each with a Charcoal foot band holding its place and the lockmark: a '
                    'headline over the finding; the chart of income shares by fifth; the notes; the table; the source line; '
                    'and one step under the words What you can do, with the tagline after it as the sign-off.'),
    'failure_caption': ('<strong>Fails Rule 23.23.</strong> A sentence starts on one page and ends on the next, so a reader '
                        'who stops on either page meets half a thought.'),
    'failure_alt': 'Two pages side by side, one sentence cut between them.',
}
R['23.24'] = {
    'title': 'Send readers to our page with its link alone, and let LinkedIn draw the card from the page’s share image.',
    'rule': ['When a post exists to send readers to one of our pages, post its link with no picture or document attached, '
             'so LinkedIn draws the page’s card from the share image its Open Graph tags name, 1,200 by 630 px; those tags, in the page’s code, give its title and share image (Rule 20.10). Carry the finding, its '
             'qualification, the publisher and the period in the post’s words, with the link last on its own line.'],
    'why': 'LinkedIn builds the card from the page’s own tags. A page whose tags name no share image gets a card with no '
           'picture, and a post with a picture attached gets no card at all.',
    'basis': 'Rule 20.10; LinkedIn Help on image posts and link previews, read December 1, 2026; WCAG 2.2 success '
             'criterion 2.4.4',
    'specs': [('Card', 'The page’s own share image, 1,200 by 630 px, inside LinkedIn’s 1,200 by 627 px minimum at 1.91:1'),
              ('Tags', 'Open Graph, the image 5 MB at most'),
              ('Post', 'The link alone, with no picture or document'),
              ('Words', 'The finding, its qualification, the publisher and the period, then the link; 3,000 characters at '
                        'most'),
              ('Drawn', 'About 552 px wide on a desktop and 390 px on a phone, our estimate')],
    'builders': ['Paste the link, wait for the card to draw, and read its title before you post.'],
    'correct_caption': 'A post linking to our chart page on business applications, as LinkedIn draws its card on a desktop '
                       'and a phone, each width our estimate.',
    'correct_alt': ('A LinkedIn post with its words and, under them, the page’s share image with ' + _A37_KICKER[0] + ' · '
                    + _A37_KICKER[1] + ' over ' + _A37_HEAD[0] + ' ' + _A37_HEAD[1] + ', then LinkedIn’s title line and '
                    'domain as a labeled box.'),
    'failure_caption': ('<strong>Fails Rule 23.24.</strong> The page’s tags name no share image, so LinkedIn draws its card '
                        'with no picture.'),
    'failure_alt': 'LinkedIn’s link card for a page with no share image: an empty box over the page’s title and our address.',
    'fail_box': 'No picture',
}

# AX-4 (chat 14b, the editor, turn 3): a failure picture's alt ends with every word it shows, in chat 14's form (AL-63);
# Rules 23.2 and 23.8's cards take theirs from _card_fail_alt()
def _q(*runs, lead='Its words: '):
    rs = [r.strip() for r in runs if r and r.strip()]
    return lead + '; '.join(f'“{r}”' for r in rs) + ('' if rs and rs[-1][-1] in '.?!' else '.')


for _rid, _w in {
        '23.4': _q(TAGLINE),
        '23.5': _q(*[f'{s["name"]} {s["date"]}' for s in _A35_STEPS]),
        '23.6': _q(f'{_T_COUNTS}. {_T_CONTEXT}'),
        '23.7': _q(' '.join(R['23.7']['fail_words']), lead='Its words, split across the two slides: '),
        '23.10': _q(f'{_STORY_LINES[0][0]} and {_STORY_LINES[1][0]}', FRAME['reply_bar']),
}.items():
    R[_rid]['failure_alt'] = f"{R[_rid]['failure_alt']} {_w}"

VIEW_WORDS = {'x-sizes': 'X, estimated', 'threads-sizes': 'Threads, measured', 'instagram-sizes': 'Instagram, estimated',
              'header': '1,500 by 500 px, the file', 'profile-1440': '1440 px, the profile', 'profile-390': '390 px, the profile',
              'x': 'X, 1,080 by 1,350 px', 'x-feed': 'X, in a 390 px feed', 'threads': 'Threads, 1,080 by 1,350 px',
              'threads-feed': 'Threads, in a 390 px feed', 'portrait': '1,080 by 1,350 px, the one Instagram posts',
              'square': '1,080 by 1,080 px, the second crop', 'feed': 'in a 390 px feed', 'x-grid': 'X’s grid of four',
              'x-card': 'a link on X', 'threads-card': 'a link on Threads',
              'slide-1': 'slide 1', 'slide-2': 'slide 2', 'slide-3': 'slide 3', 'slide-4': 'slide 4', 'slide-5': 'slide 5',
              'slide-6': 'slide 6', 'story': '1,080 by 1,920 px',
              'scale': 'shown at {pct} percent on a 1440 px screen', 'true': 'true size on a 1440 px screen'}
# chat 14 (DD-4e): the line over each new row of frames, the lines that open a frame's export on a phone (AL-71, DR-332)
# and the PDF's line; drafts for the editor
VIEW_WORDS.update({
    'youtube-sizes': 'YouTube, measured and stated', 'tiktok-sizes': 'TikTok, measured', 'linkedin-sizes': 'LinkedIn, measured',
    '1920-title': 'The title frame, 1,920 by 1,080 px', '1080-title': 'The title frame, 1,080 by 1,920 px',
    '1920-end': 'The end frame, 1,920 by 1,080 px', '1080-end': 'The end frame, 1,080 by 1,920 px',
    '1920-s04': 'At 0:08, 1,920 by 1,080 px', '1080-s04-whole': 'At 0:08 with the whole source line, 1,080 by 1,920 px',
    '1080-s04-short': 'At 0:08 with a short source line, 1,080 by 1,920 px',  # DR-373: version B, the upright cut
    '1920-host': 'The host frame, 1,920 by 1,080 px', '1080-host': 'The host frame, 1,080 by 1,920 px',
    'banner': 'The banner, 2,560 by 1,440 px', 'banner-devices': 'The web band in three windows',
    'channel-1440': '1440 px, the channel', 'channel-390': '390 px, the channel',
    'thumbnail': 'The thumbnail, 3,840 by 2,160 px', 'thumbnail-feed-360': 'In a 360 px phone feed',
    'shorts-cover': 'The Shorts cover, 2,160 by 3,840 px', 'shorts-cover-4x5': 'Cut to 4:5',
    'photo-1': 'Photo 1', 'photo-2': 'Photo 2', 'photo-3': 'Photo 3', 'photo-4': 'Photo 4', 'photo-5': 'Photo 5',
    'photo-2-app-390': 'Photo 2 in TikTok on a 390 px phone',
    'company-cover': 'The company cover, 1,512 by 256 px', 'personal-cover': 'The profile cover, 1,584 by 396 px',
    'company-1440': '1440 px, the company page', 'company-390': '390 px, the company page',
    'personal-1440': '1440 px, the founder’s profile, our estimate', 'personal-390': '390 px, the founder’s profile, our estimate',
    'page-1': 'Page 1', 'page-2': 'Page 2', 'page-3': 'Page 3', 'page-4': 'Page 4', 'page-5': 'Page 5', 'page-6': 'Page 6',
    'linkedin': 'LinkedIn, 1,080 by 1,350 px', 'linkedin-feed': 'In LinkedIn’s feed', 'linkedin-card': 'A link on LinkedIn',
    'drawn': 'drawn 278 px wide on a 1440 px screen',
    'frame_line': 'Open the {size} frame at true size',
    # chat 14b (AX-5): a post's line names the file, since a plate may hold two of one size (the design director's drafts)
    'post_line': 'Open {name}, {size}, at true size',
    # CD-M7 (chat 14b): Rule 23.20's table, where a photo draws S20 (the design director's draft)
    'chart_block': 'Chart S20, the homeownership rate by age in 2015 and 2025, as our chart kit draws it',
    'line_names': {'A30 header': 'X’s header', 'A33 x': 'the card for X', 'A33 threads': 'the card for Threads',
                   'A33 linkedin': 'the card for LinkedIn', 'A34 portrait': 'the portrait card',
                   'A34 square': 'the square card', 'A36 story': 'the story', 'A37 x-card': 'the share image',
                   'A37 linkedin-card': 'the share image'},
    'wide_line': 'Open the {w} px page in the {theme} theme at true size',
    # chat 14b (AL13b-4): a page's line names its page, since Rule 23.21's plate gives way to two lines that read alike
    # and their rows' labels hide under 48em (2.4.4); the design director's drafts, for the editor to write
    'page_lines': {'channel-1440': 'Open the channel page, 1440 px wide, at true size',
                   'company-1440': 'Open the company page, 1440 px wide, at true size',
                   'personal-1440': 'Open the founder’s profile, 1440 px wide, at true size'},
    'pdf_line': 'Open the LinkedIn document, a tagged PDF of {n} pages',
})

# AL13b-7 (chat 14b, the editor's turn 5): where a plate holds more than one switch, each names its picture; the kit's
# app_plates.py writes "Show the safe areas: {name}" from the placement's data-oa-app-name
SWITCH_NAMES = {
    'A22 threads-sizes': 'the avatar’s sizes on Threads', 'A22 x-sizes': 'the avatar’s sizes on X',
    'A22 instagram-sizes': 'the avatar’s sizes on Instagram', 'A22 youtube-sizes': 'the avatar’s sizes on YouTube',
    'A22 tiktok-sizes': 'the avatar’s sizes on TikTok', 'A22 linkedin-sizes': 'the avatar’s sizes on LinkedIn',
    'A30 header': 'X’s header, 1,500 by 500', 'A30 profile-1440': 'the X profile at 1440 px',
    'A30 profile-390': 'the X profile at 390 px', 'A31 profile-1440': 'the Threads profile at 1440 px',
    'A31 profile-390': 'the Threads profile at 390 px', 'A32 profile-1440': 'the Instagram profile at 1440 px',
    'A32 profile-390': 'the Instagram profile at 390 px',
    'A33 x': 'the card for X', 'A33 x-feed': 'the card in X’s feed', 'A33 threads': 'the card for Threads',
    'A33 threads-feed': 'the card in Threads’ feed', 'A33 linkedin': 'the card for LinkedIn',
    'A33 linkedin-feed': 'the card in LinkedIn’s feed',
    'A34 portrait square': 'the portrait and square cards', 'A34 feed': 'the card in Instagram’s feed',
    'A35 slide-1 slide-2': 'slides 1 and 2', 'A35 slide-3 slide-4': 'slides 3 and 4', 'A35 slide-5 slide-6': 'slides 5 and 6',
    'A35 x-grid': 'X’s grid of four', 'A37 x-card': 'the link on X',
    'A38 1920-title': 'the title frame, 1,920 by 1,080', 'A38 1080-title': 'the title frame, 1,080 by 1,920',
    'A38 1080-end': 'the end frame, 1,080 by 1,920', 'A38 1920-s04': 'the chart frame, 1,920 by 1,080',
    'A38 1080-s04-whole': 'the chart frame, 1,080 by 1,920', 'A38 1920-host': 'the host frame, 1,920 by 1,080',
    'A38 1080-host': 'the host frame, 1,080 by 1,920',
    'A38 1080-s04-short': 'the chart frame, 1,080 by 1,920',  # DR-373: version B, the upright cut
    'A39 banner': 'the banner, 2,560 by 1,440', 'A39 banner-devices': 'the banner’s band in three windows',
    'A39 channel-390': 'the channel at 390 px', 'A39 channel-1440': 'the channel at 1440 px',
    'A39 thumbnail': 'the thumbnail, 3,840 by 2,160', 'A39 thumbnail-feed-360': 'the thumbnail in a phone’s feed',
    'A39 shorts-cover': 'the Shorts cover, 2,160 by 3,840', 'A39 shorts-cover-4x5': 'the Shorts cover cut to 4:5',
    'A40 photo-1': 'photo 1', 'A40 photo-2': 'photo 2', 'A40 photo-3': 'photo 3', 'A40 photo-4': 'photo 4',
    'A40 photo-5': 'photo 5', 'A40 photo-2-app-390': 'photo 2 in TikTok on a phone',
    'A41 company-cover': 'the company cover', 'A41 personal-cover': 'the profile cover',
    'A41 company-390': 'the company page at 390 px', 'A41 personal-390': 'the founder’s profile at 390 px',
    'A41 company-1440': 'the company page at 1440 px', 'A41 personal-1440': 'the founder’s profile at 1440 px',
    'A43 page-1': 'page 1', 'A43 page-2': 'page 2', 'A43 page-3': 'page 3', 'A43 page-4': 'page 4', 'A43 page-5': 'page 5',
    'A43 page-6': 'page 6',
}

WCAG = {'23.2': ['1.4.3'], '23.3': ['1.1.1'], '23.7': ['1.3.2'], '23.10': ['1.1.1']}
TOKENS = {
    '23.1': ['oa.component.appIcon.tile', 'oa.component.appIcon.accent'],
    '23.2': ['oa.type.title', 'oa.type.figure', 'oa.color.surface.charcoal', 'oa.color.text.secondary.onCharcoal'],
    '23.3': ['oa.type.bodySmall'],
    '23.4': ['oa.type.section', 'oa.color.surface.newsprint', 'oa.color.surface.charcoal'],
    '23.5': ['oa.color.surface.newsprint', 'oa.color.surface.charcoal'],
    '23.6': ['oa.component.appIcon.tile'],
    '23.7': ['oa.type.h3', 'oa.color.surface.charcoal'],
    '23.8': ['oa.color.surface.charcoal'],
    '23.9': ['oa.color.surface.newsprint'],
    '23.10': ['oa.type.title', 'oa.type.figure', 'oa.color.surface.charcoal'],
}
RELATED = {
    '23.1': (['03', '04', '22'], ['03.7', '04.7', '22.2']),
    '23.2': (['06', '08', '14'], ['06.3', '08.2', '14.141']),
    '23.3': (['16', '19'], ['16.7', '19.4']),
    '23.4': (['02', '04'], ['02.23', '04.7']),
    '23.5': (['20'], ['20.10', '23.2']),
    '23.6': (['22'], ['23.1', '23.2']),
    '23.7': (['11', '14'], ['11.4', '14.141']),
    '23.8': (['14'], ['14.141', '23.2']),
    '23.9': (['14'], ['14.141']),
    '23.10': (['14', '16'], ['14.141', '16.7']),
}
# chat 14 (DD-4e); the WCAG rows are the design director's suggestion, for the accessibility lead's word
# chat 14b, the editor (AL14-3, AL14-8): each criterion a row names is one the rule's words state; 23.12's Flashes row states
# 2.3.1, 23.13's Voice row states 1.2.5, and 23.19 states sizes only, so it names none
WCAG.update({'23.11': ['1.2.2'], '23.12': ['1.2.5', '2.3.1'], '23.13': ['1.2.5'], '23.14': ['1.2.2'],
             '23.16': ['1.1.1'], '23.20': ['1.1.1'], '23.21': ['1.1.1'], '23.22': ['1.1.1'],
             '23.23': ['1.1.1', '1.3.1', '1.3.2', '2.4.2', '3.1.1']})
TOKENS.update({
    '23.11': ['oa.color.surface.newsprint', 'oa.color.surface.charcoal'], '23.12': ['oa.type.title', 'oa.type.h3'],
    '23.13': ['oa.color.surface.charcoal'], '23.14': ['oa.color.surface.newsprint'],
    '23.15': ['oa.type.section', 'oa.color.surface.charcoal'], '23.16': ['oa.type.section', 'oa.color.surface.charcoal'],
    '23.17': ['oa.type.section'], '23.18': ['oa.color.surface.newsprint'], '23.19': ['oa.color.surface.charcoal'],
    '23.20': ['oa.type.bodySmall'], '23.21': ['oa.type.section', 'oa.color.surface.charcoal', 'oa.component.appIcon.tile'],
    '23.22': ['oa.type.title', 'oa.type.figure'], '23.23': ['oa.type.h3', 'oa.color.surface.charcoal'],
    '23.24': ['oa.color.surface.newsprint'],
})
RELATED.update({
    '23.11': (['16'], ['16.10', '16.11']), '23.12': (['02', '16'], ['02.24', '16.10']),
    '23.13': (['13', '16'], ['13.6', '16.10']), '23.14': (['16'], ['16.10', '16.11']),
    '23.15': (['02'], ['02.23', '23.4']), '23.16': (['16'], ['16.10', '23.3']), '23.17': (['16'], ['23.16']),
    '23.18': (['16'], ['16.10', '23.11']), '23.19': (['11', '14'], ['14.141', '23.7']), '23.20': (['19'], ['19.4', '23.3']),
    '23.21': (['04'], ['04.7', '23.4']), '23.22': (['14'], ['14.141', '23.2']), '23.23': (['14', '19'], ['14.141', '19.4']),
    '23.24': (['20'], ['20.10', '23.5']),
})


# ================================================================================================ LAYOUT
def ty(name):
    return ctx.ty(name)


BASE = (
    f'.w{{{ty("body")};color:var(--oa-color-text-primary);max-width:100%}}:where(.w) :where(p){{margin:0}}.w *{{box-sizing:border-box}}'
    f'.lab{{{ty("label")};margin:0 0 12px}}.sec{{color:var(--oa-color-text-secondary)}}'
    f'.sm{{{ty("bodySmall")}}}.cap{{{ty("caption")};color:var(--oa-color-text-secondary)}}'
    '.row{display:flex;flex-wrap:wrap;gap:16px 24px;align-items:flex-start}'
    '.mk{display:inline-block;line-height:0;flex:none}'
)


def css(extra=''):
    return f'<style>{BASE}{extra}</style>'


def _split_top(sel):
    parts, depth, cur = [], 0, ''
    for c in sel:
        depth += {'(': 1, '[': 1, ')': -1, ']': -1}.get(c, 0)
        if c == ',' and depth == 0:
            parts.append(cur)
            cur = ''
        else:
            cur += c
    return parts + [cur]


def prune_css(css_, used):
    out, i = [], 0
    while i < len(css_):
        j = css_.find('{', i)
        if j < 0:
            out.append(css_[i:])
            break
        sel = css_[i:j].strip()
        depth, k = 0, j
        while True:
            if css_[k] == '{':
                depth += 1
            elif css_[k] == '}':
                depth -= 1
                if depth == 0:
                    break
            k += 1
        body = css_[j + 1:k]
        if sel.startswith(('@media', '@container', '@supports')):
            inner = prune_css(body, used)
            if inner.strip():
                out.append(f'{sel}{{{inner}}}')
        elif sel.startswith('@'):
            out.append(f'{sel}{{{body}}}')
        else:
            keep = [p for p in _split_top(sel) if all(c in used for c in re.findall(r'\.([A-Za-z][\w-]*)', p))]
            if keep:
                out.append(','.join(keep) + '{' + body + '}')
        i = k + 1
    return ''.join(out)


def prune(html):
    bare = re.sub(r'<style\b[^>]*>.*?</style>', '', html, flags=re.S)
    used = {c for v in re.findall(r'class="([^"]*)"', bare) for c in v.split()}
    out = re.sub(r'(<style\b[^>]*>)(.*?)(</style>)', lambda m: m.group(1) + prune_css(m.group(2), used) + m.group(3),
                 html, flags=re.S)
    return out.replace('<style></style>', '')


def master(path, w, h, style, red='signature', alt=''):
    dr = f' data-red="{red}"' if red else ''
    return (f'<span class="mk"{dr}><img data-inline src="{path}" alt="{alt}" width="{w}" height="{h}" '
            f'style="{style}"></span>')


L8 = 'work/build/assets/identity/lockups/20261229_L8-Monogram-Master.svg'
INK_CHAR = ('color:var(--oa-color-text-primary-on-charcoal);--amp:var(--oa-color-identity-signature-on-charcoal);'
            '--lever:var(--oa-color-identity-signature-on-charcoal);--link:var(--oa-color-text-primary-on-charcoal);'
            '--line:var(--oa-color-text-primary-on-charcoal)')


def spec(sid, html, rule, alt, kit_inputs=(), **kw):
    kw.setdefault('readable', True)
    ctx.spec(sid, prune(html), CH, rule, alt, **kw)
    if kit_inputs:
        ctx.specs[sid]['meta']['kit_inputs'] = {str(f.relative_to(ROOT)): hashlib.sha256(f.read_bytes()).hexdigest()
                                                for f in kit_inputs}
    return sid


class Waiting(Exception):
    """A plate whose frames come from the kit's output, which does not exist yet."""


def kit_plate(aid):
    f = KIT_PLATES / f'{aid.lower()}.json'
    if not f.exists():
        raise Waiting(f'the kit has not drawn {aid} yet (work/build/app-kit/plates/{aid.lower()}.json)')
    return json.loads(f.read_text())


def app(aid, views=None, switch=None):
    """The kit's placeholder (contract C4). switch "on" opens the plate with its overlay showing, for a rule the overlay
    teaches (DQ-4), as chapter 22's Rule 22.7 does"""
    kit_plate(aid)
    v = f' data-oa-app-views="{views}"' if views else ''
    sw = f' data-oa-app-switch="{switch}"' if switch else ''
    nm = SWITCH_NAMES.get(f'{aid} {views}')
    nm = f' data-oa-app-name="{_esc(nm)}"' if nm else ''
    return f'<div data-oa-app="{aid}"{v}{sw}{nm}></div>'


ROWS_CSS_0 = '.rw2+.rw2{margin-top:32px}'

# DQ-4 (the design director's ruling, chat 14): the overlay's key for one row of views, from the kit's plate: live text in
# the caption style under the frames, each numeral in the label style, shown and hidden with the plate's switch
LG_CSS = (f'.lg{{display:none;margin:8px 0 0;padding:0;list-style:none;{ty("caption")};color:var(--oa-color-text-secondary)}}'
          '.lg li{margin:4px 0 0}.rw2:has(input:checked) .lg{display:block}'
          f'.lgn{{display:inline-block;min-width:1.5em;{ty("label")};color:var(--oa-color-text-primary)}}')


def _esc(s):
    return str(s).replace('&', '&amp;').replace('<', '&lt;').replace('>', '&gt;')


def legend(aid, keys):
    f = KIT_PLATES / f'{aid.lower()}.json'
    if not f.exists():
        return ''
    by = {v['key']: v for v in json.loads(f.read_text()).get('views', [])}
    seen = []
    for k in keys:
        for e in by.get(k, {}).get('legend', []):
            if (e['n'], e['words']) not in seen:
                seen.append((e['n'], e['words']))
    lg = ('<ul class="lg">' + ''.join(f'<li><span class="lgn">{n}</span> {_esc(w)}</li>' for n, w in sorted(seen, key=lambda x: x[0]))
          + '</ul>') if seen else ''
    return lg + measure_lines(aid, keys, by)


# DR-378 (W3; the design director's contract L, chat 14d): a measure note drawn inside a frame shown below true size leaves
# the frame, where the kit keeps its box blank, and prints as a line under it: the editor's words in
# PAGES[aid]['legend_lines'][view], carried by the kit into the plate's view as `lines`, so a line shows exactly when its
# frame has dropped the note. The legend's type and ink with no numeral, since no box in the frame keys it, and no display
# rule: the line describes the frame, so it shows with the safe areas on or off. Its style is a block of its own, which the
# pruning drops from every plate without a line, so the numbered legend's shared block stays as it is
LM_CSS = (f'.lgm{{margin:8px 0 0;padding:0;list-style:none;{ty("caption")};color:var(--oa-color-text-secondary)}}'
          '.lgm li{margin:4px 0 0}')
LM_STYLE = f'<style>{LM_CSS}</style>'
REPORT = []
_NOTE = re.compile(r'data-kit-label="estimate"[^>]*>([^<]+)<')


def measure_lines(aid, keys, by):
    want = (PAGES.get(aid) or {}).get('legend_lines') or {}
    out = []
    for k in keys:
        got = by.get(k, {}).get('lines')
        if k in want and got is None:
            REPORT.append(f'{aid} {k}: the kit has not drawn it with its legend lines yet, so its notes stay in the frame')
        elif got is not None and list(got) != list(want.get(k) or []):
            REPORT.append(f'{aid} {k}: the plate’s legend lines differ from the generator’s; rebuild {aid}')
        out += list(got or [])
    return ('<ul class="lgm">' + ''.join(f'<li>{_esc(w)}</li>' for w in out) + '</ul>') if out else ''


def note_report(aid, keys, sc):
    """Contract L4e: every frame placed below true size whose plate still draws a note inside it."""
    if sc is None or sc >= 0.995:
        return
    by = {v['key']: v for v in json.loads((KIT_PLATES / f'{aid.lower()}.json').read_text()).get('views', [])}
    for k in keys:
        n = [x for x in _NOTE.findall(by.get(k, {}).get('html', '')) if x.strip()]
        if n:
            REPORT.append(f'{aid} {k}: shown at {round(sc * 100)} percent with {len(n)} note(s) inside the frame (DR-378)')

# the legend's style in a block of its own, so the rows' block stays the one chapters 20 and 21 share (C1's step 3a draws
# it once for every plate that carries it), and the generator's pruning drops it where a plate has no legend
LG_STYLE = f'<style>{LG_CSS}</style>'
ROWS_CSS = ROWS_CSS_0
STAGE_1440 = 722


def row_scale(aid, keys):
    f = KIT_PLATES / f'{aid.lower()}.json'
    if not f.exists():
        return None
    by = {v['key']: v for v in json.loads(f.read_text()).get('views', [])}
    if any(k not in by for k in keys):
        return None
    room = STAGE_1440 - 16 * (len(keys) - 1) - 2 * len(keys)
    return min(1.0, room / sum(by[k]['w'] for k in keys))


def scale_words(aid, keys):
    sc = row_scale(aid, keys)
    if sc is None or 'scale' not in VIEW_WORDS:
        return ''
    if sc >= 0.995:
        return ', ' + VIEW_WORDS['true']
    return ', ' + VIEW_WORDS['scale'].format(pct=int(5 * round(sc * 100 / 5)))


def rows(aid, layout):
    for r in layout:
        note_report(aid, r, row_scale(aid, r))
    return ''.join(f'<div class="rw2"><p class="lab sec">{" · ".join(VIEW_WORDS[v] for v in r)}{scale_words(aid, r)}</p>'
                   f'{app(aid, " ".join(r))}{legend(aid, r)}</div>' for r in layout)


def kit_correct(sid, rid, parts, notes):
    r = R[rid]
    html = css(ROWS_CSS) + LG_STYLE + LM_STYLE + '<div class="w">' + ''.join(rows(aid, layout) for aid, layout in parts) + '</div>'
    return spec(sid, html, rid, r['correct_alt'], kit_inputs=[KIT_PLATES / f'{a.lower()}.json' for a, _ in parts],
                notes=notes)


# A card drawn to its frame's scale (cqi), for the failure plates: 1,080 px wide is 100cqi, so 36 px is 3.333cqi
# CD-S8 (chat 14b): a card for a failure plate is the correct card redrawn whole, with A01's layout (social-post.mjs) in its
# frame's scale: 1,080 px wide is 100cqi, so 64 px is 5.926cqi and 36 px 3.333cqi. Each failure changes one thing. Every word
# is the correct card's, read from PAGES['A33'], and the sign-off is the lockmark's 48 px master at 96 px, Rule 08.2's place
CARD = ('.cd{position:relative;container-type:inline-size;width:min(100%,24rem);aspect-ratio:1080/1350;overflow:hidden;'
        'background:var(--oa-color-surface-newsprint);color:var(--oa-color-text-primary-on-newsprint);'
        'border:1px solid var(--oa-color-border-hairline-on-newsprint)}'
        '.cd .tp{position:absolute;left:5.926cqi;top:5.926cqi;width:88.148cqi}'
        '.cd .k{font-family:var(--oa-type-h3-font-family);font-weight:800;font-size:3.333cqi;line-height:1.08;'
        'letter-spacing:-0.01em}.cd .ks{color:var(--oa-color-text-secondary-on-newsprint)}'
        '.cd .h{margin-top:3.704cqi;font-family:var(--oa-type-title-font-family);font-weight:var(--oa-type-title-font-weight);'
        'font-size:10.185cqi;line-height:var(--oa-type-title-line-height);letter-spacing:var(--oa-type-title-letter-spacing)}'
        '.cd .ln{display:block;white-space:nowrap}'
        # Apply 2 (B23, FE9-08; B05): the redrawn card follows the correct card, so a failure card still differs from it in
        # its one fault alone: the figure at 240 px of 1,080 on one line, 64 px under the headline, and the wordmark 456 px
        # wide at the band's top left, with the band's top padding 162 px
        '.cd .f{margin-top:5.926cqi;font-family:var(--oa-type-figure-font-family);font-weight:var(--oa-type-figure-font-weight);'
        'font-size:22.222cqi;line-height:var(--oa-type-figure-line-height);letter-spacing:var(--oa-type-figure-letter-spacing);'
        'white-space:nowrap}'
        '.cd .wh,.cd .cx{font-family:var(--oa-type-body-font-family);font-size:3.333cqi;line-height:4.352cqi;text-wrap:balance}'
        '.cd .wh{margin-top:1.481cqi;font-weight:600}.cd .cx{margin-top:0.741cqi;font-weight:400}'
        '.cd .bd{position:absolute;left:0;right:0;bottom:0;padding:15cqi 5.926cqi 5.926cqi;background:var(--oa-color-surface-charcoal)}'
        '.cd .wm{position:absolute;left:5.926cqi;top:5.926cqi;width:42.222cqi;line-height:0}.cd .wm svg{display:block;width:100%;height:auto}'
        '.cd .src{width:76.296cqi;font-family:var(--oa-type-body-font-family);font-size:3.333cqi;line-height:4.352cqi;'
        'color:var(--oa-color-text-secondary-on-charcoal)}'
        '.cd .sg{position:absolute;left:85.185cqi;top:110.185cqi;width:8.889cqi;line-height:0}.cd .sg svg{display:block;width:100%;height:auto}'
        '.cd .box{position:absolute;left:3.125cqi;top:0;width:93.75cqi;height:100%;'
        'outline:2px dashed var(--oa-color-text-primary-on-newsprint);outline-offset:-2px}'
        # the faults: the source line at 24 px across the card's whole width, under the wordmark in a band as tall as the
        # correct X card's (367 px with the wordmark, read from its export), so it stays clear of the sign-off (Rule 23.2);
        # the top block's 64 px margin dropped to 8 px, its lines run to that width (Rule 23.8)
        '.cd .bd24{height:33.981cqi}.cd .src24{width:auto;margin:0 -5.37cqi;font-size:2.222cqi;line-height:2.87cqi}'
        '.cd .tp8{left:0.741cqi;width:98.519cqi}.cd .tp8 .wh,.cd .tp8 .cx{text-wrap:wrap}')
# Apply 3b (C1, DR-492): a card's 96 px sign-off draws the lockmark's smooth display master, as the kit's cards do
LOCKD = 'work/build/assets/identity/lockmark/20261229_Lockmark-Smooth-Display-Master.svg'
WORDMARK = 'work/build/assets/identity/wordmark/20261229_Wordmark-Display-Master.svg'


def card_words(c):
    """Every word a failure card shows, in reading order, for its alt (AL-63)."""
    a = PAGES['A33'][c]
    return [a['kicker'][0] + a['kicker'][1], ' '.join(a['headline']), a['figure'], a['counts'], a['context'], a['source']]


def _card_fail_alt(r, c):
    """A redrawn failure card's alt: the editor's words, then every word the card shows (AL-63, D4-299)."""
    return f'{r["failure_alt"]} Its words: ' + '; '.join(f'“{w}”' for w in card_words(c)) + '.'


def card_html(c, fault=None, box=True):
    a = PAGES['A33'][c]
    tp = 'tp tp8' if fault == 'margin' else 'tp'
    src = 'src src24' if fault == 'source' else 'src'
    return (f'<div class="cd"><div class="{tp}"><p class="k">{_esc(a["kicker"][0])}<span class="ks">{_esc(a["kicker"][1])}</span></p>'
            f'<p class="h"><span class="ln">{_esc(a["headline"][0])}</span><span class="ln">{_esc(a["headline"][1])}</span></p>'
            f'<p class="f">{_esc(a["figure"])}</p><p class="wh">{_esc(a["counts"])}</p><p class="cx">{_esc(a["context"])}</p></div>'
            # DQ-5 (chat 14): the source line sits inside the band it is drawn on, so its ground is the band's Charcoal
            f'<div class="{"bd bd24" if fault == "source" else "bd"}"><span class="wm">{master(WORDMARK, 456, 50.34, INK_CHAR)}</span>'
            f'<p class="{src}">{_esc(a["source"])}</p></div>'
            f'<span class="sg">{master(LOCKD, 96, 96, INK_CHAR)}</span>'
            + ('<div class="box"></div>' if box else '') + '</div>')


# ------------------------------------------------------------------------------------------------ the plates
def s_opener():
    html = css(ROWS_CSS) + LG_STYLE + LM_STYLE + f'<div class="w">{rows("A32", [["profile-1440"]])}{rows("A30", [["profile-390"]])}</div>'
    return spec('s-23-opener', html, None, W['opener_alt'], kit_inputs=[KIT_PLATES / 'a32.json', KIT_PLATES / 'a30.json'],
                notes='Drawn by the application kit: A32’s profile at 1440 px and A30’s at 390 px.')


def s23_1_correct():
    # chat 14 (DD-4b to DD-4d): YouTube's, TikTok's and LinkedIn's rows join once the kit draws them in A22
    layout = [['threads-sizes'], ['x-sizes'], ['instagram-sizes']]
    more = [['youtube-sizes'], ['tiktok-sizes'], ['linkedin-sizes']]
    if all(k[0] in views_of('A22') for k in more):
        layout += more
    return kit_correct('s-23-1-correct', '23.1', [('A22', layout)],
                       'Drawn by the application kit (A22, chapter 23’s views).')


CIRC = ('.ci{display:flex;align-items:center;justify-content:center;width:12rem;aspect-ratio:1;border-radius:50%;'
        # CD-S8 (chat 14b): the circle the app cuts, drawn as a dashed edge, as A22's overlay draws it, so on the Charcoal
        # stage the reader sees where the cut falls
        'overflow:hidden;background:var(--oa-color-surface-charcoal);'
        'border:2px dashed var(--oa-color-text-primary-on-charcoal)}.ci .mk{width:15rem;flex:none}'
        '.ci img{width:100%;height:auto}')


def s23_1_failure():
    r = R['23.1']
    html = css(CIRC) + f'<div class="w"><div class="ci">{master(L8, 240, 86.5, INK_CHAR)}</div></div>'
    return spec('s-23-1-failure', html, '23.1', r['failure_alt'], surface='charcoal',
                notes='A drawing of a fault: L8 set across a circle, which cuts its O and A.')


def s23_2_correct():
    # DD-3: each feed view in a row of its own, so it draws at true size beside nothing wider (one scale a row, contract C4)
    return kit_correct2('s-23-2-correct', '23.2', frows('A33', [['x'], ['x-feed'], ['threads'], ['threads-feed']]), ['A33'],
                        'Drawn by the application kit (A33, A01’s layout with chapter 23’s words).')


def s23_2_failure():
    r = R['23.2']
    html = css(CARD) + f'<div class="w">{card_html("x", fault="source")}</div>'
    return spec('s-23-2-failure', html, '23.2', _card_fail_alt(r, 'x'), exempt=['scale', 'size'], readable=False,
                notes='A drawing of a fault: the correct X card redrawn whole to its frame’s scale (cqi, CD-S8), its one '
                      'fault the source line at 24 px of 1,080 across the card’s whole width, past the dashed 3:4 box.')


TABLE = (f'.tb{{border-collapse:collapse;width:100%;{ty("bodySmall")}}}'
         '.tb th,.tb td{text-align:left;vertical-align:top;padding:8px 12px 8px 0;'
         'border-bottom:1px solid var(--oa-color-border-hairline)}'
         f'.tb th{{{ty("label")}}}'
         '@container (max-width:30em){.tb thead{display:none}.tb tr{display:block;padding:8px 0;'
         'border-bottom:1px solid var(--oa-color-border-hairline)}.tb td{display:block;border:0;padding:2px 0}}')

# CD-S11 (chat 14b): a file name as typed: Inter's contextual alternates draw the x in 1080x1350 as a times sign
FN = '.tb td.fn{font-variant-ligatures:no-contextual}'

def s23_3_correct():
    r = R['23.3']
    h = r['table_head']
    # each post's short alt, its full alt where the editor has written one and the table's head names a fourth column
    # (AL-45: 'Post', 'Short alt', 'Full alt', 'Post words'), and its words
    a33, a34, a35 = PAGES['A33'], PAGES['A34'], PAGES['A35']
    items = [('X', a33['x']['alt_short'], a33['x'].get('alt'), a33['x']['post']),
             ('Threads', a33['threads']['alt_short'], a33['threads'].get('alt'), a33['threads']['post']),
             ('Instagram', a34.get('alt_short', S95['alt']), a34.get('alt'), a34['post']),
             ('The carousel', a35.get('alt_short', a35['finding']), a35.get('alt'), a35['post'])]
    full = len(h) == 4
    if full and not all(f for _, _, f, _ in items):
        stop('PAGES', 'Rule 23.3’s table names a full alt column, and a post has no full alt (alt) yet')
    cols = (lambda a, b, f, c: (a, b, f, c)) if full else (lambda a, b, f, c: (a, b, c))
    body = ''.join('<tr>' + ''.join(f'<td data-k="{k}">{v}</td>' for k, v in zip(h, cols(*it))) + '</tr>' for it in items)
    html = (css(TABLE) + '<div class="w"><table class="tb"><thead><tr>' + ''.join(f'<th scope="col">{x}</th>' for x in h)
            + f'</tr></thead><tbody>{body}</tbody></table></div>')
    return spec('s-23-3-correct', html, '23.3', r['correct_alt'],
                notes='Written by this generator from each post’s words; the full alts are the kit’s, in each plate.')


PAIR = ('.pr{display:grid;gap:12px;max-width:36rem;padding:20px;background:var(--oa-color-surface-newsprint);'
        'border:1px solid var(--oa-color-border-hairline-on-newsprint)}')


def s23_3_failure():
    r = R['23.3']
    html = (css(PAIR) + f'<div class="w"><div class="pr"><p class="lab sec">Alt</p><p class="sm">{r["fail_alt"]}</p>'
            f'<p class="lab sec">Post</p><p class="sm">{r["fail_post"]}</p></div></div>')
    return spec('s-23-3-failure', html, '23.3', r['failure_alt'],
                notes='A drawing of a fault: an alt that names the kind of picture, and post words with no source.')


def s23_4_correct():
    # chat 14b (AL13b-4): the header file's frame gains its line under 48em; X's profile at 1440 is a column of a page, a
    # part with no file of its own, so it stays a frame (D4-557)
    return kit_correct2('s-23-4-correct', '23.4', frows('A30', [['header'], ['profile-1440'], ['profile-390']]), ['A30'],
                        'Drawn by the application kit (A30); every position on X’s page is our estimate.')


HEAD = ('.hd{position:relative;container-type:inline-size;width:min(100%,37.5rem);aspect-ratio:3/1;overflow:hidden;'
        'background:var(--oa-color-surface-newsprint);border:1px solid var(--oa-color-border-hairline-on-newsprint)}'
        '.hd .t{position:absolute;left:4cqi;bottom:6cqi;font-family:var(--oa-type-section-font-family);'
        'font-weight:var(--oa-type-section-font-weight);font-size:5.33cqi;line-height:var(--oa-type-section-line-height)}'
        '.hd .av{position:absolute;left:2cqi;bottom:-8cqi;width:22cqi;aspect-ratio:1;border-radius:50%;'
        'background:var(--oa-color-surface-charcoal);border:0.6cqi solid var(--oa-color-surface-white)}')


def s23_4_failure():
    r = R['23.4']
    a = PAGES['A30']['tagline']
    html = css(HEAD) + f'<div class="w"><div class="hd"><p class="t">{a[0]}<br> {a[1]}</p><div class="av"></div></div></div>'
    return spec('s-23-4-failure', html, '23.4', r['failure_alt'], exempt=['scale', 'size'], readable=False,
                notes='A drawing of a fault: the header drawn to its frame’s scale (cqi), the tagline at its lower left '
                      'under the avatar’s circle.')


def s23_5_correct():
    return kit_correct2('s-23-5-correct', '23.5', frows('A35', [['x-grid']]) + frows('A37', [['x-card']]), ['A35', 'A37'],
                        'Drawn by the application kit (A35’s four squares in X’s grid, and A37).')


GRID = ('.gd{display:grid;grid-template-columns:1fr 1fr;gap:4px;width:min(100%,24rem)}'
        '.gd div{container-type:inline-size;aspect-ratio:2/1;overflow:hidden;position:relative;'
        'background:var(--oa-color-surface-newsprint);border:1px solid var(--oa-color-border-hairline-on-newsprint)}'
        '.gd p{position:absolute;left:-6cqi;top:-14cqi;width:120cqi;font-family:var(--oa-type-h3-font-family);'
        'font-weight:var(--oa-type-h3-font-weight);font-size:12cqi;line-height:1.05}')


def s23_5_failure():
    r = R['23.5']
    sl = PAGES['A35']['slides']
    html = css(GRID) + '<div class="w"><div class="gd">' + ''.join(
        f'<div><p>{s["name"]} {s["date"]}</p></div>' for s in sl) + '</div></div>'
    return spec('s-23-5-failure', html, '23.5', r['failure_alt'], exempt=['scale', 'size'], readable=False,
                notes='A drawing of a fault: four squares drawn to their cells’ scale (cqi), their words set to the '
                      'squares’ edges and cut by the grid’s 2:1 cells.')


def s23_6_correct():
    return kit_correct('s-23-6-correct', '23.6', [('A31', [['profile-1440'], ['profile-390']])],
                       'Drawn by the application kit (A31) from the research lead’s measures of a Threads profile.')


WIDE = ('.wd{container-type:inline-size;width:min(100%,19.875rem);aspect-ratio:16/9;position:relative;overflow:hidden;'
        'background:var(--oa-color-surface-newsprint);border:1px solid var(--oa-color-border-hairline-on-newsprint)}'
        '.wd p{position:absolute;left:5cqi;top:6cqi;width:60cqi;font-family:var(--oa-font-family-reading);'
        'font-size:3.15cqi;line-height:1.4}'
        '.wd .bd{position:absolute;left:0;right:0;bottom:0;height:22cqi;background:var(--oa-color-surface-charcoal)}')


def s23_6_failure():
    r = R['23.6']
    a = PAGES['A33']['threads']
    html = css(WIDE) + f'<div class="w"><div class="wd"><p>{a["counts"]}. {a["context"]}</p><div class="bd"></div></div></div>'
    return spec('s-23-6-failure', html, '23.6', r['failure_alt'], exempt=['scale', 'size'], readable=False,
                notes='A drawing of a fault: a 1,600 by 900 card drawn at 318 px (cqi), its words at about 10 px, off '
                      'the type scale.')


def s23_7_correct():
    return kit_correct2('s-23-7-correct', '23.7',
                        frows('A35', [['slide-1', 'slide-2'], ['slide-3', 'slide-4'], ['slide-5', 'slide-6']], stack=True),
                        ['A35'], 'Drawn by the application kit (A35, the six slides).')


SLIDES = ('.sl{display:flex;gap:12px;flex-wrap:wrap}'
          '.sl div{container-type:inline-size;width:min(100%,14rem);aspect-ratio:1080/1350;position:relative;'
          'background:var(--oa-color-surface-newsprint);border:1px solid var(--oa-color-border-hairline-on-newsprint)}'
          '.sl p{position:absolute;left:5.93cqi;top:30cqi;width:88cqi;font-family:var(--oa-font-family-reading);'
          'font-size:5.5cqi;line-height:1.3}'
          '.sl i{position:absolute;left:0;right:0;bottom:0;height:16.6%;background:var(--oa-color-surface-charcoal)}')


def s23_7_failure():
    r = R['23.7']
    a, b = r['fail_words']
    html = css(SLIDES) + f'<div class="w"><div class="sl"><div><p>{a}</p><i></i></div><div><p>{b}</p><i></i></div></div></div>'
    return spec('s-23-7-failure', html, '23.7', r['failure_alt'], exempt=['scale', 'size'], readable=False,
                notes='A drawing of a fault: two slides drawn to their frames’ scale (cqi), one sentence split between '
                      'them.')


def s23_8_correct():
    return kit_correct('s-23-8-correct', '23.8', [('A32', [['profile-1440'], ['profile-390']])],
                       'Drawn by the application kit (A32); every position on Instagram’s page is our estimate.')


def s23_8_failure():
    r = R['23.8']
    html = css(CARD) + f'<div class="w">{card_html("threads", fault="margin")}</div>'
    return spec('s-23-8-failure', html, '23.8', _card_fail_alt(r, 'threads'), exempt=['scale', 'size'], readable=False,
                notes='A drawing of a fault: the correct Threads card redrawn whole to its frame’s scale (cqi, CD-S8), its '
                      'one fault the words’ 64 px margin dropped to 8 px, so the grid’s dashed 3:4 box cuts their ends.')


def s23_9_correct():
    return kit_correct2('s-23-9-correct', '23.9', frows('A34', [['portrait', 'square'], ['feed']], stack=True), ['A34'],
                        'Drawn by the application kit (A34): the chart kit’s S95 card, placed and not redrawn.')


TINY = ('.ti{container-type:inline-size;width:min(100%,22.375rem);padding:8px;background:var(--oa-color-surface-newsprint);'
        'border:1px solid var(--oa-color-border-hairline-on-newsprint)}'
        '.ti svg{display:block;width:100%;height:auto}'
        '.ti .l{font-family:var(--oa-font-family-reading);font-size:1.45cqi;color:var(--oa-color-text-secondary-on-newsprint)}')


# CD-M8 (chat 14b): a failure plate's chart is the chart kit's own drawing, made as kit-frame.mjs's chart_still() makes it
# (the kit's run_spec and draw, called through node, the kit never edited); each plate then shows it at the size that is its
# one fault. The kit's own style comes with it, and the generator's pruning keeps the rules its drawing uses
CK_JS = r"""
import path from 'path'; import fs from 'fs'; import { createRequire } from 'module';
const require = createRequire(import.meta.url);
const [ROOT, id, px] = process.argv.slice(1);
const CK = path.join(ROOT, 'work/build/chart-kit');
const m = await import(path.join(CK, 'oa-chart.mjs'));
const K = m.load_kit(), C = require(path.join(CK, 'checks.js'));
const sp = path.join(CK, 'specs', `${id}.json`);
const spec = JSON.parse(fs.readFileSync(sp, 'utf8'));
const res = m.run_spec(spec, { grounds: ['newsprint'], widths: [1440, 390], spec_path: sp, sweep: false, no_narrow: true });
const d = K.draw(spec, res.rows, { width: +px, ground: 'newsprint', tokens: m.TOK.newsprint, extra: m.extra_rows({ datasets: res.datasets }) });
const vb = d.svg.match(/viewBox="0 0 ([\d.]+) ([\d.]+)"/);
const fig = K.figure(spec, res.rows, { id: `ks-${id}`, svg: '<!--ks-->', guide: true });
const pick = (cls) => (fig.match(new RegExp(`<p class="${cls}"[^>]*>([\\s\\S]*?)</p>`)) || [null, null])[1];
const faults = [...res.faults, ...C.check_drawing(spec, d, m.TOK.newsprint, `${px} px on newsprint`)];
process.stdout.write(JSON.stringify({ svg: d.svg, w: vb ? +vb[1] : +px, h: vb ? +vb[2] : d.height, src: pick('oac-source'),
  credit: pick('oac-credit'), faults, css: m.kit_parts().css, data: spec.dataset }));
"""
_DRAWN = {}


def kit_drawing(cid, px):
    """The chart kit's drawing of a spec at px wide on Newsprint, with its source line, its credit and the kit's style"""
    import subprocess
    if (cid, px) not in _DRAWN:
        out = subprocess.run(['node', '--input-type=module', '-e', CK_JS, str(ROOT), cid, str(px)], capture_output=True,
                             text=True, cwd=str(ROOT))
        if out.returncode:
            raise SystemExit(f'the chart kit did not draw {cid} at {px} px: {out.stderr.strip()[-400:]}')
        d = json.loads(out.stdout)
        if d['faults']:
            raise SystemExit(f'the chart kit drew {cid} at {px} px with faults: {"; ".join(d["faults"][:3])}')
        _DRAWN[(cid, px)] = d
    return _DRAWN[(cid, px)]


BUILT_JS = r"""
const [ROOT, id, px, order, n] = process.argv.slice(1);
const V = await import(ROOT + '/work/build/app-kit/renderers/video-frame.mjs');
const d = await V.chart_parts(id, +px);
process.stdout.write(JSON.stringify({ whole: d.svg, svg: V.chart_build(d.svg, d.spec, JSON.parse(order), +n) }));
"""


def kit_drawing_built(cid, px, order, n):
    """Apply 2, B32: the chart kit's drawing with the first n rows of a video's build order built, cut by the application
    kit's own chart_build(), so a failure plate shows the chart in the state its frame shows. The kit is called, never
    edited; the whole drawing must be the one kit_drawing() returns."""
    import subprocess
    out = subprocess.run(['node', '--input-type=module', '-e', BUILT_JS, str(ROOT), cid, str(px), json.dumps(order), str(n)],
                         capture_output=True, text=True, cwd=str(ROOT))
    if out.returncode:
        raise SystemExit(f'the application kit did not build {cid} to {n} rows at {px} px: {out.stderr.strip()[-400:]}')
    d = json.loads(out.stdout)
    if d['whole'] != kit_drawing(cid, px)['svg']:
        raise SystemExit(f'the application kit’s drawing of {cid} at {px} px is not the chart kit’s, so its build state cannot stand in a plate')
    return d['svg']


def kit_inputs_of(cid):
    """The files a failure plate's chart reads: the spec and its data file with its sidecar"""
    ds = kit_drawing_spec(cid).get('dataset')
    ds = ds if isinstance(ds, list) else [ds]
    return ([ROOT / 'work/build/chart-kit/specs' / f'{cid}.json']
            + [ROOT / 'work/build/data' / f'{x}{e}' for x in ds for e in ('.csv', '.meta.json')
               if (ROOT / 'work/build/data' / f'{x}{e}').exists()])


def kit_drawing_spec(cid):
    return json.loads((ROOT / 'work/build/chart-kit/specs' / f'{cid}.json').read_text())


def bare_svg(svg):
    """The drawing as a picture's part: no title, description or role of its own (the plate's alt carries its words), and
    no fixed size, so it draws at its box's width"""
    svg = re.sub(r'<title>[\s\S]*?</title>|<desc>[\s\S]*?</desc>', '', svg)
    head, rest = svg.split('>', 1)
    head = re.sub(r'\s(?:role|aria-[a-z]+|width|height)="[^"]*"', '', head)
    return head + ' aria-hidden="true" focusable="false">' + rest


def svg_words(svg):
    """Every word the drawing prints, in the order it writes them"""
    out = []
    for t in re.findall(r'<text\b[^>]*>([\s\S]*?)</text>', svg):
        w = re.sub(r'<[^>]+>', '', t).replace('&amp;', '&').replace('&lt;', '<').replace('&gt;', '>').strip()
        if w:
            out.append(w)
    return out


def plain(h):
    return re.sub(r'\s+', ' ', re.sub(r'<[^>]+>', '', h or '')).replace('&amp;', '&').strip()


def kit_fail_alt(alt, words):
    """The editor's alt, then every word the picture shows (AL-63, D4-299)"""
    return alt.split(' Its words: ')[0] + ' Its words: ' + '; '.join(f'“{w}”' for w in words) + '.'


# the chart's box in a failure plate: the drawing fills the box's width, so a drawing made at w px draws at the box's
# width over w; its source block's words take the same scale (cqi of the box, 1,000 / w per kit px)
KS = ('.ks{position:relative;container-type:inline-size;background:var(--oa-color-surface-newsprint);'
      'color:var(--oa-color-text-primary-on-newsprint)}.ks>svg{display:block;width:100%;height:auto}'
      '.ksb{border-top:1px solid var(--oa-color-border-hairline-on-newsprint)}'
      '.ksl{margin:0;font-family:var(--oa-font-family-reading);color:var(--oa-color-text-secondary-on-newsprint)}'
      '.ksl b{font-weight:var(--oa-font-weight-semibold);color:var(--oa-color-text-primary-on-newsprint)}')


def kit_block(d, scale_w=None):
    """The kit's source block under its drawing (its hairline, the source line with its label, the credit), at the kit's
    own sizes on the drawing's scale: 13 px words on 18 px lines, 20 px above and 10 px inside the hairline"""
    k = 100 / (scale_w or d['w'])
    src = re.sub(r'<span class="oac-src-k">([\s\S]*?)</span>', r'<b>\1</b>', d['src'] or '')
    return (f'<div class="ksb" style="margin-top:{20 * k:.3f}cqi;padding-top:{10 * k:.3f}cqi">'
            f'<p class="ksl" style="font-size:{13 * k:.3f}cqi;line-height:{18 * k:.3f}cqi">{src}</p>'
            f'<p class="ksl" style="font-size:{13 * k:.3f}cqi;line-height:{18 * k:.3f}cqi;margin-top:{4 * k:.3f}cqi">'
            f'{d["credit"] or ""}</p></div>')


def s23_9_failure():
    r = R['23.9']
    # CD-M8: S95's figures as the chart kit draws them for a page (S19, the same dataset's page chart, at the guide's 656 px
    # column), with the kit's source block, posted as they are: a feed shows the picture 358 px wide, so its 13 px words
    # draw at 7.1 px: the one fault. The kit's social card (Rule 23.9's correct plate) redraws them at card scale
    d = kit_drawing('s19', 656)
    html = (css(KS + '.ks{width:min(100%,22.375rem);border:1px solid var(--oa-color-border-hairline-on-newsprint)}')
            + f'<style>{d["css"]}</style><div class="w"><div class="ks">{bare_svg(d["svg"])}{kit_block(d)}</div></div>')
    words = svg_words(d['svg']) + [plain(d['src']), plain(d['credit'])]
    return spec('s-23-9-failure', html, '23.9', kit_fail_alt(r['failure_alt'], words), exempt=['scale', 'size'],
                readable=False, kit_inputs=kit_inputs_of('s19'),
                notes='A drawing of a fault: the chart kit’s own page drawing of S95’s figures (S19 at 656 px, CD-M8), '
                      'with its source block, shown at a feed’s 358 px, its words at about 7 px, off the type scale. The kit '
                      'is called, never edited.')


def s23_10_correct():
    return kit_correct2('s-23-10-correct', '23.10', frows('A36', [['story']]), ['A36'],
                        'Drawn by the application kit (A36), with Meta’s safe areas in its overlay.')


STORY = ('.st{container-type:inline-size;width:min(100%,13.5rem);aspect-ratio:1080/1920;position:relative;overflow:hidden;'
         'background:var(--oa-color-surface-newsprint);border:1px solid var(--oa-color-border-hairline-on-newsprint)}'
         '.st .f{position:absolute;left:6cqi;top:132cqi;font-family:var(--oa-type-figure-font-family);'
         'font-weight:var(--oa-type-figure-font-weight);font-size:9.63cqi}'
         '.st .bar{position:absolute;left:6cqi;right:6cqi;top:150cqi;height:14cqi;border:1px solid var(--oa-color-border-strong-on-newsprint)}'
         '.st .bar span{display:block;padding:2cqi;font-family:var(--oa-font-family-reading);font-size:3.333cqi}')


def s23_10_failure():
    r = R['23.10']
    fs = PAGES['A36']['figures']
    html = (css(STORY) + f'<div class="w"><div class="st"><p class="f">{fs[0][0]} and {fs[1][0]}</p>'
            f'<div class="bar"><span>{FRAME["reply_bar"]}</span></div></div></div>')
    return spec('s-23-10-failure', html, '23.10', r['failure_alt'], exempt=['scale', 'size'], readable=False,
                notes='A drawing of a fault: a story drawn to its frame’s scale (cqi), its figures in the bottom zone '
                      'under the reply bar.')



# ================================================================================================ chat 14 LAYOUT (DD-4)
# The design director's layout turn, chat 14 (December 1, 2026): Rules 23.11 to 23.24 in groups 5 to 8, from DD-4a to
# DD-4e of work/handoffs/phase-4/20261125_Chapter-22-23-Specs.md and Engineer V's contract EV-C2 (its view keys). A new
# group joins the chapter only when every plate it needs is built, and only after the groups before it; until then the
# chapter writes as before and the build lists what waits. Rule 23.1 gains A22's YouTube, TikTok and LinkedIn rows once the
# kit draws them.
EXPORTS = ROOT / 'work/build/exports/phase-4'
EXPORT_HREF = 'exports/{file}'      # DR-332: the exports go up beside the published page, as chapter 20's lines open them
_MAN = []
_MAN_FILE = []


def _manifest():
    if not _MAN and not _MAN_FILE:
        man = sorted(EXPORTS.glob('*_Phase-4-Exports-Manifest.json'))
        _MAN_FILE.extend(man[-1:])
        _MAN.extend(json.loads(man[-1].read_text())['files'] if man else [])
    return _MAN


def export_of(aid, key, fmt='png'):
    """The export a view stands for, from the kit's manifest: its own file at its row's pixels, never an overlay twin."""
    for f in _manifest():
        if (f.get('spec') == aid and f.get('view') == key and f.get('format') == fmt and not f.get('overlay')
                and (EXPORTS / f['file']).exists()):
            return f
    return None


def views_of(aid):
    f = KIT_PLATES / f'{aid.lower()}.json'
    return {v['key']: v for v in json.loads(f.read_text()).get('views', [])} if f.exists() else {}


def appv(aid, keys, switch=None):
    """The kit's placeholder for views the kit has drawn; Waiting until every one is in its plate (a plate may exist
    with chat 13b's views only, as A22's, A33's and A37's do)."""
    by = views_of(aid)
    miss = [k for k in keys if k not in by]
    if not by or miss:
        raise Waiting(f'the kit has not drawn {aid} {", ".join(miss or keys)} yet')
    return app(aid, ' '.join(keys), switch)


# Wide frames that are not pages keep their frame and gain a line under 48em that opens their PNG at true size (AL-71);
# a wide page frame gives way to its line under 48em, its phone frames first (DR-332, chapter 20's form); A43's PDF has
# its line at every width (AL-71). Vertical frames sit in items 280 px wide, so a frame draws 278 px at every width, over
# the 270 px its overlay keys are sized for (DD-4a, DQ-4), and the items wrap to one a line on a phone.
WIDE_KEYS = {'1920-title', '1920-s04', '1920-host', '1920-end', 'banner', 'thumbnail', 'company-cover', 'personal-cover'}
# chat 14b (AL13b-4, AX-5, D4-720): the files we post that a phone shows at about a quarter of their size keep their frame
# and gain a line under 48em that names the file and opens it at true size: X's header, the cards, S95's two files and
# the story; A37's link cards open the share image they draw, once the kit exports it. A carousel or two posts in one row
# stack one a line instead (CD-M9), each then as wide as the column
POST_FILES = {('A30', 'header'): 'header', ('A33', 'x'): 'x', ('A33', 'threads'): 'threads',
              ('A33', 'linkedin'): 'linkedin', ('A34', 'portrait'): 'portrait', ('A34', 'square'): 'square',
              ('A36', 'story'): 'story', ('A37', 'x-card'): 'share', ('A37', 'linkedin-card'): 'share'}
NARROW = ('.fl{display:none}.wl{display:none}'
          '.pl{margin:8px 0 0;font:var(--oa-type-body-small)}'
          '.pl a{display:inline-flex;align-items:center;min-height:var(--oa-size-target-minimum)}'
          '.vp{display:flex;flex-wrap:wrap;gap:32px 24px;align-items:flex-start}.vi{flex:0 0 280px;max-width:100%}'
          '.vp .rw2+.rw2{margin-top:0}.vp+.rw2,.rw2+.vp,.vp+.vp{margin-top:32px}'
          '@media (max-width:47.99em){.fl{display:block;margin:8px 0 0;font:var(--oa-type-body-small)}'
          '.cs [data-oa-app]{display:block}.cs [data-oa-app]>*+*{margin-top:16px}'
          '.fl a{display:inline-flex;align-items:center;min-height:var(--oa-size-target-minimum)}'
          # chat 14b: every row before the lines keeps 32 px to the next (24 px under it and the 8 px gap), so a wide
          # frame's own line never sits 8 px over the next row's label (s-23-15, s-23-21 at 390 px)
          '.w:has(>.wln){display:flex;flex-direction:column;row-gap:8px}'
          '.w:has(>.wln)>.rw2{margin-top:0;margin-bottom:24px}.w:has(>.wln)>.wln{margin-bottom:0}.w>.wln{order:1}'
          '.w>.wln>:not(.wl){display:none}.w>.wln>.wl{display:block;margin:0;font:var(--oa-type-body-small)}'
          '.wl a{display:inline-flex;align-items:center;min-height:var(--oa-size-target-minimum)}}')

# chat 14b: the lines' style in a block of its own after the legend's, so the rows' and the legend's blocks stay
# the ones C1's step 3a draws once, in the order its cascade check keeps; pruning empties it where a plate has no line
NARROW_STYLE = f'<style>{NARROW}</style>'

def _line(cls, f, words):
    return f'<p class="{cls}"><a href="{EXPORT_HREF.format(file=f["file"])}">{_esc(words)}</a></p>'


def frame_line(aid, key):
    src = POST_FILES.get((aid, key)) or (key if key in WIDE_KEYS else None)
    f = export_of(aid, src) if src else None
    if not f:
        return ''
    name = VIEW_WORDS.get('line_names', {}).get(f'{aid} {key}')
    words = (VIEW_WORDS['post_line'].format(name=name, size=f['size']) if name
             else VIEW_WORDS['frame_line'].format(size=f['size']))
    return _line('fl', f, words)


def _page_w(key):
    m = re.search(r'-(\d{3,4})$', key)
    return int(m.group(1)) if m else None


def wide_line(aid, key):
    f = export_of(aid, key) if (_page_w(key) or 0) >= 1024 else None
    words = VIEW_WORDS.get('page_lines', {}).get(key) or VIEW_WORDS['wide_line'].format(w=_page_w(key), theme='light')
    return _line('wl', f, words) if f else ''


def frows(aid, layout, switch=None, stack=False):
    """Rows of frames, one placeholder a row, each wide frame with its line for phones (AL-71); stack: under 48em the
    row's posts stand one under another, each as wide as the column (CD-M9)"""
    for r in layout:
        note_report(aid, r, row_scale(aid, r))
    return ''.join(f'<div class="{"rw2 cs" if stack and len(r) > 1 else "rw2"}"><p class="lab sec">{" · ".join(VIEW_WORDS[v] for v in r)}{scale_words(aid, r)}</p>'
                   f'{appv(aid, r, switch)}{legend(aid, r)}{"".join(frame_line(aid, k) for k in r)}</div>' for r in layout)


def prows(aid, layout):
    """Rows of a platform's pages (DR-332): under 48em the phone frames first, and a wide page's row gives way to the
    line that opens its export, once the kit exports one; until then it stays a frame, as chapter 20's do."""
    lines = any(wide_line(aid, k) for r in layout for k in r)
    out = ''
    for r in layout:
        each = [wide_line(aid, k) for k in r]
        wl = ''.join(each) if all(each) else ''
        note_report(aid, r, row_scale(aid, r))
        cls = 'rw2 wln' if wl else 'rw2 wph' if lines and all((_page_w(k) or 9999) <= 390 for k in r) else 'rw2'
        out += (f'<div class="{cls}"><p class="lab sec">{" · ".join(VIEW_WORDS[v] for v in r)}{scale_words(aid, r)}</p>'
                f'{appv(aid, r)}{legend(aid, r)}{wl}</div>')
    return out


def vrows(aid, keys, switch=None, after=None):
    """Upright frames, each in its own 280 px item, two or more a line from 48em and one a line on a phone. after: a
    line of words under a frame, by view, after its legend (DR-373: W8 under version B), in the legend lines' style"""
    sw = switch if isinstance(switch, dict) else {k: switch for k in keys}
    tail = lambda k: f'<p class="lgm">{_esc(after[k])}</p>' if after and k in after else ''
    for k in keys:
        note_report(aid, [k], min(1.0, 278 / views_of(aid)[k]['w']) if k in views_of(aid) else None)
    items = ''.join(f'<div class="rw2 vi"><p class="lab sec">{VIEW_WORDS[k]}, {VIEW_WORDS["drawn"]}</p>'
                    f'{appv(aid, [k], sw.get(k))}{legend(aid, [k])}{tail(k)}</div>' for k in keys)
    return f'<div class="vp">{items}</div>'


def pdf_line(aid):
    f = next((x for x in _manifest() if x.get('spec') == aid and x.get('format') == 'pdf'
              and (EXPORTS / x['file']).exists()), None)
    if not f:
        raise Waiting(f'the kit has not exported {aid}’s PDF yet')
    n = len([k for k in views_of(aid) if k.startswith('page-')])
    return _line('pl', f, VIEW_WORDS['pdf_line'].format(n=n))


def kit_correct2(sid, rid, body, apps, notes, manifest=False):
    r = R[rid]
    html = css(ROWS_CSS) + LG_STYLE + LM_STYLE + NARROW_STYLE + '<div class="w">' + body + '</div>'
    inputs = [KIT_PLATES / f'{a.lower()}.json' for a in apps] + (_MAN_FILE if manifest or 'href="exports/' in body else [])
    return spec(sid, html, rid, r['correct_alt'], kit_inputs=inputs, notes=notes)


# ---- the correct plates (DD-4e)
def s23_11_correct():
    body = vrows('A38', ['1080-title', '1080-end'], 'on') + frows('A38', [['1920-title']], 'on')
    return kit_correct2('s-23-11-correct', '23.11', body, ['A38'],
                        'Drawn by the application kit (A38); the safe areas show at load, since the rule teaches them.')


def s23_12_correct():
    return kit_correct2('s-23-12-correct', '23.12', frows('A38', [['1920-end']]), ['A38'],
                        'Drawn by the application kit (A38), with YouTube’s end screen box in its overlay.')


def s23_13_correct():
    # DR-373 (board 2, A3): version B is the upright cut, its short source line on screen and the source spoken; W8's
    # line sits under its frame, after the legend, and shows with the safe areas on or off
    body = (frows('A38', [['1920-s04']])
            + vrows('A38', ['1080-s04-short'], after={'1080-s04-short': R['23.13']['upright_line']}))
    return kit_correct2('s-23-13-correct', '23.13', body, ['A38'],
                        'Drawn by the application kit (A38): S04 by the chart kit; the upright frame is version B, with a '
                        'short source line on screen and the source spoken (DR-373).')


def s23_14_correct():
    body = frows('A38', [['1920-host']]) + vrows('A38', ['1080-host'])
    return kit_correct2('s-23-14-correct', '23.14', body, ['A38'], 'Drawn by the application kit (A38).')


def s23_15_correct():
    body = (frows('A39', [['banner']], 'on') + frows('A39', [['banner-devices']])
            + prows('A39', [['channel-390'], ['channel-1440']]))
    return kit_correct2('s-23-15-correct', '23.15', body, ['A39'],
                        'Drawn by the application kit (A39); the banner’s band shows at load, since the rule teaches it.')


def s23_16_correct():
    return kit_correct2('s-23-16-correct', '23.16', frows('A39', [['thumbnail'], ['thumbnail-feed-360']]), ['A39'],
                        'Drawn by the application kit (A39).')


def s23_17_correct():
    return kit_correct2('s-23-17-correct', '23.17', vrows('A39', ['shorts-cover', 'shorts-cover-4x5'],
                                                          {'shorts-cover': 'on'}), ['A39'],
                        'Drawn by the application kit (A39); the 4:5 box shows at load, since the rule teaches it.')


def s23_18_correct():
    return kit_correct2('s-23-18-correct', '23.18', prows('A40', [['profile-390']]), ['A40'],
                        'Drawn by the application kit (A40), the cover A38’s title frame.')


def s23_19_correct():
    body = vrows('A40', [f'photo-{i}' for i in range(1, 6)]) + frows('A40', [['photo-2-app-390']])
    return kit_correct2('s-23-19-correct', '23.19', body, ['A40'], 'Drawn by the application kit (A40), S20 by the chart kit.')



def _photo_words():
    rows = []
    for i in range(1, 6):
        f = next((x for x in _manifest() if x.get('spec') == 'A40' and x.get('view') == f'photo-{i}' and x.get('words')), None)
        if not f:
            return None
        blocks = [VIEW_WORDS['chart_block'] if b is None else str(b).strip() for b in f['words']]
        rows.append(' '.join(b if b[-1:] in '.:?!' else b + '.' for b in blocks if b))
    return rows

def s23_20_correct():
    r = R['23.20']
    a = PAGES.get('A40', {})
    # CD-M7 (chat 14b): the photos' words as the renderer drew them, from each photo's manifest entry (its `words`, the drawn
    # blocks in order, the chart as null where it stands), once the kit records them; until then the editor's list
    photos, desc = _photo_words() or a.get('photos'), a.get('post_description')
    if not photos or not desc:
        raise Waiting('the editor has not written A40’s photo words and description yet (PAGES[\'A40\'])')
    h = r['table_head']
    words = lambda p: ' '.join(p) if isinstance(p, (list, tuple)) else str(p)
    body = ''.join(f'<tr><td data-k="{h[0]}">{i}</td><td data-k="{h[1]}">{_esc(words(p))}</td></tr>'
                   for i, p in enumerate(photos, 1))
    body += f'<tr><td data-k="{h[0]}">{_esc(r["fail_label"])}</td><td data-k="{h[1]}">{_esc(desc)}</td></tr>'
    html = (css(TABLE) + '<div class="w"><table class="tb"><thead><tr>' + ''.join(f'<th scope="col">{x}</th>' for x in h)
            + f'</tr></thead><tbody>{body}</tbody></table></div>')
    return spec('s-23-20-correct', html, '23.20', r['correct_alt'], kit_inputs=_MAN_FILE if _photo_words() else (),
                notes='Written by this generator from the words the kit drew on each photo (its manifest), or A40’s words '
                      'until the kit records them; the photos are the kit’s, in Rule 23.19’s plate.')


def s23_21_correct():
    body = (frows('A41', [['company-cover'], ['personal-cover']])
            + prows('A41', [['company-390'], ['personal-390'], ['company-1440'], ['personal-1440']]))
    return kit_correct2('s-23-21-correct', '23.21', body, ['A41'],
                        'Drawn by the application kit (A41); the personal page is our estimate throughout.')


def s23_22_correct():
    return kit_correct2('s-23-22-correct', '23.22', frows('A33', [['linkedin'], ['linkedin-feed']]), ['A33'],
                        'Drawn by the application kit (A33, A01’s layout with S76’s words).')


def s23_23_correct():
    body = vrows('A43', [f'page-{i}' for i in range(1, 7)]) + pdf_line('A43')
    return kit_correct2('s-23-23-correct', '23.23', body, ['A43'],
                        'Drawn by the application kit (A43) from the HTML its tagged PDF is written from.', manifest=True)


def s23_24_correct():
    return kit_correct2('s-23-24-correct', '23.24', frows('A37', [['linkedin-card']]), ['A37'],
                        'Drawn by the application kit (A37), A09’s layout with S24’s words.')


# ---- the failure plates: each draws one fault from the tokens, to its frame's scale in cqi (a 1,080 px frame is 100cqi),
# a picture whose alt carries every word it shows (D4-211, D4-299)
FV = ('.fv,.fh,.ft,.fc,.pg{position:relative;container-type:inline-size;overflow:hidden;'
      'background:var(--oa-color-surface-newsprint);color:var(--oa-color-text-primary-on-newsprint);'
      'border:1px solid var(--oa-color-border-hairline-on-newsprint)}'
      '.fv{width:min(100%,15rem);aspect-ratio:1080/1920}.fh{width:min(100%,30rem);aspect-ratio:16/9}'
      '.ft{width:min(100%,22.5rem);aspect-ratio:16/9}.fc{width:min(100%,37.5rem);aspect-ratio:1512/256}'
      '.pg{width:min(46%,11rem);aspect-ratio:1080/1350}'
      '.ab{position:absolute;margin:0}'
      '.bd2{position:absolute;left:0;right:0;margin:0;background:var(--oa-color-surface-charcoal);'
      'color:var(--oa-color-text-primary-on-charcoal)}'
      '.q{font-family:var(--oa-type-section-font-family);font-weight:var(--oa-type-section-font-weight);line-height:1.03;'
      'letter-spacing:-0.025em}'
      '.fg{font-family:var(--oa-type-figure-font-family);font-weight:var(--oa-type-figure-font-weight);line-height:1}'
      '.cp{font-family:var(--oa-type-body-font-family);font-weight:600;line-height:1.15}'
      '.pb{position:absolute;box-sizing:border-box;display:flex;align-items:center;justify-content:center;text-align:center;'
      'margin:0;border:1px solid var(--oa-color-border-strong-on-newsprint);background:var(--oa-color-surface-newsprint);'
      'color:var(--oa-color-text-secondary-on-newsprint);font-family:var(--oa-type-caption-font-family)}'
      '.dsh{position:absolute;box-sizing:border-box;border:2px dashed var(--oa-color-text-primary-on-newsprint)}'
      '.tile{position:absolute;background:var(--oa-color-surface-charcoal)}'
      '.dim{color:var(--oa-color-text-secondary-on-newsprint)}')
_CQI = 'A drawing of a fault, to its frame’s scale in cqi, so its words sit off the scale and some under 13 px: '


def _fail(sid, rid, body, words, note, exempt=('scale', 'size'), extra_css=''):
    r = R[rid]
    alt = f'{r["failure_alt"]} Its words: ' + '; '.join(f'“{w}”' for w in words) + '.'
    return spec(sid, css(FV + extra_css) + f'<div class="w">{body}</div>', rid, alt, exempt=list(exempt), readable=False,
                notes=_CQI + note)


def _st(**k):
    return ';'.join(f'{a.replace("_", "-")}:{b}cqi' for a, b in k.items())


def s23_11_failure():
    r = R['23.11']
    body = (f'<div class="fv"><p class="ab q" style="{_st(left=11.11, top=92, width=61.11, font_size=7.64)}">{r["fail_question"]}</p>'
            # Apply 2 (FE10-08): the upright caption at 47 px on a 54 px line, its two lines as the upright list breaks them
            f'<div class="bd2" style="{_st(top=104.44, height=11.11)}"><p class="ab cp" style="{_st(left=11.11, top=0, font_size=4.352, line_height=5)}">'
            f'{r["fail_caption"].replace(": ", ":<br>", 1)}</p></div>'
            f'<p class="pb" style="{_st(left=72.22, top=77.78, width=10, height=37.78, font_size=2)}">{r["fail_buttons"]}</p></div>')
    return _fail('s-23-11-failure', '23.11', body, [r['fail_question'], r['fail_caption'], r['fail_buttons']],
                 'the question set low on an upright frame, its last lines under the caption band and TikTok’s buttons.')


def s23_12_failure():
    r = R['23.12']
    body = (f'<div class="fh"><p class="ab q" style="{_st(left=57.5, top=2.81, width=37.5, font_size=5.83)}">{r["fail_step"]}</p>'
            f'<p class="pb" style="{_st(left=60, top=25, width=33.33, height=18.75, font_size=2.5)}">{r["fail_element"]}</p>'
            f'<div class="bd2" style="{_st(top=44.17, height=12.08)}"></div></div>')
    return _fail('s-23-12-failure', '23.12', body, [r['fail_step'], r['fail_element']],
                 'a wide end frame whose step sits in the right part, under a box for a YouTube end screen element.')


def s23_13_failure():
    r = R['23.13']
    # CD-M8: A38's wide chart frame as the kit draws it (800 by 450 layout px, drawn 2.4 times): S04 by the chart kit at
    # 720 layout px from x 40, y 22.5, L8 at the top right, the Charcoal band from y 353.3 with the cue's caption, and no
    # source line under the chart: the one fault (Rule 23.13)
    d = kit_drawing('s04', 720)
    # Apply 2, B32 (the main session's answer to EM2-2): the chart as the frame at 0:08 draws it, with the rows the voice
    # has built by then, so the missing source line stays the plate's one fault
    order, built = a38_chart_state('0:08')
    chart_svg = kit_drawing_built('s04', 720, order, built)
    cap, cap2 = r['fail_caption'], r['fail_caption_2']
    l8 = master(L8, 40, 14.416, 'width:100%;height:auto;color:var(--oa-color-text-primary-on-newsprint);'
                '--amp:var(--oa-color-identity-signature-on-newsprint)')
    # Apply 2, B32 (FE7-06; Spec 9.1): the frame as the kit now draws it, so the missing source line stays its one fault:
    # the video's question at 48 px from y 54, the chart 80 px lower, from y 134, and the cue's two lines
    body = (f'<div class="fh"><p class="ab" style="{_st(left=5, top=2.813, font_size=2.5)};white-space:nowrap;line-height:1;'
            'font-family:var(--oa-type-title-font-family);font-weight:var(--oa-type-title-font-weight);'
            f'letter-spacing:var(--oa-type-title-letter-spacing)">{_QUESTION}</p>'
            f'<div class="ks" style="position:absolute;left:5cqi;top:6.979cqi;width:90cqi;background:none">'
            f'{bare_svg(chart_svg)}</div><span class="ab" style="{_st(right=1.25, top=0.9375, width=5)};line-height:0">{l8}</span>'
            f'<div class="bd2" style="{_st(top=44.167, height=12.083)}"><p class="ab cp" style="{_st(left=5, width=90, bottom=6.458, font_size=2.083)};'
            f'text-align:center;line-height:2.396cqi">{cap}<br>{cap2}</p></div></div>')
    words = [_QUESTION] + svg_words(chart_svg) + [cap, cap2]
    return spec('s-23-13-failure', css(FV + KS) + f'<style>{d["css"]}</style><div class="w">{body}</div>', '23.13',
                kit_fail_alt(r['failure_alt'], words), exempt=['scale', 'size'], readable=False,
                kit_inputs=kit_inputs_of('s04') + [ROOT / 'work/build/app-kit/renderers/video-frame.mjs',
                                                   ROOT / 'work/build/app-kit/specs/a38-video-frames.json'],
                notes=_CQI + 'the kit’s wide chart frame with S04 drawn by the chart kit (CD-M8), L8 and the caption band, '
                      'and no source line under the chart. The kit is called, never edited.')


def s23_14_failure():
    r = R['23.14']
    body = (f'<div class="fh"><div class="dsh" style="{_st(left=1.25, top=1.25, width=97.5, height=53.75)}"></div>'
            f'<p class="ab dim" style="{_st(left=5, top=2.81, font_size=2.08)}">{r["fail_placeholder"]}</p>'
            # Apply 2, B06 (FE12-10; Spec 7.3): the plate with our name is 1,225 px wide on the 1,920 px frame
            f'<p class="pb" style="{_st(left=5, top=44.5, width=63.8, height=5.2, font_size=2.5)}">{r["fail_name"]}</p>'
            f'<div class="bd2" style="{_st(top=46.6, height=5)}"><p class="ab cp" style="{_st(left=20, top=0.9, font_size=2.08)}">'
            f'{r["fail_caption"]}</p></div></div>')
    return _fail('s-23-14-failure', '23.14', body, [r['fail_placeholder'], r['fail_name'], r['fail_caption']],
                 'a wide host frame whose name plate sits in the caption zone, half under the captions.')


def s23_15_failure():
    r = R['23.15']
    body = (f'<div class="fh"><p class="ab q" style="{_st(left=4, top=3, width=60, font_size=5.13)}">{TAGLINE}</p>'
            f'<div class="dsh" style="{_st(left=0.5, top=20.08, width=99, height=16.1)}"></div>'
            f'<p class="ab dim" style="{_st(left=2, top=21, font_size=1.6)}">{r["fail_band"]}</p>'
            f'<div class="bd2" style="{_st(top=33.98, height=2.19)}"></div></div>')
    return _fail('s-23-15-failure', '23.15', body, [TAGLINE, r['fail_band']],
                 'a 2,560 by 1,440 banner whose tagline sits above the band every computer and phone shows.')


def s23_16_failure():
    r = R['23.16']
    body = (f'<div class="ft"><p class="ab fg" style="{_st(left=5, top=4, font_size=16)}">{r["fail_figure"]}</p>'
            f'<p class="ab dim" style="{_st(left=5, top=24, width=80, font_size=2.2)}">{r["fail_counts"]}</p>'
            f'<div class="bd2" style="{_st(top=45, height=11.25)}"><p class="ab" style="{_st(left=5, top=2, width=85, font_size=0.55)}">'
            f'{r["fail_source"]}</p></div></div>')
    return _fail('s-23-16-failure', '23.16', body, [r['fail_figure'], r['fail_counts'], r['fail_source']],
                 'a thumbnail drawn 360 px wide, as a phone’s feed shows it, its source line at about 2 px.')


def s23_17_failure():
    r = R['23.17']
    body = (f'<div class="fv"><p class="ab q" style="{_st(left=5.93, top=4, width=88, font_size=11.28)}">{_Q}</p>'
            f'<div class="dsh" style="{_st(left=0.5, top=26.39, width=99, height=125)}"></div>'
            f'<p class="ab dim" style="{_st(left=3, top=120, font_size=3)}">{r["fail_box"]}</p>'
            f'<div class="bd2" style="{_st(top=127.78, height=50)}"></div></div>')
    return _fail('s-23-17-failure', '23.17', body, [_Q, r['fail_box']],
                 'an upright cover whose question starts above the centered 4:5 box YouTube may cut it to.')


def s23_18_failure():
    r = R['23.18']
    body = (f'<div class="fv"><p class="ab q" style="{_st(left=11.11, top=122, width=61.11, font_size=7.64)}">{_Q}</p>'
            f'<div class="dsh" style="{_st(left=0.5, top=116.67, width=99, height=60.6)}"></div>'
            f'<p class="ab dim" style="{_st(left=3, top=112, font_size=3)}">{r["fail_box"]}</p></div>')
    return _fail('s-23-18-failure', '23.18', body, [_Q, r['fail_box']],
                 'an upright cover whose question sits in the bottom 660 px, under TikTok’s caption and buttons.')


def s23_19_failure():
    # CD-M8: TikTok's photo 2 as the kit draws it (Rule 23.19's correct plate), its one fault the chart: S20 as the chart
    # kit draws it for the guide's 722 px column, set across the photo's 840 px words box in place of its 236 px phone
    # form, so on a 390 px phone its 13 px labels draw at about 5.5 px
    r = R['23.19']
    a = PAGES['A40']
    d = kit_drawing('s20', 722)
    kick = f'{S20["spec"]["evidence_label"]} · {a["chart_measure"]}'
    place = a['place'].replace('{n}', '2').replace('{total}', '5')
    sign = master(LOCKD, 96, 96, 'width:100%;height:auto;color:var(--oa-color-text-primary-on-newsprint);'
                  '--link:var(--oa-color-text-primary-on-newsprint);--lever:var(--oa-color-identity-signature-on-newsprint)')
    body = (f'<div class="fv"><div class="ab" style="{_st(left=11.111, top=22.222, width=77.778)}">'
            f'<p class="cp" style="margin:0;font-size:3.385cqi;line-height:4.352cqi;font-weight:800">{_esc(kick)}</p>'
            f'<div class="ks" style="margin-top:1.111cqi;background:none">{bare_svg(d["svg"])}</div>'
            f'<p class="dim" style="margin:2.222cqi 0 0;width:54.63cqi;font-family:var(--oa-font-family-reading);'
            f'font-size:3.385cqi;line-height:4.352cqi;text-wrap:balance">{_esc(a["record"])}</p></div>'
            f'<p class="ab dim" style="{_st(left=11.111, top=112.593, font_size=3.385)};font-family:var(--oa-font-family-reading)">'
            f'{_esc(place)}</p><span class="ab" style="{_st(left=63.333, top=107.778, width=8.889)};line-height:0">{sign}</span>'
            f'<div class="bd2" style="{_st(top=127.778, height=50)}"></div></div>')
    words = [kick] + svg_words(d['svg']) + [a['record'], place]
    return spec('s-23-19-failure', css(FV + KS) + f'<style>{d["css"]}</style><div class="w">{body}</div>', '23.19',
                kit_fail_alt(r['failure_alt'], words), exempt=['scale', 'size'], readable=False, kit_inputs=kit_inputs_of('s20'),
                notes=_CQI + 'TikTok’s photo 2 with S20 drawn by the chart kit for the guide’s 722 px column (CD-M8) in place '
                      'of its phone form, its labels at about 5.5 px on a 390 px phone. The kit is called, never edited.')


def s23_20_failure():
    r = R['23.20']
    html = (css(PAIR) + f'<div class="w"><div class="pr"><p class="lab sec">{r["fail_label"]}</p>'
            f'<p class="sm">{r["fail_desc"]}</p></div></div>')
    return spec('s-23-20-failure', html, '23.20', r['failure_alt'],
                notes='A drawing of a fault: a description with no finding, no source and no route to the transcript.')


def s23_21_failure():
    body = (f'<div class="fc"><p class="ab q" style="{_st(left=3.64, top=6.5, width=60, font_size=5.13)}">{TAGLINE}</p>'
            f'<div class="bd2" style="{_st(top=14.29, height=2.65)}"></div>'
            f'<div class="tile" style="{_st(left=3.64, top=7.34, width=16.2, height=16.2)}"></div></div>')
    return _fail('s-23-21-failure', '23.21', body, [TAGLINE],
                 'a 1,512 by 256 cover whose tagline sits at the lower left, under the logo’s Charcoal tile.')


def s23_22_failure():
    r = R['23.22']
    band = phrases_in(R['23.22']['fail_source'], S76['source'], 'R 23.22 fail_source')
    body = (f'<div class="fv"><p class="ab fg" style="{_st(left=5.93, top=60, font_size=9.63)}">{S76_FIGURE}</p>'
            f'<div class="dsh" style="{_st(left=0.5, top=26.39, width=99, height=125)}"></div>'
            f'<p class="ab dim" style="{_st(left=3, top=28, font_size=3)}">{r["fail_cut"]}</p>'
            f'<div class="bd2" style="{_st(top=157.4, height=20.4)}"><p class="ab" style="{_st(left=5.93, top=3, width=70, font_size=3.33)}">'
            f'{band}</p></div></div>')
    return _fail('s-23-22-failure', '23.22', body, [S76_FIGURE, r['fail_cut'], band],
                 'a 1,080 by 1,920 card with the dashed 4:5 cut LinkedIn makes, its band and source line below the cut.')


def s23_23_failure():
    words = S18['title'].split(' ')
    half = len(words) // 2
    a, b = ' '.join(words[:half]), ' '.join(words[half:])
    page = lambda t, n: (f'<div class="pg"><p class="ab q" style="{_st(left=5.93, top=5.93, width=88, font_size=6.67)}">{t}</p>'
                         f'<div class="bd2" style="{_st(top=104.26, height=20.74)}"></div></div>')
    body = f'<div class="row">{page(a, 1)}{page(b, 2)}</div>'
    return _fail('s-23-23-failure', '23.23', body, [a, b],
                 'two pages of a document side by side, one sentence cut between them.')


def s23_24_failure():
    r = R['23.24']
    body = (f'<div class="pr" style="max-width:34.5rem"><p class="pb" style="position:static;aspect-ratio:1.91;'
            f'{ty("caption")}">{r["fail_box"]}</p><p class="sm">{S24["title"]}</p>'
            f'<p class="cap">{ADDRESS} <span class="sec">{FRAME["illustrative"]}</span></p></div>')
    alt = (f'{r["failure_alt"]} Its words: “{r["fail_box"]}”; “{S24["title"]}”; “{ADDRESS}”, labeled '
           f'“{FRAME["illustrative"]}”.')
    return spec('s-23-24-failure', css(FV + PAIR) + f'<div class="w">{body}</div>', '23.24', alt, readable=False,
                notes='A drawing of a fault: LinkedIn’s link preview of a page that carries no share image, a box with '
                      'no picture over the page’s title and our address.')


# ---- the two extras
EXTRA_CAPTIONS = {
    'label': 'The caption files and the transcript',
    'caption': ('A caption file holds the video’s words as timed lines, called cues, in WebVTT or SubRip (Rule 16.11), and '
                'the transcript holds every word on one page (Rule 16.12). Here are the wide cut’s cues as its WebVTT file '
                'sets them, each line 42 characters or fewer, with lines that open the four caption files and the '
                'transcript. The upright cut has a list of its own, with lines of 26 characters or fewer. The video is not '
                'yet made, so its script is Illustrative.'),
    'alt': ('A table of the wide video’s caption cues, each with its start, its end and its words, and five lines that open the '
            'four caption files and the transcript.'),
    'head': ['From', 'To', 'Words'],
    'file_line': 'Open the caption file for the {cut} video, {fmt}',
    'cuts': {'Landscape': 'wide', 'Vertical': 'upright'},
    'formats': {'vtt': 'WebVTT', 'srt': 'SubRip'},
    # chat 14b (AL14-6): the transcript's line after the caption files' (the design director's draft, AL14-6's words)
    'transcript_line': 'Open the video’s transcript',
}

def _vtt_cues(path):
    """The cues of a WebVTT file as it is written: each cue's start, end and words, its voice tag taken off (the file
    names the speaker in its words too, AL-57)"""
    blocks = path.read_text(encoding='utf-8').replace('\r', '').split('\n\n')
    out = []
    for b in blocks:
        lines = [x for x in b.strip().split('\n') if x.strip()]
        t = next((i for i, x in enumerate(lines) if '-->' in x), None)
        if t is None:
            continue
        start, end = [x.strip().split(' ')[0] for x in lines[t].split('-->')]
        out.append({'start': start, 'end': end, 'text': re.sub(r'<[^>]+>', '', ' '.join(lines[t + 1:])).strip()})
    return out


def s23_captions():
    """The cue list as the wide cut's WebVTT file sets it, read from the kit's export, so the guide prints what the file
    holds; then a line that opens each of the four files (AL-57, AL-63)"""
    e = EXTRA_CAPTIONS
    files = sorted((f for f in _manifest() if f.get('spec') == 'A38' and f.get('format') in e['formats']
                    and (EXPORTS / f['file']).exists()), key=lambda f: f['file'])
    wide = next((f for f in files if f['format'] == 'vtt' and 'Landscape' in f['file']), None)
    if not wide:
        raise Waiting('the kit has not exported A38’s caption files yet')
    lst = _vtt_cues(EXPORTS / wide['file'])
    if not lst:
        stop(wide['file'], 'the WebVTT file holds no cue')
    h = e['head']
    # DR-399 (chat 14d, Q14d-6): on a phone the table's box is 264 to 332 px and its content could not go under 348 px,
    # since a time such as 00:00:01.700 and the word Regulations.gov. had no place to break. A time may now break before
    # its milliseconds and a web address before its domain, as break_code() breaks a token between segments; no
    # character changes, so the cells still read as the file holds them (DD14d-4)
    tbrk = lambda x: re.sub(r'\.(?=\d)', '<wbr>.', x)
    wbrk = lambda x: re.sub(r'(?<=[A-Za-z])\.(?=[a-z])', '<wbr>.', x)
    body = ''.join(f'<tr><td data-k="{h[0]}">{tbrk(c["start"])}</td><td data-k="{h[1]}">{tbrk(c["end"])}</td>'
                   f'<td data-k="{h[2]}">{wbrk(_esc(c["text"]))}</td></tr>' for c in lst)
    cut = lambda f: next((v for k, v in e['cuts'].items() if k in f['file']), '')
    links = ''.join(_line('pl', f, e['file_line'].format(cut=cut(f), fmt=e['formats'][f['format']])) for f in files)
    # AL14-6: the transcript, the video's words as one page, opens from the same place as its caption files (AL-63, AL-71)
    tr = next((f for f in _manifest() if f.get('spec') == 'A38' and f.get('format') == 'html'
               and (EXPORTS / f['file']).exists()), None)
    if not tr:
        raise Waiting('the kit has not exported A38’s transcript yet')
    links += _line('pl', tr, e['transcript_line'])
    html = (css(TABLE + NARROW) + '<div class="w"><table class="tb"><thead><tr>'
            + ''.join(f'<th scope="col">{x}</th>' for x in h) + f'</tr></thead><tbody>{body}</tbody></table>{links}</div>')
    return spec('s-23-captions', html, None, e['alt'], kit_inputs=_MAN_FILE + [EXPORTS / wide['file']],
                notes='Written by this generator from the wide cut’s WebVTT export, as the file sets each cue; the four '
                      'files are the kit’s exports (AL-57, AL-63).')


EXTRA_FILES = {
    'label': 'The pictures and files',
    'caption': 'Each picture and file this chapter shows, as a file in our exports, with its size, the avatar files for '
               'its platforms among them. The application kit’s README, <code>work/build/app-kit/README.md</code>, says how each kind of file is '
               'made.',
    'head': ['Application', 'File', 'Size'],
    'alt': 'A table of the chapter’s export files: each application, its file name and its size.',
    # CD-M4 and CD-S11 (chat 14b): A22's avatar files for chapter 23's platforms
    'apps': {'A22': 'Avatar', 'A30': 'X', 'A31': 'Threads', 'A32': 'Instagram', 'A33': 'One-figure cards', 'A34': 'Chart card',
             'A35': 'A sequence of steps', 'A36': 'Story', 'A37': 'Link cards', 'A38': 'Video frames', 'A39': 'YouTube',
             'A40': 'TikTok', 'A41': 'LinkedIn pages', 'A43': 'LinkedIn document'},
    'formats': {'vtt': 'WebVTT captions', 'srt': 'SubRip captions', 'pdf': 'A tagged PDF', 'html': 'A transcript page'},
    # DR-373 and DR-390: version B is the upright cut, so no file waits on Dustin's choice
    'waiting': {},
}

def s23_files():
    e = EXTRA_FILES
    files = [f for f in _manifest() if f.get('spec') in e['apps'] and not f.get('overlay')
             and (f['spec'] != 'A22' or not str(f.get('platform', '')).startswith('substack.'))]
    if not files:
        raise Waiting('the exports manifest lists no chapter 23 file yet')
    seen, rows_ = set(), []
    for f in sorted(files, key=lambda f: (int(f['spec'][1:]), f['file'])):
        if f['file'] in seen:
            continue
        seen.add(f['file'])
        rows_.append(f)
    h = e['head']
    size = lambda f: f.get('size') or e['formats'].get(f['format'], f['format'])
    note = lambda f: e['waiting'][f['view']].format(size=size(f)) if f.get('view') in e.get('waiting', {}) else size(f)
    body = ''.join(f'<tr><td data-k="{h[0]}">{e["apps"][f["spec"]]}</td><td class="fn" data-k="{h[1]}">{f["file"]}</td>'
                   f'<td data-k="{h[2]}">{_esc(note(f))}</td></tr>' for f in rows_)
    html = (css(TABLE + FN) + '<div class="w"><table class="tb"><thead><tr>' + ''.join(f'<th scope="col">{x}</th>' for x in h)
            + f'</tr></thead><tbody>{body}</tbody></table></div>')
    return spec('s-23-files', html, None, e['alt'], kit_inputs=_MAN_FILE,
                notes='Read from the kit’s exports manifest, as chapter 22’s list of files is.')


# A new group joins the chapter when every plate of it builds, after the groups before it (rules, plates, extras)
NEW_GROUPS = [
    (['23.11', '23.12', '23.13', '23.14'],
     [s23_11_correct, s23_11_failure, s23_12_correct, s23_12_failure, s23_13_correct, s23_13_failure, s23_14_correct,
      s23_14_failure, s23_captions], [('23.14', 's-23-captions', EXTRA_CAPTIONS)]),
    (['23.15', '23.16', '23.17'],
     [s23_15_correct, s23_15_failure, s23_16_correct, s23_16_failure, s23_17_correct, s23_17_failure], []),
    (['23.18', '23.19', '23.20'],
     [s23_18_correct, s23_18_failure, s23_19_correct, s23_19_failure, s23_20_correct, s23_20_failure], []),
    (['23.21', '23.22', '23.23', '23.24'],
     [s23_21_correct, s23_21_failure, s23_22_correct, s23_22_failure, s23_23_correct, s23_23_failure, s23_24_correct,
      s23_24_failure, s23_files], [('23.24', 's-23-files', EXTRA_FILES)]),
]


PLATES = [s_opener, s23_1_correct, s23_1_failure, s23_2_correct, s23_2_failure, s23_3_correct, s23_3_failure,
          s23_4_correct, s23_4_failure, s23_5_correct, s23_5_failure, s23_6_correct, s23_6_failure, s23_7_correct,
          s23_7_failure, s23_8_correct, s23_8_failure, s23_9_correct, s23_9_failure, s23_10_correct, s23_10_failure]


# ------------------------------------------------------------------------------------------------ the chapter
def build_chapter(keep_staged=False):
    """waiting: chat 13b's plates the kit has not drawn, which stop the write. staged: chat 14's groups not yet placed,
    which wait without stopping it; each placed group's plates and extras join the chapter (keep_staged keeps an unplaced
    group's built specimens, for --check, so their markup is checked too)."""
    waiting, staged, extras = [], [], []
    for f in PLATES:
        try:
            f()
        except Waiting as e:
            waiting.append(f'{f.__name__}: {e}')
    placed = {k for k in R if int(k.split('.')[1]) <= 10}
    blocked = False
    for rids, fns, ex in NEW_GROUPS:
        before = set(ctx.specs)
        miss = []
        for f in fns:
            try:
                f()
            except Waiting as e:
                miss.append(f'{f.__name__}: {e}')
        if blocked or miss:
            staged += miss or [f'Rules {rids[0]} to {rids[-1]}: wait for the group before them']
            blocked = True
            if not keep_staged:
                for sid in set(ctx.specs) - before:
                    del ctx.specs[sid]
            continue
        placed |= set(rids)
        extras += [{'after_rule': a, 'specimen': sid, 'label': e['label'], 'caption': e['caption']} for a, sid, e in ex]
    rules = []
    for rid in sorted(placed, key=lambda k: int(k.split('.')[1])):
        r = R[rid]
        sid = 's-23-' + rid.split('.')[1]
        specs = [{'label': a, 'value': b} for a, b in r['specs']]
        if WCAG.get(rid):
            specs.append({'label': 'WCAG 2.2', 'value': ', '.join(WCAG[rid])})
        rel, rr = RELATED[rid]
        rules.append({
            'id': rid, 'title': r['title'], 'rule': r['rule'], 'tokens': TOKENS[rid],
            'why': {'text': [r['why']], 'basis': r['basis']},
            'correct': {'specimen': sid + '-correct', 'caption': r['correct_caption']},
            'failure': {'specimen': sid + '-failure', 'caption': r['failure_caption']},
            'specs': specs, 'related': rel, 'related_rules': rr, 'builders': r['builders'],
        })
    ch = {
        'number': CH, 'anchor': 'social-and-video', 'title': W['title'], 'part': 'applications',
        'opener': {'specimen': 's-23-opener', 'caption': W['opener_caption']},
        'instruction': W['instruction'], 'intro': W['intro'],
        'groups': [{'before_rule': b, 'number': i, 'title': t, 'line': l}
                   for i, (b, t, l) in enumerate([g for g in W['groups'] if g[0] in placed], 1)],
        'rules': rules,
        'extras': extras,
        'related_chapters': [{'chapter': c, 'reason': t} for c, t in W['related_chapters']],
        'sources': W['sources'],
    }
    return ch, waiting, staged


APPS = ('A30', 'A31', 'A32', 'A33', 'A34', 'A35', 'A36', 'A37', 'A38', 'A39', 'A40', 'A41', 'A43')


def page_words(aid):
    if aid == 'all':
        return {k: page_words(k) for k in APPS}
    if aid in APPS:
        extra = {'step_record': STEP} if aid == 'A38' else {}
        return {'frame': FRAME, 'profile': PROFILE, 'tagline': TAGLINE, **extra, **PAGES.get(aid, {})}
    raise SystemExit(f'no application {aid}; use one of {", ".join(APPS)} or all')


def check_words():
    def walk(x, where):
        if isinstance(x, str):
            if not x.startswith(('/', 'http', '--oa-', '@')):
                C.check_copy(x, where)
        elif isinstance(x, dict):
            for k, v in x.items():
                walk(v, f'{where}.{k}')
        elif isinstance(x, (list, tuple)):
            for i, v in enumerate(x):
                walk(v, f'{where}[{i}]')
    walk(FRAME, 'FRAME')
    walk(PROFILE, 'PROFILE')
    walk(PAGES, 'PAGES')
    check_limits()


# R-6 (research lead 2, November 28, 2026) and F4 to F6: the lengths a platform takes, so the editor's words always fit
LIMITS = {'bio': 150, 'bio_x': 160, 'name': 50, 'handle': 15, 'x_post': 280, 'x_link': 23, 'threads_post': 500,
          'instagram_post': 2200, 'alt': 1000,
          # FU2 (chat 14's research lead; the specifications file's one write, chat 14b): LinkedIn's post, its company
          # Page's tagline (a LinkedIn Learning lesson, RL14-10), YouTube's channel description and TikTok's bio
          'linkedin_post': 3000, 'linkedin_tagline': 120, 'youtube_description': 1000, 'tiktok_bio': 80}


def check_limits():
    L, bad = LIMITS, []
    for k, v in PROFILE['bio'].items():
        if len(v) > L['bio']:
            bad.append(f'PROFILE bio {k}: {len(v)} characters, over the 150 every bio keeps (R-6)')
    if len(PROFILE['bio']['x']) > L['bio_x'] or len(PROFILE['name']) > L['name'] or len(PROFILE['handle'].lstrip('@')) > L['handle']:
        bad.append('PROFILE: X’s bio, the name or the handle is over X’s limit (R-6)')
    if TAGLINE not in PROFILE['bio']['x']:
        bad.append('PROFILE bio x: the header’s tagline repeats in X’s bio, word for word (AL-49)')
    # an X post carries its link last, on its own line, counted at 23 (AL-46)
    posts = [('A33 x', PAGES['A33']['x']['post'], L['x_post'] - L['x_link'] - 1),
             ('A33 threads', PAGES['A33']['threads']['post'], L['threads_post']),
             ('A34', PAGES['A34']['post'], L['instagram_post']), ('A35', PAGES['A35']['post'], L['threads_post']),
             ('A37', PAGES['A37']['post'], L['x_post'] - L['x_link'] - 1)]
    bad += [f'{w}: post words {len(t)} characters, over {n}' for w, t, n in posts if len(t) > n]
    # AL13b-2: X's four-picture post, its words then its link alone on the last line, the link counted at 23 and its
    # stand-in label left out, since a posted link carries none (DR-308 labels it here)
    xw, _, xl = PAGES['A35']['x_post'].rpartition('\n')
    if not xw or not xl.startswith(ADDRESS + '/') or xl.replace(' (Illustrative)', '').count(' '):
        bad.append('A35 x_post: the link is not alone on the last line, with its Illustrative label')
    elif len(xw) + 1 + L['x_link'] > L['x_post']:
        bad.append(f'A35 x_post: {len(xw)} characters of words, a line break and a 23-character link, over X’s 280')
    alts = [('A33 x', PAGES['A33']['x'].get('alt')), ('A33 threads', PAGES['A33']['threads'].get('alt')),
            ('A34', PAGES['A34'].get('alt')), ('A35', PAGES['A35'].get('alt'))]
    bad += [f'{w}: alt {len(t)} characters, over 1,000 (AL-45)' for w, t in alts if t and len(t) > L['alt']]
    # FU2's four limits (chat 14b, the editor's turn 5)
    longs = [('A33 linkedin post', PAGES['A33']['linkedin']['post'], L['linkedin_post']),
             ('A37 linkedin post', PAGES['A37']['linkedin']['post'], L['linkedin_post']),
             ('A43 post', PAGES['A43']['post'], L['linkedin_post']),
             ('A41 tagline field', PAGES['A41']['company']['tagline_field'], L['linkedin_tagline']),
             ('A39 channel description', PAGES['A39']['channel_description'], L['youtube_description']),
             ('A40 bio', PAGES['A40']['profile']['bio']['tiktok'], L['tiktok_bio'])]
    bad += [f'{w}: {len(t)} characters, over {n} (FU2)' for w, t, n in longs if len(t) > n]
    if bad:
        raise SystemExit('; '.join(bad))


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--check', action='store_true', help='build in memory and report; write nothing')
    ap.add_argument('--page-words', metavar='ID', help='print one application’s words as JSON (A30 to A43, or all)')
    a = ap.parse_args()
    if a.page_words:
        print(json.dumps(page_words(a.page_words), ensure_ascii=False, indent=1))
        return
    check_words()
    ch, waiting, staged = build_chapter(keep_staged=a.check)
    B.check_chapter(ch)
    for w in waiting:
        print(f'  waiting: {w}')
    for w in staged:
        print(f'  not placed yet (chat 14): {w}')
    for w in dict.fromkeys(REPORT):
        print(f'  legend lines: {w}')
    used = {ch['opener']['specimen']} | {x['specimen'] for x in ch['extras']}
    for rr in ch['rules']:
        used |= {rr['correct']['specimen'], rr['failure']['specimen']}
    ours = set(ctx.specs)
    total = sum(len(s['html'].encode()) for s in ctx.specs.values())
    print(f'chapter 23: {len(ch["rules"])} rules, {len(ctx.specs)} specimens built ({total:,} bytes before the kit’s frames),'
          f' {len(waiting)} waiting, {len(staged)} not placed yet')
    if a.check:
        missing = sorted(used - ours)
        if missing:
            print(f'  not built yet: {", ".join(missing)}')
        extra = sorted(ours - used)
        if extra:
            print(f'  built and checked, waiting for their group: {", ".join(extra)}')
        return
    if waiting or used - ours or ours - used:
        raise SystemExit('not written: plates wait for the kit')
    OUT_CH.write_text(json.dumps(ch, indent=2, ensure_ascii=False) + '\n')
    for p in OUT_SP.glob('s-23-*.html'):
        if p.stem not in ours:
            p.unlink()
    for sid, s in ctx.specs.items():
        (OUT_SP / f'{sid}.html').write_text(s['html'])
    MANIFEST.write_text(json.dumps(dict(sorted((k, v['meta']) for k, v in ctx.specs.items())), indent=1,
                                   ensure_ascii=False) + '\n')
    print(f'wrote {OUT_CH.relative_to(ROOT)}, {len(ctx.specs)} specimens, {MANIFEST.relative_to(ROOT)}')


if __name__ == '__main__':
    main()
