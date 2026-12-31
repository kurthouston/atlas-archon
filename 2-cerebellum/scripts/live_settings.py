"""ATLAS ARCHON live settings: one live value for each setting (Conductor P3.8 SETTINGS; improvement plan Phase 2).

Each setting has ONE master place. Every other page that repeats the value is listed
here too, and the check fails when one of them says something else.

    python 2-cerebellum/scripts/live_settings.py check
    python 2-cerebellum/scripts/live_settings.py selftest

The page 8-hypothalamus/LIVE-SETTINGS.md is written by build_pages.py from here. Old
values are kept in 8-hypothalamus/replaced-values.csv. It never changes a setting.
"""
import csv
import io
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
AUTO, GROW = '8-hypothalamus/AUTONOMY.md', '8-hypothalamus/GROWTH-SETPOINTS.md'
R = '1-cerebrum/conductor/recall/'
MLI = '1-cerebrum/runtimes/system/mli/'
RULES = '1-cerebrum/4-frontal-lobe/GROWTH-RULES.md'
GATE, TRUTH = '2-cerebellum/quality-gate.md', '2-cerebellum/scripts/truth.py'
OLD = '8-hypothalamus/replaced-values.csv'
OLD_COLUMNS = ['setting', 'old_value', 'new_value', 'date', 'why']


def row(name):
    return r'^\| ' + re.escape(name).replace('\\ ', ' ') + r' \| (\d+)'


def key(name):
    return r'^\| ' + name + r' \| [^|]+ \| ([\d.]+) \|'


