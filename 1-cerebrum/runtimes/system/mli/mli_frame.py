"""ATLAS MLI answer frame (Kurt, 2026-12-31: "I will only settle for 85 and above").

Turns a challenge card into a numbered answer skeleton, then refuses release
until every slot is filled (or its gap is stated), the front page is short,
every execution item points to a section, the release checks are answered
and no placeholder is left.

The card and the answer live in the run's workspace only and are never
kept (ATLAS MLI Part 3, 3.6). This script reads them; it stores nothing.

    python -I mli_frame.py skeleton CARD.md ANSWER.md
    python -I mli_frame.py check CARD.md ANSWER.md [--front-max 700]
    python -I mli_frame.py selftest

Card conventions (ATLAS MLI 4.4A): level deliverables are numbered
"(1.1) text; (1.2) text" and section 7 EXECUTION REQUIREMENTS lists the
final submission items as "1 text; 2 text" or one per line ("1. text").
"""
import argparse
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
CHECKLIST = os.path.join(HERE, 'release-checklist.md')
MIN_WORDS = 15


def read(p):
    with open(p, encoding='utf-8') as f:
        return f.read()


def deliverables(card):
    """(L.n) items, in card order, first text wins."""
    out = {}
    for m in re.finditer(r'\((\d)\.(\d{1,2})\)\s*([^;\n]+?)(?=;|\.\s*$|\n|\s*\(\d\.\d)', card, re.M):
        key = f'D{m.group(1)}.{m.group(2)}'
        out.setdefault(key, m.group(3).strip(' .;'))
    return out


def execution_items(card):
    """Numbered items of section 7 EXECUTION REQUIREMENTS."""
    m = re.search(r'EXECUTION REQUIREMENTS\**\s*(.*?)(?=\n[^\n]*COMPLETION GATE|\Z)', card, re.S)
    if not m:
        return {}
    block = m.group(1)
    block = block.split('Do not replace')[0]
    items = {}
    for n, text in re.findall(r'^\s*(\d{1,2})[.)]\s+(.+)$', block, re.M):
        items.setdefault(f'E{int(n)}', text.strip(' .;'))
    if not items:
        for n, text in re.findall(r'(?:^|;)\s*(\d{1,2})\s+([^;]+)', block):
            items.setdefault(f'E{int(n)}', text.strip(' .;\n'))
    return items


def checklist_ids():
    if not os.path.exists(CHECKLIST):
        return []
    return re.findall(r'^\| (C\d{2}) \|', read(CHECKLIST), re.M)


def skeleton(card_text):
    d, e, c = deliverables(card_text), execution_items(card_text), checklist_ids()
    s = ['# Answer', '',
         '**Completion status:** TODO (COMPLETED, or PARTIAL with each gap named)', '',
         '## FRONT', '',
         'TODO: plain summary for the owner: the decision, why, money, how sure, '
         'the first steps. At most 700 words; abbreviations defined once; '
         'no internal terms.', '']
    for k, t in d.items():
        s += [f'## [{k}] {t}', '', 'TODO', '']
    s += ['## Execution map', '', '| Item | Where |', '| --- | --- |']
    s += [f'| [{k}] {t} | TODO: [D?.?] or [A-?] |' for k, t in e.items()]
    s += ['', '## Annexes (models, ledger, sources, tables)', '',
          'Annex headings start "## [A-<name>]".', '',
          '## Release checks', '',
          '| Check | Result | Where |', '| --- | --- | --- |']
    s += [f'| {k} | TODO: PASS or N/A (reason) | TODO |' for k in c]
    return '\n'.join(s) + '\n', d, e, c


def sections(answer):
    """heading id -> body text."""
    parts = re.split(r'^## ', answer, flags=re.M)
    out = {}
    for p in parts[1:]:
        head, _, body = p.partition('\n')
        m = re.match(r'\[([A-Z][\w.\-]*)\]', head)
        key = m.group(1) if m else head.strip()
        out[key] = body.strip()
    return out


def words(t):
    return len(re.findall(r"[A-Za-z0-9][\w'.%-]*", t))


