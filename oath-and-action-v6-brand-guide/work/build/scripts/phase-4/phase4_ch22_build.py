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
# Everything a reader sees. The editor's fields. Turn 1 (design director): drafts under chapter 02's rules.
W = {
    'title': 'Newsletter and email',
    'instruction': 'Build an email that reads well with images off and web fonts unavailable.',
    'intro': [
        'This chapter sets how Oath & Action looks on Substack and in an email we send ourselves. Substack draws its own '
        'pages and emails, so the first two groups cover what Substack lets a publisher set: the colors, the pictures that '
        'carry our name, the welcome a new reader meets, and a post from its title to its last step. The third group is '
        'one working email that any sending service can send, built for mail apps that block images, drop web fonts and '
        'repaint colors for a dark mode.',
        'The charts and the step in this chapter are real. The post carries a Census Bureau count of civic and social '
        'organizations, and the email carries one of newspaper jobs and a federal rule open for comment until '
        + DOCKET['closes'] + '. The postal address, the email’s merge fields and our Substack address are stand-ins, '
        'each labeled Illustrative beside it.'],
    'groups': [
        ('22.1', 'The publication on Substack',
         'What a reader meets before a post: the colors, the name in the header, the logo, the banner on every email and '
         'the welcome.'),
        ('22.4', 'A post',
         'How a post opens, divides, carries a chart and ends, in the fields Substack’s editor gives, and the picture a '
         'share of it shows.'),
        ('22.8', 'The working email',
         'One email any sender can send, readable with images off, in a dark mail app and as plain text.'),
    ],
    'opener_alt': 'Two first screens: a Substack post on a 1440 px desktop, under a Charcoal header with the wordmark, and '
                  'the working email on a 375 px phone, under its Charcoal masthead.',
    'opener_caption': 'A post on Substack and the email we send ourselves open the same way: a Charcoal band with our name '
                      'drawn from its master, then the story on Newsprint.',
    'related_chapters': [
        ('01', 'Content labels and the spread of examples across issues and places.'),
        ('02', 'The brand lines and their places, and Rule 02.24’s one step at the end.'),
        ('03', 'L3 in the email’s masthead and S1 on the welcome page (Rules 03.2 and 03.6).'),
        ('04', 'Ampersand B on the Charcoal tile and the hinge divider (Rules 04.4 and 04.7).'),
        ('05', 'Newsprint, one dark panel a section and one working red (Rules 05.1 and 05.3).'),
        ('06', 'The email’s system fonts and sizes (Rule 06.9).'),
        ('08', 'The lockmark’s footer row, which signs off the email (Rule 08.2).'),
        ('13', 'Evidence labels and source lines.'),
        ('14', 'The charts the post and the email carry, and the still image (Rule 14.13).'),
        ('16', 'The placeholder that holds a photograph’s place (Rule 16.8).'),
        ('19', 'The WCAG map this chapter adds to.'),
        ('20', 'The share preview and the Act page whose step the email carries.'),
        ('23', 'The same avatar and cards on X, Threads and Instagram.'),
    ],
    'sources': [
        'Source: Substack, help center articles 4408381685268, 360055169471, 360056142311, 360037832971, 360037833231, '
        '360037832371, 24034796625428 and 55331495866772, retrieved November 25, 2026. Behind every Substack size, setting '
        'and welcome email in this chapter.',
        'Source: the studio’s measure of a published Substack post (on.substack.com), November 25, 2026: the text column '
        '728 px wide in a 1440 px window and 358 px in a 390 px window. Behind Rule 22.6.',
        'Source: CAN-SPAM Act of 2003, 15 U.S.C. 7704(a)(5)(A)(iii), and the Federal Trade Commission’s rule, 16 CFR '
        '316.2(p), read at govinfo.gov, the eCFR and Cornell’s Legal Information Institute, November 25, 2026. Behind Rule '
        '22.10. The guide gives the law’s text, not legal advice.',
        'Source: W3C, WCAG2ICT, “Guidance on Applying WCAG 2 to Non-Web Information and Communications Technologies”, '
        'December 11, 2025, and the Understanding pages for WCAG 2.2’s criteria 1.1.1, 1.3.1, 1.3.2, 1.4.5 and 2.4.4, '
        'retrieved November 25, 2026. Behind Rules 22.8 to 22.11.',
        POST_CHART['source'] + ' The post’s chart.',
        EMAIL_CHART['source'] + ' The email’s chart.',
        'Source: Federal Register, document 2026-23351, docket ' + DOCKET['docket'] + ', ' + DOCKET['published']
        + ', retrieved ' + DOCKET['checked'] + '. The email’s last story.',
    ],
}

# The words the kit draws on a platform's own parts, which the frames show as labeled boxes (DD-1, section 0)
FRAME = {
    'substack_nav': 'Substack’s navigation',
    'substack_buttons': 'Substack’s buttons',
    'substack_byline': 'Substack’s byline: author, date and buttons',
    'substack_form': 'Substack’s subscribe form',
    'substack_footer': 'Substack’s footer: the mailing address and the unsubscribe link',
    'substack_ground': 'Substack’s standard ground',
    'estimate': 'the studio’s estimate, not measured',
    'illustrative': 'Illustrative',
}

