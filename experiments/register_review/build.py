"""Build metadata-only candidate links and audit the archived comparison units."""
import csv
import hashlib
import json
import re
from collections import Counter, defaultdict
from pathlib import Path

HERE = Path(__file__).resolve().parent
EXP = HERE.parent
ROOT = EXP.parent
source = ROOT / 'sources/field-cady_indus_valley_script_corpus/inscriptions.csv'
assert hashlib.sha256(source.read_bytes()).hexdigest() == 'c22d39c3c2bda869c67fb01e7f2b4cdc64cc424405eafe89550d1702216b3429'


def save(name, rows):
    with (HERE / name).open('w', newline='') as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0]), lineterminator='\n')
        w.writeheader()
        w.writerows(rows)


def norm(s):
    return re.sub('[^A-Z0-9]', '', s.upper())


def lookup(index, site, field, serial):
    if not norm(field) or not serial:
        return set()
    return set().union(*(index.get((norm(site), norm(field + s)), set())
                         for s in {serial, serial.zfill(3)}))


index = defaultdict(set)
depths = defaultdict(set)
ids = defaultdict(set)
with source.open() as f:
    for r in csv.DictReader(f):
        c = r['cisi']
        if c in ('', '-'):
            continue
        index[norm(r['site']), norm(r['excavation-idno'])].add(c)
        depths[c].add(r['depth'])
        ids[c].add(r['id'])
assert lookup(index, 'Harappa', '4765', '595') == {'H-703'}
assert not lookup(index, 'Harappa', '4765', '596')
assert not lookup(index, 'Mohenjo-daro', '4765', '595')
assert len(lookup({('X', '123'): {'A', 'B'}}, 'X', '12', '3')) == 2
with (EXP / 'old_registers/registers.csv').open() as f:
    reg = list(csv.DictReader(f))
linked = {r['m77_text_no'] for r in reg if r['icit_ids']}
rows = []
for r in reg:
    m = r['m77_text_no']
    if not m or r['ocr_repaired']:
        continue
    hits = lookup(index, r['site'], r['field_no'], r['object_no'])
    if len(hits) != 1:
        continue
    c = hits.pop()
    old = r['cisi']
    kind = ('listed' if c in old.split(';') else 'conflict') if old else (
        'other_link' if m in linked else 'candidate')
    rows.append(dict(source=r['source'], serial=r['object_no'], field=r['field_no'],
                     m77=m, old_cisi=old, proposed=c, icit=';'.join(sorted(ids[c])),
                     register_ft=r['depth_ft'], icit_depth=';'.join(sorted(depths[c])), status=kind))
save('links.csv', rows)
print(Counter(r['status'] for r in rows))
for src in sorted({r['source'] for r in rows}):
    group = {r['m77']: r for r in rows if r['source'] == src and r['status'] == 'candidate'}
    print(src, len(group))
    if not src.startswith(('Vats', 'Mackay1938')):
        continue
    for m in sorted(group, key=lambda x: hashlib.sha256(x.encode()).digest())[:6]:
        print(m, group[m]['field'], group[m]['proposed'])
    pairs = [(float(r['register_ft']), float(r['icit_depth'].split()[0]))
             for m, r in sorted(group.items(), key=lambda x: int(x[0]))
             if r['register_ft'] and re.fullmatch(r'[+-]?\d+(?:\.\d+)? ft', r['icit_depth'])]
    print('usable, matched, shifted', len(pairs),
          *(sum(abs(a - pairs[(i + shift) % len(pairs)][1]) <= .5
                for i, (a, _) in enumerate(pairs)) for shift in (0, 1)))

pairs = json.loads((EXP / 'audit_followups/out/b_editor_agreement.json').read_text())['pairs']
archive = EXP / 'consensus_corpus/out'
align = json.loads((archive / 'alignments.json').read_text())['primary']
key = lambda r: (r['text_no'], r['side'], r['icit'])
ops = {key(r): Counter(op[0] for op in r['ops']) for r in align}
assert len(ops) == len(align) and set(ops) == {key(p) for p in pairs if p['norm'] <= .8}
assert sum(ops.values(), Counter()) == json.loads((archive / 'disagreement.json').read_text())['primary']['counts']
reuse = Counter(r['icit'] for r in align)
audit = []
for p in pairs:
    m, side, icit = key(p)
    counts = ops.get(key(p))
    audit.append(dict(m77=m, side=side, archived_icit=icit, source=p['source'],
                      retained=int(counts is not None), retained_uses=reuse[icit],
                      edits='' if counts is None else sum(counts[k] for k in ('sub','transpose','m77_extra','icit_extra')),
                      unmapped='' if counts is None else counts['sub_unmapped']))
save('faces.csv', audit)
print(len(pairs), len(align), len(set(r['text_no'] for r in align)), len(reuse),
      sum(n > 1 for n in reuse.values()), sum(r['edits'] or 0 for r in audit))

with (HERE / 'reviewed.csv').open() as f:
    reviews = list(csv.DictReader(f))
overlay = []
for item in reviews:
    matches = [r for r in rows if (r['m77'], r['field'], r['proposed']) ==
               (item['m77'], item['field'], item['cisi'])]
    assert len(matches) == 1
    r = matches[0]
    if item['decision'] in ('repair', 'add'):
        assert r['status'] == ('conflict' if item['decision'] == 'repair' else 'candidate')
        overlay.append({**r, 'status': item['decision'], 'volume': item['volume'],
                        'scan_leaf': item['scan_leaf']})
save('object_overlay.csv', overlay)
