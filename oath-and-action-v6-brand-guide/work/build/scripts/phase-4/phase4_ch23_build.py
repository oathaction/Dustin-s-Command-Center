"""Chapter 23, Social and video (design director), Phase 4, chat 13b, November 25, 2026: X, Threads and Instagram.

Chapter 23 stays open (it stays in IN_PROGRESS): YouTube, TikTok, LinkedIn and the video frames come in chat 14 as Rules
23.11 on, in groups after the four this file writes.

Usage:
    python3 -I work/build/scripts/phase-4/phase4_ch23_build.py                  write the chapter, specimens and manifest
    python3 -I work/build/scripts/phase-4/phase4_ch23_build.py --check          build everything in memory and report
    python3 -I work/build/scripts/phase-4/phase4_ch23_build.py --page-words A35 print one application's words as JSON
                                                                                 (A30 to A37, or "all"); writes nothing

Writes:
    work/build/guide/chapters/23-social-and-video.json   the chapter, in the content contract chapters 16, 20 and 21 follow
    work/build/guide/specimens/s-23-*.html               one fragment per specimen this generator owns
    work/build/guide/specimens/manifest-social.json      this chapter's manifest, written whole

Reads, never writes: the chart kit's specs for S95, S62, S17, S84 and S24 (work/build/chart-kit/specs/) and their data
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

TAGLINE = 'A country that answers to its people.'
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
        'This chapter sets how Oath & Action posts on X, Threads and Instagram, and YouTube, TikTok, LinkedIn and the video '
        'frames join it later. Each platform shows a post inside its own buttons and crops, so every rule here starts from '
        'where a platform cuts or covers a picture. Where a public page opened to us we measured it, and elsewhere we '
        'give our estimate and label it so.',
        'One card at 1,080 by 1,350 px posts whole on all three platforms, so most posts are drawn once. Every figure and '
        'date in this chapter is real and carries its source. Our handle and our web address are stand-ins, labeled '
        'Illustrative beside them.'],
    'groups': [
        ('23.1', 'What the three share', 'One avatar, one card size and two alts for every picture, with the picture’s '
                                          'words carried again in the post.'),
        ('23.4', 'X', 'A header clear of the crops and the avatar, and posts X shows whole.'),
        ('23.6', 'Threads', 'A profile with no banner, posts at Instagram’s sizes and a carousel a step at a time.'),
        ('23.8', 'Instagram', 'The grid’s cut, the chart card and the story.'),
    ],
    'opener_alt': 'An Instagram profile on a desktop with four of our posts in its grid, and an X profile on a phone with '
                  'our header and the Charcoal avatar.',
    'opener_caption': 'Four of our posts in Instagram’s grid and our X profile on a phone: one avatar on both, and every '
                      'word clear of the crops.',
    'related_chapters': [
        ('01', 'Content labels, hinge headlines and the spread of examples across issues and places.'),
        ('03', 'L8, which never serves as an avatar (Rule 03.7).'),
        ('04', 'Ampersand B on the Charcoal tile (Rule 04.7).'),
        ('05', 'Newsprint, one dark panel and one working red in each card.'),
        ('08', 'The 96 px sign-off on every card (Rule 08.2).'),
        ('11', 'The step tracker the carousel carries.'),
        ('14', 'The social data card (Rule 14.141) and the charts the posts quote.'),
        ('16', 'Captions, transcripts and the generated-image labels each platform takes.'),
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
        'sizes, bios and names, read November 28, 2026; Meta’s ads guide for the story’s safe zones, read November 28, '
        '2026; our measure of a public Threads profile, November 25 and 28, 2026. Behind Rules 23.1, 23.3 and '
        '23.6 to 23.10.',
        'Source: W3C, Understanding pages for WCAG 2.2’s criteria 1.1.1, 1.3.2 and 1.4.3, retrieved November 25, 2026. '
        'Behind Rules 23.2, 23.3 and 23.7.',
        S95['source'] + ' Instagram’s chart card and the story.',
        S62['source'] + ' The carousel and X’s four squares.',
        S17['source'] + ' X’s card.',
        S84['source'] + ' Threads’ card.',
        S24['source'] + ' The text post and its link card.',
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
    'estimate': 'our estimate, not measured',
    'measured': 'measured on a public Threads profile, November 25 and 28, 2026',
    'illustrative': 'Illustrative',
    'overlay': {
        'A30': {'crop': 'X may crop 60 px', 'footprint': 'The avatar’s footprint, our estimate, not measured',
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
    'bio': {'x': TAGLINE + ' We explain how a decision is made and give you a practical way to take part.',
            'threads': 'We explain how a decision is made and give you a practical way to take part.',
            'instagram': 'We explain how a decision is made and give you a practical way to take part.'},
    'address': ADDRESS,
}

# The one-figure cards (A33): every word the card prints, then what it draws (AL-45)
_X_SRC = ('Library of Congress, Congress.gov, laws by Congress, 109th to 118th Congress (2005 to 2024). A count of laws, '
          'short or long.')
_X_CONTEXT = 'The fewest of the ten Congresses from 2005 to 2024.'
_X_COUNTS = 'public laws the 118th Congress enacted in 2023 and 2024'
_T_SRC = ('U.S. Department of Labor, state minimum wages, January 1, 2010 and 2024. Some state rates cover only larger '
          'employers.')
_T_COUNTS = 'states and DC with a minimum wage above the federal $7.25 on January 1, 2024'
_T_CONTEXT = 'Up from ' + str(ABOVE_2010[0]) + ' states and DC on January 1, 2010.'


def _card_alt(kicker, head, figure, counts, context, source):
    return (f'{kicker[0]}{kicker[1]}. {head[0]} and {head[1]} {figure}: {counts}. {context} In the dark band at the foot, '
            f'the source: {source} The lockmark signs off at the lower right.')


# S62's record (A35): the slides' and squares' words, every date, vote and number read above
_A35_KICKER = ['Tracker', ' · Congress']
_A35_HEAD = ['A bill in January', 'a law by May.']
_A35_NEVER = 'Steps 2 and 3, the hearing and the committee vote, never happened.'
_A35_RECORD = 'Record: Congress.gov, S. 146, 2025'
_A35_SOURCE = ('Library of Congress, Congress.gov, S. 146, actions, January 16 to May 19, 2025. The Senate passed it with no '
               'recorded vote.')
_A35_STEPS = [
    {'name': 'Filed', 'n': 1, 'date': STEPS['filed'], 'what': 'S. 146, the TAKE IT DOWN Act, was introduced in the Senate.'},
    {'name': 'First chamber', 'n': 4, 'date': STEPS['senate'],
     'what': 'The Senate took the bill from its Committee on Commerce, Science, and Transportation, which held no hearing '
             'and no vote, and passed it by unanimous consent, with no recorded vote.'},
    {'name': 'Second chamber', 'n': 5, 'date': STEPS['house'],
     'what': f'The House passed it {HOUSE_VOTE[0]} to {HOUSE_VOTE[1]} under a suspension of the rules, which needs '
             'two-thirds of those voting.'},
    {'name': 'President', 'n': 6, 'date': STEPS['signed'],
     'what': f'The President signed it, and it became Public Law {LAW_NO}.'},
]
# DQ-6 (chat 14): the tracker's states in chapter 11's words (the editor's, 20:36 UTC)
_TRACKER = ('the bill’s path as six numbered steps: steps 1, 4, 5 and 6 done; steps 2 and 3, the hearing and the committee '
            'vote, never happened')
_TRACKER_DONE = 'the bill’s path as six numbered steps, with steps 1, 4, 5 and 6 done'


def _slide_alts():
    full, short = {}, {}
    h = f'{_A35_HEAD[0]} and {_A35_HEAD[1]}'
    full['slide-1'] = (f'{_A35_KICKER[0]}{_A35_KICKER[1]}. {h} Under the headline, {_TRACKER_DONE}, then the line: '
                       f'{_A35_NEVER} The band at the foot reads {_A35_RECORD}, and Slide 1 of 6, beside the lockmark.')
    short['slide-1'] = f'{h[:-1]}: the record of S. 146, the TAKE IT DOWN Act, in six slides.'
    for i, st in enumerate(_A35_STEPS):
        step = f'{st["name"]}. Step {st["n"]} of 6 · {st["date"]}. {st["what"]}'
        full[f'slide-{i + 2}'] = (f'At the top, {_TRACKER}. {step} The band at the foot reads {_A35_RECORD}, and Slide '
                                  f'{i + 2} of 6, beside the lockmark.')
        full[f'x-{i + 1}'] = (f'At the top, {_TRACKER}. {step} The band at the foot reads {_A35_RECORD}, and {i + 1} of 4, '
                              'beside the lockmark.')
        short[f'slide-{i + 2}'] = short[f'x-{i + 1}'] = f'Step {st["n"]} of 6, {st["date"]}: {st["what"]}'
    full['slide-6'] = (f'{S62["label"]} · {S62["grade"]}. {S62["title"]} The band at the foot reads {_A35_SOURCE} Slide 6 '
                       'of 6, beside the lockmark.')
    short['slide-6'] = S62['title']
    return full, short


_A35_FULL, _A35_SHORT = _slide_alts()

# S95's card (A34), its own words as the chart kit prints them on both crops, then what it draws (AL-45, DL13b-5)
_S95_SIGN = 'Every state’s rate: Bureau of Justice Statistics, Prisoners in 2023, Table 7. Chart: Oath & Action'
# the all-states line the card labels, read with the two figures (DL13b-11), and checked against the card's post words
RATE_STATES = [r['rate_2023'] for r in csv.DictReader(open(DATA / 'bjs-imprisonment-rate-by-state.csv'))
               if r['code'] == 'STATE'][0]
if f'{RATE_STATES} per 100,000' not in S95['spec']['card']['post']:
    stop('bjs-imprisonment-rate-by-state.csv', 'the all-states rate no longer matches S95’s card')
_A34_ALT = (f'{S95["label"]} · {S95["grade"]}. {S95["title"]} A dot for each of the 50 states on a scale of '
            'sentenced prisoners per 100,000 marked 0, 200, 400 and 600, highest at the left: Mississippi '
            f'{RATE_MS} and Massachusetts {RATE_MA} are labeled, and a dashed line marks All states together: '
            f'{RATE_STATES}. Open dots mark states where prisons and jails form one system, so the rate includes jail '
            f'populations. Each dot is a state, highest at the left. {_S95_SIGN}. The lockmark signs off at the lower '
            'right.')
_A34_SHORT = S95['title']

# S24 (A37): the post's words carry the finding, its qualification and its publisher (DL13b-9, AL-46); its figures are the
# chart's own title's
if not S24['title'].startswith('Applications to start a business rose in every state and DC from 2019 to 2025'):
    stop('S24’s spec', 'its title no longer opens with the finding the post words quote')
_A37_POST = (S24['title'].replace('Applications to start a business', 'Business applications', 1)
             + ' An application is a filing for a tax ID; many never hire. Source: U.S. Census Bureau, Business Formation '
             'Statistics.')
_A37_KICKER = ['Explainer', 'Business applications']
_A37_HEAD = ['Applications rose', 'in every state.']

_STORY_LINES = [[RATE_MA, 'sentenced prisoners per 100,000 residents in Massachusetts at the end of 2023'],
                [RATE_MS, 'sentenced prisoners per 100,000 residents in Mississippi at the end of 2023']]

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
            'headline': ['Ten Congresses', 'their laws.'],
            'figure': str(LAWS_118),
            'counts': _X_COUNTS,
            'context': _X_CONTEXT,
            'source': _X_SRC,
            'alt': _card_alt(['Explainer', ' · Congress'], ['Ten Congresses', 'their laws.'], str(LAWS_118), _X_COUNTS,
                             _X_CONTEXT, _X_SRC),
            'alt_short': f'Ten Congresses and their laws: the 118th enacted {LAWS_118} public laws in 2023 and 2024, the '
                         'fewest of the ten from 2005 to 2024.',
            'post': (f'The 118th Congress enacted {LAWS_118} public laws in 2023 and 2024, the fewest of the ten '
                     'Congresses from 2005 to 2024. A count of laws, short or long. Source: Library of Congress, '
                     'Congress.gov, laws by Congress, 2005 to 2024.'),
        },
        'threads': {
            'kicker': ['Explainer', ' · Wages'],
            'headline': ['The federal floor', 'the state rates.'],
            'figure': str(ABOVE_2024[0]),
            'counts': _T_COUNTS,
            'context': _T_CONTEXT,
            'source': _T_SRC,
            'alt': _card_alt(['Explainer', ' · Wages'], ['The federal floor', 'the state rates.'], str(ABOVE_2024[0]),
                             _T_COUNTS, _T_CONTEXT, _T_SRC),
            'alt_short': f'The federal floor and the state rates: {ABOVE_2024[0]} states and DC had a minimum wage above '
                         f'the federal $7.25 on January 1, 2024, up from {ABOVE_2010[0]} states and DC in 2010.',
            'post': (S84['title'] + ' Some state rates cover only larger employers. Source: U.S. Department of Labor, '
                     'Wage and Hour Division, Changes in Basic Minimum Wages in Non-Farm Employment Under State Law, '
                     'January 1 of 2010 and 2024.'),
        },
        'view_alts': {
            'x-feed': 'The laws card in X’s feed at a 390 px phone width, under the post’s words, with X’s own parts as '
                      'labeled boxes: ' + _card_alt(['Explainer', ' · Congress'], ['Ten Congresses', 'their laws.'],
                                                    str(LAWS_118), _X_COUNTS, _X_CONTEXT, _X_SRC),
            'threads-feed': 'The minimum wage card in Threads’ feed at a 390 px phone width, under the post’s words, with '
                            'Threads’ own parts as labeled boxes: ' + _card_alt(
                                ['Explainer', ' · Wages'], ['The federal floor', 'the state rates.'], str(ABOVE_2024[0]),
                                _T_COUNTS, _T_CONTEXT, _T_SRC),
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
        'slides': [{'name': s['name'], 'date': s['date'], 'what': s['what']} for s in _A35_STEPS],
        'finding': S62['title'],
        'source': _A35_SOURCE,
        'record': _A35_RECORD,
        'never': _A35_NEVER,
        'place': 'Slide {n} of {total}',
        'square_place': '{n} of {total}',
        'step_place': 'Step {n} of {total}',
        'alt': _A35_FULL['slide-1'],
        'alt_short': _A35_SHORT['slide-1'],
        'view_alts': {**_A35_FULL,
                      'x-grid': 'X’s four-picture post as a two by two grid, each square cut to its centered 2:1 band, '
                                'our assumption: each cell keeps the tracker row, with steps 1, 4, 5 and 6 done and steps '
                                '2 and 3 never happened, and the step’s name, number, date and what happened.'},
        'view_alts_short': _A35_SHORT,
        'tags': {'x-grid': 'Each square cut to 2:1 in X’s grid: ' + _EST},
        'post': (S62['title'] + f' The Senate recorded no vote, and the House passed it {HOUSE_VOTE[0]} to '
                 f'{HOUSE_VOTE[1]}. ' + S62['spec']['notes'][0] + ' Source: Library of Congress, Congress.gov, S. 146, '
                 'actions, January 16 to May 19, 2025.'),
    },
    'A36': {
        'kicker': ['Explainer', ' · Prisons'],
        'headline': ['State prisons', 'their rates.'],
        'figures': _STORY_LINES,
        'view_alts': {'story': f'Explainer · Prisons. State prisons and their rates. {_STORY_LINES[0][0]}: '
                               f'{_STORY_LINES[0][1]}. {_STORY_LINES[1][0]}: {_STORY_LINES[1][1]}. Every state’s rate: '
                               'Bureau of Justice Statistics, Prisoners in 2023, Table 7. The lockmark at the foot of the '
                               'words, over a Charcoal band where Instagram draws its reply bar.'},
    },
    'A37': {
        'post': _A37_POST,
        'link_words': 'Our chart page on business applications',
        'card_kicker': _A37_KICKER,
        'card_headline': _A37_HEAD,
        'card_alt': f'{_A37_KICKER[0]}, {_A37_KICKER[1]}: {_A37_HEAD[0]} {_A37_HEAD[1]} Oath & Action.',
        'view_alts': {
            'x-card': 'A post linking to our chart page on business applications, as X’s large card draws it, cut to '
                      f'2:1: the post’s words, then the page’s share image, “{_A37_KICKER[0]} · {_A37_KICKER[1]}” over '
                      f'“{_A37_HEAD[0]} {_A37_HEAD[1]}”, the address labeled Illustrative and X’s buttons as a labeled '
                      'box.',
            'threads-card': 'A post linking to our chart page on business applications, as Threads draws its link '
                            f'preview, whole: the post’s words, then the page’s share image, “{_A37_KICKER[0]} · '
                            f'{_A37_KICKER[1]}” over “{_A37_HEAD[0]} {_A37_HEAD[1]}”, the address labeled Illustrative '
                            'and Threads’ buttons as a labeled box.',
        },
        'tags': {'x-card': 'The card cut to 2:1 at X’s column, 506 px: ' + _EST,
                 'threads-card': 'The card whole at 537.5 px, the landscape width ' + FRAME['measured'] + '; that Threads '
                                 'draws a link card so: ' + _EST},
    },
}

R = {}

# ---- Group 1, what the three share
R['23.1'] = {
    'title': 'Use one avatar on every platform: B on the Charcoal tile, whole inside each app’s circle.',
    'rule': ['Upload ampersand B on the Charcoal tile, a full-bleed square at 1,080 px, to X, Threads and Instagram, the '
             'same file Substack takes as our logo. Each app cuts its own circle, and B stays inside it, so the one file '
             'reads at 32 px beside a post and at 150 px on a profile.'],
    'why': 'A reader who meets us on four platforms sees one mark. B alone stays readable at the small sizes a feed draws '
           'an avatar, where a lockup’s words would not.',
    'basis': 'Rules 03.7 and 04.7; the avatar our founder and editor approved on November 7, 2026; our measures '
             'of Threads’ avatar, November 25 and 28, 2026, and of Substack’s logo, November 28, 2026',
    'specs': [('File', '1,080 by 1,080 px, B 58 percent of the tile’s height'),
              ('Circle', 'B’s corners 423 px from the center, inside the 540 px circle'),
              ('Threads', '84 px on a desktop profile, 64 px on a phone, 36 px beside a post (measured)'),
              ('Substack', '40 px with 8 px corners in a desktop header, 32 px on a phone (measured)'),
              ('X and Instagram', 'Estimated, since neither profile page opened to a capture'),
              ('Smallest', 'At 32 px, B stands 18.6 px tall, over its 16 px minimum')],
    'builders': ['Upload the one file everywhere, and check it beside a post at the smallest size the app draws it.'],
    'correct_caption': 'The avatar cut to each app’s circle, at the sizes Threads draws it and the sizes we estimate for '
                       'X and Instagram.',
    'correct_alt': 'Ampersand B on a Charcoal circle at nine sizes, three for each of Threads, X and Instagram.',
    'failure_caption': '<strong>Fails Rule 23.1.</strong> L8, the monogram, as an avatar: the circle cuts its O and its A, '
                       'and Rule 03.7 keeps L8 for squares where the name must show.',
    'failure_alt': 'A Charcoal circle with the monogram O and A cut off at both sides.',
}
R['23.2'] = {
    'title': 'Draw a post at 1,080 by 1,350 px, its words inside the 3:4 box and over the 36 px floor, signed off at 96 px.',
    'rule': ['Draw every card at 1,080 by 1,350 px, the size X, Threads and Instagram all show whole. Keep every word and '
             'mark inside the centered 3:4 box, 1,012 px wide, which Instagram’s grid may cut to. Set no word under 36 px, '
             'since a feed shows the card at about a third of its size, and sign off with the lockmark at 96 px on the '
             'Charcoal foot band.'],
    'why': 'One card posted whole on three platforms is one file to check. A feed draws it about 390 px wide, where 36 px '
           'words read at 13 px.',
    'basis': 'Rules 04.3, 06.3, 08.2 and 14.141; the platforms’ pages, read or searched November 25 and 28, 2026',
    'specs': [('Size', '1,080 by 1,350 px, 4:5'),
              ('Safe box', 'The centered 1,012 by 1,350 px'),
              ('Floor', '36 px; a hinge headline 56 px bold or more, so B passes as large text'),
              ('Margin', '64 px'),
              ('Foot band', 'Charcoal, with a short source line and the 96 px sign-off'),
              ('Short source line', 'The publisher, the record, the period and the one qualification that matters, in '
                                    'three lines or fewer'),
              ('B on Newsprint', 'A 1 px Charcoal keyline inside the mark')],
    'builders': ['Check the card at 390 px wide, the size a phone’s feed draws it, before you post it.'],
    'correct_caption': 'The one-figure cards for X and Threads, each at true size and in the 390 px feed a phone draws.',
    'correct_alt': 'Two Newsprint cards, each with a kicker, a hinge headline with a red ampersand, a large figure and a '
                   'Charcoal foot band with the source and the lockmark, shown large and in a phone’s feed.',
    'failure_caption': '<strong>Fails Rule 23.2.</strong> The source line sets at 24 px and runs to the card’s edge, '
                       'where the grid cuts it and a phone draws it at 9 px.',
    'failure_alt': 'A card whose small source line runs past the dashed edge of the grid’s crop.',
}
R['23.3'] = {
    'title': 'Give every picture two alts, and carry its words again in the post.',
    'rule': ['Write a full alt that gives every word on the picture in reading order and then what the drawing shows, in '
             '1,000 characters or fewer, and a short one in a sentence for a field with a lower limit. Put the finding and '
             'its source’s publisher, title and period in the post’s own words, inside each platform’s limit, with the '
             'link last on its own line.'],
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
    'builders': ['Paste the full alt into each platform’s alt field before you post, and read the post’s words without '
                 'the picture.'],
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
    'rule': ['Set the tagline at the header’s right, inside the 60 px X may cut from its top and its foot, and keep the '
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
              ('Bio', '160 characters at most on X, and 150 on every platform we use; ours repeats the tagline')],
    'builders': ['Look at the profile on a phone and a desktop after you upload the header.'],
    'correct_caption': 'The X header at true size, and the profile on a desktop and a phone, every position estimated.',
    'correct_alt': 'A Newsprint header with the tagline at the right over a thin Charcoal strip, and two X profiles with '
                   'the B avatar at the header’s lower left.',
    'failure_caption': '<strong>Fails Rule 23.4.</strong> The tagline sits at the header’s lower left, under the avatar.',
    'failure_alt': 'A header whose tagline is covered by a Charcoal avatar circle at the lower left.',
}
R['23.5'] = {
    'title': 'On X, post one card whole, four steps inside their 2:1 bands, and a link with its page’s card.',
    'rule': ['Post a single card at 1,080 by 1,350 px, which X shows whole. For four pictures, keep each square’s words '
             'and marks inside its centered 2:1 band, since X does not say how its grid crops four, and number each '
             'square among the four. A link to a page on our site shows that page’s share image, cut to 2:1.'],
    'why': 'X shows one picture whole between 2:1 and 3:4, and crops four to fit its grid. Words kept in the band survive '
           'any cut from 2:1 to a square.',
    'basis': 'X’s developer documentation, read November 25 and 28, 2026; X’s help center, from a search; Rule 20.10',
    'specs': [('One picture', '1,080 by 1,350 px, shown whole'),
              ('Four pictures', '1,080 by 1,080 px each, every word inside y 270 to 810'),
              ('Place', 'On a square, “2 of 4”, its place among the pictures; each step keeps its own number'),
              ('Link card', 'The page’s 1,200 by 630 px share image, cut to 1,200 by 600'),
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
    'rule': ['Give each slide one whole step: its name, its number, its date and what happened, under the tracker as the '
             'record ends, so a reader who stops on any slide sees where the bill finished. Say on every slide where it '
             'sits in the set. Begin with the headline and end with the finding and its source, and never run a sentence '
             'from one slide to the next.'],
    'why': 'A reader may stop on any slide, and a screen reader reads each picture by its own alt. A slide that holds a '
           'whole thought makes sense alone.',
    'basis': 'Rules 11.2, 11.4 and 14.141; WCAG 2.2 success criterion 1.3.2',
    'specs': [('Slides', 'Six at 1,080 by 1,350 px; Threads and Instagram take up to 20'),
              ('Each slide', 'One step, its number, its date, what happened, and its place in the set'),
              ('Tracker', 'The guide’s six-step bill tracker at the record’s end, steps that never happened under a '
                          'slash and none marked now, drawn at 2.769 times its 390 px layout'),
              ('First slide', 'The headline, the tracker and a line saying which steps never happened'),
              ('Foot band', 'Charcoal, 224 px, with the record line, the slide’s place and the 96 px sign-off'),
              ('Last slide', 'The finding and the short source line')],
    'builders': ['Read each slide alone, then read its alt alone.'],
    'correct_caption': 'The six slides of S. 146’s path to law, from the headline to the finding.',
    'correct_alt': 'Six Newsprint slides: a headline with the bill’s tracker and a line on the two steps that never '
                   'happened, four slides each naming one step with its date, and a last slide with the finding and '
                   'source.',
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
    'why': 'The grid is where a new reader decides whether to follow. Words cut at a card’s sides read as a mistake.',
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
    'failure_caption': '<strong>Fails Rule 23.8.</strong> A card’s words reach its sides, and the grid’s 3:4 cut takes '
                       'their ends.',
    'failure_alt': 'A card with a dashed 3:4 box inside it, its headline cut at both sides.',
}
R['23.9'] = {
    'title': 'Post a chart as the kit’s social card, the portrait on Instagram.',
    'rule': ['Post a chart as the chart kit’s social card, which redraws it at card scale. On Instagram post the 1,080 by '
             '1,350 px portrait, whose words all sit inside the grid’s 3:4 cut. The 1,080 by 1,080 px square is the kit’s '
             'second crop, for a feed that shows a square whole. Each crop carries the chart’s evidence word, its title, a '
             'short source line and the sign-off.'],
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
                       '5 px in a feed.',
    'failure_alt': 'A small chart in a feed, its labels too small to read.',
}
R['23.10'] = {
    'title': 'Keep a story’s words inside Meta’s safe zones, and put nothing in it the post does not carry.',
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
              ('Figures', 'Each with what it counts, its place and its date, in one ink, size and weight'),
              ('Source', 'The card’s source line, in two lines at 36 px, inside the safe box'),
              ('Foot band', 'Charcoal, 540 px, inside the bottom zone, carrying nothing'),
              ('Words', 'Only those its post carries')],
    'builders': ['Hold the story up on a phone with Instagram’s reply bar showing, and check that nothing hides.'],
    'correct_caption': 'The story at true size with its safe zones, pointing to the imprisonment rates post.',
    'correct_alt': 'A tall Newsprint story with a kicker, a hinge headline, two figures with what they count and the '
                   'source line in its middle, over a Charcoal band at its foot.',
    'failure_caption': '<strong>Fails Rule 23.10.</strong> The figures sit in the bottom 672 px, under Instagram’s reply '
                       'bar.',
    'failure_alt': 'A tall story whose figures sit low, under an outlined box marked as the reply bar.',
}

VIEW_WORDS = {'x-sizes': 'X, estimated', 'threads-sizes': 'Threads, measured', 'instagram-sizes': 'Instagram, estimated',
              'header': '1,500 by 500 px, the file', 'profile-1440': '1440 px, the profile', 'profile-390': '390 px, the profile',
              'x': 'X, 1,080 by 1,350 px', 'x-feed': 'X, in a 390 px feed', 'threads': 'Threads, 1,080 by 1,350 px',
              'threads-feed': 'Threads, in a 390 px feed', 'portrait': '1,080 by 1,350 px, the one Instagram posts',
              'square': '1,080 by 1,080 px, the second crop', 'feed': 'in a 390 px feed', 'x-grid': 'X’s grid of four',
              'x-card': 'a link on X', 'threads-card': 'a link on Threads',
              'slide-1': 'slide 1', 'slide-2': 'slide 2', 'slide-3': 'slide 3', 'slide-4': 'slide 4', 'slide-5': 'slide 5',
              'slide-6': 'slide 6', 'story': '1,080 by 1,920 px',
              'scale': 'shown at {pct} percent on a 1440 px screen', 'true': 'true size on a 1440 px screen'}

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


L8 = 'work/build/assets/identity/lockups/20261028_L8-Monogram-Master.svg'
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


def app(aid, views=None):
    kit_plate(aid)
    v = f' data-oa-app-views="{views}"' if views else ''
    return f'<div data-oa-app="{aid}"{v}></div>'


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
    if not seen:
        return ''
    return '<ul class="lg">' + ''.join(f'<li><span class="lgn">{n}</span> {_esc(w)}</li>' for n, w in sorted(seen, key=lambda x: x[0])) + '</ul>'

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
    return ''.join(f'<div class="rw2"><p class="lab sec">{" · ".join(VIEW_WORDS[v] for v in r)}{scale_words(aid, r)}</p>'
                   f'{app(aid, " ".join(r))}{legend(aid, r)}</div>' for r in layout)


def kit_correct(sid, rid, parts, notes):
    r = R[rid]
    html = css(ROWS_CSS) + LG_STYLE + '<div class="w">' + ''.join(rows(aid, layout) for aid, layout in parts) + '</div>'
    return spec(sid, html, rid, r['correct_alt'], kit_inputs=[KIT_PLATES / f'{a.lower()}.json' for a, _ in parts],
                notes=notes)


# A card drawn to its frame's scale (cqi), for the failure plates: 1,080 px wide is 100cqi, so 36 px is 3.333cqi
CARD = ('.cd{position:relative;container-type:inline-size;width:min(100%,24rem);aspect-ratio:1080/1350;overflow:hidden;'
        'background:var(--oa-color-surface-newsprint);color:var(--oa-color-text-primary-on-newsprint);'
        'border:1px solid var(--oa-color-border-hairline-on-newsprint)}'
        '.cd .k{position:absolute;left:5.93cqi;top:5.93cqi;font-family:var(--oa-type-h3-font-family);'
        'font-weight:var(--oa-type-h3-font-weight);font-size:3.333cqi}'
        '.cd .h{position:absolute;left:5.93cqi;top:13.2cqi;width:88cqi;font-family:var(--oa-type-title-font-family);'
        'font-weight:var(--oa-type-title-font-weight);font-size:10.19cqi;line-height:var(--oa-type-title-line-height);'
        'letter-spacing:var(--oa-type-title-letter-spacing)}'
        '.cd .f{position:absolute;left:5.93cqi;top:40cqi;font-family:var(--oa-type-figure-font-family);'
        'font-weight:var(--oa-type-figure-font-weight);font-size:9.63cqi}'
        '.cd .bd{position:absolute;left:0;right:0;bottom:0;height:33.6cqi;background:var(--oa-color-surface-charcoal)}'
        '.cd .src{position:absolute;left:0.6cqi;right:0.6cqi;bottom:3cqi;font-family:var(--oa-font-family-reading);'
        'font-size:2.22cqi;color:var(--oa-color-text-secondary-on-charcoal)}'
        '.cd .box{position:absolute;left:3.125cqi;top:0;width:93.75cqi;height:100%;'
        'outline:2px dashed var(--oa-color-text-primary-on-newsprint);outline-offset:-2px}')


def card_html(c, src=True, box=True, extra=''):
    a = PAGES['A33'][c]
    return (f'<div class="cd"><p class="k">{a["kicker"][0]}</p><p class="h">{a["headline"][0]}<br>and {a["headline"][1]}</p>'
            # DQ-5 (chat 14): the source line sits inside the band it is drawn on, so its ground is the band's Charcoal; the
            # band spans the card's padding box at left, right and bottom, so the line's place and size do not move
            f'<p class="f">{a["figure"]}</p><div class="bd">'
            + (f'<p class="src">{a["source"]}</p>' if src else '') + '</div>' + ('<div class="box"></div>' if box else '')
            + extra + '</div>')


# ------------------------------------------------------------------------------------------------ the plates
def s_opener():
    html = css(ROWS_CSS) + LG_STYLE + f'<div class="w">{rows("A32", [["profile-1440"]])}{rows("A30", [["profile-390"]])}</div>'
    return spec('s-23-opener', html, None, W['opener_alt'], kit_inputs=[KIT_PLATES / 'a32.json', KIT_PLATES / 'a30.json'],
                notes='Drawn by the application kit: A32’s profile at 1440 px and A30’s at 390 px.')


def s23_1_correct():
    return kit_correct('s-23-1-correct', '23.1', [('A22', [['threads-sizes'], ['x-sizes'], ['instagram-sizes']])],
                       'Drawn by the application kit (A22, chapter 23’s views).')


CIRC = ('.ci{display:flex;align-items:center;justify-content:center;width:12rem;aspect-ratio:1;border-radius:50%;'
        'overflow:hidden;background:var(--oa-color-surface-charcoal)}.ci .mk{width:15rem;flex:none}'
        '.ci img{width:100%;height:auto}')


def s23_1_failure():
    r = R['23.1']
    html = css(CIRC) + f'<div class="w"><div class="ci">{master(L8, 240, 86.5, INK_CHAR)}</div></div>'
    return spec('s-23-1-failure', html, '23.1', r['failure_alt'], surface='charcoal',
                notes='A drawing of a fault: L8 set across a circle, which cuts its O and A.')


def s23_2_correct():
    # DD-3: each feed view in a row of its own, so it draws at true size beside nothing wider (one scale a row, contract C4)
    return kit_correct('s-23-2-correct', '23.2', [('A33', [['x'], ['x-feed'], ['threads'], ['threads-feed']])],
                       'Drawn by the application kit (A33, A01’s layout with chapter 23’s words).')


def s23_2_failure():
    r = R['23.2']
    html = css(CARD) + f'<div class="w">{card_html("x")}</div>'
    return spec('s-23-2-failure', html, '23.2', r['failure_alt'], exempt=['scale', 'size'], readable=False,
                notes='A drawing of a fault: a card drawn to its frame’s scale (cqi), its source line at 24 px of 1,080 '
                      'and past the dashed 3:4 box, off the type scale.')


TABLE = (f'.tb{{border-collapse:collapse;width:100%;{ty("bodySmall")}}}'
         '.tb th,.tb td{text-align:left;vertical-align:top;padding:8px 12px 8px 0;'
         'border-bottom:1px solid var(--oa-color-border-hairline)}'
         f'.tb th{{{ty("label")}}}'
         '@container (max-width:30em){.tb thead{display:none}.tb tr{display:block;padding:8px 0;'
         'border-bottom:1px solid var(--oa-color-border-hairline)}.tb td{display:block;border:0;padding:2px 0}}')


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
    return kit_correct('s-23-4-correct', '23.4', [('A30', [['header'], ['profile-1440'], ['profile-390']])],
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
    return kit_correct('s-23-5-correct', '23.5', [('A35', [['x-grid']]), ('A37', [['x-card']])],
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
    return kit_correct('s-23-7-correct', '23.7',
                       [('A35', [['slide-1', 'slide-2'], ['slide-3', 'slide-4'], ['slide-5', 'slide-6']])],
                       'Drawn by the application kit (A35, the six slides).')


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
    wide = '<style>.cd .h{left:1cqi;width:110cqi;white-space:nowrap}</style>'
    html = css(CARD) + wide + f'<div class="w">{card_html("threads", src=False)}</div>'
    return spec('s-23-8-failure', html, '23.8', r['failure_alt'], exempt=['scale', 'size'], readable=False,
                notes='A drawing of a fault: a card drawn to its frame’s scale (cqi) whose headline runs past the dashed '
                      '3:4 box at both sides.')


def s23_9_correct():
    return kit_correct('s-23-9-correct', '23.9', [('A34', [['portrait', 'square'], ['feed']])],
                       'Drawn by the application kit (A34): the chart kit’s S95 card, placed and not redrawn.')


TINY = ('.ti{container-type:inline-size;width:min(100%,22.375rem);padding:8px;background:var(--oa-color-surface-newsprint);'
        'border:1px solid var(--oa-color-border-hairline-on-newsprint)}'
        '.ti svg{display:block;width:100%;height:auto}'
        '.ti .l{font-family:var(--oa-font-family-reading);font-size:1.45cqi;color:var(--oa-color-text-secondary-on-newsprint)}')


def s23_9_failure():
    r = R['23.9']
    dots = ''.join(f'<circle cx="{14 + i * 6.8}" cy="{20 + (i * 13 % 37)}" r="2" '
                   'fill="var(--oa-color-graphic-essential-on-newsprint)"/>' for i in range(50))
    html = (css(TINY) + f'<div class="w"><div class="ti"><svg viewBox="0 0 364 64" aria-hidden="true">{dots}</svg>'
            f'<p class="l">{S95["title"]}</p></div></div>')
    return spec('s-23-9-failure', html, '23.9', r['failure_alt'], exempt=['scale', 'size'], readable=False,
                notes='A drawing of a fault: a page chart drawn at a feed’s scale (cqi), its words at about 5 px, off '
                      'the type scale.')


def s23_10_correct():
    return kit_correct('s-23-10-correct', '23.10', [('A36', [['story']])],
                       'Drawn by the application kit (A36), with Meta’s safe zones in its overlay.')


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


PLATES = [s_opener, s23_1_correct, s23_1_failure, s23_2_correct, s23_2_failure, s23_3_correct, s23_3_failure,
          s23_4_correct, s23_4_failure, s23_5_correct, s23_5_failure, s23_6_correct, s23_6_failure, s23_7_correct,
          s23_7_failure, s23_8_correct, s23_8_failure, s23_9_correct, s23_9_failure, s23_10_correct, s23_10_failure]


# ------------------------------------------------------------------------------------------------ the chapter
def build_chapter():
    waiting = []
    for f in PLATES:
        try:
            f()
        except Waiting as e:
            waiting.append(f'{f.__name__}: {e}')
    rules = []
    for rid in sorted(R, key=lambda k: int(k.split('.')[1])):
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
        'groups': [{'before_rule': b, 'number': i, 'title': t, 'line': l} for i, (b, t, l) in enumerate(W['groups'], 1)],
        'rules': rules,
        'extras': [],
        'related_chapters': [{'chapter': c, 'reason': t} for c, t in W['related_chapters']],
        'sources': W['sources'],
    }
    return ch, waiting


APPS = ('A30', 'A31', 'A32', 'A33', 'A34', 'A35', 'A36', 'A37')


def page_words(aid):
    if aid == 'all':
        return {k: page_words(k) for k in APPS}
    if aid in APPS:
        return {'frame': FRAME, 'profile': PROFILE, 'tagline': TAGLINE, **PAGES.get(aid, {})}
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
          'instagram_post': 2200, 'alt': 1000}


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
    alts = [('A33 x', PAGES['A33']['x'].get('alt')), ('A33 threads', PAGES['A33']['threads'].get('alt')),
            ('A34', PAGES['A34'].get('alt')), ('A35', PAGES['A35'].get('alt'))]
    bad += [f'{w}: alt {len(t)} characters, over 1,000 (AL-45)' for w, t in alts if t and len(t) > L['alt']]
    if bad:
        raise SystemExit('; '.join(bad))


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--check', action='store_true', help='build in memory and report; write nothing')
    ap.add_argument('--page-words', metavar='ID', help='print one application’s words as JSON (A30 to A37, or all)')
    a = ap.parse_args()
    if a.page_words:
        print(json.dumps(page_words(a.page_words), ensure_ascii=False, indent=1))
        return
    check_words()
    ch, waiting = build_chapter()
    B.check_chapter(ch)
    for w in waiting:
        print(f'  waiting: {w}')
    used = {ch['opener']['specimen']} | {x['specimen'] for x in ch['extras']}
    for rr in ch['rules']:
        used |= {rr['correct']['specimen'], rr['failure']['specimen']}
    ours = set(ctx.specs)
    total = sum(len(s['html'].encode()) for s in ctx.specs.values())
    print(f'chapter 23: {len(ch["rules"])} rules, {len(ctx.specs)} specimens built ({total:,} bytes before the kit’s frames),'
          f' {len(waiting)} waiting')
    if a.check:
        missing = sorted(used - ours)
        if missing:
            print(f'  not built yet: {", ".join(missing)}')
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