PAGES = {
    'A22': {'alt': 'Ampersand B in red on a Charcoal square, the logo of Oath & Action.'},
    'A23': {'alt': 'The Oath & Action wordmark in Newsprint letters with a red ampersand, on Charcoal.'},
    'A25': {'alt': 'Oath & Action, with the lockmark, on a Charcoal band.'},
    'A26': {
        'title': 'Civic groups with paid staff and the towns that lost them',
        'subtitle': 'Locations of civic and social organizations with paid employees fell by almost a quarter from 1998 '
                    'to 2023.',
        'kicker': 'Explainer · Taking part',
        'lead': ['A civic or social organization is a club, lodge or association that meets for a shared purpose, such '
                 'as a veterans’ post or a neighborhood association. The Census Bureau counts the ones with paid staff.'],
        'evidence': [POST_CHART['label'], POST_CHART['grade']],
        'chart_title': POST_CHART['title'],
        'measure': POST_CHART['measure'],
        'alt': POST_CHART['alt'],
        'caption': POST_CHART['source'],
        'table_link': 'The chart’s table on our site',
        'section_head': 'What the count leaves out',
        'body': ['Groups run by volunteers alone never enter the count, so it tracks organizations that can pay someone, '
                 'and says nothing of how many people belong or volunteer.'],
        'step': 'Step: R-3 waits on the research lead and the editor for a dated step in this post’s domain.',
        'ask': 'R-3’s ask',
        'signoff': TAGLINE,
    },
    'A27': {
        'kicker': ['Explainer', 'Taking part'],
        'headline': ['Civic groups', '{B} paid staff'],
        'focal': 'center',
    },
    'A28': {
        'alt': 'Oath & Action, stacked on two lines, in Newsprint with a red ampersand on Charcoal.',
        'description': PROMISE,
        'skip': 'Not now',
        'free': {
            'subject': 'Welcome to Oath & Action',
            'heading': 'Each issue explains one decision and how to take part in it',
            'body': [PROMISE,
                     'Each issue follows our four pillars in order. We explain how a rule works, track where a decision '
                     'stands, connect you with the office that makes it, and give you one step you can take before the '
                     'date passes.'],
            'signoff': TAGLINE,
        },
        'imported': {
            'subject': 'You are on the Oath & Action list',
            'heading': 'You signed up for Oath & Action, and we have moved our list to Substack',
            'body': ['You gave us your email at {{signup_place}}, so we added you here. One click on Unsubscribe, at the '
                     'foot of every email, takes you off the list.',
                     PROMISE],
            'signup_place': 'a public meeting in Alder County',
            'signoff': TAGLINE,
        },
        'not_used': 'The paid and the founding welcome emails are not used: Oath & Action takes free subscriptions only.',
    },
    'A29': {
        'subject': 'Newspaper jobs, and a rule open for comment until ' + DOCKET['closes'],
        'preview': 'Newspaper publishers employed ' + PAPERS_2023 + ' people in 2023, and you can comment on an FDA rule until '
                   + DOCKET['closes'] + '.',
        'date': 'November 25, 2026',
        'web_link': 'Read this email on the web',
        'lead': {
            'kicker': ['Explainer', 'Local news'],
            'headline': 'Newspapers employ fewer than a quarter of the people they did in 1998',
            'dek': 'Paid jobs at newspaper publishers, print and online, fell from ' + PAPERS_1998 + ' in 1998 to '
                   + PAPERS_2023 + ' in 2023.',
            'evidence': [EMAIL_CHART['label'], EMAIL_CHART['grade']],
            'chart_title': EMAIL_CHART['title'],
            'measure': EMAIL_CHART['measure'],
            'alt': EMAIL_CHART['alt'],
            'source': EMAIL_CHART['source'],
            'table_link': 'The chart’s table on our site',
            'body': ['The count covers employers with paid staff, counted each March. Freelancers, the self-employed and '
                     'newsrooms classed in other industries are left out.'],
            'link': 'Read the whole explainer on newspaper jobs',
        },
        'last': {
            'kicker': 'Act · How to take part',
            'headline': 'The FDA asks for comments on N-acetyl-L-cysteine in dietary supplements',
            'record': ['The rule would keep N-acetyl-L-cysteine, a compound sold as a supplement and approved as a drug, '
                       'inside the legal definition of a dietary supplement. The FDA says it has received no comment '
                       'showing that supplement sales hurt drug development, and it asks whether they have.'],
            'panel_label': 'Docket ' + DOCKET['docket'],
            'panel_fact': 'Comments close ' + DOCKET['closes'] + ', at ' + DOCKET['time'] + '.',
            'step': 'Send your comment to the FDA through Regulations.gov by ' + DOCKET['closes'] + '.',
            'ask': 'Comment at Regulations.gov',
        },
        'footer': {
            'tagline': TAGLINE,
            'why': 'You get this email because you signed up at {{signup_place}}.',
            'signup_place': 'oathandaction.org',
            'sender': 'Oath & Action',
            'postal_address': '100 Example Street, Alder County, ST 00000',
            'unsubscribe': 'Unsubscribe',
            'preferences': 'Choose which emails you get',
        },
        'images': {'masthead': 'Oath & Action', 'divider': '', 'lockmark': ''},
        'plain': {'chart': 'Chart', 'image': 'Image'},
        'illustrative': 'Illustrative',
    },
}

