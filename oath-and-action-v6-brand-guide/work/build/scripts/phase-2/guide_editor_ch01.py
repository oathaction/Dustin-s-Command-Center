"""Chapter 01 Purpose: content and specimens for stage board A. Imported by guide_editor_build.py.

Fix pass round one, November 6, 2026: the items the stage A fix pass brief lists for the editor. Round two applies
the research lead's checks (H.R. 7008's grade, Rule 01.5's limits, Rules 01.11, 01.13 and 01.16, the Senate vote
line and the photographs in Rules 01.6 and 01.8).

Apply pass round one, November 7, 2026: the one-standard wording (DR-125), the pillar icons and kickers (DR-111,
DR-112) and the H.R. 7008 card on the six steps (DR-108, DR-109, DR-128). Two inputs wait for the research lead and
drop in without rewording: UNEVEN, the 2020 court example after Rule 01.11, and HR7008_STEPS, the card's step states.
"""
from guide_editor_common import (AMP16, AMP24, ARTICLE, BASE, CHART_DATA, HL, HR7008, HR7008_BOTH, HR7008_FIRST, HR7008_TRACKER,
                                 LOCKED, PIECE, PROW, TILE_GRID, WORDMARK24, WORDMARK24_PRUSSIAN, amp_h, cl_icon, dnp,
                                 e, fails_lead, flow, fx, hinge, ill, kicker, load, pillar_row, q)

# ---------------------------------------------------------------------------------------------------------------
# Inputs from the research lead, for round two of the apply pass. Each stays None until the main session routes the
# research lead's report (work/handoffs/phase-2/20261107_Apply-Pass-Research.md); the chapter then builds them in
# without any other wording changing.
# ---------------------------------------------------------------------------------------------------------------
# DR-125: the example of a finding that falls on one side, from atlas issue I155, printed only if the research lead's
# full reading of the court's opinion and the review holds. Shape:
#   dict(grade="Documented", lines=["sentence", ...], source="Source: ...", alt_note="", domain="D02",
#        state="Pennsylvania", region="Northeast", level="Federal")
# `lines` and `source` are printed exactly as the research lead writes them, sized to the grade.
# Fix pass (BE-04, BE-06, BE-11): the authors by role alone, as Rule 01.16 names every holder, with their stated party ties
# left to the source line; "it says" before the review's own count; and the title moved off the start of its sentence.
# Round two: the research lead's recommended text and source line, word for word (work/handoffs/phase-2/
# 20261107_Apply-Pass-Research.md, section 1, "Recommendation"), graded Documented. Atlas issue I155 sits in domain D10;
# the court case is Pennsylvania's, and the review covers six states in all four regions.
UNEVEN = dict(
    grade="Documented",
    lines=["After the 2020 election, Donald J. Trump’s presidential campaign asked a federal appeals court to block "
           "Pennsylvania’s certified vote totals from taking effect. The court refused on November 27, 2020, noting that the "
           "campaign “never alleges that any ballot was fraudulent or cast by an illegal voter.” A July 2022 review titled Lost, "
           "Not Stolen, written by eight former officials and lawyers, among them two former U.S. senators and three former "
           "federal appeals judges, counted 64 cases it says Donald Trump and his supporters brought in six battleground states. "
           "It found that they "
           "“failed to produce substantive evidence to make their case,” and it records one case they won, in Pennsylvania, "
           "on far too few votes to change the result."],
    source=("Sources: U.S. Court of Appeals for the Third Circuit, Donald J. Trump for President, Inc. v. Secretary Commonwealth "
            "of Pennsylvania, No. 20-3371, opinion filed November 27, 2020, pages 9 and 21, via govinfo.gov; John Danforth and "
            "seven co-authors, Lost, Not Stolen: The Conservative Case that Trump Lost and Biden Won the 2020 Presidential "
            "Election, July 2022, printed pages 1 and 3, lostnotstolen.org; the 2020 presidential election in Arizona, Georgia, "
            "Michigan, Nevada, Pennsylvania and Wisconsin. Retrieved November 7, 2026. The court issued the opinion as not "
            "precedential. The count of 64 cases is the review’s own, and its authors say each of them “has worked in "
            "Republican politics, been appointed to office by Republicans, or is otherwise associated with the Party.”"),
    alt_note="",
    domain="D10", state="Pennsylvania, with five more states in the review", region="All four regions", level="Federal")

# DR-108, DR-128: the six steps of a federal bill; step 6 is named for whoever signs it.
STEPS_FEDERAL = ["Filed", "Hearing", "Committee vote", "First chamber", "Second chamber", "President"]
# The research lead's mapping of H.R. 7008's record to the six steps: one (state, words) pair per step, in order. The
# state is done, now, take, notyet, skipped or stopped; the words are what a screen reader hears for that step, such
# as its date. HR7008_STATUS is the line after "Step n of 6: Name." and HR7008_AS_OF the date of the newest record.
# Round two: the research lead's mapping (section 2, "The six steps for H.R. 7008"), as of the Congressional Record of
# November 5, 2026. Step 2 is a slash: the committee held no hearing on this bill, and its report cites only a hearing held
# before the bill was filed. Step 5 is current: no action in the record ends the bill, so no stopped square.
HR7008_STEPS = [("done", "January 12, 2026"),
                ("skipped", "no hearing on this bill"),
                ("done", "January 14, 2026, 7 to 4"),
                ("done", "the House passed it July 22, 2026, 232 to 198"),
                ("now", "a Senate vote to end debate on taking it up got 53 votes on September 30, 2026, short of the 60 it needed"),
                ("notyet", "")]
HR7008_STATUS = ("A Senate vote to end debate on taking it up got 53 votes on September 30, 2026, short of the 60 it needed, "
                 "and the bill has stayed on the Senate’s calendar since.")
HR7008_EARLIER = ("The committee held no hearing on this bill, so step 2 has a slash, and it voted 7 to 4 on January 14, "
                  "2026, on a version without the photo ID section.")
HR7008_AS_OF = "November 5, 2026"
# Apply 1, B18 under DR-473 (December 10, 2026): the tracker takes the bill's number for its name, and its card's deck
# prints the short title once, as the sponsors' own, with both provisions (DR-98's other parts stand). The research lead
# read the bill's text again on December 10 (fact F4). guide_editor_common's HR7008_TRACKER is no longer used here; its
# HR7008_FIRST still sets Rule 02.25's sentence, which stays as approved.
# The main session's ruling of December 10 on the deck: it stays as precise as the approved card about whom the stock
# limit covers, so the sponsors' title leads into DR-98's own clause (HR7008_BOTH), which fact F4 confirms from section 2
# of the bill: a member of Congress, a spouse or a dependent child.
# Apply 1, FE10-04 with FE13-06: a readable plate's hidden description is one sentence in the accessibility lead's form
# (ruling R7): what the plate holds and the form it takes, with its count, since a screen reader reads the plate's own
# words after it. Six plates of this chapter take one below.
NUM_WORDS = {13: "Thirteen", 14: "Fourteen", 15: "Fifteen", 16: "Sixteen", 17: "Seventeen"}
TRACKER_NAME = "H.R. 7008 Tracker"
TRACKER_DECK = f"The bill, which its sponsors titled the Stop Insider Trading Act, {HR7008_BOTH}."
NBSP = "\u00a0"
STATE_WORDS = {"done": "done", "now": "the bill is here now", "take": "the bill is here now, and you can take part",
               "notyet": "not yet", "skipped": "never happened", "stopped": "stopped here"}

# DR-125: the one-standard wording from board A's card A13, approved as written. The build checks each string verbatim.
NONPARTISAN = ("Nonpartisan, for us, means one standard of evidence and one way of describing sources, actors and parties, "
               "applied to everyone. We report each finding as the record shows it. When the record shows one party or official "
               "doing more of something, we say so, name who acted and size the claim to its evidence grade. No piece adds, "
               "softens or drops a finding to make the sides look even.")
# The hinge paragraph opens the hinge figure, so chapter 01's opening keeps the contract's two paragraphs (who we are,
# and what nonpartisan means, DR-125).
HINGE_LEAD = ("The ampersand in our name is the hinge, the joint a door swings on. It joins a promise to the action that keeps it, "
              "so every piece explains and tracks a decision, then turns to the people who make it and the step a reader can take. "
              "Chapter 04 draws the hinge and sets its rules.")
RULE_11_ADDED = ("When the record shows one party using a mechanism more, report it that way, with the counts, as Rule 01.13 "
                 "asks, and add no case to even the count.")
# DR-132 (Q4 on the changes board, November 8, 2026): the creative director's recast replaces A13's reason. The build checks
# it verbatim and fails if the old first sentence returns anywhere in chapters 01 and 02.
RULE_11_WHY = ("A case from each party, told the same way, puts a mechanism that both parties use in front of the reader. "
               "Where the record shows one side doing more, the finding stands as the record shows it.")
RULE_11_WHY_OLD = "Where both parties use a mechanism, a case from each, told the same way, puts the mechanism in front of the"

ATLAS = "Oath & Action’s systems atlas, Who Do They Answer To?"

SRC_STOCK_SURVEY = ("Source: Program for Public Consultation, University of Maryland, survey of 2,625 registered voters, "
                    "fielded May 19 to 30, 2023, United States, as recorded in " + ATLAS + ", snapshot of October 15, 2026. "
                    "The survey asked about a ban in general and names no bill.")
SRC_STOCK_VOTES = ("Sources: Library of Congress, bill status for H.R. 7008, 119th Congress, updated October 1, 2026, via "
                   "govinfo.gov; U.S. House of Representatives, Committee on House Administration, H. Rept. 119-479, February 3, "
                   "2026, page 5; Office of the Clerk, Roll Call 280, passage of H.R. 7008, July 22, 2026; Congressional Record, "
                   "Senate, August 6, 2026, page S4494, and Vote 253, cloture on the motion to proceed to H.R. 7008, September "
                   "30, 2026, page S5199; United States. Retrieved November 7, 2026. The committee’s report names a November 19, "
                   "2025 hearing on the Stop Trading on Congressional Knowledge Act of 2012, held before the bill was filed, as "
                   "the one used to develop the bill. The Congressional Record shows no later "
                   "action through November 5, 2026. Ending debate needs three-fifths of the Senate, 60 votes.")
SRC_INITIATIVE = ("Source: Ballotpedia, a secondary source, States with initiative or referendum, statewide citizen-initiated "
                  "measures as described on November 6, 2026, 50 states and DC. Retrieved November 6, 2026. Mississippi’s "
                  "process cannot be used after a May 14, 2021 state supreme court ruling. Florida’s citizens may propose only "
                  "constitutional amendments, which need 60 percent of the vote. Illinois’s citizens may propose only "
                  "amendments on the legislature’s structure and procedure.")
SRC_FEC = ("Source: Federal Election Commission, Official 2024 Presidential General Election Results, compiled from state "
           "election offices, November 2024, 50 states and DC. Retrieved November 6, 2026.")
SRC_R4A = ("Sources: Texas Legislature, H.B. 4, 89th Legislature, second called session, bill history, August 2025; "
           "California Secretary of State, Statement of Vote, Proposition 50, November 4, 2025; Tangipa v. Newsom, U.S. "
           "District Court for the Central District of California, order of January 14, 2026; Texas and California. "
           "Oath & Action’s systems atlas, Loop R4a, case record, snapshot of October 15, 2026. Retrieved November 6, 2026. "
           "The five-seat aims are each side’s stated goals; these lines do not measure the seats either map produced.")
# CD-N13: the failure plate drops California, so it prints the Texas sources alone, as a piece that dropped California would.
SRC_R4A_TX = ("Sources: Texas Legislature, H.B. 4, 89th Legislature, second called session, bill history, August 2025; Texas. "
              "Oath & Action’s systems atlas, Loop R4a, case record, snapshot of October 15, 2026. Retrieved November 6, 2026. "
              "The five-seat aim is the majority’s stated goal; this line does not measure the seats the map produced.")
# BE-02, DR-149, DR-187: the count of the loop's 2025 and 2026 maps by the party that led each body, from the research lead's
# stage B notes, section 3, and round 2 notes, section 5. The plate counts maps passed (DR-187). The number lives in R4A_SCOPE's
# first two sentences and the correct caption.
# Round 3 (PP-S12): Virginia's sentence names the statewide vote by voters, as the Department of Elections' May 8, 2026
# release names it (research round 2, section 4).
R4A_SCOPE = ("Our systems atlas records eight new congressional maps passed between censuses in 2025 and 2026. "
             # Apply 1, FE11-09 (b), in the research lead's fuller form: redraws of 2023 and 2024 sit outside the count too
             "The count starts in January 2025, so the maps each state passed after the 2020 census, and any redrawn "
             "through 2024, sit outside it. "
             "Republican-led legislatures or commissions passed seven, and California’s Democratic-led legislature passed "
             "one, which voters approved. Missouri’s voters rejected their state’s map, one of the seven, on November 3, "
             "2026, according to unofficial returns. Virginia’s Democratic-led legislature sought a ninth through a "
             "constitutional amendment, and the state’s supreme court voided the statewide vote of April 21, 2026, in which "
             "voters approved it.")
# Round 3 (CD-S14, CA-S15): the count's source line keeps H04's order and its one qualification, each source stands on its
# own line, and the method, Ohio, Missouri and Utah move to a note headed "How we counted", every fact kept (DR-187).
SRC_R4A_COUNT = ("Source for the count: Oath & Action’s systems atlas, Who Do They Answer To?, its records for Loop R4a and its "
                 "log of rule changes, snapshot of October 15, 2026; congressional maps passed between censuses, January 2025 to "
                 "October 2026; United States. Retrieved November 10, 2026. The count measures maps passed and says nothing "
                 "about the seats they moved.")
# Missouri's figures are unofficial until the state certifies them; swap in the certified statement, here and in
# R4A_HOW, before Phase 5. The research lead read the county page on November 10, 2026 (round 2 notes, section 1).
SRC_R4A_MO = ("Source for Missouri’s figures: St. Charles County, Missouri, “Voters Turn Out for 2026 Midterm Election in "
              "St. Charles County”, sccmo.org, November 4, 2026; unofficial statewide returns for Proposition A, November 3, "
              "2026; Missouri. Retrieved November 10, 2026.")
R4A_HOW_HEAD = "How we counted"
R4A_HOW = ("We counted each map by the party that led the legislature or commission when it passed, from each body’s own "
           "member lists and minutes. Ohio’s redistricting commission, five Republicans and two Democrats, adopted its map 7 "
           "to 0 on October 31, 2025, the deadline the state constitution set, and the constitution required at least two "
           "votes from each party’s members. Missouri’s vote came after the snapshot. Its returns, 1,273,815 no and 785,969 "
           "yes, stay unofficial until the state certifies the count, after local election authorities file theirs by "
           "November 17, 2026. A law sent to Missouri’s voters takes effect only if they approve it, so the state keeps its "
           "2022 districts. A court adopted Utah’s map, so the count leaves it out.")
SRC_PAY = ("Sources: Anna M. Stansbury and Lawrence H. Summers, Harvard University, “Productivity and Pay: Is the Link "
           "Broken?”, National Bureau of Economic Research Working Paper 24165, December 2017, 1973 to 2016, United States; "
           "Economic Policy Institute, “The Productivity-Pay Gap”, 1979 to 2026, United States. Retrieved November 6, 2026. "
           # Apply 1, FE11-17: the kind of each source; the institute's own history gives its founding (research notes, F2)
           "The first is a working paper by university economists, and the second is an analysis by a think tank that "
           "labor unions helped found. "
           "The two differ in the price index they use and in how they count benefits; our systems atlas grades the "
           "connection plausible and contested.")
SRC_MINWAGE = ("Source: U.S. Department of Labor, Wage and Hour Division, State Minimum Wage Laws, updated July 1, 2026, "
               "Ohio and Pennsylvania, as recorded in " + ATLAS + ", snapshot of October 15, 2026. Ohio’s yearly rate "
               "applies to employers with annual gross receipts of $405,000 or more.")
# Round 3 (BE-S8): the two atlas lines that named no date take the snapshot's, as every other atlas line in the chapter does.
SRC_CLOTURE = "Source: " + ATLAS + ", glossary entry “Cloture”, snapshot of October 15, 2026."
# DR-238 (board 1, November 12, 2026): the guide shows the research lead's 1,200 px wide renditions, since the plates show
# each photograph at 600 px wide at most. The 1,920 px originals beside them stay the source, each with its record.
PHOTO_PARKS = "work/build/assets/photography/20261112_Photo-Rule-01-6-Rosa-Parks-Lying-In-Honor-Capitol-Rotunda-2005-1200-Wide.jpg"
PHOTO_ZIANNO = "work/build/assets/photography/20261112_Photo-Rule-01-8-Corps-Of-Engineers-Public-Meeting-Lake-Isabella-2014-Zianno-1200-Wide.jpg"
# Chat 10 (P4-5): the names the page's one copy of each answers to (work/build/scripts/phase-4/guide_photos.py, PHOTOS)
PHOTO_NAME = {PHOTO_PARKS: "rotunda-2005", PHOTO_ZIANNO: "lake-isabella-2014"}
CAP_PARKS = ("Members of the public file past the casket of Rosa Parks, the civil rights pioneer, as she lies in honor in the "
             "Rotunda of the U.S. Capitol, Washington, D.C., October 2005. Photograph: Architect of the Capitol.")
CAP_ZIANNO = ("Paul Zianno, chief of civil works acquisition and management for the U.S. Army Corps of Engineers Sacramento "
              "District, explains the Isabella Lake Dam safety project’s land purchases to residents at a public meeting in "
              "Lake Isabella, California, March 27, 2014. Photograph: John Prettyman, U.S. Army.")
SRC_ELECTRIC = "From " + ATLAS + ", the everyday answer to “Why is my electric bill going up?”, snapshot of October 15, 2026."