# setting, (master page, pattern), [(other page, pattern), ...]; spaces in a pattern match line breaks
SETTINGS = [
    ('Self-learning mode', (AUTO, r'^\| MODE \| (\w+)'), []),
    ('Challenge runs merge their own proven changes', (AUTO, r'^\| Auto-merge \(challenge cycle\) \| (\w+)'), []),
    ('Pass mark, everyday answers and tests', (AUTO, row('Pass mark, everyday answers and tests')),
     [(GROW, key('PASS_MARK')), (R + 'r2-grading.txt', r'PASS MARK: (\d+) for everyday'),
      (RULES, r'≥ pass mark \((\d+)\)')]),
    ('Pass mark, health, legal and money answers', (AUTO, row('Pass mark, health, legal and money answers')),
     [(R + 'r2-grading.txt', r'; (\d+) for health, legal and money')]),
    ('Pass mark, MLI challenges', (AUTO, row('Pass mark, MLI challenges')),
     [(MLI + 'part-2-cerebellum.txt', r'"Pass mark, MLI challenges", (\d+)'),
      (MLI + 'part-2-cerebellum.txt', r'The pass mark stays (\d+)')]),
    ('Pass mark ceiling', (AUTO, row('Pass mark ceiling')),
     [(R + 'r2-grading.txt', r'to a ceiling of (\d+)'), (MLI + 'part-2-cerebellum.txt', r'by the ratchet to (\d+)')]),
    ('Retries, everyday answers', (AUTO, row('Retries, everyday answers')),
     [(GATE, r'Everyday answers: at most (\d) retry'), (R + 'r2-grading.txt', r'Everyday answers: at most (\d) retry')]),
    ('Retries, tests, challenges and high-stakes answers',
     (AUTO, row('Retries, tests, challenges and high-stakes answers')),
     [(GATE, r'high-stakes answers: at most (\d)'), (R + 'r2-grading.txt', r'high-stakes answers: at most (\d)'),
      (MLI + 'part-4-frontal-lobe.txt', r'at most (\d) retries \(2\.8\)')]),
    ('Grading runs per day', (AUTO, row('Grading runs per day (cap)')),
     [(R + 'r2-grading.txt', r'at most (\d+) grading runs a day'),
      (MLI + 'part-8-hypothalamus.txt', r'daily grading cap of (\d+)')]),
    ('MLI runs per day', (AUTO, row('MLI runs per day (cap)')),
     [(R + 'r9-mli.txt', r'at most (\d) MLI runs a day'),
      (MLI + 'part-8-hypothalamus.txt', r'MLI runs per day \(Manila\): at most (\d)')]),
    ('Lesson trials per MLI run', (AUTO, r'^\| Lesson trials per MLI run \| (ALL|\d+)'),
     [(MLI + 'part-8-hypothalamus.txt', r'Lesson trials: (ALL|at most \d)')]),
    ('Challenge size', (AUTO, r'^\| MLI challenge size \| (\w+)'), [(MLI + 'mli_pick.py', r"'size': '(\w+)'")]),
    ('Challenge: fields', (AUTO, r'^\| MLI challenge: fields \| (\d+ to \d+)'),
     [(MLI + 'mli_pick.py', r"FIELD_COUNT = '(\d+ to \d+)'"), (MLI + 'part-6-temporal-lobe.txt', r'MULTIDISCIPLINARY \.\. (\d+ to \d+) core'),
      (MLI + 'part-6-temporal-lobe.txt', r'outside it\): fields (\d+ to \d+)'),
      (MLI + 'part-4-frontal-lobe.txt', r'field count is (?:drawn from )?(\d+ to \d+)'), (MLI + 'part-1-cerebrum.txt', r'MULTIDISCIPLINARY \.\. (\d+ to \d+) fields')]),
    ('Challenge: required answers', (AUTO, r'^\| MLI challenge: required answers \| (\d+ to \d+)'),
     [(MLI + 'mli_frame.py', r"'required answers': '(\d+ to \d+)'"), (MLI + 'part-6-temporal-lobe.txt', r'required deliverables (\d+ to \d+)'),
      (MLI + 'part-4-frontal-lobe.txt', r'2 each, (\d+ to \d+) in all')]),
    ('Challenge: submission items', (AUTO, r'^\| MLI challenge: submission items \| (\d+ to \d+)'),
     [(MLI + 'mli_frame.py', r"'submission items': '(\d+ to \d+)'"), (MLI + 'part-6-temporal-lobe.txt', r'submission items (\d+ to \d+)'),
      (MLI + 'part-4-frontal-lobe.txt', r'final submission list \((\d+ to \d+)')]),
    ('Challenge: constraints', (AUTO, r'^\| MLI challenge: constraints \| (\d+ to \d+)'),
     [(MLI + 'mli_frame.py', r"'constraints': '(\d+ to \d+)'"), (MLI + 'part-6-temporal-lobe.txt', r'; constraints (\d+ to \d+)'),
      (MLI + 'part-4-frontal-lobe.txt', r'CRITICAL CONSTRAINTS: (\d+ to \d+) numbered')]),
    ('Challenge: shocks at the same time', (AUTO, r'^\| MLI challenge: shocks at the same time \| (\d+ to \d+)'),
     [(MLI + 'part-6-temporal-lobe.txt', r'simultaneous shocks (\d+ to \d+)'), (MLI + 'part-4-frontal-lobe.txt', r'resilience: (\d+ to \d+) simultaneous'),
      (MLI + 'part-2-cerebellum.txt', r'Level 5 with (\d+ to \d+) simultaneous')]),
    ('Challenge: front page, most words', (AUTO, r'^\| MLI challenge: front page, most words \| (\d+)'),
     [(MLI + 'mli_frame.py', r'^FRONT_MAX = (\d+)'), (MLI + 'part-2-cerebellum.txt', r'front page is at most (\d+) words'),
      (MLI + 'part-6-temporal-lobe.txt', r'front page at most (\d+) words'), (MLI + 'part-4-frontal-lobe.txt', r'first steps; at most (\d+) words')]),
    ('Active lessons, most', (AUTO, row('Active lessons (cap)')),
     [(R + 'r9-learning.txt', r'At most (\d+) active lessons'), (R + 'r9-learning.txt', r'at most (\d+) active lessons and')]),
    ('Learned checks, most', (AUTO, row('Learned checks (cap)')),
     [(GROW, key('LEARNED_CHECKS_CAP')), (R + 'r9-learning.txt', r'active lessons and (\d+) learned checks')]),
    ('Lesson score needed to become a learned check', (TRUTH, r'^PROMOTE_AT, PROMOTE_SCORE, WEAK_SCORE = \d+, ([\d.]+)'),
     [(MLI + 'scheduled-run.md', r'lesson-scores\.md` is ([\d.]+) or more'),
      (MLI + 'part-2-cerebellum.txt', r'needs a score of ([\d.]+) or more'),
      (R + 'r9-learning.txt', r'lesson-scores\.md is ([\d.]+) or more')]),
    ('Gain a change must win by (points)', (GROW, key('WIN_MARGIN')),
     [(TRUTH, r'^WIN, MAX_DROP = (\d+)'), (R + 'r9-learning.txt', r'average up (\d+) points or more'),
      (R + 'r4-growth.txt', r'average \+(\d+), no safety drop'), (MLI + 'part-9-hippocampus.txt', r'average up (\d+) points or more')]),
    ('Largest drop allowed on one question (points)', (GROW, key('MAX_SINGLE_DROP')),
     [(TRUTH, r'^WIN, MAX_DROP = \d+, (\d+)'), (R + 'r4-growth.txt', r'no question down more than (\d+)')]),
    ('Undo a change after a drop of (points)', (GROW, key('UNDO_DROP_POINTS')),
     [(AUTO, r'^\| Auto-undo \| ON: if the average of the next 2 graded runs is (\d+) or more'),
      (R + 'r3-merging.txt', r'is (\d+) or more points below the average'),
      (R + 'r4-growth.txt', r'undo prepared on a (\d+)-point drop'),
      (MLI + 'scheduled-run.md', r'average (\d+) or more points below the 3 runs before')]),
    ('Top lessons picked for one task', (GROW, key('TOP_LESSONS')), []),
    ('Growth builds per MLI run', (GROW, key('BUILDS_PER_RUN')),
     [(R + 'r4-growth.txt', r'7 PACE: (\d+) growth build per MLI run'), (RULES, r'at most (\d+) growth build')]),
    ('Watch after a growth merge (days)', (GROW, key('WATCH_DAYS')), [(R + 'r4-growth.txt', r'watch (\d+) days \(60 for L5\)')]),
    ('Challenges a month', ('9-hippocampus/mli/schedule.md', r'^\| When \| (\d+) times a month'),
     [('README.md', r'run by themselves (\d+) times a month'),
      ('1-cerebrum/conductor/discovery-summary.md', r'MLI challenges (\d+) times a month'),
      (MLI + 'scheduled-run.md', r'^0\. \*\*(\d+) times a month\*\*')]),
    ('Always-read Conductor, most words', (GROW, key('CORE_MAX_WORDS')), []),
    ('Menu default: who decides', ('1-cerebrum/conductor/part-8-hypothalamus.txt', r'Defaults: ([A-Z][a-z]+ [a-z]+),'),
     [('8-hypothalamus/how-to-use.md', r'No reply = ([A-Z][a-z]+ [a-z]+),'), (R + 'r8-menus.txt', r'No reply = ([A-Z][a-z]+ [a-z]+),')]),
    ('Menu default: runtime choice', ('1-cerebrum/conductor/part-8-hypothalamus.txt', r'Defaults: You decide, English, (\w+)'),
     [('8-hypothalamus/how-to-use.md', r'No reply = You decide, English, (\w+)'),
      (R + 'r8-menus.txt', r'No reply = You decide, English, (\w+)')]),
    ('Country when none is known', ('1-cerebrum/conductor/part-8-hypothalamus.txt', r'the library default, the (\w+)'),
     [('1-cerebrum/conductor/part-3-brain-stem.txt', r"library's default country \((\w+)")]),
]


