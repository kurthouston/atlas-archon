"""ATLAS ARCHON brain check: is the whole system still built like a brain?

Kurt, 2026-12-31 22:45: "SCAN AND ANALYZE GITHUB ATLAS ARCHON AND MAKE SURE IT IS ARCHITECED AND
ENGINEERED IN THE BRAIN CONCEPT." The scan of that night is now a check on every change.

    python 2-cerebellum/scripts/brain_check.py            # check, and say what does not fit
    python 2-cerebellum/scripts/brain_check.py selftest

1 PARTS      the Conductor and every runtime have the nine parts, and each part says Kurt's own words for
             its job (Conductor P1.2), so a part cannot quietly get another job
2 SUB-PARTS  all 13 sub-parts sit in the part they belong to (P1.2A), in the Conductor and in every runtime
3 FLOW       the order of work (P1.5) passes all nine parts, starts and ends its safety in the brain stem,
             and only the frontal lobe decides
4 PLACES     every folder is on the library map; every file lives in a brain part; memory of tests and
             challenges lives only in the hippocampus
5 OWNERS     every script belongs to one brain part (BRAIN-ARCHITECTURE.md)
6 NERVES     no rule points to a section that does not exist
7 CONCEPT    each of the 13 locked points has a guard that really exists in the scripts
8 FIELDS     the 11 main fields of study, 00 to 10, each have one main runtime with sources of its own

It reads only. It never changes a rule, and CONCEPT.md is never touched from here.
"""
import glob
import os
import re
import subprocess
import sys

ROOT = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
CON = '1-cerebrum/conductor/'
PAGE = CON + 'BRAIN-ARCHITECTURE.md'
NAMES = ['cerebrum', 'cerebellum', 'brain-stem', 'frontal-lobe', 'parietal-lobe', 'temporal-lobe', 'occipital-lobe',
         'hypothalamus', 'hippocampus']
JOBS = {
    1: ('it does conscious thought and holds the lobes', 'it hosts and coordinates the other runtimes'),
    2: ('it compares the goal with the result and corrects', 'a quality checker that adjusts but never decides'),
    3: ('it keeps life functions running nonstop', 'the always-on safety core'),
    4: ('it plans, decides and stops impulses', 'the decision-maker'),
    5: ('it merges the senses into one picture', 'reads all the input and misses nothing'),
    6: ('it turns sound into meaning', 'checks "did i really understand?"'),
    7: ('it builds simple shapes up into whole objects', 'reads images and patterns without imagining things'),
    8: ('it holds the body at set targets', 'keeps tone, length and effort in range'),
    9: ('it turns short-term memory into long-term memory', 'decides what to remember and file')}
SUBS = {'1a': 'cerebral cortex', '1b': 'corpus callosum', '3a': 'reticular formation', '3b': 'midbrain dopamine centre',
        '3c': 'locus coeruleus', '4a': 'prefrontal cortex', '4b': 'basal ganglia', '4c': 'anterior cingulate',
        '5a': 'thalamus', '6a': 'amygdala', '8a': 'insula', '9a': 'sleep replay', '9b': 'pruning review'}
FLOW = ['BRAIN STEM', 'PARIETAL', 'TEMPORAL', 'HIPPOCAMPUS', 'HYPOTHALAMUS', 'FRONTAL', 'CEREBELLUM', 'FRONTAL',
        'SMALL BRAINS', 'CEREBELLUM', 'HYPOTHALAMUS', 'CEREBRUM', 'BRAIN STEM', 'HIPPOCAMPUS']
HOMES = ('1-cerebrum/', '2-cerebellum/', '3-brain-stem/', '8-hypothalamus/', '9-hippocampus/')
OUTSIDE = ('README.md', '.gitignore', '.github/')
NOT_MAPPED = re.compile(r'^1-cerebrum/runtimes/field/|^9-hippocampus/(?:cases/[^/]+|mli/cases)/.|^9-hippocampus/archive/')
OTHERS = r'MoMus|Dr\. Nexus|Dr\. Meridian|Ad Astra|DM20|CBPR|ATLAS WORKS'
GUARDS = ('2-cerebellum/scripts/check_atlas.py', '2-cerebellum/scripts/brain_check.py')


