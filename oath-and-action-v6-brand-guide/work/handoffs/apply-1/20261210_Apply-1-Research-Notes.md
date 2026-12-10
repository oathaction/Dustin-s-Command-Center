# Apply 1: research notes (RL)

Oath & Action Brand Guide, Edition 06. Research lead's notes for Apply 1. Started at 02:00 UTC on December 10, 2026 (clock read with `date -u`).

Every row below names the record I read, its address and the date I read it. A fact I could not confirm from the record is marked "not confirmed" and does not print.

## Status

- Notes file started, 02:00 UTC. Facts rows land one at a time, in the order of need: F5, F6, F4, F1, F2, F3, F7, F8, F9, F10.
- Facts F1 to F10: all ten rows written, 02:15 UTC. DV may take F5 and F6; ED takes F1 to F4, F7, F9 and F10; AL, ED and EC take F8.
- `work/build/app-kit/README.md` (the rotation log, a new last section): done, ED's now to read, 02:23 UTC.

## Facts

Rows are written as each fact is checked. A row not yet here is not yet checked. Every record below was read on December 10, 2026. Downloads sit in `S/a1/RL/dl/`.

### F5 (B18, FE5-13): S30's four labels and S02's sentence. For DV

Verdict: S30's four labels are **confirmed as written**. S02's sentence on the drawing is **confirmed as written**. S02's sentence for the notes is **confirmed with a change of words**.

| Item | What the record says | Record, address | Verdict |
|---|---|---|---|
| S30 label "2017 tax law" | Public Law 115-97, "An Act To provide for reconciliation pursuant to titles II and V of the concurrent resolution on the budget for fiscal year 2018", margin note "Dec. 22, 2017 [H.R. 1]". Section 11022 adds 26 U.S.C. 24(h): "substituting `$2,000' for `$1,000'" for taxable years beginning after December 31, 2017. The step sits at tax year 2018, as the chart draws it. The law's Title I amends the tax code, so "tax law" says what it did | U.S. Government Publishing Office, govinfo, `https://www.govinfo.gov/content/pkg/PLAW-115publ97/html/PLAW-115publ97.htm` | Confirmed as written |
| S30 label "2021 relief law" | Public Law 117-2, margin note "Mar. 11, 2021 [H.R. 1319]", short title "American Rescue Plan Act of 2021". Section 9611, "Child tax credit improvements for 2021", adds 24(i) for taxable years "beginning after December 31, 2020, and before January 1, 2022": "$3,000 ($3,600 in the case of a qualifying child who has not attained age 6 ...)", and 24(i)(1) makes the credit fully refundable that year | govinfo, `https://www.govinfo.gov/content/pkg/PLAW-117publ2/html/PLAW-117publ2.htm` | Confirmed as written. "Relief" is our plain word for the law's pandemic aid; the sponsors' word is "Rescue" |
| S30 label "The 2021 rules lapsed" (unchanged) | 24(i) as Public Law 117-2 wrote it covers taxable years beginning in 2021 alone, so 2022 fell back to 24(h)'s $2,000 | Same record, section 9611(a) | Confirmed as written |
| S30 label "2025 tax law" | Public Law 119-21, margin note "July 4, 2025 [H.R. 1]". Section 70104(a)(2) strikes "$2,000" and inserts "$2,200" in 24(h)(2); 70104(f): taxable years beginning after December 31, 2024. The section sits in Title VII, Subtitle A, the law's tax part, and house rule H12's own example already names it "the July 2025 tax law" | govinfo, `https://www.govinfo.gov/content/pkg/PLAW-119publ21/html/PLAW-119publ21.htm` | Confirmed as written |
| The three numbers the notes keep | 115-97, 117-2 and 119-21, with the signing dates December 22, 2017, March 11, 2021 and July 4, 2025, match S30's notes 1 to 3 and the sidecar `work/build/data/govinfo-child-tax-credit-by-law.meta.json` and its CSV, row by row | The three records above; the sidecar and CSV | Confirmed as written |
| S02 on the drawing: "Both measures: 13.4% in 2025. A July 2025 law set the child tax credit at up to $2,200 per child." | The chart's data file gives 13.4 for 2025 on both measures (P60-290 Table 8 and Table 3, children under 18). Public Law 119-21 was signed July 4, 2025 and sets $2,200 | `work/build/data/census-spm-child-poverty.csv` and its sidecar; Public Law 119-21, section 70104 | Confirmed as written. I checked 13.4 against the chart's own file, not against the Census Bureau's site today |
| S02 for the notes, as proposed: "Public Law 119-21 makes at most $1,700 of the credit refundable, and only above $2,500 in earnings." | The law's own text sets the cap at $1,400, raised each year for inflation (24(h)(5) and the new 24(i)(1)). The IRS sets the year's figure: $1,700 for 2025 (Rev. Proc. 2024-40, section 2.05) and $1,700 for 2026 (Rev. Proc. 2025-32, section 4.05(2)). The $2,500 earnings floor came in with Public Law 115-97 (24(h)(6)), and Public Law 119-21 made it permanent by striking the 2025 end date | Public Law 119-21, section 70104(a), (c), (d); Public Law 115-97, section 11022; IRS, `https://www.irs.gov/pub/irs-drop/rp-24-40.pdf` and `https://www.irs.gov/pub/irs-drop/rp-25-32.pdf` | **Confirmed with a change of words.** Print: "Under Public Law 119-21, at most $1,700 of the credit per child is refundable for 2025 and 2026, and only above $2,500 in earnings." The figure is the law's $1,400 after the yearly inflation step, so the sentence names the years |

