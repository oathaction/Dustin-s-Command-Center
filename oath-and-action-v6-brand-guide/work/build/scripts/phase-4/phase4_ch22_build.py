"""Chapter 22, Newsletter and email (design director), Phase 4, chat 13b, November 25, 2026.

Usage:
    python3 -I work/build/scripts/phase-4/phase4_ch22_build.py                  write the chapter, specimens and manifest
    python3 -I work/build/scripts/phase-4/phase4_ch22_build.py --check          build everything in memory and report
    python3 -I work/build/scripts/phase-4/phase4_ch22_build.py --page-words A29 print one application's words as JSON
                                                                                 (A22 to A29, or "all"); writes nothing

Writes:
    work/build/guide/chapters/22-newsletter-and-email.json   the chapter, in the content contract chapters 16, 20 and 21 follow
    work/build/guide/specimens/s-22-*.html                   one fragment per specimen this generator owns
    work/build/guide/specimens/manifest-newsletter.json      this chapter's manifest, written whole

Reads, never writes: the Act page's docket file (work/research/20261121_Act-Page-Docket.md) for the email's last story;
research lead 2's R-3 in work/handoffs/phase-4/20261125_Chat-13b-Research-Lead-Notes.md for the post's step; S29's data
(work/build/data/census-cbp-newspaper-publishers.csv) for the figures the email's words print; the chart kit's specs for S28 and S29 (work/build/chart-kit/specs/) and their sidecars (work/build/data/) for the words
around each chart; the application kit's plates and the exports manifest once the kit has drawn them; and tokens.json and
tokens.css (through the stage A helpers).

The layout of every application is work/handoffs/phase-4/20261125_Chapter-22-23-Specs.md, sections 0 to 7 (DD-1), and the
rule plan is its section 15. The applications are drawn by the application kit (A22 to A29, Engineer S's contract in
work/handoffs/phase-4/20261125_Chat-13b-Engineer-S-Notes.md): a correct plate holds only its words around a placeholder,
<div data-oa-app="A26" data-oa-app-views="...">, and the guide build sets the kit's frames in its place. No specimen copies
kit markup. Failure plates and the cover's placeholder are small drawings this file makes from the tokens, each showing one
fault.

Words. Every word a reader sees sits in the WORDS section near the top of this file, so the editor writes them there and
nothing else changes (the brief's section 3.3; the design director's notes, "Words for"):
    W            the chapter's title, instruction, intro, group lines, opener caption and alt, related chapters, sources
    FRAME        the words the kit draws on a platform's own parts in every frame ("Substack's buttons" and the rest)
    PAGES        each application's words: A22 the logo, A23 the wordmark, A25 the email banner, A26 the post, A27 the share
                 image, A28 the welcome page and the two welcome emails, A29 the working email and its plain-text part
    R['22.1'] to R['22.11']   each rule's title, rule, why, basis, specs, builders, captions and alts, then the words drawn
                 inside its failure plate under the keys that follow
    EXTRA_COVER  the extra after Rule 22.2, the cover's place
    EXTRA_FILES  the extra after Rule 22.11, the files
The kit reads FRAME and PAGES by running this file with --page-words, so a word is written once, here. Facts the words carry
(the docket, the deadline, the charts' titles, alts, measure lines and source lines, the locked lines) are read from their
files below and checked, never typed twice; a fact that moves stops the build.

Specimen checks are stage_a_systems_build.Ctx.spec(): no heading or landmark element, no dash, no literal color, no px
font size; every class is prefixed sx-.
"""
import argparse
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
OUT_CH = ROOT / 'work/build/guide/chapters/22-newsletter-and-email.json'
OUT_SP = ROOT / 'work/build/guide/specimens'
MANIFEST = OUT_SP / 'manifest-newsletter.json'
KIT_PLATES = ROOT / 'work/build/app-kit/plates'
EXPORTS = ROOT / 'work/build/exports/phase-4'
CK_SPECS = ROOT / 'work/build/chart-kit/specs'
CH = '22'
ILLUS = B.ILLUS
NB = C.NBSP
T = C.Tokens(C.TOKENS_JSON, C.TOKENS_CSS)
ctx = B.Ctx(T, {}, 'final')


# ================================================================================================ FACTS, read from files
def _read(rel):
    return (ROOT / rel).read_text(encoding='utf-8')


def _need(text, *needles, where=''):
    for n in needles:
        if n not in text:
            raise SystemExit(f'{where}: “{n}” is no longer in the file; reread it and the email’s last story')


# The email's last story is chapter 20's Act piece (DR-309), carried into an issue: the docket file is its one source
DOCKET_FILE = 'work/research/20261121_Act-Page-Docket.md'
_DK = _read(DOCKET_FILE)
DOCKET = {
    'docket': 'FDA-2025-N-2699',
    'closes': 'January 19, 2027',
    'time': '11:59 p.m. Eastern Time',
    'comment_url': 'https://www.regulations.gov/commenton/FDA-2025-N-2699-0001',
    'published': 'November 17, 2026',
    'checked': 'November 21, 2026',
    # ST-5 (chat 14b, the editor): the rule's title for the source line, read with the rest
    'title': 'Rulemaking To Provide That N-acetyl-L-cysteine Is Not Excluded From the Dietary Supplement Definition',
}
_need(_DK, *DOCKET.values(), where=DOCKET_FILE)


# The charts the chapter carries (DD-1, sections 3.4 and 6.4): every word around a chart comes from its spec and sidecar
def chart(sid):
    spec = json.loads((CK_SPECS / f'{sid}.json').read_text())
    ds = spec['dataset'] if isinstance(spec['dataset'], str) else spec['dataset'][0]
    meta = json.loads(_read(f'work/build/data/{ds}.meta.json'))
    return {'id': spec['id'], 'label': spec['evidence_label'], 'grade': spec['grade_line'], 'title': spec['title'],
            'measure': spec['measure_line'], 'alt': spec['alt'],
            'source': spec.get('source_line') or meta['printed_source_line'], 'domain': spec.get('domain')}


POST_CHART = chart('s28')       # the still in the Substack post (D10)
EMAIL_CHART = chart('s29')      # the email's lead chart (D01)
# NB-1 (chat 14b, the editor; D4-573's plan): S20's finding in the welcome emails, so chapter 22 holds a fourth domain (D09);
# its title and its note on the 2015 start read from the spec, its source line from the sidecar
WELCOME_CHART = chart('s20')
_S20_NOTES = json.loads((CK_SPECS / 's20.json').read_text())['notes']
if (not WELCOME_CHART['title'].startswith('The homeownership rate for householders under 35')
        or '2015 sits near its low' not in _S20_NOTES[1]):
    raise SystemExit('s20.json: the title or its note on the 2015 start moved; reread the welcome emails’ words')

# S29's two figures the email's words print, read from its data (DL13b-11, SO-2), never typed: a count that moves stops the
# build, since the words around it were written for these
_PAPERS = {r['year']: int(r['employees'])
           for r in __import__('csv').DictReader(open(ROOT / 'work/build/data/census-cbp-newspaper-publishers.csv'))}
PAPERS_1998, PAPERS_2023 = f'{_PAPERS["1998"]:,}', f'{_PAPERS["2023"]:,}'
if (PAPERS_1998, PAPERS_2023) != ('401,373', '91,350'):
    raise SystemExit('census-cbp-newspaper-publishers.csv: the 1998 and 2023 counts moved; reread the email’s words')

# The post's step (R-3, research lead 2, November 28, 2026): AmeriCorps' comment request on its application questions, read
# from the research lead's notes, the step's one source here; a fact that moves stops the build (DD-3, section 3.3)
STEP_FILE = 'work/handoffs/phase-4/20261125_Chat-13b-Research-Lead-Notes.md'
_ST = _read(STEP_FILE)
STEP = {
    'agency': 'AmeriCorps',
    'closes': 'December 29, 2026',
    'docket': 'CNCS-2026-0364',
    'comment_url': 'https://www.regulations.gov/commenton/CNCS-2026-0364-0001',
    'mail': 'AmeriCorps, Attention: Katie Kane, AmeriCorps, 250 E Street SW, Washington, DC 20525',
    'notice': 'Agency Information Collection Activities; Comment Request; AmeriCorps Application Questions',
    'fr_doc': '2026-22216',
}
_need(_ST, *STEP.values(), where=STEP_FILE)

# The locked lines (Master Brief section 3; H01), quoted exactly
TAGLINE = 'A country that answers to its people.'
PROMISE = 'We explain how a decision is made and give you a practical way to take part.'
ADDRESS = 'oathandaction.org'                     # DR-308: a stand-in, labeled Illustrative
SUBSTACK_ADDRESS = 'oathandaction.substack.com'   # DR-302: a stand-in, labeled Illustrative


# ================================================================================================ WORDS
# Everything a reader sees. The editor's fields: turn 1 by the design director, rewritten by editor 2, November 28, 2026,
# under chapter 02's rules. Facts stay as read above (the docket, the step, the charts' words, S29's two counts, the locked
# lines); the words around them are the editor's. Keys the renderers will read once Engineer S wires them (contract ES-C3,
# Engineer S's "Composed" list): FRAME['measured_live'] and FRAME['overlay'], and in PAGES each application's 'view_alts'
# (one alt a view key) and 'tags' (the size and measure lines a frame prints). A tag or overlay label that holds {w}, {h} or
# {col} takes the number the renderer draws; every other string prints as written.
W = {
    'title': 'Newsletter and email',
    'instruction': ('Set up our Substack from our tokens and masters, and build an email that reads well with images off '
                    'and web fonts unavailable.'),
    'intro': [
        'This chapter sets how Oath & Action appears on Substack, the platform that publishes our newsletter, and in a '
        'working email that any other sending service can send. Substack draws its own pages and emails, so the first two '
        'groups cover the parts it lets a publisher set: the colors and fonts, the pictures that carry our name, the welcome '
        'a new reader meets, and a post from its title to its last step. The third group is the working email, built for '
        'mail apps that block images, drop web fonts or repaint colors for a dark mode, with a plain-text part beside it.',
        'The charts and the steps here are real. The post carries a Census Bureau count of civic and social organizations '
        'with paid staff and ends on AmeriCorps’ request for comments, open until ' + STEP['closes'] + '. The email '
        'carries a count of newspaper publishers’ paid employees and ends on the FDA’s proposed rule on NAC, open for '
        'comment until ' + DOCKET['closes'] + '. The welcome emails carry a Census Bureau finding on homeownership by '
        'age. Our Substack address, the postal address and the email’s merge fields, the slots a sending service fills in '
        'for each reader, are stand-ins, each labeled Illustrative beside it. A place or size labeled our estimate is our '
        'drawing of something we could not measure and no platform page states; where we had a basis, its rule or legend '
        'names it, and we replace it once we can measure it. Each plate’s switch, Show the safe areas, draws numbered boxes over the picture for the sizes this chapter '
        'measures, among them the safe area, the part no app cuts or covers, and the legend under the plate names each '
        'box. The numbers run across every view of one application, so a view’s legend can start past 1. A dashed edge marks where our words and marks stay, the ground dimmed outside '
        'an edge shows what a platform cuts away, a solid edge marks a size, a hatched box marks a platform’s own controls, '
        'captions or marks, and a dashed circle is the circle an app cuts from the avatar.'],
    'groups': [
        ('22.1', 'The publication on Substack',
         'What a reader meets before a post: the colors, the name in the header, the logo, the banner on every email and '
         'the welcome.'),
        ('22.4', 'A post',
         'How a post opens, divides, carries a chart and ends in the fields Substack’s editor gives, and the picture a '
         'share of it shows.'),
        ('22.8', 'The working email',
         'One email any sender can send, readable with images off, in a dark mail app and as plain text.'),
    ],
    'opener_alt': 'Two first screens on a phone: a Substack post at 390 px under a Charcoal header bar with the wordmark, '
                  'and the working email at 375 px under its Charcoal masthead.',
    'opener_caption': 'On a phone, a post on Substack and our working email open the same way, under a Charcoal band with '
                      'our name drawn from its master, and the story follows on Newsprint.',
    'related_chapters': [
        ('01', 'Content labels and the spread of examples across issues and places.'),
        ('02', 'The brand lines and their places, and Rule 02.24’s one step at the end.'),
        ('03', 'L3 in the email’s masthead and banner, and L1 on the welcome page (Rules 03.2 and 03.6).'),
        ('04', 'Ampersand B on the Charcoal tile and the hinge divider (Rules 04.4 and 04.7).'),
        ('05', 'Newsprint, one dark panel a section and one working red (Rules 05.1 and 05.3).'),
        ('06', 'The email’s system fonts and sizes (Rule 06.9).'),
        ('08', 'The lockmark’s footer row, which signs off the email (Rule 08.2).'),
        ('13', 'Evidence labels and source lines.'),
        ('14', 'The charts the post and the email carry, and the still image (Rule 14.13).'),
        ('16', 'The placeholder that holds a photograph’s place (Rule 16.8).'),
        ('19', 'The WCAG map this chapter adds to.'),
        ('20', 'The share preview, and the Act page whose step the email carries.'),
        ('23', 'The same avatar and cards on X, Threads and Instagram.'),
    ],
    'sources': [
        'Source: Substack, help center articles “What are the optimal image dimensions for my Substack publication?” '
        '(4408381685268), “How do I set a custom theme for my Substack?” (360055169471), “How do I edit email headers and '
        'footers on Substack?” (360056142311), “How do I embed media in my post (e.g. images, video, GIFs)?” '
        '(360037832971), “Can I use custom fonts on Substack?” (360037833231), “How do I send a test email of a post on '
        'Substack?” (360037832371), “How do I set up welcome emails on Substack?” (24034796625428) and “How do I crop my '
        'post thumbnail on Substack?” (55331495866772), retrieved November 25, 2026 and read again November 28, 2026, '
        'unchanged. Behind every Substack size, setting and welcome email in this chapter.',
        'Source: our measures of published Substack pages: a post’s text column, 728 px wide in a 1440 px window '
        'and 358 px in a 390 px window, November 25 and 28, 2026; the header, logo, title, cover and welcome image on live '
        'Classic publications, November 28, 2026, from Substack’s own markup and stylesheet, since its image server '
        'refused the browser. Behind Rules 22.1 to 22.6.',
        'Source: Substack’s own web code, the script its pages load, read November 28, 2026, for the fonts its Classic '
        'theme offers; no help page lists them. Behind Rule 22.1.',
        'Source: CAN-SPAM Act of 2003, 15 U.S.C. 7704(a)(5)(A)(iii), and the Federal Trade Commission’s rule, 16 CFR '
        '316.2(p), read at govinfo.gov, the eCFR and Cornell’s Legal Information Institute, November 25, 2026. Behind Rule '
        '22.10. The guide quotes the law’s text and gives no legal advice.',
        'Source: W3C, WCAG2ICT, “Guidance on Applying WCAG 2 to Non-Web Information and Communications Technologies”, '
        'December 11, 2025, and the Understanding pages for WCAG 2.2’s criteria 1.1.1, 1.3.1, 1.3.2, 1.4.5 and 2.4.4, '
        'retrieved November 25, 2026. Behind Rules 22.8 to 22.11.',
        POST_CHART['source'] + ' The post’s chart.',
        EMAIL_CHART['source'] + ' The email’s chart.',
        'Source: Federal Register, document ' + STEP['fr_doc'] + ', AmeriCorps, “' + STEP['notice'] + '”, 91 FR 68497, '
        'October 30, 2026, docket ' + STEP['docket'] + ', read in the Government Publishing Office’s edition, November 28, '
        '2026. The post’s step; comments close ' + STEP['closes'] + '.',
        'Source: Federal Register, document 2026-23351, Food and Drug Administration, “' + DOCKET['title'] + '”, '
        'proposed rule, 91 FR 73717, ' + DOCKET['published'] + ', docket ' + DOCKET['docket'] + '. Retrieved '
        + DOCKET['checked'] + '. The email’s last story; comments close ' + DOCKET['closes'] + '.',
        WELCOME_CHART['source'] + ' The welcome emails.',
    ],
}