def flat(t):
    return ' '.join(re.sub(r'[#*]', ' ', t).replace('\u201c', '"').replace('\u201d', '"').lower().split())


class Repo:
    def __init__(self, root=ROOT, change=None):
        self.root, self.change = root, change or {}
        out = subprocess.run(['git', '-C', root, 'ls-files', '-co', '--exclude-standard'], capture_output=True, text=True).stdout
        self.files = sorted(({p for p in out.split('\n') if p and os.path.exists(os.path.join(root, p))} | set(self.change))
                            - {p for p, t in self.change.items() if t is None})
        self.cache = {}

    def read(self, p):
        if p in self.change:
            return self.change[p] or ''
        if p not in self.cache:
            q = os.path.join(self.root, p)
            self.cache[p] = open(q, encoding='utf-8', errors='replace').read() if os.path.exists(q) else ''
        return self.cache[p]

    def brains(self):
        return sorted({os.path.dirname(p) for p in self.files if re.search(r'^1-cerebrum/(conductor|runtimes/.+)/part-\d-[a-z-]+\.txt$', p)})


def parts(r):
    bad = []
    for d in r.brains():
        name = os.path.basename(d)
        for i, part in enumerate(NAMES, 1):
            t = flat(r.read(f'{d}/part-{i}-{part}.txt'))
            if not t:
                bad.append(f'{name}: no part {i} ({part})')
                continue
            for who, job in zip(('BRAIN', 'RUNTIME'), JOBS[i]):
                if job not in t:
                    bad.append(f'{name}, part {i} ({part}): the {who} job "{job}" is not there')
            for k, s in SUBS.items():
                if k[0] == str(i) and s not in t:
                    bad.append(f'{name}, part {i} ({part}): sub-part {k} {s} is missing')
    return bad


def flow(r):
    bad, t = [], r.read(CON + 'part-1-cerebrum.txt')
    m = re.search(r'^P1\.5 ORDER OF WORK.*?NORMAL PATH\n(.*?)^ADAPTIVE PATHS', t, re.S | re.M)
    steps = re.findall(r'^ ?\d+ ([A-Z][A-Z ]+):', m.group(1), re.M) if m else []
    if steps != FLOW:
        bad.append(f'order of work (P1.5) is not the brain path: {" > ".join(steps) or "not found"}')
    if 'the only part that decides' not in flat(r.read(CON + 'part-4-frontal-lobe.txt')):
        bad.append('frontal lobe (P4.1): "The ONLY part that decides" is gone')
    return bad


def places(r):
    bad, map_ = [], r.read(CON + 'library-map.md')
    for p in r.files:
        if not p.startswith(HOMES + OUTSIDE):
            bad.append(f'{p}: outside the brain (every file lives in a brain part)')
        if os.path.basename(p) == 'case.md' and not p.startswith(('9-hippocampus/cases/', '9-hippocampus/mli/cases/')):
            bad.append(f'{p}: a case file lives in the hippocampus (9-hippocampus/mli/cases/ or 9-hippocampus/cases/)')
    folders = {'/'.join(p.split('/')[:k]) for p in r.files if p.startswith(HOMES) for k in range(1, p.count('/') + 1)}
    for f in sorted(folders):
        if not NOT_MAPPED.search(f + '/') and not re.search(r'(?<![\w-])' + re.escape(os.path.basename(f)) + r'(?![\w-])', map_):
            bad.append(f'{f}/: not on the library map ({CON}library-map.md)')
    return bad


def table(text, head):
    m = re.search(r'^## ' + re.escape(head) + r'\n(.*?)(?=^## |\Z)', text, re.S | re.M)
    rows = [[c.strip() for c in l.strip().strip('|').split('|')] for l in (m.group(1) if m else '').split('\n') if l.startswith('|')]
    return rows[2:]


