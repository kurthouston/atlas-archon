"""ATLAS ARCHON facts with an end date (improvement plan Phase 4, item 15; Conductor P5.2).

Kurt, 2026-12-31: "finish phase 4". Idea from Agent Brain Hub (MIT), in our own words: a fact is not
true for ever, so each one carries the day it was last checked, its source and the day of the next check.

    python 2-cerebellum/scripts/facts.py                 # what is due, the most used first
    python 2-cerebellum/scripts/facts.py due 6           # the next six to check (a challenge run does this)
    python 2-cerebellum/scripts/facts.py done F-001 OK https://official.page [YYYY-MM-DD]
    python 2-cerebellum/scripts/facts.py check           # every law and hotline in the rules is registered
    python 2-cerebellum/scripts/facts.py selftest

Status: NOT CHECKED (never confirmed live) | OK | CHANGED (the rules must be updated) | GONE (repealed or closed).
A fact past its date does not fail the checks, because a date passes by itself; it is listed as due.
Nothing is deleted: a fact that is gone stays with its status, so nobody adds it again.
"""
import csv
import glob
import os
import re
import sys
from datetime import date, timedelta

ROOT = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
REG = '1-cerebrum/5-parietal-lobe/facts/registry.csv'
COLS = ['id', 'kind', 'fact', 'country', 'match', 'last_checked', 'next_check', 'source', 'status']
DAYS = {'hotline': 90, 'fee': 180, 'exam': 180, 'law': 365, 'statistic': 365}
STATUS = ('NOT CHECKED', 'OK', 'CHANGED', 'GONE')
LAWS = [  # name, pattern
    ('RA', r'\b(?:Republic\s+Act(?:\s+No\.?)?|R\.?A\.?(?:\s+No\.?)?)\s*(\d{3,5})\b'),
    ('PD', r'\b(?:P\.?D\.?|Presidential\s+Decree)(?:\s+No\.?)?\s*(\d{3,4})\b'),
    ('BP', r'\bBP(?:\s+Blg\.?)?\s*(\d{2,3})\b'),
    ('EO', r'\b(?:EO|Executive\s+Order)(?:\s+No\.?)?\s*(\d{2,4})\b'),
]
# a line that looks like a stored hotline must hold a registered number
HOT = re.compile(r'hotline|helpline|actionline|crisis|bantay bata|emergency|ncmh|smart\/tnt|globe\/tm|usa and canada', re.I)
NUMBER = re.compile(r'\b(?:1800-\d{4}-\d{4}|09\d{2}-\d{3}-\d{4}|151-TOUR|1\d{3}(?!\d)|163|988|911|999|000|112)\b')
YEAR = re.compile(r'^(?:1[89]|20)\d\d$')


def files(root=ROOT):
    return sorted(glob.glob(os.path.join(root, '1-cerebrum', '**', '*.txt'), recursive=True))


def laws_in(text):
    out = set()
    for name, pat in LAWS:
        out |= {f'{name} {n}' for n in re.findall(pat, text)}
    return out


def hotlines_in(text):
    out = set()
    for line in text.splitlines():
        if HOT.search(line):
            out |= {n for n in NUMBER.findall(line) if not YEAR.match(n)}
    return out


def load(path=None):
    with open(path or os.path.join(ROOT, REG), newline='', encoding='utf-8') as f:
        return list(csv.DictReader(f))


def save(rows, path=None):
    with open(path or os.path.join(ROOT, REG), 'w', newline='', encoding='utf-8') as f:
        w = csv.DictWriter(f, COLS, lineterminator='\n')
        w.writeheader()
        w.writerows(rows)


def day(s):
    try:
        return date.fromisoformat(s)
    except (TypeError, ValueError):
        return None


def problems(rows, texts):
    bad, ids, known = [], set(), set()
    for r in rows:
        k = r['id']
        if k in ids or not re.match(r'^F-\d{3}$', k):
            bad.append(f'{REG}: id "{k}" is used twice or is not like F-001')
        ids.add(k)
        known |= {m.strip() for m in r['match'].split(';') if m.strip()}
        if r['kind'] not in DAYS:
            bad.append(f'{REG}: {k}: kind must be one of {", ".join(DAYS)}')
        if r['status'] not in STATUS:
            bad.append(f'{REG}: {k}: status must be one of {", ".join(STATUS)}')
        if not day(r['next_check']):
            bad.append(f'{REG}: {k}: no next_check date')
        if r['status'] != 'NOT CHECKED':
            if not day(r['last_checked']) or not r['source'].startswith('http'):
                bad.append(f'{REG}: {k}: "{r["status"]}" needs the day it was checked and a source link')
            elif day(r['next_check']) and r['kind'] in DAYS and \
                    day(r['next_check']) > day(r['last_checked']) + timedelta(days=DAYS[r['kind']]):
                bad.append(f'{REG}: {k}: next_check is later than {DAYS[r["kind"]]} days after the last check')
        elif r['last_checked']:
            bad.append(f'{REG}: {k}: NOT CHECKED cannot have a last_checked day')
    for rel, text in texts.items():
        for x in sorted((laws_in(text) | hotlines_in(text)) - known):
            bad.append(f'{rel}: "{x}" has no row in {REG} (add it with its next check date)')
    return bad


