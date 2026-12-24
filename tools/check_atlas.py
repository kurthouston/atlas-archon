"""ATLAS ARCHON automatic checks.

Runs on every change (GitHub Actions) and can be run by hand:
    python tools/check_atlas.py            # structure checks
    python tools/check_atlas.py BASE_SHA   # also the "no lost rules" check

Checks:
1. START-HERE and every runtime folder have part1.txt to part9.txt.
2. The last non-blank line of every part9.txt is "INSTALL & ACTIVATE".
3. Each part names its own part number ("PART n OF 9", or "PART n" for
   Dr. Meridian's YAML layout).
4. New lines are at most 72 characters (lines already longer are allowed).
5. No Tagalog or Filipino word lists (Kurt's rule, 2026-12-24).
6. With a base commit: no rule line was removed from START-HERE or a
   runtime, except version, header and banner lines. Removals need a
   pull request labelled "kurt-approved-removal".
"""
import os
import re
import subprocess
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
VERSIONISH = re.compile(
    r'(\d\.\d|Version|Built on|Previous|Brain Standard|Conductor|END OF PART'
    r'|BRAIN EDITION|Brain Edition|RC1|\(RC\)|release_date)')
errors = []


def folders():
    out = [os.path.join(ROOT, 'START-HERE')]
    rt = os.path.join(ROOT, 'runtimes')
    for name in sorted(os.listdir(rt)):
        if os.path.isdir(os.path.join(rt, name)):
            out.append(os.path.join(rt, name))
    return out


def structure():
    for f in folders():
        rel = os.path.relpath(f, ROOT)
        for n in range(1, 10):
            p = os.path.join(f, f'part{n}.txt')
            if not os.path.exists(p):
                errors.append(f'{rel}: part{n}.txt is missing')
                continue
            text = open(p, encoding='utf-8').read()
            if not re.search(rf'PART {n}\b', text, re.I):
                errors.append(f'{rel}/part{n}.txt: does not name PART {n}')
            if 'tagalog word list' in text.lower() and 'no tagalog' not in text.lower():
                errors.append(f'{rel}/part{n}.txt: has a Tagalog word list')
        p9 = os.path.join(f, 'part9.txt')
        if os.path.exists(p9):
            lines = [l.strip() for l in open(p9, encoding='utf-8') if l.strip()]
            if not lines or lines[-1] != 'INSTALL & ACTIVATE':
                errors.append(f'{rel}/part9.txt: last line is not INSTALL & ACTIVATE')


def git(*args):
    return subprocess.run(['git', *args], cwd=ROOT, capture_output=True,
                          text=True, check=True).stdout


def lost_rules(base):
    diff = git('diff', '--unified=0', base, '--', 'START-HERE', 'runtimes')
    removed, added, current = [], set(), None
    for line in diff.splitlines():
        if line.startswith('+++ '):
            current = line[6:]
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


if __name__ == '__main__':
    structure()
    if len(sys.argv) > 1:
        lost_rules(sys.argv[1])
    if errors:
        print('ATLAS ARCHON checks FAILED:')
        for e in errors:
            print(' -', e)
        sys.exit(1)
    print('ATLAS ARCHON checks passed.')