def owners(r):
    bad, page = [], r.read(PAGE)
    rows = table(page, 'Which part owns each script')
    named = {}
    for c in rows:
        s = c[0].strip('`')
        if s in named:
            bad.append(f'{s}: has two owners; one part leads (basal ganglia rule)')
        named[s] = c[1]
        k = re.match(r'(\d)([abc]?) ', c[1])
        if not k or not 1 <= int(k.group(1)) <= 9 or (k.group(2) and k.group(1) + k.group(2) not in SUBS):
            bad.append(f'{s}: "{c[1]}" is not a brain part')
    real = {os.path.basename(p) for p in r.files if p.endswith('.py') and '/cases/' not in p}
    bad += [f'{s}: no brain part owns it (add it to {PAGE})' for s in sorted(real - set(named))]
    bad += [f'{s}: on the owner table, but it does not exist' for s in sorted(set(named) - real)]
    return bad


def nerves(r):
    bad = []
    con = [p for p in r.files if re.match(re.escape(CON) + r'(part-\d|recall/)[^/]*\.txt$|' + re.escape(CON) + r'recall/.*\.txt$', p)]
    live = {m for p in con for m in re.findall(r'^(P\d+\.\d+[A-Z]?)\b', r.read(p), re.M)}
    look = con + [p for p in r.files if re.match(r'1-cerebrum/[4-7]-[^/]+/[^/]+\.md$|[238]-[^/]+/[^/]+\.md$|1-cerebrum/runtimes/system/', p)]
    for p in look:
        t = r.read(p)
        for m in re.finditer(r'\bP\d+\.\d+[A-Z]?\b', t):
            k = m.group(0)
            line = t[max(0, m.start() - 160):m.end() + 20]
            if k not in live and k.rstrip('ABCDE') not in live and not re.search(OTHERS, line):
                bad.append(f'{p}: points to {k}, which does not exist')
    for d in r.brains():
        if d == CON.rstrip('/'):
            continue
        texts = [r.read(f'{d}/part-{i}-{n}.txt') for i, n in enumerate(NAMES, 1)]
        have = {m for t in texts for m in re.findall(r'^\s{0,2}(\d+\.\d+[A-Z]?)\s+[A-Z(]', t, re.M)}
        if have:
            for k in sorted({m for t in texts for m in re.findall(r'(?<!Conductor )Part \d,? \(?(\d+\.\d+[A-Z]?)', t)} - have):
                bad.append(f'{os.path.basename(d)}: points to its section {k}, which does not exist')
    return sorted(set(bad))


def concept(r):
    bad = []
    points = re.findall(r'^(\d+)\. \*\*(.+?)\*\*', r.read(CON + 'CONCEPT.md'), re.M)
    rows = {c[0]: c for c in table(r.read(PAGE), 'What guards each concept point')}
    code = '\n'.join(r.read(p) for p in GUARDS)
    for n, title in points:
        c = rows.get(n)
        if not c or c[1] != title.rstrip('.'):
            bad.append(f'concept point {n} ({title}) has no guard row in {PAGE}')
            continue
        names = re.findall(r'`(\w+)`', c[2])
        if not names:
            bad.append(f'concept point {n}: names no guard')
        bad += [f'concept point {n}: guard {g} does not exist' for g in names if not re.search(rf'^def {g}\(', code, re.M)]
    for k in ('cbpr', 'atlas-works'):
        if not any(p.startswith('3-brain-stem/kernels/') and k in p.lower() for p in r.files):
            bad.append(f'kernel {k} is not in the brain stem (concept point 4)')
    return bad


def fields(r):
    bad, seen = [], {}
    for d in r.brains():
        if re.match(r'1-cerebrum/runtimes/field/[^/]+$', d):
            m = re.search(r'^\| ISCED Fields \| (\d\d)\b', r.read(d + '/README.md'), re.M)
            seen.setdefault(m.group(1) if m else '??', []).append(os.path.basename(d))
        if d != CON.rstrip('/') and 'source' not in r.read(f'{d}/part-5-parietal-lobe.txt').lower():
            bad.append(f'{os.path.basename(d)}: its parietal lobe names no sources (concept point 12)')
    want = {f'{i:02d}' for i in range(11)}
    bad += [f'main field {k}: no main runtime' for k in sorted(want - set(seen))]
    bad += [f'main field {k}: {", ".join(v)}' for k, v in sorted(seen.items()) if k not in want or len(v) > 1]
    return bad


