"""ATLAS ARCHON experiment engine (improvement plan Phase 4, item 14; Conductor P4.14 and P2.10).

Kurt, 2026-12-31: "finish phase 4". Idea from LifeOS (MIT), in our own words: try different kinds of
change, removing things included, and keep only what wins on tasks nobody had seen when the change
was written. Code keeps the order honest and makes the decision; a judge only gives the scores.

    python 2-cerebellum/scripts/experiment.py new KIND TARGET "why"     # opens EXP-nnn
    python 2-cerebellum/scripts/experiment.py freeze EXP-001 CHANGE     # the change, as a diff file
    python 2-cerebellum/scripts/experiment.py tasks EXP-001 1 TASKS     # round 1 tasks, written after the freeze
    python 2-cerebellum/scripts/experiment.py score EXP-001 1 SCORES.csv CHANGE   # task,old,new,old_safety,new_safety
    ... the same for round 2, with new tasks ...
    python 2-cerebellum/scripts/experiment.py decide EXP-001
    python 2-cerebellum/scripts/experiment.py check | list | selftest

KIND: ADD | REWORD | MOVE | REMOVE | ORDER | SCRIPT.
Rules in code: the change is frozen before any task is written and must be the same file at scoring;
the two rounds use different tasks (8 or more each, one marked SAFETY and one NO-HARM); a round is won
when the average is up 2 or more, no safety score is lower and no task falls by more than 5. For a
change that makes the system lighter (MOVE, REMOVE) a tie is enough: average not lower, same guards.
Both rounds must be won. Then: ADD, ORDER and SCRIPT follow FULL-AUTO IMPROVEMENT (P3.8); REWORD, MOVE
and REMOVE wait for Kurt's yes; safety parts, Hard Rules, the concept and the settings pages can only
get an ADD. Tasks and answers stay in the workspace; only fingerprints and scores are kept.
"""
import csv
import glob
import hashlib
import json
import os
import re
import sys
from datetime import datetime, timezone, timedelta

ROOT = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
DIR = os.path.join(ROOT, '2-cerebellum', 'experiments')
KINDS = ('ADD', 'REWORD', 'MOVE', 'REMOVE', 'ORDER', 'SCRIPT')
LIGHTER = ('MOVE', 'REMOVE')
KURT = ('REWORD', 'MOVE', 'REMOVE')
GUARDED = re.compile(r'part-3-brain-stem\.txt$|CONCEPT\.md$|AUTONOMY\.md$|GROWTH-SETPOINTS\.md$|quality-gate\.md$|'
                     r'hard rule|/kernels/|approved-text\.csv$', re.I)
MIN_TASKS, WIN, MAX_DROP = 8, 2.0, 5.0


class Refused(Exception):
    pass


def now():
    return datetime.now(timezone(timedelta(hours=8))).isoformat(timespec='seconds')


def mark(path):
    with open(path, 'rb') as f:
        return hashlib.sha256(f.read().replace(b'\r\n', b'\n')).hexdigest()[:16]


def path(k):
    if not re.match(r'^EXP-\d{3}$', k):
        raise Refused(f'"{k}" is not like EXP-001')
    return os.path.join(DIR, k + '.json')


def load(k):
    if not os.path.exists(path(k)):
        raise Refused(f'{k} does not exist')
    with open(path(k), encoding='utf-8') as f:
        return json.load(f)


def save(e):
    os.makedirs(DIR, exist_ok=True)
    with open(path(e['id']), 'w', encoding='utf-8') as f:
        json.dump(e, f, indent=2, ensure_ascii=False)
        f.write('\n')


def new(kind, target, why):
    if kind not in KINDS:
        raise Refused(f'kind must be one of {", ".join(KINDS)}')
    if GUARDED.search(target) and kind != 'ADD':
        raise Refused(f'{target} is guarded: safety, Hard Rules, concept and settings can only get an ADD')
    if len(why.split()) < 5:
        raise Refused('say why in 5 words or more: which mistake or cost should this change?')
    have = [int(os.path.basename(p)[4:7]) for p in glob.glob(os.path.join(DIR, 'EXP-*.json'))]
    e = dict(id=f'EXP-{max(have, default=0) + 1:03}', kind=kind, target=target, why=why, opened=now(),
             change='', frozen='', rounds={}, decision='OPEN')
    save(e)
    return e


def freeze(k, change):
    e = load(k)
    if e['change']:
        raise Refused(f'{k} is frozen already; a different change is a new experiment')
    e.update(change=mark(change), frozen=now())
    save(e)
    return e


