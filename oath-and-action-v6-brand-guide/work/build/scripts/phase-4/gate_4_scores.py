"""Gate 4: the creative director's last score for every Phase 4 item, read from the score files in time order.

Run from oath-and-action-v6-brand-guide/:
  python3 -I work/build/scripts/phase-4/gate_4_scores.py [--out JSON] [--md]

A later score for an item replaces an earlier one. Most scores live in the JSON files; three later looks wrote their
scores only in their Markdown reviews (chat 14d's look, chat 15c's second and third looks), so those rows are copied
here with the file and line they come from. Two items closed on the main session's look after the creative director's
last score under 4 (K4, D4-1031; C25-7, D4-1362); chat 16b's confirmation file, when it exists, replaces both.
"""
import argparse
import json
import os

H = "work/handoffs/phase-4/"
CRIT = ["craft", "clarity", "brand_fidelity", "usefulness", "evidence_honesty", "accessibility"]
FOUR = dict.fromkeys(CRIT, 4)


def s(*v):
    return dict(zip(CRIT, v))


# Chat 14d's look (DR-394): the board 2 apply pass's changed items, scored in the Markdown review only.
K_ITEMS = [  # key, name, scores; 20261204_Chat-14d-CD-Look.md, "## Scores", lines 13 to 21
    ("K1", "L8 on a landscape frame, Rule 12.3's plate (DR-382)", s(4, 4, 4, 4, 5, 4)),
    ("K2", "L8 off the upright frames; the landscape exports (DR-382)", s(4, 4, 4, 5, 5, 4)),
    ("K3", "Rule 16.10's storyboard with A38's opening and dated step (DR-380)", s(4, 5, 4, 5, 4, 4)),
    ("K4", "Rule 16.11's plates and A21 with S04 at scale 2.4 (DR-381)", s(4, 3, 4, 4, 5, 4)),
    ("K5", "Measure notes as legends under eleven frames (DR-378)", s(4, 4, 4, 4, 5, 5)),
    ("K6", "S04's upright frame, version B (DR-373)", s(4, 4, 4, 5, 5, 4)),
    ("K7", "S17's title and S95's card words (DR-386)", s(4, 4, 4, 4, 5, 4)),
    ("K8", "A01's alt and source line; the lockmark drawn with geometric precision (DR-383)", s(4, 4, 4, 4, 4, 5)),
    ("K9", "Chapter 19's 1.4.2 row, S04's two labels, version A's files gone (DR-385, DR-390, DR-393)", s(4, 4, 4, 5, 5, 4)),
]
# Chat 15c's later looks, scored in the Markdown review only (20261205_Chat-15c-CD-Look.md).
C15C_LATER = {
    "C24-C": ("Chat 15c second look", FOUR, "line 87"),
    "C24": ("Chat 15c second look", FOUR, "line 88"),
    "C25": ("Chat 15c third look", FOUR, "'## Third look': 'C25 now scores 4 4 4 4 4 4'"),
}
# Closed on the main session's look, with the creative director's last score under 4 (each says so in the gate report).
MAIN_SESSION_CLOSED = {
    "K4": ("Main session's look after its one-word fix (D4-1031)", "clarity 3 in chat 14d's look"),
    "C25-7": ("Main session's look after CD16-M2 at the look's figures (D4-1362)", "craft 3 in chat 16's second look"),
}
# Chat 16 reused the code C25-L for the legends; chat 15b's C25-L is the letterhead (A46). The legends read as C25-LG.
# Chat 15d's B1 is board 3's arrow item; it reads as "B1, board 3", apart from the Gate 4 board's B1.
RENAME = {("Chat 16", "C25-L"): "C25-LG", ("Chat 15d", "B1"): "B1, board 3"}
CONFIRM = H + "20261209_Chat-16b-CD-Scores.json"   # chat 16b's creative director: confirmations of K4 and C25-7