Three things for DV. S02's third note cites the atlas's repair log, entry RL35, for the credit amount, and that stands. The sidecar for S30 already says "$1,700 for 2025 and 2026", which matches the two revenue procedures. And one fault I met on the way: S30's data file gives the 2026 row's law as "IRS Revenue Procedure 2025-32, sec. 3.05", and S30's table prints it. In the PDF as it reads today the child tax credit paragraph is section 4.05 (section 4 holds the 2026 items; section 3 changes the 2025 items and has no 3.05). The data file is no one's to change in this chat, so it is a register row under "Not made".

### F6 (B19, FE5-14): S27's title and first note. For DV

Verdict: the title in the brief is **confirmed as written**. The first note is **confirmed as written** against the chart's own data, with one flag.

| Item | What the record says | Record, address | Verdict |
|---|---|---|---|
| Title: "In dollars not adjusted for inflation, home prices rose in every state and DC from 1991 to 2026." (18 words) | In the chart's file, the seasonally adjusted index for the second quarter of 2026 stands above 100 (first quarter 1991 = 100) and above its own second quarter of 1991 in all 50 states and DC. The lowest is Connecticut at 319.12. The index without seasonal adjustment agrees | `work/build/data/fhfa-house-price-index-by-state.csv` (FHFA's release of August 25, 2026) and its sidecar; my script over all 51 rows | Confirmed as written |
| "not adjusted for inflation" | FHFA: "Is the FHFA HPI adjusted for inflation? No. The FHFA HPI is not adjusted for inflation and therefore measures house price changes in nominal terms." | Federal Housing Finance Agency, HPI frequently asked questions, `https://www.fhfa.gov/faqs/hpi` | Confirmed as written |
| First note: "Montana's index reached 742 and Utah's 725, each more than seven times its level in early 1991, in dollars not adjusted for inflation." | Montana 742.06 and Utah 724.90 in the second quarter of 2026, the two highest; the base, first quarter 1991, is 100 for every state, so 7.42 and 7.25 times. Against the second quarter of 1991 the two stand at 7.19 times each, still above seven | Same file and script | Confirmed as written for the release the chart names |

The flag: FHFA has published a newer file since the chart's data was frozen. The file at `https://www.fhfa.gov/hpi/download/quarterly_datasets/hpi_po_state.csv` today runs through the third quarter of 2026 and revises the second quarter to Montana 741.78 and Utah 723.79, which rounds to 724. Both claims in the title and the note still hold in the newer file ("every state and DC" and "more than seven times"). The chart's source line names the release of August 25, 2026, so 742 and 725 are true to the release it cites. A refresh to the newer release is outside Apply 1; see "Not made".

### F4 (B18, FE11-08): H.R. 7008's two parts and its sponsors' short title. For ED

Verdict: the deck for Rule 01.24's plate is **confirmed as written**: "The bill, which its sponsors titled the Stop Insider Trading Act, would limit stock purchases by members of Congress and require photo ID to vote in federal elections." One part of the finding is **not confirmed**: the committee report does not say how the bill came to hold both parts.

| Item | What the record says | Record, address | Verdict |
|---|---|---|---|
| "which its sponsors titled the Stop Insider Trading Act" | Section 1 of every version: "This Act may be cited as the ``Stop Insider Trading Act''." Congress.gov lists it as "Short Title(s) as Introduced". Introduced January 12, 2026 by Rep. Bryan Steil (R-WI-1); 93 cosponsors, 91 Republicans and 2 Democrats, as the record stands today | H.R. 7008, 119th Congress, engrossed in House, `https://www.govinfo.gov/content/pkg/BILLS-119hr7008eh/html/BILLS-119hr7008eh.htm`; Library of Congress, Congress.gov API, `https://api.congress.gov/v3/bill/119/hr/7008` with `/titles` and `/cosponsors` | Confirmed as written |
| "would limit stock purchases by members of Congress" | Section 2, "Restrictions on covered investments": "no covered individual may purchase a covered investment", where a covered individual is a member of Congress, a spouse or a dependent child, and a covered investment is a security of a publicly traded company. Funds, dividend reinvestment and a spouse's or child's pay from an employer are excepted. A sale needs public notice 7 to 14 days ahead | Same text, section 2 (new 5 U.S.C. 13151 to 13153) | Confirmed as written. The words match DR-98's approved form. The text reaches spouses and dependent children too, which the deck may leave to the tracker's notes |
| "and require photo ID to vote in federal elections" | Section 3, "Requiring voters to provide photo identification", adds section 303A to the Help America Vote Act of 2002: an election official "may not provide a ballot for an election for Federal office to an individual who desires to vote in person unless the individual presents ... a valid physical photo identification", with a matching rule for ballots cast other than in person | Same text, section 3 | Confirmed as written |
| Where the bill stands | Passed the House 232 to 198 on July 22, 2026 (Roll no. 280). On September 30, 2026 the Senate did not invoke cloture on the motion to proceed, 53 to 47 (Record Vote Number 253). No later action in the record as of today | Congress.gov API, `/bill/119/hr/7008/actions` | Matches the guide's source lines |
| FE11-08 part (c): how one bill came to hold both parts, "from the committee report the source line already cites" | The bill as introduced (January 12, 2026) and as reported by the Committee on House Administration (H. Rept. 119-479, February 3, 2026) holds the stock part alone. The words "photo" and "identification" appear nowhere in that report. The photo ID section arrived through the House's rule for debate: H. Res. 1438, section 8, put a substitute text, Rules Committee Print 119-38, in place of the committee's text, and the House passed that text on July 22, 2026 | govinfo: `BILLS-119hr7008ih`, `BILLS-119hr7008rh`, `CRPT-119hrpt479`, `BILLS-119hres1438eh`, and the Rules Committee's report `CRPT-119hrpt755` (each at `https://www.govinfo.gov/content/pkg/<name>/html/<name>.htm`) | **Not confirmed as proposed.** H. Rept. 119-479 cannot source that sentence. The record that can: H. Res. 1438 and H. Rept. 119-755 |