def uses(row, texts):
    want = {m.strip() for m in row['match'].split(';') if m.strip()}
    return sum(bool(want & (laws_in(t) | hotlines_in(t))) for t in texts.values())


def texts(root=ROOT):
    return {os.path.relpath(p, root): open(p, encoding='utf-8').read() for p in files(root)}


def due(rows, tx, today=None, n=None):
    """Hotlines first (they protect people), then the facts most rules use, then the oldest date."""
    today = today or date.today()
    late = [r for r in rows if r['status'] != 'GONE' and day(r['next_check']) and day(r['next_check']) <= today]
    late.sort(key=lambda r: (r['kind'] != 'hotline', -uses(r, tx), r['next_check'], r['id']))
    return late[:n]


def mark(rows, k, status, source, when=None):
    when = when or date.today().isoformat()
    if status not in ('OK', 'CHANGED', 'GONE') or not source.startswith('http') or not day(when):
        raise ValueError('done needs: ID, OK or CHANGED or GONE, a source link, and a day like 2027-01-06')
    for r in rows:
        if r['id'] == k:
            r.update(last_checked=when, status=status, source=source,
                     next_check=(day(when) + timedelta(days=DAYS[r['kind']])).isoformat())
            return r
    raise ValueError(f'no fact {k}')


def selftest():
    n = 0
    t = {'a.txt': 'child rights (RA 7610) and Republic Act\nNo. 9173; PD 856. Crisis hotline 1553 since 2019.\nOrdinary line 1200.'}
    assert laws_in(t['a.txt']) == {'RA 7610', 'RA 9173', 'PD 856'}, laws_in(t['a.txt']); n += 1
    assert hotlines_in(t['a.txt']) == {'1553'}, hotlines_in(t['a.txt']); n += 1

    def row(i, kind, m, **k):
        return dict(dict(id=f'F-{i:03}', kind=kind, fact=m, country='PH', match=m, last_checked='', next_check='2027-01-01',
                         source='', status='NOT CHECKED'), **k)
    rows = [row(1, 'law', 'RA 7610'), row(2, 'law', 'RA 9173'), row(3, 'law', 'PD 856'), row(4, 'hotline', '1553')]
    assert problems(rows, t) == [], problems(rows, t); n += 1
    assert 'RA 9173' in problems(rows[:1] + rows[2:], t)[0]; n += 1
    assert any('needs the day' in x for x in problems([dict(rows[0], status='OK')] + rows[1:], t)); n += 1
    assert any('later than' in x for x in problems([dict(rows[0], status='OK', source='http://x', last_checked='2026-01-01',
                                                         next_check='2029-01-01')] + rows[1:], t)); n += 1
    assert any('used twice' in x for x in problems(rows + [rows[0]], t)); n += 1
    assert [r['id'] for r in due(rows, t, date(2027, 1, 2), 2)] == ['F-004', 'F-001']; n += 1
    assert due(rows, t, date(2026, 12, 1)) == []; n += 1
    r = mark(rows, 'F-004', 'OK', 'https://x', '2027-01-06')
    assert r['next_check'] == '2027-04-06' and problems(rows, t) == []; n += 1
    try:
        mark(rows, 'F-001', 'OK', 'a friend said so')
        raise AssertionError('a check without a link must be refused')
    except ValueError:
        n += 1
    print(f'Facts self-test passed ({n} cases).')


def main():
    a = sys.argv[1:]
    if a in (['selftest'], ['--selftest']):
        selftest()
        return 0
    rows, tx = load(), texts()
    if a[:1] == ['check']:
        bad = problems(rows, tx)
        print('\n'.join(['Facts FAILED:'] + [f' - {x}' for x in bad]) if bad else f'Facts registered: {len(rows)}; nothing missing.')
        return 1 if bad else 0
    if a[:1] == ['done'] and len(a) in (4, 5):
        try:
            r = mark(rows, a[1], a[2], a[3], *(a[4:]))
        except ValueError as e:
            print(e)
            return 1
        save(rows)
        print(f'{r["id"]} {r["status"]}; next check {r["next_check"]}')
        return 0
    n = int(a[1]) if a[:1] == ['due'] and len(a) == 2 else None
    late = due(rows, tx, n=n)
    never = sum(r['status'] == 'NOT CHECKED' for r in rows)
    print(f'{len(rows)} facts; {len(rows) - never} confirmed live, {never} not yet; {len(due(rows, tx))} due today')
    for r in late:
        print(f' {r["id"]} | {r["kind"]} | {r["fact"]} | used in {uses(r, tx)} files | {r["status"]} | was due {r["next_check"]}')
    return 0


if __name__ == '__main__':
    sys.exit(main())
