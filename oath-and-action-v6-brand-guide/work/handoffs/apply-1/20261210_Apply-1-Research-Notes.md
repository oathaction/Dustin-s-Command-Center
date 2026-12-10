# Apply 1: research notes (RL)

Oath & Action Brand Guide, Edition 06. Research lead's notes for Apply 1. Started at 02:00 UTC on December 10, 2026 (clock read with `date -u`).

Every row below names the record I read, its address and the date I read it. A fact I could not confirm from the record is marked "not confirmed" and does not print.

## Status

- Notes file started, 02:00 UTC. Facts rows land one at a time, in the order of need: F5, F6, F4, F1, F2, F3, F7, F8, F9, F10.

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
| S02 for the notes, as proposed: "Public Law 119-21 makes at most $1,700 of the credit refundable, and only above $2,500 in earnings." | The law's own text sets the cap at $1,400, raised each year for inflation (24(h)(5) and the new 24(i)(1)). The IRS sets the year's figure: $1,700 for 2025 (Rev. Proc. 2024-40, section 3.05) and $1,700 for 2026 (Rev. Proc. 2025-32, section 3.05(2)). The $2,500 earnings floor came in with Public Law 115-97 (24(h)(6)), and Public Law 119-21 made it permanent by striking the 2025 end date | Public Law 119-21, section 70104(a), (c), (d); Public Law 115-97, section 11022; IRS, `https://www.irs.gov/pub/irs-drop/rp-24-40.pdf` and `https://www.irs.gov/pub/irs-drop/rp-25-32.pdf` | **Confirmed with a change of words.** Print: "Under Public Law 119-21, at most $1,700 of the credit per child is refundable for 2025 and 2026, and only above $2,500 in earnings." The figure is the law's $1,400 after the yearly inflation step, so the sentence names the years |

Two things for DV. S02's third note cites the atlas's repair log, entry RL35, for the credit amount, and that stands. The sidecar for S30 already says "$1,700 for 2025 and 2026", which matches the two revenue procedures.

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
| "primary: the election that chooses each party's candidate" | "Primary Election: Election held to determine which candidate will represent a political party for a given office in the general election." The same glossary holds a second kind: "Nonpartisan Primary: Primary election held to narrow the field of candidates in non-party-specific contests." | U.S. Election Assistance Commission, "Glossary of Election Terminology", pages 67 and 59 of the PDF, `https://www.eac.gov/sites/default/files/glossary_files/Glossary_of_Election_Terms_EAC.pdf` | **Confirmed with a change of words.** The gloss is true of a party primary and untrue of a nonpartisan or top-two primary, which the kit's open primaries sheet is about. Print: "primary: the election that narrows the field before the general election, in most states by choosing each party's candidate" |
| "roll call: a vote that records each member's name" | "roll call vote: A vote in which each senator or representative votes "yea" or "nay" as his or her name is called by the clerk. Sometimes referred to as the "yeas and nays."" The Senate's voting page adds that the clerk "records the votes on a tally sheet" | U.S. Senate, Glossary, `https://www.senate.gov/about/research-tools/glossary.htm`; "About Voting", `https://www.senate.gov/about/powers-procedures/voting.htm` | Confirmed as written |
| "fiscal year: the 12 months a budget covers" | "fiscal year: The accounting period for the federal government that begins on October 1 and ends on September 30. The fiscal year is designated by the calendar year in which it ends". USAGov: "The federal government's fiscal year runs from October 1 of one calendar year through September 30 of the next." | U.S. Senate, Glossary (same address); USAGov, "The federal budget process", `https://www.usa.gov/federal-budget-process` | Confirmed as written. Where a piece names a federal fiscal year, the writer adds its dates, since it starts on October 1 of the year before |

The page numbers for the election glossary are my count from the PDF's text and I did not check them against the printed folios; cite the entry names if in doubt.

### F8 (B14, FE10-12): the three device steps. For AL, ED and EC

Verdict: the Chrome script and the iPhone step are **confirmed as written**, each with one small note. The Windows step is **confirmed with a change of words**: Microsoft names Desert as a built-in theme, and no Microsoft page I reached says it is a light theme.

I read the makers' pages. I ran none of the steps on a device, so the plate keeps its mark: written from the makers' menus and not checked on a device.