Words the record supports for part (c), for whoever writes the tracker's notes (Apply 2, on A06): "The bill held the stock rules alone when a House committee reported it in February 2026. The House added the photo ID section on July 22, 2026, through the rule that set the terms of debate (H. Res. 1438), and passed both parts that day." Source to add: U.S. House of Representatives, H. Res. 1438, 119th Congress, section 8, and Committee on Rules, H. Rept. 119-755, July 20, 2026.

### F1 (FE11-07): Public Law 117-169 and the cap's start. For ED

Verdict: **confirmed as written**: "The cap has applied since January 2023, under Public Law 117-169, the August 2022 budget law."

| Item | What the record says | Record, address | Verdict |
|---|---|---|---|
| "Public Law 117-169" and "August 2022" | "Public Law 117-169, 117th Congress, An Act To provide for reconciliation pursuant to title II of S. Con. Res. 14", margin note "Aug. 16, 2022 [H.R. 5376]". Congress.gov: "Became Public Law No: 117-169", action date 2022-08-16 | govinfo, `https://www.govinfo.gov/content/pkg/PLAW-117publ169/html/PLAW-117publ169.htm`; Congress.gov API, `https://api.congress.gov/v3/bill/117/hr/5376` | Confirmed as written |
| "budget law" | The law's own title says it carries out a budget resolution (S. Con. Res. 14) through reconciliation. The enacted text holds no short title: the words "may be cited as" and "Inflation Reduction" appear nowhere in it. Congress.gov files "Inflation Reduction Act of 2022" under "Popular Titles" | Same two records, with `/bill/117/hr/5376/titles` | Confirmed as written. The name the plate drops is a popular title, which fits H12's new sentence |
| "The cap has applied since January 2023" | Section 11406 adds 42 U.S.C. 1395w-102(b)(9): "For plan year 2023 and subsequent plan years", cost-sharing for a month's supply of a covered insulin product may not pass the "applicable copayment amount", "$35" for plan years 2023 to 2025 and, from plan year 2026, the lesser of $35 and two other amounts. The section's special rule covers insulin "dispensed during the period beginning on January 1, 2023" | Public Law 117-169, section 11406(a) | Confirmed as written. The plate's headline, a cap of $35 a month for each covered insulin under Part D, holds for 2026 as well, since the amount cannot pass $35 |

A note on one form for every law, for ED: all four laws the guide names by number are budget reconciliation laws by their own long titles (115-97, 117-2, 117-169 and 119-21). The guide calls two of them tax laws, one a relief law and this one a budget law. Each word says what the law did in its plate's context, and each is true to the record. If ED wants one word for all four, "budget law" is the one their titles share.

### F2 (FE11-17): each source's kind on Rule 01.16's plate, and the institute's funders. For ED

Verdict: **confirmed with a change of words.** Print: "The first is a working paper by university economists, and the second is a standing analysis by a think tank that labor unions helped found and help fund."

