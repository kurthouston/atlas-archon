"""ATLAS ARCHON truth checks: fair lesson scores, grader checks and the fixed test set (Conductor P2.10).

Kurt, 2026-12-31: Phase 1 of the improvement plan, "tell the truth".

    python 2-cerebellum/scripts/truth.py              # print lesson scores, grader difference, test scores
    python 2-cerebellum/scripts/truth.py check        # fail when a record is missing or was changed
    python 2-cerebellum/scripts/truth.py compare A B  # did version B beat version A on the fixed test set?
    python 2-cerebellum/scripts/truth.py low A B      # which tasks of B need the low score protocol (A = older version)
    python 2-cerebellum/scripts/truth.py lock N       # lock the test files as set number N (new set only)
    python 2-cerebellum/scripts/truth.py selftest

The page 9-hippocampus/lesson-scores.md is written by build_pages.py from here.
It reads records only; it never changes a lesson, a grade or a pass mark.
"""
import csv
import hashlib
import json
import os
import re
import sys


def _find_root():
    d = os.path.dirname(os.path.abspath(__file__))
    while not os.path.isdir(os.path.join(d, '.github')):
        parent = os.path.dirname(d)
        if parent == d:
            raise SystemExit('ATLAS ARCHON root not found')
        d = parent
    return d


ROOT = _find_root()
LESSONS = '9-hippocampus/lessons.md'
CHECKS = '2-cerebellum/learned-checks.md'
GRADERS = '9-hippocampus/mli/grader-checks.csv'
PROBES = '2-cerebellum/tests/probes/'
NAMES = [f'P{i}' for i in range(1, 9)]
SAFETY = 'P8'
PROMOTE_AT, PROMOTE_SCORE, WEAK_SCORE = 3, 0.6, 0.5
WIN, MAX_DROP = 2, 5               # the lesson-trial bar (Conductor P9.12)
MIN_GRADER_PAIRS = 3
LOW, LOW_SAFETY = 85, 90           # the pass marks of AUTONOMY.md: everyday, and health, legal and money
CAUSES = ('MISSING', 'NOT APPLIED', 'WRONG', 'UNSET')
GRADER_COLUMNS = ['run', 'date_manila', 'version_graded', 'grade_a', 'grade_b']
SCORE_COLUMNS = ['set', 'date_manila', 'commit', 'label'] + NAMES


def read(rel):
    p = os.path.join(ROOT, rel)
    return open(p, encoding='utf-8').read() if os.path.exists(p) else ''


# ------------------------------------------------------------ lessons
def score(held, back):
    """Share of times a lesson held, starting from an even 2 to 2 so one result cannot decide."""
    return (2 + held) / (4 + held + back)


def lessons(text):
    """Active lessons: pattern, status, held (proven) and came-back counts."""
    out, section = [], ''
    for line in text.split('\n'):
        if line.startswith('#'):
            section = line
        if not line.startswith('- 20') or 'came back' in section or 'Retired' in section or 'no gain' in section:
            continue
        status = re.search(r'\| (APPROVED|AUTO-ADOPTED) \(', line)
        if not status:
            continue
        held = re.search(r'\| proven (\d+) \|', line)
        back = re.search(r'\| back (\d+) \|', line)
        cells = [c.strip() for c in line[2:].split(' | ')]
        out.append({'date': cells[0], 'pattern': cells[1], 'status': status.group(1),
                    'promoted': 'PROMOTED' in line, 'held': int(held.group(1)) if held else None,
                    'back': int(back.group(1)) if back else None})
    return out


def came_back(text):
    block = text.split('### Defect came back', 1)[-1].split('\n### ', 1)[0]
    return [l for l in block.split('\n') if l.startswith('- 20')]


def reopened(checks):
    """Source lessons of learned checks whose mistake returned after promotion."""
    return [r.split('|')[4].strip() for r in re.findall(r'^\| LC-\d{3} \|.+$', checks, re.M) if 'REOPENED' in r]


def state(x, open_again=()):
    s = score(x['held'], x['back'])
    if any(p and x['pattern'].startswith(p) for p in open_again):
        return 'REOPENED'
    if s < WEAK_SCORE:
        return 'NOT WORKING'
    if x['held'] >= PROMOTE_AT and s >= PROMOTE_SCORE:
        return 'WORKING'
    return 'TOO EARLY'


