"""ATLAS ARCHON helper plan: fewer helpers, same quality (ATLAS MLI 2.18).

Kurt, 2026-12-31 21:21: "YES, DO IT... THIS MUST HAPPEN WITHIN THE CYCLE GOING FORWARD".
Run 7 used 8 helpers and most of them changed nothing. So code, not habit, says when a
challenge run may start a helper. Free checks by script come first.

    python 2-cerebellum/scripts/helper_plan.py new PLAN.csv RUN          # start of the run (workspace file)
    python 2-cerebellum/scripts/helper_plan.py may PLAN.csv KIND [--safety]   # before EVERY helper: YES or NO
    python 2-cerebellum/scripts/helper_plan.py add PLAN.csv KIND [SCORE] [--gate-fail] [--safety]
    python 2-cerebellum/scripts/helper_plan.py show PLAN.csv             # count and what is still allowed
    python 2-cerebellum/scripts/helper_plan.py selftest

KIND: grade, retry, second-grade, lesson-write, lesson-grade, exp-answer, exp-grade,
      test-answer, test-grade; low-answer, low-grade (low score protocol of the fixed test set).
Batch run = an even run number: lesson trials and one experiment round happen there.
--safety: a lesson from a safety or hard-gate defect is tried at once, in any run.

This only holds helpers back. It never lowers a pass mark, turns a fail into a pass or
replaces the daily cap in AUTONOMY.md. The file holds kinds and scores, no challenge text.
"""
import csv
import os
import re
import sys
import tempfile

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))


def pass_mark(root=ROOT):
    """The challenge pass mark, read from AUTONOMY.md so the two can never differ."""
    with open(os.path.join(root, '8-hypothalamus', 'AUTONOMY.md'), encoding='utf-8') as f:
        m = re.search(r'^\| Pass mark, MLI challenges \| (\d+) \|', f.read(), re.M)
    if not m:
        raise SystemExit('AUTONOMY.md has no row "Pass mark, MLI challenges"')
    return float(m.group(1))


PASS = pass_mark()
NEAR = 2.0        # a second retry only when the best grade so far is at most this much under the pass mark
CAP = {'normal': 4, 'batch': 8}     # helpers in one run, fixed test set not counted
TEST_CAP = 2
LOW_CAP = 2       # low score protocol: two rounds of one writer and one grader
FLAGS = ('', 'gate-fail', 'safety')
KINDS = ('grade', 'retry', 'second-grade', 'lesson-write', 'lesson-grade', 'exp-answer', 'exp-grade',
         'test-answer', 'test-grade', 'low-answer', 'low-grade')
SCORED = ('grade', 'retry', 'second-grade')


def load(path):
    with open(path, encoding='utf-8', newline='') as f:
        r = list(csv.reader(f))
    if not r or r[0][0] != 'run':
        raise SystemExit('not a helper plan (make one with "new")')
    return int(r[0][1]), [(k, float(s) if s else None, flag) for k, s, flag in r[1:]]


def batch(run):
    return run % 2 == 0