The reviewer's words, "that lists labor unions among its funders", are **not confirmed**: the institute's About page, where such a list would sit, refused my client today (HTTP 403 from the site's own gate, at `https://www.epi.org/about/` and `https://www.epi.org/about/describing_epi/`). I did not go around the block.

| Item | What the record says | Record, address | Verdict |
|---|---|---|---|
| "a working paper" | DOI 10.3386/w24165: "Productivity and Pay: Is the link broken?", Anna Stansbury and Lawrence Summers, publisher National Bureau of Economic Research, type "report", issued December 2017 | Crossref, the registry record the bureau deposited, `https://api.crossref.org/works/10.3386/w24165` | Confirmed as written. The bureau's own page, `https://www.nber.org/papers/w24165`, returned an outage notice today |
| "by university economists" | The plate's approved source line gives both authors as "Harvard University". I could not reread the paper's title page today, since the bureau's site is down | The plate `s-01-16-correct`, read November 6, 2026 by the studio | Rests on the earlier reading, not on mine today |
| "a think tank" | The institute's own history is titled "The workers' think tank: A history of the Economic Policy Institute" | Economic Policy Institute, by Harold Meyerson, August 29, 2024, `https://files.epi.org/uploads/The-workers-think-tank-a-history-of-EPI.pdf` | Confirmed as written |
| "that labor unions helped found and help fund" | Page 6 of the PDF: "Each of the union presidents then made a three-year pledge of support for an economic think tank". Page 26 of the PDF: "In its first years, roughly 90% of EPI's funding came from unions. By 2018, while unions still supported EPI at the same levels they always had, their contributions, thanks to the greater foundation support, amounted to roughly a third of EPI's total income." | Same document, read in full text | Confirmed for the founding and for funding through 2018. The present tense rests on a search result from the institute's own domain, which reports a 2024 table on its "Describing EPI" page with labor unions near 12 percent of funding. I did not open that page, so print no share |
| "a standing analysis" | A search result from the institute's own domain describes the page "The Productivity-Pay Gap" as live and tracking data through the third quarter of 2026. The page itself refused my client (HTTP 403) | Web search limited to epi.org, December 10, 2026; `https://www.epi.org/productivity-pay-gap/` | Rests on the search result from the official domain, not on the page. The plate's own source line already gives the page's span as "1979 to 2026" |

If ED wants only what I read in full, the safest form is: "The first is a working paper by university economists, and the second is an analysis by a think tank that labor unions helped found." Both forms are true to the record I hold.

### F3 (FE11-09): the Texas sentence and the count's window. For ED

Verdict: the Texas sentence is **confirmed as written**. The window sentence is **confirmed as written**, and I offer a fuller form.

I read D2-433 and D2-766 first. D2-433 held the count back until the research lead counted the atlas's record by party. D2-766 set the failure caption to name what a Texas-only plate drops, California's case and the count. Neither row names the governor or the window's start, so neither stands in the way of the two changes.

| Item | What the record says | Record, address | Verdict |
|---|---|---|---|
| "In August 2025, Texas's Republican-led legislature passed a congressional map aimed at five more Republican seats, and the state's governor signed it." (22 words, my count) | H.B. 4, 89th Legislature, second called session, "Relating to the composition of the districts for the election of members of the United States House of Representatives from the State of Texas": the Senate passed it on 08/23/2025, and the history shows "Signed by the Governor 08/29/2025" | Texas Legislature Online, bill history, `https://capitol.texas.gov/BillLookup/History.aspx?LegSess=892&Bill=HB4` | Confirmed as written. The five-seat aim keeps its qualification in the plate's source line; I did not recheck it |
| "The count starts in January 2025, so the maps each state passed after the 2020 census sit outside it." | The plate's own source line for the count gives the window: "congressional maps passed between censuses, January 2025 to October 2026". The atlas's record for Loop R4a rests on "the 2025 to 2026 mid-decade redraws" | The plate `s-01-11-correct`; `work/extract/atlas-v7-data.json`, `loops.R4a.evidence_summary` | Confirmed as written |
| What else the window leaves out | Redraws passed in 2023 and 2024 sit outside the count too. One example: North Carolina's Senate Bill 757, "Realign Congressional Districts 2023", became Session Law 2023-145 on October 25, 2023 | North Carolina General Assembly, `https://www.ncleg.gov/BillLookUp/2023/S757` | A fuller form, if ED wants it: "The count starts in January 2025, so the maps each state passed after the 2020 census, and any redrawn through 2024, sit outside it." I did not count the redraws of 2023 and 2024, so print no number for them |

### F7 (FE3-10): the six civic glosses. For ED

Verdict: four are **confirmed as written** (docket, rate case, roll call, fiscal year). Two are **confirmed with a change of words** (public comment, primary).

| Gloss as proposed | The public body's own words | Record, address | Verdict |
|---|---|---|---|
| "docket: the public file of documents and comments on a rule" | "A docket is a collection of documents made available by an agency for public viewing. Often associated with an opportunity for public comment, EPA dockets consist of materials used in a rulemaking or other agency action." | U.S. Environmental Protection Agency, "About EPA Dockets", `https://www.epa.gov/dockets/about-epa-dockets` | Confirmed as written. An agency also opens a docket for an action that is not a rule, and a utility commission or a court keeps dockets too; the gloss fits the rule pieces |
| "rate case: a state commission's formal review of a utility's request to change what it charges" | "Through the General Rate Case (GRC) process, the CPUC reviews electric utility investments plans, operating costs, and financial assumptions before they enter rates." The page goes on: utilities submit proposed budgets, other parties review them, and the commission "approves only those costs it finds just and reasonable" | California Public Utilities Commission, "General Rate Case", `https://www.cpuc.ca.gov/industries-and-topics/electrical-energy/electric-rates/general-rate-case` | Confirmed as written |
| "public comment: the part of a meeting when residents may speak" | "The public may address the city council during the Public Comment portion of a council regular meeting." Florida's law gives the right to "Members of the public", not to residents alone: "Members of the public shall be given a reasonable opportunity to be heard on a proposition before a board or commission." | City of Littleton, Colorado, "Public Comment", `https://www.littletonco.gov/Government/Littleton-Leadership/Meeting-Procedures-and-Public-Participation/Public-Comment` (read through the session's web fetch tool); Florida Statutes 286.0114(2), `http://www.leg.state.fl.us/statutes/index.cfm?App_mode=Display_Statute&URL=0200-0299/0286/Sections/0286.0114.html` | **Confirmed with a change of words.** Print: "public comment: the part of a meeting when members of the public may speak". The term has a second use in our pieces, the written comments an agency takes on a proposed rule (see F9). The gloss covers the meeting sense alone |
| "primary: the election that chooses each party's candidate" | "Primary Election: Election held to determine which candidate will represent a political party for a given office in the general election." The same glossary holds a second kind: "Nonpartisan Primary: Primary election held to narrow the field of candidates in non-party-specific contests." | U.S. Election Assistance Commission, "Glossary of Election Terminology", pages 72 and 58 of the PDF, `https://www.eac.gov/sites/default/files/glossary_files/Glossary_of_Election_Terms_EAC.pdf` | **Confirmed with a change of words.** The gloss is true of a party primary and untrue of a nonpartisan or top-two primary, which the kit's open primaries sheet is about. Print: "primary: the election that narrows the field before the general election, in most states by choosing each party's candidate" |
| "roll call: a vote that records each member's name" | "roll call vote: A vote in which each senator or representative votes "yea" or "nay" as his or her name is called by the clerk. Sometimes referred to as the "yeas and nays."" The Senate's voting page adds that the clerk "records the votes on a tally sheet" | U.S. Senate, Glossary, `https://www.senate.gov/about/research-tools/glossary.htm`; "About Voting", `https://www.senate.gov/about/powers-procedures/voting.htm` | Confirmed as written |
| "fiscal year: the 12 months a budget covers" | "fiscal year: The accounting period for the federal government that begins on October 1 and ends on September 30. The fiscal year is designated by the calendar year in which it ends". USAGov: "The federal government's fiscal year runs from October 1 of one calendar year through September 30 of the next." | U.S. Senate, Glossary (same address); USAGov, "The federal budget process", `https://www.usa.gov/federal-budget-process` | Confirmed as written. Where a piece names a federal fiscal year, the writer adds its dates, since it starts on October 1 of the year before |