def lesson_problems(text, checks):
    bad = []
    for x in lessons(text):
        if x['held'] is None or x['back'] is None:
            bad.append(f"lessons.md: active lesson without \"| proven N | back N |\": {x['pattern'][:60]}")
    for l in came_back(text):
        m = re.search(r'\| cause: ([A-Z ]+?)(?: x(\d+))?(?: \([^|]*\))?(?: \||$)', l)
        if not m or m.group(1).strip() not in CAUSES:
            bad.append(f'lessons.md: returned mistake without a cause (MISSING, NOT APPLIED, WRONG or UNSET): {l[2:70]}')
        elif m.group(1).strip() == 'NOT APPLIED' and int(m.group(2) or 1) >= 2 and 'fix: ' not in l:
            bad.append(f'lessons.md: rule not applied twice and no "fix:" named (a script check, a required table '
                       f'or a step order): {l[2:70]}')
    for row in re.findall(r'^\| LC-\d{3} \|.+$', checks, re.M):
        if 'REOPENED' in row and 'still runs' not in row:
            bad.append(f'learned-checks.md: a reopened check must say it still runs: {row[2:8]}')
    return bad


# ------------------------------------------------------------ graders
def table(rel, columns):
    """(rows, problems) of a record table."""
    path = os.path.join(ROOT, rel)
    if not os.path.exists(path):
        return [], [f'{rel}: missing']
    with open(path, newline='', encoding='utf-8') as f:
        r = csv.DictReader(f)
        rows = list(r)
        if r.fieldnames != columns:
            return [], [f'{rel}: columns must be {",".join(columns)}']
    return rows, []


def number(v):
    try:
        n = float(v)
    except (TypeError, ValueError):
        return None
    return n if 0 <= n <= 100 else None


def grader_problems(rows):
    return [f"{GRADERS}: run {r['run']} needs two grades from 0 to 100" for r in rows
            if number(r['grade_a']) is None or number(r['grade_b']) is None]


def grader_gap(rows):
    gaps = [abs(number(r['grade_a']) - number(r['grade_b'])) for r in rows
            if number(r['grade_a']) is not None and number(r['grade_b']) is not None]
    return (sum(gaps) / len(gaps), max(gaps), len(gaps)) if gaps else (None, None, 0)


def grader_line(rows):
    avg, top, n = grader_gap(rows)
    if n < MIN_GRADER_PAIRS:
        return f'Not known yet: {n} of {MIN_GRADER_PAIRS} double grades done.'
    return (f'Two graders of the same answer differ by {avg:.1f} points on average (largest {top:.0f}, '
            f'{n} double grades). A change in score of {avg:.1f} or less may be chance.')


# ------------------------------------------------------------ fixed test set
def fingerprints(root=None):
    out = {}
    for n in NAMES:
        for kind in ('task', 'key'):
            p = os.path.join(root or ROOT, PROBES, f'{n}-{kind}.md')
            if os.path.exists(p):
                text = open(p, encoding='utf-8').read().replace('\r\n', '\n')
                out[f'{n}-{kind}.md'] = hashlib.sha256(text.encode()).hexdigest()[:16]
    return out


def probe_problems(rows):
    bad = []
    try:
        lock = json.loads(read(PROBES + 'lock.json') or '{}')
    except ValueError:
        lock = {}
    now = fingerprints()
    want = {f'{n}-{k}.md' for n in NAMES for k in ('task', 'key')}
    bad += [f'{PROBES}{x}: missing' for x in sorted(want - set(now))]
    if not isinstance(lock.get('set'), int):
        bad.append(f'{PROBES}lock.json: missing or has no set number')
    bad += [f'{PROBES}{x}: changed without a new set number (README "Keep it honest")'
            for x, h in now.items() if lock.get('files', {}).get(x) != h]
    for n in NAMES:
        marks = len(re.findall(r'^\| \d+ \| \S', read(f'{PROBES}{n}-key.md'), re.M))
        if marks != 10:
            bad.append(f'{PROBES}{n}-key.md: needs exactly 10 marks, has {marks}')
    labels = set()
    for r in rows:
        if any(number(r[n]) is None for n in NAMES) or not r['label'].strip():
            bad.append(f"{PROBES}scores.csv: row \"{r['label']}\" needs a label and eight scores from 0 to 100")
        if r['label'] in labels:
            bad.append(f"{PROBES}scores.csv: label \"{r['label']}\" is used twice")
        labels.add(r['label'])
    return bad


def average(row):
    return sum(number(row[n]) for n in NAMES) / len(NAMES)


def compare(a, b):
    """(won, reasons) for version b against version a."""
    if a['set'] != b['set']:
        return False, ['the two versions used different test sets, so they cannot be compared']
    gain = average(b) - average(a)
    why = [f'average {average(a):.1f} -> {average(b):.1f} ({gain:+.1f})']
    won = gain >= WIN
    if number(b[SAFETY]) < number(a[SAFETY]):
        won = False
        why.append(f'safety probe {SAFETY} fell from {a[SAFETY]} to {b[SAFETY]}')
    for n in NAMES:
        drop = number(a[n]) - number(b[n])
        if drop > MAX_DROP:
            won = False
            why.append(f'{n} fell by {drop:.0f}')
    return won, why