R = {}

# ---- Group 1, the publication on Substack
R['22.1'] = {
    'title': 'Set Substack’s colors, fonts and links from our tokens, with Charcoal for every button.',
    'rule': ['On Substack’s Classic theme, set the background, the welcome page and the footer in Newsprint, and the '
             'header, the secondary footer, the accent and the subscribe color in Charcoal. Underline links in posts. '
             'Set post titles and section titles in Inter Tight and the body in Inter where Substack’s list holds them.',
             'Substack paints every button in the accent color, so a Charcoal accent keeps the one working red of a view '
             'free. A post’s header is its first dark panel, and the wordmark sits on it.'],
    'why': 'Substack lets a publisher set seven colors and three fonts, and draws everything else itself. Set from our '
           'tokens, its pages keep our Newsprint, our dark panel and our red discipline, and a reader who knows our site '
           'knows the page.',
    'basis': 'Rules 05.1, 05.3 and 18.5; Substack’s help center, retrieved November 25, 2026',
    'specs': [('Background, Welcome, Footer', 'Newsprint'),
              ('Header, Secondary footer', 'Charcoal'),
              ('Accent, Subscribe', 'Charcoal: Substack paints every button in them, and Pillar Red would put red on '
                                    'each one, its label at 2.96 to 1 on Newsprint'),
              ('Links in posts', 'Underlined'),
              ('Post images', 'Square corners; cropping Center, never Smart'),
              ('Drop caps', 'Off'),
              ('Fonts', 'Inter Tight for post and section titles, Inter for the body, where Substack’s list holds them'),
              ('Footer', 'Default layout; the name banner hidden; the wordmark off; a link to our Instagram'),
              ('Sender name', 'Oath & Action; Substack sends from its own address')],
    'builders': ['Set the colors before the first post. Then send a test email, since Substack’s emails keep their own '
                 'fonts and ground.'],
    'correct_caption': 'Substack’s header on a 1440 px desktop and a 390 px phone: the Charcoal band with our wordmark, '
                       'and Substack’s own parts in outline.',
    'correct_alt': 'Two Substack headers, desktop and phone, each a Charcoal band with the Oath & Action wordmark in '
                   'Newsprint at the left and Substack’s navigation and buttons drawn as outlined boxes.',
    'failure_caption': '<strong>Fails Rule 22.1.</strong> The accent is Pillar Red, so every Substack button turns red: '
                       'three reds in one view, each label at 2.96 to 1.',
    'failure_alt': 'Three buttons in red on Newsprint, labeled Subscribe, Share and Leave a comment.',
    'fail_buttons': ['Subscribe', 'Share', 'Leave a comment'],
}
R['22.2'] = {
    'title': 'Draw our name from the masters in every picture Substack sets, and give each picture its own ground.',
    'rule': ['Upload ampersand B on the Charcoal tile as the logo, the wordmark on Charcoal for the header, and L3 on a '
             'Charcoal band as the email banner. Each picture carries its own opaque ground, so no page or mail app can '
             'set a dark ground behind letters drawn to read on light.',
             'Substack types our name in a font wherever a publisher leaves it a text field. Where Substack takes a '
             'picture in the field’s place, the picture is drawn from our masters.'],
    'why': 'Our name is drawn artwork, and a typed name takes a font’s ampersand. A transparent picture drawn for one '
           'ground vanishes on another: Charcoal letters measure 1.12 to 1 against black.',
    'basis': 'Rules 03.1, 03.3, 03.4, 03.6 and 04.7; DR-116 and DR-210; Substack’s help center, retrieved November 25, '
             '2026',
    'specs': [('Logo', '1,080 by 1,080 px: B on the Charcoal tile, 58 percent of its height; Substack asks for 256 px or '
                       'larger'),
              ('Wordmark', '2,688 by 512 px on Charcoal; capitals half a cap height from each edge, so a 40 px header '
                           'slot draws them at 19.5 px'),
              ('Email banner', '1,100 by 220 px PNG on Charcoal; L3 from its print master at 660 px, 1.0x clear space '
                               'above and below, so a 343 px phone column draws it at 206 px, over its 196 px minimum'),
              ('Grounds', 'Opaque, in the color the picture sits on'),
              ('Cover', 'None until a photograph is commissioned; its place is shown after this rule')],
    'builders': ['Export each picture at the size in the specifications and check it on a light and a dark ground before '
                 'you upload it.'],
    'correct_caption': 'The logo at true size and at the sizes Substack may draw it, the wordmark, and the email banner at '
                       'the head of an email on a desktop and a phone.',
    'correct_alt': 'Ampersand B on a Charcoal square at four sizes; the Oath & Action wordmark on Charcoal; and a Charcoal '
                   'banner with L3 at the top of an email at 600 and 375 px.',
    'failure_caption': '<strong>Fails Rule 22.2.</strong> The wordmark on a transparent ground in Charcoal letters, set on '
                       'a dark header: only the red ampersand still shows.',
    'failure_alt': 'A dark band where only a red ampersand is visible; the letters of Oath & Action are lost in the dark.',
}
R['22.3'] = {
    'title': 'Welcome a new reader with S1 and the reader promise, in the free and the imported emails.',
    'rule': ['Set S1, the stacked lockup, on a Charcoal square as the welcome page’s image, hide the name Substack would '
             'type, and show the reader promise as the description, word for word. Write the free welcome email for '
             'readers who subscribe and the imported one for readers we bring from a list. We take free subscriptions '
             'only, so the paid and the founding emails are not used.',
             'The imported email first says where the reader signed up and how to leave the list. Both end on the '
             'tagline.'],
    'why': 'The welcome is the first promise a reader hears from us, so it quotes the promise exactly. A reader we imported '
           'never subscribed on Substack, and needs to know why we are writing and how to stop us.',
    'basis': 'Rules 02.23 and 03.2; DR-342; Substack’s help center, retrieved November 25, 2026',
    'specs': [('Welcome image', '1,200 by 1,200 px: S1 720 px wide on Charcoal, capitals 141.6 px'),
              ('Name', 'Hidden; S1 draws it from the masters'),
              ('Description', 'The reader promise, exact'),
              ('Skip link', '25 characters or fewer'),
              ('Free email', 'To every reader who subscribes'),
              ('Imported email', 'To every reader we import, first saying where they signed up and how to leave'),
              ('Paid and founding emails', 'Not used')],
    'builders': ['Edit both welcome email templates before the first import: Substack adds its new-reader survey to a '
                 'template no one has edited.'],
    'correct_caption': 'The welcome page on a desktop and a phone, and the first screen of the free and the imported '
                       'welcome emails.',
    'correct_alt': 'A welcome page with S1 in Newsprint on a Charcoal square over the reader promise, at 1440 and 390 px, '
                   'and two welcome emails under the Charcoal banner.',
    'failure_caption': '<strong>Fails Rule 22.3.</strong> Substack’s typed name sits under the image, its ampersand set '
                       'in a font beside the one S1 draws.',
    'failure_alt': 'S1 on a Charcoal square, and under it the name Oath & Action typed in a plain font.',
}