The election glossary's page numbers are the folios printed at the foot of its pages 72 and 58, which match the PDF's own page count. The PDF's properties give July 2021 as its date.

### F8 (B14, FE10-12): the three device steps. For AL, ED and EC

Verdict: the Chrome script and the iPhone step are **confirmed as written**, each with one small note. The Windows step is **confirmed with a change of words**: Microsoft names Desert as a built-in theme, and no Microsoft page I reached says it is a light theme.

I read the makers' pages. I ran none of the steps on a device, so the plate keeps its mark: written from the makers' menus and not checked on a device.

| Step as proposed | The maker's own words | Record, address | Verdict |
|---|---|---|---|
| Windows: "Then choose Desert, a light theme, press Apply and look again, since a mark drawn in a pale color can vanish on a light ground." | "Select the Start button, and then select Settings > Accessibility > Contrast themes. To turn on contrast themes, select the theme you want from the Contrast themes drop-down menu, and then select the Apply button." And: "users can choose one of four built-in themes: Aquatic, Desert, Dusk, and Night sky." Neither page says which themes are light | Microsoft Support, "Change color contrast in Windows", `https://support.microsoft.com/en-us/windows/change-color-contrast-in-windows-fedc744c-90ac-69df-aed5-c8a90125e696`; Microsoft Learn, "Contrast themes", `https://learn.microsoft.com/en-us/windows/apps/design/accessibility/high-contrast-themes`; Microsoft Support, "Make Windows easier to see" | **Confirmed with a change of words.** The menu path, the theme's name and the Apply button are confirmed. "A light theme" is not. Print: "Then choose each of the other themes in turn, Aquatic, Desert and Dusk, press Apply and look again, since a mark drawn in a pale color can vanish on a light ground." If AL wants one theme alone, a person at a Windows 11 machine confirms first that Desert is the light one |
| Chrome: "1. In Chrome, open Settings, then Appearance, and set Font size to Very large. 2. Reload the page and look ... 3. Set Font size back to Medium." | "At the top right, click More, Settings. Click Appearance. ... Change font size: Next to "Font size," click the Down arrow. Then select the font size you want." Chrome's own source names the five choices: "Very small", "Small", "Medium (Recommended)", "Large", "Very large" | Google Chrome Help, "Change text, image & video sizes (zoom)", `https://support.google.com/chrome/answer/96810?hl=en`; Chromium source, `chrome/app/shared_settings_strings.grdp`, `https://chromium.googlesource.com/chromium/src/+/main/chrome/app/shared_settings_strings.grdp` | Confirmed as written. The menu shows the last choice as "Medium (Recommended)", so step 3 may read "Set Font size back to Medium (Recommended)". Google's page warns: "Some websites don't let browsers change only the text size." |
| iPhone: "7. Open Settings, then Accessibility, and turn on Voice Control. Say "Show names", then say "Tap" and the words on a control. Each control answers to the words it shows." | "Go to Settings and select Accessibility. Select Voice Control, then select Set up Voice Control. A download will begin in the background." "To interact with items on your screen, speak an action, such as "Tap" then speak the name of the item." "If you're not sure what the name of the item is, you can say, "Show names" to display an overlay with the item names." | Apple Support, "Use Voice Control on your iPhone, iPad, or iPod touch", `https://support.apple.com/en-us/111778`; iPhone User Guide, "Use Voice Control to interact with iPhone", `https://support.apple.com/guide/iphone/use-voice-control-iph2c21a3c88/ios` | Confirmed as written. The first time, the phone asks to set up Voice Control and downloads a file, and Apple says to be on Wi-Fi for it. The last sentence, "Each control answers to the words it shows", is the pass condition we set, not Apple's words |

The existing Windows step 5 ("on Windows 11, open Settings, then Accessibility, then Contrast themes, choose Night sky and press Apply") matches Microsoft's page as it reads today.

Two names the accessibility lead asked for (its request R-AL5), added at 02:28 UTC. Each record was read on December 10, 2026.

| Name asked for | The maker's own words | Record, address | Verdict |
|---|---|---|---|
| (a) The light contrast theme on Windows 10 | The support page's Windows 10 part names no theme: "Select the Start button, and then select Settings > Ease of Access > High contrast. ... Select the theme that works best for you from the Choose a theme dropdown menu." Another Microsoft page gives the names: "forced-colors works with Windows high contrast mode in Windows, located in Ease of Access within Settings. There are two default themes to test high contrast, High Contrast Black and High Contrast White." | Microsoft Support, "Change color contrast in Windows", Windows 10 part, `https://support.microsoft.com/en-us/windows/change-color-contrast-in-windows-fedc744c-90ac-69df-aed5-c8a90125e696`; Microsoft Learn, "Supporting Windows High contrast mode with Fluent UI Web Components", `https://learn.microsoft.com/en-us/fluent-ui/web-components/design-system/high-contrast` | **Not confirmed from the support page**, which names no theme, so no name prints on its authority. **Confirmed from Microsoft Learn as a name:** "High Contrast White", one of the two default themes of the high contrast mode found under Ease of Access in Settings, which is Windows 10's path. No Microsoft sentence I read calls it light; its name is the only sign. If it prints, print the name alone, as in "choose High Contrast White from Choose a theme", and cite the Learn page |
| (b) The size Chrome's "Very large" sets | The Font size menu's five choices and their values: "{value: 9, name: loadTimeData.getString('verySmall')}", 12 for small, 16 for medium, 20 for large, "{value: 24, name: loadTimeData.getString('veryLarge')}". The menu writes the setting `webkit.webprefs.default_font_size`, and Chrome's own fonts page draws that setting as "font-size:${this.defaultFontSizePref_?.value \|\| 0}px". Google's help page gives no number | Chromium source, main branch, `chrome/browser/resources/settings/appearance_page/appearance_page.ts`, `appearance_page.html.ts` and `appearance_fonts_page.html.ts`, each under `https://chromium.googlesource.com/chromium/src/+/main/`; Google Chrome Help, `https://support.google.com/chrome/answer/96810?hl=en` | **Confirmed: 24 px**, against 16 px at Medium. It is the default size a page's text starts from, so a page's text grows by half only where its sizes are set relative to that default. I read the source and did not open Chrome's menu |