def load(f):
    with open(H + f) as fh:
        return json.load(fh)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--out")
    ap.add_argument("--md", action="store_true", help="print the gate report's table")
    a = ap.parse_args()
    rows, order = {}, []

    def put(key, name, board, scores, where, note=""):
        if key not in rows:
            order.append(key)
        old = rows.get(key, {})
        rows[key] = {"key": key, "name": name or old.get("name", key), "board": old.get("board", board),
                     "scores": scores, "last": where, "note": note}

    # Board 1: chats 12 and 12b (chapters 16, 20, 21 and the kit's A01 to A20)
    d = load("20261124_Chat-12b-CD-Scores.json")
    names = {i["key"]: i["name"] for i in d["items"]}
    for k, v in d["rescore"]["items"].items():
        put(k, names.get(k), "Board 1", v["scores"], "Chat 12 rescore")
    for k, v in d["rescore_12b"]["items"].items():
        put(k, names.get(k), "Board 1", v["scores"], "Chat 12b rescore")
    # Board 2: chat 14b's rescore and second pass (chapters 22 and 23, the kit's A22 to A43); then chat 14d's look
    d = load("20261202_Chat-14b-CD-Rescore.json")
    sp = d.get("second_pass", {}).get("items", {})
    for i in d["items"]:
        put(i["key"], i["name"], "Board 2", i["scores"], "Chat 14b second pass" if i["key"] in sp else "Chat 14b rescore")
    for k, n, sc in K_ITEMS:
        put(k, n, "Board 2 apply pass", sc, "Chat 14d look")
    # Board 3: chat 15b's first pass, rescore and second look (chapters 24 and 25, A44 to A49); then 15c, 15d and 16
    d = load("20261205_Chat-15b-CD-Scores.json")
    for i in d["items"]:
        sl = i.get("second_look") if isinstance(i.get("second_look"), dict) else None
        rs = i.get("rescore") or {}
        if sl and sl.get("scores"):
            put(i["key"], i["name"], "Board 3", sl["scores"], "Chat 15b second look")
        elif rs.get("scores"):
            put(i["key"], i["name"], "Board 3", rs["scores"], "Chat 15b rescore")
        else:
            put(i["key"], i["name"], "Board 3", i["scores"], "Chat 15b first pass")
    d = load("20261205_Chat-15c-CD-Scores.json")
    for i in d["items"]:
        if i["key"] in C15C_LATER:
            where, sc, line = C15C_LATER[i["key"]]
            put(i["key"], None, "Board 3", sc, where, f"20261205_Chat-15c-CD-Look.md, {line}")
        else:
            put(i["key"], None, "Board 3", i["scores"], "Chat 15c look")
    for f, look in (("20261209_Chat-15d-CD-Scores.json", "Chat 15d"), ("20261209_Chat-16-CD-Scores.json", "Chat 16")):
        d = load(f)
        sl = d.get("second_look") if isinstance(d.get("second_look"), dict) else {}
        for i in d["items"]:
            k = RENAME.get((look, i["key"]), i["key"])
            if i["key"] in sl and isinstance(sl[i["key"]], dict) and sl[i["key"]].get("scores"):
                put(k, i["name"], "Board 3 apply pass", sl[i["key"]]["scores"], f"{look} second look")
            else:
                put(k, i["name"], "Board 3 apply pass", i["scores"], f"{look} look")
    # Closed on the main session's look, unless chat 16b's creative director has confirmed
    conf = {}
    if os.path.exists(CONFIRM):
        with open(CONFIRM) as fh:
            c = json.load(fh)
        conf = {i["key"]: i for i in c.get("confirmations", [])}
    for k, (where, before) in MAIN_SESSION_CLOSED.items():
        if k in conf and conf[k].get("scores"):
            put(k, None, None, conf[k]["scores"], "Chat 16b confirmation", f"after {before}")
        else:
            r = rows[k]
            put(k, None, None, r["scores"], r["last"],
                f"{before}; closed on the {where[0].lower() + where[1:]}, not rescored by the creative director")
    out = [rows[k] for k in order]
    for r in out:
        r["min"] = min(r["scores"][c] for c in CRIT)
        r["passes"] = r["min"] >= 4
    res = {"items": out, "count": len(out), "passing": sum(r["passes"] for r in out),
           "under_4": [r["key"] for r in out if not r["passes"]],
           "closed_on_main_session_look": [k for k in MAIN_SESSION_CLOSED if rows[k]["last"] != "Chat 16b confirmation"]}
    if a.out:
        with open(a.out, "w") as fh:
            json.dump(res, fh, indent=1, ensure_ascii=False)
    if a.md:
        print("| Item | Group | Cr | Cl | BF | U | EH | A | Last scored in |")
        print("|---|---|---|---|---|---|---|---|---|")
        for r in out:
            sc = " | ".join(str(r["scores"][c]) for c in CRIT)
            print(f"| {r['name']} ({r['key']}) | {r['board']} | {sc} | {r['last']}{'; ' + r['note'] if r['note'] else ''} |")
    print(f"{res['count']} items; {res['passing']} at 4 or more on all six; under 4: {res['under_4'] or 'none'}; "
          f"closed on the main session's look: {res['closed_on_main_session_look'] or 'none'}")


if __name__ == "__main__":
    main()
