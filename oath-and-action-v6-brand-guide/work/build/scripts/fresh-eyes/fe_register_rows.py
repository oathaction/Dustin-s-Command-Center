"""Write the fresh-eyes review's findings into the deferred fixes register (DR-282, DR-458).

Usage, from the project folder:
  python3 -I work/build/scripts/fresh-eyes/fe_register_rows.py [--dry]

Reads work/handoffs/fresh-eyes/20261209_Synthesis-Map.json and the report's "Today and proposed, in brief" table, and
writes one section at the end of work/ledger/20261116_Deferred-Fixes-Register.md: one row for each named decision
(codes FE-B01 to FE-B39 and FE-C1 to FE-C6, so they never repeat an earlier board's B1), and one row for each finding
the plan does not put in a named decision. A second run replaces the section it wrote. No earlier row changes.
"""
import json
import re
import sys

REG = 'work/ledger/20261116_Deferred-Fixes-Register.md'
MAP = 'work/handoffs/fresh-eyes/20261209_Synthesis-Map.json'
REPORT = 'work/ledger/20261209_Fresh-Eyes-Elevation-Report.md'
HEAD = '## Fresh-eyes elevation review: the panel’s findings and the elevation plan (December 9, 2026)'
ROLE = {'FE1': 'brand strategist', 'FE2': 'identity designer', 'FE3': 'civic educator', 'FE4': 'storyteller', 'FE5': 'information designer', 'FE6': 'digital product designer',
        'FE7': 'motion director', 'FE8': 'editorial and print designer', 'FE9': 'social creative director', 'FE10': 'accessibility lead', 'FE11': 'trust red team',
        'FE12': 'simulated public panel', 'FE13': 'register analyst'}
WHY = {'A': 'Inside approved scope: approved with the plan (DR-465), and the apply pass makes it', 'A2': 'Inside approved scope, inside an approved export: approved with the plan (DR-465), and the apply pass makes it',
       'G': 'Dustin has already answered it and no chat has made it', 'D': 'Left for the finishing pass (DR-454)'}
STATUS = {'A': 'Approved with the plan (DR-465); open, the apply pass', 'A2': 'Approved with the plan (DR-465); open, the apply pass', 'G': 'Approved with the plan (DR-465); open, Apply 1', 'D': 'Open, the finishing pass',
          'X': 'Declined with the plan (DR-465); it returns on Dustin’s word'}
# Dustin's answers of December 10 (DR-465 to DR-469): which chat makes each named decision
APPLY = {**{f'B{n:02d}': 'Apply 2' for n in (1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 16, 23, 31, 32, 38)}, **{f'B{n:02d}': 'Apply 1' for n in (11, 12, 14, 15, 17, 18, 19, 33, 37)},
         **{f'B{n:02d}': 'Apply 3' for n in (13, 24, 25, 26, 27, 28, 29, 30, 35)}, 'B21': 'Apply 1 for its rule rows and chat 17 for the titles', 'B22': 'chat 17',
         **{f'C{n}': 'Apply 3' for n in range(1, 7)}}


def answered(b):
    if b == 'B20':
        return 'Option 4 (DR-468): the bio DR-100 names is built inside B03’s About page', 'Answered December 10; open, Apply 2'
    if b in ('B34', 'B39'):
        return 'Held by the plan Dustin approved (DR-469)', 'Held'
    if b == 'B36':
        return 'The studio did not recommend it, and the reply line leaves it out (DR-469)', 'Not approved; the Act icon stands'
    if b.startswith('C'):
        return 'Locked identity, approved by name (DR-467); the original stays in force until the proposed master is built and proved', f'Approved December 10; open, {APPLY[b]}'
    return 'Approved work, approved by name (DR-466); the apply pass makes it', f'Approved December 10; open, {APPLY[b]}'
HOLD = {'17': 'Open, Phase 5 (chat 17)', 'R': 'For relaunch', 'V': 'For the atlas V7.1 list', 'P': 'Open (waits on a printed proof)'}


def cell(s, n=260):
    s = re.sub(r'\s+', ' ', s.replace('|', '/')).strip()
    return s if len(s) <= n else s[:n - 1].rstrip() + '…'