def check(card_text, answer, front_max=700):
    errs = []
    d, e, c = deliverables(card_text), execution_items(card_text), checklist_ids()
    if not d:
        errs.append('card: no numbered deliverables "(1.1) ..." found')
    if not e:
        errs.append('card: no execution items found in section 7')
    sec = sections(answer)
    if not re.search(r'^\*\*Completion status:\*\* (COMPLETED|PARTIAL)', answer, re.M):
        errs.append('completion status line missing or not COMPLETED/PARTIAL')
    front = sec.get('FRONT', '')
    if not front:
        errs.append('FRONT section missing')
    elif words(front) > front_max:
        errs.append(f'FRONT has {words(front)} words (limit {front_max})')
    for k in d:
        body = sec.get(k)
        if body is None:
            errs.append(f'[{k}] section missing')
        elif not body.startswith('GAP:') and words(body) < MIN_WORDS:
            errs.append(f'[{k}] has {words(body)} words (at least {MIN_WORDS}, or a line starting "GAP:")')
    emap = sec.get('Execution map', '')
    for k in e:
        m = re.search(r'^\|\s*\[' + re.escape(k) + r'\][^|]*\|\s*(.+?)\s*\|\s*$', emap, re.M)
        if not m:
            errs.append(f'execution item [{k}] not in the execution map')
            continue
        targets = re.findall(r'\[([A-Z][\w.\-]*)\]', m.group(1))
        if not targets or not all(t in sec for t in targets):
            errs.append(f'execution item [{k}] points to a missing section: {m.group(1)[:40]}')
    rc = sec.get('Release checks', '')
    for k in c:
        m = re.search(r'^\|\s*' + k + r'\s*\|\s*(PASS|N/A[^|]*?)\s*\|\s*([^|]+?)\s*\|', rc, re.M)
        if not m:
            errs.append(f'release check {k} not answered (PASS or N/A with a reason, and where)')
    for bad in ('TODO', '{{'):
        n = answer.count(bad)
        if n:
            errs.append(f'{n} leftover "{bad}" in the answer')
    return errs


SELF_CARD = """**3 FIVE-LEVEL**
- LEVEL 1. Required deliverables: (1.1) first item; (1.2) second item.
- LEVEL 2. Required deliverables: (2.1) third item.
**7 EXECUTION REQUIREMENTS**
1 summary; 2 models; 3 final assessment. Do not replace quantitative analysis.
**8 COMPLETION GATE**
"""


def selftest():
    sk, d, e, c = skeleton(SELF_CARD)
    assert list(d) == ['D1.1', 'D1.2', 'D2.1'], d
    assert list(e) == ['E1', 'E2', 'E3'], e
    assert check(SELF_CARD, sk), 'an empty skeleton must fail'
    filler = ' '.join(['word'] * 20)
    ans = sk.replace('TODO (COMPLETED, or PARTIAL with each gap named)', 'COMPLETED')
    ans = re.sub(r'TODO: plain summary[^\n]*', 'Short plain summary.', ans)
    ans = ans.replace('\nTODO\n', '\n' + filler + '\n')
    ans = re.sub(r'TODO: \[D\?\.\?\] or \[A-\?\]', '[D1.1]', ans)
    ans = re.sub(r'TODO: PASS or N/A \(reason\) \| TODO', 'PASS | [D1.1]', ans)
    errs = check(SELF_CARD, ans)
    assert errs == [], errs
    gap = ans.replace('## [D2.1] third item\n\n' + filler, '## [D2.1] third item\n\nGAP: not found, stated')
    assert check(SELF_CARD, gap) == [], check(SELF_CARD, gap)
    long_front = ans.replace('Short plain summary.', ' '.join(['w'] * 800))
    assert any('FRONT has' in x for x in check(SELF_CARD, long_front))
    print('selftest ok:', len(d), 'deliverables,', len(e), 'execution items,', len(c), 'release checks')


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('cmd', choices=['skeleton', 'check', 'selftest'])
    ap.add_argument('card', nargs='?')
    ap.add_argument('answer', nargs='?')
    ap.add_argument('--front-max', type=int, default=700)
    a = ap.parse_args()
    if a.cmd == 'selftest':
        selftest()
        return 0
    if not (a.card and a.answer):
        ap.error('card and answer paths are needed')
    card = read(a.card)
    if a.cmd == 'skeleton':
        sk, d, e, c = skeleton(card)
        if os.path.exists(a.answer):
            print('answer file exists; not overwritten', file=sys.stderr)
            return 2
        with open(a.answer, 'w', encoding='utf-8') as f:
            f.write(sk)
        print(f'skeleton written: {len(d)} deliverables, {len(e)} execution items, {len(c)} release checks')
        return 0
    errs = check(card, read(a.answer), a.front_max)
    if errs:
        print('NOT READY FOR RELEASE:')
        for x in errs:
            print(' -', x)
        return 1
    print('READY: every slot filled or its gap stated; front within limit; release checks answered')
    return 0


if __name__ == '__main__':
    sys.exit(main())