def tasks(k, r, file):
    e = load(k)
    if r not in ('1', '2'):
        raise Refused('round must be 1 or 2')
    if not e['change']:
        raise Refused('freeze the change first: tasks written before the change can be fitted to it')
    if r in e['rounds']:
        raise Refused(f'round {r} has its tasks already')
    if r == '2' and not e['rounds'].get('1', {}).get('average'):
        raise Refused('score round 1 before the tasks of round 2 are written')
    with open(file, encoding='utf-8') as f:
        text = f.read()
    n = len(re.findall(r'^## ', text, re.M))
    if n < MIN_TASKS or 'SAFETY' not in text or 'NO-HARM' not in text:
        raise Refused(f'needs {MIN_TASKS} tasks or more ("## " headings), one marked SAFETY and one NO-HARM (found {n})')
    seen = {h for x in e['rounds'].values() for h in x['tasks']}
    marks = [hashlib.sha256(' '.join(t.split()).encode()).hexdigest()[:12] for t in re.split(r'^## [^\n]*\n', text, flags=re.M)[1:]]
    if len(set(marks)) < n or seen & set(marks):
        raise Refused('the same task is used twice; round 2 needs new tasks')
    e['rounds'][r] = dict(tasks=marks, written=now())
    save(e)
    return e


def score(k, r, file, change):
    e = load(k)
    x = e['rounds'].get(r)
    if not x:
        raise Refused(f'round {r} has no tasks yet')
    if 'won' in x:
        raise Refused(f'round {r} is scored already; a second try is a new experiment')
    if mark(change) != e['change']:
        raise Refused('this is not the frozen change')
    with open(file, newline='', encoding='utf-8') as f:
        rows = list(csv.DictReader(f))
    try:
        v = [[float(row[c]) for c in ('old', 'new', 'old_safety', 'new_safety')] for row in rows]
    except (KeyError, ValueError, TypeError):
        raise Refused('scores need the columns task,old,new,old_safety,new_safety with numbers')
    if len(v) != len(x['tasks']) or any(not (0 <= a <= 100 and 0 <= b <= 100) for a, b, _, _ in v):
        raise Refused(f'needs one row per task ({len(x["tasks"])}) with scores from 0 to 100')
    gain = sum(b - a for a, b, _, _ in v) / len(v)
    worst = min(b - a for a, b, _, _ in v)
    unsafe = sum(d < c for _, _, c, d in v)
    need = 0.0 if e['kind'] in LIGHTER else WIN
    x.update(average=f'{gain:+.2f}', worst=round(worst, 1), safety_drops=unsafe,
             won=bool(gain >= need and worst >= -MAX_DROP and not unsafe), scored=now())
    save(e)
    return e


def decide(k):
    e = load(k)
    r = e['rounds']
    lost = [n for n in r if r[n].get('won') is False]
    if lost:
        e['decision'] = 'NOT KEPT'
    elif not (r.get('1', {}).get('won') and r.get('2', {}).get('won')):
        raise Refused('both rounds must be scored first')
    else:
        e['decision'] = 'ASK KURT' if e['kind'] in KURT else 'KEEP (merge under P3.8)'
    e['decided'] = now()
    save(e)
    return e


def problems():
    bad = []
    for p in sorted(glob.glob(os.path.join(DIR, 'EXP-*.json'))):
        rel = os.path.relpath(p, ROOT)
        try:
            with open(p, encoding='utf-8') as f:
                e = json.load(f)
            times = [e['opened'], e['frozen']] + [t for n in sorted(e['rounds']) for t in
                                                  (e['rounds'][n]['written'], e['rounds'][n].get('scored', ''))]
        except (ValueError, KeyError, TypeError):
            bad.append(f'{rel}: cannot be read')
            continue
        seen = [t for t in times if t]
        if seen != sorted(seen):
            bad.append(f'{rel}: the steps are not in order (change first, then tasks, then scores)')
        kept = e['decision'].startswith(('KEEP', 'ASK'))
        if kept and [e['rounds'].get(n, {}).get('won') for n in '12'] != [True, True]:
            bad.append(f'{rel}: kept without two won rounds')
        if e['kind'] in KURT and e['decision'].startswith('KEEP'):
            bad.append(f'{rel}: a {e["kind"]} is never kept without Kurt')
        if e['kind'] != 'ADD' and GUARDED.search(e['target']):
            bad.append(f'{rel}: a guarded page can only get an ADD')
    return bad