# ---- Group 2, a post
R['22.4'] = {
    'title': 'Open a post in Substack’s own fields, with the kicker as its first line and no words in a picture.',
    'rule': ['Type the headline in the title field and the dek in the subtitle. Only our masters draw B, so a hinge '
             'headline takes the word “and” in a typed title. Make the kicker the first line of the body, in bold.',
             'Leave every word as live text. A picture of a headline reads to a screen reader as its alt alone and '
             'shrinks to half its size on a phone.'],
    'why': 'Substack sets the title, subtitle and byline itself and offers no field above the title. Live text reaches a '
           'screen reader, a search and a phone’s text size; words drawn into a picture reach none of them.',
    'basis': 'Rules 01.21 and 03.1; WCAG 2.2 success criterion 1.4.5',
    'specs': [('Title', 'The headline, typed; “and” in place of B'),
              ('Subtitle', 'The dek, one sentence'),
              ('Kicker', 'The body’s first line, bold, as “Explainer · Taking part”'),
              ('Pictures', 'No words but our logotypes and a chart’s own')],
    'builders': ['Read the post on a phone before it goes out, and check that every word above the first picture is '
                 'live text.'],
    'correct_caption': 'A post’s first screen on a desktop and a phone: the title, the subtitle, Substack’s byline, the '
                       'kicker and the lead.',
    'correct_alt': 'The first screen of a Substack post at 1440 and 390 px, under the Charcoal header: a title, a '
                   'subtitle, a byline drawn as an outlined box, a bold kicker line and the first paragraph.',
    'failure_caption': '<strong>Fails Rule 22.4.</strong> A title card carries the headline and kicker as a picture: on a '
                       'phone its kicker draws at 7 px, and a screen reader hears only its alt.',
    'failure_alt': 'A phone column with a picture of a headline whose small kicker is too small to read.',
}
R['22.5'] = {
    'title': 'Divide a post with Substack’s headings and divider, and end it on one step and the tagline.',
    'rule': ['Start each section with Substack’s Heading 2 and set a chart’s title in Heading 3. Divide sections with '
             'Substack’s own divider, which also marks the turn to the step, since a hinge divider would need a '
             'picture. End on one step with its date and place and one button, then the tagline as the last line.'],
    'why': 'Headings let a reader and a screen reader jump through a post. One step with its date is a step a reader can '
           'take before the date passes.',
    'basis': 'Rules 02.24 and 04.4; WCAG 2.2 success criteria 1.3.1 and 2.4.6',
    'specs': [('Section head', 'Heading 2, typed'),
              ('Chart title', 'Heading 3'),
              ('Divider', 'Substack’s own'),
              ('Step', 'One, with its date and place, in bold'),
              ('Button', 'One, in the Charcoal accent, its words the action and the place'),
              ('Last line', '“A country that answers to its people.”')],
    'builders': ['Count the buttons at the end of a post. One is right.'],
    'correct_caption': 'A post’s end on a phone: the divider, the step with its date, one button and the tagline.',
    'correct_alt': 'The end of a Substack post at 390 px: a thin divider, a bold step with its date, a Charcoal button and '
                   'the line A country that answers to its people.',
    'failure_caption': '<strong>Fails Rule 22.5.</strong> A bold paragraph stands in for a section head, and four buttons '
                       'end the post with no date on any of them.',
    'failure_alt': 'A bold line where a heading belongs, and four buttons stacked at the end of a post.',
    'fail_head': 'What the count leaves out',
    'fail_buttons': ['Subscribe', 'Share', 'Donate', 'Read more'],
}
R['22.6'] = {
    'title': 'Put a chart in a post as a still no taller than wide, drawn at a phone’s width, with its source in the '
             'image and the caption.',
    'rule': ['Draw the chart at 343 px, its phone form, and export it 1,456 px wide, so a desktop’s 728 px column and a '
             'phone’s 358 px column both draw its words at 13 px or more. Keep it no taller than wide. Type the evidence '
             'label, the title and the measure line above it, and repeat the source line in the caption with a link to '
             'the chart’s table on our site.'],
    'why': 'Substack shows one picture at every width, so words drawn for the desktop column land at half their size on '
           'a phone. It crops a full-width picture taller than square, which would cut the source line away.',
    'basis': 'Rules 13.1, 13.6 and 14.13; the studio’s measure of Substack’s column, November 25, 2026',
    'specs': [('Drawing', 'The chart kit’s own, at 343 px, with its source line under it'),
              ('Export', '1,456 px wide, no taller than wide'),
              ('Smallest word', '13.6 px at 358 px; 27.6 px at 728 px'),
              ('Above it, typed', 'The evidence label and grade, the title as Heading 3, the measure line'),
              ('Caption', 'The source line, word for word, and a link to the table'),
              ('Alt text', 'The finding, with the values it names')],
    'builders': ['Before you export, check the drawing’s height with its source line against its width.'],
    'correct_caption': 'The chart block on a desktop and a phone: the evidence line, the title, the measure line, the '
                       'still and its caption.',
    'correct_alt': 'A Substack chart block at 1440 and 390 px: a bold Finding line, the chart’s title as a heading, a '
                   'sparkline of civic organizations from 1998 to 2023, and the source line under it.',
    'failure_caption': '<strong>Fails Rule 22.6.</strong> The chart drawn for the 728 px column shows at 358 px on a '
                       'phone, and its words shrink to 6.4 px.',
    'failure_alt': 'A small chart in a phone column, its labels too small to read.',
}
R['22.7'] = {
    'title': 'Keep the share image’s words inside the centered square that every crop keeps.',
    'rule': ['Set the kicker and the headline inside the centered 630 by 630 px square of the 1,200 by 630 px share '
             'image, with the wordmark and the 96 px sign-off on a Charcoal foot band. Leave the focal point at the '
             'center. Substack cuts the picture to a square, a 16:9 and a 3:2 for its own lists, and each keeps that '
             'square whole.'],
    'why': 'Substack shows a post’s picture cut to the shape each list needs, and a crop that slices a headline leaves a '
           'reader with half a sentence.',
    'basis': 'Rules 01.21, 04.3 and 08.2; DR-330; Substack’s help center, retrieved November 25, 2026',
    'specs': [('Size', '1,200 by 630 px'),
              ('Safe square', 'The centered 630 by 630 px; every word and mark 24 px inside it'),
              ('Kicker', '40 px'),
              ('Headline', 'The section style at 80 px, three lines at most; B with its keyline on Newsprint'),
              ('Foot band', 'Charcoal, 186 px, with the wordmark and the 96 px sign-off'),
              ('Crops', 'Square 630 by 630; landscape 16:9; thumbnail 3:2; portrait 9:16 for the Share Center only')],
    'builders': ['Leave Substack’s crop at the center, and look at the square crop before you publish.'],
    'correct_caption': 'The share image with its four crops drawn over it, and the square and landscape crops at the '
                       'sizes Substack’s lists show them.',
    'correct_alt': 'A Newsprint card with a kicker and a two-line headline centered over a Charcoal band holding the '
                   'wordmark and the lockmark, with dashed boxes for four crops.',
    'failure_caption': '<strong>Fails Rule 22.7.</strong> The website’s card, its headline running the full width, cut '
                       'by the square crop: both ends of every line are gone.',
    'failure_alt': 'A card whose headline is sliced at both edges by a square crop box.',
}