# The words the kit draws on a platform's own parts, which the frames show as labeled boxes (DD-1, section 0), with the
# overlay labels and the measure line every Substack frame shares
FRAME = {
    'substack_nav': 'Substack’s navigation',
    'substack_buttons': 'Substack’s buttons',
    'substack_byline': 'Substack’s byline: author, date and buttons',
    'substack_form': 'Substack’s subscribe form',
    'substack_footer': 'Substack’s footer: the mailing address and the unsubscribe link',
    'substack_ground': 'Substack’s standard ground',
    'estimate': 'our estimate',
    'illustrative': 'Illustrative',
    'measured_live': 'measured on a live Classic publication, November 28, 2026',
    'overlay': {
        'A22': {'circle': 'The circle each app cuts', 'b': 'B, 58 percent of the tile’s height',
                # chat 14 (DD-4c, AL-65): the TikTok view's two circles, the second shown as information
                'tiktok_circle': 'The circle TikTok cuts on a profile, 172 px at a 1440 px window',
                'tiktok_ads': ('The smaller circle TikTok’s ads template asks a brand’s mark to stay inside, 66/98 of '
                               'the width. It binds ads; a profile shows the full circle, where B stays whole.')},
        'A23': {'capitals': 'Capitals, 264 px', 'sides': 'Clear space, 1.13x, at each side'},
        'A25': {'clear': 'Clear space, 1.0x', 'minimum': 'L3’s 196 px minimum, as a 343 px column draws the banner'},
        'A26': {'column': 'Substack’s column, {col} px', 'square': 'Substack’s 1:1 limit: no taller than wide'},
        'A27': {'landscape': 'Landscape crop, 16:9', 'square': 'Square crop, 630 by 630, for Top Posts',
                'thumbnail': 'Thumbnail crop, 3:2', 'portrait': 'Portrait crop, 9:16, for the Share Center only'},
        'A29': {'body': 'Email body, 600 px', 'content': 'Content, {w} px', 'screen': 'First screen on a 375 by 667 px phone'},
    },
}
_LIVE = FRAME['measured_live']
_EST = FRAME['estimate']
_THREADS_MEASURED = 'measured on a public Threads profile, November 25 and 28, 2026'
# chat 14 (the editor): the measure date of the new channels' avatar sizes, and a size's words with B's drawn height
_DEC1 = 'measured December 1, 2026'
_B = lambda px: f'{px} px, B {px * 0.58:.1f} px tall: '

# The post (A26): its typed title is the share image's headline (Rules 22.4 and 22.7). CE1 (chat 14b, the editor): a plain
# headline from S28's subject and period, since no rule a reader could look up opens it (Rule 02.27)
# Apply 2 (B23, FE9-07; the research lead's F7, row 7.2): the title states the finding S28's own title holds, and the
# subtitle gives the two counts, read from S28's data with a stop, never typed
_POST_TITLE = 'Civic groups with paid staff had almost a quarter fewer locations in 2023 than in 1998'
_CIVIC = {r['year']: int(r['establishments'])
          for r in __import__('csv').DictReader(open(ROOT / 'work/build/data/census-cbp-civic-organizations.csv'))}
if (_CIVIC['1998'], _CIVIC['2023']) != (32054, 24698) or not 0.20 < 1 - _CIVIC['2023'] / _CIVIC['1998'] < 0.25:
    raise SystemExit('census-cbp-civic-organizations.csv: the 1998 and 2023 counts moved; reread the post’s title and subtitle')
_POST_SUBTITLE = (f'The Census Bureau counted {_CIVIC["1998"]:,} locations in 1998 and {_CIVIC["2023"]:,} in 2023, and its '
                  'count leaves out groups run by volunteers alone.')
_POST_KICKER = 'Explainer · Taking part'
_POST_HEAD = 'What AmeriCorps asks the groups that apply'
_POST_ASK = 'Comment to ' + STEP['agency'] + ' at Regulations.gov'
# The email (A29)
# Apply 2 (FE3-19; F7 row 7.1): the headline as a count of people, the difference of S29's two counts, never typed
_EMAIL_HEADLINE = (f'Newspaper publishers employed {int(PAPERS_1998.replace(",", "")) - int(PAPERS_2023.replace(",", "")):,} '
                   'fewer people in 2023 than in 1998')
_EMAIL_STEP = ('Send your comment to the FDA through Regulations.gov by ' + DOCKET['closes'] + ', and include the docket '
               'number, ' + DOCKET['docket'] + '.')
_EMAIL_ASK = 'Comment at Regulations.gov'
_WELCOME_STEP = ('You can comment now on the FDA’s proposed rule on N-acetyl-L-cysteine (NAC), which would let products '
                 'containing it be sold as dietary supplements, at Regulations.gov until ' + DOCKET['closes'] + '. '
                 'Include the docket number, ' + DOCKET['docket'] + '.')
_PILLARS = ('Our work follows four pillars in order: Explain, Track, Connect and Act. We explain how rules and decisions '
            'work, track where they stand and connect you with the offices that make them, and every issue ends on one '
            'step you can take before its date passes.')
# NB-1: S20's finding, its note on the 2015 start and its whole source line, each read above
_S20_MARGIN = _S20_NOTES[0].split('. ')[0] + '.'
if _S20_MARGIN != 'The rise for householders under 35 passes its margin of error, about 0.8 points at 90 percent confidence.':
    raise SystemExit('s20.json: note 1 no longer opens on the rise’s margin of error; reread the welcome emails’ words')
# Apply 2 (FE3-16; F7 row 7.6): the finding stands as its own paragraph and ends on S20's own gloss of a margin of error,
# the second sentence of its first note, word for word; the note on the start year and the source line make a second
_S20_GLOSS = _S20_NOTES[0].split('. ')[1] + '.'
if _S20_GLOSS != 'A margin of error is the range around a survey figure that sampling allows.':
    raise SystemExit('s20.json: note 1 no longer glosses a margin of error in its second sentence; reread the welcome emails’ words')
_WELCOME_FINDING = ('Every explainer starts from a public record and names it. One of our charts finds that '
                    + WELCOME_CHART['title'][0].lower() + WELCOME_CHART['title'][1:] + ' ' + _S20_MARGIN + ' ' + _S20_GLOSS)
_WELCOME_NOTE = _S20_NOTES[1] + ' ' + WELCOME_CHART['source']


def _email_alt(w, mode):
    how = {'light': 'in the light',
           'dark': 'in its dark treatment, Charcoal grounds with Newsprint words',
           'images-off': 'with every image refused, each image’s alt text where the image stood'}[mode]
    foot = ('the footer on Charcoal under a Stone line' if mode == 'dark' else 'the footer on Newsprint under a hairline')
    return (f'The working email at {w} px, {how}: the date and a link to the web version, the Charcoal masthead with our '
            f'name, the lead story “{_EMAIL_HEADLINE}” with its chart and source line, a hairline, the last story with the '
            'docket’s deadline in a Charcoal panel, the hinge divider, the step and the red ask “' + _EMAIL_ASK + '”, then '
            f'{foot}, with the lockmark, the tagline and the lines the law and the reader need.')


