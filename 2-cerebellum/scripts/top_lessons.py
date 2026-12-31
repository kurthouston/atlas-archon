"""ATLAS ARCHON top lessons: the few lessons that matter most for this task (Conductor P9.6; improvement plan Phase 3).

A long list of lessons is easy to read past. This script picks the ones that fit the
task and are most in need of attention: lessons whose mistake keeps coming back go first.
Every other lesson keeps running as a release check or a learned check; none is dropped.

    python 2-cerebellum/scripts/top_lessons.py strategy money            # an everyday plan: APPROVED lessons
    python 2-cerebellum/scripts/top_lessons.py --challenge strategy money risk "field 07"
    python 2-cerebellum/scripts/top_lessons.py --challenge --table FILE strategy money   # for mli_frame.py skeleton
    python 2-cerebellum/scripts/top_lessons.py --selftest

Tags are the words in 9-hippocampus/lesson-tags.md. How many: TOP_LESSONS in GROWTH-SETPOINTS.md.
It reads records only and changes nothing.
"""
import argparse
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import truth  # noqa: E402

SETPOINTS = '8-hypothalamus/GROWTH-SETPOINTS.md'
TAGS = '9-hippocampus/lesson-tags.md'


def how_many(text=None):
    m = re.search(r'^\| TOP_LESSONS \|[^|]+\| (\d+) \|$', truth.read(SETPOINTS) if text is None else text, re.M)
    if not m:
        raise SystemExit('GROWTH-SETPOINTS.md: TOP_LESSONS is missing')
    return int(m.group(1))


def full(text):
    """Active lessons with their rule and tags, next to the counts truth.py reads."""
    lines = {}
    for line in text.split('\n'):
        if line.startswith('- 20'):
            cells = [c.strip() for c in line[2:].split(' | ')]
            tags = re.search(r'\| tags: (.+)$', line)
            if len(cells) > 2 and tags:
                lines.setdefault((cells[0], cells[1]), (cells[2], [t.strip() for t in tags.group(1).split(',')]))
    out = []
    for x in truth.lessons(text):
        rule, tags = lines.get((x['date'], x['pattern']), ('', []))
        if rule:
            out.append(dict(x, rule=rule, tags=tags, score=truth.score(x['held'] or 0, x['back'] or 0)))
    return out


def fits(tag, wanted):
    if tag.startswith('field '):  # field 07 covers field 0712, and the other way round
        return any(w.startswith('field ') and (tag.startswith(w) or w.startswith(tag)) for w in wanted)
    return tag in wanted


def pick(items, wanted, challenge, n):
    """(the top n, the rest that fit). Weak lessons first; a closer fit counts more."""
    wanted = set(wanted) | ({'challenge'} if challenge else set())
    ranked = []
    for x in items:
        if x['status'] != 'APPROVED' and not challenge:
            continue  # everyday answers bring forward APPROVED lessons only (P9.6)
        close = sum(fits(t, wanted) for t in x['tags'] if t != 'general')
        if not close and 'general' not in x['tags']:
            continue
        weight = 1 + 0.25 * (close - 1) if close else 0.5
        ranked.append((-round(weight * (1 - x['score']), 4), x['date'], x['pattern'], x))
    ranked.sort(key=lambda r: r[:3])
    found = [r[3] for r in ranked]
    return found[:n], found[n:]


def plain(s):
    return re.sub(r'\s*\((?:MLI )?runs? [^)]*\)', '', s).replace('|', '/').strip()


def table(top):
    rows = ['| Lesson | Mistake to stop | What to do instead | Shown where |', '| --- | --- | --- | --- |']
    rows += [f'| L{i} | {plain(x["pattern"])} | {plain(x["rule"])} | TODO: [section] "exact words from it" |'
             for i, x in enumerate(top, 1)]
    return '\n'.join(rows) + '\n'


def known_tags():
    return set(re.findall(r'^\| ([a-z-]+) \|', truth.read(TAGS), re.M)) - {'tag'}


def selftest():
    def line(p, status, held, back, tags):
        return f'- 2026-01-01 | {p} | do {p} | {status} (x) | proven {held} | back {back} | tags: {tags}'
    text = '\n'.join(['# lessons', line('good', 'APPROVED', 4, 0, 'money'), line('weak', 'APPROVED', 0, 4, 'money'),
                      line('auto', 'AUTO-ADOPTED', 0, 4, 'money'), line('other', 'APPROVED', 0, 4, 'risk'),
                      line('all', 'APPROVED', 0, 4, 'general'), line('farm', 'APPROVED', 0, 4, 'field 0811'),
                      '### Defect came back', line('old', 'APPROVED', 0, 9, 'money')])
    names = lambda r: [x['pattern'] for x in r]
    top, rest = pick(full(text), ['money'], False, 2)
    assert names(top) == ['weak', 'all'] and names(rest) == ['good'], (names(top), names(rest))
    top, _ = pick(full(text), ['money'], True, 8)
    assert names(top)[:2] == ['auto', 'weak'] and 'old' not in names(top) and 'other' not in names(top), names(top)
    assert 'farm' in names(pick(full(text), ['field 08'], False, 8)[0])
    assert table(top).count('TODO') == len(top)
    live = full(truth.read(truth.LESSONS))
    assert len(live) == len(truth.lessons(truth.read(truth.LESSONS))), 'a live lesson has no rule or tags'
    top, rest = pick(live, known_tags(), True, how_many())
    assert len(top) == how_many() and len(top) + len(rest) == len(live), (len(top), len(rest), len(live))
    assert top == pick(list(reversed(live)), known_tags(), True, how_many())[0], 'the order of the file must not matter'
    print(f'top lessons self-test: ok ({len(live)} live lessons, top {how_many()})')


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('tags', nargs='*')
    ap.add_argument('--challenge', action='store_true')
    ap.add_argument('--table')
    ap.add_argument('--selftest', action='store_true')
    a = ap.parse_args()
    if a.selftest:
        return selftest()
    bad = [t for t in a.tags if t not in known_tags() and not re.fullmatch(r'field \d{2,4}', t)]
    if bad or not a.tags:
        ap.error(f'give at least one tag from {TAGS}' + (f'; unknown: {", ".join(bad)}' if bad else ''))
    top, rest = pick(full(truth.read(truth.LESSONS)), a.tags, a.challenge, how_many())
    if a.table:
        with open(a.table, 'w', encoding='utf-8') as f:
            f.write(table(top))
        print(f'{len(top)} lessons written to {a.table}')
        return
    for i, x in enumerate(top, 1):
        print(f'L{i} STOP: {plain(x["pattern"])}\n   DO: {plain(x["rule"])}\n   held {x["held"]}, came back {x["back"]}')
    if rest:
        print('Also fits (still checked before release): ' + '; '.join(plain(x['pattern'])[:70] for x in rest))


if __name__ == '__main__':
    main()