# ---- Group 3, the working email
R['22.8'] = {
    'title': 'Build the email from layout tables in the system fonts, 600 px wide and fluid to 375.',
    'rule': ['Lay the email out in tables marked as presentation, with every style inline, in Helvetica, Arial or a '
             'sans-serif the reader’s system holds. Let the body run to 600 px and narrow with the screen, so a phone '
             'draws it at true size, and keep its HTML under 40,000 bytes.'],
    'why': 'Mail apps strip styles and fonts they do not trust and shrink a fixed 600 px layout to fit a phone, where 13 '
           'px words land at about 8 px. Gmail cuts a message whose HTML passes about 102 KB.',
    'basis': 'Rule 06.9; WCAG 2.2 success criteria 1.3.1, 1.3.2, 1.4.4 and 1.4.10 through WCAG2ICT',
    'specs': [('Width', '100 percent, at most 600 px; content 552 px at 600 and 343 px at 375'),
              ('Tables', '<code>role="presentation"</code>, no header cells'),
              ('Fonts', 'Helvetica, Arial, sans-serif; Georgia italic for a quotation'),
              ('Sizes', 'Headline 26 px, body 17 px, caption 14 px, label 13 px'),
              ('Bytes', 'Under 40,000; Gmail cuts at about 102,000'),
              ('Language', '<code>lang="en"</code> on the document and on the outer wrapper')],
    'builders': ['Send the HTML to yourself and open it on a phone before the issue goes out.'],
    'correct_caption': 'The working email at 600 px and at 375 px, full length.',
    'correct_alt': 'The working email at 600 and 375 px: a Charcoal masthead, a story on newspaper jobs with a chart, a '
                   'story on an FDA rule ending in a red Comment button, and a Charcoal footer.',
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
              ('Dark treatment', 'Newsprint grounds to Charcoal, words to Newsprint, a Stone line inside each panel'),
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
             'tagline, then give the reader why they get the email, the sender’s postal address, a link to unsubscribe '
             'and a link to choose which emails they get. Mark every merge field and the address as a slot with the '
             'Illustrative label until a sender fills it.'],
    'why': 'Federal law asks a commercial email to carry “a valid physical postal address of the sender”, and a reader '
           'needs a way out that names what it does.',
    'basis': 'Rules 02.24 and 08.2; 15 U.S.C. 7704(a)(5)(A)(iii); 16 CFR 316.2(p); WCAG 2.2 success criteria 2.4.4 and '
             '2.5.8',
    'specs': [('Ask', 'Pillar Red, White words at 19 px bold, 48 px tall, a 1 px Charcoal keyline on Newsprint'),
              ('Sign-off', 'The lockmark at 24 px, 12 px of space and the tagline'),
              ('Postal address', '“the sender’s current street address, a Post Office box the sender has accurately '
                                 'registered with the United States Postal Service, or a private mailbox the sender has '
                                 'accurately registered with a commercial mail receiving agency” (16 CFR 316.2(p))'),
              ('Links', 'One to a line, 44 px tall'),
              ('Slots', 'Sample words with the Illustrative label; the comment above each names it')],
    'builders': ['Fill every slot with your sending service’s merge tags, then search the file for the word Illustrative '
                 'before you send.'],
    'correct_caption': 'The email’s end on a phone: the step and its ask, the sign-off and the footer with its slots.',
    'correct_alt': 'The end of the email at 375 px: the fact panel, the hinge divider, the step and the red Comment '
                   'button, then a Charcoal footer with the lockmark, the tagline, a labeled postal address and two links.',
    'failure_caption': '<strong>Fails Rule 22.10.</strong> The footer shows a raw merge token, and no postal address.',
    'failure_alt': 'An email footer reading Unsubscribe and a bracketed merge token, with no address.',
    'fail_token': '{{unsubscribe}}',
}
R['22.11'] = {
    'title': 'Send a plain-text part with every word in order, each link written out.',
    'rule': ['Send the email with a plain-text part that holds every word in the order the HTML gives it: each heading '
             'on its own line, each paragraph as one line, each link as its words and its address, and each chart as its '
             'title, its finding and its source line. Leave out logos, decoration and lines of symbols.'],
    'why': 'Some readers set their mail app to plain text, and some apps show it when the HTML fails. A screen reader '
           'reads a line of symbols one symbol at a time.',
    'basis': 'The studio’s standard (the accessibility lead’s AL-31)',
    'specs': [('Paragraphs', 'One line each, wrapped by the reader’s app'),
              ('Links', 'Words, a colon and the address'),
              ('Charts', 'Title, finding, source line and the table’s address'),
              ('Slots', 'As in the HTML, with “(Illustrative)” after each')],
    'builders': ['Build the plain-text part from the same words as the HTML, never by copying from a render.'],
    'correct_caption': 'The plain-text part, as a mail app shows it.',
    'correct_alt': 'The email’s words as plain text: headings on their own lines, paragraphs, links written out and the '
                   'chart given as its title, finding and source.',
    'failure_caption': '<strong>Fails Rule 22.11.</strong> A plain-text part wrapped by hand mid-sentence, with a line '
                       'of symbols and links that give no address.',
    'failure_alt': 'Plain text broken into short lines, with a row of equals signs and the words Read more.',
    'fail_lines': ['Newspapers employ fewer than a', 'quarter of the people they did in', '1998', '==========================',
                   'Read more'],
}

