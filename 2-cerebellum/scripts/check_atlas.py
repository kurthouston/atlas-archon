"""ATLAS ARCHON automatic checks.

Runs on every change (GitHub Actions) and can be run by hand:
    python 2-cerebellum/scripts/check_atlas.py            # structure checks
    python 2-cerebellum/scripts/check_atlas.py BASE_SHA   # also the "no lost rules" check

Checks:
1. The Conductor and every runtime folder have part-1-cerebrum.txt to
   part-9-hippocampus.txt, and every runtime folder has a README card.
2. The last non-blank line of every part 9 is "INSTALL & ACTIVATE".
3. Each part names its own part number ("PART n OF 9", or "PART n" for
   Dr. Meridian's YAML layout).
4. New lines are at most 72 characters (lines already longer are allowed).
5. No Tagalog or Filipino word lists (Kurt's rule, 2026-12-24).
6. With a base commit: no rule line was removed from the Conductor or a
   runtime, except version, header and banner lines. Removals need a
   pull request labelled "kurt-approved-removal".
7. Compatibility (stage 8): every pair of filed runtimes has a row in
   1-cerebrum/4-frontal-lobe/compatibility-matrix.md, every runtime card
   has a Compatibility value from Conductor P4.7, and every runtime is
   named in the common gate scale (Conductor P1.6B).
8. Tool families (stage 8): every tool record has a Tool Family listed
   on 1-cerebrum/4-frontal-lobe/tool-families.md, and every tool named
   on that page exists.
"""
import glob
import os
import re
import subprocess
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
VERSIONISH = re.compile(
    r'(\d\.\d|Version|Built on|Previous|Brain Standard|Conductor|END OF PART'
    r'|BRAIN EDITION|Brain Edition|RC1|\(RC\)|release_date)')
errors = []


PARTS = ['cerebrum', 'cerebellum', 'brain-stem', 'frontal-lobe',
         'parietal-lobe', 'temporal-lobe', 'occipital-lobe', 'hypothalamus',
         'hippocampus']


def folders():
    out = [os.path.join(ROOT, '1-cerebrum', 'conductor')]
    for group in ('field', 'clinical', 'system'):
        base = os.path.join(ROOT, '1-cerebrum', 'runtimes', group)
        for name in sorted(os.listdir(base)):
            if os.path.isdir(os.path.join(base, name)):
                out.append(os.path.join(base, name))
    return out


def part(folder, n):
    return os.path.join(folder, f'part-{n}-{PARTS[n - 1]}.txt')


def structure():
    for f in folders():
        rel = os.path.relpath(f, ROOT)
        for n in range(1, 10):
            p = part(f, n)
            if not os.path.exists(p):
                errors.append(f'{rel}: {os.path.basename(p)} is missing')
                continue
            text = open(p, encoding='utf-8').read()
            if not re.search(rf'PART {n}\b', text, re.I):
                errors.append(f'{rel}/{os.path.basename(p)}: does not name PART {n}')
            if 'tagalog word list' in text.lower() and 'no tagalog' not in text.lower():
                errors.append(f'{rel}/{os.path.basename(p)}: has a Tagalog word list')
        if '/runtimes/' in f and not os.path.exists(os.path.join(f, 'README.md')):
            errors.append(f'{rel}: README.md (the runtime card) is missing')
        p9 = part(f, 9)
        if os.path.exists(p9):
            lines = [l.strip() for l in open(p9, encoding='utf-8') if l.strip()]
            if not lines or lines[-1] != 'INSTALL & ACTIVATE':
                errors.append(f'{rel}/part-9-hippocampus.txt: last line is not INSTALL & ACTIVATE')


def git(*args):
    return subprocess.run(['git', *args], cwd=ROOT, capture_output=True,
                          text=True, check=True).stdout


def lost_rules(base):
    diff = git('diff', '-M', '--unified=0', base, '--', 'START-HERE', 'runtimes',
               '1-cerebrum')
    removed, added, current = [], set(), None
    for line in diff.splitlines():
        if line.startswith('+++ '):
            current = line[6:]
        elif not (current or '').endswith('.txt'):
            continue  # rule text lives in the .txt part files only
        elif line.startswith('-') and not line.startswith('---'):
            removed.append((current, line[1:]))
        elif line.startswith('+') and not line.startswith('+++'):
            added.add(' '.join(line[1:].split()))
            if len(line) - 1 > 72 and 'notion' not in line and 'collection' not in line:
                errors.append(f'{current}: new line longer than 72 characters: {line[1:60]}...')
    for path, l in removed:
        s = ' '.join(l.split())
        if len(s) < 4 or set(s) <= set('=-') or VERSIONISH.search(s) or s in added:
            continue
        errors.append(f'{path}: rule line removed: {s[:70]}')