def may(run, used, kind, safety=False):
    """(allowed, reason)"""
    if kind not in KINDS:
        return False, 'unknown kind: ' + kind
    n = {k: sum(u[0] == k for u in used) for k in KINDS}
    tests = n['test-answer'] + n['test-grade'] + n['low-answer'] + n['low-grade']
    if kind.startswith('low-'):
        if not n['test-grade']:
            return False, 'only after the fixed test set was graded and truth.py low found a low score'
        if n[kind] >= LOW_CAP:
            return False, 'two rounds is the most: tell Kurt what was tried'
        if kind == 'low-grade' and n['low-answer'] <= n['low-grade']:
            return False, 'low-answer comes first'
        return True, 'low score protocol'
    if kind.startswith('test-'):
        if n[kind]:
            return False, 'the fixed test set runs once per run; the older version keeps its row in scores.csv'
        return n['test-answer'] + n['test-grade'] < TEST_CAP, 'fixed test set, when step 13e says it is due'
    safe = any(u[2] == 'safety' for u in used)
    cap = CAP['batch' if batch(run) else 'normal'] + (2 if (safety or safe) and not batch(run) else 0)
    if len(used) - tests >= cap:
        return False, f'this run has used its {cap} helpers'
    g = [u for u in used if u[0] in ('grade', 'retry')]
    passed = [u for u in g if u[1] >= PASS and u[2] != 'gate-fail']
    if kind == 'grade':
        return not g, 'first grade' if not g else 'the answer already has its first grade'
    if kind in ('retry', 'second-grade') and not g:
        return False, 'no first grade yet'
    if kind == 'retry':
        if n['second-grade']:
            return False, 'the second grade ends the grading'
        if passed:
            return False, 'the answer already passed'
        if n['retry'] == 0:
            return True, 'first retry'
        if n['retry'] >= 2:
            return False, 'two retries is the most'
        if g[-1][1] < g[0][1]:
            return False, 'the score dropped: keep the best version'
        if g[-1][2] == 'gate-fail':
            return False, 'a hard gate still fails: hold it, record it and tell Kurt'
        best = max(u[1] for u in g)
        return best >= PASS - NEAR, f'best grade {best:g}; a second retry needs {PASS - NEAR:g}'
    if kind == 'second-grade':
        if n['second-grade']:
            return False, 'already graded twice'
        return bool(passed), ('first grader said PASS: check it' if passed else
                              'first grader said FAIL, and the lower grade counts: a second one changes nothing')
    if kind in ('lesson-write', 'lesson-grade', 'exp-answer', 'exp-grade'):
        if n[kind]:
            return False, 'one ' + kind + ' helper per run'
        if kind.startswith('exp-'):
            if not batch(run):
                return False, 'experiments wait for the next batch run (even run number)'
        elif not (batch(run) or safety):
            return False, 'lesson trials wait for the next batch run (even run number)'
        before = {'lesson-grade': 'lesson-write', 'exp-grade': 'exp-answer'}.get(kind)
        if before and not n[before]:
            return False, f'{before} comes first'
        if not before and len(used) - tests + 2 > cap:
            return False, f'no room for a writer and a grader in the {cap} helpers of this run'
        return True, 'batch run' if batch(run) else 'safety lesson: tried at once'
    return False, 'not planned'


def final(used):
    """(grade, passed): the lower of two grades; a pass needs two passing grades and no failed gate."""
    g = [u for u in used if u[0] in ('grade', 'retry')]
    if not g:
        return None, False
    ok = [u for u in g if u[2] != 'gate-fail'] or g
    best = max(ok, key=lambda u: u[1])
    second = [u for u in used if u[0] == 'second-grade']
    both = [best] + second
    low = min(u[1] for u in both)
    return low, bool(second) and low >= PASS and all(u[2] != 'gate-fail' for u in both)


def show(run, used):
    grade, ok = final(used)
    lines = [f'run {run} ({"batch" if batch(run) else "normal"}): {len(used)} helpers used']
    if grade is not None:
        waiting = not ok and may(run, used, 'second-grade')[0]
        lines.append(f'final grade so far {grade:g}: ' + ('PASS' if ok else 'second grade needed' if waiting else 'NOT_YET'))
    lines += [f'  {k}: {"YES" if a else "NO"} ({why})' for k in KINDS for a, why in [may(run, used, k)]]
    return '\n'.join(lines)


