"""ATLAS MLI numbers from code (Kurt, 2026-12-31: "I will only settle for 85 and above").

Every figure in an answer comes from the model's own results file, never
typed by hand. The model saves its outputs as JSON (a flat dict of
key -> number or text); the answer draft writes {{key}} or {{key:fmt}}
(fmt is a Python format, e.g. {{gap:.3f}}, {{share:.1%}}, {{n:,.0f}}).

    python -I mli_numbers.py render DRAFT.md RESULTS.json ANSWER.md
    python -I mli_numbers.py audit ANSWER.md RESULTS.json
    python -I mli_numbers.py runs DRAFT.md RESULTS.json
    python -I mli_numbers.py selftest

render  fills every placeholder; an unknown key stops it (nothing written).
audit   lists numbers in the answer with a decimal point or 4+ digits that
        match no results value; each one must be a cited source figure or
        a labelled assumption. It reports; it does not decide.

runs    (Kurt, 2026-12-31 21:21; ATLAS MLI 2.18) every model run is saved under a key
        that starts with run_ (run_shock_all, run_low_price). Each one must be used in
        the draft, also the runs that go against the choice. One left out stops it.

The draft, the answer and the results are kept in the run's case file
(ATLAS MLI Part 3, 3.6; case_file.py).
"""
import argparse
import json
import re
import sys

PH = re.compile(r'\{\{\s*([A-Za-z_][\w.]*)\s*(?::([^}]+))?\}\}')
NUM = re.compile(r'(?<![\w.])-?\d[\d,]*\.\d+|(?<![\w.])-?\d{1,3}(?:,\d{3})+(?![\d.])|(?<![\w.,])-?\d{4,}(?![\d.,])')


def fmt(v, spec):
    if spec:
        return format(v, spec)
    if isinstance(v, float):
        return f'{v:.3f}'.rstrip('0').rstrip('.')
    return str(v)


def render(draft, results):
    missing = sorted({m.group(1) for m in PH.finditer(draft) if m.group(1) not in results})
    if missing:
        raise KeyError('unknown result keys: ' + ', '.join(missing))
    n = len(PH.findall(draft))
    return PH.sub(lambda m: fmt(results[m.group(1)], m.group(2)), draft), n


def variants(v):
    if isinstance(v, bool) or not isinstance(v, (int, float)):
        return set()
    out = set()
    for d in range(0, 5):
        s = f'{v:.{d}f}'
        out.add(s)
        out.add(f'{v:,.{d}f}')
        if abs(v) <= 1:
            out.add(f'{v*100:.{d}f}')
    return out


def audit(answer, results):
    known = set()
    for v in results.values():
        known |= variants(v)
    flagged = []
    for line_no, line in enumerate(answer.splitlines(), 1):
        if 'http' in line:
            continue  # source rows carry their own citation
        for m in NUM.finditer(line):
            s = m.group(0)
            if s.lstrip('-') not in known and s not in known and not re.fullmatch(r'(19|20)\d\d', s):
                flagged.append((line_no, s))
    return flagged


def left_out(draft, results):
    """(all run_ keys, those the draft never shows)"""
    used = {m.group(1) for m in PH.finditer(draft)}
    keys = [k for k in results if k.startswith('run_')]
    return keys, [k for k in keys if k not in used]


def selftest():
    r = {'gap': -0.5678, 'share': 0.285, 'n': 37759}
    out, n = render('gap {{gap:.3f}}, share {{share:.1%}}, n {{n:,.0f}}', r)
    assert out == 'gap -0.568, share 28.5%, n 37,759' and n == 3, out
    try:
        render('{{nope}}', r)
        raise AssertionError('unknown key must stop render')
    except KeyError:
        pass
    flags = audit('gap -0.568 and 12.34 and 37,759 in 2026', r)
    assert [s for _, s in flags] == ['12.34'], flags
    assert left_out('{{run_a:.1f}}', {'run_a': 1.0, 'run_b': 2.0, 'x': 3}) == (['run_a', 'run_b'], ['run_b'])
    print('selftest ok')


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('cmd', choices=['render', 'audit', 'runs', 'selftest'])
    ap.add_argument('files', nargs='*')
    a = ap.parse_args()
    if a.cmd == 'selftest':
        selftest()
        return 0
    if a.cmd == 'render':
        if len(a.files) != 3:
            ap.error('render DRAFT RESULTS ANSWER')
        draft = open(a.files[0], encoding='utf-8').read()
        results = json.load(open(a.files[1], encoding='utf-8'))
        try:
            out, n = render(draft, results)
        except KeyError as e:
            print('NOT RENDERED:', e)
            return 1
        open(a.files[2], 'w', encoding='utf-8').write(out)
        print(f'rendered {n} figures from the results file')
        return 0
    if a.cmd == 'runs':
        if len(a.files) != 2:
            ap.error('runs DRAFT RESULTS')
        keys, out = left_out(open(a.files[0], encoding='utf-8').read(), json.load(open(a.files[1], encoding='utf-8')))
        if not keys:
            print('NO RUNS SAVED: save every model run under a key that starts with run_ (no model at all: say so in the answer)')
            return 1
        print(f'RUNS LEFT OUT ({len(out)} of {len(keys)}): ' + ', '.join(out) if out else f'RUNS: all {len(keys)} are shown')
        return 1 if out else 0
    if len(a.files) != 2:
        ap.error('audit ANSWER RESULTS')
    answer = open(a.files[0], encoding='utf-8').read()
    results = json.load(open(a.files[1], encoding='utf-8'))
    flags = audit(answer, results)
    if not flags:
        print('AUDIT: every decimal or long number matches a results value (or a dated year)')
        return 0
    print(f'AUDIT: {len(flags)} numbers not from the results file; each must be a cited source figure or a labelled assumption:')
    for ln, s in flags:
        print(f'  line {ln}: {s}')
    return 0


if __name__ == '__main__':
    sys.exit(main())