### F9 (FE13-04): the Federal Register lists documents open for comment. For ED

Verdict: **confirmed as written.** The builders line may print: "Find a dated step in the Federal Register's list of documents open for comment, and check its closing date on the day the piece goes out."

| Item | What the record says | Record, address | Verdict |
|---|---|---|---|
| The list exists and carries each closing date | The Register's own search, asked for comment closing dates from today on, answers "Documents with a comment closing date on or after 12/10/2026", 944 documents, and each record carries a `comments_close_on` date. The first one today: "Information Collection: Licenses, Certifications, and Approvals for Nuclear Power Plants", closing 2027-02-08 | Office of the Federal Register, FederalRegister.gov API, `https://www.federalregister.gov/api/v1/documents.json` with `conditions[comment_date][gte]=2026-12-10` | Confirmed as written |
| The words a producer sees on the page | The site sent my client to its gate page (`unblock.federalregister.gov`), so I did not see the page's own label for the list | `https://www.federalregister.gov/` | Not read. The line does not quote a label, so nothing rests on it |

### F10 (B12, FE4-06): the six lines the new plate quotes. For ED and DD

Verdict: five of the six lines stand today **word for word** where I name them. One stands word for word in the kit and under a different rule than the row cites (line 6). Apply 2 and Apply 3 change none of the six lines themselves, by what B08 and B25 name.

| Line as the plate quotes it | Where it stands today, word for word | Its source | Does Apply 2 or 3 change it? |
|---|---|---|---|
| 1. "Why is my electric bill going up?" | Chapter 01's opener (`s-01-opener`), Rule 01.21's plates, Rule 01.13's plate, Rule 02.2's pair, the plate `s-01-pieces`, chart S68's spec, and in the kit the home page (A06) and the atlas home (A11) | The atlas's everyday answer PW03, "Electric and utility bills", field `question` (`work/extract/atlas-v7-data.json`) | No |
| 2. "A regulator or a board approves your rate." | Rule 02.2's pair, on the After side (`s-02-2-pair`), the plate `s-01-pieces`, chapter 06's type plates, and in the kit the home page's Connect card (A06) | Our rewrite of the atlas's line "Your rate is approved by a regulator or a board." (PW03, `short_answer`), as Rule 02.2's Before side quotes it | No |
| 3. "Maria T., a resident and home health aide" (Illustrative) | The kit: Research brief 01, page 5 (export A44), from `phase4_ch24_words.py` line 207, and the same words in chapter 24's spread, beside the label Illustrative. No rule plate in chapters 01 to 23 holds it | DR-353's worked example; an invented person, labeled | No. B25 changes the quotation above this line and keeps the attribution ("The attribution stays", FE4-03) |
| 4. "She is free for none of the 40 hours a week the service is open." (Illustrative) | Chart S109's title (`work/build/chart-kit/specs/s109.json`) and the brief's page 7 (`phase4_ch24_words.py` line 294). The chart's own label reads "Illustration" | Invented figures in the brief's data file, labeled | No. B25 names S110's label and not S109's title. FE4-01's new sentence on page 17 leans on this zero |
| 5. "The House passed it 409 to 2 under a suspension of the rules, which needs two-thirds of those voting." | The kit: export A35, slide 4 of the carousel and picture 3 of the X post (`work/build/app-kit/plates/a35.json`). In the guide's own plates it stands only on Rule 23.7's failure plate, split across two slides | Library of Congress, Congress.gov, S. 146, 119th Congress, actions: "On motion to suspend the rules and pass the bill Agreed to by the Yeas and Nays: (2/3 required): 409 - 2 (Roll no. 104)", April 28, 2025; the record runs from January 16 to May 19, 2025. Read today at `https://api.congress.gov/v3/bill/119/s/146/actions` | No. B08 redraws slide 6 and the X post's last picture, and this line sits on slide 4 and picture 3. B08 does change Rule 23.7's "Last slide" row, which the plate's row cites |
| 6. "Send a written comment by 5 p.m. Wednesday, March 3, 2027." (Illustrative) | Rule 01.22's correct and failure plates, chapter 01's opener and `s-01-pieces`, each labeled Illustrative. Rule 02.24's own plate, which the row cites, holds a longer line: "Send a written comment to the Alder County Board of Supervisors by 5 p.m. Wednesday, March 3, 2027." | An invented county and date, labeled. March 3, 2027 falls on a Wednesday | No. B08 adds an exception to Rule 02.24 (a step with no date) and leaves this line |

Three things for ED:

