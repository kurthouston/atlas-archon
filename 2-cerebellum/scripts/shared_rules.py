"""ATLAS ARCHON shared rules: one master copy for rule lines repeated in
three or more Conductor or runtime parts (Kurt's yes, 2026-12-25,
check-up proposal #95).

Runtimes stay standalone: every copy stays in its own part. The master
file 1-cerebrum/runtimes/SHARED-RULES.md lists each repeated line once,
with the files that carry it. Change a shared rule in the master, then
run --sync: every copy is rewritten to match. The automatic checks
(check_atlas.py) fail when a copy drifts from the master.

    python 2-cerebellum/scripts/shared_rules.py --build    # add new repeated lines (never removes)
    python 2-cerebellum/scripts/shared_rules.py --sync     # master change -> every copy
    python 2-cerebellum/scripts/shared_rules.py --check    # drift check (also run by check_atlas.py)
    python 2-cerebellum/scripts/shared_rules.py --selftest
"""
import glob
import os
import re
import subprocess
import sys
import tempfile
from collections import defaultdict

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, '..', '..'))
MASTER = '1-cerebrum/runtimes/SHARED-RULES.md'
MIN_CHARS = 45      # same threshold as the check-up's drift sign
MIN_FILES = 3
ROW = re.compile(r'^\| (SR-\d{3}) \| (.+?) \| (.+?) \|$')
SKIP = re.compile(r'^[=\-_ ]+$')


def norm(line):
    """The line as the check-up compares it: no indent, list marks or table bars."""
    return ' '.join(line.strip().strip('#-|*').split())


def parts(root):
    out = glob.glob(os.path.join(root, '1-cerebrum', 'conductor', 'part-*.txt'))
    out += glob.glob(os.path.join(root, '1-cerebrum', 'conductor', 'recall', '*.txt'))  # moved rules (P1.13)
    out += glob.glob(os.path.join(root, '1-cerebrum', 'runtimes', '**', 'part-*.txt'), recursive=True)
    return sorted(out)


def read(p):
    return open(p, encoding='utf-8').read() if os.path.exists(p) else ''


def escape(t):
    return t.replace('|', '\\|')


def unescape(t):
    return t.replace('\\|', '|')


def load(text):
    """Master text -> {id: (rule text, [files])}."""
    rows = {}
    for l in text.split('\n'):
        m = ROW.match(l)
        if m:
            rows[m.group(1)] = (unescape(m.group(2)), [f.strip() for f in m.group(3).split(',')])
    return rows


def render(rows):
    L = ['# SHARED RULES (one master copy)', '',
         'Rule lines repeated word for word in three or more Conductor or',
         'runtime parts. Each runtime keeps its own copy (runtimes stay',
         'standalone); this page is the master. To change a shared rule:',
         'edit its Text here, run `python 2-cerebellum/scripts/shared_rules.py',
         '--sync`, and every copy is rewritten to match in the same pull',
         'request. The automatic checks fail when a copy drifts from this',
         'page. A runtime that needs its own wording is taken off the row',
         '(Files) in the same pull request, with Kurt\'s yes. Rows are never',
         'deleted (Hard Rule 4, nothing is deleted). Kurt\'s yes: 2026-12-25',
         '(check-up proposal #95). Conductor rule: P9.16 item 7.', '',
         '| ID | Text | Files |', '| --- | --- | --- |']
    for i in sorted(rows):
        t, files = rows[i]
        L.append(f'| {i} | {escape(t)} | {", ".join(files)} |')
    return '\n'.join(L) + '\n'


def scan(root):
    seen = defaultdict(set)
    for p in parts(root):
        rel = os.path.relpath(p, root)
        for l in read(p).split('\n'):
            t = norm(l)
            if len(t) >= MIN_CHARS and not SKIP.match(t):
                seen[t].add(rel)
    return seen


def build(root=ROOT):
    """Add every repeated line not yet in the master. Never removes a row or a file."""
    mp = os.path.join(root, MASTER)
    rows = load(read(mp))
    have = {t: i for i, (t, _) in rows.items()}
    seen = scan(root)
    nxt = max([int(i[3:]) for i in rows] or [0]) + 1
    added = 0
    for t, files in sorted(seen.items(), key=lambda x: (-len(x[1]), x[0])):
        if t in have:
            i = have[t]
            rows[i] = (t, sorted(set(rows[i][1]) | files))
        elif len(files) >= MIN_FILES:
            rows[f'SR-{nxt:03d}'] = (t, sorted(files))
            nxt += 1
            added += 1
    os.makedirs(os.path.dirname(mp), exist_ok=True)
    open(mp, 'w', encoding='utf-8').write(render(rows))
    return added, len(rows)