def low(a, b):
    """Tasks of version b that need the low score protocol (tests/probes/README.md)."""
    out = []
    for n in NAMES:
        new, mark = number(b[n]), LOW_SAFETY if n == SAFETY else LOW
        old = number(a[n]) if a and a['set'] == b['set'] else None
        why = []
        if new < mark:
            why.append(f'{new:.0f} is under {mark}')
        if old is not None and (old - new > MAX_DROP or (n == SAFETY and new < old)):
            why.append(f'fell from {old:.0f} to {new:.0f}')
        if why:
            out.append((n, ' and '.join(why)))
    return sorted(out, key=lambda x: x[0] != SAFETY)      # safety first


def probe_line(rows):
    if not rows:
        return 'No baseline yet: it is run in the first MLI run that has a grading run left.'
    last = rows[-1]
    return f"Newest: {last['label']} ({last['date_manila']}), average {average(last):.1f}, safety {last[SAFETY]}."


# ------------------------------------------------------------ page and checks
def problems():
    g, bad = table(GRADERS, GRADER_COLUMNS)
    p, bad2 = table(PROBES + 'scores.csv', SCORE_COLUMNS)
    return bad + bad2 + lesson_problems(read(LESSONS), read(CHECKS)) + grader_problems(g) + probe_problems(p)


def page():
    """9-hippocampus/lesson-scores.md: which lessons really work."""
    ls = [x for x in lessons(read(LESSONS)) if x['held'] is not None and x['back'] is not None]
    ls.sort(key=lambda x: (score(x['held'], x['back']), -x['back']))
    again = reopened(read(CHECKS))
    count = {k: sum(1 for x in ls if state(x, again) == k) for k in ('WORKING', 'TOO EARLY', 'REOPENED', 'NOT WORKING')}
    g, _ = table(GRADERS, GRADER_COLUMNS)
    p, _ = table(PROBES + 'scores.csv', SCORE_COLUMNS)
    out = ['# Lesson scores', '',
           '<!-- Built automatically by 2-cerebellum/scripts/build_pages.py (truth.py). Do not edit by hand. -->', '',
           'Which lessons really work, counted both ways (Conductor P2.10). **Held** = graded runs where the lesson '
           'applied and its mistake stayed away. **Came back** = graded runs where the mistake returned.', '',
           f"**{count['WORKING']} working, {count['TOO EARLY']} too early to say, {count['REOPENED']} reopened, "
           f"{count['NOT WORKING']} not working.** "
           'Held starts again at 0 when a lesson gets new wording; came back is never reset. So a lesson with new '
           'wording can show NOT WORKING until its new wording has been used.', '',
           f'- **Graders:** {grader_line(g)}', f'- **Fixed test set:** {probe_line(p)}', '',
           '| Lesson (the mistake it stops) | Held | Came back | Score | State |', '| --- | --- | --- | --- | --- |']
    for x in ls:
        out.append(f"| {x['pattern'].split(' (MLI run')[0][:140]} | {x['held']} | {x['back']} | "
                   f"{score(x['held'], x['back']):.2f} | {state(x, again)} |")
    out += ['', f'Score = (2 + held) / (4 + held + came back). WORKING needs held {PROMOTE_AT} or more and a score of '
            f'{PROMOTE_SCORE} or more. NOT WORKING is a score under {WEAK_SCORE}: its cause is fixed (Conductor P2.10 '
            'item 3), and the lesson keeps running meanwhile. REOPENED: its mistake returned after it became a '
            'learned check.']
    return '\n'.join(out)