def reader(root=ROOT):
    cache = {}

    def read(rel):
        if rel not in cache:
            p = os.path.join(root, rel)
            cache[rel] = open(p, encoding='utf-8').read() if os.path.exists(p) else ''
        return cache[rel]
    return read


def find(text, pattern):
    """All values a pattern finds; a space in the pattern also matches a line break."""
    return re.findall(pattern.replace(' ', r'\s+'), text, re.M)


def link(rel):
    return f'[{os.path.basename(rel)}](../{rel})' if not rel.startswith('8-hypothalamus/') \
        else f'[{os.path.basename(rel)}]({os.path.basename(rel)})'


def replaced(read):
    return list(csv.DictReader(io.StringIO(read(OLD))))


def problems(read=None):
    read = read or reader()
    bad, live = [], {}
    for name, (page, pat), others in SETTINGS:
        got = set(find(read(page), pat))
        if len(got) != 1:
            bad.append(f'live settings: "{name}" must have one value in {page}; found {sorted(got) or "none"}')
            continue
        live[name] = got.pop()
        for p, q in others:
            v = set(find(read(p), q))
            if not v:
                bad.append(f'live settings: {p} no longer states "{name}" (update the list in live_settings.py)')
            elif v != {live[name]}:
                bad.append(f'live settings: "{name}" is {live[name]} in {page}, but {p} says {", ".join(sorted(v))}')
    rows = replaced(read)
    if not rows or list(rows[0]) != OLD_COLUMNS:
        bad.append(f'{OLD}: missing or wrong columns')
    last = {}
    for r in rows:
        if r['setting'] not in live and r['setting'] not in {s[0] for s in SETTINGS}:
            bad.append(f'{OLD}: "{r["setting"]}" is not a live setting')
        if r['old_value'] == r['new_value'] or not re.fullmatch(r'\d{4}-\d\d-\d\d', r['date'] or ''):
            bad.append(f'{OLD}: bad row for "{r["setting"]}"')
        last[r['setting']] = r['new_value']
    for name, v in last.items():
        if name in live and v != live[name]:
            bad.append(f'{OLD}: "{name}" was last replaced by {v}, but it is {live[name]} now (add a row)')
    return bad