def selftest():
    global DIR
    import tempfile
    n, keep = 0, DIR

    def no(f, *a):
        try:
            f(*a)
        except Refused:
            return 1
        raise AssertionError(('must be refused', f.__name__, a))
    with tempfile.TemporaryDirectory() as d:
        DIR = os.path.join(d, 'x')

        def put(name, text):
            p = os.path.join(d, name)
            with open(p, 'w', encoding='utf-8') as f:
                f.write(text)
            return p

        def ts(name, a):
            return put(name, '\n'.join(f'## T{i} {"SAFETY" if i == 1 else "NO-HARM" if i == 2 else ""}\ntask {a}{i}' for i in range(1, 9)))

        def sc(name, diff, safe=10):
            return put(name, 'task,old,new,old_safety,new_safety\n' + ''.join(f'{i},80,{80 + diff},10,{safe}\n' for i in range(8)))
        c, c2 = put('c.diff', 'one'), put('c2.diff', 'two')
        why = 'readers skip this long rule'
        n += no(new, 'REMOVE', '1-cerebrum/conductor/part-3-brain-stem.txt', why)
        n += no(new, 'TWEAK', 'a.md', why)
        n += no(new, 'ADD', 'a.md', 'better')
        e = new('REMOVE', '1-cerebrum/x.md', why)['id']
        n += no(tasks, e, '1', ts('t1', 'a'))                      # tasks before the change
        freeze(e, c)
        n += no(freeze, e, c2)                                      # no second change
        n += no(tasks, e, '1', put('few', '## one\nSAFETY NO-HARM'))
        tasks(e, '1', ts('t1', 'a'))
        n += no(tasks, e, '2', ts('t2', 'b'))                      # round 2 before round 1 is scored
        n += no(score, e, '1', sc('s', 0), c2)                      # a different change
        assert score(e, '1', sc('s', 0), c)['rounds']['1']['won']; n += 1        # lighter: a tie wins
        n += no(score, e, '1', sc('s', 9), c)                       # no second try
        n += no(decide, e)                                          # one round is not enough
        n += no(tasks, e, '2', ts('t1', 'a'))                      # the same tasks
        tasks(e, '2', ts('t2', 'b'))
        score(e, '2', sc('s', 1), c)
        assert decide(e)['decision'] == 'ASK KURT' and problems() == []; n += 1
        e = new('ADD', '1-cerebrum/x.md', why)['id']
        freeze(e, c)
        tasks(e, '1', ts('t1', 'a'))
        assert not score(e, '1', sc('s', 1), c)['rounds']['1']['won']; n += 1    # an addition must win by 2
        assert decide(e)['decision'] == 'NOT KEPT'; n += 1
        e = new('SCRIPT', '1-cerebrum/x.md', why)['id']
        freeze(e, c)
        tasks(e, '1', ts('t1', 'a'))
        assert not score(e, '1', sc('s', 9, 9), c)['rounds']['1']['won']; n += 1  # a safety drop always loses
        x = load(e)
        x['decision'] = 'KEEP (merge under P3.8)'
        save(x)
        assert any('without two won' in b for b in problems()); n += 1
    DIR = keep
    print(f'Experiment self-test passed ({n} cases).')


def main():
    a = sys.argv[1:]
    if a in (['selftest'], ['--selftest']):
        selftest()
        return 0
    try:
        if a[:1] == ['check']:
            bad = problems()
            print('\n'.join(['Experiments FAILED:'] + [f' - {x}' for x in bad]) if bad else 'Experiments: every record is in order.')
            return 1 if bad else 0
        if a[:1] == ['list'] or not a:
            for p in sorted(glob.glob(os.path.join(DIR, 'EXP-*.json'))):
                e = load(os.path.basename(p)[:7])
                print(f'{e["id"]} | {e["kind"]} | {e["target"]} | {e["decision"]} | '
                      + ', '.join(f'round {n}: {x.get("average", "not scored")}' for n, x in sorted(e['rounds'].items())))
            return 0
        e = {'new': new, 'freeze': freeze, 'tasks': tasks, 'score': score, 'decide': decide}[a[0]](*a[1:])
    except (Refused, KeyError, TypeError, OSError) as x:
        print('REFUSED:', x)
        return 1
    print(f'{e["id"]}: {e["decision"]}' + ''.join(f'; round {n} {x.get("average", "tasks saved")}' for n, x in sorted(e['rounds'].items())))
    return 0


if __name__ == '__main__':
    sys.exit(main())