PAGES = {
    'A22': {
        'alt': 'Ampersand B in red on a Charcoal square, the logo of Oath & Action.',
        'view_alts': {
            '1080': 'The logo file, 1,080 by 1,080 px: ampersand B in red, centered on a Charcoal square that fills the file.',
            'substack-sizes': 'The logo at 256 px, the size Substack asks for, and at 40 and 32 px with the 8 px corners '
                              'Substack draws in its desktop and phone headers.',
            'x-sizes': 'The logo cut to a circle at 134, 80 and 40 px, the sizes we estimate for X on a desktop '
                       'profile, a phone profile and beside a post.',
            'threads-sizes': 'The logo cut to a circle at 84, 64 and 36 px, the sizes measured on Threads on a desktop '
                             'profile, a phone profile and beside a post.',
            'instagram-sizes': 'The logo cut to a circle at 150, 77 and 32 px, the sizes we estimate for Instagram '
                               'on a desktop profile, a phone profile and beside a post.',
            # chat 14 (DD-4b to DD-4d), the editor: YouTube's, TikTok's and LinkedIn's sizes, and the two new files
            'youtube-sizes': 'The logo cut to a circle at 160, 98 and 72 px: YouTube’s channel page on a desktop, the '
                             'size YouTube’s help page states, and the channel page on a phone.',
            'tiktok-sizes': 'The logo cut to a circle at 172 and 140 px, the sizes measured on TikTok’s profile at a 1440 '
                            'px window and a 390 px window.',
            'linkedin-sizes': 'The logo as a square tile at 128, 64 and 48 px, the sizes measured on LinkedIn’s company '
                              'page, its sign-in prompt and its list of affiliated pages.',
            '800': 'The logo file, 800 by 800 px, for YouTube’s profile picture: ampersand B in red, centered on a '
                   'Charcoal square that fills the file.',
            '400': 'The logo file, 400 by 400 px, for LinkedIn’s company logo: ampersand B in red, centered on a Charcoal '
                   'square that fills the file.',
        },
        'tags': {
            'substack-sizes': ['256 px: the size Substack asks for, at least',
                               '40 px with 8 px corners: Substack’s desktop header, ' + _LIVE,
                               '32 px with 8 px corners: Substack’s phone header, where no wordmark takes the bar, ' + _LIVE],
            'x-sizes': ['134 px: X’s profile on a desktop, ' + _EST, '80 px: X’s profile on a phone, ' + _EST,
                        '40 px: beside a post, ' + _EST],
            'threads-sizes': ['84 px: Threads’ profile at 1440, ' + _THREADS_MEASURED,
                              '64 px: Threads’ profile at 390, ' + _THREADS_MEASURED,
                              '36 px: beside each post, ' + _THREADS_MEASURED],
            'instagram-sizes': ['150 px: Instagram’s profile on a desktop, ' + _EST,
                                '77 px: Instagram’s profile on a phone, ' + _EST, '32 px: beside a post, ' + _EST],
            # each size with B's drawn height, 58 percent of the tile (Rule 23.1), and its basis
            'youtube-sizes': [_B(160) + 'YouTube’s channel page at 1440 and 1024 px windows, ' + _DEC1,
                              _B(98) + 'the size YouTube’s help page states',
                              _B(72) + 'YouTube’s channel page at a 390 px window, ' + _DEC1],
            'tiktok-sizes': [_B(172) + 'TikTok’s profile at a 1440 px window, ' + _DEC1,
                             _B(140) + 'TikTok’s profile at a 390 px window, ' + _DEC1],
            'linkedin-sizes': [_B(128) + 'LinkedIn’s company page at 1440 and 390 px windows, ' + _DEC1,
                               _B(64) + 'LinkedIn’s sign-in prompt, ' + _DEC1,
                               _B(48) + 'LinkedIn’s list of affiliated pages, ' + _DEC1],
        },
    },
    'A23': {
        'alt': 'The Oath & Action wordmark in Newsprint letters with a red ampersand, on Charcoal.',
        'view_alts': {
            '3180': 'The wordmark file, 3,180 by 288 px: the Oath & Action wordmark in Newsprint letters with a red '
                    'ampersand, filling the file’s height on Charcoal, with Charcoal at each side.',
            'header-1440': 'Substack’s header at a 1440 px window: a Charcoal bar 76 px tall with the Oath & Action '
                           'wordmark at its left, 24 px tall, and Substack’s buttons as labeled boxes.',
            'header-390': 'Substack’s header at a 390 px window: a Charcoal bar 56 px tall with the Oath & Action wordmark '
                          'at its left, 20 px tall, and Substack’s buttons as labeled boxes.',
        },
        'tags': {
            'header-1440': 'The wordmark 24 px tall, the size we set, in a bar 76 px tall: Substack’s bar runs the '
                           'wordmark size plus 52 px, measured on two live Classic publications, November 28, 2026',
            'header-390': 'The bar 56 px tall and the wordmark 20 px tall, Substack’s cap on a phone: ' + _LIVE,
        },
    },
    'A25': {
        # DF5 (chat 14b, the editor): an export's alt names our mark in words a reader knows, and no guide code
        'alt': 'Our name, Oath & Action, with our mark at its right, in Newsprint with a red ampersand and lever, on a '
               'Charcoal band.',
        'view_alts': {
            '1100': 'The email banner file, 1,100 by 220 px: our name, Oath & Action, with our mark at its right, in '
                    'Newsprint with a red ampersand and lever, on Charcoal.',
            'email-600': 'The top of a Substack email at 600 px, on Substack’s standard White ground: the Charcoal banner '
                         'with L3 across the email, then Substack’s byline as a labeled box.',
            'email-375': 'The top of a Substack email at 375 px, on Substack’s standard White ground: the Charcoal banner '
                         'with L3 across the email, then Substack’s byline as a labeled box.',
        },
        'tags': {'email': 'The banner drawn at the email’s width: ' + _EST},
    },
    'A26': {
        'title': _POST_TITLE,
        'subtitle': _POST_SUBTITLE,
        'kicker': _POST_KICKER,
        'lead': ['The industry codes the Census Bureau uses define civic and social organizations as groups that promote '
                 '“the civic and social interests of their members”, such as alumni associations, parent-teacher '
                 'associations, fraternal lodges and veterans’ membership organizations.',
                 'The Bureau’s County Business Patterns, its yearly count of employers, counts their locations. A location, '
                 'which the Bureau calls an establishment, is one place where an organization does business with paid '
                 'employees, and one organization can run several.'],
        'evidence': [POST_CHART['label'], POST_CHART['grade']],
        'chart_title': POST_CHART['title'],
        'measure': POST_CHART['measure'],
        'alt': POST_CHART['alt'],
        'caption': POST_CHART['source'],
        'table_link': 'The table behind this chart, on our site',
        'section_head': _POST_HEAD,
        'body': ['AmeriCorps, the federal agency for national service, whose legal name is the Corporation for National and '
                 'Community Service, funds programs that organizations and state, local and Tribal governments run. It is '
                 'asking the public about the questions on its application for those funds. The revision it proposes adds, '
                 'among other things, choices for describing the need a project meets and how it manages the project and its volunteers.',
                 'AmeriCorps asks whether the questions are needed, whether its estimate of the time they take is right, '
                 'and how to make them clearer and less work for the groups that answer them. Comments go into the request’s '
                 'public file, called its docket, on Regulations.gov, the website most federal agencies use for comments, '
                 'where anyone can read them.'],
        'step': ('Comment to ' + STEP['agency'] + ' on its application questions by ' + STEP['closes'] + ', at '
                 'Regulations.gov, docket ' + STEP['docket'] + '.'),
        'ask': _POST_ASK,
        'signoff': TAGLINE,
        'view_alts': {
            '1440-screen': 'A Substack post’s first window at 1440 px: the Charcoal header bar with the wordmark, the typed '
                           f'title “{_POST_TITLE}”, the subtitle, Substack’s byline as a labeled box, the kicker '
                           f'“{_POST_KICKER}” in bold, and the first two paragraphs.',
            '390-screen': 'A Substack post’s first window at 390 px: the Charcoal header bar with the wordmark, the typed '
                          f'title “{_POST_TITLE}”, the subtitle, Substack’s byline as a labeled box, the kicker '
                          f'“{_POST_KICKER}” in bold, and the first paragraph.',
            '1440-chart': 'The chart block of a Substack post at 1440 px: the evidence line, the chart’s title as a heading, '
                          'the measure line and the reading guide, the still of the chart at the column’s width with its '
                          'source line inside it, the caption with the source line and a link to the chart’s table, and '
                          'the note on what the count leaves out.',
            '390-chart': 'The chart block of a Substack post at 390 px: the evidence line, the chart’s title as a heading, '
                         'the measure line and the reading guide, the still of the chart at the column’s width with its '
                         'source line inside it, the caption with the source line and a link to the chart’s table, and '
                         'the note on what the count leaves out.',
            '390-end': f'The end of a Substack post at 390 px: the section head “{_POST_HEAD}”, two paragraphs, Substack’s '
                       f'divider, the step in bold, one Charcoal button reading “{_POST_ASK}”, the tagline “{TAGLINE}”, '
                       'and Substack’s buttons as a labeled box.',
        },
        'tags': {'screen': 'The bar, the wordmark and the title’s size: ' + _LIVE},
    },
    'A27': {
        'kicker': ['Explainer', 'Taking part'],
        'headline': ['Civic groups', 'with paid staff,', '1998 to 2023.'],
        'focal': 'center',
        'view_alts': {
            '1200': 'Substack’s share image, 1,200 by 630 px, on Newsprint: the kicker “Explainer · Taking part”, the '
                    'headline “Civic groups with paid staff, 1998 to 2023.”, and a Charcoal band with our name, Oath & '
                    'Action, and our mark, all inside the centered square each crop in Substack’s lists keeps.',
            'crops': 'Substack’s share image cut to its square crop at 160 px and its landscape crop at 360 px, the sizes '
                     'we estimate for Substack’s lists; every word and mark stays whole in both.',
        },
        'tags': {'square': 'The square crop at 160 px: ' + _EST, 'landscape': 'The landscape crop at 360 px: ' + _EST},
    },
    'A28': {
        'alt': 'The Oath & Action wordmark in Newsprint letters with a red ampersand, centered on a wide Charcoal band.',
        'description': PROMISE,
        'skip': 'Not now',
        'free': {
            'subject': 'Welcome to Oath & Action',
            'heading': 'Welcome to Oath & Action',
            'body': [PROMISE, _PILLARS, _WELCOME_FINDING, _WELCOME_NOTE, _WELCOME_STEP],
            'signoff': TAGLINE,
        },
        'imported': {
            'subject': 'You are on the Oath & Action list',
            'heading': 'You signed up for Oath & Action, and our emails now come from Substack',
            'body': ['You gave us your email address at {{signup_place}}, so we added you to this list. The '
                     'Unsubscribe link at the foot of every email takes you off it.',
                     PROMISE, _PILLARS, _WELCOME_FINDING, _WELCOME_NOTE, _WELCOME_STEP],
            'signup_place': 'a public meeting in Alder County',
            'signoff': TAGLINE,
        },
        'not_used': 'Oath & Action takes free subscriptions only, so the paid and the founding welcome emails are not used.',
        'view_alts': {
            '1440': 'Substack’s welcome page at 1440 px, on Newsprint: the welcome image, our wordmark on a wide Charcoal '
                    f'band, over the reader promise “{PROMISE}”, Substack’s subscribe form as a labeled box, and the skip '
                    'link “Not now”.',
            '390': 'Substack’s welcome page at 390 px, on Newsprint: the welcome image, our wordmark on a wide Charcoal '
                   f'band, over the reader promise “{PROMISE}”, Substack’s subscribe form as a labeled box, and the skip '
                   'link “Not now”.',
            'free-600': 'The free welcome email at 600 px, in Substack’s template on its standard White ground: the '
                        'Charcoal banner with L3, the heading “Welcome to Oath & Action”, the reader promise, a paragraph '
                        'on our four pillars, a Census Bureau finding on homeownership with its source line, a step with '
                        'its date, and the tagline, then Substack’s footer as a labeled box.',
            'free-375': 'The free welcome email at 375 px, in Substack’s template on its standard White ground: the '
                        'Charcoal banner with L3, the heading “Welcome to Oath & Action”, the reader promise, a paragraph '
                        'on our four pillars, a Census Bureau finding on homeownership with its source line, a step with '
                        'its date, and the tagline, then Substack’s footer as a labeled box.',
            'imported-600': 'The imported welcome email at 600 px, in Substack’s template on its standard White ground: '
                            'the Charcoal banner with L3, the heading “You signed up for Oath & Action, and our emails now '
                            'come from Substack”, where the reader signed up, labeled Illustrative, and how to leave the '
                            'list, then the free email’s words, the tagline and Substack’s footer as a labeled box.',
            'imported-375': 'The imported welcome email at 375 px, in Substack’s template on its standard White ground: '
                            'the Charcoal banner with L3, the heading “You signed up for Oath & Action, and our emails now '
                            'come from Substack”, where the reader signed up, labeled Illustrative, and how to leave the '
                            'list, then the free email’s words, the tagline and Substack’s footer as a labeled box.',
        },
        'tags': {'page': 'The image {w} by {h} px in Substack’s box: ' + _LIVE},
    },
    'A29': {
        'subject': 'Newspaper publishers’ staff since 1998, and an FDA rule open for comment',
        'preview': 'Newspaper publishers had ' + PAPERS_2023 + ' paid employees in 2023, and you can comment on the FDA’s '
                   'proposed rule on NAC until ' + DOCKET['closes'] + '.',
        'date': 'November 25, 2026',
        'web_link': 'Read this email on the web',
        'lead': {
            'kicker': ['Explainer', 'Newspapers'],
            'headline': _EMAIL_HEADLINE,
            'dek': 'The Census Bureau counted ' + PAPERS_1998 + ' paid employees at newspaper publishers, print and '
                   'online, in March 1998, and ' + PAPERS_2023 + ' in March 2023.',
            'evidence': [EMAIL_CHART['label'], EMAIL_CHART['grade']],
            'chart_title': EMAIL_CHART['title'],
            'measure': EMAIL_CHART['measure'],
            'alt': EMAIL_CHART['alt'],
            'source': EMAIL_CHART['source'],
            'table_link': 'The table behind this chart, on our site',
            'body': ['The count takes in everyone on a newspaper publisher’s payroll in the pay period that includes '
                     'March 12. It leaves out freelancers, the self-employed and newsrooms in other industries, among them '
                     'news sites that publish only online, which the Census Bureau classes in another industry.'],
            'link': 'Read the explainer on newspaper publishers’ staff',
        },
        'last': {
            'kicker': 'Act · How to take part',
            'headline': 'How to comment on the FDA’s proposed rule on NAC',
            'record': ['The Food and Drug Administration proposes to let products containing N-acetyl-L-cysteine (NAC), '
                       'which it approved as a drug in 1963, be sold as dietary supplements. Anyone may comment in the '
                       'rule’s public file, called its docket, until ' + DOCKET['closes'] + ', and the agency then decides '
                       'whether to make the rule final.',
                       'In 2021, two citizen petitions asked the '
                       'FDA to conclude that NAC is not excluded from the definition of a dietary supplement. The law keeps '
                       'some drug ingredients out of that definition, the rule says, “to prevent manufacturers from '
                       'escaping appropriate safety and efficacy review and FDA oversight for drugs” and “to protect the '
                       'incentives for new drug development” (page 73720).',
                       'The rule finds “a reasonable expectation of safety for the use of NAC in or as a dietary '
                       'supplement” (page 73722), and it asks commenters whether selling NAC as a supplement “has '
                       'negatively impacted NAC drug development or is anticipated to in the future” (page 73723).'],
            'panel_label': 'Docket ' + DOCKET['docket'],
            'panel_fact': 'As of ' + DOCKET['checked'] + ', comments close ' + DOCKET['closes'] + ', at ' + DOCKET['time']
                          + '.',
            'step': _EMAIL_STEP,
            'ask': _EMAIL_ASK,
        },
        'footer': {
            'tagline': TAGLINE,
            'why': 'You get this email because you signed up at {{signup_place}}.',
            'signup_place': 'oathandaction.org',
            'sender': 'Oath & Action',
            'postal_address': '100 Example Street, Alder County, ST 00000',
            'unsubscribe': 'Unsubscribe from these emails',
            'preferences': 'Choose which emails you get',
        },
        'images': {'masthead': 'Oath & Action', 'divider': '', 'lockmark': ''},
        'plain': {'chart': 'Chart', 'image': 'Image'},
        'illustrative': 'Illustrative',
        # the address slots (DD-1 6.6): addresses only, on the stand-in domain, so they print no words of their own
        'slots': {'web_version_url': f'https://{ADDRESS}/email/2026-11-25',
                  'piece_url': f'https://{ADDRESS}/explainers/newspaper-publishers-staff',
                  'table_url': f'https://{ADDRESS}/charts/s29#table',
                  'unsubscribe_url': f'https://{ADDRESS}/email/unsubscribe',
                  'preferences_url': f'https://{ADDRESS}/email/preferences'},
        'view_alts': {
            '600-light': _email_alt(600, 'light'), '375-light': _email_alt(375, 'light'),
            '600-dark': _email_alt(600, 'dark'), '375-dark': _email_alt(375, 'dark'),
            '600-images-off': _email_alt(600, 'images-off'), '375-images-off': _email_alt(375, 'images-off'),
            '375-light-screen': 'The first screen of the working email on a 375 by 667 px phone: the date, the link to the '
                                'web version, the Charcoal masthead with our name, and the lead story’s kicker, headline '
                                'and first lines.',
            '375-end': f'The end of the working email at 375 px: the step “{_EMAIL_STEP}”, the red ask “{_EMAIL_ASK}”, then '
                       'the footer on Newsprint with the lockmark and the tagline, why the reader gets the email, the '
                       'sender’s name and postal address labeled Illustrative, and links to unsubscribe, to choose which '
                       'emails come and to read the email on the web.',
            'plain-text': 'The working email’s plain-text part as a mail app shows it: every word of the HTML in the same '
                          'order, each heading on its own line and each link written out after its words.',
        },
    },
}

# DR-378 (board 2, A8; W3): each note a frame shown below true size draws becomes a line under the frame, its own words
# with the period, in the order the frame draws them (the design director's contract L); the kit drops the note from the
# guide's frame alone, and every export keeps it. A28's line fills the tag's size with the box the 1440 px frame draws.
PAGES['A23']['legend_lines'] = {'header-1440': [PAGES['A23']['tags']['header-1440'] + '.']}
PAGES['A26']['legend_lines'] = {'390-opener': [PAGES['A26']['tags']['screen'] + '.'],
                                '1440-screen': [PAGES['A26']['tags']['screen'] + '.']}
PAGES['A28']['legend_lines'] = {'1440': [PAGES['A28']['tags']['page'].format(w=680, h=315) + '.']}

# AX-1 (chat 14b, the editor): the banner's frames print our estimate, and their alts say so in the label's own words
for _v in ('email-600', 'email-375'):
    PAGES['A25']['view_alts'][_v] = f"{PAGES['A25']['view_alts'][_v]} {PAGES['A25']['tags']['email']}."

# AX-3 (chat 14b, the editor, turn 3): a frame whose words fill a page carries them in its alt, or, for the whole
# email, says the files the lines under the plate open hold every word (AL-63)
def _q(*runs, lead='Its words: '):
    """AX-3 and AX-4: the words a picture shows, in its order, each in quotation marks; no stop doubled after a quote"""
    rs = [r.strip() for r in runs if r and r.strip()]
    return lead + '; '.join(f'“{r}”' for r in rs) + ('' if rs and rs[-1][-1] in '.?!' else '.')

_A26 = PAGES['A26']
PAGES['A26']['view_alts']['1440-screen'] = (
    'A Substack post’s first window at 1440 px: the Charcoal header bar with the wordmark, Substack’s buttons as a box '
    f'labeled “{FRAME["substack_buttons"]}”, then ' + _q(_POST_TITLE, _A26['subtitle'], lead='its words: ') + ' Then Substack’s byline as a box '
    f'labeled “{FRAME["substack_byline"]}”, and ' + _q(_POST_KICKER, *_A26['lead'], lead='the words: ') + ' Under it: '
    + _A26['tags']['screen'] + '.')
PAGES['A26']['view_alts']['390-screen'] = (
    'A Substack post’s first window at 390 px: the Charcoal header bar with the wordmark, then '
    + _q(_POST_TITLE, _A26['subtitle'], lead='its words: ') + f' Then Substack’s byline as a box labeled “{FRAME["substack_byline"]}”, and '
    + _q(_POST_KICKER, _A26['lead'][0], lead='the words: '))
PAGES['A26']['view_alts']['390-end'] = (
    'The end of a Substack post at 390 px: ' + _q(_POST_HEAD, *_A26['body'], lead='the section head and its words, ') + ' Substack’s divider, then the step in '
    'bold, one Charcoal button and the tagline: ' + _q(_A26['step'], _POST_ASK, TAGLINE, lead='')
    + f' Substack’s buttons as a box labeled “{FRAME["substack_buttons"]}”.')
for _w in ('1440', '390'):
    PAGES['A26']['view_alts'][f'{_w}-chart'] = (
        f'The chart block of a Substack post at {_w} px: the evidence line “{POST_CHART["label"]} · {POST_CHART["grade"]}”, '
        f'the chart’s title as a heading, “{POST_CHART["title"]}”, the measure line, “{POST_CHART["measure"]}”, and the '
        f'still of the chart at the column’s width. The chart: {POST_CHART["alt"]} Its caption gives the source line, '
        f'“{POST_CHART["source"]}”, and the link “{_A26["table_link"]}”, and the note on what the count leaves out follows.')