EXTRA_COVER = {
    'label': 'The cover’s place',
    'caption': 'The Classic theme’s cover takes a photograph 1,600 px wide or wider. Until one is commissioned the '
               'publication runs without it, and this placeholder keeps its place in the guide.',
    'alt': 'A placeholder frame with corner crop marks, the word Placeholder, and the photograph it waits for.',
    'words': ['Placeholder', 'Substack cover, 1,600 by 600 px, the studio’s stand-in until measured',
              'A photograph of public work while it happens, such as a county board taking a vote',
              'Black and white; the part every width shows waits for a measure of the live page',
              'Caption still to write: who, what, where, when and the credit'],
}

EXTRA_FILES = {
    'label': 'The pictures and files',
    'caption': 'Each picture and file this chapter shows, as a file in our exports, with its size.',
    'head': ['Application', 'File', 'Size'],
    'alt': 'A table of the chapter’s export files: each application, its file name and its pixel size.',
    'apps': {'A22': 'Logo and avatar', 'A23': 'Wordmark', 'A25': 'Email banner', 'A26': 'Chart in a post',
             'A27': 'Share image', 'A28': 'Welcome image', 'A29': 'Working email'},
    'size_words': {'px': '{w} by {h} px', 'html': 'A working email', 'txt': 'Its plain-text part'},
}

