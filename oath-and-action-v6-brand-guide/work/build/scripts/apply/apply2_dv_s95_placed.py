# DV, Apply 2 (DR-481, B23, FE5-03 part 2): the card as the application kit places it, written as a spec the chart kit
# can build. A chart spec's card.placed.labels holds what changes at placement; the chart kit never reads card.placed,
# so chapter 14's plate draws the card as approved. This script merges card.placed.labels over labels, drops card.placed
# and writes the result, so `oa-chart.mjs build <OUT>` draws the placed card with the kit's own form and checks.
#   python3 -I apply2_dv_s95_placed.py <spec.json> <OUT.json>
#   python3 -I apply2_dv_s95_placed.py --self-test
# It writes OUT only, never the spec. A spec with no card.placed block is written as it stands, and the script says so.
import sys, io, json, os

def placed(spec):
    """The spec as placed: card.placed.labels merged over labels, card.placed dropped. Returns (spec, the keys merged)."""
    out = json.loads(json.dumps(spec))
    block = (out.get('card') or {}).pop('placed', None)
    if block is None:
        return out, []
    if set(block) != {'labels'} or not isinstance(block['labels'], dict) or not block['labels']:
        raise SystemExit('card.placed holds a labels object and nothing else: %r' % sorted(block))
    out.setdefault('labels', {}).update(block['labels'])
    return out, sorted(block['labels'])

def self_test():
    a = {'id': 'T', 'labels': {'card_title': [56, 40], 'x': 1}, 'card': {'crops': [[1080, 1350]], 'placed': {'labels': {'card_title': [48, 40]}}}}
    b, keys = placed(a)
    ok = (b['labels'] == {'card_title': [48, 40], 'x': 1} and 'placed' not in b['card'] and keys == ['card_title']
          and a['labels']['card_title'] == [56, 40] and 'placed' in a['card'] and placed({'id': 'U', 'card': {'crops': []}})[1] == [])
    print('self-test: %s' % ('pass' if ok else 'FAIL'))
    return 0 if ok else 1

if __name__ == '__main__':
    if sys.argv[1:] == ['--self-test']:
        sys.exit(self_test())
    if len(sys.argv) != 3:
        print(__doc__ or 'usage: apply2_dv_s95_placed.py <spec.json> <OUT.json>'); sys.exit(2)
    src, dst = sys.argv[1], sys.argv[2]
    if os.path.abspath(src) == os.path.abspath(dst):
        raise SystemExit('OUT is the spec itself: name another file')
    spec = json.load(io.open(src, encoding='utf-8'))
    out, keys = placed(spec)
    os.makedirs(os.path.dirname(os.path.abspath(dst)), exist_ok=True)
    with io.open(dst, 'w', encoding='utf-8', newline='') as fh:
        fh.write(json.dumps(out, ensure_ascii=False, indent=2) + '\n')
    print('%s as placed -> %s: %s' % (spec.get('id'), dst, ('labels.' + ', labels.'.join('%s = %s' % (k, json.dumps(out['labels'][k])) for k in keys)) if keys else 'no card.placed block, written as it stands'))