# A29: an alt cannot hold an email (AX-3, kind 3); the lines under the plate open its HTML and plain-text files at every width
for _v in ('600-light', '375-light', '600-dark', '375-dark', '600-images-off', '375-images-off', '375-end',
           '375-light-screen'):
    PAGES['A29']['view_alts'][_v] += (' Every word in it is as in the working email’s HTML file and its plain-text part, '
                                      'which the lines under the plate open.')
# A28's welcome emails: every word, in order
for _k, _w in (('free', '600'), ('free', '375'), ('imported', '600'), ('imported', '375')):
    _e = PAGES['A28'][_k]
    _body = [b.replace('{{signup_place}}', PAGES['A28']['imported']['signup_place'] + ' (Illustrative)') for b in _e['body']]
    PAGES['A28']['view_alts'][f'{_k}-{_w}'] = (
        f'The {_k} welcome email at {_w} px, in Substack’s template on its standard White ground: the Charcoal banner '
        'with our name and mark. ' + _q(_e['heading'], *_body, _e['signoff'])
        + f' Substack’s footer as a box labeled “{FRAME["substack_footer"]}”.')

# R-4 and R-6 (turn 5): the opener's two views, and the short alts of the two page PNGs
PAGES['A26']['view_alts']['390-opener'] = PAGES['A26']['view_alts']['1440-screen'].replace('at 1440 px', 'at 390 px', 1)
PAGES['A29']['view_alts']['375-opener'] = (
    'The working email at 375 px, its first screen, cut at the last whole paragraph above the phone screen’s foot: the date '
    'and a link to the web version, the Charcoal masthead with our name and the lead story’s first words. Every word in it '
    'is as in the working email’s HTML file and its plain-text part, which the lines under the plate open.')
PAGES['A26'].setdefault('view_alts_short', {})['1440-screen'] = (f'The first screen of our Substack post, “{_POST_TITLE}”, '
                                                                 'at 1440 px.')
PAGES['A28'].setdefault('view_alts_short', {})['1440'] = ('Our Substack welcome page at 1440 px, with the reader promise '
                                                          'under our wordmark.')

R = {}

# ---- Group 1, the publication on Substack
R['22.1'] = {
    'title': 'Set Substack’s colors, fonts and links from our tokens, with Charcoal for every button.',
    'rule': ['We use Classic, the Substack page design that sets a post in one column under its header. On it, set the '
             'background, the welcome page and the footer in Newsprint, and the header, the secondary footer, the accent and the subscribe color in Charcoal. Underline links in posts. Set '
             'the body in Inter. Set post titles and section titles in Inter Tight 800 if Substack still offers it when you '
             'set up the publication, and otherwise in Sans, Substack’s system face, at 700.',
             'Substack paints every button in the accent color, so a Charcoal accent puts no red on a button. A post’s '
             'header is its first dark panel, and the wordmark sits on it.'],
    'why': 'Substack lets a publisher set seven colors and four fonts, and draws everything else itself. Set from our '
           'tokens, its pages keep our colors and our one working red, the same ones our website uses.',
    'basis': 'Rules 05.1, 05.3 and 18.5; Substack’s help center, retrieved November 25, 2026 and read again November 28, '
             '2026; Substack’s web code, read November 28, 2026, for its font lists',
    'specs': [('Background, Welcome, Footer', 'Newsprint'),
              ('Header, Secondary footer', 'Charcoal'),
              ('Accent, Subscribe', 'Charcoal: Substack paints every button in them, and Pillar Red would put red on '
                                    'each one, its label at 2.96 to 1 on Newsprint'),
              ('Links in posts', 'Underlined'),
              ('Post images', 'Square corners; cropping set to Center, so Substack never guesses at a crop'),
              ('Drop caps', 'Off'),
              ('Body font', 'Inter, at 400, the one weight Substack offers'),
              ('Title fonts', 'Post titles and section titles in Inter Tight 800 if Substack’s list still offers it; '
                              'its code marks the face as retired, so otherwise Sans, the system face, at 700'),
              ('Footer', 'Default layout; the name banner hidden; the wordmark off; a link to our Instagram'),
              ('Sender name', 'Oath & Action; Substack sends from its own address')],
    'builders': ['Set the colors and fonts before the first post. Then send yourself a test email, since Substack’s emails '
                 'keep their own fonts and ground.'],
    'correct_caption': 'Substack’s header on a 1440 px desktop and a 390 px phone: the Charcoal bar with our wordmark, '
                       'and Substack’s own parts in outline.',
    'correct_alt': 'Two Substack headers, desktop and phone, each a Charcoal bar with the Oath & Action wordmark in '
                   'Newsprint at the left and Substack’s buttons drawn as outlined boxes.',
    'failure_caption': '<strong>Fails Rule 22.1.</strong> The accent is Pillar Red, so every Substack button turns red: '
                       'three reds in one view, each label at 2.96 to 1.',
    'failure_alt': 'Three buttons in red on Newsprint, labeled Subscribe, Share and Leave a comment.',
    'fail_buttons': ['Subscribe', 'Share', 'Leave a comment'],
}
R['22.2'] = {
    'title': 'Draw our name from the masters in every picture Substack sets, and give each picture its own ground.',
    'rule': ['Upload ampersand B on the Charcoal tile as the logo, the wordmark on Charcoal for the header, and L3, the wordmark with the lockmark, on a '
             'Charcoal band as the email banner. Set Substack’s wordmark size to 24 px. Each picture carries its own '
             'opaque ground, so no page or mail app can set a dark ground behind letters drawn to read on light.',
             'Substack types our name in a font wherever a publisher leaves it a text field. Where Substack takes a '
             'picture in the field’s place, the picture is drawn from our masters.'],
    'why': 'Our name is drawn artwork, and a typed name takes a font’s ampersand. A transparent picture drawn for one '
           'ground vanishes on another, since Charcoal letters measure 1.12 to 1 against black. Substack also trims a '
           'wordmark file’s white and transparent edges, so only an opaque ground keeps its clear space.',
    'basis': 'Rules 03.1, 03.3, 03.4, 03.6 and 04.7; the avatar our founder and editor approved on November 7, 2026, and '
             'the print L3 he approved on November 10, 2026; Substack’s help center, read again November 28, 2026; our '
             'measure of live Classic publications, November 28, 2026',
    'specs': [('Logo', '1,080 by 1,080 px: B on the Charcoal tile, 58 percent of its height. Substack asks for 256 px or '
                       'larger and draws it 40 px with 8 px corners in a desktop header and 32 px on a phone'),
              # PR-S3 (board 2, C1; DR-390): a clause naming Substack's 21:4 and the upload test (RL13b2-4)
              ('Wordmark', '3,180 by 288 px on Charcoal: the display master, centered, its capitals 264 px tall, with '
                           'Charcoal at each side 1.13 times as wide as the capitals are tall; Substack asks for '
                           '1,344 by 256 px or larger, a 21:4 shape, so a test upload to our publication decides '
                           'whether this wider file stands'),
              ('Wordmark size', '24 px, and at most 29, since a taller one leaves a desktop bar less than 1.0x of clear '
                                'space. Substack draws it 24 px tall on a desktop, capitals 22 px, and caps it at 20 px on '
                                'a phone, capitals 18.3 px'),
              ('Email banner', '1,100 by 220 px PNG on Charcoal; L3 from its print master at 660 px, 1.0x clear space '
                               'above and below, so a 343 px phone column draws it at 206 px, over its 196 px minimum'),
              ('Grounds', 'Opaque, in the color the picture sits on'),
              ('Cover', 'None until a photograph is commissioned; its place is shown after this rule')],
    'builders': ['Export each picture at the size in the specifications and check it on a light and a dark ground before '
                 'you upload it. After the upload, look at the header on a phone.'],
    'correct_caption': 'The logo at true size and at the sizes Substack draws it, the wordmark’s file, and the email '
                       'banner at the head of an email on a desktop and a phone.',
    'correct_alt': 'Ampersand B on a Charcoal square at four sizes; the Oath & Action wordmark on a long Charcoal band; '
                   'and a Charcoal banner with L3 at the top of an email at 600 and 375 px.',
    'failure_caption': '<strong>Fails Rule 22.2.</strong> The wordmark drawn in Charcoal letters on a transparent ground, '
                       'set on a dark header: only the red ampersand still shows.',
    'failure_alt': 'A dark band where only a red ampersand is visible; the letters of Oath & Action are lost in the dark.',
}
R['22.3'] = {
    'title': 'Welcome a new reader with our wordmark and the reader promise, in the free and the imported emails.',
    'rule': ['Set L1, the wordmark, on a Charcoal image 1,360 by 630 px as the welcome page’s image, hide the name '
             'Substack would type, and show the reader promise as the description, word for word. Write the free welcome '
             'email for readers who subscribe and the imported one for readers we bring from a list. We take free '
             'subscriptions only, so the paid and the founding emails are not used.',
             'The imported email first says where the reader signed up and how to leave the list. Both name our four '
             'pillars in order, give one step with its date and place, and end on the tagline.'],
    'why': 'The welcome is the first promise a reader hears from us, so it quotes the promise exactly. A reader we imported '
           'never subscribed on Substack, and needs to know why we are writing and how to stop us.',
    'basis': 'Rules 02.23, 02.24 and 03.2; Substack’s help center, read again November 28, 2026; our measure of '
             'Substack’s welcome page, November 28, 2026',
    'specs': [('Welcome image', '1,360 by 630 px on Charcoal, twice the 680 by 315 px box Substack draws at a 1440 by 900 '
                                'window: L1 from the display master, 689 px wide, capitals 70 px'),
              ('As drawn', '38 px tall at 1440 and 20 px tall in a phone’s 358 px column'),
              ('Name', 'Hidden; the image draws it from the masters'),
              ('Description', 'The reader promise, exact'),
              ('Skip link', '25 characters or fewer'),
              ('Free email', 'To every reader who subscribes'),
              ('Imported email', 'To every reader we import, first saying where they signed up and how to leave'),
              ('Step', 'One, with its date and place; change it when its date passes'),
              ('Paid and founding emails', 'Not used')],
    'builders': ['Edit both welcome email templates before the first import, since Substack adds its new-reader survey to '
                 'a template no one has edited. Check the step’s date each month, and replace the finding when the Bureau '
                 'publishes a newer year.'],
    'correct_caption': 'The welcome page on a desktop and a phone, and the free and the imported welcome emails.',
    'correct_alt': 'A welcome page with our wordmark in Newsprint on a wide Charcoal band over the reader promise, at 1440 '
                   'and 390 px, and two welcome emails under the Charcoal banner.',
    'failure_caption': '<strong>Fails Rule 22.3.</strong> Substack’s typed name sits under the image, its ampersand set '
                       'in a font beside the one the image draws.',
    'failure_alt': 'Our wordmark on a Charcoal band, and under it the name Oath & Action typed in a plain font.',
}

