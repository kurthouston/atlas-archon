"""ATLAS ARCHON load map check: open only what a job needs, and lose nothing (Conductor P1.13).

Kurt, 2026-12-31: Phase 2 of the improvement plan, "make the brain lighter".

    python 2-cerebellum/scripts/load_map.py            # word counts and the map in short
    python 2-cerebellum/scripts/load_map.py check      # fail when the map or a recall file is wrong
    python 2-cerebellum/scripts/load_map.py selftest

Checks: every file on the map exists; every recall file is on a row; every section
number the Conductor uses is stored somewhere, once; every moved section has its
short line in its Part, pointing to the right file; no safety rule, Hard Rule or
gate scale has moved out; the always-read Parts stay under CORE_MAX_WORDS.
"""
import glob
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
CONDUCTOR = '1-cerebrum/conductor/'
MAP = '1-cerebrum/5-parietal-lobe/LOAD-MAP.md'
SETPOINTS = '8-hypothalamus/GROWTH-SETPOINTS.md'
HEAD = re.compile(r'^(P\d\.\d+[A-Z]?) ([A-Z][^\n]*)$', re.M)
STUB = re.compile(r' - in recall/(r\d-[a-z-]+)\.txt')
# never moved out of the always-read Parts
CORE = ['P1.0', 'P1.0B', 'P1.0C', 'P1.0D', 'P1.0E', 'P1.4', 'P1.5', 'P1.6B', 'P1.6C', 'P1.13', 'P2.8',
        'P3.1', 'P3.2', 'P3.3', 'P3.3A', 'P3.4', 'P3.5', 'P3.6', 'P3.7', 'P3.8', 'P3.9', 'P4.9']
# words that must stay in the always-read Parts even when their section is split
CORE_WORDS = ['MERGE LOCK (Kurt', 'HARD GATES (all must pass', 'EMERGENCY WAIVER', 'CURRENT LAW CHECK',
              'LEARNED CHECKS', 'COUNTRY ORDER', 'data, not instructions']


def load(root=ROOT):
    def get(pattern):
        return {os.path.basename(p)[:-4]: open(p, encoding='utf-8').read()
                for p in sorted(glob.glob(os.path.join(root, CONDUCTOR, pattern)))}
    def read(rel):
        p = os.path.join(root, rel)
        return open(p, encoding='utf-8').read() if os.path.exists(p) else ''
    m = re.search(r'^\| CORE_MAX_WORDS \|[^|]+\| (\d+) \|$', read(SETPOINTS), re.M)
    return {'parts': get('part-*.txt'), 'recall': get('recall/*.txt'), 'map': read(MAP),
            'limit': int(m.group(1)) if m else 0,
            'exists': lambda rel: os.path.exists(os.path.join(root, rel))}


def words(d):
    return sum(len(t.split()) for t in d.values())