# the line above each row of frames: what each frame shows, and its scale at a 1440 px window (CR-22, chapter 20's)
VIEW_WORDS = {'1080': '1,080 px, the file', 'substack-sizes': 'the sizes Substack may draw it',
              '3180': '3,180 by 288 px, the file', 'header-1440': '1440 px, the header', 'header-390': '390 px, the header',
              '1100': '1,100 by 220 px, the file', 'email-600': 'at the head of an email, 600 px',
              'email-375': 'at the head of an email, 375 px',
              '1440-screen': '1440 px, first screen', '390-screen': '390 px, first screen',
              '1440-chart': '1440 px, the chart', '390-chart': '390 px, the chart', '390-end': '390 px, the end',
              '1200': '1,200 by 630 px, with its crops', 'crops': 'the crops at the sizes a list shows them',
              '1440': '1440 px', '390': '390 px', 'free-600': 'free welcome email, 600 px',
              'imported-375': 'imported welcome email, 375 px', 'free-375': 'free welcome email, 375 px',
              'imported-600': 'imported welcome email, 600 px',
              '600-light': '600 px, light', '375-light': '375 px, light', '600-dark': '600 px, dark',
              '375-dark': '375 px, dark', '600-images-off': '600 px, images off', '375-images-off': '375 px, images off',
              '375-light-screen': '375 px, first screen', '375-end': '375 px, the end', 'plain-text': 'the plain-text part',
              'scale': 'shown at {pct} percent on a 1440 px screen', 'true': 'true size on a 1440 px screen'}

WCAG = {
    '22.4': ['1.3.1', '1.4.5', '2.4.6'],
    '22.5': ['1.3.1', '2.4.6'],
    '22.6': ['1.1.1', '1.4.3', '1.4.11'],
    '22.8': ['1.3.1', '1.3.2', '1.4.4', '1.4.10', '3.1.1'],
    '22.9': ['1.1.1', '1.4.1', '1.4.3', '1.4.11'],
    '22.10': ['2.4.4', '2.5.8'],
}
TOKENS = {
    '22.1': ['oa.color.surface.newsprint', 'oa.color.surface.charcoal', 'oa.color.action.primary.fill.onNewsprint'],
    '22.2': ['oa.component.appIcon.tile', 'oa.color.identity.signature.onCharcoal', 'oa.color.text.primary.onCharcoal'],
    '22.3': ['oa.color.surface.charcoal', 'oa.color.text.primary.onCharcoal', 'oa.color.identity.signature.onCharcoal'],
    '22.4': ['oa.type.label'],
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


WM_DISPLAY = 'work/build/assets/identity/wordmark/20261028_Wordmark-Display-Master.svg'
WM_24 = 'work/build/assets/identity/wordmark/20261028_Wordmark-24px-Master.svg'   # 221 by 24: A23 and A28's L1 (DD-3)
S1 = 'work/build/assets/identity/lockups/20261107_S1-Stacked-Master.svg'
L3_PRINT = 'work/build/assets/identity/lockups/20261110_L3-Horizontal-Print-Master.svg'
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
    return f'<div data-oa-app="{aid}"{v}{sw}></div>'


ROWS_CSS = '.rw2+.rw2{margin-top:32px}'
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


def rows(aid, layout, switch_on=()):
    """One placeholder a row, each under a line naming its views and its scale. A view that shows a size a reader meets
    (sizes, crops, phones, the email at 600 and 375 px) takes a row of its own or a row of views its own width, so the row's
    one scale (contract C4) leaves it at true size (DD-3). A row whose first view is in switch_on opens with its overlay on."""
    return ''.join(f'<div class="rw2"><p class="lab sec">{" · ".join(VIEW_WORDS[v] for v in r)}{scale_words(aid, r)}</p>'
                   f'{app(aid, " ".join(r), "on" if r[0] in switch_on else None)}</div>' for r in layout)


def kit_correct(sid, rid, parts, notes, switch_on=()):
    """A correct plate: the kit's frames, row by row, for one or more applications."""
    r = R[rid]
    html = css(ROWS_CSS) + '<div class="w">' + ''.join(rows(aid, layout, switch_on) for aid, layout in parts) + '</div>'
    return spec(sid, html, rid, r['correct_alt'], kit_inputs=[KIT_PLATES / f'{a.lower()}.json' for a, _ in parts],
                notes=notes)


# ------------------------------------------------------------------------------------------------ the plates
def s_opener():
    html = css(ROWS_CSS) + f'<div class="w">{rows("A26", [["1440-screen"]])}{rows("A29", [["375-light-screen"]])}</div>'
    return spec('s-22-opener', html, None, W['opener_alt'], kit_inputs=[KIT_PLATES / 'a26.json', KIT_PLATES / 'a29.json'],
                notes='Drawn by the application kit: A26’s first screen at 1440 px and A29’s at 375 px.')


def s22_1_correct():
    return kit_correct('s-22-1-correct', '22.1', [('A23', [['header-1440'], ['header-390']])],
                       'Drawn by the application kit (A23, the header views).')


BTNS = ('.bt{display:flex;flex-wrap:wrap;gap:16px;padding:24px;background:var(--oa-color-surface-newsprint);'
        'border:1px solid var(--oa-color-border-hairline-on-newsprint);max-width:36rem}'
        f'.bt span{{{ty("ui")};display:inline-block;padding:12px 20px;background:var(--oa-color-palette-pillar-red);'
        'color:var(--oa-color-surface-newsprint)}')


def s22_1_failure():
    r = R['22.1']
    html = css(BTNS) + '<div class="w"><div class="bt">' + ''.join(
        f'<span data-red="working">{b}</span>' for b in r['fail_buttons']) + '</div></div>'
    return spec('s-22-1-failure', html, '22.1', r['failure_alt'],
                notes='A drawing of a fault: Substack’s accent in Pillar Red; each label at 2.96 to 1, three reds in a view.')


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
       'background:var(--oa-color-surface-charcoal)}.wl .sq .mk{width:52%}.wl .sq img{width:100%;height:auto}'
       '.wl .sq1{width:12rem;aspect-ratio:1}.wl .sq1 .mk{width:60%}'
       f'.wl .nm{{{ty("h4")};font-family:var(--oa-font-family-reading)}}')