| Step as proposed | The maker's own words | Record, address | Verdict |
|---|---|---|---|
| Windows: "Then choose Desert, a light theme, press Apply and look again, since a mark drawn in a pale color can vanish on a light ground." | "Select the Start button, and then select Settings > Accessibility > Contrast themes. To turn on contrast themes, select the theme you want from the Contrast themes drop-down menu, and then select the Apply button." And: "users can choose one of four built-in themes: Aquatic, Desert, Dusk, and Night sky." Neither page says which themes are light | Microsoft Support, "Change color contrast in Windows", `https://support.microsoft.com/en-us/windows/change-color-contrast-in-windows-fedc744c-90ac-69df-aed5-c8a90125e696`; Microsoft Learn, "Contrast themes", `https://learn.microsoft.com/en-us/windows/apps/design/accessibility/high-contrast-themes`; Microsoft Support, "Make Windows easier to see" | **Confirmed with a change of words.** The menu path, the theme's name and the Apply button are confirmed. "A light theme" is not. Print: "Then choose each of the other themes in turn, Aquatic, Desert and Dusk, press Apply and look again, since a mark drawn in a pale color can vanish on a light ground." If AL wants one theme alone, a person at a Windows 11 machine confirms first that Desert is the light one |
| Chrome: "1. In Chrome, open Settings, then Appearance, and set Font size to Very large. 2. Reload the page and look ... 3. Set Font size back to Medium." | "At the top right, click More, Settings. Click Appearance. ... Change font size: Next to "Font size," click the Down arrow. Then select the font size you want." Chrome's own source names the five choices: "Very small", "Small", "Medium (Recommended)", "Large", "Very large" | Google Chrome Help, "Change text, image & video sizes (zoom)", `https://support.google.com/chrome/answer/96810?hl=en`; Chromium source, `chrome/app/shared_settings_strings.grdp`, `https://chromium.googlesource.com/chromium/src/+/main/chrome/app/shared_settings_strings.grdp` | Confirmed as written. The menu shows the last choice as "Medium (Recommended)", so step 3 may read "Set Font size back to Medium (Recommended)". Google's page warns: "Some websites don't let browsers change only the text size." |
| iPhone: "7. Open Settings, then Accessibility, and turn on Voice Control. Say "Show names", then say "Tap" and the words on a control. Each control answers to the words it shows." | "Go to Settings and select Accessibility. Select Voice Control, then select Set up Voice Control. A download will begin in the background." "To interact with items on your screen, speak an action, such as "Tap" then speak the name of the item." "If you're not sure what the name of the item is, you can say, "Show names" to display an overlay with the item names." | Apple Support, "Use Voice Control on your iPhone, iPad, or iPod touch", `https://support.apple.com/en-us/111778`; iPhone User Guide, "Use Voice Control to interact with iPhone", `https://support.apple.com/guide/iphone/use-voice-control-iph2c21a3c88/ios` | Confirmed as written. The first time, the phone asks to set up Voice Control and downloads a file, and Apple says to be on Wi-Fi for it. The last sentence, "Each control answers to the words it shows", is the pass condition we set, not Apple's words |

The existing Windows step 5 ("on Windows 11, open Settings, then Accessibility, then Contrast themes, choose Night sky and press Apply") matches Microsoft's page as it reads today.

### F9 (FE13-04): the Federal Register lists documents open for comment. For ED

Verdict: **confirmed as written.** The builders line may print: "Find a dated step in the Federal Register's list of documents open for comment, and check its closing date on the day the piece goes out."

| Item | What the record says | Record, address | Verdict |
|---|---|---|---|
| The list exists and carries each closing date | The Register's own search, asked for comment closing dates from today on, answers "Documents with a comment closing date on or after 12/10/2026", 944 documents, and each record carries a `comments_close_on` date. The first one today: "Information Collection: Licenses, Certifications, and Approvals for Nuclear Power Plants", closing 2027-02-08 | Office of the Federal Register, FederalRegister.gov API, `https://www.federalregister.gov/api/v1/documents.json` with `conditions[comment_date][gte]=2026-12-10` | Confirmed as written |
| The words a producer sees on the page | The site sent my client to its gate page (`unblock.federalregister.gov`), so I did not see the page's own label for the list | `https://www.federalregister.gov/` | Not read. The line does not quote a label, so nothing rests on it |

## Requests

None yet.

## Routine calls

None yet.

## Measures

The rotation log adds no page bytes (it lives in the kit's README, which no page embeds). No generator runs in my work.

## Not made

None yet.

## Tested

To come.

## Not tested

To come.