# ---------------------------------------------------------------------------------------------------------------
# Pieces, one per pillar, at the width of a phone's text column (340 px, phone floor)
# ---------------------------------------------------------------------------------------------------------------
def piece_explain():
    return f'''<div class="pc">
{kicker("Explainer", "Utility rates")}
<p class="hl">Why is my electric bill going up?</p>
<p class="dek">A regulator or a board approves your rate.</p>
<div class="blk"><p class="lab">Who decides</p><p>For an investor-owned utility, your state’s public utility commission sets rates in a rate case, its formal review of the utility’s request. For public power and cooperatives, a city council, a utility board or a co-op board does.</p></div>
{hinge()}
<p class="wycd">What you can do</p>
<p class="step">Find your utility’s name on your bill. Then look up its open rate case, your state commission’s formal review of what the utility may charge, and note the dates to comment.</p>
<span class="ask" data-red="working" data-red-job="ask">Find your rate case</span>
<p class="by">{e(SRC_ELECTRIC)}</p>
</div>'''


HR7008_VOTES = ("The House passed it 232 to 198 on July 22, 2026. On September 30, 2026, a Senate vote to end debate on "
                "taking it up got 53 votes, short of the 60 it needed.")


def ch11():
    """Chapter 11's tracker module, apply_systems_ch11.py, read as it stands: its marks, step names and status words draw
    this card, so the card matches Rules 11.2 to 11.7 (24 px circles on a story card) with no marks of its own."""
    import importlib.util
    import sys
    from pathlib import Path
    if "apply_systems_ch11" not in sys.modules:
        here = Path(__file__).resolve().parent
        spec = importlib.util.spec_from_file_location("apply_systems_ch11", here / "apply_systems_ch11.py")
        mod = importlib.util.module_from_spec(spec)
        sys.modules["apply_systems_ch11"] = mod
        spec.loader.exec_module(mod)
    return sys.modules["apply_systems_ch11"]


# Chapter 11's story card geometry (Rules 11.5 and 11.7): a 324 px row, one sixth to each step, starting at the text
# edge, so the first circle sits 15 px in. Where the card's column is narrower than 324 px (screens under 24.25em, 388
# px), the same marks draw across 288 px, so the numbers never scale under 13 px.
STEPS_ROW, STEPS_ROW_NARROW = 324, 288


def track_css():
    """The marks' colors for Newsprint and chapter 11's mark classes, as its story card sets them."""
    m = ch11()
    T = m.C.Tokens(m.C.TOKENS_JSON, m.C.TOKENS_CSS)
    ctx = m.B.Ctx(T, {}, "final")
    return (".ed{" + m.mark_vars(ctx, "n") + "}" + m.MARK_CSS
            + m.piece_css(ctx, "n", "s").split(m.MARK_CSS, 1)[1]   # the story card's status words and key, as chapter 11 sets them
            + ".ed .mkw{justify-content:flex-start}.ed .mkw.nw{display:none}"
            # chapter 11's spacing, restated over this plate's paragraph reset (.ed p{margin:0})
            ".ed .pc .st{margin-top:8px}.ed .pc .key .kh{margin:12px 0 6px}.ed .pc .key .kh:first-child{margin-top:0}"
            "@media (max-width:24.24em){.ed .mkw.wd{display:none}.ed .mkw.nw{display:flex}}")


def track_steps():
    """The six numbered steps of H.R. 7008's tracker, drawn by chapter 11's steps_svg() at its story card size, with a
    list a screen reader hears, a key of the six names and chapter 11's status words. Empty until HR7008_STEPS is set."""
    if not HR7008_STEPS:
        return ""
    m = ch11()
    if len(HR7008_STEPS) != 6:
        raise SystemExit("HR7008_STEPS needs one entry per step, six in all")
    states = [st for st, _ in HR7008_STEPS]
    if m.names("federal") != STEPS_FEDERAL:
        raise SystemExit("chapter 11's federal step names differ from this chapter's")
    sr = "".join(f"<li>Step {i + 1}, {STEPS_FEDERAL[i]}: {STATE_WORDS[st]}{', ' + e(w) if w else ''}.</li>"
                 for i, (st, w) in enumerate(HR7008_STEPS))
    status = m.status_words(dict(states=states, kind="federal"))
    earlier = f'<p class="st">{e(HR7008_EARLIER)}</p>' if HR7008_EARLIER else ""
    shown = tuple(st for st in m.STATE_ORDER if st in states)
    return (f'<div class="trk"><div class="mkw wd">{m.steps_svg(states, STEPS_ROW, 24)}</div>'
            f'<div class="mkw nw">{m.steps_svg(states, STEPS_ROW_NARROW, 24)}</div><ol class="vh">{sr}</ol>'
            f'<p class="st"><b>{e(status)}</b> {e(HR7008_STATUS or HR7008_VOTES)}</p>{earlier}'
            f'<div aria-hidden="true">{m.key(STEPS_FEDERAL, show=shown)}</div></div>')


def piece_track():
    """The Track piece: H.R. 7008's tracker as a story card, with both provisions at first mention (DR-98, DR-473).
    The card's words hold now; the numbered steps arrive with the research lead's mapping (round two)."""
    votes = "" if HR7008_STEPS else f'<p class="st">{e(HR7008_VOTES)}</p>'
    return f'''<div class="pc">
{kicker("Tracker", "Congress")}
<p class="hl">{e(TRACKER_NAME)}</p>
<p class="dek">{e(TRACKER_DECK)}</p>
<p class="lab asof">{e(("As of " + HR7008_AS_OF).replace(" ", NBSP))}</p>
{track_steps()}{votes}
{hinge()}
<p class="wycd">What you can do</p>
<p class="step">Get an email the day the Senate schedules its next vote on the bill.</p>
<span class="ask" data-red="working" data-red-job="ask">Follow this bill</span>
<p class="by">{e(SRC_STOCK_VOTES)}</p>
</div>'''


def piece_connect():
    return f'''<div class="pc">
{kicker("Guide", "Field Notes", illus=True)}
<p class="hl">Who answers for the repair on your street?</p>
<p class="dek">Alder County’s public works department schedules street repairs, and the Board of Supervisors sets its road budget each spring.</p>
<div class="blk"><p class="lab">What to say in 90 seconds</p><p>Give the street and the date you reported the damage. Then ask the board when the repair is scheduled and what it will cost.</p></div>
{hinge()}
<p class="wycd">What you can do</p>
<p class="step">Find your supervisor, then speak at the board’s public comment period, 6 p.m. Tuesday, April 13, 2027.</p>
<span class="ask" data-red="working" data-red-job="ask">Find your supervisor</span>
</div>'''


def piece_act():
    return f'''<div class="pc">
{kicker("Act · How to take part", illus=True)}
<p class="hl">Alder County votes on backyard cottages March 9. Send a comment by March 3 or speak at the meeting.</p>
<div class="blk"><p class="lab">Who decides</p><p>Five county supervisors decide, and three votes pass the change.</p></div>
{hinge()}
<p class="wycd">What you can do</p>
<p class="step">Send a written comment by 5 p.m. Wednesday, March 3, 2027.</p>
<span class="ask" data-red="working" data-red-job="ask">Send a comment</span>
</div>'''


STAGES = f"""
.ed .trk{{margin:4px 0 0}}
.ed .mkw{{display:flex;justify-content:center}}
.ed .mk{{max-width:100%;height:auto}}
.ed .asof{{margin:4px 0 8px}}
.ed .vh{{position:absolute;width:1px;height:1px;margin:0;padding:0;overflow:hidden;clip-path:inset(50%);white-space:nowrap}}
.sp-flow{{padding-left:0;padding-right:0}}
.ed .grid4{{display:flex;flex-wrap:wrap;gap:40px 24px;align-items:flex-start}}
.ed .grid4>div{{width:340px;max-width:100%}}
.ed .grid4 .pl{{{fx('h4')};margin:0 0 6px}}
"""


# ---------------------------------------------------------------------------------------------------------------
# The two Act kinds as phone pages, 360 px wide (phone floor)
# ---------------------------------------------------------------------------------------------------------------
def process_piece(fail=False):
    ask = "Tell the supervisors to vote yes" if fail else "Send a comment"
    sides = ('<div class="sec"><p class="lab">Why it matters</p><p>More homes would ease rents across the county, and the '
             'change costs taxpayers nothing.</p></div>') if fail else (
        '<div class="sec"><p class="lab">What each side has said</p><div class="two">'
        '<p><b>Supporters</b> said more homes would ease rents.</p>'
        '<p><b>Opponents</b> said sewers were sized for fewer homes.</p></div></div>')
    step2 = "" if fail else '<p class="step">Or speak for two minutes at 6 p.m. Tuesday, March 9, 2027, in the board’s chamber.</p>'
    track = "" if fail else '<p class="foot">Follow the vote on the Backyard Cottages Tracker.</p>'
    return f'''<div class="art">
{kicker("Act · How to take part", illus=True)}
<p class="hl">Alder County votes on backyard cottages March 9. Send a comment by March 3 or speak at the meeting.</p>
<p class="dek">The Board of Supervisors will decide whether homeowners may build one small cottage behind a house, which the zoning code calls an accessory dwelling unit.</p>
<div class="sec"><p class="lab">Who decides</p><p>Five county supervisors decide, and three votes pass the change.</p></div>
{sides}
{hinge()}
<p class="wycd">What you can do</p>
<p class="step">Send a written comment by 5 p.m. Wednesday, March 3, 2027.</p>
{step2}
<span class="ask" data-red="working" data-red-job="ask">{e(ask)}</span>
{track}
</div>'''


def position_piece(fail=False):
    kick = kicker("Act", illus=True) if fail else kicker("Our position", "Committee votes", illus=True)
    against = "" if fail else (
        '<div class="sec"><p class="lab">The strongest case against</p><p>Committee chairs in both parties say posting every '
        'procedural vote would discourage early compromise and need new clerk staff. Sources: committee testimony, February '
        '2027; the clerk’s estimate.</p></div>'
        '<div class="sec"><p class="lab">What we don’t know</p><p>Whether faster posting changes how members vote.</p></div>')
    disc = "" if fail else ('<div class="disc"><p class="lab">Who decided</p><p>Our editorial board decided this position on '
                            'February 26, 2027. No funder has a stake in S. 214 or saw this piece before it ran. '
                            '<span class="bio">Read the bios of the board members who decided.</span></p></div>')
    foot = ('<p class="foot"><span class="pos">Our position</span> Decided by the editorial board.</p>' if fail else
            '<p class="foot">Our explainer on S. 214 sets out the main arguments on each side. Every position we take is listed in our position log.</p>')
    return f'''<div class="art">
{kick}
<p class="hl">State senate committees should post every vote within two days.</p>
<p class="dek">We support S. 214, which would require it.</p>
<div class="sec"><p class="lab">What the record shows</p><p>Documented: 14 of 20 committees posted no roll calls last session. Source: the senate clerk’s journal, 2026.</p></div>
{against}
{hinge()}
{disc}
<span class="ask" data-red="working" data-red-job="ask">Ask your senator to vote yes</span>
{foot}
</div>'''


# ---------------------------------------------------------------------------------------------------------------
# Charts and maps
# ---------------------------------------------------------------------------------------------------------------
CHART = f"""
.ed.vote{{max-width:600px}}
.ed .ct{{{fx('h4')};margin:0 0 4px;max-width:34ch;text-wrap:balance}}
.ed .cm{{{fx('caption')};color:var(--oa-color-text-secondary);margin:0 0 12px}}
.ed .bchart{{display:grid;gap:10px;margin:0}}
.ed .bar{{display:grid;grid-template-columns:7.5rem minmax(0,1fr);gap:10px;align-items:center}}
.ed .bar .nm{{{fx('body-small')}}}
.ed .bar .tr{{position:relative;height:28px}}
.ed .bar .f{{display:flex;align-items:center;justify-content:flex-end;height:28px;padding-right:8px;{fx('body-small', weight='700')};font-variant-numeric:tabular-nums}}
.ed .f.ink{{background:var(--oa-chart-color-party-mark);color:var(--oa-color-surface-newsprint)}}
.ed .f.red{{background:var(--oa-color-palette-pillar-red);color:var(--oa-color-palette-charcoal)}}
.ed .f.blue{{background:var(--oa-color-palette-prussian);color:var(--oa-color-palette-white)}}
.ed .key{{display:flex;flex-wrap:wrap;gap:6px 18px;margin:0 0 10px;{fx('body-small')}}}
.ed .sw{{display:inline-block;width:14px;height:14px;vertical-align:-2px;margin-right:6px}}
.ed .sw.red{{background:var(--oa-color-palette-pillar-red)}}.ed .sw.blue{{background:var(--oa-color-palette-prussian)}}
"""


def bars(rows, title, measure, src, names=True, key=None, head="", fail=False, after=""):
    out = [f'<div class="ed vote">{dnp() if fail else ""}{head}<p class="ct">{e(title)}</p><p class="cm">{e(measure)}</p>']
    if key:
        out.append('<p class="key">' + "".join(f'<span><span class="sw {c}"></span>{e(t)}</span>' for c, t in key) + "</p>")
    out.append('<div class="bchart">')
    for name, val, cls, vmax in rows:
        lab = e(name) if names else '<span aria-hidden="true"></span>'
        red = ' data-red="failure"' if cls == "red" else ""
        out.append(f'<div class="bar"><span class="nm">{lab}</span><span class="tr"><span class="f {cls}" style="width:{val / vmax * 100:.1f}%"'
                   f'{red}>{e(val)}{"%" if vmax == 100 else ""}</span></span></div>')
    out.append("</div>" + after + (f'<p class="src">{e(src)}</p>' if src else "") + "</div>")
    return "".join(out)


def tile_map(mode):
    """mode 'rule': states with a working citizen initiative; mode 'winner': the failure, colored by 2024 winner."""
    tiles = load(TILE_GRID)
    data = load(CHART_DATA)["datasets"]
    init = {r["code"]: r for r in data["initiative-states"]["rows"]}
    pres = {r["code"]: r for r in data["presidential-shift-by-state"]["rows"]}
    S, G = 24, 2  # 312 px across, so the map stays at true size inside a 360 px phone's frame
    w, h = 12 * S + 11 * G, 8 * S + 7 * G
    cells = []
    counts = {"work": 0, "paper": 0, "none": 0, "rep": 0, "dem": 0}
    for t in tiles:
        x, y = t["col"] * (S + G), t["row"] * (S + G)
        c = t["code"]
        if mode == "rule":
            r = init[c]
            if r.get("citizen_initiative") == 1.0 and (r.get("initiative_usable") == 1.0 or c == "DC"):
                kind, fill, ink = "work", "var(--oa-color-data-emphasis)", "var(--oa-color-surface-newsprint)"
            elif r.get("citizen_initiative") == 1.0:
                kind, fill, ink = "paper", "url(#hatch)", "var(--oa-color-text-primary)"
            else:
                kind, fill, ink = "none", "var(--oa-color-surface-newsprint)", "var(--oa-color-text-primary)"
            if c != "DC":
                counts[kind] += 1
            red = ""
        else:
            rep = pres[c]["margin_2024"] > 0
            kind = "rep" if rep else "dem"
            counts[kind] += 1
            fill = "var(--oa-color-palette-pillar-red)" if rep else "var(--oa-color-palette-prussian)"
            ink = "var(--oa-color-palette-charcoal)" if rep else "var(--oa-color-palette-white)"
            red = ' data-red="failure"' if rep else ""
        halo = ' stroke="var(--oa-color-surface-newsprint)" stroke-width="4" paint-order="stroke"' if fill == "url(#hatch)" else ""
        cells.append(f'<g><rect x="{x}" y="{y}" width="{S}" height="{S}" fill="{fill}" stroke="var(--oa-color-border-strong)" '
                     f'stroke-width="1"{red}/><text x="{x + S / 2}" y="{y + S / 2 + 4.5}" text-anchor="middle" fill="{ink}" '
                     f'font-size="13" font-weight="700" font-family="var(--oa-font-family-reading)"{halo}>{c}</text></g>')
    defs = ('<defs><pattern id="hatch" width="6" height="6" patternUnits="userSpaceOnUse" patternTransform="rotate(45)">'
            '<rect width="6" height="6" fill="var(--oa-color-surface-newsprint)"/><line x1="0" y1="0" x2="0" y2="6" '
            'stroke="var(--oa-color-data-emphasis)" stroke-width="2.5"/></pattern></defs>')
    svg = (f'<svg viewBox="-1 -1 {w + 2} {h + 2}" width="{w + 2}" height="{h + 2}" aria-hidden="true" focusable="false">'
           f'{defs}{"".join(cells)}</svg>')
    return svg, counts


MAP = f"""
@media (max-width:47.99em){{.sp{{padding-left:8px;padding-right:8px}}}}.ed .mapk{{list-style:none;margin:16px 0 0;padding:0;display:grid;gap:6px;{fx('body-small')};max-width:360px}}
.ed .mapk li{{display:grid;grid-template-columns:22px minmax(0,1fr);gap:8px;align-items:start}}
.ed .mapk svg{{margin-top:3px}}
"""


def key_swatch(fill, red=False):
    r = ' data-red="failure"' if red else ""
    defs = ('<defs><pattern id="hk" width="6" height="6" patternUnits="userSpaceOnUse" patternTransform="rotate(45)"><rect width="6" '
            'height="6" fill="var(--oa-color-surface-newsprint)"/><line x1="0" y1="0" x2="0" y2="6" stroke="var(--oa-color-data-emphasis)" '
            'stroke-width="2.5"/></pattern></defs>') if "#hk" in fill else ""
    return (f'<svg width="16" height="16" viewBox="0 0 16 16" aria-hidden="true" focusable="false">{defs}<rect x=".5" y=".5" '
            f'width="15" height="15" fill="{fill}" stroke="var(--oa-color-border-strong)"{r}/></svg>')