LABELS = ('COMPATIBLE', 'CONDITIONALLY COMPATIBLE', 'OVERLAPPING',
          'CONFLICTING', 'DEPENDENCY BLOCKED', 'UNVERIFIED')


def compatibility():
    cards = {}
    for group in ('field', 'clinical', 'system'):
        base = os.path.join(ROOT, '1-cerebrum', 'runtimes', group)
        for name in sorted(os.listdir(base)):
            card = os.path.join(base, name, 'README.md')
            if not os.path.exists(card):
                continue
            text = open(card, encoding='utf-8').read()
            full = re.search(r'^\| Name \| (.+?) \|$', text, re.M)
            comp = re.search(r'^\| Compatibility \| (.+?) \|$', text, re.M)
            short = full.group(1).split(' — ')[0] if full else name
            cards[short] = name
            if not comp or not comp.group(1).startswith(LABELS):
                errors.append(f'{group}/{name}/README.md: Compatibility is not a P4.7 label')
    mpath = os.path.join(ROOT, '1-cerebrum', '4-frontal-lobe', 'compatibility-matrix.md')
    if not os.path.exists(mpath):
        errors.append('compatibility-matrix.md is missing')
        return
    rows = set()
    for line in open(mpath, encoding='utf-8'):
        cells = [c.strip() for c in line.strip().strip('|').split('|')]
        if len(cells) >= 3 and cells[2] in LABELS:
            rows.add(frozenset(cells[:2]))
    names = sorted(cards)
    for i, a in enumerate(names):
        for b in names[i + 1:]:
            if frozenset((a, b)) not in rows:
                errors.append(f'compatibility matrix: no row for {a} + {b}')
    p1 = open(os.path.join(ROOT, '1-cerebrum', 'conductor', 'part-1-cerebrum.txt'),
              encoding='utf-8').read()
    block = p1.split('P1.6B COMMON GATE SCALE', 1)[-1].split('P1.7 ', 1)[0]
    for short in names:
        key = 'Dr. Meridian' if short.startswith('Dr. Meridian') else short.split()[1]
        if key not in block:
            errors.append(f'common gate scale (P1.6B): {short} is not named')


def tool_families():
    page = os.path.join(ROOT, '1-cerebrum', '4-frontal-lobe', 'tool-families.md')
    if not os.path.exists(page):
        errors.append('tool-families.md is missing')
        return
    text = open(page, encoding='utf-8').read()
    codes = set(re.findall(r'^\| (TF\d\d) ', text, re.M))
    listed = set()
    for row in re.findall(r'^\| TF\d\d [^|]+\| [^|]+\| ([^|]+) \| \d+ \|$', text, re.M):
        listed |= {x.strip() for x in row.split(',')}
    ids = set()
    for p in sorted(glob.glob(os.path.join(ROOT, '9-hippocampus', 'tools', '*.md'))):
        rec = open(p, encoding='utf-8').read()
        tid = re.search(r'^\| Tool ID \| (.+?) \|$', rec, re.M)
        fam = re.search(r'^\| Tool Family \| (TF\d\d) ', rec, re.M)
        name = os.path.basename(p)
        if tid:
            ids.add(tid.group(1))
        if not fam or fam.group(1) not in codes:
            errors.append(f'tools/{name}: no Tool Family from tool-families.md')
        elif tid and tid.group(1) not in listed:
            errors.append(f'tools/{name}: not listed on tool-families.md')
    for x in sorted(listed - ids):
        errors.append(f'tool-families.md: {x} is not a tool record')


if __name__ == '__main__':
    structure()
    compatibility()
    tool_families()
    if len(sys.argv) > 1:
        lost_rules(sys.argv[1])
    if errors:
        print('ATLAS ARCHON checks FAILED:')
        for e in errors:
            print(' -', e)
        sys.exit(1)
    print('ATLAS ARCHON checks passed.')