# ---- Group 2, a post
R['22.4'] = {
    'title': 'Open a post in Substack’s own fields, with the kicker as its first line and no words in a picture.',
    'rule': ['Type the headline in the title field and the deck, the line under the headline, in the subtitle. Only our '
             'masters draw B, so a hinge headline takes the word “and” in a typed title. Make the kicker the first line of '
             'the body, in bold.',
             'Leave every word as live text. A screen reader meets a picture of a headline only through its alt text, the '
             'words it reads in a picture’s place (Rule 16.7), and a phone shrinks the picture to half its size.'],
    'why': 'Substack sets the title, subtitle and byline itself and offers no field above the title. A screen reader, a '
           'search engine and a phone’s text-size setting all read live text, so every word above the first picture '
           'stays typed.',
    'basis': 'Rules 01.21, 03.1 and 04.3; WCAG 2.2 success criterion 1.4.5; our measure of live Classic '
             'publications, November 28, 2026',
    'specs': [('Title', 'The headline, typed, which Substack sets at 32 px on 36 px lines; “and” in place of B'),
              ('Subtitle', 'The deck, one sentence, at 18 px on 24 px lines'),
              ('Kicker', 'The body’s first line, bold, as “Explainer · Taking part”'),
              ('Pictures', 'No words but our logotypes and a chart’s own')],
    'builders': ['Read the post on a phone before it goes out, and check that every word above the first picture is '
                 'live text.'],
    'correct_caption': 'A post’s first screen on a desktop and a phone: the title, the subtitle, Substack’s byline, the '
                       'kicker and the lead.',
    'correct_alt': 'The first screen of a Substack post at 1440 and 390 px, under the Charcoal header: a title, a '
                   'subtitle, a byline drawn as an outlined box, a bold kicker line and the first paragraph.',
    'failure_caption': '<strong>Fails Rule 22.4.</strong> A title card carries the headline and kicker as a picture, so '
                       'on a phone its kicker draws at about 7 px and a screen reader hears only its alt.',
    'failure_alt': 'A phone column with a picture of a headline whose small kicker is too small to read.',
}
R['22.5'] = {
    'title': 'Divide a post with Substack’s headings and divider, and end it on one step and the tagline.',
    'rule': ['Start each section with Substack’s Heading 2 and set a chart’s title in Heading 3. Divide sections with '
             'Substack’s own divider, which also marks the turn to the step, since a hinge divider would need a '
             'picture. End on one step with its date and place and one button, then the tagline as the last line.',
             'The button takes the Charcoal accent, so a post spends no working red.'],
    'why': 'Headings let a reader and a screen reader jump through a post. One step with its date is a step a reader can '
           'take before the date passes.',
    'basis': 'Rules 02.24, 04.4 and 05.3; WCAG 2.2 success criteria 1.3.1 and 2.4.6; our measure of live Classic '
             'publications, November 28, 2026',
    'specs': [('Section head', 'Heading 2, typed; Substack sets it at 30.9 px on a desktop and 27.6 px on a phone'),
              ('Chart title', 'Heading 3'),
              ('Divider', 'Substack’s own'),
              ('Step', 'One, with its date and place, in bold'),
              ('Button', 'One, in the Charcoal accent, its words the action and the place'),
              ('Last line', '“A country that answers to its people.”')],
    'builders': ['Count the buttons at the end of a post, and check that the step’s date has not passed before the post '
                 'goes out.',
                 # Apply 1, FE13-04 (DR-379; fact F9 confirmed December 10, 2026): the same line stands in Rule 23.12
                 'Find a dated step in the Federal Register’s list of documents open for comment, and check its closing '
                 'date on the day the piece goes out.'],
    'correct_caption': 'A post’s end on a phone: the section head, the divider, the step with its date, one button and '
                       'the tagline.',
    'correct_alt': 'The end of a Substack post at 390 px: a section head and two paragraphs, a thin divider, a bold step '
                   'with its date, a Charcoal button and the line A country that answers to its people.',
    'failure_caption': '<strong>Fails Rule 22.5.</strong> A bold paragraph stands in for a section head, and four buttons '
                       'end the post with no date on any of them.',
    'failure_alt': 'A bold line where a heading belongs, and four buttons stacked at the end of a post.',
    'fail_head': _POST_HEAD,
    'fail_buttons': ['Subscribe', 'Share', 'Donate', 'Read more'],
}
R['22.6'] = {
    'title': 'Put a chart in a post as a still no taller than wide, drawn at a phone’s width, with its source in the '
             'image and the caption.',
    'rule': ['Draw the chart at 327 px, its phone form, and export it 1,456 px wide, so its smallest words read 13 px or '
             'more in every column Substack draws: 28.9 px in a desktop’s 728 px column, 14.2 px in a 390 px phone’s and '
             '13.04 px in a 360 px phone’s. Keep the picture no taller than wide, with the chart kit’s source line and '
             'credit inside it.',
             'Type the evidence line, the title as Heading 3, the measure line and the reading guide above the picture. '
             'Put the source line in the caption, word for word, with a link to the chart’s table on our site, and the '
             'chart’s note on what the count leaves out in the paragraph after it.'],
    'why': 'Substack shows one picture at every width, so words drawn for the desktop column land at half their size on '
           'a phone. It crops a full-width picture taller than square, which would cut the source line away.',
    'basis': 'Rules 13.1, 13.6 and 14.13; WCAG 2.2 success criterion 1.1.1; our measure of Substack’s column, November 25 '
             'and 28, 2026',
    'specs': [('Drawing', 'The chart kit’s own, at 327 px, with its source line and credit under it'),
              ('Export', '1,456 px wide and no taller than wide; this chart’s still is 1,456 by 1,309 px'),
              ('Smallest word', '57.9 px in the file; 28.9 px at 728 px, 14.2 px at 358 and 13.04 px at 328'),
              ('Above it, typed', 'The evidence label and grade, the title as Heading 3, the measure line, the reading '
                                  'guide'),
              ('Caption', 'The source line, word for word, and a link to the table'),
              ('After it', 'The chart’s note on what the count leaves out, word for word'),
              ('Alt text', 'The chart’s own alt, with the values it names'),
              ('Never', 'Large or full width, cropped in Substack’s editor, or set as the post’s share image')],
    'builders': ['Before you export, check the drawing’s height with its source line against its width.',
                 'For another chart, follow the application kit’s README, <code>work/build/app-kit/README.md</code>, section “A chart still for a post”, which names '
                 'the content file’s keys, the command and both checks.'],
    'correct_caption': 'The chart block on a desktop and a phone: the evidence line, the title, the measure line, the '
                       'reading guide, the still, its caption and the note on what the count leaves out.',
    'correct_alt': 'A Substack chart block at 1440 and 390 px: a bold Finding line, the chart’s title as a heading, the '
                   'measure line and the reading guide, a still of two small lines for civic organizations from 1998 to '
                   '2023 with its source line inside, the caption and a note.',
    'failure_caption': '<strong>Fails Rule 22.6.</strong> The chart drawn for the 728 px column shows at 358 px on a '
                       'phone, and its words shrink to 6.4 px.',
    'failure_alt': 'A small chart in a phone column, its labels too small to read.',
}
R['22.7'] = {
    'title': 'Keep the share image’s words inside the centered square that each crop in Substack’s lists keeps.',
    'rule': ['Set the kicker and the post’s title, or a shorter form of it that names the same subject, inside the centered 630 by 630 px square of the 1,200 by 630 px share '
             'image, with the wordmark and the 96 px sign-off on a Charcoal foot band. Leave the focal point at the '
             'center. Substack cuts the picture to a square, a 16:9 and a 3:2 for its own lists, and each keeps that '
             'square whole.',
             'Set this card as every post’s share image. A chart never takes its place, since no crop would keep the '
             'chart with its source line.'],
    'why': 'Substack shows a post’s picture cut to the shape each list needs, and a crop that slices a headline leaves a '
           'reader with half a sentence.',
    'basis': 'Rules 01.21, 04.3, 05.3 and 08.2; Substack’s help center, read again November 28, 2026',
    'specs': [('Size', '1,200 by 630 px'),
              ('Safe square', 'The centered 630 by 630 px; every word and mark 24 px inside it'),
              ('Kicker', '40 px'),
              ('Headline', 'The post’s title, or a shorter form that names the same subject, in the section style at 80 px, three lines at most; a hinge headline breaks '
                           'at B, each phrase whole, B with its keyline on Newsprint'),
              ('Foot band', 'Charcoal, 186 px, with the wordmark at the left and the 96 px sign-off 24 px inside the '
                            'square’s right side'),
              ('Figures', 'None, since the card has no room for a source line'),
              ('Crops', 'Square 630 by 630; landscape 16:9; thumbnail 3:2; portrait 9:16 for the Share Center only, '
                        'which cuts the words at both sides')],
    'builders': ['Leave Substack’s crop at the center, and look at the square crop before you publish.'],
    'correct_caption': 'The share image with its four crops drawn over it, and the square and landscape crops at the '
                       'sizes Substack’s lists show them.',
    'correct_alt': 'A Newsprint card with a kicker and a three-line headline, over a Charcoal band '
                   'holding the wordmark and the lockmark, with dashed boxes for the crops and a solid box for the square '
                   'they all keep.',
    'failure_caption': '<strong>Fails Rule 22.7.</strong> The website’s card, its headline running the full width, cut '
                       'by the square crop: both ends of every line are gone.',
    'failure_alt': 'A card whose headline is sliced at both edges by a square crop box.',
}

# ---- Group 3, the working email
R['22.8'] = {
    'title': 'Build the email from layout tables in the system fonts, 600 px wide and fluid to 375.',
    'rule': ['Lay the email out in tables marked as presentation, in the order a reader reads it, with every style '
             'inline, in Helvetica, Arial or a sans-serif the reader’s system holds. Let the body run to 600 px and narrow with the screen, so a phone '
             'draws it at true size, and keep its HTML under 40,000 bytes. Give it a title that repeats the subject line '
             'word for word.'],
    'why': 'Mail apps strip styles and fonts they do not trust and shrink a fixed 600 px layout to fit a phone, where 13 '
           'px words land at about 8 px. Gmail cuts a message whose HTML passes about 102 KB, by Substack’s account.',
    'basis': 'Rule 06.9; WCAG 2.2 success criteria 1.3.1, 1.3.2, 1.4.4, 1.4.10, 2.4.2 and 3.1.1 through WCAG2ICT, the '
             'W3C’s guidance for documents outside the web',
    'specs': [('Width', '100 percent, at most 600 px; content 552 px at 600 and 343 px at 375'),
              ('Tables', '<code>role="presentation"</code>, no header cells'),
              ('Fonts', 'Helvetica, Arial, sans-serif; Georgia italic for a quotation'),
              ('Sizes', 'Headline 26 px, body 17 px, caption 14 px, label 13 px'),
              ('Bytes', 'Under 40,000; Gmail cuts at about 102,000'),
              ('Title', 'The subject line, word for word'),
              ('Language', '<code>lang="en"</code> on the document and on the outer wrapper')],
    'builders': ['Send the HTML to yourself and open it on a phone before the issue goes out.'],
    'correct_caption': 'The working email at 600 px and at 375 px, full length.',
    'correct_alt': 'The working email at 600 and 375 px: a Charcoal masthead, a story on newspaper publishers’ staff with a '
                   'chart, a story on the FDA’s proposed rule ending in a red Comment button, and a footer on Newsprint '
                   'under a hairline.',
    'failure_caption': '<strong>Fails Rule 22.8.</strong> A fixed 600 px table shrunk to a 375 px phone: its words draw '
                       'at 8 px.',
    'failure_alt': 'An email shrunk on a phone screen, its words too small to read.',
}
R['22.9'] = {
    'title': 'Keep every word with images off, and give each mark its own ground for a dark mail app.',
    'rule': ['Give every picture its alt text, its width and height, and an inline style for the alt text, and print '
             'every word a reader needs as live text. Draw each mark on an opaque ground in the color it sits on, and '
             'add a dark treatment the mail app can apply: Charcoal grounds, Newsprint words, the ask still red.'],
    'why': 'Many mail apps block images until a reader allows them, and some repaint an email’s colors for a dark mode '
           'without asking. A mark drawn in Charcoal on a transparent ground vanishes when the ground turns dark.',
    'basis': 'Rules 03.6 and 19.2; WCAG 2.2 success criteria 1.1.1, 1.4.1, 1.4.3 and 1.4.11',
    'specs': [('Masthead', 'L3 as a PNG on Charcoal, alt “Oath & Action”'),
              ('Chart', 'Its finding as alt; its title, measure line and source line as live text'),
              ('Decoration', 'Empty alt'),
              ('Dark treatment', 'Newsprint grounds to Charcoal and words to Newsprint; the masthead, the fact panel and '
                                 'the footer keep Charcoal with a 1 px Stone line, the footer’s on its top edge'),
              ('Twins', 'The lockmark, the divider’s B and the chart each have a Charcoal twin with the same alt'),
              ('Links', 'Underlined in both treatments, since the dark one gives a link the color of the words around it; '
                        'the ask is a button'),
              ('Ask', 'White on Pillar Red, 4.17 to 1 at 19 px bold, in both')],
    'builders': ['Turn images off and dark mode on in your mail app, and read the email both ways.'],
    'correct_caption': 'The email at 600 px with images off, and at 375 px in the dark treatment.',
    'correct_alt': 'The email with each picture replaced by its alt text, every word still in place; and the email on '
                   'Charcoal with Newsprint words and the red Comment button.',
    'failure_caption': '<strong>Fails Rule 22.9.</strong> The masthead drawn in Charcoal on a transparent ground, after a '
                       'mail app turns the ground dark: the name is gone.',
    'failure_alt': 'A dark masthead band with only a red ampersand and a red dot visible.',
}
R['22.10'] = {
    'title': 'End on the step and the tagline, then the footer the law asks for, with every slot labeled.',
    'rule': ['End the last story on one step with its date and place and one red ask. Sign off with the lockmark and the '
             'tagline. Then tell the reader why they get the email, and give the sender’s postal address, a link to '
             'unsubscribe and a link to choose which emails they get. Mark every merge field and the address as a slot with the '
             'Illustrative label until a sender fills it.'],
    'why': 'Federal law asks a commercial email to carry “a valid physical postal address of the sender”, and a reader '
           'needs a way out that names what it does.',
    'basis': 'Rules 02.24 and 08.2; 15 U.S.C. 7704(a)(5)(A)(iii); 16 CFR 316.2(p); WCAG 2.2 success criteria 2.4.4 and '
             '2.5.8',
    'specs': [('Ask', 'Pillar Red, White words at 19 px bold, 12 by 16 px of padding, 48 px tall, a 1 px Charcoal keyline '
                      'on Newsprint'),
              ('Footer', 'Newsprint, under a 1 px Stone hairline, 32 px above and below'),
              ('Lockmark and tagline', 'The lockmark at 24 px, 12 px of space and the tagline'),
              ('Postal address', '“the sender’s current street address, a Post Office box the sender has accurately '
                                 'registered with the United States Postal Service, or a private mailbox the sender has '
                                 'accurately registered with a commercial mail receiving agency that is established pursuant to '
                                 'United States Postal Service regulations” (16 CFR 316.2(p))'),
              ('Whether it is commercial', 'The guide does not rule on it; every email we send carries the address'),
              ('Links', 'One to a line, 44 px tall'),
              ('Slots', 'Sample words with the Illustrative label; the comment above each names it')],
    'builders': ['Fill every slot with your sending service’s merge tags, then search the file for the word Illustrative '
                 'before you send.'],
    'correct_caption': 'The email’s end on a phone: the step and its ask, the lockmark and tagline, and the footer with its slots.',
    'correct_alt': 'The end of the email at 375 px: the step and the red Comment button, then a footer on Newsprint with '
                   'the lockmark, the tagline, why the reader gets the email, a labeled postal address and three links.',
    'failure_caption': '<strong>Fails Rule 22.10.</strong> The footer shows a raw merge token, and no postal address.',
    'failure_alt': 'An email footer whose unsubscribe line ends in a raw merge token in braces, with no postal address.',
    'fail_token': '{{unsubscribe}}',
}
R['22.11'] = {
    'title': 'Send a plain-text part with every word in order, each link written out.',
    'rule': ['Send the email with a plain-text part that holds every word in the order the HTML gives it: each heading '
             'on its own line, each paragraph as one line, each link as its words and its address, and each chart as its '
             'title, its finding and its source line. Leave out logos, decoration and lines of symbols.'],
    'why': 'Some readers set their mail app to plain text, and some apps show it when the HTML fails. A screen reader '
           'reads a line of symbols one symbol at a time.',
    'basis': 'Our standard, set by our accessibility lead',
    'specs': [('Paragraphs', 'One line each, wrapped by the reader’s app'),
              ('Links', 'Words, a colon and the address'),
              ('Charts', 'Title, finding, source line and the table’s address'),
              ('Slots', 'As in the HTML, with “(Illustrative)” after each')],
    'builders': ['Build the plain-text part from the same word fields as the HTML, and read it once without the HTML.'],
    'correct_caption': 'The plain-text part, as a mail app shows it.',
    'correct_alt': 'The email’s words as plain text: headings on their own lines, paragraphs, links written out and the '
                   'chart given as its title, finding and source.',
    'failure_caption': '<strong>Fails Rule 22.11.</strong> A plain-text part wrapped by hand mid-sentence, with a line '
                       'of symbols and links that give no address.',
    'failure_alt': 'Plain text broken into short lines, with a row of equals signs and the words Read more.',
    'fail_lines': ['Newspaper publishers employed', 'fewer than a quarter as many', 'people in 2023 as in 1998',
                   '==========================', 'Read more'],
}

# AX-4 (chat 14b, the editor, turn 3): a failure picture's alt ends with every word it shows, in chat 14's form
FAIL_WORDS = {
    '22.4': _q(_POST_KICKER, _POST_TITLE),
    '22.7': 'Its words, cut at both sides: “What a special district does”.',
    '22.8': _q(' · '.join(PAGES['A29']['lead']['kicker']), _EMAIL_HEADLINE, PAGES['A29']['lead']['dek']),
}
for _rid, _w in FAIL_WORDS.items():
    R[_rid]['failure_alt'] = f"{R[_rid]['failure_alt']} {_w}"

EXTRA_COVER = {
    'label': 'The cover’s place',
    'caption': 'The Classic theme’s Cover layout draws a photograph as a band the window’s width and 320 px tall, and '
               'none on a phone. Until a photograph is commissioned, the publication runs without one, and this '
               'placeholder keeps its place in the guide.',
    'alt': 'A placeholder frame with corner crop marks, the word Placeholder, and the photograph it waits for.',
    'words': ['Placeholder', 'Substack cover, 1,920 by 640 px, 3 to 1',
              'A photograph of public work while it happens, such as a county board taking a vote',
              'Its subject inside the centered band 1,920 by 320 px, which every window from 960 to 1,920 px keeps whole; a '
              'phone shows no cover',
              'Caption still to write: who, what, where, when and the credit'],
}