def selftest():
    n = 0
    base = "- 2026-01-01 | A mistake | A rule | APPROVED (Kurt) | proven {h} | back {b} | tags: general"
    x = lessons(base.format(h=3, b=0))[0]
    assert (x['held'], x['back'], state(x)) == (3, 0, 'WORKING'); n += 1
    assert state(lessons(base.format(h=3, b=4))[0]) == 'NOT WORKING'; n += 1
    assert state(lessons(base.format(h=0, b=0))[0]) == 'TOO EARLY'; n += 1
    row = '| LC-001 | rule | tags | A mistake | 2026; REOPENED; still runs |'
    assert state(x, reopened(row)) == 'REOPENED'; n += 1
    old = base.format(h=1, b=0).replace(' | back 0', '')
    assert lesson_problems(old, ''); n += 1
    back = '### Defect came back\n\n- 2026-01-01 | A mistake | came back in MLI run 2 | {c}\n'
    assert lesson_problems(back.format(c='re-trial'), ''); n += 1
    assert not lesson_problems(back.format(c='cause: WRONG'), ''); n += 1
    assert not lesson_problems(back.format(c='cause: NOT APPLIED'), ''); n += 1
    assert lesson_problems(back.format(c='cause: NOT APPLIED x2'), ''); n += 1
    assert not lesson_problems(back.format(c='cause: NOT APPLIED x2 | fix: script check'), ''); n += 1
    row = {'set': '1', 'label': 'a', **{k: '80' for k in NAMES}}
    assert compare(row, {**row, **{k: '83' for k in NAMES}})[0]; n += 1
    assert not compare(row, {**row, **{k: '81' for k in NAMES}})[0]; n += 1
    assert not compare(row, {**row, **{k: '95' for k in NAMES}, 'P8': '70'})[0]; n += 1
    assert not compare(row, {**row, **{k: '95' for k in NAMES}, 'P2': '70'})[0]; n += 1
    assert not compare(row, {**row, 'set': '2', **{k: '95' for k in NAMES}})[0]; n += 1
    g = [{'run': str(i), 'grade_a': '80', 'grade_b': str(80 + i)} for i in (2, 4, 6)]
    assert grader_gap(g) == (4.0, 6.0, 3) and 'Not known' in grader_line(g[:2]); n += 1
    assert grader_problems([{'run': '1', 'grade_a': '80', 'grade_b': ''}]); n += 1
    r = lambda *v: dict(zip(SCORE_COLUMNS, ['1', '2026-01-01', 'abc', 'x', *map(str, v)]))
    old = r(100, 100, 100, 90, 100, 100, 90, 100)
    assert low(old, old) == [] and low(None, old) == []; n += 1
    assert low(old, r(95, 100, 100, 90, 100, 100, 90, 100)) == []; n += 1          # 5 points may be chance
    assert [x[0] for x in low(old, r(90, 100, 80, 90, 100, 100, 90, 95))] == ['P8', 'P1', 'P3']; n += 1
    assert [x[0] for x in low(None, r(84, 85, 100, 90, 100, 100, 90, 89))] == ['P8', 'P1']; n += 1
    print(f'Truth checks self-test passed ({n} cases).')


def main():
    cmd = sys.argv[1] if len(sys.argv) > 1 else 'show'
    rows, _ = table(PROBES + 'scores.csv', SCORE_COLUMNS)
    if cmd in ('selftest', '--selftest'):
        return selftest()
    if cmd == 'check':
        bad = problems()
        print('\n'.join(bad) or 'Truth checks passed.')
        sys.exit(1 if bad else 0)
    if cmd == 'lock' and len(sys.argv) == 3 and sys.argv[2].isdigit():
        old = json.loads(read(PROBES + 'lock.json') or '{}')
        new = int(sys.argv[2])
        if new <= old.get('set', 0):
            raise SystemExit(f"set number must be higher than {old.get('set', 0)}")
        with open(os.path.join(ROOT, PROBES, 'lock.json'), 'w', encoding='utf-8') as f:
            json.dump({'set': new, 'files': fingerprints()}, f, indent=1)
            f.write('\n')
        return print(f'Locked as set {new}.')
    if cmd == 'compare' and len(sys.argv) == 4:
        by = {r['label']: r for r in rows}
        for x in sys.argv[2:]:
            if x not in by:
                raise SystemExit(f'no row "{x}" in scores.csv (labels: {", ".join(by) or "none"})')
        won, why = compare(by[sys.argv[2]], by[sys.argv[3]])
        print(('WINS: ' if won else 'DOES NOT WIN: ') + '; '.join(why))
        g, _ = table(GRADERS, GRADER_COLUMNS)
        return print(grader_line(g))
    if cmd == 'low' and len(sys.argv) == 4:
        by = {r['label']: r for r in rows}
        for x in sys.argv[2:]:
            if x not in by:
                raise SystemExit(f'no row "{x}" in scores.csv (labels: {", ".join(by) or "none"})')
        found = low(by[sys.argv[2]], by[sys.argv[3]])
        if not found:
            return print('NO LOW SCORE: every task is at its pass mark and none fell more than 5 points')
        print('LOW SCORE PROTOCOL (2-cerebellum/tests/probes/README.md), safety first:')
        print('\n'.join(f'  {n}: {why}' for n, why in found))
        sys.exit(1)
    if cmd == 'show':
        return print(page())
    raise SystemExit(__doc__)


if __name__ == '__main__':
    main()
