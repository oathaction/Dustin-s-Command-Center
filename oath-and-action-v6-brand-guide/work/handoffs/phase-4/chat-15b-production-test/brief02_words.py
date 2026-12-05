"""Prints Research brief 02's words in the shape the report renderer reads (--page-words A44), from a90-research-brief-02.json."""
import json, os, sys
d = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "a90-research-brief-02.json"), encoding="utf8"))
print(json.dumps({"A44": d["words"]}, ensure_ascii=False))