LOOKS = (('Nine parts and 13 sub-parts, in Kurt\'s own words', parts), ('One path of thought; only the frontal lobe decides', flow),
         ('Every file lives in its brain part', places), ('Every script has one owner', owners),
         ('Every nerve ends somewhere', nerves), ('Every concept point has a guard', concept),
         ('Eleven main fields of study, with sources', fields))


def problems(r=None):
    r = r or Repo()
    return [f'brain check: {x}' for _, f in LOOKS for x in f(r)]


def health(r=None):
    """One line for HEALTH.md"""
    r = r or Repo()
    n = sum(1 for _, f in LOOKS if not f(r))
    return f'{"GREEN" if n == len(LOOKS) else "RED"} ({n} of {len(LOOKS)} looks pass; {len(r.brains())} brains, {len(SUBS)} sub-parts each)'


def selftest():
    n = 0
    base = Repo()
    assert problems(base) == [], problems(base)[:5]; n += 1
    get = base.read
    stem, one, four = CON + 'part-3-brain-stem.txt', CON + 'part-1-cerebrum.txt', CON + 'part-4-frontal-lobe.txt'
    phy = '1-cerebrum/runtimes/field/physis/'
    breaks = [   # one change each, and the words that must be in the complaint
        ({stem: get(stem).replace('always-on safety core', 'part-time safety core')}, 'RUNTIME job'),
        ({phy + 'part-8-hypothalamus.txt': None}, 'physis: no part 8'),
        ({phy + 'part-5-parietal-lobe.txt': re.sub('thalamus', 'gate', get(phy + 'part-5-parietal-lobe.txt'), flags=re.I)}, 'sub-part 5a'),
        ({one: get(one).replace('13 BRAIN STEM: final safety net', '13 CEREBRUM: final safety net')}, 'not the brain path'),
        ({four: get(four).replace('The ONLY part that decides', 'A part that decides')}, 'ONLY part that decides'),
        ({'notes.md': 'x'}, 'outside the brain'),
        ({'2-cerebellum/attic/x.md': 'x'}, 'not on the library map'),
        ({'2-cerebellum/tests/case.md': 'x'}, 'lives in the hippocampus'),
        ({'2-cerebellum/scripts/lost.py': 'x'}, 'no brain part owns it'),
        ({PAGE: get(PAGE).replace('| `truth.py` | 3b ', '| `truth.py` | 5z ')}, 'is not a brain part'),
        ({four: get(four) + '\nsee P4.99\n'}, 'points to P4.99'),
        ({phy + 'part-2-cerebellum.txt': get(phy + 'part-2-cerebellum.txt') + '\nas in Part 4, 4.77\n'}, 'its section 4.77'),
        ({PAGE: get(PAGE).replace('`concept_lock`', '`concept_luck`')}, 'guard concept_luck does not exist'),
        ({p: None for p in base.files if p.startswith(phy)}, 'main field 05: no main runtime'),
    ]
    for change, want in breaks:
        got = problems(Repo(change=change))
        assert any(want in x for x in got), (want, got[:5]); n += 1
    print(f'Brain check self-test passed ({n} cases: 1 whole brain, {len(breaks)} breaks caught).')


def main():
    if sys.argv[1:] in (['selftest'], ['--selftest']):
        return selftest()
    r, red = Repo(), 0
    for title, f in LOOKS:
        got = f(r)
        red += bool(got)
        print(('RED   ' if got else 'GREEN ') + title)
        for x in got:
            print('   - ' + x)
    sys.exit(1 if red else 0)


if __name__ == '__main__':
    main()
