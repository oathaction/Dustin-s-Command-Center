"""Apply 3, the identity landing map, and the tool that places candidates in a project copy (December 15, 2026).

The map lists every candidate in work/boards/apply-3/candidate-masters/ with the decision it belongs to, the asset path
it becomes on a yes, and the file in use today that it replaces (None for a new file). It is the one source for the
landing list in the identity designer's notes.

  python3 -I work/build/scripts/apply/apply3_identity_land.py --map            write the map as JSON beside the candidates
  python3 -I work/build/scripts/apply/apply3_identity_land.py --root R --mode scratch [--only C1,C2,...]
        For a scratch copy only (the brief's rule 9). Writes each candidate OVER the file it replaces, so the scratch
        copy's unchanged renderers draw it, and adds each new file at its landing path. Refuses the repository itself.
  python3 -I work/build/scripts/apply/apply3_identity_land.py --root R --mode land --date YYYYMMDD --only C1,...
        Stage 2 only, after the main session writes "identity answer logged", for the decisions Dustin confirmed by
        name. Writes each candidate to its landing path under a new dated name, with the proposal sentence taken out of
        its title. It never changes or removes a file that is there today: the engineer moves a replaced fit to its
        family's _archive/ folder and points each reader at the new name, from the landing list.

A candidate that carries two decisions (L3's print lockup: C1 and C4; the hinge diagram's display master: C5 and C4; the
lockup files of C3, which take C4's edge and, for L6, C1's lockmark) lands with its first decision. If Dustin refuses
C4 or C1, rerun the candidate scripts with --without-c4 or --without-c1 before landing.
"""
import argparse
import json
import pathlib
import re
import sys

HERE = pathlib.Path(__file__).resolve()
REPO = HERE.parents[4]
CAND = REPO / "work/boards/apply-3/candidate-masters"
A = "work/build/assets/"
I = A + "identity/"
D0 = "20261215"


def twins(dec, cand, new, old, folder_old="prussian", also=None):
    """A master and its all-White twin in prussian/."""
    stem_new = pathlib.PurePosixPath(new).stem
    rows = [(dec, cand, I + new, (I + old) if old else None)]
    old_p = None
    if old:
        old_p = I + f"prussian/{pathlib.PurePosixPath(old).stem}-Prussian-White.svg"
    rows.append((dec, cand + "-Prussian-White", I + f"prussian/{stem_new}-Prussian-White.svg", old_p))
    return rows


MAP = []
# C1
MAP += twins("C1", "Lockmark-Smooth-Display", "lockmark/{D}_Lockmark-Smooth-Display-Master.svg", None)
MAP += twins("C1", "Lockmark-Smooth-Small", "lockmark/{D}_Lockmark-Smooth-Small-Master.svg", None)
MAP += twins("C1", "L3-Horizontal-Print", "lockups/{D}_L3-Horizontal-Print-Master.svg", "lockups/20261110_L3-Horizontal-Print-Master.svg")
# C2
MAP += twins("C2", "Wordmark-16px", "wordmark/{D}_Wordmark-16px-Master.svg", "wordmark/20261028_Wordmark-16px-Master.svg")
MAP += twins("C2", "Wordmark-24px", "wordmark/{D}_Wordmark-24px-Master.svg", "wordmark/20261028_Wordmark-24px-Master.svg")
for px in (16, 24):
    MAP += twins("C2", f"S1-Stacked-{px}px", f"lockups/{{D}}_S1-Stacked-Master-{px}px.svg", f"lockups/20261107_S1-Stacked-Master-{px}px.svg")
    MAP.append(("C2", f"S1-Stacked-{px}px-Charcoal", I + f"lockups/{{D}}_S1-Stacked-Master-{px}px-Charcoal.svg",
                I + f"lockups/20261107_S1-Stacked-Master-{px}px-Charcoal.svg"))
MAP += twins("C2", "L3-Horizontal-Masthead", "lockups/{D}_L3-Horizontal-Master.svg", "lockups/20261110_L3-Horizontal-Master.svg")
# C3
for cand, name in (("L4-Monogram-And-Tagline", "L4-Monogram-And-Tagline"), ("L5-Wordmark-And-Tagline", "L5-Wordmark-And-Tagline"),
                   ("L6-Editorial-Signature", "L6-Editorial-Signature"), ("L7-Section-Masthead-Explain", "L7-Section-Masthead-Explain"),
                   ("L7-Section-Masthead-Track", "L7-Section-Masthead-Track"), ("L7-Section-Masthead-Connect", "L7-Section-Masthead-Connect"),
                   ("L7-Section-Masthead-Act", "L7-Section-Masthead-Act")):
    MAP += twins("C3", cand, f"lockups/{{D}}_{name}-Master.svg", None)