EXTRA_FILES = {
    'label': 'The pictures and files',
    'caption': ('Each picture and file this chapter shows, as a file in our exports, with its size. The application '
                'kit’s README, <code>work/build/app-kit/README.md</code>, says how each kind of file is made.'),
    'head': ['Application', 'File', 'Size'],
    'alt': 'A table of the chapter’s export files: each application, its file name and its pixel size.',
    'apps': {'A22': 'Logo and avatar', 'A23': 'Wordmark', 'A25': 'Email banner', 'A26': 'Chart in a post',
             'A27': 'Share image', 'A28': 'Welcome image', 'A29': 'Working email'},
    # CD2-S1 (board 2, C1; DR-390): two files named for what they show, in place of their application's label
    'file_apps': {'20261202_Substack-Post-First-Screen-1440x900.png': 'A post’s first screen',
                  '20261202_Substack-Welcome-Page-1440x900.png': 'Welcome page'},
    'size_words': {'px': '{w} by {h} px', 'html': 'A working email', 'txt': 'Its plain-text part'},
}

# the line above each row of frames: what each frame shows, and its scale at a 1440 px window (CR-22, chapter 20's)
VIEW_WORDS = {'1080': '1,080 px, the file', 'substack-sizes': 'the sizes Substack draws it',
              '3180': '3,180 by 288 px, the file', 'header-1440': '1440 px, the header', 'header-390': '390 px, the header',
              '1100': '1,100 by 220 px, the file', 'email-600': 'at the head of an email, 600 px',
              'email-375': 'at the head of an email, 375 px',
              '1440-screen': '1440 px, first screen', '390-screen': '390 px, first screen',
              '1440-chart': '1440 px, the chart', '390-chart': '390 px, the chart', '390-end': '390 px, the end',
              '1200': '1,200 by 630 px, with its crops', 'crops': 'the crops at the sizes a list shows them',
              '1440': '1440 px, the welcome page', '390': '390 px, the welcome page',
              'free-600': 'free welcome email, 600 px', 'free-375': 'free welcome email, 375 px',
              'imported-600': 'imported welcome email, 600 px', 'imported-375': 'imported welcome email, 375 px',
              '600-light': '600 px, light', '375-light': '375 px, light', '600-dark': '600 px, dark',
              '375-dark': '375 px, dark', '600-images-off': '600 px, images off', '375-images-off': '375 px, images off',
              '375-light-screen': '375 px, first screen', '375-end': '375 px, the end', 'plain-text': 'the plain-text part',
              'scale': 'shown at {pct} percent on a 1440 px screen', 'true': 'true size on a 1440 px screen',
              # chat 14b (AL13b-4, DR-332): the lines under 48em and the working email's lines at every width; the design
              # director's drafts, for the editor to write (each page line names its page, since a plate may show two)
              'page_line': {'A26': 'Open the post’s first screen, 1440 px wide, at true size',
                            'A28': 'Open the welcome page, 1440 px wide, at true size'},
              'file_line': 'Open the {size} file at true size',
              # CD-S3 (chat 14b): the opener's two labels (the design director's drafts)
              'opener': {'A26': 'A post on Substack, 390 px, its first screen',
                         'A29': 'The working email, 375 px, its first screen'},
              'email_line': 'Open the working email, the HTML file a sending service takes',
              'plain_line': 'Open the working email’s plain-text part'}

# AL13b-7 (chat 14b, the editor's turn 5): where a plate holds more than one switch, each names its picture; the kit's
# app_plates.py writes "Show the safe areas: {name}" from the placement's data-oa-app-name
SWITCH_NAMES = {
    'A22 1080': 'the logo file', 'A22 substack-sizes': 'the logo at Substack’s sizes', 'A23 3180': 'the wordmark file',
    'A23 header-1440': 'the header at 1440 px', 'A23 header-390': 'the header at 390 px',
    'A25 1100': 'the banner file', 'A25 email-600': 'the banner in an email at 600 px',
    'A25 email-375': 'the banner in an email at 375 px',
    'A26 1440-screen': 'the post’s first screen at 1440 px', 'A26 390-screen': 'the post’s first screen at 390 px',
    'A26 1440-chart': 'the chart block at 1440 px', 'A26 390-chart': 'the chart block at 390 px',
    'A26 390-opener': 'the post at 390 px', 'A27 1200': 'the share image', 'A27 crops': 'the share image’s crops',
    'A28 1440': 'the welcome page at 1440 px', 'A28 390': 'the welcome page at 390 px',
    'A28 free-600': 'the free welcome email at 600 px', 'A28 imported-375': 'the imported welcome email at 375 px',
    'A29 600-light': 'the email at 600 px', 'A29 375-light': 'the email at 375 px',
    'A29 600-images-off': 'the email at 600 px with images off', 'A29 375-dark': 'the email at 375 px, dark',
    'A29 375-opener': 'the email at 375 px',
}

WCAG = {
    '22.4': ['1.3.1', '1.4.5', '2.4.6'],
    '22.5': ['1.3.1', '2.4.6'],
    '22.6': ['1.1.1'],    # chat 14b, the editor (AL13b-10): the rule states its alt and sizes, and no contrast
    '22.8': ['1.3.1', '1.3.2', '1.4.4', '1.4.10', '2.4.2', '3.1.1'],    # AL13b-10: the email's title
    '22.9': ['1.1.1', '1.4.1', '1.4.3', '1.4.11'],
    '22.10': ['2.4.4', '2.5.8'],
}
TOKENS = {
    '22.1': ['oa.color.surface.newsprint', 'oa.color.surface.charcoal', 'oa.color.action.primary.fill.onNewsprint'],
    '22.2': ['oa.component.appIcon.tile', 'oa.color.identity.signature.onCharcoal', 'oa.color.text.primary.onCharcoal'],
    '22.3': ['oa.color.surface.charcoal', 'oa.color.text.primary.onCharcoal', 'oa.color.identity.signature.onCharcoal'],
    '22.4': [],     # CE10 (chat 14b): Substack sets the kicker in its own bold body type; no token of ours draws it
    '22.5': ['oa.color.action.primary.fill.onNewsprint'],
    '22.6': ['oa.type.caption', 'oa.color.text.secondary.onNewsprint'],
    '22.7': ['oa.type.section', 'oa.type.h3', 'oa.color.surface.charcoal', 'oa.color.identity.signature.onNewsprint'],
    '22.8': ['oa.font.family.emailSans', 'oa.font.family.emailQuote'],
    '22.9': ['oa.color.surface.charcoal', 'oa.color.text.primary.onCharcoal', 'oa.color.text.secondary.onCharcoal'],
    '22.10': ['oa.color.action.ask.fill.onNewsprint', 'oa.color.action.ask.label.onNewsprint',
              'oa.color.border.strong.onNewsprint', 'oa.color.identity.hingeDivider'],
    '22.11': ['oa.font.family.emailSans'],
}
RELATED = {
    '22.1': (['05', '18', '20'], ['05.1', '05.3', '18.5', '20.1']),
    '22.2': (['03', '04', '08'], ['03.1', '03.3', '03.4', '03.6', '04.7']),
    '22.3': (['02', '03'], ['02.23', '03.2']),
    '22.4': (['01', '03', '19'], ['01.21', '03.1', '19.4']),
    '22.5': (['02', '04', '12'], ['02.24', '04.4', '12.1']),
    '22.6': (['13', '14'], ['13.1', '13.6', '14.13', '14.141']),
    '22.7': (['04', '08', '20'], ['04.3', '08.2', '20.10']),
    '22.8': (['06', '07', '19'], ['06.3', '06.9', '07.6']),
    '22.9': (['03', '05', '19'], ['03.6', '05.2', '19.2']),
    '22.10': (['02', '08', '13'], ['01.22', '02.24', '08.2', '13.8']),
    '22.11': (['19'], ['19.4']),
}


# ================================================================================================ LAYOUT
def ty(name):
    return ctx.ty(name)


