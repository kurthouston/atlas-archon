"""ATLAS ARCHON run sheet: a challenge run is done only when every step is done (ATLAS MLI 2.17).

Kurt, 2026-12-31: "I need to do what has not been done now. and going forward." Run 6 passed,
but four learning steps were left open and called HELD, although a fresh helper could have done
them. Now the run keeps a sheet, and code decides whether it may say "done from A to Z".

    python 2-cerebellum/scripts/run_sheet.py new SHEET.md        # start of the run (workspace file)
    python 2-cerebellum/scripts/run_sheet.py check SHEET.md      # before the final message
    python 2-cerebellum/scripts/run_sheet.py selftest

Each step is DONE (with its proof), NOT DUE (with the reason) or OPEN (with a reason of the list
below, and when it is done). OPEN never blocks a pass; it blocks only the words "done from A to Z".
The sheet holds no challenge text. It is kept in the run's case file (ATLAS MLI 3.6).
"""
import re
import sys

STEPS = [
    ('draw', 'Draw, card, size and safety gate'),
    ('done-first', 'Done first, prediction, top lessons'),
    ('answer', 'Answer released by mli_frame.py check (READY)'),
    ('grade', 'Independent grade and any retries'),
    ('double-grade', 'Second blind grade; the lower one counts'),
    ('helper-plan', 'Helper plan asked before every helper; count on the ticket'),
    ('ticket', 'Results ticket with every grade'),
    ('records', 'Register, results row, grader checks, counts, checklist'),
    ('new-lessons', 'Every new lesson tried blind'),
    ('returned-lessons', 'Every returned lesson that was due tried again'),
    ('part-fix', 'Script fix for a rule not applied twice: built and tested'),
    ('fixed-test', 'Fixed test set answered and graded'),
    ('growth', 'Growth measured and noted'),
    ('watch', 'Sub-field watch'),
    ('monthly', 'Monthly check-up and weekly report'),
    ('merge', 'Records merged, checks green on main, Notion map updated'),
    ('case-file', 'Case file saved; review written when the grade is under the pass mark'),
    ('clean-up', 'Ticket closed, branch deleted; no case file removed'),
]
MUST = ('draw', 'done-first', 'answer', 'grade', 'double-grade', 'helper-plan', 'ticket', 'records', 'case-file')   # never OPEN
# the lower grade counts, so a second one after a fail changes nothing (Kurt 2026-12-31 21:21; ATLAS MLI 2.18)
SKIP = {'double-grade': 'first grader said FAIL'}
REASONS = {
    'CAP': 'a cap in AUTONOMY.md is used up',
    'KURT': 'only Kurt can say yes to it',
    'DOWN': 'a tool or connection is down after two tries',
}
EXCUSES = [   # reasons that a fresh helper or a second try removes
    (r'\bkeys?\b', 'a session that has read the keys uses a fresh trial helper to answer'),
    (r'\btime\b|\blong\b|\blater\b', 'no time is not a reason: do it now'),
    (r'next run', 'say which reason of the list applies, not only when it will be done'),
]


def new():
    s = ['# Run sheet', '', 'States: DONE | NOT DUE | OPEN. Proof or reason in the last cell; OPEN starts with '
         'CAP:, KURT: or DOWN: and says when it will be done.', '', '| Step | What | State | Proof or reason |', '| --- | --- | --- | --- |']
    return '\n'.join(s + [f'| {k} | {t} | TODO | TODO |' for k, t in STEPS]) + '\n'


def check(text):
    """(problems, open steps)"""
    bad, still = [], []
    for k, what in STEPS:
        m = re.search(r'^\| ' + re.escape(k) + r' \|[^|]*\|([^|]*)\|(.*)\|\s*$', text, re.M)
        if not m:
            bad.append(f'{k}: no row')
            continue
        state, why = m.group(1).strip(), m.group(2).strip()
        if state not in ('DONE', 'NOT DUE', 'OPEN'):
            bad.append(f'{k}: state must be DONE, NOT DUE or OPEN')
            continue
        if len(re.findall(r'\w+', why)) < 3 or 'TODO' in why:
            bad.append(f'{k}: give the proof or the reason (3 words or more)')
        if state == 'NOT DUE' and k in MUST and not (k in SKIP and why.startswith(SKIP[k])):
            bad.append(f'{k}: this step is always due')
        if state == 'OPEN':
            still.append((k, what, why))
            if k in MUST:
                bad.append(f'{k}: a run cannot end with this step open')
            code = re.match(r'([A-Z]+):', why)
            if not code or code.group(1) not in REASONS:
                bad.append(f'{k}: OPEN needs CAP:, KURT: or DOWN:')
            for pat, answer in EXCUSES:
                if re.search(pat, why, re.I) and not (code and code.group(1) in REASONS and pat != EXCUSES[0][0]):
                    bad.append(f'{k}: not accepted, {answer}')
    return bad, still


def selftest():
    n = 0
    full = new().replace('| TODO | TODO |', '| DONE | shown on the ticket |')
    assert check(full) == ([], []), check(full); n += 1
    assert len(check(new())[0]) == len(STEPS); n += 1

    def put(k, state, why):
        return re.sub(r'(\| ' + k + r' \|[^|]*\|).*', lambda m: f'{m.group(1)} {state} | {why} |', full)
    cases = [   # the reasons of run 6, then good ones
        (put('fixed-test', 'OPEN', 'HELD: this session has read the keys'), 'fresh trial helper'),
        (put('part-fix', 'OPEN', 'first in line next run'), 'needs CAP'),
        (put('returned-lessons', 'OPEN', 'no time left today'), 'no time is not a reason'),
        (put('double-grade', 'OPEN', 'CAP: 15 of 15 used, done on 1 January'), 'cannot end with this step open'),
        (put('grade', 'NOT DUE', 'not needed this time'), 'always due'),
        (put('double-grade', 'NOT DUE', 'not needed this time'), 'always due'),
        (put('growth', 'DONE', 'ok'), 'give the proof'),
        (full.replace('| merge |', '| marge |'), 'merge: no row'),
    ]
    for text, why in cases:
        assert any(why in x for x in check(text)[0]), (why, check(text)); n += 1
    bad, still = check(put('fixed-test', 'OPEN', 'CAP: 15 of 15 used, done on 1 January'))
    assert bad == [] and still[0][0] == 'fixed-test'; n += 1
    assert check(put('double-grade', 'NOT DUE', 'first grader said FAIL (82.5)')) == ([], []); n += 1
    print(f'Run sheet self-test passed ({n} cases).')


def main():
    a = sys.argv[1:]
    if a in (['selftest'], ['--selftest']):
        selftest()
        return 0
    if len(a) != 2 or a[0] not in ('new', 'check'):
        print(__doc__)
        return 2
    if a[0] == 'new':
        with open(a[1], 'x', encoding='utf-8') as f:
            f.write(new())
        print(f'run sheet written: {len(STEPS)} steps')
        return 0
    with open(a[1], encoding='utf-8') as f:
        bad, still = check(f.read())
    if bad:
        print('NOT READY FOR THE FINAL MESSAGE:\n' + '\n'.join(f' - {x}' for x in bad))
        return 1
    if still:
        print(f'DONE EXCEPT {len(still)} (tell Kurt in the first lines, with the reason and the date):')
        print('\n'.join(f' - {what}: {why}' for _, what, why in still))
    else:
        print('DONE FROM A TO Z: every step is done or not due')
    return 0


if __name__ == '__main__':
    sys.exit(main())