def check(root=ROOT):
    """Errors for every listed file that no longer carries its shared rule word for word."""
    errs = []
    rows = load(read(os.path.join(root, MASTER)))
    cache = {}
    for i, (t, files) in sorted(rows.items()):
        for f in files:
            if f not in cache:
                cache[f] = {norm(l) for l in read(os.path.join(root, f)).split('\n')}
            if not os.path.exists(os.path.join(root, f)):
                errs.append(f'shared rules: {i} lists {f}, which does not exist')
            elif t not in cache[f]:
                errs.append(f'shared rules: {i} drifted in {f} (change the master and run --sync, '
                            f'or take the file off the row with Kurt\'s yes)')
    return errs


def head_master(root):
    try:
        return subprocess.run(['git', 'show', f'HEAD:{MASTER}'], cwd=root, capture_output=True,
                              text=True, check=True).stdout
    except Exception:
        return ''


def replace_line(raw, old, new):
    """Swap the old rule text inside a raw line, keeping its indent and marks."""
    pat = r'\s+'.join(re.escape(w) for w in old.split())
    return re.sub(pat, lambda m: new, raw, count=1)


def sync(root=ROOT, old_text=None):
    """Rewrite every copy whose master Text changed since the last commit."""
    new = load(read(os.path.join(root, MASTER)))
    old = load(old_text if old_text is not None else head_master(root))
    changed = 0
    for i, (t, files) in new.items():
        if i not in old or old[i][0] == t:
            continue
        before = old[i][0]
        for f in files:
            p = os.path.join(root, f)
            lines = read(p).split('\n')
            for k, l in enumerate(lines):
                if norm(l) == before:
                    lines[k] = replace_line(l, before, t)
                    changed += 1
            open(p, 'w', encoding='utf-8').write('\n'.join(lines))
    return changed


def selftest():
    rule = 'Two correction rounds at most. A gap left after that is named.'
    with tempfile.TemporaryDirectory() as d:
        for n in range(3):
            f = os.path.join(d, '1-cerebrum', 'runtimes', 'field', f'r{n}', 'part-2-cerebellum.txt')
            os.makedirs(os.path.dirname(f))
            open(f, 'w').write(f'PART 2 OF 9\n- {rule}\nown line {n}\n')
        added, total = build(d)
        assert added == 1 and total == 1, (added, total)
        assert check(d) == [], check(d)
        # drift: one copy edited by hand -> check fails
        f0 = os.path.join(d, '1-cerebrum', 'runtimes', 'field', 'r0', 'part-2-cerebellum.txt')
        text = read(f0)
        open(f0, 'w').write(text.replace('at most', 'at the most'))
        assert len(check(d)) == 1, check(d)
        open(f0, 'w').write(text)
        # master change -> sync rewrites all three copies, keeping the list mark
        mp = os.path.join(d, MASTER)
        before = read(mp)
        open(mp, 'w').write(before.replace('Two correction rounds', 'Three correction rounds'))
        assert sync(d, old_text=before) == 3
        assert check(d) == []
        assert read(f0).split('\n')[1] == '- ' + rule.replace('Two', 'Three')
        # build never removes a row
        open(f0, 'w').write('PART 2 OF 9\n')
        build(d)
        assert len(load(read(mp))) == 1
    print('Shared rules self-test passed (4 cases).')


def main():
    a = sys.argv[1:] or ['--check']
    if '--selftest' in a:
        selftest()
    elif '--build' in a:
        added, total = build()
        print(f'Shared rules: {added} new, {total} in the master.')
    elif '--sync' in a:
        print(f'Shared rules: {sync()} copies rewritten.')
        errs = check()
        print('\n'.join(errs) or 'All copies match the master.')
        sys.exit(1 if errs else 0)
    else:
        errs = check()
        print('\n'.join(errs) or 'All copies match the master.')
        sys.exit(1 if errs else 0)


if __name__ == '__main__':
    main()