BASE = (
    f'.w{{{ty("body")};color:var(--oa-color-text-primary);max-width:100%}}:where(.w) :where(p){{margin:0}}.w *{{box-sizing:border-box}}'
    f'.lab{{{ty("label")};margin:0 0 12px}}.sec{{color:var(--oa-color-text-secondary)}}'
    f'.sm{{{ty("bodySmall")}}}.cap{{{ty("caption")};color:var(--oa-color-text-secondary)}}'
    '.mt8{margin-top:8px}.mt16{margin-top:16px}.mt24{margin-top:24px}.mt32{margin-top:32px}'
    '.row{display:flex;flex-wrap:wrap;gap:16px 24px;align-items:flex-start}'
    '.dk{background:var(--oa-color-surface-charcoal);color:var(--oa-color-text-primary-on-charcoal)}'
    '.dk .sec,.dk .cap{color:var(--oa-color-text-secondary-on-charcoal)}'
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
    """An identity master the build inlines from its file, its paint set by token."""
    dr = f' data-red="{red}"' if red else ''
    return (f'<span class="mk"{dr}><img data-inline src="{path}" alt="{alt}" width="{w}" height="{h}" '
            f'style="{style}"></span>')


WM_DISPLAY = 'work/build/assets/identity/wordmark/20261229_Wordmark-Display-Master.svg'
S1 = 'work/build/assets/identity/lockups/20261229_S1-Stacked-Master.svg'
L3_PRINT = 'work/build/assets/identity/lockups/20261229_L3-Horizontal-Print-Master.svg'
# Charcoal letters on a dark ground: the fault Rule 22.2's and 22.9's plates draw (the letters take the ground's own ink)
INK_LOST = ('color:var(--oa-color-surface-charcoal);--amp:var(--oa-color-identity-signature-on-charcoal);'
            '--lever:var(--oa-color-identity-signature-on-charcoal);--link:var(--oa-color-surface-charcoal);'
            '--line:var(--oa-color-surface-charcoal)')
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
    """A plate whose frames or facts come from the kit's output, which does not exist yet."""


def kit_plate(aid):
    f = KIT_PLATES / f'{aid.lower()}.json'
    if not f.exists():
        raise Waiting(f'the kit has not drawn {aid} yet (work/build/app-kit/plates/{aid.lower()}.json)')
    return json.loads(f.read_text())


def app(aid, views=None, switch=None):
    """The kit's placeholder (contract C4), placed only once the kit has drawn the application. switch "on" opens the
    plate with its overlay showing (DD12b-Q3), for a rule the overlay teaches"""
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
STAGE_1440 = 722     # the guide's flowing plate at a 1440 px window (chapter 20's CR-22 measure)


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


# chat 14b (AL13b-4, D4-720, D4-846): DR-332's phone treatment, as chapter 23 takes it (AL-71, D4-817, DD-4f). Under 48em a
# page or its first screen at 1440 px gives way to a line that opens the kit's PNG of that page, once the kit exports one
# (until then it stays a frame); a frame of a landscape file over 1,000 px wide keeps its frame and gains a line that
# opens the file; a frame of a part with no file of its own stays a frame (D4-557: the header at 1440, the post's chart at
# 1440). The working email's HTML and plain-text files have their lines at every width under each plate that draws the
# email at 600 px, which a phone shows at about half size. The links are relative: the exports go up beside the published
# page, as chapters 20 and 23's lines open them.
EXPORT_HREF = 'exports/{file}'
PAGE_KEYS = {('A26', '1440-screen'), ('A28', '1440')}
_MAN = []
_MAN_FILE = []


def _manifest():
    if not _MAN and not _MAN_FILE:
        man = sorted(EXPORTS.glob('*_Phase-4-Exports-Manifest.json'))
        _MAN_FILE.extend(man[-1:])
        _MAN.extend(json.loads(man[-1].read_text())['files'] if man else [])
    return _MAN


def export_of(aid, key, fmt='png'):
    """The export a view stands for, from the kit's manifest: its own file, never an overlay twin."""
    for f in _manifest():
        if (f.get('spec') == aid and f.get('view') == key and f.get('format') == fmt and not f.get('overlay')
                and (EXPORTS / f['file']).exists()):
            return f
    return None


def views_of(aid):
    f = KIT_PLATES / f'{aid.lower()}.json'
    return {v['key']: v for v in json.loads(f.read_text()).get('views', [])} if f.exists() else {}


def _line(cls, f, words):
    return f'<p class="{cls}"><a href="{EXPORT_HREF.format(file=f["file"])}">{_esc(words)}</a></p>'


def page_line(aid, key):
    """Under 48em, the line a page's row gives way to, in words that name the page (a plate may show two applications)."""
    f = export_of(aid, key) if (aid, key) in PAGE_KEYS else None
    return _line('wl', f, VIEW_WORDS['page_line'][aid]) if f else ''


def file_line(aid, key):
    """Under 48em, the line under a frame of a landscape file over 1,000 px wide, opening the file at true size."""
    v = views_of(aid).get(key)
    if (aid, key) in PAGE_KEYS or not v or v['w'] <= 1000 or v['w'] <= v.get('h', 0):
        return ''
    f = export_of(aid, key)
    return _line('fl', f, VIEW_WORDS['file_line'].format(size=f['size'])) if f else ''


def email_lines():
    """The working email's HTML and its plain-text part, opened at every width (AL13b-4)."""
    m = _manifest()
    one = lambda fmt: next((f for f in m if f.get('spec') == 'A29' and f.get('format') == fmt
                            and (EXPORTS / f['file']).exists()), None)
    html, txt = one('html'), one('txt')
    if not html or not txt:
        raise Waiting('the kit has not exported the working email’s HTML and plain-text files yet')
    return _line('pl', html, VIEW_WORDS['email_line']) + _line('pl', txt, VIEW_WORDS['plain_line'])


# Under 48em a plate with a page's line is a flex column: every other row first, 32 px apart (24 px under each and the
# 8 px gap), then the lines, 8 px apart, each a link 24 px tall or more in the small body style (D4-560, AL-71). One class
# a selector step, since the chapters' sx- prefix reaches no chained class (D4-560)
NARROW = ('.fl{display:none}.wl{display:none}'
          '.pl{margin:8px 0 0;font:var(--oa-type-body-small)}'
          '.pl a{display:inline-flex;align-items:center;min-height:var(--oa-size-target-minimum)}'
          '@media (max-width:47.99em){.fl{display:block;margin:8px 0 0;font:var(--oa-type-body-small)}'
          '.fl a{display:inline-flex;align-items:center;min-height:var(--oa-size-target-minimum)}'
          '.w:has(>.wln){display:flex;flex-direction:column;row-gap:8px}'
          '.w:has(>.wln)>.rw2{margin-top:0;margin-bottom:24px}.w:has(>.wln)>.wln{margin-bottom:0}.w>.wln{order:1}'
          '.w>.wln>:not(.wl){display:none}.w>.wln>.wl{display:block;margin:0;font:var(--oa-type-body-small)}'
          '.wl a{display:inline-flex;align-items:center;min-height:var(--oa-size-target-minimum)}}')
# chat 14b: the lines' style in a block of its own after the legend's, so the rows' and the legend's blocks stay
# the ones C1's step 3a draws once, in the order its cascade check keeps; pruning empties it where a plate has no line
NARROW_STYLE = f'<style>{NARROW}</style>'


def rows(aid, layout, switch_on=()):
    """One placeholder a row, each under a line naming its views and its scale. A view that shows a size a reader meets
    (sizes, crops, phones, the email at 600 and 375 px) takes a row of its own or a row of views its own width, so the row's
    one scale (contract C4) leaves it at true size (DD-3). A row whose first view is in switch_on opens with its overlay on.
    Under 48em a page's row gives way to its line, and a wide file's frame keeps a line under it (DR-332, AL-71)."""
    out = ''
    for r in layout:
        each = [page_line(aid, k) for k in r]
        wl = ''.join(each) if all(each) else ''
        note_report(aid, r, row_scale(aid, r))
        out += (f'<div class="{"rw2 wln" if wl else "rw2"}"><p class="lab sec">{" · ".join(VIEW_WORDS[v] for v in r)}'
                f'{scale_words(aid, r)}</p>{app(aid, " ".join(r), "on" if r[0] in switch_on else None)}{legend(aid, r)}'
                f'{wl}{"".join(file_line(aid, k) for k in r)}</div>')
    return out


def plate_inputs(apps, body):
    return [KIT_PLATES / f'{a.lower()}.json' for a in apps] + (_MAN_FILE if 'href="exports/' in body else [])


def kit_correct(sid, rid, parts, notes, switch_on=(), tail=''):
    """A correct plate: the kit's frames, row by row, for one or more applications, and any lines that follow them."""
    r = R[rid]
    body = ''.join(rows(aid, layout, switch_on) for aid, layout in parts) + tail
    html = css(ROWS_CSS) + LG_STYLE + LM_STYLE + NARROW_STYLE + '<div class="w">' + body + '</div>'
    return spec(sid, html, rid, r['correct_alt'], kit_inputs=plate_inputs([a for a, _ in parts], body), notes=notes)


# ------------------------------------------------------------------------------------------------ the plates
# CD-S3 (chat 14b): the opener shows the chapter's two forms as a phone meets them, the post at 390 px beside the email at
# 375 px, at one scale for both (each item grows by its true width, as the kit's row does); each a view the kit crops at a
# paragraph's end once it draws one (`390-opener`, `375-opener`), its first screen until then. Under 48em they stack
OPENER = [('A26', ('390-opener', '390-screen')), ('A29', ('375-opener', '375-light-screen'))]
OP = ('.op{display:flex;flex-wrap:wrap;gap:32px 16px;align-items:flex-start}.op>.rw2{min-width:min(100%,16rem)}'
      '.op>.rw2+.rw2{margin-top:0}')


def s_opener():
    pair = [(a, next((k for k in keys if k in views_of(a)), keys[-1])) for a, keys in OPENER]
    ws = [views_of(a)[k]['w'] for a, k in pair]
    sc = min(1.0, (STAGE_1440 - 16 * (len(pair) - 1) - 2 * len(pair)) / sum(ws))
    sw = VIEW_WORDS['true'] if sc >= 0.995 else VIEW_WORDS['scale'].format(pct=int(5 * round(sc * 100 / 5)))
    for a, k in pair:
        note_report(a, [k], sc)
    body = '<div class="op">' + ''.join(
        f'<div class="rw2" style="flex:{w} 1 0"><p class="lab sec">{VIEW_WORDS["opener"][a]}, {sw}</p>{app(a, k)}'
        f'{legend(a, [k])}</div>' for (a, k), w in zip(pair, ws)) + '</div>'
    html = css(ROWS_CSS + OP) + LG_STYLE + LM_STYLE + f'<div class="w">{body}</div>'
    return spec('s-22-opener', html, None, W['opener_alt'], kit_inputs=plate_inputs(['A26', 'A29'], body),
                notes='Drawn by the application kit: the post at 390 px beside the working email at 375 px (CD-S3).')


def s22_1_correct():
    return kit_correct('s-22-1-correct', '22.1', [('A23', [['header-1440'], ['header-390']])],
                       'Drawn by the application kit (A23, the header views).')


BTNS = ('.bt{display:flex;flex-wrap:wrap;gap:16px;padding:24px;background:var(--oa-color-surface-newsprint);'
        'border:1px solid var(--oa-color-border-hairline-on-newsprint);max-width:36rem}'
        f'.bt span{{{ty("ui")};display:inline-block;padding:12px 20px;background:var(--oa-color-palette-pillar-red);'
        'color:var(--oa-color-surface-newsprint)}')


def s22_1_failure():
    r = R['22.1']
    # AX-9 (chat 14b): the drawing inert as well as hidden, as every kit frame is (D4-136), so no tool reads its labels
    html = css(BTNS) + '<div class="w" inert><div class="bt">' + ''.join(
        f'<span data-red="working">{b}</span>' for b in r['fail_buttons']) + '</div></div>'
    # AL13b-1 (D4-211, D4-299): a drawing of a fault is a picture, heard once by its alt, which names every word it shows
    return spec('s-22-1-failure', html, '22.1', r['failure_alt'], readable=False, exempt=['red', 'contrast'],
                notes='A drawing of a fault, set as a picture: Substack’s accent in Pillar Red; each label at 2.96 to 1 and '
                      'three reds in a view are the fault it teaches, so the red and contrast checks are exempt, and its alt '
                      'carries the three labels.')


def s22_2_correct():
    return kit_correct('s-22-2-correct', '22.2',
                       [('A22', [['1080'], ['substack-sizes']]), ('A23', [['3180']]),
                        ('A25', [['1100'], ['email-600'], ['email-375']])],
                       'Drawn by the application kit (A22, A23 and A25).')


LOST = ('.lost{display:flex;align-items:center;padding:32px 40px;max-width:36rem;'
        'background:var(--oa-color-surface-charcoal)}.lost .mk img{width:100%;height:auto}.lost .mk{width:20rem}')


def s22_2_failure():
    r = R['22.2']
    html = css(LOST) + f'<div class="w"><div class="lost">{master(WM_DISPLAY, 320, 35.33, INK_LOST)}</div></div>'
    return spec('s-22-2-failure', html, '22.2', r['failure_alt'], surface='charcoal',
                notes='A drawing of a fault: the wordmark’s letters in Charcoal on a Charcoal ground; the ampersand '
                      'alone keeps its red.')


PH = ('.ph{position:relative;max-width:100%;aspect-ratio:1920/640;padding:24px;'
      'border:1px solid var(--oa-color-border-strong-on-newsprint);background:var(--oa-color-surface-newsprint);'
      'color:var(--oa-color-text-primary-on-newsprint)}'
      '.ph i{position:absolute;width:12px;height:12px;border-color:var(--oa-color-border-strong-on-newsprint);'
      'border-style:solid;border-width:0}'
      '.ph .a{top:-7px;left:-7px;border-top-width:1px;border-left-width:1px}'
      '.ph .b{top:-7px;right:-7px;border-top-width:1px;border-right-width:1px}'
      '.ph .c{bottom:-7px;left:-7px;border-bottom-width:1px;border-left-width:1px}'
      '.ph .d{bottom:-7px;right:-7px;border-bottom-width:1px;border-right-width:1px}'
      f'.ph .t{{{ty("label")}}}.ph p+p{{margin-top:8px}}')


def s22_cover():
    x = EXTRA_COVER
    ws = x['words']
    html = (css(PH) + '<div class="w"><div class="ph"><i class="a"></i><i class="b"></i><i class="c"></i><i class="d"></i>'
            f'<p class="t">{ws[0]}</p>' + ''.join(f'<p class="sm">{t}</p>' for t in ws[1:]) + '</div></div>')
    return spec('s-22-cover', html, None, x['alt'],
                notes='Chapter 16’s placeholder (Rule 16.8) in the shape of the photograph the Cover takes, 1,920 by 640 px '
                      '(DD-3, from R-1: a band the window’s width and 320 px tall, served up to 1,920 px wide), drawn from '
                      'the tokens; it holds 3 to 1 wherever its words fit and grows taller where they do not.')


def s22_3_correct():
    return kit_correct('s-22-3-correct', '22.3', [('A28', [['1440'], ['390'], ['free-600'], ['imported-375']])],
                       'Drawn by the application kit (A28: the welcome page and the two welcome emails).')


WEL = ('.wl{display:grid;justify-items:center;gap:16px;padding:32px;max-width:24rem;'
       'background:var(--oa-color-surface-newsprint);border:1px solid var(--oa-color-border-hairline-on-newsprint)}'
       '.wl .sq{display:flex;align-items:center;justify-content:center;width:20rem;max-width:100%;aspect-ratio:1360/630;'
       'background:var(--oa-color-surface-charcoal)}.wl .sq .mk{width:50.642%}.wl .sq img{width:100%;height:auto}'
       '.wl .sq1{width:12rem;aspect-ratio:1}.wl .sq1 .mk{width:60%}'
       f'.wl .nm{{{ty("h4")};font-family:var(--oa-font-family-reading)}}')


def wide_welcome():
    """True once the kit has drawn DD-3's 1,360 by 630 px welcome image (its export in the manifest)."""
    man = sorted(EXPORTS.glob('*_Phase-4-Exports-Manifest.json'))
    return bool(man) and any('Substack-Welcome-Image-1360x630' in f.get('file', '')
                             for f in json.loads(man[-1].read_text()).get('files', []))


def s22_3_failure():
    r = R['22.3']
    # DD-3: the welcome image is 1,360 by 630 px with L1 at 52 percent of its width (707 of 1,360). Apply 3b (DR-509): the
    # kit draws L1 there from the display master, 688.73 px wide and centered, so this plate does too (50.642 percent of
    # the width), and the rule's two plates show one design;
    # until the kit draws the wide image, the fault follows the kit's square with S1
    if wide_welcome():
        img = f'<div class="sq">{master(WM_DISPLAY, 162.05, 17.89, INK_CHAR)}</div>'
    else:
        img = f'<div class="sq sq1">{master(S1, 115.2, 49.56, INK_CHAR)}</div>'
    html = (css(WEL) + f'<div class="w"><div class="wl">{img}'
            '<p class="nm">Oath &amp; Action</p>'
            f'<p class="sm">{PAGES["A28"]["description"]}</p></div></div>')
    return spec('s-22-3-failure', html, '22.3', r['failure_alt'], kit_inputs=sorted(EXPORTS.glob('*_Phase-4-Exports-Manifest.json'))[-1:],
                notes=('A drawing of a fault: the name typed in the reading face under the welcome image, its ampersand '
                       'the font’s, beside the one the image draws (DD-3: L1 on a 1,360 by 630 Charcoal image).'
                       if wide_welcome() else
                       'A drawing of a fault: the name typed in the reading face under S1, its ampersand the font’s; it '
                       'follows the kit’s square welcome image until the kit draws DD-3’s 1,360 by 630 image.'))


def s22_4_correct():
    return kit_correct('s-22-4-correct', '22.4', [('A26', [['1440-screen'], ['390-screen']])],
                       'Drawn by the application kit (A26, the first screens).')


CARDS = ('.tc{container-type:inline-size;width:min(100%,22.375rem);border:1px solid var(--oa-color-border-hairline-on-newsprint)}'
         '.tc .in{aspect-ratio:728/400;background:var(--oa-color-surface-charcoal);color:var(--oa-color-text-primary-on-charcoal);'
         'padding:6.6cqi}'
         '.tc .k{font-family:var(--oa-type-h3-font-family);font-weight:var(--oa-type-h3-font-weight);font-size:2.15cqi;'
         'color:var(--oa-color-text-secondary-on-charcoal)}'
         '.tc .h{margin-top:3.3cqi;font-family:var(--oa-type-section-font-family);font-weight:var(--oa-type-section-font-weight);'
         'font-size:5.4cqi;line-height:var(--oa-type-section-line-height);letter-spacing:var(--oa-type-section-letter-spacing)}')


def s22_4_failure():
    r = R['22.4']
    p = PAGES['A26']
    html = (css(CARDS) + f'<div class="w"><div class="tc"><div class="in"><p class="k">{p["kicker"]}</p>'
            f'<p class="h">{p["title"]}</p></div></div></div>')
    return spec('s-22-4-failure', html, '22.4', r['failure_alt'], exempt=['scale', 'size'], readable=False,
                notes='A drawing of a fault: a 728 px title card drawn at a 358 px phone column’s scale (cqi), so its '
                      'kicker sits off the type scale at about 7 px.')


def s22_5_correct():
    return kit_correct('s-22-5-correct', '22.5', [('A26', [['390-end']])], 'Drawn by the application kit (A26, the end).')


END = ('.en{display:grid;gap:12px;max-width:22.375rem;padding:24px;background:var(--oa-color-surface-newsprint);'
       'border:1px solid var(--oa-color-border-hairline-on-newsprint)}'
       f'.en .bp{{{ty("body")};font-weight:700}}'
       f'.en span{{{ty("ui")};display:block;padding:12px 16px;text-align:center;'
       'background:var(--oa-color-action-primary-fill-on-newsprint);color:var(--oa-color-text-primary-on-charcoal)}')


def s22_5_failure():
    r = R['22.5']
    html = (css(END) + f'<div class="w"><div class="en"><p class="bp">{r["fail_head"]}</p>'
            f'<p class="sm">{PAGES["A26"]["body"][0]}</p>'
            + ''.join(f'<span>{b}</span>' for b in r['fail_buttons']) + '</div></div>')
    return spec('s-22-5-failure', html, '22.5', r['failure_alt'],
                notes='A drawing of a fault: a bold paragraph where a heading belongs, and four buttons with no date.')


def s22_6_correct():
    return kit_correct('s-22-6-correct', '22.6', [('A26', [['1440-chart'], ['390-chart']])],
                       'Drawn by the application kit (A26, the chart block); the still is the chart kit’s S28.')


TINY = ('.ti{container-type:inline-size;width:min(100%,22.375rem);padding:8px;background:var(--oa-color-surface-newsprint);'
        'border:1px solid var(--oa-color-border-hairline-on-newsprint)}'
        '.ti svg{display:block;width:100%;height:auto}'
        '.ti .l{font-family:var(--oa-font-family-reading);font-size:1.8cqi;color:var(--oa-color-text-secondary-on-newsprint)}')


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


def s22_6_failure():
    r = R['22.6']
    # CD-M8: S28 as the chart kit draws it for the post's 728 px column, with the kit's source block, set as one still in a
    # phone's 358 px column, so its 17 px words draw at 8.4 px and its source line at 6.4 px: the one fault
    d = kit_drawing('s28', 728)
    html = (css(KS + '.ks{width:min(100%,22.375rem);border:1px solid var(--oa-color-border-hairline-on-newsprint)}')
            + f'<style>{d["css"]}</style><div class="w"><div class="ks">{bare_svg(d["svg"])}{kit_block(d)}</div></div>')
    words = svg_words(d['svg']) + [plain(d['src']), plain(d['credit'])]
    return spec('s-22-6-failure', html, '22.6', kit_fail_alt(r['failure_alt'], words), exempt=['scale', 'size'],
                readable=False, kit_inputs=kit_inputs_of('s28'),
                notes='A drawing of a fault: the chart kit’s own drawing of S28 for the 728 px column (CD-M8), with its '
                      'source block, set in a phone’s 358 px column, so its words draw at 8.4 px and its source line at '
                      '6.4 px, off the type scale. The kit is called, never edited.')


def s22_7_correct():
    return kit_correct('s-22-7-correct', '22.7', [('A27', [['1200'], ['crops']])],
                       'Drawn by the application kit (A27); the plate opens with the crops overlay on, and a reader can '
                       'switch it off.', switch_on=('1200',))


CROP = ('.cr{position:relative;container-type:inline-size;max-width:600px;aspect-ratio:1200/630;'
        'background:var(--oa-color-surface-newsprint);border:1px solid var(--oa-color-border-hairline-on-newsprint);overflow:hidden}'
        '.cr .hl{position:absolute;left:6cqi;top:10.9cqi;width:88cqi;font-family:var(--oa-type-title-font-family);'
        'font-weight:var(--oa-type-title-font-weight);font-size:9.167cqi;line-height:var(--oa-type-title-line-height);'
        'letter-spacing:var(--oa-type-title-letter-spacing);white-space:nowrap}'
        '.cr .sq{position:absolute;left:23.75cqi;top:0;width:52.5cqi;height:100%;'
        'outline:2px dashed var(--oa-color-text-primary-on-newsprint);outline-offset:-2px}'
        '.cr .ft{position:absolute;left:0;right:0;bottom:0;height:15.5cqi;background:var(--oa-color-surface-charcoal)}')


def s22_7_failure():
    r = R['22.7']
    html = (css(CROP) + '<div class="w"><div class="cr"><p class="hl">What a special<br>district does</p>'
            '<div class="ft"></div><div class="sq"></div></div></div>')
    return spec('s-22-7-failure', html, '22.7', r['failure_alt'], exempt=['scale', 'size'], readable=False,
                notes='A drawing of a fault: chapter 20’s card drawn to its frame’s scale (cqi), with the square crop’s '
                      'box over it; the headline runs past both sides of the square.')


def s22_8_correct():
    return kit_correct('s-22-8-correct', '22.8', [('A29', [['600-light'], ['375-light']])],
                       'Drawn by the application kit (A29, the whole email at both widths).', tail=email_lines())


SHRUNK = ('.sh{container-type:inline-size;width:min(100%,15rem);border:1px solid var(--oa-color-border-hairline-on-newsprint);'
          'background:var(--oa-color-surface-newsprint)}'
          '.sh .mh{height:9cqi;background:var(--oa-color-surface-charcoal)}'
          '.sh .bd{padding:2.5cqi 4cqi}'
          '.sh .k{font-family:var(--oa-font-family-email-sans);font-weight:700;font-size:2.3cqi;text-transform:uppercase}'
          '.sh .h{font-family:var(--oa-font-family-email-sans);font-weight:700;font-size:4.6cqi;margin-top:1.2cqi}'
          '.sh .b{font-family:var(--oa-font-family-email-sans);font-size:3cqi;line-height:1.6;margin-top:1.2cqi}')


def s22_8_failure():
    r = R['22.8']
    e = PAGES['A29']['lead']
    html = (css(SHRUNK) + f'<div class="w"><div class="sh"><div class="mh"></div><div class="bd"><p class="k">{e["kicker"][0]}'
            f' · {e["kicker"][1]}</p><p class="h">{e["headline"]}</p><p class="b">{e["dek"]}</p></div></div></div>')
    return spec('s-22-8-failure', html, '22.8', r['failure_alt'], exempt=['scale', 'size'], readable=False,
                notes='A drawing of a fault: a fixed 600 px email drawn at a 375 px phone’s scale (cqi), its 17 px '
                      'body at about 10 px and its 13 px kicker at about 8 px, off the type scale.')


def s22_9_correct():
    return kit_correct('s-22-9-correct', '22.9', [('A29', [['600-images-off'], ['375-dark']])],
                       'Drawn by the application kit (A29, images off and the dark treatment).', tail=email_lines())


DARK = ('.dm{display:flex;align-items:center;height:88px;padding:0 24px;max-width:37.5rem;'
        'background:var(--oa-color-surface-charcoal)}')


def s22_9_failure():
    r = R['22.9']
    html = css(DARK) + f'<div class="w"><div class="dm">{master(L3_PRINT, 282, 48.97, INK_LOST)}</div></div>'
    return spec('s-22-9-failure', html, '22.9', r['failure_alt'], surface='charcoal',
                notes='A drawing of a fault: L3 drawn in Charcoal on a Charcoal band, as a repainted dark mode leaves '
                      'a transparent picture; the ampersand and the lever alone keep their red.')


def s22_10_correct():
    return kit_correct('s-22-10-correct', '22.10', [('A29', [['375-end']])],
                       'Drawn by the application kit (A29, from the step to the footer’s last line).')


# DD-3 6.2: the email's footer on Newsprint under a 1 px Stone hairline, as the kit's A29 draws it, so the fault is the token alone
FOOT = ('.ft{display:grid;gap:8px;max-width:23.4375rem;padding:32px 16px;background:var(--oa-color-surface-newsprint);'
        'border-top:1px solid var(--oa-color-palette-stone);color:var(--oa-color-text-primary-on-newsprint)}'
        f'.ft p{{{ty("caption")};color:var(--oa-color-text-secondary-on-newsprint)}}.ft u{{color:var(--oa-color-text-primary-on-newsprint)}}')


def s22_10_failure():
    r = R['22.10']
    f = PAGES['A29']['footer']
    html = (css(FOOT) + f'<div class="w"><div class="ft"><p class="sm">{f["tagline"]}</p><p>{f["sender"]}</p>'
            f'<p><u>{f["unsubscribe"]}</u> {r["fail_token"]}</p></div></div>')
    return spec('s-22-10-failure', html, '22.10', r['failure_alt'],
                notes='A drawing of a fault: a raw merge token and no postal address in the footer, on Newsprint under its '
                      'Stone hairline as the working email’s footer sits (DD-3).')


def s22_11_correct():
    return kit_correct('s-22-11-correct', '22.11', [('A29', [['plain-text']])],
                       'Drawn by the application kit (A29, the plain-text part).', tail=email_lines())


PLAIN = ('.pt{max-width:24rem;padding:16px 20px;background:var(--oa-color-surface-white);'
         'border:1px solid var(--oa-color-border-hairline-on-white);color:var(--oa-color-text-primary-on-white)}'
         f'.pt p{{{ty("bodySmall")};font-family:var(--oa-font-family-reading)}}')


def s22_11_failure():
    r = R['22.11']
    html = css(PLAIN) + '<div class="w"><div class="pt">' + ''.join(f'<p>{t}</p>' for t in r['fail_lines']) + '</div></div>'
    return spec('s-22-11-failure', html, '22.11', r['failure_alt'], surface='white',
                notes='A drawing of a fault: plain text broken by hand mid-sentence, a line of symbols and a link with no '
                      'address.')


FILES = (f'.tb{{border-collapse:collapse;width:100%;{ty("bodySmall")}}}'
         '.tb th,.tb td{text-align:left;vertical-align:top;padding:8px 12px 8px 0;'
         'border-bottom:1px solid var(--oa-color-border-hairline)}'
         f'.tb th{{{ty("label")}}}.tb td.n{{font-variant-numeric:tabular-nums;white-space:nowrap}}'
         # CD-S11 (chat 14b): a file name as typed: Inter's contextual alternates draw the x in 1080x1350 as a times sign
         '.tb td.fn{font-variant-ligatures:no-contextual}'
         '@container (max-width:30em){.tb thead{display:none}.tb tr{display:block;padding:8px 0;'
         'border-bottom:1px solid var(--oa-color-border-hairline)}.tb td{display:block;border:0;padding:2px 0}}')


def _size_words(f):
    sw = EXTRA_FILES['size_words']
    p = EXPORTS / f
    if f.endswith('.png'):
        from PIL import Image
        with Image.open(p) as im:
            w, h = im.size
        return sw['px'].format(w=f'{w:,}', h=f'{h:,}')
    if f.endswith('.html'):
        return sw['html']
    if f.endswith('.txt'):
        return sw['txt']
    return ''


def s22_files():
    man = sorted(EXPORTS.glob('*_Phase-4-Exports-Manifest.json'))
    if not man:
        raise Waiting('the extra needs the kit’s exports manifest')
    # CD-M4 (chat 14b): one row a file; A22's logo file is chapter 22's for Substack, and its other platforms' rows are
    # chapter 23's (s-23-files)
    files, seen = [], set()
    for f in sorted((f for f in json.loads(man[-1].read_text()).get('files', []) if f.get('spec') in EXTRA_FILES['apps']
                     and not f.get('overlay') and (f['spec'] != 'A22' or str(f.get('platform', '')).startswith('substack.'))),
                    key=lambda f: (f['spec'], f['file'])):
        if f['file'] not in seen:
            seen.add(f['file'])
            files.append(f)
    if not files:
        raise Waiting('the exports manifest lists no chapter 22 file yet')
    h = EXTRA_FILES['head']
    body = ''.join(f'<tr><td data-k="{h[0]}">{EXTRA_FILES["file_apps"].get(f["file"], EXTRA_FILES["apps"][f["spec"]])}</td><td class="fn" data-k="{h[1]}">{f["file"]}</td>'
                   f'<td class="n" data-k="{h[2]}">{_size_words(f["file"])}</td></tr>' for f in files)
    html = (css(FILES) + '<div class="w"><table class="tb"><thead><tr>' + ''.join(f'<th scope="col">{x}</th>' for x in h)
            + f'</tr></thead><tbody>{body}</tbody></table></div>')
    read = [man[-1]] + [EXPORTS / f['file'] for f in files if f['file'].endswith('.png') and (EXPORTS / f['file']).exists()]
    return spec('s-22-files', html, None, EXTRA_FILES['alt'], kit_inputs=read,
                notes='Read from the kit’s exports manifest; each size read from its file.')


PLATES = [s_opener, s22_1_correct, s22_1_failure, s22_2_correct, s22_2_failure, s22_cover, s22_3_correct, s22_3_failure,
          s22_4_correct, s22_4_failure, s22_5_correct, s22_5_failure, s22_6_correct, s22_6_failure, s22_7_correct,
          s22_7_failure, s22_8_correct, s22_8_failure, s22_9_correct, s22_9_failure, s22_10_correct, s22_10_failure,
          s22_11_correct, s22_11_failure, s22_files]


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
        sid = 's-22-' + rid.split('.')[1]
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
        'number': CH, 'anchor': 'newsletter-and-email', 'title': W['title'], 'part': 'applications',
        'opener': {'specimen': 's-22-opener', 'caption': W['opener_caption']},
        'instruction': W['instruction'], 'intro': W['intro'],
        'groups': [{'before_rule': b, 'number': i, 'title': t, 'line': l} for i, (b, t, l) in enumerate(W['groups'], 1)],
        'rules': rules,
        'extras': [{'after_rule': '22.2', 'specimen': 's-22-cover', 'label': EXTRA_COVER['label'],
                    'caption': EXTRA_COVER['caption']},
                   {'after_rule': '22.11', 'specimen': 's-22-files', 'label': EXTRA_FILES['label'],
                    'caption': EXTRA_FILES['caption']}],
        'related_chapters': [{'chapter': c, 'reason': t} for c, t in W['related_chapters']],
        'sources': W['sources'],
    }
    return ch, waiting