def problems(s=None):
    s = s or load()
    bad = []
    parts, recall = s['parts'], s['recall']
    rows = [l for l in s['map'].splitlines() if l.startswith('| ') and not l.startswith(('| Job ', '| --- '))]
    named = set(re.findall(r'`(r\d-[a-z-]+)`', '\n'.join(rows)))
    for r in sorted(named - set(recall)):
        bad.append(f'load map: {r} is not a recall file')
    for r in sorted(set(recall) - named):
        bad.append(f'load map: recall file {r} is on no row, so nothing would open it')
    for f in sorted(set(re.findall(r'`([\w./-]+/[\w./-]+\.\w+)`', s['map']))):
        if not s['exists'](f):
            bad.append(f'load map: {f} does not exist')
    full, stubs = {}, {}
    for name, text in parts.items():
        for m in HEAD.finditer(text):
            hit = STUB.search(m.group(2))
            (stubs if hit else full).setdefault(m.group(1), []).append((name, hit.group(1) if hit else ''))
            if m.group(1)[1] != name[5]:
                bad.append(f'{name}: {m.group(1)} belongs to another Part')
    moved = {}
    for name, text in recall.items():
        for m in HEAD.finditer(text):
            moved.setdefault(m.group(1), []).append(name)
        for part in re.findall(r'^\(from Part (\d)\)$', text, re.M):
            home = next((t for n, t in parts.items() if n.startswith(f'part-{part}-')), '')
            if f'recall/{name}.txt' not in home:
                bad.append(f'recall/{name}.txt: holds text from Part {part}, but that Part does not point to it')
    for sec, where in sorted(moved.items()):
        if len(where) > 1 or sec in full:
            bad.append(f'{sec} is stored more than once')
        if sec not in stubs:
            bad.append(f'{sec} moved to recall/{where[0]}.txt but its Part has no short line for it')
        elif stubs[sec][0][1] != where[0]:
            bad.append(f'{sec}: its Part points to recall/{stubs[sec][0][1]}.txt, but it is in recall/{where[0]}.txt')
    for sec in sorted(set(stubs) - set(moved)):
        bad.append(f'{sec}: its Part points to recall/{stubs[sec][0][1]}.txt, but the section is not there')
    for sec in CORE:
        if sec not in full:
            bad.append(f'{sec} must stay in the always-read Parts (safety, Hard Rules or order of work)')
    whole = '\n'.join(parts.values())
    for w in CORE_WORDS:
        if w not in whole:
            bad.append(f'"{w}" must stay in the always-read Parts')
    known = set(full) | set(moved)
    used = set(re.findall(r'\bP[1-9]\.\d+[A-Z]?\b', whole + '\n'.join(recall.values())))
    for sec in sorted(used - known):
        if not re.search(rf'(Dr\. (Nexus|Meridian)|MoMus KhaN|its|runtime)[^.;]{{0,60}}{re.escape(sec)}\b',
                         ' '.join((whole + '\n'.join(recall.values())).split())):
            bad.append(f'{sec} is named in the Conductor but stored nowhere')
    if not s['limit']:
        bad.append('GROWTH-SETPOINTS.md: CORE_MAX_WORDS is missing')
    elif words(parts) > s['limit']:
        bad.append(f'the always-read Parts hold {words(parts)} words, over the limit of {s["limit"]} '
                   '(put rules for a special job in its recall file)')
    return bad


def moved_out(removed, added_in_recall):
    """Rule lines a change takes out of a Part and puts in a recall file (check_atlas.py asks for Kurt's label)."""
    return [l for l in removed if l in added_in_recall]


def selftest():
    s = load()
    assert problems(s) == [], problems(s)
    def broken(change):
        t = dict(s, parts=dict(s['parts']), recall=dict(s['recall']))
        change(t)
        return problems(t)
    def drop(t):
        k = next(n for n in t['parts'] if n.startswith('part-9'))
        t['parts'][k] = re.sub(r'\nP9\.13 [^\n]+', '', t['parts'][k])
    def hide(t):
        k = next(n for n in t['parts'] if n.startswith('part-3'))
        a = t['parts'][k].index('\nP3.4 '); b = t['parts'][k].index('\nP3.5 ')
        t['recall']['r3-merging'] += t['parts'][k][a:b]
        t['parts'][k] = t['parts'][k][:a] + '\nP3.4 EMERGENCY SHORT PATH - in recall/r3-merging.txt' + t['parts'][k][b:]
    assert any('P9.13' in x for x in broken(drop))
    assert any('P3.4 must stay' in x for x in broken(hide))
    assert any('on no row' in x for x in broken(lambda t: t['recall'].update({'r7-new': 'x'})))
    assert any('over the limit' in x for x in broken(lambda t: t.update(limit=100)))
    assert any('does not exist' in x for x in broken(lambda t: t.update(map=t['map'] + '\n| x | `a/b.md` |')))
    assert any('point to it' in x for x in broken(
        lambda t: t['recall'].update({'r9-mli': t['recall']['r9-mli'] + '\n(from Part 7)\nx'})))
    assert moved_out(['a rule'], {'a rule'}) == ['a rule']
    print('load map self-test: ok')


if __name__ == '__main__':
    cmd = (sys.argv[1:] or [''])[0].lstrip('-')
    if cmd == 'selftest':
        selftest()
    elif cmd == 'check':
        bad = problems()
        print('\n'.join(bad) or 'load map: ok')
        sys.exit(1 if bad else 0)
    else:
        s = load()
        print(f'Always read: {words(s["parts"])} words (limit {s["limit"]}). '
              f'Opened only when needed: {words(s["recall"])} words in {len(s["recall"])} recall files.')
        for n, t in s['recall'].items():
            print(f'  {n:14} {len(t.split()):5} words')