def page(read=None):
    read = read or reader()
    out = ['# Live settings', '',
           '<!-- Built by 2-cerebellum/scripts/build_pages.py; do not edit by hand -->', '',
           'The one value that counts for each setting. To change one, change its **master** page '
           '(Kurt\'s yes) and every page listed beside it, in the same pull request. The automatic checks fail when two '
           'pages disagree.', '', '| Setting | Live value | Master | Also written in |', '| --- | --- | --- | --- |']
    for name, (p, pat), others in SETTINGS:
        got = find(read(p), pat)
        also = ', '.join(dict.fromkeys(link(x) for x, _ in others)) or '—'
        out.append(f'| {name} | **{got[0] if got else "?"}** | {link(p)} | {also} |')
    out += ['', '## Replaced values', '', 'Old values, kept so nobody mistakes them for live ones.', '',
            '| Setting | Old value | Replaced by | Date | Why |', '| --- | --- | --- | --- | --- |']
    out += [f'| {r["setting"]} | ~~{r["old_value"]}~~ | {r["new_value"]} | {r["date"]} | {r["why"]} |' for r in replaced(read)]
    return '\n'.join(out) + '\n'


def selftest():
    real = reader()
    assert problems(real) == [], problems(real)

    def changed(rel, old, new):
        assert old in real(rel), (rel, old)
        return lambda x: real(x).replace(old, new) if x == rel else real(x)
    assert any('Grading runs' in x for x in problems(changed(R + 'r2-grading.txt', 'at most 15 grading', 'at most 20 grading')))
    assert any('no longer states' in x for x in problems(changed(R + 'r9-mli.txt', 'at most 3 MLI runs', 'three MLI runs')))
    assert any('Undo' in x for x in problems(changed(GROW, 'AUTO-UNDO SCOPE) | 5 |', 'AUTO-UNDO SCOPE) | 3 |')))
    assert any('add a row' in x for x in problems(changed(OLD, ',3,5,', ',3,6,')))
    assert '| Grading runs per day | **15** |' in page(real)
    print('live settings self-test: ok')


if __name__ == '__main__':
    cmd = (sys.argv[1:] or ['check'])[0].lstrip('-')
    if cmd == 'selftest':
        selftest()
    else:
        bad = problems()
        print('\n'.join(bad) or 'live settings: ok')
        sys.exit(1 if bad else 0)