- Line 6: quote Rule 02.24's longer line, or keep the short one and cite Rule 01.22 beside Rule 02.24. As proposed, the row quotes words Rule 02.24's plate does not hold.
- Line 5: the plate may say the line is from our carousel on S. 146. A reader who follows the row's rule number to chapter 23 meets these words on the failure plate first.
- The rules the rows cite exist and say what the rows need: Rule 16.10 ("Make each video answer one question"), Rule 20.7 ("Build an article from its question to its step"), Rule 02.2 ("Name who acts"), Rule 02.25 (names "the office that decides"), Rule 13.8 (labels an invented item), Rule 11.1 (six numbered steps), Rule 23.7 (one whole step a slide) and Rule 02.24 (one next step, with its date). I read each title and first sentence in the chapter files today. I did not read house rule H04's sentence against the row.

## Words for owners, in one place

Each line below repeats a verdict from "Facts", so an owner can copy without reading the tables.

**For DV**

- S30's four labels: print as proposed. "2017 tax law", "2021 relief law", "The 2021 rules lapsed", "2025 tax law".
- S02 on the drawing: print as proposed. "Both measures: 13.4% in 2025. A July 2025 law set the child tax credit at up to $2,200 per child."
- S02 in the notes: change of words. "Under Public Law 119-21, at most $1,700 of the credit per child is refundable for 2025 and 2026, and only above $2,500 in earnings."
- S27's title: print the brief's. "In dollars not adjusted for inflation, home prices rose in every state and DC from 1991 to 2026."
- S27's first note: print as proposed. "Montana's index reached 742 and Utah's 725, each more than seven times its level in early 1991, in dollars not adjusted for inflation."

**For ED**

- Rule 13.8's two plates (F1): print as proposed. "The cap has applied since January 2023, under Public Law 117-169, the August 2022 budget law."
- Rule 01.16's source line (F2): change of words. "The first is a working paper by university economists, and the second is a standing analysis by a think tank that labor unions helped found and help fund."
- Rule 01.11's Texas sentence (F3): print as proposed. The window sentence: print as proposed, or the fuller form in F3.
- Rule 01.24's deck (F4): print as proposed. The tracker's note on how the bill came to hold both parts cannot cite H. Rept. 119-479; the words and the source that hold are in F4.
- The six glosses (F7): four as proposed; "public comment: the part of a meeting when members of the public may speak"; "primary: the election that narrows the field before the general election, in most states by choosing each party's candidate".
- The builders line in Rules 22.5 and 23.12 (F9): print as proposed.
- The new plate (F10): line 6 is not word for word under Rule 02.24; see the three notes under F10.

**For AL, ED and EC**

- Rule 19.9's Windows step (F8): change of words. "Then choose each of the other themes in turn, Aquatic, Desert and Dusk, press Apply and look again, since a mark drawn in a pale color can vanish on a light ground."
- The Chrome script and the iPhone step (F8): print as proposed. Step 3 may name the menu's own words, "Medium (Recommended)".


## Requests

- To the main session: F4's finding on FE11-08 part (c) belongs to Apply 2, which draws A06. Please carry it there with the source that holds (H. Res. 1438 and H. Rept. 119-755).
- To the main session: the section number in S30's data file (register row 2 below) needs an owner. The file is `work/build/data/govinfo-child-tax-credit-by-law.csv`, with its sidecar.
- To ED: please read the rotation log's words in the kit's README, and say if "Our reading" cells should wait for a record before they print there.

## Routine calls

- D5-xxx | The kit's rotation log has one row for each example a piece carries: a piece with several examples of its own has several rows, and a piece that shows only the identity has a row that says so | Rule 01.12 logs by example and the brief asks for a row for each piece; 56 rows cover all 47 content files
- D5-xxx | The log counts 24 examples: a chart or record used on several pieces counts once, and the explainer, letter, slides, poster and tent for the hearing on H.99011 count as one | Rule 01.9's own words and DR-415
- D5-xxx | A chart-drawn example takes its domain from the chart's own spec, the atlas's four views take D4-164's rotation, and Loop R18 takes the atlas's records for its two variables | The record first; my reading only where no record files the example (A01)
- D5-xxx | Four coalition cells in the log rest on my reading and say so in the cell ("Our reading") | Rule 01.12 leaves no field blank, and the brief asks me to say which fields are mine
- D5-xxx | The rotation log is the README's last section, after the run orders | Nothing above it moves, and no script or plate reads the README's text (I searched the kit, its tools and the page build)
- D5-xxx | I read no archive copy of a page whose site refused my client (epi.org) | The site's own gate; the session's permission check also stopped the attempt. F2 prints only what the institute's own history document and its domain's search result hold
- D5-xxx | S02's note names the years, "for 2025 and 2026" | The law sets $1,400 raised yearly for inflation; $1,700 is the IRS's figure for those two years
- D5-xxx | "public comment" takes "members of the public" in place of "residents" | The city's page and the state law I read give the right to the public, not to residents alone
- D5-xxx | "primary" gains "in most states" | The Election Assistance Commission's glossary holds a nonpartisan primary beside the party kind, and the kit's own explainer is about primary types

## Measures

- FE11-16, the kit's rotation log (README, no page bytes): +16,075 bytes in 1 changed file(s) of 1 named (RL)

The README is no input of any plate and no page embeds it, so the page gains no bytes. No generator ran in my work.

## Not made