def diverging_key(fail=False):
    steps = [("Down 2 points or more", "down2"), ("Down less than 2", "down1"), ("No change", "flat"),
             ("Up less than 2", "up1"), ("Up 2 points or more", "up2")]
    out = []
    for i, (word, kind) in enumerate(steps, 1):
        if fail:
            fill = ["var(--oa-color-palette-pillar-red)", "var(--oa-color-palette-pillar-red)", "var(--oa-color-surface-newsprint)",
                    "var(--oa-color-palette-prussian)", "var(--oa-color-palette-prussian)"][i - 1]
            red = ' data-red="failure"' if i <= 2 else ""
            sw = (f'<svg width="56" height="40" viewBox="0 0 56 40" aria-hidden="true" focusable="false"><rect x=".5" y=".5" width="55" '
                  f'height="39" fill="{fill}" stroke="var(--oa-color-border-strong)"{red}/></svg>')
            if i in (2, 4):
                sw = sw.replace(f'fill="{fill}"', f'fill="{fill}" fill-opacity="0.55"')
        else:
            fill = f"var(--oa-chart-color-diverging-fill-step{i})"
            ink = f"var(--oa-chart-color-diverging-label-step{i})"
            if kind == "flat":
                arrow = f'<line x1="20" y1="20" x2="36" y2="20" stroke="{ink}" stroke-width="2.5"/>'
            else:
                up = kind.startswith("up")
                y1, y2 = (28, 12) if up else (12, 28)
                head = (f'<polyline points="22,{17 if up else 23} 28,{y2} 34,{17 if up else 23}" fill="none" stroke="{ink}" '
                        f'stroke-width="2.5" stroke-linejoin="miter"/>')
                arrow = f'<line x1="28" y1="{y1}" x2="28" y2="{y2}" stroke="{ink}" stroke-width="2.5"/>{head}'
                if kind in ("down2", "up2"):
                    arrow = arrow.replace('x1="28"', 'x1="24"', 1).replace('x2="28"', 'x2="24"', 1)
                    arrow += f'<line x1="32" y1="{y1}" x2="32" y2="{y2}" stroke="{ink}" stroke-width="2.5"/>'
            sw = (f'<svg width="56" height="40" viewBox="0 0 56 40" aria-hidden="true" focusable="false"><rect x=".5" y=".5" width="55" '
                  f'height="39" fill="{fill}" stroke="var(--oa-color-border-strong)"/><rect x="14" y="6" width="28" height="28" '
                  f'fill="none" stroke="{ink}" stroke-width="1.5"/>{arrow}</svg>')
        out.append(f'<li>{sw}<span>{e(word)}</span></li>')
    return out


DIV = f"""
.ed .dk{{max-width:600px;list-style:none;margin:0;padding:0;display:flex;flex-wrap:wrap;gap:0}}
.ed .dk li{{display:grid;justify-items:start;gap:6px;width:112px;{fx('body-small')};padding-right:8px}}
"""


# ---------------------------------------------------------------------------------------------------------------
# The chapter's own examples, for the rotation tally and log (Rules 01.9, 01.10, 01.12)
# ---------------------------------------------------------------------------------------------------------------
DOMAINS = {
    "D01": "News, records and public information", "D02": "Elections and representation",
    "D03": "Money, lobbying and influence", "D04": "Congress, agencies and public services",
    "D05": "Checks on power and equal justice", "D06": "Competition and market power",
    "D07": "Work, pay and bargaining power", "D08": "Taxes, wealth and economic security",
    "D09": "Housing, health care and getting ahead", "D10": "Taking part, trust and shared norms",
}
NAMED_STATES = ("Texas", "California", "Ohio", "Pennsylvania")
EXAMPLES = [
    # (example, domain, state, region, level, coalition, illustrative, where)
    ("Who sets your electric rate", "D09", "Every state", "Every region", "State", "No reform shown", False, "Explain piece; Rule 01.13"),
    ("A ban on stock trading by members of Congress, May 2023 survey", "D03", "National", "National", "Federal",
     "Survey majorities of both parties’ voters, for a ban in general", False, "Rules 01.2, 01.20"),
    ("H.R. 7008, the Stop Insider Trading Act", "D03", "National", "National", "Federal",
     "House passage: 218 Republicans, 13 Democrats and one independent; Senate vote to end debate: 53 Republicans", False,
     "Track piece; Rules 01.10, 01.21, 01.24"),
    ("A county road budget", "D04", "Alder County (invented)", "None, invented", "County or city", "No reform shown", True, "Connect piece"),
    ("Backyard cottages", "D09", "Alder County (invented)", "None, invented", "County or city", "Invented", True, "Act piece; Rules 01.8, 01.21, 01.22"),
    ("Posting committee votes, S. 214", "D01", "Unnamed state (invented)", "None, invented", "State", "Invented", True, "Rules 01.1, 01.4, 01.6, 01.21, 01.23"),
    ("Mid-decade map redraws", "D02", "Texas and California", "South and West", "State", "No reform shown", False, "Rule 01.11"),
    ("Citizen initiatives", "D02", "50 states and DC", "Every region", "State", "No reform shown", False, "Rule 01.5"),
    ("Minimum wage floors", "D07", "Ohio and Pennsylvania", "Midwest and Northeast", "State", "No reform shown", False, "Rules 01.10, 01.12"),
    ("Productivity and pay", "D07", "National", "National", "Federal", "No reform shown", False, "Rule 01.16"),
    ("The cloture rule", "D04", "National", "National", "Federal", "No reform shown", False, "Rule 01.17"),
    ("A state overtime rule", "D07", "Unnamed state (invented)", "None, invented", "State", "Invented", True, "Rule 01.15"),
    ("A school bell schedule", "D09", "Unnamed district (invented)", "None, invented", "School district", "Invented", True, "Rule 01.10"),
    ("How property tax rates are set", "D08", "Every state", "Every region", "County or city", "No reform shown", False, "Rule 01.14"),
    ("A bus route hearing", "D04", "Unnamed city (invented)", "None, invented", "County or city", "No reform shown", True, "Rule 01.19"),
    ("Rosa Parks lying in honor at the Capitol", "D10", "Washington, D.C.", "National", "Federal", "No reform shown", False, "Rule 01.6"),
    ("A public meeting on a federal dam project", "D04", "California", "West", "Federal", "No reform shown", False, "Rule 01.8"),
]


def all_examples():
    """The chapter's examples, with the 2020 court example once the research lead's check lets it print (DR-125)."""
    if not UNEVEN:
        return EXAMPLES
    return EXAMPLES + [("Claims of outcome-changing fraud after the 2020 election, in court", UNEVEN["domain"], UNEVEN["state"],
                        UNEVEN["region"], UNEVEN["level"], "No reform shown", False, "After Rule 01.11")]


def tally():
    from collections import Counter
    ex = all_examples()
    n = len(ex)
    dom = Counter(x[1] for x in ex)
    named_states = Counter()
    for x in ex:
        for s in NAMED_STATES:
            if s in x[2]:
                named_states[s] += 1
    return n, dom, named_states


def words(s):
    import re
    return len(re.findall(r"[\w’'.,-]+", s))


SPELL = {1: "one", 2: "two", 3: "three", 4: "four", 5: "five", 6: "six", 7: "seven", 8: "eight", 9: "nine"}


# ---------------------------------------------------------------------------------------------------------------
FC = "Failure case: do not publish. "

# Gate 2 fix pass, CD-S9: a short Specifications block for each of the 14 rules that had none, with what a producer
# checks: the label, the count, the place and the token where one exists. Every value restates the rule's own words.
SPECS01 = {
    "01.7": [{"label": "Kept out", "value": "Party symbols, candidate photographs, campaign merchandise and legible protest slogans"},
             {"label": "As evidence", "value": "A party’s logo only inside a sourced document the piece reproduces, with its credit"}],
    "01.9": [{"label": "One domain", "value": "One example in four at most, counted by the atlas’s ten domains"},
             {"label": "One state", "value": "One example in five at most"},
             {"label": "Unit", "value": "A chapter of this guide, a report or a month of newsletter issues"},
             # DR-387: W6's row and CB-S5 (b)'s row, in the rule paragraph's order
             {"label": "A step", "value": "An example; one example with the post or email it ends when the two share a domain"},
             {"label": "Fewer than four examples", "value": "Each from a different domain"},
             {"label": "Count from", "value": "The rotation log, Rule 01.12"}],
    "01.10": [{"label": "Levels", "value": "Federal; state; county or city; school district"},
              {"label": "Regions", "value": "Northeast, Midwest, South and West"},
              {"label": "Before it runs", "value": "An example at each level and from each region, counted in the log"}],
    "01.11": [{"label": "Cases", "value": "One documented case from each party whose majorities use the mechanism"},
              {"label": "Form", "value": "The same form and the same length, counted in words"},
              {"label": "Counts", "value": "The atlas’s case records for the loop, by the party of the majority, with their source line"},
              {"label": "When one party leads", "value": "The counts as the record gives them, with no case added to even them"}],
    "01.12": [{"label": "Fields", "value": "Example, atlas domain, state, region, level of government, and the coalition behind any reform shown"},
              {"label": "Invented examples", "value": "The Illustrative label beside the example, and “invented” in its state and region fields"},
              {"label": "Review", "value": "Our editors read the log before each chapter, report or series runs"}],
    "01.13": [{"label": "Name", "value": "The office or body that makes the decision"},
              {"label": "A party", "value": "Only for a party-line vote or a record that shows one party doing more, with the count and its source"},
              {"label": "Replace", "value": "“Politicians”, “Washington” and “lawmakers” with the office that holds the decision"}],
    "01.14": [{"label": "Leave out", "value": "“Rigged”, “broken”, “crisis” and “the rule you are angry about”"},
              {"label": "Applies to", "value": "Headlines, questions and calls to act"},
              {"label": "Test", "value": "A supporter of the current rule could ask the same question"}],
    "01.15": [{"label": "Verbs to use", "value": "Propose, debate, vote and pass"},
              {"label": "Leave out", "value": "Fight, battle, front, war and game plan"},
              {"label": "Series names", "value": "As Rule 02.26 spells them, such as Dispatch"}],
    "01.16": [{"label": "When", "value": "Only for a claim graded contested"},
              # DR-336 (board 1, item 8): the Length row gains Dustin's sentence. Its decision codes (DR-37, DR-93) stay
              # out, since no row of the guide prints a decision code and H11's check refuses one in reader text.
              {"label": "Length", "value": "The same number of words in each reading. Readings quoted from a record print "
                                           "at the length the record holds; readings we write run the same length"},
              {"label": "Form", "value": "The same verbs, type and labels, and each holder named by role and affiliation"},
              {"label": "Layout", "value": "Two columns side by side, stacking on a phone"}],
    "01.17": [{"label": "Test", "value": "A supporter of the rule would accept every word of the description"},
              {"label": "Definitions", "value": "The atlas glossary’s wording, where it has an entry"},
              {"label": "Arguments", "value": "Only in a piece labeled “Our position”, Rule 01.23"}],
    "01.18": [{"label": "Both halves", "value": "One ink and one size, in Inter Tight 800", "token": "oa.font.family.display"},
              # Apply 3b (C6, DR-497; the editor's N12, approved by name, DR-508)
              {"label": "Ampersand", "value": "B from its master for the size, in the view’s working red; in H3 and smaller on Newsprint, in the headline’s ink (Rule 04.3)", "token": "oa.color.palette.pillarRed"},
              {"label": "When the red is spent", "value": "The ampersand takes the headline’s ink, as Rule 04.3 sets"}],
    "01.19": [{"label": "Join", "value": "A rule or a place both groups share, named in the headline"},
              {"label": "Order", "value": "Swapped from one piece to the next, and logged"}],
    "01.20": [{"label": "Names", "value": "Left, right or a party’s name, only at a point where the sides agree"},
              {"label": "Join", "value": "What they agree on, as Rule 01.19 asks"},
              {"label": "Source", "value": "The vote, the sponsor list or the survey that shows the agreement, cited in the deck"}],
    "01.24": [{"label": "Name", "value": "Its subject and its kind, such as Child Care Rules Tracker, signed by Oath & Action"},
              {"label": "Ampersand", "value": "Only in Oath & Action; a partner’s ampersand becomes “and” in our copy"},
              {"label": "Named as a question", "value": "The atlas alone, Who Do They Answer To?"},
              {"label": "Check", "value": "Against Rule 01.15’s war and sports words"}],
}