# C4
MAP += twins("C4", "Amp-B-Display", "ampersand/{D}_Amp-B-Display-Master.svg", "ampersand/20261028_Amp-B-Display-Master.svg")
MAP += twins("C4", "Wordmark-Display", "wordmark/{D}_Wordmark-Display-Master.svg", "wordmark/20261028_Wordmark-Display-Master.svg")
MAP += twins("C4", "S1-Stacked-Display", "lockups/{D}_S1-Stacked-Master.svg", "lockups/20261107_S1-Stacked-Master.svg")
MAP.append(("C4", "S1-Stacked-Display-Charcoal", I + "lockups/{D}_S1-Stacked-Master-Charcoal.svg", I + "lockups/20261107_S1-Stacked-Master-Charcoal.svg"))
MAP += twins("C4", "L8-Monogram", "lockups/{D}_L8-Monogram-Master.svg", "lockups/20261028_L8-Monogram-Master.svg")
MAP += twins("C4", "Hinge-Badge-Display", "badge/{D}_Hinge-Badge-Display-Master.svg", "badge/20261028_Hinge-Badge-Display-Master.svg")
MAP += twins("C4", "Hinge-Diagram-V2-Compact", "hinge/{D}_Hinge-Diagram-V2-Compact-Master.svg", "hinge/20261028_Hinge-Diagram-V2-Compact-Master.svg")
# C5
MAP += twins("C5", "Hinge-Diagram-V2-Display", "hinge/{D}_Hinge-Diagram-V2-Display-Master.svg", "hinge/20261028_Hinge-Diagram-V2-Display-Master.svg")
# B35
for cid, word in (("CL-019", "Explain"), ("CL-020", "Track"), ("CL-021", "Connect"), ("CL-022", "Act")):
    for ed in ("Black", "Red-Black"):
        MAP.append(("B35", f"Pillar-Icon-{cid}-{word}-48px-Fit-{ed}", A + f"pillar-icons/svg/{{D}}_Pillar-Icon-{cid}-{word}-48px-{ed}.svg", None))
MAP.append(("B35", "Civic-Line-CL-032-Local-Reporting-24px-Fit", A + "civic-line-v6/fit-24/{D}_Civic-Line-CL-032-Local-Reporting-24px-Fit-Black.svg",
            A + "civic-line-v6/fit-24/20261111_Civic-Line-CL-032-Local-Reporting-24px-Fit-Black.svg"))
MAP.append(("B35", "Civic-Line-CL-039-Feed-Ranking-24px-Fit", A + "civic-line-v6/fit-24/{D}_Civic-Line-CL-039-Feed-Ranking-24px-Fit-Black.svg",
            A + "civic-line-v6/fit-24/20261111_Civic-Line-CL-039-Feed-Ranking-24px-Fit-Black.svg"))
MAP.append(("B35", "Utility-Search-24px", A + "utility/svg-24/{D}_Utility-Search-24px.svg", A + "utility/svg-24/20261110_Utility-Search-24px.svg"))

PROPOSAL = re.compile(r"(\.?) ?Candidate of December 15, 2026, a proposal\. Not a master: the approved (?:masters|drawings) stay in force until "
                      r"Dustin Cathcart answers by name(\.?)")


def rows(date=D0):
    return [{"decision": d, "candidate": f"{D0}_{c}-Candidate.svg", "becomes": n.replace("{D}", date), "replaces_in_use": o} for d, c, n, o in MAP]


def final(svg):
    """The candidate with the proposal sentence out of its title or description."""
    # a title ends with no full stop, as today's titles do; a description or a comment keeps its last sentence's full stop
    out = PROPOSAL.sub(lambda m: "." if (m.group(1) and m.group(2)) else "", svg)
    assert "a proposal" not in out
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--map", action="store_true")
    ap.add_argument("--root")
    ap.add_argument("--mode", choices=("scratch", "land"))
    ap.add_argument("--date", default=D0)
    ap.add_argument("--only", default="")
    a = ap.parse_args()
    listed = {f"{D0}_{c}-Candidate.svg" for _d, c, _n, _o in MAP}
    on_disk = {p.name for p in CAND.glob("*.svg")}
    if listed != on_disk:
        print("NOT IN THE MAP:", sorted(on_disk - listed), "\nNOT ON DISK:", sorted(listed - on_disk))
        sys.exit(1)
    if a.map:
        (CAND / f"{D0}_Landing-Map.json").write_text(json.dumps(rows(a.date), indent=1))
        print(f"{len(MAP)} candidates in the map, all on disk")
        return
    root = pathlib.Path(a.root).resolve()
    only = {x for x in a.only.split(",") if x}
    if a.mode == "scratch" and root == REPO:
        sys.exit("refused: --mode scratch writes over today's files and is for a scratch copy only")
    n = 0
    for r in rows(a.date):
        if only and r["decision"] not in only:
            continue
        svg = (CAND / r["candidate"]).read_text()
        targets = [r["becomes"]]
        if a.mode == "scratch" and r["replaces_in_use"]:
            targets.append(r["replaces_in_use"])
        for t in targets:
            p = root / t
            if a.mode == "land" and p.exists():
                sys.exit(f"refused: {t} is there already")
            p.parent.mkdir(parents=True, exist_ok=True)
            p.write_text(final(svg))
            n += 1
    print(f"wrote {n} files under {root} ({a.mode})")


if __name__ == "__main__":
    main()
