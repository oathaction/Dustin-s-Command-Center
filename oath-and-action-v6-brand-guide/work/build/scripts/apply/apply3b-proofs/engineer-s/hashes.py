"""snap NAME: hash every file under the guide, the assets, the phase 2 handoffs and the stage A proofs. diff A B: what moved."""
import hashlib, json, sys
from pathlib import Path
ROOT = Path("/home/user/Dustin-s-Command-Center/oath-and-action-v6-brand-guide")
S = Path("/tmp/claude-0/s/430769914178/scratchpad/a3b/ES")
DIRS = ["work/build/guide", "work/build/assets", "work/handoffs/phase-2", "work/boards/phase-2/stage-a/proofs", "work/build/tokens"]
def snap(name):
    out = {}
    for d in DIRS:
        for p in sorted((ROOT / d).rglob("*")):
            if p.is_file():
                out[str(p.relative_to(ROOT))] = [hashlib.sha256(p.read_bytes()).hexdigest(), p.stat().st_size]
    (S / f"hash-{name}.json").write_text(json.dumps(out))
    print(name, len(out), "files")
def diff(a, b):
    A, B = (json.loads((S / f"hash-{n}.json").read_text()) for n in (a, b))
    for k in sorted(set(A) | set(B)):
        if A.get(k) != B.get(k):
            print(("changed" if k in A and k in B else "new" if k in B else "gone"), k, (B[k][1] - A[k][1]) if k in A and k in B else "")
if sys.argv[1] == "snap": snap(sys.argv[2])
else: diff(sys.argv[2], sys.argv[3])