| Code | Source | Where | What is wrong | Suggested fix | Why not made | Status |
|---|---|---|---|---|---|---|
| RL-A1-1 | F6, the research lead, December 10, 2026 | Chart S27 and its data file, `work/build/data/fhfa-house-price-index-by-state.csv` | FHFA has published a newer release than the one the chart cites (August 25, 2026). The live file runs through the third quarter of 2026 and revises the second quarter to Montana 741.78 and Utah 723.79, so Utah rounds to 724 where the chart prints 725 | Refresh the file and the chart's figures to the newest release in the chart pass, or keep the cited release and its date, which is true as printed | Apply 1 changes no data file; the title and note hold in both releases | Open, for chat 17 |
| RL-A1-2 | F5, the research lead, December 10, 2026 | `work/build/data/govinfo-child-tax-credit-by-law.csv`, the 2026 row's `law` field, and its sidecar's `title_or_table`; printed in S30's table | The citation reads "IRS Revenue Procedure 2025-32, sec. 3.05". In the PDF as read today the child tax credit paragraph is section 4.05 | Change "sec. 3.05" to "sec. 4.05" in both files and rerun S30 | The data file has no writer in this chat, and DV's list holds S30's spec alone | Open, for the main session to place |
| RL-A1-3 | F4, FE11-08 part (c) | The tracker's notes on A06 | The finding sources the sentence on how H.R. 7008 came to hold both parts to H. Rept. 119-479, which never mentions the photo ID section | Use the words in F4 and cite H. Res. 1438, section 8, and H. Rept. 119-755 | A06 is an export; DR-470 gives it to Apply 2 | Open, for Apply 2 |
| RL-A1-4 | F2, FE11-17 | Rule 01.16's source line | The reviewer's words "lists labor unions among its funders" and any funding share could not be read from the institute's About page, which refused my request (HTTP 403) | A person opens `https://www.epi.org/about/` in a browser and reads the funders list; the line can then name a share and its year | I could not open the page and did not go around its gate | Open; the changed words in F2 print meanwhile |
| RL-A1-5 | F8, FE10-12 | Rule 19.9's Windows step | "Desert, a light theme" rests on no Microsoft page I reached | A person at a Windows 11 machine opens Settings, Accessibility, Contrast themes and confirms which theme has a light ground | No device in this chat (DR-202 also keeps reader tests out) | Open; the changed words in F8 print meanwhile |
| RL-A1-6 | FE11-16, the rotation log | `work/build/app-kit/README.md`, four coalition cells (A12, A13, A14, A45) | Each rests on my reading, marked "Our reading" | Read a record for each before a kit ships: sponsors and votes for a recent indexed wage bill, an FEC bill and a term limits measure, and the backers of record for an open primaries measure | Each needs its own search, and the brief asked for the log first | Open, for Phase 5 |
| RL-A1-7 | FE11-16 | Chapter 28's checklist | The line "Before a kit ships, its rotation log is filled and counted, the coalition column included." has no home yet | Add it when chat 18 writes chapter 28 | Chapter 28 does not exist yet (the finding's own note) | Open, for chat 18 |

## Tested

- Read the text of Public Laws 115-97, 117-2, 117-169 and 119-21 on govinfo and found each section named in F1 and F5 by script.
- Read Rev. Proc. 2024-40 and Rev. Proc. 2025-32 as PDFs from irs.gov, converted to text, and found the child tax credit paragraphs and their section numbers.
- Ran a script over all 7,384 rows of S27's data file: every state and DC above its 1991 level in the second quarter of 2026, on both the seasonally adjusted index and the other; Montana and Utah the two highest. Ran the same two tests on FHFA's live file.
- Read S02's 2025 figures from the chart's own data file (13.4 on both measures).
- Read H.R. 7008's record, titles, cosponsors, actions and committees through the Congress.gov API, and its four text versions, H. Rept. 119-479, H. Res. 1438 and H. Rept. 119-755 on govinfo. Searched the introduced and reported texts and the committee report for "photo" and "identification": none.
- Read H.R. 5376's titles (117th Congress) and S. 146's actions (119th Congress) through the same API.
- Read Texas H.B. 4's history on the Texas Legislature's site and North Carolina's S.B. 757 on the General Assembly's site.
- Read the Economic Policy Institute's history document in full text, and Crossref's record for the working paper.
- Read the definitions quoted in F7 on each body's own page or file, and the three makers' support pages in F8, with Chrome's option names in Chromium's source.
- Asked the Federal Register's API for documents with a comment closing date from December 10, 2026 on: 944.
- Searched the guide's 888 specimen files, its chapter files, the 108 chart specs and the kit's 47 specs and 45 plate files for each of F10's six lines, with curly quotes and entities folded.
- Counted the rotation log by script: 56 rows, all 47 content files present, seven cells a row, and the domain table adding to 23.
- Checked that no script, plate or page build reads the README's text, and ran `git status` and `git diff --stat` on the README alone: 119 lines added, none changed.

## Not tested

- No step in F8 was run on a device.
- The Economic Policy Institute's About page, its "Describing EPI" page and its page "The Productivity-Pay Gap" (HTTP 403), and NBER's page for the working paper (an outage notice). What I know of the first three comes from a search limited to the institute's domain.
- The Census Bureau's own tables for S02; I checked the chart's data file, not the Bureau's site today.
- The five-seat aims in Rule 01.11's plates, California's line and the count of eight maps: not rechecked.
- The authors' affiliations on Rule 01.16's plate: not reread today.
- House Rule XV's words on "two-thirds of those voting" for F10's line 5; the record I read says "(2/3 required)".
- The Federal Register's web page as a producer sees it (the site sent my client to its gate page); the API answered.
- Congress.gov's glossary and GAO's budget glossary (both refused my client); the Senate's glossary served in their place.
- The exports themselves: I read the kit's plates and specs for the rotation log, not the PNG and PDF files.
- Massachusetts's Question 3 result, which the explainer A45 prints: outside my list, not checked.
- The four "Our reading" cells in the rotation log, against any record.
- House rule H04's sentence against the new plate's fourth row.