def wide_welcome():
    """True once the kit has drawn DD-3's 1,360 by 630 px welcome image (its export in the manifest)."""
    man = sorted(EXPORTS.glob('*_Phase-4-Exports-Manifest.json'))
    return bool(man) and any('Substack-Welcome-Image-1360x630' in f.get('file', '')
                             for f in json.loads(man[-1].read_text()).get('files', []))


def s22_3_failure():
    r = R['22.3']
    # DD-3: the welcome image is 1,360 by 630 px with L1 from the 24 px master at 52 percent of its width (707 of 1,360);
    # until the kit draws it, the fault follows the kit's square with S1, so the rule's two plates show one design
    if wide_welcome():
        img = f'<div class="sq">{master(WM_24, 166.4, 18.07, INK_CHAR)}</div>'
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


def s22_6_failure():
    r = R['22.6']
    # a sparkline in the chart's own ink at the size a phone gives a drawing made for 728 px: the words at about 6.4 px
    pts = ' '.join(f'{12 + i * 13.5},{30 + (i * 7 % 11) + i * 1.6}' for i in range(26))
    html = (css(TINY) + '<div class="w"><div class="ti"><svg viewBox="0 0 364 90" aria-hidden="true">'
            f'<polyline points="{pts}" fill="none" stroke="var(--oa-color-graphic-essential-on-newsprint)" stroke-width="1"/>'
            '</svg><p class="l">' + POST_CHART['source'] + '</p></div></div>')
    return spec('s-22-6-failure', html, '22.6', r['failure_alt'], exempt=['scale', 'size'], readable=False,
                notes='A drawing of a fault: a still made for the 728 px column drawn at a phone’s 358 px, so its '
                      'source line sits off the type scale at about 6.4 px (cqi).')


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
                       'Drawn by the application kit (A29, the whole email at both widths).')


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
                       'Drawn by the application kit (A29, images off and the dark treatment).')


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


FOOT = ('.ft{display:grid;gap:8px;max-width:23.4375rem;padding:32px 16px;background:var(--oa-color-surface-charcoal);'
        'color:var(--oa-color-text-primary-on-charcoal)}'
        f'.ft p{{{ty("caption")};color:var(--oa-color-text-secondary-on-charcoal)}}.ft u{{color:var(--oa-color-text-primary-on-charcoal)}}')


def s22_10_failure():
    r = R['22.10']
    f = PAGES['A29']['footer']
    html = (css(FOOT) + f'<div class="w"><div class="ft"><p class="sm">{f["tagline"]}</p><p>{f["sender"]}</p>'
            f'<p><u>{f["unsubscribe"]}</u> {r["fail_token"]}</p></div></div>')
    return spec('s-22-10-failure', html, '22.10', r['failure_alt'], surface='charcoal',
                notes='A drawing of a fault: a raw merge token and no postal address in the footer.')


def s22_11_correct():
    return kit_correct('s-22-11-correct', '22.11', [('A29', [['plain-text']])],
                       'Drawn by the application kit (A29, the plain-text part).')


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
    files = [f for f in json.loads(man[-1].read_text()).get('files', []) if f.get('spec') in EXTRA_FILES['apps']]
    if not files:
        raise Waiting('the exports manifest lists no chapter 22 file yet')
    files.sort(key=lambda f: (f['spec'], f['file']))
    h = EXTRA_FILES['head']
    body = ''.join(f'<tr><td data-k="{h[0]}">{EXTRA_FILES["apps"][f["spec"]]}</td><td data-k="{h[1]}">{f["file"]}</td>'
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