def key(i):
    m = re.match(r'FE(\d+)-(\d+)', i)
    return (int(m.group(1)), int(m.group(2)))


def main():
    d = json.load(open(MAP, encoding='utf-8'))
    rep = open(REPORT, encoding='utf-8').read()
    # the table under "Today and proposed, in brief" alone: later tables in the report also open their rows with a decision's code
    part = rep.split('**Today and proposed, in brief.**', 1)[1].split('\n### ', 1)[0]
    brief = {m.group(1): (m.group(2).strip(), m.group(3).strip()) for m in re.finditer(r'^\| (B\d\d) \| (.+?) \| (.+?) \|$', part, re.M)}
    L = [HEAD, '',
         'Thirteen outside reviewers read the whole rebuild between Gate 4 and Phase 5’s first chat (DR-458). Their findings are in `work/handoffs/fresh-eyes/`, one review for each of FE1 to FE13, and '
         '`work/handoffs/fresh-eyes/20261209_Synthesis-Map.json` gives each finding its full words and its place in the plan. The plan is `work/ledger/20261209_Fresh-Eyes-Elevation-Report.md`. '
         'Dustin answered on December 10 (DR-465 to DR-469 in the decision log). Nothing below has been made yet: the apply chats make each approved row and mark it here. The decisions carry the codes FE-B01 to FE-B39 and FE-C1 to FE-C6 here, so they never repeat an earlier board’s B1.', '',
         '### The named decisions', '', '| Code | Source | Where | What is wrong | Suggested fix | Why not made | Status |', '|---|---|---|---|---|---|---|']
    for b, v in d['bundles'].items():
        today, prop = brief.get(b, ('See the report’s section 5', 'See the report’s section 5'))
        locked = b.startswith('C')
        if locked:
            f0 = d['findings'][v['members'][0]]
            today, prop = cell(f0['meets'], 240), cell(f0['elevation'], 240)
        L.append(f'| FE-{b} | Fresh-eyes panel: {", ".join(v["members"])} | {cell(v["names"], 200)} | {cell(today)} | {cell(v["title"] + ". " + prop, 300)} | '
                 f'{answered(b)[0]} | {answered(b)[1]} |')
    L += ['', '### The findings outside the named decisions', '', '| Code | Source | Where | What is wrong | Suggested fix | Why not made | Status |', '|---|---|---|---|---|---|---|']
    for i in sorted(d['findings'], key=key):
        f = d['findings'][i]
        o = f['outcome']
        if o in ('B', 'C'):
            continue
        who = i.split('-')[0]
        why = WHY.get(o) or f['note']
        status = HOLD[f['bundle']] if o == 'H' else STATUS[o]
        L.append(f'| {i} | Fresh-eyes panel, the {ROLE[who]} | {cell(f["where"], 150)} | {cell(f["meets"], 220)} | {cell(f["note"] or f["elevation"], 240)} | {cell(why, 240)} | {status} |')
    L += ['', '### The register analyst’s triage of the 381 rows that stood before this review', '',
          'FE13 gave each standing row one outcome, with its proof or reason and a decision number: 99 already fixed, 35 to elevate now (they feed FE13-01 to FE13-19 above), 142 for the finishing pass, 74 to decline and 31 that need Dustin’s word, 18 of them the relaunch checklist. '
          'The triage is section 7 of `work/handoffs/fresh-eyes/20261209_FE13-Register-Analyst-Review.md`. No earlier row of this register is marked yet: Phase 5’s sort writes each outcome back from that table before the register comes to Dustin (DR-454).', '']
    block = '\n'.join(L)
    t = open(REG, encoding='utf-8').read()
    i = t.find(HEAD)
    if i >= 0:
        t = t[:i].rstrip('\n') + '\n'
    out = t.rstrip('\n') + '\n\n' + block
    rows = sum(1 for l in L if l.startswith('| FE'))
    print(f'{rows} rows: {sum(1 for l in L if l.startswith("| FE-"))} decisions, {rows - sum(1 for l in L if l.startswith("| FE-"))} findings; em dashes {block.count(chr(0x2014))}')
    if '--dry' not in sys.argv:
        open(REG, 'w', encoding='utf-8').write(out)


if __name__ == '__main__':
    main()