APPS = ('A22', 'A23', 'A25', 'A26', 'A27', 'A28', 'A29')


def page_words(aid):
    if aid == 'all':
        return {k: page_words(k) for k in APPS}
    if aid in PAGES:
        return {'frame': FRAME, 'illustrative': FRAME['illustrative'], 'tagline': TAGLINE, 'promise': PROMISE,
                'address': ADDRESS, 'substack_address': SUBSTACK_ADDRESS,
                'docket': DOCKET if aid == 'A29' else None, **PAGES[aid]}
    raise SystemExit(f'no application {aid}; use one of {", ".join(APPS)} or all')


def check_words():
    """Every word the applications print passes chapter 02's mechanical checks, as the specimens' words do."""
    def walk(x, where):
        if isinstance(x, str):
            if not x.startswith(('/', 'http', '--oa-')):
                C.check_copy(x, where)
        elif isinstance(x, dict):
            for k, v in x.items():
                walk(v, f'{where}.{k}')
        elif isinstance(x, (list, tuple)):
            for i, v in enumerate(x):
                walk(v, f'{where}[{i}]')
    walk(FRAME, 'FRAME')
    walk(PAGES, 'PAGES')
    walk(EXTRA_COVER, 'EXTRA_COVER')


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--check', action='store_true', help='build in memory and report; write nothing')
    ap.add_argument('--page-words', metavar='ID', help='print one application’s words as JSON (A22 to A29, or all)')
    a = ap.parse_args()
    if a.page_words:
        print(json.dumps(page_words(a.page_words), ensure_ascii=False, indent=1))
        return
    check_words()
    ch, waiting = build_chapter()
    B.check_chapter(ch)
    for w in waiting:
        print(f'  waiting: {w}')
    for w in dict.fromkeys(REPORT):
        print(f'  legend lines: {w}')
    used = {ch['opener']['specimen']} | {x['specimen'] for x in ch['extras']}
    for rr in ch['rules']:
        used |= {rr['correct']['specimen'], rr['failure']['specimen']}
    ours = set(ctx.specs)
    total = sum(len(s['html'].encode()) for s in ctx.specs.values())
    print(f'chapter 22: {len(ch["rules"])} rules, {len(ctx.specs)} specimens built ({total:,} bytes before the kit’s frames),'
          f' {len(waiting)} waiting')
    if a.check:
        missing = sorted(used - ours)
        if missing:
            print(f'  not built yet: {", ".join(missing)}')
        return
    if waiting or used - ours or ours - used:
        raise SystemExit('not written: plates wait for the kit')
    OUT_CH.write_text(json.dumps(ch, indent=2, ensure_ascii=False) + '\n')
    for p in OUT_SP.glob('s-22-*.html'):
        if p.stem not in ours:
            p.unlink()
    for sid, s in ctx.specs.items():
        (OUT_SP / f'{sid}.html').write_text(s['html'])
    MANIFEST.write_text(json.dumps(dict(sorted((k, v['meta']) for k, v in ctx.specs.items())), indent=1,
                                   ensure_ascii=False) + '\n')
    print(f'wrote {OUT_CH.relative_to(ROOT)}, {len(ctx.specs)} specimens, {MANIFEST.relative_to(ROOT)}')


if __name__ == '__main__':
    main()