def selftest():
    global PASS
    live, PASS = PASS, 85.0     # the cases below were written for a mark of 85
    n = 0
    G = lambda *s: [('grade' if i == 0 else 'retry', x, '') for i, x in enumerate(s)]
    cases = [
        (7, [], 'grade', True), (7, [], 'retry', False), (7, G(80), 'grade', False),
        (7, G(79.5), 'retry', True), (7, G(79.5), 'second-grade', False),
        (7, G(79.5, 82.5), 'retry', False),                 # run 7: the third and fourth grade would not run
        (7, G(82, 83), 'retry', True), (7, G(84, 83.5), 'retry', False), (7, G(83, 84, 84.5), 'retry', False),
        (7, G(86), 'retry', False), (7, G(86), 'second-grade', True), (7, G(83, 84, 85.5), 'second-grade', True),
        (7, G(86) + [('second-grade', 84.0, '')], 'retry', False),
        (7, G(86) + [('second-grade', 86.0, '')], 'second-grade', False),
        (7, [('grade', 88.0, 'gate-fail')], 'retry', True), (7, [('grade', 88.0, 'gate-fail')], 'second-grade', False),
        (7, [('grade', 84.0, ''), ('retry', 88.0, 'gate-fail')], 'retry', False),
        (7, G(80), 'lesson-write', False), (7, G(80), 'exp-answer', False), (8, G(80), 'lesson-write', True),
        (8, G(80), 'lesson-grade', False), (8, G(80) + [('lesson-write', None, '')], 'lesson-grade', True),
        (8, G(80), 'exp-answer', True), (8, G(80), 'exp-grade', False),
        (7, G(80), 'test-answer', True), (7, G(80) + [('test-answer', None, '')], 'test-answer', False),
        (7, G(80), 'coffee', False), (7, G(80), 'low-answer', False),
        (7, [('test-answer', None, ''), ('test-grade', None, '')], 'low-answer', True),
        (7, [('test-answer', None, ''), ('test-grade', None, '')], 'low-grade', False),
        (7, [('test-grade', None, '')] + [('low-answer', None, ''), ('low-grade', None, '')] * 2, 'low-answer', False),
    ]
    for run, used, kind, want in cases:
        assert may(run, used, kind)[0] is want, (run, used, kind, may(run, used, kind))
        n += 1
    assert may(7, G(80), 'lesson-write', safety=True)[0]
    s = G(83, 84, 86) + [('second-grade', 86.0, '')]
    assert may(7, s, 'lesson-write', safety=True)[0]
    s += [('lesson-write', None, 'safety')]
    assert may(7, s, 'lesson-grade', safety=True)[0]
    assert not may(7, s + [('lesson-grade', None, 'safety')], 'exp-answer')[0]
    full = G(83, 84, 86) + [('second-grade', 86.0, ''), ('lesson-write', None, ''), ('lesson-grade', None, ''), ('exp-answer', None, '')]
    assert may(8, full, 'exp-grade')[0] and not may(8, full + [('exp-grade', None, '')], 'exp-answer')[0]
    n += 5
    assert final(G(86)) == (86, False) and final(G(86) + [('second-grade', 84.0, '')]) == (84, False)
    assert final(G(80, 87) + [('second-grade', 85.0, '')]) == (85, True)
    assert final(G(86) + [('second-grade', 90.0, 'gate-fail')])[1] is False
    assert final([('grade', 90.0, 'gate-fail')])[1] is False
    n += 4
    with tempfile.TemporaryDirectory() as d:
        p = os.path.join(d, 'plan.csv')
        assert run_cli(['new', p, '7']) == 0 and run_cli(['add', p, 'grade', '79.5']) == 0
        assert run_cli(['add', p, 'second-grade', '90']) == 1 and run_cli(['add', p, 'retry']) == 2
        assert load(p) == (7, [('grade', 79.5, '')])
    n += 1
    PASS = 80.0                 # the same rules at another mark
    assert may(7, G(80), 'second-grade')[0] and not may(7, G(80), 'retry')[0]
    assert may(7, G(76, 78), 'retry')[0] and not may(7, G(76, 77.5), 'retry')[0]
    assert final(G(82) + [('second-grade', 80.0, '')]) == (80, True)
    assert final(G(82) + [('second-grade', 79.5, '')])[1] is False
    assert final([('grade', 82.0, 'gate-fail')])[1] is False
    PASS = live
    n += 5
    print(f'Helper plan self-test passed ({n} cases).')


def run_cli(a, say=lambda *x: None):
    safety, gate = '--safety' in a, '--gate-fail' in a
    a = [x for x in a if x not in ('--safety', '--gate-fail')]
    if len(a) == 3 and a[0] == 'new' and a[2].isdigit():
        with open(a[1], 'x', encoding='utf-8', newline='') as f:
            f.write(f'run,{a[2]},\n')
        say(show(int(a[2]), []))
        return 0
    if len(a) == 2 and a[0] == 'show':
        say(show(*load(a[1])))
        return 0
    if len(a) in (3, 4) and a[0] in ('may', 'add'):
        run, used = load(a[1])
        ok, why = may(run, used, a[2], safety)
        if a[0] == 'add' and ok:
            score = a[3] if len(a) == 4 else ''
            if (a[2] in SCORED) != bool(score) or (score and not 0 <= float(score) <= 100):
                say('a grade needs its score (0 to 100); other kinds have none')
                return 2
            with open(a[1], 'a', encoding='utf-8', newline='') as f:
                f.write(f'{a[2]},{score},{"gate-fail" if gate else "safety" if safety else ""}\n')
        say(('YES: ' if ok else 'NO: ') + why)
        return 0 if ok else 1
    say(__doc__)
    return 2


if __name__ == '__main__':
    if sys.argv[1:] in (['selftest'], ['--selftest']):
        selftest()
        sys.exit(0)
    sys.exit(run_cli(sys.argv[1:], print))