def build(book):
    """Write chapter 01's specimens into the book and return the chapter dictionary."""
    A = lambda sid, body, **kw: book.add(sid, body, chapter="01", **kw)
    rules = []

    # --- extras before Rule 01.1 -----------------------------------------------------------------------------
    words_key = [
        ("Locked lines", "Our four brand lines whose wording never changes: the tagline, the mission, the reader promise and "
                         "the editorial commitment.", "#rule-02-23", "Rule 02.23"),
        ("Pillars", "Explain, Track, Connect and Act, the four jobs our work does, always in that order. Each pillar has an "
                    "icon, set with its word beside it.", None, None),
        ("The seven colors", "Newsprint, a warm off-white, is our page, and Charcoal carries the words. Pillar Red marks one "
                             "thing in each view. Prussian, our dark blue, Stone, a mid gray, Verdigris, a muted green, and "
                             "White support the rest.", "#color", "Chapter 05"),
        ("View", "One screen, card, slide or printed page.", "#rule-04-2", "Rule 04.2"),
        ("Working red", "The one red a view may spend, on an error the reader must fix, the step they can take now or the "
                        "point the headline names, in that order.", "#rule-05-3", "Rule 05.3"),
        ("Signature red", "The red inside our marks and icons, such as the wordmark’s ampersand and the lockmark’s lever. It "
                          "never counts as a view’s working red.", "#rule-05-3", "Rule 05.3"),
        ("Token", "A named color, size or type setting in our code, such as --oa-color-text-primary-on-newsprint. Builders "
                  "use the name, and writers can skip the Tokens lines.", None, None),
        ("Kicker", "The short line above a headline that says what kind of piece it is.", "#rule-01-21", "Rule 01.21"),
        ("Deck", "The line under a headline that says what the piece covers.", None, None),
        ("Hinge headline", "A headline that joins a rule to what it produces with our ampersand, as in “The zoning code "
                           "& the rent.”", "#rule-02-27", "Rule 02.27"),
        ("Hinge divider", "A hairline broken by our ampersand, set where a piece turns from how a decision is made to what "
                          "you can do.", "#rule-04-4", "Rule 04.4"),
        ("Lockup", "Our name and marks set together in one fixed arrangement.", "#identity", "Chapter 03"),
        ("Our systems atlas", "Who Do They Answer To?, our map of who makes public decisions and what shapes them. A loop "
                              "in it is a chain of causes that returns to where it started, and its ten domains sort "
                              "every issue by subject, such as elections and representation.", None, None),
        ("Evidence grade", "How sure a claim is: documented, well supported, plausible, contested or hypothesis.",
         "#s-02-22-correct--h08", "House rule H08"),
        ("Illustrative", "Our label for anything invented for an example, such as a person, a quote, a place or a figure.",
         "#s-02-22-correct--h03", "House rule H03"),
    ]
    WCSS = (f".ed .wk{{display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,19rem),1fr));gap:0 32px;margin:0}}"
            f".ed .wk div{{border-top:1px solid var(--oa-color-border-hairline);padding:10px 0 12px}}"
            f".ed .wk dt{{{fx('body', weight='700')}}}.ed .wk dd{{margin:2px 0 0;{fx('body-small')}}}"
            f".ed .wk code{{font-size:inherit;overflow-wrap:anywhere}}.ed .wk a{{color:inherit;text-underline-offset:3px}}")
    wk = "".join(f'<div><dt>{e(t)}</dt><dd>{e(d).replace("--oa-color-text-primary-on-newsprint", "<code>--oa-color-text-primary-on-newsprint</code>")}'
                 + (f' <a href="{h}">{e(lk)}</a>' if h else "") + "</dd></div>" for t, d, h, lk in words_key)
    A("s-01-words", f'<div class="ed"><dl class="wk">{wk}</dl></div>', css=(BASE, WCSS), rule=None, readable=True,
      label="Words this guide uses",
      alt=(f"{NUM_WORDS[len(words_key)]} words this guide uses, as a list of terms with their meanings, most with a link to the rule or "
             "chapter that sets them."),
       notes="CP-M2, RP-S7: the guide's vocabulary before chapter 01 uses it. Token is defined here for the first time. "
            "The atlas glossary's own wording for a feedback loop: a chain of causes that returns to its starting variable.")

    rows = [("Mission", LOCKED["mission"], ("understand", "improve"), "understand", "improve"),
            ("Reader promise", LOCKED["promise"], ("We explain how a decision is made", "give you a practical way to take part."),
             "we explain the decision", "you get a way to take part"),
            ("Editorial commitment", LOCKED["commitment"], ("Clarity is our duty.", "Action is our promise."), "clarity, our duty", "action, our promise"),
            ("Pillars", "Explain → Track → Connect → Act", ("Explain → Track", "Connect → Act"), "Explain, Track", "Connect, Act")]

    def split_line(line, halves):
        a, b = halves
        i, j = line.index(a), line.index(b)
        return e(line[:i]) + f'<b class="cm1">{e(a)}</b>' + e(line[i + len(a):j]) + f'<span class="ac1">{e(b)}</span>' + e(line[j + len(b):])

    trs = "".join(f'<tr><th scope="row">{e(r)}<br><span class="ll">{"“" if r != "Pillars" else ""}{split_line(l, h)}{"”" if r != "Pillars" else ""}</span></th>'
                  f'<td data-k="Commitment">{e(c)}</td><td data-k="Action">{e(a)}</td></tr>' for r, l, h, c, a in rows)
    trs += (f'<tr><th scope="row">Tagline<br><span class="ll">{e(q(LOCKED["tagline"]))}</span></th>'
            f'<td colspan="2">It names the result when the hinge has turned and the loop closes: officials who answer to the people they serve.</td></tr>')
    A("s-01-hinge-lines", f'<div class="ed hl"><p class="hlead">{e(HINGE_LEAD)}</p><table class="stack"><thead><tr><th scope="col">Locked line, exact</th><th scope="col">The commitment</th>'
      f'<th scope="col">The action</th></tr></thead><tbody>{trs}</tbody></table></div>',
      rule=None, readable=True, label="The hinge in the locked lines",
      css=(BASE, f".ed.hl .cm1{{font-weight:700}}"
                 f".ed.hl th[scope=row]{{min-width:18rem;{fx('body-small', weight='700')}}}.ed.hl .ll{{display:block;{fx('body')};margin-top:4px}}"
                 f".ed.hl .hlead{{{fx('body')};max-width:64ch;margin:0 0 20px}}"),
      alt=("A paragraph on the hinge, then a table of five rows that shows where each locked line and the pillar order turn "
             "from commitment to action."),
         notes="From the brand strategy, section 1, approved at Gate 1 (S1). The hinge drawing is chapter 04's. The lead paragraph was the "
            "opening's second paragraph until the apply pass; it moved here so the opening keeps the content contract's two paragraphs "
            "once A13's paragraph on what nonpartisan means joined it (DR-125).")

    pillars = [
        ("01", "Explain", "Make the rules and their effects understandable.",
         ["Explainers, in the Reform 101 and The Oath series", "The atlas’s 16 question-first pathways, such as “Why did my rent go up?”",
          "Reports", "The weekly briefing newsletter", "Glossaries and primers"]),
        ("02", "Track", "Follow the decision and keep its record within reach.",
         ["Trackers, each named for its subject and dated “as of”", "Two series, Dispatch and The Public Record",
          "The atlas Register, the record-by-record view of each claim"]),
        ("03", "Connect", "Help people reach the office that decides and the evidence it decides on.",
         ["Guides and call scripts", "The Field Notes series", "The atlas’s view of who can act on each issue"]),
        ("04", "Act", "Give the reader a useful next step.",
         ["Act pieces, in two kinds: How to take part, and Our position", "Case studies, in the Proof It Works series",
          "The closing step on every explainer, tracker, report and newsletter issue"]),
    ]
    cards = "".join(f'<div class="pcol"><p class="pn">{n}</p><p class="pname">{e(p)}</p><p class="pjob">{e(j)}</p>'
                    f'<p class="lab">Products</p><ul>{"".join(f"<li>{e(x)}</li>" for x in prods)}</ul></div>'
                    for n, p, j, prods in pillars)
    PCSS = (f".ed .pills{{display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,290px),1fr));gap:28px 28px;margin:28px 0 0}}"
            f".ed .pcol{{border-top:2px solid var(--oa-color-border-strong);padding-top:10px}}"
            f".ed .pn{{{fx('label')};font-variant-numeric:tabular-nums;color:var(--oa-color-text-secondary);margin:0 0 6px}}"
            + flow(".ed .pname", "h3") + f".ed .pname{{margin:0 0 10px}}"
            f".ed .pjob{{{fx('body')};margin:0 0 14px}}"
            f".ed .pcol ul{{margin:0;padding-left:1.1em;{fx('body-small')}}}.ed .pcol li{{margin:0 0 6px}}"
            f".ed .prow-box+.prow-box,.ed .pills+.prow-box{{margin-top:32px}}.ed .prow-box .lab{{margin:0 0 12px}}"
            f".ed .prow-box{{border-top:1px solid var(--oa-color-border-hairline);padding-top:12px}}")
    A("s-01-pillars", f'<div class="ed"><div class="prow-box"><p class="lab">The pillar row</p>{pillar_row(48)}</div>'
                      f'<div class="pills">{cards}</div>'
                      f'<div class="prow-box"><p class="lab">On a page that serves Track, at 48 px</p>'
                      f'{pillar_row(48, current="Track", label="The four pillars, in order, with Track as the current pillar")}</div>'
                      f'<div class="prow-box"><p class="lab">The compact row, on a page that serves Track</p>'
                      f'{pillar_row(24, current="Track", label="The four pillars, in order, with Track as the current pillar")}</div></div>',
      css=(BASE, PCSS, PROW),
      rule=None, readable=True, label="The four pillars, always in this order",
      alt="The pillar row: the four pillar icons at 48 px, each with its word beside it, joined by arrows in order: Explain, an open "
          "book; Track, a route to a magnifier; Connect, two overlapping rings; Act, a finger pressing a round control. "
          "Then each pillar's job and products. 01 Explain: make the rules and their effects understandable. "
          "Explainers in the Reform 101 and The Oath series, the atlas's 16 question-first pathways, reports, the weekly briefing "
          "newsletter, glossaries and primers. 02 Track: follow the decision and keep its record within reach. Trackers, two series, Dispatch and "
          "The Public Record, the atlas Register. 03 Connect: help people reach the office that decides and the evidence it "
          "decides on. Guides and call scripts, the Field Notes series, the atlas's view of who can act. 04 Act: give the reader a "
          "useful next step. Act pieces in two kinds, case studies in the Proof It Works series, and the closing step on every piece. "
          "Then the same row at 48 px on a page that serves Track: the word Track underlined, and Track's icon "
          "with its red parts, the pin and the magnifier's handle. Last, the compact row at 24 px on a page that serves Track: "
          "every icon in one color, and the word Track set bold and underlined.",
      notes="DR-111: the four pillar icons are Civic Line CL-019 Explain, CL-020 Track, CL-021 Connect and CL-022 Act, drawn from the "
            "sprite by the identity designer's step after this build (stage_b_identity_ch01.py, D2-719), with chapter 09's 24 px pattern (DR-179); each word sits beside its icon, "
            "and the current pillar's word is underlined at every size, bold under 48 px. Red as a second sign on the current icon "
            "starts at 48 px, so the 24 px row stays one color. The 48 px row stacks in one column under 48em, with downward arrows, "
            "after the creative director's Board 6 review found the phone row dropping its arrow. Products named as the brand's set, "
            "with no launch dates or status (DR-91). Product placement follows the brand architecture table (strategy section 3, S2); "
            "each series' pillar follows Rule 02.26's series list, and series routes retire (DR-110). Connect's job line is new, "
            "since the V5 census cut its line at 50 characters (DR-123). CP-S8: the series is Dispatch, as Rule 02.26 spells it.")

    A("s-01-pieces", f'''<div class="ed"><div class="grid4">
<div><p class="pl">Explain</p>{piece_explain()}</div>
<div><p class="pl">Track</p>{piece_track()}</div>
<div><p class="pl">Connect</p>{piece_connect()}</div>
<div><p class="pl">Act</p>{piece_act()}</div></div></div>''', css=(BASE, PIECE, STAGES, track_css()),
      rule=None, label="One piece from each pillar, at true size", readable=True,
      alt="Four pieces at a phone's text width, one per pillar, each opening with its kicker, turning at the hinge divider to What "
          "you can do and ending on one red ask button. The Track piece draws H.R. 7008's six numbered steps, and a list beside "
          "the marks says each step in words. Connect and Act are invented and labeled Illustrative.",
      notes="Explain and Track use real atlas copy and records; Connect and Act are invented, each with one Illustrative label at "
            "its head (DR-97). Each card is 340 px wide, the text column of a phone; the plate flows so the cards stack on a "
            "phone, and the caption carries the width (C-S6). H.R. 7008 named and described whole at its first mention (DR-98). "
            "The Track card is a tracker story card, so it takes numbered steps (DR-109) on the six steps with step 6 named "
            "President for a federal bill (DR-128); its step states come from the research lead's mapping in round two, and until "
            "then it prints the two documented votes. Its kicker stays in words: the Civic Line's Congress icon, CL-025, draws a capitol "
            "dome with columns, which Rule 01.6 keeps out of icons. Fix pass: a readable group, so a screen reader reads every "
            "card's text and source line (CA-S8); the Track card on chapter 11's story card form (CA-S3, CD-S1).")

    # --- Group 1: color and party -----------------------------------------------------------------------------
    vote_rows = lambda fail: [("Yes", 6, "ink", 9), ("No", 3, "red" if fail else "ink", 9)]
    vt = "The Government Operations Committee sent S. 214 to the full senate, 6 to 3."
    vm = "Committee vote on S. 214, Tuesday, March 2, 2027."
    vbody = lambda fail: bars(vote_rows(fail), vt, vm, "", head=kicker("Report", "State senate", illus=True), fail=fail,
                              after=f'{hinge()}<span class="ask" data-red="working" data-red-job="ask">Follow S. 214</span>')
    rules.append({
        "id": "01.1", "title": "Keep red off every party, side and person.",
        "rule": ["Pillar Red never stands for a party, one side of a debate or a named person, in a chart, a map, a label or a headline. "
                 "Each view gives its one working red to the job Rule 05.3 names, and none of those jobs is a side."],
        "tokens": ["oa.chart.color.party.mark.onNewsprint", "oa.color.action.ask.fill.onNewsprint"],
        "why": {"text": ["Election-night maps have taught readers to see red as one party. A red mark on a side tells a reader on the other "
                         "side that the piece is against them before they read a word, and they stop trusting the record we keep for everyone."],
                "basis": "Design judgment"},
        "correct": {"specimen": A("s-01-1-correct", vbody(False), css=(BASE, CHART), rule="01.1", illustrative=True, width=360,
                                  alt="An illustrative card, kicker Report, state senate. The Government Operations Committee sent S. 214 to the full senate, 6 to 3. "
                                      "Both bars, yes and no, are Charcoal, each with its name and count. After the hinge divider, one red button: Follow S. 214."),
                    "caption": "Both sides of the vote take the same Charcoal, with their names and counts printed. The view’s one working red goes to the step a reader can take now, the button that follows the bill."},
        "failure": {"specimen": A("s-01-1-failure", vbody(True), css=(BASE, CHART), rule="01.1", illustrative=True, width=360, exempt=["red", "contrast"],
                                  alt="Failure case: do not publish. The same card with the no bar drawn in Pillar Red, so the card has two reds, one on a side of the vote."),
                    "caption": "Red on the no votes casts those three senators as the problem. A reader who agrees with them sees an attack, and the count stops reading as a record."},
        "specs": [{"label": "Working red", "value": "One job per view, in the order Rule 05.3 sets", "token": "oa.color.action.ask.fill.onNewsprint"},
                  {"label": "Sides of a vote", "value": "One neutral ink, names and counts printed", "token": "oa.chart.color.party.mark.onNewsprint"}],
        "related": ["05", "14"],
        "builders": "Search the piece for Pillar Red and name each red mark’s job. If a mark stands for a party, a side or a person, redraw it in the party mark ink with its name printed.",
    })

    st = load(CHART_DATA)["datasets"]["stock-trading-ban"]["rows"]
    sv = {r["key"]: r["value"] for r in st}
    t2 = "In May 2023, most Democrats and most Republicans favored a ban on stock trading by members of Congress."
    m2 = "Percent of registered voters who favored a ban, May 2023. Parties in alphabetical order."
    rules.append({
        "id": "01.2", "title": "Draw every party in one neutral ink, with its name on the mark.",
        "rule": ["When a chart, map or table shows parties, draw every party’s mark in the same neutral ink, Charcoal on Newsprint, and "
                 "print the party’s name on or beside its mark. Where two sides must be told apart at a glance, draw one solid and one in "
                 "outline, in that same ink. Red never stands against blue or Verdigris."],
        "tokens": ["oa.chart.color.party.mark.onNewsprint"],
        "why": {"text": ["Red against blue reads as an election before it reads as data, and red against Verdigris stages the same contest in "
                         "other hues. One ink gives every party the same weight, and a printed name lets a reader see who is who without "
                         "learning a color code, in color or in grayscale."],
                "basis": "Design judgment"},
        "correct": {"specimen": A("s-01-2-correct", bars([("Democrats", sv["support-democrats"], "ink", 100), ("Republicans", sv["support-republicans"], "ink", 100)], t2, m2, SRC_STOCK_SURVEY),
                                  css=(BASE, CHART), rule="01.2",
                                  alt=f"Bar chart: {t2} Democrats 88 percent and Republicans 87 percent, both bars in the same Charcoal, each named beside its bar. {SRC_STOCK_SURVEY}"),
                    "caption": "Both parties take the same Charcoal, with each party’s name beside its bar, so a finding of agreement reads as agreement."},
        "failure": {"specimen": A("s-01-2-failure", bars([("Democrats", sv["support-democrats"], "blue", 100), ("Republicans", sv["support-republicans"], "red", 100)], t2, m2, SRC_STOCK_SURVEY, names=False,
                                                         key=[("blue", "Democrats"), ("red", "Republicans")], fail=True),
                                  css=(BASE, CHART), rule="01.2", exempt=["red", "contrast"],
                                  alt="Failure case: do not publish. The same chart with the Democrats' bar in Prussian and the Republicans' bar in Pillar Red, unlabeled, with a color key above."),
                    "caption": "Red and blue turn a finding of agreement into a contest, and the color key makes a reader match swatches to find each party, which fails in grayscale."},
        "specs": [{"label": "Party marks", "value": "Charcoal, one ink for every party", "token": "oa.chart.color.party.mark.onNewsprint"},
                  {"label": "Two sides at a glance", "value": "One solid and one in outline, in the same ink"},
                  {"label": "Names", "value": "Printed on or beside each mark, in the text ink"},
                  {"label": "Order", "value": "Alphabetical, unless the data sets another order"}],
        "related": ["05", "14"],
        "builders": "Use the party mark token for every party, never a palette color by name, and set each party’s name as a direct label.",
    })

    dk_ok = "".join(diverging_key(False))
    dk_bad = "".join(diverging_key(True))
    dtitle = '<p class="ct">Change since the last count, in percentage points</p><p class="cm">A key with no data behind it, shown for its colors and arrows.</p>'
    rules.append({
        "id": "01.3", "title": "Run a two-way scale from Prussian through the page color to Verdigris.",
        "rule": ["A scale that shows change in two directions runs from Prussian through Newsprint to Verdigris. A boxed arrow and a word "
                 "name each step’s direction, because the two hues lose their order in grayscale. Red and blue never form a two-way pair."],
        "tokens": [f"oa.chart.color.diverging.fill.step{i}.onNewsprint" for i in range(1, 6)],
        "why": {"text": ["Neither end of the pair belongs to a party, so a fall and a rise carry the same weight. The arrow and the word carry "
                         "the direction for a reader who sees no color at all."],
                "basis": "Design judgment"},
        "correct": {"specimen": A("s-01-3-correct", f'<div class="ed">{dtitle}<ul class="dk">{dk_ok}</ul></div>', css=(BASE, CHART, DIV), rule="01.3",
                                  alt="A five-step key for change in two directions, from Prussian through Newsprint to Verdigris. Each step has a boxed arrow and a word: down 2 points or more, down less than 2, no change, up less than 2, up 2 points or more."),
                    "caption": "Each step carries a boxed arrow and a word, so the key reads the same in grayscale."},
        "failure": {"specimen": A("s-01-3-failure", f'<div class="ed">{dnp()}{dtitle}<ul class="dk">{dk_bad}</ul></div>', css=(BASE, CHART, DIV), rule="01.3", exempt=["red", "contrast"],
                                  alt="Failure case: do not publish. The same key running from Pillar Red through Newsprint to Prussian, with no arrows."),
                    "caption": "A red-to-blue scale reads as one party’s gain against the other’s, whatever it measures, and with no arrows its direction disappears in grayscale."},
        "specs": [{"label": "Steps", "value": "Five, step 1 the strongest fall, step 3 the page color", "token": "oa.chart.color.diverging.fill.step3.onNewsprint"},
                  {"label": "Direction", "value": "A boxed arrow in each step’s label ink, and a word"}],
        "related": ["05", "14"],
        "builders": "Use the five diverging steps in order and draw each arrow in the matching diverging label token, which the chart palette pairs with its fill.",
    })

    pr_bar = ('<div class="pbar"><p class="pt">Committees that posted every roll call last session</p>'
              '<div class="pb"><span style="width:30%"></span></div><p class="pv num">6 of 20</p></div>')
    PRCSS = (f".ed.prus{{padding:0}}"
             f".ed .pbar{{margin-top:22px}}.ed .pt{{{fx('body')};margin:0 0 8px}}"
             f".ed .pb{{height:16px;border:1px solid var(--oa-color-data-emphasis)}}.ed .pb span{{display:block;height:100%;background:var(--oa-color-data-emphasis)}}"
             f".ed .pv{{{fx('body', weight='700')};margin-top:6px}}"
             f".ed .wmk{{display:block;height:24px;width:auto;color:var(--oa-color-text-primary)}}"
             f".ed .wmk.redamp{{--amp:var(--oa-color-palette-pillar-red)}}")
    rules.append({
        "id": "01.4", "title": "On Prussian, turn identity marks White and data marks Newsprint.",
        "rule": ["On a Prussian ground, set every identity mark in one color, White, the ampersand included. Draw data graphics on Prussian "
                 "in Newsprint. Red never sits on Prussian."],
        "tokens": ["oa.color.identity.signature.onPrussian", "oa.color.data.emphasis.onPrussian"],
        "why": {"text": ["Pillar Red measures 3.19 to 1 against Prussian, which passes the 3 to 1 WCAG asks of marks until the size drops. "
                         "At 16 px, where smoothing thins the strokes, the red ampersand measures 2.27 to 1 and a White one 8.27 to 1. "
                         "Red on our dark blue also pairs the two colors election maps give the parties."],
                "basis": "Design judgment, measured against WCAG 2.2 SC 1.4.11 at rendered sizes"},
        "correct": {"specimen": A("s-01-4-correct", f'<div class="ed prus">{kicker("Report", "State legislatures", illus=True)}<img data-inline src="{WORDMARK24_PRUSSIAN}" alt="Oath & Action" class="wmk" height="24">{pr_bar}</div>',
                                  css=(BASE, PRCSS), rule="01.4", surface="prussian", illustrative=True, width=360,
                                  alt="A Prussian panel with the wordmark in White, ampersand included, at its 24 px master, and an illustrative bar in Newsprint: committees that posted every roll call last session, 6 of 20."),
                    "caption": "The wordmark and its ampersand turn White, and the bar turns Newsprint. The panel carries no red."},
        "failure": {"specimen": A("s-01-4-failure", f'<div class="ed prus">{dnp()}{kicker("Report", "State legislatures", illus=True)}<img data-inline src="{WORDMARK24}" alt="Oath & Action" class="wmk redamp" height="24" data-red="failure">{pr_bar}</div>',
                                  css=(BASE, PRCSS), rule="01.4", surface="prussian", illustrative=True, width=360, exempt=["contrast", "red"],
                                  alt=f"{FC}The same panel with the wordmark's ampersand in Pillar Red on Prussian."),
                    "caption": "The red ampersand sinks into the Prussian ground at 3.19 to 1, and at small sizes a reader loses the mark’s center."},
        "specs": [{"label": "Identity marks", "value": "White, one color", "token": "oa.color.identity.signature.onPrussian"},
                  {"label": "Data marks", "value": "Newsprint", "token": "oa.color.data.emphasis.onPrussian"}],
        "files": [WORDMARK24_PRUSSIAN],
        "related": ["03", "05"],
        "builders": "Inside a Prussian surface class, the identity signature token resolves to White and the data emphasis token to Newsprint. Never name the palette red there.",
    })

    svg_rule, cnt = tile_map("rule")
    key_rule = ('<ul class="mapk">'
                f'<li>{key_swatch("var(--oa-color-data-emphasis)")}<span>A working citizen initiative: {cnt["work"]} states and DC</span></li>'
                f'<li>{key_swatch("url(#hk)")}<span>In the constitution, unusable since a 2021 court ruling: Mississippi</span></li>'
                f'<li>{key_swatch("var(--oa-color-surface-newsprint)")}<span>No citizen initiative: {cnt["none"]} states</span></li></ul>')
    t5 = f"Citizens in {cnt['work']} states and DC have a working way to petition a proposed law or amendment onto the ballot."
    svg_win, cw = tile_map("winner")
    key_win = ('<ul class="mapk">'
               f'<li>{key_swatch("var(--oa-color-palette-pillar-red)", red=True)}<span>Won by the Republican nominee</span></li>'
               f'<li>{key_swatch("var(--oa-color-palette-prussian)")}<span>Won by the Democratic nominee</span></li></ul>')
    rules.append({
        "id": "01.5", "title": "Color a map by the rule or measure the story covers.",
        "rule": ["Color a map by the rule, count or measure the story is about, never by which party won each place. Use the neutral palette "
                 "or a pattern, and set the key beside the map."],
        "tokens": ["oa.color.data.emphasis.onNewsprint", "oa.color.border.strong.onNewsprint"],
        "why": {"text": ["A map colored by winner splits the country into two camps and gives large, thinly settled states the most ink. "
                         "What a reader wants to know is whether a rule reaches the place where they live."],
                "basis": "Design judgment"},
        "correct": {"specimen": A("s-01-5-correct", f'<div class="ed"><p class="ct">{e(t5)}</p><p class="cm">Statewide citizen-initiated measures, by state, as retrieved November 6, 2026</p>'
                                                    f'{svg_rule}{key_rule}<p class="src">{e(SRC_INITIATIVE)}</p></div>',
                                  css=(BASE, CHART, MAP), rule="01.5",
                                  alt=f"Tile map of the 50 states and DC. {t5} Those tiles are solid Charcoal; Mississippi is hatched; the other {cnt['none']} states are open. Key below the map. {SRC_INITIATIVE}",
                                  notes="Round two: the research lead checks the 23-state count and each state's limits (Mississippi, Illinois, Florida), and the source line takes them (DR-99, BE-S3)."),
                    "caption": "Solid, hatched and open tiles show the rule, with the key next to the map and the source below it."},
        "failure": {"specimen": A("s-01-5-failure", f'<div class="ed">{dnp()}<p class="ct">The 2024 presidential vote, by state</p><p class="cm">Winner of each state</p>'
                                                    f'{svg_win}{key_win}<p class="src">{e(SRC_FEC)}</p></div>',
                                  css=(BASE, CHART, MAP), rule="01.5", exempt=["red", "contrast"],
                                  alt=f"Failure case: do not publish. The same tile map colored by the 2024 presidential winner, {cw['rep']} tiles in Pillar Red and {cw['dem']} in Prussian. {SRC_FEC}"),
                    "caption": "Colored by winner, the map splits the country into two camps and says nothing about the rule a story covers."},
        "specs": [{"label": "Tile grid", "value": "12 columns by 8 rows, one square per state and DC"},
                  {"label": "Fills", "value": "Charcoal, a Charcoal hatch and open, keyed in words", "token": "oa.color.data.emphasis.onNewsprint"}],
        "files": [TILE_GRID],
        "related": ["14", "05"],
        "builders": "Start from our shared tile grid and join the story’s own measure to it by state code. A map of election results follows chapter 14’s rules, with party names printed.",
    })

    # --- Group 2: pictures --------------------------------------------------------------------------------------
    PH = (f".ed .phw{{max-width:600px}}.ed .ph{{display:block;width:100%;height:auto;object-fit:cover;background:var(--oa-color-surface-white)}}"
          f".ed .ph.r53{{aspect-ratio:5/3;object-position:50% 0%}}.ed .ph.r32{{aspect-ratio:3/2;object-position:50% 50%}}"
          f".ed .phc{{{fx('caption')};margin-top:8px;max-width:34rem;text-wrap:pretty}}"
          f".ed .card{{border-top:4px solid var(--oa-color-border-strong);padding-top:14px;position:relative;overflow:hidden}}"
          f".ed .card .hl{{{fx('h3')};margin:0 0 10px;position:relative;max-width:16ch}}"
          f".ed .card .dek{{position:relative;max-width:40ch}}"
          f".ed .dome{{position:absolute;right:-16px;top:36px;width:200px;height:auto;color:var(--oa-color-graphic-subtle)}}")
    # DR-318 (C16-CD-01): the photograph plates of Rules 01.6 and 01.8 show their photographs in black and white, as Gate 1's
    # S10 and chapter 16 set, with the filter alone and no new image. Only these three plates take PH_BW; class ph marks no
    # other element in chapter 01, and each plate's style is scoped to its own specimen.
    PH_BW = PH + ".ed .ph{filter:grayscale(1)}"
    # The size hint is the rendition's width at 5:3 (DR-238); the crop classes set each frame's own ratio.
    # Chat 10 (P4-5, the engineer's contract C1): each photograph is asked for by name and drawn from the one copy the page
    # carries (guide_photos.PHOTOS), so Rule 01.8's two plates no longer carry it twice; only the src gives way to the name.
    ph = lambda src, crop, alt, cap: (f'<div class="phw"><img data-oa-photo="{PHOTO_NAME[src]}" alt="{e(alt)}" class="ph {crop}" width="1200" height="720" loading="lazy">'
                                      f'<p class="phc">{cap}</p></div>')
    dome = ('<svg class="dome" viewBox="0 0 260 200" aria-hidden="true" focusable="false" fill="none" stroke="currentColor" stroke-width="3">'
            '<path d="M70 120 A60 60 0 0 1 190 120"/><path d="M60 120h140M55 132h150"/><path d="M130 60v-26M122 34h16"/>'
            '<path d="M80 132v52M100 132v52M120 132v52M140 132v52M160 132v52M180 132v52M40 186h180"/></svg>')
    rules.append({
        "id": "01.6", "title": "Show domes, columns and flags only in a captioned photograph of that place.",
        "rule": ["Show a capitol dome, columns or a flag only inside a documentary photograph of that place or event, with a caption that "
                 "names it. Keep them out of icons, backgrounds and textures."],
        "why": {"text": ["Campaigns in both parties use the dome and the flag as shorthand for government. As decoration they stand for no rule, "
                         "office or event, so they give the reader nothing to check or act on."],
                "basis": "Design judgment"},
        "correct": {"specimen": A("s-01-6-correct", '<div class="ed">' + ph(PHOTO_PARKS, "r53", "Mourners file past a casket ringed by velvet ropes in the Capitol Rotunda, under its paintings and statues.", e(CAP_PARKS)) + "</div>",
                                  css=(BASE, PH_BW), rule="01.6",
                                  alt="A documentary photograph of the U.S. Capitol Rotunda, its pilasters, framed paintings and statues above a line of people "
                                      "filing past a casket inside velvet ropes, with Capitol Police officers among them. Caption: " + CAP_PARKS,
                                  notes="DR-101, round two: the research lead's recommended photograph (pho-01 in the rights ledger), a public-domain work of the "
                                        "Architect of the Capitol, from Wikimedia's 1,920 px rendition. Cropped by CSS to 5:3 from the top, so the agency's mark at "
                                        "lower right falls outside the frame. No public-domain photograph of the H.R. 7008 vote day was found, so the caption names this event. "
                                        "DR-238: the plate shows the research lead's 1,200 px wide rendition of that file; the 1,920 px file stays the source."),
                    "caption": "The Capitol Rotunda appears only as the place where a named public event happened, and the caption says what, where and when, with the credit. The crop keeps the walls and the public and leaves out the agency’s mark."},
        "failure": {"specimen": A("s-01-6-failure", f'<div class="ed">{dnp()}<div class="card">{dome}{kicker("Explainer", "State senate", illus=True)}'
                                                    '<p class="hl">What the state senate’s vote on S. 214 means for you</p><p class="dek">One vote, 21 to 18, and what comes next.</p></div></div>',
                                  css=(BASE, PH), rule="01.6", width=360, illustrative=True,
                                  alt=f"{FC}An illustrative explainer card with a line drawing of a capitol dome and columns behind the headline, What the state senate’s vote on S. 214 means for you.",
                                  notes="BE-10: an invented bill with one Illustrative label in place of H.R. 7008, so no crop repeats a real count without the bill's two provisions, and the band D2-308 asks of a plate that could pass for our work."),
                    "caption": "The dome behind the headline decorates a story about one vote and borrows the look of campaign mail, and the card names no office."},
        "specs": [{"label": "Photograph", "value": "Documentary, of the place where a named public event happened"},
                  {"label": "Crop", "value": "Keep the building as the setting and the people in it; crop any agency mark"},
                  {"label": "Caption", "value": "What happened, where and when, then the credit"}],
        "files": [PHOTO_PARKS],
        "related": ["16", "12"],
        "builders": "Build cards from type and the brand’s own devices. A dome, a column or a flag enters only with a documentary photograph, its caption and its credit, logged in the rights ledger.",
    })

    ballot = lambda fail: (f'<div class="ed">{dnp() if fail else ""}<div class="card">{kicker("Explainer", "Ballot measures", illus=True)}'
                           '<p class="hl">What a yes vote and a no vote on Measure B would do</p>'
                           '<p class="dek">Alder County’s bond for road repairs, on the March 2027 ballot.</p>'
                           + ('<div class="gear"><span class="cbtn">YES<br>ON B</span><span class="plac">STOP THE TAX</span></div>' if fail else
                              '<div class="docref"><p class="lab">Document</p><p>Alder County, Measure B, ballot text and the county counsel’s summary, March 2027.</p></div>')
                           + "</div></div>")
    BCSS = (f".ed .gear{{display:flex;gap:16px;align-items:center;margin-top:12px}}"
            f".ed .cbtn{{display:flex;align-items:center;justify-content:center;text-align:center;width:104px;height:104px;border-radius:50%;border:4px solid var(--oa-color-border-strong);background:var(--oa-color-surface-white);{fx('h4')}}}"
            f".ed .plac{{display:inline-block;padding:18px 16px;border:4px solid var(--oa-color-border-strong);background:var(--oa-color-surface-white);{fx('h4')}}}"
            f".ed .docref{{border:1px solid var(--oa-color-border-strong);background:var(--oa-color-surface-white);padding:12px 14px;margin-top:12px}}")
    rules.append({
        "id": "01.7", "title": "Keep symbols that take a side out of brand graphics.",
        "rule": ["Keep party symbols, candidate photographs, campaign merchandise and legible protest slogans out of brand graphics, since each "
                 "takes a side the piece never argued. A party’s logo may appear as evidence, inside a sourced document the piece reproduces."],
        "why": {"text": ["A reader takes any symbol on our page as ours. A campaign button or a slogan placard reads as an endorsement, even when the story beside it is neutral."],
                "basis": "Design judgment"},
        "correct": {"specimen": A("s-01-7-correct", ballot(False), css=(BASE, PH, BCSS), rule="01.7", illustrative=True, width=360,
                                  alt="An illustrative explainer card: What a yes vote and a no vote on Measure B would do. Below it, a document reference to the measure's ballot text and the county counsel's summary."),
                    "caption": "The card explains both votes and points to the ballot text as its document."},
        "failure": {"specimen": A("s-01-7-failure", ballot(True), css=(BASE, PH, BCSS), rule="01.7", illustrative=True, width=360,
                                  alt=f"{FC}The same card with a campaign button reading YES ON B and a protest placard reading STOP THE TAX."),
                    "caption": "The button and the placard take sides on a measure the card set out to explain, so a reader on either side stops at the picture."},
        "related": ["16", "23"],
        "builders": "When a story needs a party’s logo or a campaign’s material, place the whole document as a sourced image with its credit, never the symbol by itself.",
    })

    rules.append({
        "id": "01.8", "title": "Photograph people doing public work, and caption who, what, where and when.",
        "rule": ["Choose photographs of people of different ages, places and roles doing public work, officials among them. Every caption "
                 "names who is shown, what they are doing, where and when."],
        "why": {"text": ["A reader trusts a picture of a real hearing more than a picture of the idea of one, and a full caption lets them check it."],
                "basis": "Design judgment"},
        "correct": {"specimen": A("s-01-8-correct", '<div class="ed">' + ph(PHOTO_ZIANNO, "r32", "An official points to a project map while two residents, seen from behind, listen.", e(CAP_ZIANNO)) + "</div>",
                                  css=(BASE, PH_BW), rule="01.8",
                                  alt="A documentary photograph of a public meeting: a federal official facing the camera points to a large map of Lake Isabella while two "
                                      "residents, seen from behind, listen; a board at left reads Steps in the real estate process. Caption: " + CAP_ZIANNO,
                                  notes="DR-101, round two: the research lead's recommended photograph (pho-04), a public-domain work of the U.S. Army Corps of Engineers, from "
                                        "Wikimedia's 1,920 px rendition, cropped by CSS to 3:2. Chosen over the Menniti frame from the same meeting because the named "
                                        "official faces the camera, so the caption's who is the person a reader sees, and the residents, who are not named, face away. "
                                        "DR-238: the plate shows the research lead's 1,200 px wide rendition of that file; the 1,920 px file stays the source."),
                    "caption": "The caption names the official and his job, what he is doing, where and when, then the credit. The residents face away and stay unnamed."},
        "failure": {"specimen": A("s-01-8-failure", '<div class="ed">' + dnp() + ph(PHOTO_ZIANNO, "r32", "The same photograph of the public meeting.", "Democracy in action. " + ill()) + "</div>",
                                  css=(BASE, PH_BW), rule="01.8",
                                  alt=f"{FC}The same photograph of the public meeting, captioned only Democracy in action, a caption invented for this example and labeled Illustrative."),
                    "caption": "The caption names no person, act, place or date, so a reader cannot check the picture and learns nothing from it."},
        "specs": [{"label": "Caption", "value": "Who is shown, what they are doing, where and when, then the credit"},
                  {"label": "People", "value": "Name officials by their role; leave residents unnamed unless the record names them"},
                  {"label": "Crop", "value": "3:2, keeping the official, the people they serve and what the meeting is about"}],
        "files": [PHOTO_ZIANNO],
        "related": ["16"],
        "builders": "Write the caption’s four parts before a photograph goes in: who, what, where and when. Take them from the agency’s own caption and log the photograph in the rights ledger.",
    })

    # --- Group 3: choosing examples -----------------------------------------------------------------------------
    n, dom, states = tally()
    TCSS = (".ed.tal td.c{white-space:nowrap;font-variant-numeric:tabular-nums}.ed.tal th[scope=row]{font-weight:400}.ed .log th[scope=row]{font-weight:700}"
            "@media (max-width:79.99em){.ed table.log,.ed table.log tbody,.ed table.log tr,.ed table.log th,.ed table.log td{display:block;width:100%}"
            ".ed table.log thead{display:none}.ed table.log tr{border-bottom:1px solid var(--oa-color-border-strong);padding:10px 0}"
            ".ed table.log th,.ed table.log td{border:0;padding:3px 0}.ed table.log td[data-k]::before{content:attr(data-k) \": \";font-weight:700}}"
            ".ed.tal .bar1{display:inline-block;height:10px;background:var(--oa-color-data-emphasis);vertical-align:0}"
            ".ed .vh{position:absolute;width:1px;height:1px;overflow:hidden;clip-path:inset(50%)}")
    top = max(dom.values())
    trs = "".join(f'<tr><th scope="row">{e(DOMAINS[d])}</th><td class="c">{dom[d]} of {n}</td></tr>'
                  for d in sorted(dom, key=lambda k: (-dom[k], k)))
    limit = n / 4
    st_names = [s for s in NAMED_STATES if states[s]]
    many = [x for x in st_names if states[x] > 1]
    ones = [x for x in st_names if states[x] == 1]
    def joined(xs):
        return xs[0] if len(xs) == 1 else ", ".join(xs[:-1]) + " and " + xs[-1]
    parts = []
    for cnt in sorted({states[x] for x in many}, reverse=True):
        grp = [x for x in many if states[x] == cnt]
        parts.append(f"{joined(grp)} supplies {SPELL[cnt]} examples" if len(grp) == 1
                     else f"{joined(grp)} supply {SPELL[cnt]} examples each")
    st_line = (", ".join(parts) + (", and " if many else "")
               + joined(ones) + (" one each" if many else " supply one example each"))
    st_max = max(states.values())
    import math
    tal_ok = (f'<div class="ed tal"><p class="ct">This chapter’s {n} examples by atlas domain</p><p class="cm">One in four of {n} is {limit:g}, so no domain may supply {SPELL[math.floor(limit) + 1]}. '
              f'{st_line}.</p><table><thead><tr><th scope="col">Domain</th><th scope="col">Examples</th></tr></thead><tbody>{trs}</tbody></table></div>')
    bad = [("Elections and representation", 3), ("Money, lobbying and influence", 1), ("Taxes, wealth and economic security", 1)]
    tal_bad = (f'<div class="ed tal"><p class="ct">A draft chapter’s five examples by domain and state {ill()}</p><p class="cm">Three of five come from one domain, and three of five from Massachusetts.</p><table class="stack"><thead><tr><th scope="col">Domain</th><th scope="col">Examples</th><th scope="col">From Massachusetts</th></tr></thead><tbody>'
               + "".join(f'<tr><th scope="row">{e(a)}</th><td class="c" data-k="Examples">{b} of 5</td><td class="c" data-k="From Massachusetts">{["3", "0", "0"][i]}</td></tr>' for i, (a, b) in enumerate(bad)) + "</tbody></table></div>")
    rules.append({
        "id": "01.9", "title": "Limit how many examples come from one domain or one state.",
        # DR-387 (board 2, B8): W6's sentence on a step, then CB-S5 (b)'s sentence for a unit under four examples
        "rule": ["Draw no more than one example in four from any one of our systems atlas’s ten domains, and no more than one in five "
                 "from any one state. Count them within one unit: a chapter of this guide, a report, or a month of newsletter issues. "
                 "A step counts as an example, and when it falls in the same domain as the post or email it ends, the two count as one. "
                 # DR-415 (Dustin, December 5, by name): pieces for one event count as one example, as a step does with its post
                 "Pieces made for one event, such as a hearing’s explainer, letter, slides, poster and sign, count as one example. "
                 "In a unit with fewer than four examples, take each from a different domain; from four examples on, the one-in-four "
                 "limit holds."],
        "why": {"text": ["A run of examples from one subject or one state tells readers whose problems we care about. Rotation keeps a reader in "
                         "Texas and a reader in Maine in view of the same chapter."],
                "basis": "Design judgment"},
        "correct": {"specimen": A("s-01-9-correct", tal_ok, css=(BASE, CHART, TCSS), rule="01.9", readable=True,
                                  alt=f"A table of this chapter's {n} examples by atlas domain. The largest count is {top} of {n}, under the one-in-four limit. " +
                                      "; ".join(f"{DOMAINS[d]}: {dom[d]}" for d in sorted(dom)) + f". {st_line}."),
                    "caption": f"This chapter checked against its own rule: no domain supplies more than {SPELL[top]} of its {n} examples, under one in four, and no named state supplies more than {SPELL[st_max]}, under one in five."},
        "failure": {"specimen": A("s-01-9-failure", tal_bad, css=(BASE, CHART, TCSS), rule="01.9", illustrative=True, readable=True,
                                  alt="An illustrative tally of a draft chapter's five examples: three from elections and representation, and three from Massachusetts."),
                    "caption": "Three election examples from one state would tell readers elsewhere that the chapter was written for someone else."},
        "related": ["13"],
        "builders": "Count from the rotation log before a chapter, report or month of issues runs, using the atlas’s ten domains by their full names.",
    })

    LCSS = (f".ed .lv{{display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,150px),1fr));gap:16px}}"
            f".ed .lv>div{{border-top:2px solid var(--oa-color-border-strong);padding-top:8px}}.ed .lv .lab{{margin-bottom:4px}}"
            f".ed .lv ul{{list-style:none;margin:0;padding:0}}.ed .lv li{{{fx('body-small')};margin-top:8px}}"
            f".ed .lv .rg{{display:block;{fx('caption')};color:var(--oa-color-text-secondary)}}")
    lv = lambda items: "<ul>" + "".join(f'<li>{t}<span class="rg">{e(r)}</span></li>' for t, r in items) + "</ul>"
    lv_ok = ('<div class="ed"><div class="lv">'
             f'<div><p class="lab">Federal</p>{lv([("H.R. 7008 in Congress", "National"), ("The Senate’s cloture rule", "National"), ("Rosa Parks lying in honor at the Capitol", "National"), ("A public meeting on a federal dam project in California", "West")] + ([("Court cases after the 2020 presidential election", "Six states, in all four regions")] if UNEVEN else []))}</div>'
             f'<div><p class="lab">State</p>{lv([("Map redraws in Texas and California", "South and West"), ("Minimum wage floors: Ohio’s rises each year by formula, and Pennsylvania’s stays at the federal $7.25", "Midwest and Northeast"), ("Posting committee votes " + ill(), "No region")])}</div>'
             f'<div><p class="lab">County or city</p>{lv([("Backyard cottages in Alder County " + ill(), "No region"), ("Property tax rates", "Every region")])}</div>'
             f'<div><p class="lab">School district</p>{lv([("A bell schedule vote " + ill(), "No region")])}</div></div>'
             f'<p class="src">{e(SRC_MINWAGE)}</p></div>')
    lv_bad = ('<div class="ed"><div class="lv">'
              f'<div><p class="lab">Federal</p>{lv([("The cloture rule", "National"), ("H.R. 7008", "National"), ("The debt limit", "National"), ("Medicare drug prices", "National")])}</div>'
              f'<div><p class="lab">State</p>{lv([("None", "")])}</div><div><p class="lab">County or city</p>{lv([("None", "")])}</div><div><p class="lab">School district</p>{lv([("None", "")])}</div></div></div>')
    rules.append({
        "id": "01.10", "title": "Rotate examples across levels of government and regions.",
        "rule": ["Draw examples from federal, state, county or city, and school district decisions, and from every region of the country: "
                 "the Northeast, the Midwest, the South and the West."],
        "why": {"text": ["Most of the rules that reach a household are written below the federal level. A reader who only ever sees Congress learns that the decisions nearest to them are not worth following."],
                "basis": "Design judgment"},
        "correct": {"specimen": A("s-01-10-correct", lv_ok, css=(BASE, LCSS), rule="01.10", readable=True,
                                  alt="This chapter’s examples in four lists by level of government, each example with its region."),
                    "caption": "This chapter’s examples reach all four levels, and its real cases come from all four regions: Texas in the South, California in the West, Ohio in the Midwest and Pennsylvania in the Northeast."},
        "failure": {"specimen": A("s-01-10-failure", lv_bad, css=(BASE, LCSS), rule="01.10", readable=True,
                                  alt="A draft chapter with four federal examples and none at the state, county or city, or school district level."),
                    "caption": "Four federal examples in a row leave out the councils, boards and districts where a reader can most easily be heard."},
        "related": ["13", "21"],
        "builders": "Tag each row of the rotation log with its level and region, and look for an empty one before the piece runs.",
    })

    CASES = (f".ed .cases{{max-width:720px;display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,260px),1fr));gap:16px 28px}}"
             f".ed .cases div{{border-top:2px solid var(--oa-color-border-strong);padding-top:10px}}"
             f".ed .cases .st{{{fx('h4')};margin:0 0 6px}}"
             f".ed .scope{{{fx('body-small')};max-width:720px;margin:16px 0 0;padding-top:10px;border-top:1px solid var(--oa-color-border-hairline)}}"
             # CA-S15: one source per line, as a short list, and the method as its own paragraph under its own head
             f".ed .srl{{list-style:none;margin:4px 0 0;padding:0}}.ed .srl li{{margin-top:12px}}"
             f".ed .how{{max-width:34rem;margin:20px 0 0}}.ed .how .lab{{margin:0 0 4px}}.ed .how .src{{margin-top:0}}")
    tx = "In August 2025, Texas’s Republican-led legislature passed a congressional map aimed at five more Republican seats, and the state’s governor signed it."
    ca = "In August 2025, California’s Democratic-led legislature passed a congressional map aimed at five more Democratic seats, and voters approved it in November."
    if words(tx) != words(ca):
        raise SystemExit(f"Rule 01.11: the two cases differ in length ({words(tx)} and {words(ca)} words)")
    lead11 = '<p class="ct">Loop R4a, the map-drawing loop: majorities draw maps that help them keep control.</p>'
    rules.append({
        "id": "01.11", "title": "Show each party’s cases and counts as the record gives them.",
        "rule": ["When majorities of both parties use the same mechanism, show a documented case from each, described in the same form and "
                 "at the same length. The test case is Loop R4a, the map-drawing loop, which our systems atlas titles “Majorities draw "
                 "maps that help them keep control.”",
                 RULE_11_ADDED],
        "why": {"text": [RULE_11_WHY],
                "basis": "Design judgment"},
        "correct": {"specimen": A("s-01-11-correct", f'<div class="ed">{lead11}<div class="cases"><div><p class="st">Texas</p><p>{e(tx)}</p></div>'
                                                     f'<div><p class="st">California</p><p>{e(ca)}</p></div></div><p class="scope">{e(R4A_SCOPE)}</p>'
                                                     f'<ul class="srl"><li class="src">{e(SRC_R4A)}</li><li class="src">{e(SRC_R4A_COUNT)}</li><li class="src">{e(SRC_R4A_MO)}</li></ul>'
                                                     f'<div class="how"><p class="lab">{e(R4A_HOW_HEAD)}</p><p class="src">{e(R4A_HOW)}</p></div></div>',
                                  css=(BASE, CHART, CASES), rule="01.11",
                                  alt=f"Loop R4a, the map-drawing loop. Two cases in the same form and at the same length. Texas: {tx} California: {ca} {R4A_SCOPE} Then three source lines, each on its own line. {SRC_R4A} {SRC_R4A_COUNT} {SRC_R4A_MO} {R4A_HOW_HEAD}: {R4A_HOW}",
                                  notes="BE-S1, CP-M5: both cases in one form, as the research lead's fix pass report sets them (task 3), with its source line. Both aims are each side's stated goal: Texas's stay application, and the California three-judge court's finding. DR-149: the count and its source line follow the research lead’s stage B notes, section 3, with Missouri’s November 3, 2026 result, Ohio’s 7 to 0 commission vote and Virginia’s voided vote from the research lead’s round 2 notes (D2-777, D2-778). Round 3: Virginia’s sentence names the statewide vote by voters (PP-S12); the count’s source line keeps H04’s order, each source stands on its own line, Missouri’s county page takes its own source line, and the method, Ohio, Missouri and Utah sit in a note headed How we counted, every fact kept (CD-S14, CA-S15, DR-187)."),
                    "caption": f"Each case names the month, the majority that acted and the seats its map aimed at, then the last step its state required, in {words(tx)} words. Texas’s map became law with the governor’s signature; California’s needed a constitutional amendment only voters could approve. Under the cases, the plate counts the maps in the atlas’s record by the party that led each, seven to one. It names the two maps that voters decided, California’s and Missouri’s, and Virginia’s attempt, which voters approved and a court voided. Each source stands on its own line, and a note headed “How we counted” gives the method, Ohio’s 7 to 0 commission vote, the status of Missouri’s count and why the plate leaves out Utah’s map."},
        "failure": {"specimen": A("s-01-11-failure", f'<div class="ed">{dnp()}{lead11}<div class="cases"><div><p class="st">Texas</p><p>{e(tx)}</p></div></div><p class="src">{e(SRC_R4A_TX)}</p></div>',
                                  css=(BASE, CHART, CASES), rule="01.11",
                                  alt=f"{FC}The same loop with only the Texas case: {tx} {SRC_R4A_TX}",
                                  notes="CD-N13: the Texas sources alone, as a piece that dropped California would print them, under the band D2-308 asks of a plate that could pass for our work."),
                    "caption": "A piece that shows Texas alone drops California’s case and the count, and hides from the reader that both parties’ majorities redrew maps and how often each did."},
        "related": ["15", "13"],
        "builders": ("Before a piece runs a mechanism, count the atlas’s case records for that loop by the party of the majority, and print "
                     "the counts with their source when one party leads. Pick one case from each party that uses the mechanism, and "
                     "write the cases in the same form."),
    })
    if UNEVEN:
        # DR-125: the research lead's sentences and source line, printed exactly as written, with the grade they are sized to.
        UCSS = (f".ed .unv{{max-width:640px;border-top:2px solid var(--oa-color-border-strong);padding-top:12px}}"
                f".ed .unv .lab{{margin:0 0 8px}}.ed .unv .ln{{{fx('body')};margin:0 0 8px}}")
        ulines = "".join(f'<p class="ln">{e(x)}</p>' for x in UNEVEN["lines"])
        extras_uneven = [{"after_rule": "01.11", "label": "A finding that falls on one side",
                          "specimen": A("s-01-uneven", f'<div class="ed"><div class="unv"><p class="lab">{e(UNEVEN["grade"])}</p>{ulines}'
                                                       f'<p class="src">{e(UNEVEN["source"])}</p></div></div>',
                                        css=(BASE, UCSS), rule=None, readable=True, label="A finding that falls on one side",
                                        alt=f"A {UNEVEN['grade'].lower()} finding in one paragraph, with its grade above it and its source line under it.",
                                           notes="DR-125 and atlas issue I155: the research lead's sentences and source line, printed as written "
                                              "(work/handoffs/phase-2/20261107_Apply-Pass-Research.md, section 1)."),
                          "caption": ("The lines name who acted and what the record shows, in words sized to the grade, and they add no "
                                      "counter-case to even the count, as Rule 01.11 asks.")}]
    else:
        extras_uneven = []

    LOGH = ('<table class="stack log"><thead><tr><th scope="col">Example</th><th scope="col">Domain</th><th scope="col">State</th>'
            '<th scope="col">Region</th><th scope="col">Level</th><th scope="col">Coalition behind any reform shown</th></tr></thead><tbody>')
    log_rows = [x for x in EXAMPLES if x[0] in ("Minimum wage floors", "Mid-decade map redraws", "Citizen initiatives", "Backyard cottages", "Posting committee votes, S. 214")]
    log_ok = (f'<div class="ed tal"><p class="ct">Rotation log, chapter 01, five of its {n} rows</p>' + LOGH
              + "".join(f'<tr><th scope="row">{e(a)}{" " + ill() if il else ""}</th><td data-k="Domain">{e(DOMAINS[d])}</td><td data-k="State">{e(s)}</td><td data-k="Region">{e(rg)}</td>'
                        f'<td data-k="Level">{e(l)}</td><td data-k="Coalition">{e(c)}</td></tr>' for a, d, s, rg, l, c, il, _ in log_rows)
              + "</tbody></table></div>")
    log_bad = (f'<div class="ed tal"><p class="ct">Rotation log, a draft row</p>' + LOGH
               + '<tr><th scope="row">Town library hours ' + ill() + '</th><td data-k="Domain">(blank)</td><td data-k="State">Massachusetts</td><td data-k="Region">(blank)</td><td data-k="Level">(blank)</td><td data-k="Coalition">(blank)</td></tr></tbody></table></div>')
    rules.append({
        "id": "01.12", "title": "Log each example’s domain, state, region, level and backing coalition.",
        "rule": ["Log every example with its atlas domain, its state and region, its level of government and, for any reform shown, the coalition "
                 "that usually backs it. Our editors review the log before each chapter, report or series runs."],
        "why": {"text": ["A chapter can lean toward one topic or one side without anyone noticing. A log turns the spread of examples into counts anyone can check, including a reader who suspects a lean."],
                "basis": "Design judgment"},
        "correct": {"specimen": A("s-01-12-correct", log_ok, css=(BASE, CHART, TCSS), rule="01.12", readable=True,
                                  alt="A rotation log table with five of this chapter's rows, each with example, domain, state, region, level and the coalition behind any reform shown."),
                    "caption": "Every field is filled, and an invented example says so in the state, region and coalition columns."},
        "failure": {"specimen": A("s-01-12-failure", log_bad, css=(BASE, CHART, TCSS), rule="01.12", illustrative=True, readable=True,
                                  alt="An illustrative log row for town library hours in Massachusetts with the domain, region, level and coalition left blank."),
                    "caption": "A row with blank fields cannot be counted, so whoever checks the log cannot see a run of one topic or one side’s reforms."},
        "related": ["13", "28"],
        "builders": "Keep one log row per example in the piece’s notes and count domains, states and regions from it before it runs.",
    })

    # --- Group 4: words -------------------------------------------------------------------------------------------
    LINES = (f".ed .lnbox{{max-width:640px;border-top:2px solid var(--oa-color-border-strong);padding-top:12px}}"
             f".ed .ln{{{fx('intro')};margin:0}}.ed .ln.h{{{fx('h3')}}}"
             f".ed .ln+.src{{margin-top:10px}}")
    line = lambda t, src="", illus=False, head=False, kick="", fail=False: (f'<div class="ed">{dnp() if fail else ""}<div class="lnbox">{kick}<p class="ln{" h" if head else ""}">{e(t)}{" " + ill() if illus else ""}</p>'
                                                                + (f'<p class="src">{e(src)}</p>' if src else "") + "</div></div>")
    t13 = "For an investor-owned utility, the state public utility commission sets your rate in a rate case, its formal review of the utility’s request."
    rules.append({
        "id": "01.13", "title": "Name the office that decides.",
        "rule": ["Say which office or body makes the decision. Name a party only when party is part of the finding, such as a party-line "
                 "vote or a record that shows one party doing more of something, and give the count and its source."],
        "why": {"text": ["A reader can call an office or testify before it, and at the next election they can vote out its members or the official who appointed them. A party’s name in place of an office gives them a team to blame and nobody to call."],
                "basis": "Design judgment"},
        "correct": {"specimen": A("s-01-13-correct", line(t13, SRC_ELECTRIC), css=(BASE, LINES), rule="01.13", alt=f"{t13} {SRC_ELECTRIC}"),
                    "caption": "The sentence names the commission and the hearing where it decides, so a reader knows where to look."},
        "failure": {"specimen": A("s-01-13-failure", line("Politicians raised your electric bill again.", illus=True, fail=True), css=(BASE, LINES), rule="01.13", illustrative=True,
                                  alt=f"{FC}An illustrative line: Politicians raised your electric bill again."),
                    "caption": "“Politicians” names no office, so the reader has no one to call, and “again” supplies a grievance the record does not show."},
        "related": ["02", "13"],
        "builders": "Search a draft for “politicians”, “Washington”, “lawmakers” and party names, and replace each with the office that holds the decision.",
    })

    rules.append({
        "id": "01.14", "title": "Ask questions a supporter of the current rule could ask too.",
        "rule": ["Leave grievance words out of headlines, questions and calls to act, such as “rigged”, “broken”, “crisis” and “the rule you are "
                 "angry about”. Write each question so a person who supports the current rule could ask it too."],
        "why": {"text": ["A question that assumes the reader is angry tells half our readers the piece is for someone else. Who decided, and when the rule could change, are things a reader on either side of it wants to know."],
                "basis": "Design judgment"},
        "correct": {"specimen": A("s-01-14-correct", line("Who sets your property tax rate, and when could it change?", head=True), css=(BASE, LINES), rule="01.14",
                                  alt="A headline question: Who sets your property tax rate, and when could it change?"),
                    "caption": "A homeowner who likes today’s rate and one who wants it lower would both click this question."},
        "failure": {"specimen": A("s-01-14-failure", line("Who wrote the rule you are angry about?", "Our brand guide, fifth edition, chapter 13 In use", head=True, fail=True), css=(BASE, LINES), rule="01.14",
                                  alt=f"{FC}A headline question quoted from our brand guide's fifth edition, chapter 13: Who wrote the rule you are angry about?"),
                    "caption": "The question assumes the reader is angry and that someone wronged them, so a reader who likes the rule has no reason to read on."},
        "related": ["02", "23"],
        "builders": "Search a draft for the words this rule lists, and read each question as someone who likes the current rule would.",
    })

    rules.append({
        "id": "01.15", "title": "Use plain verbs in place of war and sports metaphors.",
        "rule": ["Describe a public decision in the words for what happens, such as propose, debate, vote and pass. Leave out war and sports "
                 "metaphors such as fight, battle, front and game plan."],
        "why": {"text": ["A war or a game needs an enemy or a loser, and the people on the other side of a vote are our readers too. The verbs for what happens also tell a reader where the decision stands."],
                "basis": "Design judgment"},
        "correct": {"specimen": A("s-01-15-correct", line("The state senate votes on the overtime rule Thursday.", illus=True, head=True, kick=kicker("Report", "Dispatch")),
                                  css=(BASE, LINES), rule="01.15",
                                  alt="A kicker, Report, Dispatch, over an illustrative headline: The state senate votes on the overtime rule Thursday."),
                    "caption": "The series name is Dispatch, and the headline names the vote and its day. Only the headline is invented, so the label sits beside it."},
        "failure": {"specimen": A("s-01-15-failure", line("The battle over overtime heads to the senate floor.", illus=True, head=True, kick=kicker("Report", "Dispatch from the Front"), fail=True),
                                  css=(BASE, LINES), rule="01.15",
                                  alt=f"{FC}Our fifth edition's series name, Dispatch from the Front, in the kicker over an illustrative headline: The battle over overtime heads to the senate floor."),
                    "caption": "“From the Front”, our fifth edition’s series name, and “battle” cast the vote as a war with an enemy, and the headline never says when the vote happens."},
        "related": ["02"],
        "builders": "Search a draft for fight, battle, front, war and game plan, and name the step in the process in its place.",
    })

    ra = "Economists at Harvard University find that faster productivity growth has still brought faster pay growth for typical and average workers, in the authors’ estimates."
    rb = "Economists at the Economic Policy Institute find that typical workers’ pay has grown far more slowly than productivity since 1979, in the authors’ measures."
    if words(ra) != words(rb):
        raise SystemExit(f"Rule 01.16: the two readings differ in length ({words(ra)} and {words(rb)} words)")
    RCSS = (f".ed .rd{{max-width:720px;display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,260px),1fr));gap:16px 28px}}"
            f".ed .rd div{{border-top:2px solid var(--oa-color-border-strong);padding-top:10px}}"
            f".ed .rd .small{{{fx('caption')};color:var(--oa-color-text-secondary);border-top-width:1px}}")
    lead16 = '<p class="ct">Does pay rise with productivity?</p><p class="cm">Credible studies disagree. Two readings, at the same length.</p>'
    rules.append({
        "id": "01.16", "title": "Show both readings of a contested claim at the same length.",
        "rule": ["When credible studies disagree, which is what the grade contested means, give the two readings equal length, the same verbs "
                 "and the same type, and name who holds each one in the same form. A claim with any other grade takes one reading, at the "
                 "strength its grade allows, and no piece adds a second reading to even the score."],
        "why": {"text": ["Equal space is how a reader sees that the disagreement is real. A long reading beside a short dismissal, or a credential on one side and a tag on the other, tells them which side we prefer before they weigh either. "
                         "A second reading added to a claim no credible study disputes would invent a disagreement."],
                "basis": "Design judgment"},
        "correct": {"specimen": A("s-01-16-correct", f'<div class="ed">{lead16}<div class="rd"><div><p class="lab">One reading</p><p>{e(ra)}</p></div><div><p class="lab">The other reading</p><p>{e(rb)}</p></div></div><p class="src">{e(SRC_PAY)}</p></div>',
                                  css=(BASE, CHART, RCSS), rule="01.16",
                                  alt=f"Does pay rise with productivity? Two readings at the same length, {words(ra)} words each, in the same type. One: {ra} The other: {rb} {SRC_PAY}",
                                  notes="BE-M2, CP-S6: both holders by role and affiliation in one form, as the research lead's report sets them (task 5). The first reading follows the paper's abstract, which covers median and average pay."),
                    "caption": f"Each reading runs {words(ra)} words, uses the verb “find” and names who holds it by role and affiliation."},
        "failure": {"specimen": A("s-01-16-failure", f'<div class="ed">{dnp()}{lead16}<div class="rd"><div><p class="lab">What the research shows</p><p>{e(ra)}</p></div><div class="small"><p>Some critics disagree.</p></div></div></div>',
                                  css=(BASE, CHART, RCSS), rule="01.16",
                                  alt=f"{FC}The first reading set in full under the label What the research shows, and the second cut to three words in small gray type: Some critics disagree."),
                    "caption": "One reading becomes “the research” and the other three small words, so the layout settles a question the evidence leaves open."},
        "related": ["13", "14"],
        "builders": ("Look up the claim’s grade in our systems atlas first, and use this block only when the grade is contested. Set both "
                     "readings in one two-column block with matching labels, describe both holders in the same words, and count the words "
                     "of each before you publish."),
    })

    t17 = "The filibuster lets senators keep debating a bill until 60 of them vote to end debate, a vote called cloture."
    rules.append({
        "id": "01.17", "title": "Describe a rule so its supporters would accept the description.",
        "rule": ["Read your description of a rule as someone who supports it would. If they would object to the words, rewrite the description "
                 "until they would accept it, and save the argument for a labeled position piece."],
        "why": {"text": ["Readers who back a rule are among the people we serve, and many are the officials we ask readers to contact, so the description has to hold for them as well."],
                "basis": "Design judgment"},
        "correct": {"specimen": A("s-01-17-correct", line(t17, SRC_CLOTURE), css=(BASE, LINES), rule="01.17",
                                  alt=f"{t17} {SRC_CLOTURE}"),
                    "caption": "A senator who values the 60-vote rule and one who wants it gone would both sign off on this sentence about the same rule."},
        "failure": {"specimen": A("s-01-17-failure", line("The filibuster lets a minority of senators hold the country hostage.", illus=True, fail=True), css=(BASE, LINES), rule="01.17", illustrative=True,
                                  alt=f"{FC}An illustrative line: The filibuster lets a minority of senators hold the country hostage."),
                    "caption": "“Hold the country hostage” is an opponent’s charge, so a senator who values the rule would reject the sentence before reaching the facts."},
        "related": ["13", "02"],
        "builders": "Before the piece runs, read the description in the place of someone who supports the rule, and mark every word they would change.",
    })

    # --- Group 5: hinge headlines ---------------------------------------------------------------------------------
    hh = lambda a, b, fail=False: (f'<div class="ed">{dnp() if fail else ""}<p class="hh">{e(a)} {amp_h()} '
                                   + (f'<span style="color:var(--oa-color-palette-pillar-red)" data-red="failure">{e(b)}</span>' if fail else e(b)) + "</p></div>")
    rules.append({
        "id": "01.18", "title": "Set both halves of a hinge headline in one color and weight.",
        "rule": ["Set both noun phrases of a hinge headline in the same ink, face and weight. The ampersand takes the view’s working red, unless "
                 # Apply 3b (C6, DR-497; the editor's N11, approved by name, DR-508)
                 "an error or a step on the same view already holds it, or the headline sets in H3 or smaller on Newsprint; then the "
                 "ampersand takes the headline’s ink, as Rule 04.3 sets out."],
        "tokens": ["oa.font.family.display", "oa.color.palette.pillarRed"],
        "why": {"text": ["When one half is red or heavier, the headline takes a side between a rule and its result. Equal halves leave the joining to the ampersand."],
                "basis": "Design judgment"},
        "correct": {"specimen": A("s-01-18-correct", hh("The overtime rule", "the paycheck."), css=(BASE, HL), rule="01.18",
                                  # Apply 3b (C6, DR-497; the editor's J51 and J50): on a phone, in H3 on Newsprint, B takes the headline's ink
                                  alt="A hinge headline: The overtime rule and the paycheck. Both halves in Charcoal Inter Tight ExtraBold. Ampersand B is red from 48em wide and Charcoal on a phone."),
                    "caption": "Both halves share Charcoal and ExtraBold. Ampersand B carries the red at the section size, and on a phone, in H3 on Newsprint, it takes the headline’s ink (Rule 04.3)."},
        "failure": {"specimen": A("s-01-18-failure", hh("The overtime rule", "the paycheck.", True), css=(BASE, HL), rule="01.18", exempt=["red", "contrast"],
                                  alt=f"{FC}The same headline with the second half, the paycheck, set in red."),   # Apply 3b (C6; the editor's J52)
                    "caption": "The red second half reads as the alarm and the first half as its cause, and the ampersand no longer stands out as the join."},
        "files": [AMP16, AMP24],
        "related": ["04", "02"],
        "builders": "Set the headline in Inter Tight ExtraBold and place ampersand B at the cap height in place of the font’s ampersand, from the master Rule 04.3 names for the size.",
    })

    PP = ".ed.pp{display:grid;gap:28px}.ed.pp .lab{margin:0 0 6px}"
    rules.append({
        "id": "01.19", "title": "Join people through a rule or place they share.",
        "rule": ["When a hinge headline joins two people or groups, join them through a rule or a place they share. Swap their order from one "
                 "piece to the next, so neither always comes first."],
        "why": {"text": ["The ampersand stands for common ground, and people stand on it through something they share. A fixed order would rank one group above the other."],
                "basis": "Design judgment"},
        "correct": {"specimen": A("s-01-19-correct", f'<div class="ed pp"><div><p class="lab">One piece</p><p class="hh">The bus rider {amp_h()} the driver on one route.</p></div>'
                                                     f'<div><p class="lab">The next piece</p><p class="hh">The driver {amp_h()} the bus rider at one hearing.</p></div></div>',
                                  css=(BASE, HL, PP), rule="01.19",
                                  alt="Two hinge headlines from two pieces. One: The bus rider and the driver on one route. The next: The driver and the bus rider at one hearing. The order swaps, and each pair shares a route or a hearing."),
                    "caption": "The rider and the driver share a route, then a hearing, and the next piece puts the driver first."},
        "failure": {"specimen": A("s-01-19-failure", f'<div class="ed">{dnp()}<p class="hh">Us {amp_h()} them.</p></div>', css=(BASE, HL), rule="01.19",
                                  alt=f"{FC}A hinge headline: Us and them."),
                    "caption": "“Us” and “them” name two sides with nothing shared between them, so the ampersand marks a divide."},
        "related": ["04", "02"],
        "builders": "Log the order of each pair of people, and swap it the next time a piece joins the same two groups.",
    })

    dek20 = (f"In a May 2023 survey, {sv['support-democrats']} percent of Democrats and {sv['support-republicans']} percent of Republicans "
             f"favored a ban on stock trading by members of Congress.")
    rules.append({
        "id": "01.20", "title": "Name the sides in a hinge headline only to report agreement.",
        "rule": ["Use “left”, “right” or a party’s name in a hinge headline only to report a point where the sides agree, such as a bill with "
                 "sponsors from both parties. Join the two through what they agree on, as Rule 01.19 asks of every pair of people, and "
                 "source the agreement in the deck."],
        "why": {"text": ["A red ampersand between two sides would mark the sides themselves, against Rule 01.1. Reporting agreement is the one case where naming the sides in a hinge headline helps a reader."],
                "basis": "Design judgment"},
        "correct": {"specimen": A("s-01-20-correct", f'<div class="ed"><p class="hh">Democratic voters {amp_h()} Republican voters on a stock trading ban.</p><p class="dk2">{e(dek20)}</p><p class="src">{e(SRC_STOCK_SURVEY)}</p></div>',
                                  css=(BASE, HL, f".ed .dk2{{{fx('intro')};margin-top:12px}}"), rule="01.20",
                                  alt=f"A hinge headline: Democratic voters and Republican voters on a stock trading ban. Deck: {dek20} {SRC_STOCK_SURVEY}"),
                    "caption": "The headline joins both parties’ voters through the ban they agree on, and the deck gives the figures and their source."},
        "failure": {"specimen": A("s-01-20-failure", f'<div class="ed">{dnp()}<p class="hh">The left {amp_h()} the right.</p></div>', css=(BASE, HL), rule="01.20",
                                  alt=f"{FC}A hinge headline: The left and the right."),
                    "caption": "The ampersand sits between two sides with no shared fact, so it marks the divide and reports nothing."},   # Apply 3b (C6; the editor's J49)
        "related": ["04", "02"],
        "builders": "When a headline names the sides, link the deck’s source line to the vote, the sponsor list or the survey that shows the agreement.",
    })

    # --- Group 6: labels, Act pieces and names ------------------------------------------------------------------------
    KCSS2 = (f".ed .kl{{display:grid;gap:12px;max-width:600px}}.ed .kl>div{{border-top:1px solid var(--oa-color-border-hairline);padding-top:10px}}"
             f".ed .kl .kick{{margin:0 0 4px}}.ed .kl .kt{{{fx('body')}}}.ed .kl .kw{{{fx('caption')};color:var(--oa-color-text-secondary);margin-top:4px}}")
    kl = [("Explainer", "Utility rates", "Why is my electric bill going up?", False, None),
          ("Tracker", "Congress", TRACKER_NAME, False, None),
          ("Analysis", "Productivity", "Does pay rise with productivity?", False, "CL-055"),
          ("Report", "State legislatures", "Oath & Action Report 3: How state committees record their votes", True, None),
          ("Guide", "Field Notes", "Who answers for the repair on your street?", True, None),
          ("Act · How to take part", None, "Alder County votes on backyard cottages March 9.", True, None),
          ("Our position", "Committee votes", "State senate committees should post every vote within two days.", True, None)]
    kl_ok = '<div class="ed"><div class="kl">' + "".join(
        f'<div>{kicker(a, b, illus=il, icon=ic)}<p class="kt">{e(h)}</p></div>' for a, b, h, il, ic in kl) + "</div></div>"
    kl_bad = ('<div class="ed">' + dnp() + '<div class="kl">'
              f'<div><p class="kick"><span class="lb">Explain</span></p><p class="kt">Why is my electric bill going up?</p><p class="kw">A pillar name alone</p></div>'
              f'<div><p class="kick"><span class="lb">Must read</span><span class="dot" aria-hidden="true">·</span><span class="sx">Breaking</span></p><p class="kt">State senate committees should post every vote within two days. {ill()}</p><p class="kw">Push words, and no label to say the piece argues a position</p></div>'
              f'<div><p class="kick"><span class="lb">Field Notes</span><span class="dot" aria-hidden="true">·</span><span class="sx">Guide</span><span class="dot" aria-hidden="true">·</span><span class="sx">Street repairs</span></p><p class="kt">Who answers for the repair on your street? {ill()}</p><p class="kw">The series first, the label second, and three parts</p></div>'
              f'<div><p class="kick">{cl_icon("CL-019", 24, cls="ki")}<span class="lb">Analysis</span><span class="dot" aria-hidden="true">·</span><span class="sx">Workers’ share of income</span></p><p class="kt">Does pay rise with productivity?</p><p class="kw">A pillar icon, Explain’s, beside a label that names no pillar</p></div>'
              '</div></div>')
    rules.append({
        "id": "01.21", "title": "Open every kicker with one content label.",
        "rule": ["Open the kicker, the short line above a headline, with one of the seven content labels in this rule’s specifications. At most "
                 "one more part follows, after a middle dot: the series name if the piece belongs to a series, otherwise its topic, as in "
                 "“Explainer · Local schools”. A newsletter issue carries no label in its header, and each story inside it carries its own.",
                 "Set the kicker in words. The one picture it may hold is a topic or atlas symbol from the 37 that read at 24 px (Rule 10.4), "
                 "placed directly before its own word. Both come from the Civic Line, our set of symbols in chapter 10, and an atlas symbol "
                 "stands for a part of our systems atlas, so its word is the atlas’s name for it. A subject that none of the 37 stands for, "
                 "such as Housing, takes its word alone. "
                 "Pillar icons belong to the pillar row, section openers and tiles, and never enter a kicker."],
        "tokens": ["oa.color.action.primary.fill.onNewsprint", "oa.size.icon.medium"],
        "why": {"text": ["The label tells a reader what kind of claim the piece makes before they read it, and whether we are reporting or arguing. "
                         "A symbol beside its own word shows the subject a second way. A pillar icon in a kicker would sit beside a label such as "
                         "Report or Guide, which names no pillar, and leave the reader to decode the drawing."],
                "basis": "Design judgment"},
        "correct": {"specimen": A("s-01-21-correct", kl_ok, css=(BASE, KCSS2), rule="01.21",
                                  alt="Seven kickers, one per content label, each over a headline. Explainer, utility rates: Why is my electric bill going up? "
                                      f"Tracker, Congress: {TRACKER_NAME}. Analysis, workers’ share of income, with its atlas symbol, a person in the wedge cut from a circle, directly before those words: Does pay rise with productivity? Report, state legislatures, "
                                      "illustrative. Guide, Field Notes, illustrative. Act, how to take part, illustrative. Our position, committee votes, "
                                      "in a Charcoal label, illustrative. Each of the four invented headlines carries the Illustrative label at the end of its kicker."),
                    "caption": ("Each kicker opens with its label and adds at most a series or a topic. The Analysis kicker holds the one picture a "
                                "kicker may carry, the atlas symbol for workers’ share of income beside the atlas’s name for it. Only “Our position” takes the Charcoal fill, and the "
                                "first three headlines are real, so the Illustrative label ends the kicker of each invented one. “Act · How to take part” is one label, so its "
                                "dot and both its words belong to the label.")},
        "failure": {"specimen": A("s-01-21-failure", kl_bad, css=(BASE, KCSS2), rule="01.21",
                                  alt=f"{FC}Four kickers that break the rule. Explain, a pillar name alone. Must read and Breaking above an illustrative position headline, with no label. "
                                      "Field Notes, then Guide, then Street repairs: the series first, the label second and three parts. The same Analysis kicker "
                                      "with the Explain pillar icon before its label, in place of the atlas symbol for workers’ share of income."),
                    "caption": ("“Explain” is a pillar and says nothing about the claim, and “Must read” and “Breaking” push the reader while hiding "
                                "that the piece argues. The third kicker reaches its label only after the series. In the last, the Explain icon "
                                "codes a pillar that the label Analysis never names.")},
        "specs": [{"label": "Explainer", "value": "How a rule or a decision works"},
                  {"label": "Tracker", "value": "Where a decision stands, dated “as of”"},
                  {"label": "Analysis", "value": "What the evidence shows on a contested question"},
                  {"label": "Report", "value": "What the record shows about a decision, from a story in a series such as Dispatch to a numbered study"},
                  {"label": "Guide", "value": "How to reach the office that decides, for a Connect piece"},
                  {"label": "Act · How to take part", "value": "One step with its date and place; one label, with nothing after it"},
                  {"label": "Our position", "value": "An argument for or against a named measure, in the Charcoal label (Rule 01.23)", "token": "oa.color.action.primary.fill.onNewsprint"},
                  {"label": "Never a kicker", "value": "A pillar name alone, and a chart’s “Finding” line, which sits above the chart’s title as its evidence line"},
                  {"label": "Type", "value": "The label style, Inter 700 capitals at 13 px; the second part in the secondary text ink"},
                  {"label": "Kicker symbol", "value": "Optional: a topic or atlas symbol from the 37 that read at 24 px (Rule 10.4), in one color, 8 px before its own word, only when the second part is a topic", "token": "oa.size.icon.medium"},
                  {"label": "Never inside a kicker", "value": "A pillar icon, the lockmark, or an icon beside a label or a series name"}],
        "related": ["10", "13"],
        "builders": ("Pick the label from the seven in this rule. If a piece fits none of them, ask the editor before it runs. Add a topic "
                     "or atlas symbol from the 37 that read at 24 px (Rule 10.4) only when the kicker’s second part is that symbol’s own "
                     "word, and keep pillar icons and the lockmark out of kickers."),
    })

    rules.append({
        "id": "01.22", "title": "Leave the side to the reader in a process piece.",
        # DR-314 (DD11-NF1): what the record shows from each side, at the length the record holds (DR-93), as Rule 20.8 words it
        # Apply 2, B09 (FE3-04, in the editor's repaired form P-4; DR-466): the sentence on how, and the How row below,
        # which Rule 20.8 carries too. The phone-size plate here shows the step and its place; Rule 20.8's Act page
        # shows all four parts at full length, so the row points there.
        "rule": ["An Act piece labeled “Act · How to take part” gives one step with its date and place, sets out what the record shows "
                 "from each side, at the length the record holds, and takes no side. It shows a first-timer how: who may take part, "
                 "what to bring or write, where to send or take it and what happens next. Its ask is the view’s one working red."],
        "tokens": ["oa.color.action.ask.fill.onNewsprint", "oa.color.action.ask.label.onNewsprint", "oa.component.button.ask.keyline.onNewsprint"],
        "why": {"text": ["A reader of any view can use a process piece, because it tells them how to be heard and leaves what to say to them."],
                "basis": "Design judgment"},
        "correct": {"specimen": A("s-01-22-correct", f'<div class="ed">{process_piece(False)}</div>', css=(BASE, ARTICLE), rule="01.22", illustrative=True, width=360,
                                  alt="An illustrative process piece. Kicker: Act, how to take part. Headline: Alder County votes on backyard cottages March 9. Send a comment by March 3 or speak at the meeting. Who decides: five county supervisors, and three votes pass the change. What each side has said: supporters said more homes would ease rents; opponents said sewers were sized for fewer homes. After the hinge divider, What you can do: send a written comment by 5 p.m. Wednesday, March 3, 2027, or speak for two minutes at 6 p.m. Tuesday, March 9, 2027, in the board’s chamber. One red button: Send a comment. A line pointing to the Backyard Cottages Tracker."),
                    "caption": "The piece names who decides, gives both sides one sentence each, then turns at the hinge divider to two dated ways to take part. The red sits on the ask alone."},
        "failure": {"specimen": A("s-01-22-failure", f'<div class="ed">{dnp()}{process_piece(True)}</div>', css=(BASE, ARTICLE), rule="01.22", illustrative=True, width=360,
                                  alt=f"{FC}The same piece with only the supporters' case, under the label Why it matters, and a red button reading Tell the supervisors to vote yes."),
                    "caption": "The piece keeps the process label and then argues one side, so a reader who opposes the change meets a position they were told was not there."},
        "specs": [{"label": "Kicker", "value": "Act · How to take part, the label alone"},
                  {"label": "How", "value": "Who may take part, what to bring or write, where to send or take it, what happens next; Rule 20.8’s Act page shows all four at full length"},
                  {"label": "Ask", "value": "Pillar Red fill, White label at 19 px bold, Charcoal keyline on Newsprint", "token": "oa.color.action.ask.fill.onNewsprint"},
                  {"label": "Before the ask", "value": "The hinge divider, its ampersand in the surface’s ink", "token": "oa.color.identity.hingeDivider.onNewsprint"},
                  {"label": "Width", "value": "Shown as a phone page, 360 px wide, with the phone sizes of the type scale; on a wider screen the column grows to the reading measure"}],
        "related": ["13", "12", "18"],
        "builders": "Build the ending from the hinge divider, the “What you can do” line and one ask button. Link the neutral tracker, never a campaign page.",
    })

    kit = [("Label first", "“Our position” opens the kicker, before the headline, and a shared card keeps it top left."),
           ("The strongest case against", "The opposing case as its supporters would put it, sourced, at least a third of the argument’s length."),
           ("Grades kept", "Every claim keeps its evidence grade, and its verb matches the grade."),
           ("Opponents by role", "Name opponents by office or role, and cast no party as a villain."),
           ("What we don’t know", "The open questions, named."),
           ("Process facts", "Who decides, when and how, word for word as the neutral tracker gives them."),
           ("Disclosure", "Who decided the position and when, any funder’s interest in the measure, and links to the bios of those who decided, above the ask."),
           ("Kept out of the record", "Positions stay out of the atlas, the trackers and the data.")]
    rules.append({
        "id": "01.23", "title": "Put a position piece’s label before the headline and its fairness kit before the ask.",
        "rule": ["A piece that asks readers to support or oppose a named measure opens its kicker with the label “Our position”, before the "
                 "headline. Before the ask it carries the fairness kit, the eight parts in this rule’s specifications, among them the "
                 "strongest case against the position, what we don’t know and who decided."],
        "tokens": ["oa.color.action.primary.fill.onNewsprint", "oa.color.action.ask.fill.onNewsprint"],
        "why": {"text": ["A reader who disagrees with us can still trust the rest of our coverage when each argument carries its label, its strongest opposing case and the names of the people who decided it."],
                "basis": "Design judgment"},
        "correct": {"specimen": A("s-01-23-correct", f'<div class="ed">{position_piece(False)}</div>', css=(BASE, ARTICLE), rule="01.23", illustrative=True, width=360,
                                  alt="An illustrative position piece. The kicker opens with a Charcoal label, Our position, then the topic, committee votes. Headline: State senate committees should post every vote within two days. We support S. 214, which would require it. What the record shows: 14 of 20 committees posted no roll calls last session. The strongest case against: chairs in both parties say posting every procedural vote would discourage early compromise and need new clerk staff. What we don't know: whether faster posting changes how members vote. After the hinge divider, who decided: our editorial board, February 26, 2027; no funder has a stake in S. 214 or saw the piece before it ran; a link to the bios of the board members who decided. One red button: Ask your senator to vote yes. A footer pointing to our explainer on S. 214 and to the position log."),
                    "caption": "The label comes first, the case against comes before the ask, and the disclosure of who decided, when and with what funder interest sits directly above the button."},
        "failure": {"specimen": A("s-01-23-failure", f'<div class="ed">{dnp()}{position_piece(True)}</div>', css=(BASE, ARTICLE), rule="01.23", illustrative=True, width=360,
                                  alt=f"{FC}The same piece with the Our position label moved to the footer, a pillar name alone in the kicker, and no case against, no open questions and no disclosure above the ask."),
                    "caption": "With the label at the bottom and no case against, a reader learns the piece was an argument only after the ask, which reads as a trick."},
        "specs": [{"label": n, "value": v} for n, v in kit],
        "related": ["13", "18"],
        "builders": "Use the position label component, never a plain kicker, and check the eight parts of the kit in this rule’s specifications before the piece goes to the editor.",
    })

    PN = (f".ed .pnl{{list-style:none;margin:0;padding:0;display:grid;gap:10px}}"
          f".ed .pnl li{{border-top:1px solid var(--oa-color-border-hairline);padding-top:8px;{fx('body', weight='700')}}}"
          f".ed .pnl .pd{{display:block;{fx('caption')};color:var(--oa-color-text-secondary)}}")
    pn_ok = [("Oath & Action, the weekly briefing", "The newsletter", False),
             ("Who Do They Answer To? The Oath & Action Systems Atlas", "The atlas, the one product named as a question", False),
             (TRACKER_NAME, "A tracker, named for the bill it follows", False),
             ("Reform 101 / Cloture", "An explainer: series, slash, topic", False),
             ("Oath & Action Report 3: How state committees record their votes, March 2027", "A report, numbered and dated", True)]
    pn_bad = [("Rent & Reform Tracker", "An ampersand in a product name", True), ("The Senator Scorecard", "A product that grades officials", True),
              ("Dispatch from the Front", "Our fifth edition’s series name, a war metaphor", False)]
    pnl = lambda items, fail=False: '<div class="ed">' + (dnp() if fail else "") + '<ul class="pnl">' + "".join(f'<li>{e(a)}{" " + ill() if il else ""}<span class="pd">{e(b)}</span></li>' for a, b, il in items) + "</ul></div>"
    rules.append({
        "id": "01.24", "title": "Name each product for what it does.",
        "rule": ["Give each product a plain name that says what it does, signed by Oath & Action. The atlas is the only product named as a "
                 "question, and no product name holds an ampersand. When we type a partner’s name in our own copy, its ampersand becomes "
                 "“and”, and the partner’s logo stays as the partner draws it."],
        "why": {"text": ["Every product carries one name, Oath & Action, so a reader who trusts the newsletter can trust the tracker it links to. A plain name tells them what they will get before they open it."],
                "basis": "Design judgment"},
        "correct": {"specimen": A("s-01-24-correct", pnl(pn_ok), css=(BASE, PN), rule="01.24", readable=True,
                                  alt="Five product names in a list, each with a line that says what the product is."),
                    "caption": "Each name says what the product does, and the only ampersand belongs to Oath & Action."},
        "failure": {"specimen": A("s-01-24-failure", pnl(pn_bad, fail=True), css=(BASE, PN), rule="01.24", readable=True,
                                  alt=f"{FC}Three names that break the rule. Rent & Reform Tracker, labeled Illustrative, with an ampersand. The Senator Scorecard, labeled Illustrative, which grades officials. Dispatch from the Front, our fifth edition's series name, a war metaphor."),
                    "caption": "A second ampersand competes with ours, a scorecard grades the officials we ask readers to contact, and “the Front” turns a series into a war."},
        "related": ["03", "22"],
        "builders": ("Name a new product as its subject plus its kind, such as “Child Care Rules Tracker”, and check the name against this rule "
                     "and Rule 01.15 before it ships. A piece made with a partner goes to Dustin Cathcart, our founder and editor, or an "
                     "editor he names, before it prints or posts, and the host’s name leads. Chapter 03 sets the partnership lockup."),
    })

    FL = f".ed .fl{{border-top:2px solid var(--oa-color-border-strong);padding-top:14px}}.ed .fl .big{{{fx('quote')};margin:6px 0 12px}}"
    extras_after = [{"after_rule": "01.24", "specimen": A("s-01-founding-line",
        '<div class="ed"><div class="fl"><p class="lab">Our founding line, kept as a record</p><p class="big">“From spectators to stewards.”</p>'
        '<p>The line Oath &amp; Action started with. Our brand guide’s fourth edition lists it as the historical tagline, “Retired from current applications.” '
        'It has no role as a brand line today, because it competes with the tagline for the same place and casts a newcomer as a spectator.</p></div></div>',
        css=(BASE, FL), rule=None, label="Our founding line", readable=True,
        alt="A record card with our founding line and a short paragraph on where it came from and why it has no role today."),
        "label": "Our founding line", "caption": "Chapter 02’s table of brand lines lists it with no role."}]

    extras = [{"specimen": "s-01-words", "label": "Words this guide uses",
               "caption": "We define each word once here and keep it the same through the guide. The link beside it opens the rule or chapter that sets it."},
              # Apply 1, FE1-10 (B15): this plate and the next stand in the chapter's head, after the opener and before
              # the rule index, so the idea comes before the conduct. Ids, captions and alts are unchanged.
              {"specimen": "s-01-hinge-lines", "label": "The hinge in the locked lines", "placement": "head",
               "caption": "Each locked line splits at the hinge, its commitment first, set in bold, and the action after it. The pillars split the same way, between Track and Connect, where a reader stops learning about a decision and starts taking part in it."},
              {"specimen": "s-01-pillars", "label": "The four pillars, always in this order", "placement": "head",
               "caption": ("Each pillar’s icon sits beside its word, and a page that serves one pillar underlines that word; from 48\u00a0px its "
                           "icon also shows its red accent as a second sign, as Track’s icon does here. The icons belong to the Civic Line, our set of symbols, and "
                           "chapter 09 sets their sizes. "
                           "Every product carries the Oath & Action name. The atlas, the trackers and the data never take a position; "
                           "positions appear only in labeled Act pieces.")},
              {"specimen": "s-01-pieces", "label": "One piece from each pillar, at true size",
               "caption": "Each piece is 340 px wide, the text column of a phone, and opens with its kicker, turns at the hinge divider to “What you can do” and ends on one step, the view’s one working red. Explain and Track quote real records. Connect and Act are invented, and each carries the Illustrative label at its head."}] + extras_uneven + extras_after

    groups = [
        {"before_rule": "01.1", "number": 1, "title": "Color and party",
         "line": "Give no party, side or person a color of its own, and print every name on its mark."},
        {"before_rule": "01.6", "number": 2, "title": "Pictures",
         "line": "Show real places and people doing public work, with a caption a reader can check."},
        {"before_rule": "01.9", "number": 3, "title": "Choosing examples",
         "line": "Spread examples across subjects, states, regions and levels of government, and log each one so anyone can count them."},
        {"before_rule": "01.13", "number": 4, "title": "Words",
         "line": "Name the office that decides, and describe every rule in words its supporters would accept."},
        {"before_rule": "01.18", "number": 5, "title": "Hinge headlines",
         "line": "Keep both halves equal and join people only through something they share; Rule 02.27 sets how to write a hinge headline and Rule 04.3 how to draw one."},
        {"before_rule": "01.21", "number": 6, "title": "Labels, Act pieces and names",
         "line": "Tell a reader what kind of piece they are reading, and name each product for what it does."},
    ]

    sources = [SRC_STOCK_SURVEY, SRC_STOCK_VOTES, SRC_INITIATIVE, SRC_FEC, SRC_R4A, SRC_R4A_COUNT, SRC_R4A_MO, SRC_MINWAGE, SRC_PAY, SRC_CLOTURE, SRC_ELECTRIC,
               "Our brand guide, fifth edition, chapter 13 In use: “Who wrote the rule you are angry about?”"]

    # Gate 2 fix pass: Specifications where a rule had none (CD-S9), and every failure caption led by the rule it fails (CD-S2)
    for r in rules:
        if not r.get("specs") and r["id"] in SPECS01:
            r["specs"] = SPECS01[r["id"]]
        r["failure"]["caption"] = fails_lead(r["id"], r["failure"]["caption"])

    data = {
        "number": "01", "anchor": "purpose", "title": "Purpose", "part": "Foundations",
        "instruction": "Learn what Oath & Action does, and how its pillars and nonpartisan rules shape every piece.",
        "intro": [f"Oath & Action is a nonpartisan publication and a set of tools for people in every state who live under public rules they "
                  f"rarely get to read. Our mission is {q(LOCKED['mission'])}",
                  NONPARTISAN],
        "groups": groups,
        "rules": rules, "extras": extras, "sources": sources,
        "related_chapters": [{"chapter": "02", "reason": "The lines that state the purpose."}, {"chapter": "04", "reason": "The hinge in full."},
                             {"chapter": "05", "reason": "Rule 05.3, the red rule these rules cite."}, {"chapter": "09", "reason": "The pillar icons and their sizes."},
                             {"chapter": "13", "reason": "Evidence grades and the labels beside each item."}, {"chapter": "21", "reason": "The atlas as the purpose at work."}],
    }
    return data
