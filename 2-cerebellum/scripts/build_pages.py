"""Build the readable pages from the record files.

    python 2-cerebellum/scripts/build_pages.py          # rebuild the pages
    python 2-cerebellum/scripts/build_pages.py --check  # fail if a page is out of date

Builds:
  9-hippocampus/runtimes-table.md   from every runtime and kernel card
  9-hippocampus/tools-table.md      from 9-hippocampus/tools/*.md
  9-hippocampus/recipes-table.md    from 9-hippocampus/recipes/*.md
  3-brain-stem/HEALTH.md            green or red for every part
  3-brain-stem/GROWTH.md            the four growth lights and signals (growth.py)
  9-hippocampus/lesson-scores.md    which lessons really work (truth.py)
  live numbers                      every <!-- fact:NAME -->...<!-- /fact --> span in
                                    the pages listed in FACT_PAGES (counts of runtimes,
                                    tools, recipes, pairs ...), filled from the records
The automatic checks run --check, so these pages never go out of date.
"""
import glob
import os
import re
import sys

import brain_check


def _find_root():
    d = os.path.dirname(os.path.abspath(__file__))
    while not os.path.isdir(os.path.join(d, '.github')):
        parent = os.path.dirname(d)
        if parent == d:
            raise SystemExit('ATLAS ARCHON root not found')
        d = parent
    return d


ROOT = _find_root()
PARTS = ['cerebrum', 'cerebellum', 'brain-stem', 'frontal-lobe',
         'parietal-lobe', 'temporal-lobe', 'occipital-lobe', 'hypothalamus',
         'hippocampus']
NOTE = ('<!-- Built automatically by 2-cerebellum/scripts/build_pages.py from the record '
        'files. Do not edit by hand. -->')


def rel(path):
    return os.path.relpath(path, ROOT).replace(os.sep, '/')


def read_record(path):
    """Return (title, {field: value}) from a record file's Field | Value table."""
    text = open(path, encoding='utf-8').read()
    title = re.search(r'^# (.+)$', text, re.M).group(1).strip()
    fields, on = {}, False
    for line in text.splitlines():
        if line.strip() == '| --- | --- |':
            on = True
            continue
        if on:
            if not line.startswith('| '):
                break
            cells = re.split(r'(?<!\\)\|', line.strip())[1:-1]
            if len(cells) >= 2:
                fields[cells[0].strip()] = '|'.join(cells[1:]).strip()
    return title, fields


def link_from(page_dir, target, text):
    return f'[{text}]({os.path.relpath(target, page_dir).replace(os.sep, "/")})'


def short(s, n=110):
    s = re.sub(r'\[([^\]]+)\]\([^)]+\)', r'\1', s).replace('<br>', ' ')
    return s if len(s) <= n else s[:n - 1].rstrip() + '…'


def cards():
    out = []
    for p in sorted(sum((glob.glob(os.path.join(ROOT, '1-cerebrum/runtimes', g, 'README.md'))
                         for g in ('field/*', 'field/*/subfields/*', 'field/*/discovered/*', 'system/*')), [])):
        out.append(('current', p) + read_record(p))
    for p in sorted(glob.glob(os.path.join(ROOT, '3-brain-stem/kernels/card-*.md'))):
        out.append(('kernel', p) + read_record(p))
    for p in sorted(glob.glob(os.path.join(ROOT, '9-hippocampus/archive/records/*.md'))):
        out.append(('retired', p) + read_record(p))
    return out


def runtimes_table():
    here = os.path.join(ROOT, '9-hippocampus')
    lines = ['# Runtimes table', '', NOTE, '',
             'Every runtime in the library. Open a name to see its card and '
             'its nine parts.', '']
    groups = [('current', 'Runtimes in use'), ('kernel', 'Kernels (always on)'),
              ('retired', 'Retired versions (never routed)')]
    all_cards = cards()
    for key, heading in groups:
        rows = [c for c in all_cards if c[0] == key]
        lines += [f'## {heading} ({len(rows)})', '',
                  '| Runtime | ID | Version | Status | What it is for |',
                  '| --- | --- | --- | --- | --- |']
        for _, p, title, f in rows:
            name = title.split(' — ')[0].replace('ARCHIVED — ', '')
            lines.append(f"| {link_from(here, p, name)} | {f.get('Runtime ID', '')} | "
                         f"{f.get('Version', '')} | {f.get('Status', '')} | "
                         f"{short(f.get('Short Description') or f.get('Purpose', ''), 80)} |")
        lines.append('')
    return '\n'.join(lines)


def tools_table():
    here = os.path.join(ROOT, '9-hippocampus')
    recs = [(p,) + read_record(p) for p in
            sorted(glob.glob(os.path.join(here, 'tools/*.md')))]
    groups = {}
    for p, title, f in recs:
        parent = re.sub(r'\[([^\]]+)\]\([^)]+\)', r'\1', f.get('Parent Runtime', '')) or 'No parent runtime'
        groups.setdefault(parent, []).append((p, f))
    lines = ['# Tools table', '', NOTE, '',
             f'{len(recs)} tools, grouped by the runtime that owns them. '
             'Open a tool for all its fields.', '']
    for parent in sorted(groups):
        rows = groups[parent]
        lines += [f'## {parent} ({len(rows)})', '',
                  '| Tool | Status | What it does |', '| --- | --- | --- |']
        for p, f in rows:
            lines.append(f"| {link_from(here, p, f.get('Tool ID', '') + ' ' + f.get('Tool Name', ''))} | "
                         f"{f.get('Status', '')} | {short(f.get('What It Does', ''))} |")
        lines.append('')
    return '\n'.join(lines)


def recipes_table():
    here = os.path.join(ROOT, '9-hippocampus')
    lines = ['# Recipes table', '', NOTE, '',
             'Combinations of runtimes and tools for repeat kinds of '
             'question. The Status column says how far each is tested. Open a recipe for all its fields.', '',
             '| Recipe | Lead runtime | Status | Rating | Best for |',
             '| --- | --- | --- | --- | --- |']
    for p in sorted(glob.glob(os.path.join(here, 'recipes/*.md'))):
        title, f = read_record(p)
        lines.append(f"| {link_from(here, p, title)} | {short(f.get('Lead Runtime', ''), 40)} | "
                     f"{f.get('Recipe Status', '')} | {f.get('Result Rating', '')} | "
                     f"{short(f.get('Best For', ''), 90)} |")
    return '\n'.join(lines) + '\n'


def broken_links():
    bad = []
    for p in glob.glob(os.path.join(ROOT, '**/*.md'), recursive=True):
        if '/.git/' in p or '/notion-backup/' in p or '/archive/' in p and '/records/' not in p:
            continue
        for target in re.findall(r'\]\(([^)#\s]+)', open(p, encoding='utf-8').read()):
            if target.startswith(('http', 'mailto:')):
                continue
            if not os.path.exists(os.path.normpath(os.path.join(os.path.dirname(p), target))):
                bad.append(f'{rel(p)} -> {target}')
    return bad


def checkup_health():
    """P9.16: the monthly check-up's age."""
    import datetime
    text = open(os.path.join(ROOT, '3-brain-stem', 'CHECKUP.md'), encoding='utf-8').read() \
        if os.path.exists(os.path.join(ROOT, '3-brain-stem', 'CHECKUP.md')) else ''
    m = re.search(r'^Last check-up: (\d{4}-\d{2}-\d{2})', text, re.M)
    if not m:
        return ('Monthly check-up', 'RED (none yet)')
    age = (datetime.date.today() - datetime.date.fromisoformat(m.group(1))).days
    return ('Monthly check-up', f'{"GREEN" if age <= 45 else "RED"} (last {m.group(1)}; [report](CHECKUP.md))')


def lesson_health():
    """P9.15: lessons review age, active and promoted counts."""
    p = os.path.join(ROOT, '9-hippocampus', 'lessons.md')
    if not os.path.exists(p):
        return ('Lessons for expansion', 'RED (lessons.md missing)')
    text = open(p, encoding='utf-8').read()
    m = re.search(r'^Last lesson review: (\d{4}-\d{2}-\d{2})', text, re.M)
    active = len(re.findall(r'^- 20.*\| (APPROVED|AUTO-ADOPTED) \(', text, re.M))
    promoted = len(re.findall(r'^- 20.*PROMOTED', text, re.M))
    if not m:
        return ('Lessons for expansion', 'RED (no review date)')
    import datetime
    age = (datetime.date.today() - datetime.date.fromisoformat(m.group(1))).days
    state = 'GREEN' if age <= 45 else 'RED'
    return ('Lessons for expansion', f'{state} (last review {m.group(1)}; {active} active, {promoted} promoted)')


def autonomy():
    p = os.path.join(ROOT, '8-hypothalamus', 'AUTONOMY.md')
    if not os.path.exists(p):
        return 'OFF'
    text = open(p, encoding='utf-8').read()
    mode = re.search(r'^\| MODE \| (\w+) \|', text, re.M)
    count = re.search(r'^\| Shadow challenges graded \| (\d+) of (\d+)', text, re.M)
    out = mode.group(1) if mode else 'unknown'
    if out == 'SHADOW' and count:
        out += f' ({count.group(1)} of {count.group(2)} challenges)'
    return out


def growth_health():
    sys.path.insert(0, os.path.join(ROOT, '2-cerebellum', 'scripts'))
    import growth
    return growth.health_row(ROOT)


def growth_page():
    sys.path.insert(0, os.path.join(ROOT, '2-cerebellum', 'scripts'))
    import growth
    return growth.page(ROOT)


def lesson_scores():
    import truth
    return truth.page()


def live_settings():
    import live_settings as ls
    return ls.page()


def health():
    def status(ok):
        return 'GREEN' if ok else 'RED'
    conductor = all(os.path.exists(os.path.join(ROOT, f'1-cerebrum/conductor/part-{i}-{n}.txt'))
                    for i, n in enumerate(PARTS, 1))
    rts = sorted(sum((glob.glob(os.path.join(ROOT, '1-cerebrum/runtimes', g, ''))
                      for g in ('field/*', 'field/*/subfields/*', 'field/*/discovered/*', 'system/*')), []))
    rts = [d for d in rts if not d.rstrip('/').endswith(('/subfields', '/discovered'))]
    rt_ok = all(os.path.exists(os.path.join(d, f'part-{i}-{n}.txt')) and
                os.path.exists(os.path.join(d, 'README.md'))
                for d in rts for i, n in enumerate(PARTS, 1))
    last_ok = True
    for d in rts + [os.path.join(ROOT, '1-cerebrum/conductor/')]:
        p9 = os.path.join(d, 'part-9-hippocampus.txt')
        lines = [l.strip() for l in open(p9, encoding='utf-8') if l.strip()] if os.path.exists(p9) else []
        last_ok = last_ok and bool(lines) and lines[-1] == 'INSTALL & ACTIVATE'
    links = broken_links()
    ntools = len(glob.glob(os.path.join(ROOT, '9-hippocampus/tools/*.md')))
    nrec = len(glob.glob(os.path.join(ROOT, '9-hippocampus/recipes/*.md')))
    results = os.path.join(ROOT, '2-cerebellum/tests/RESULTS.md')
    last_run = 'not run yet'
    if os.path.exists(results):
        m = re.search(r'^Last run: (.+)$', open(results, encoding='utf-8').read(), re.M)
        last_run = m.group(1).strip() if m else last_run
    rows = [
        ('Conductor, 9 parts', status(conductor)),
        ('Brain concept ([how it is built](../1-cerebrum/conductor/BRAIN-ARCHITECTURE.md))', brain_check.health()),
        (f'Runtimes ({len(rts)}), 9 parts and a card each', status(rt_ok)),
        ('INSTALL & ACTIVATE last everywhere', status(last_ok)),
        (f'Tables: {len(rts)} runtimes, {ntools} tools, {nrec} recipes', status(ntools > 0 and nrec > 0)),
        ('Links between records', status(not links)),
        ('Test set', last_run),
        ('Routing log and inbox', 'live in GitHub Issues (labels routing-log and inbox)'),
        ('Self-learning mode', autonomy()),
        lesson_health(),
        checkup_health(),
        growth_health(),
    ]
    lines = ['# Health', '', NOTE, '',
             'Green means the part is complete and every check passes. '
             'Red means something needs fixing.', '',
             '| Part | State |', '| --- | --- |']
    lines += [f'| {a} | {b} |' for a, b in rows]
    if links:
        lines += ['', '## Broken links', ''] + [f'- {b}' for b in links[:50]]
    return '\n'.join(lines) + '\n'


def facts():
    """Live numbers, counted from the record files (never typed by hand)."""
    cur = [c for c in cards() if c[0] == 'current']
    def n(part):
        return sum(1 for c in cur if part in rel(c[1]))
    f = {'runtimes': len(cur), 'sub': n('/subfields/'), 'discovered': n('/discovered/'),
         'system': n('/system/')}
    f['main'] = f['runtimes'] - f['sub'] - f['discovered'] - f['system']
    f['kernels'] = sum(1 for c in cards() if c[0] == 'kernel')
    f['retired'] = sum(1 for c in cards() if c[0] == 'retired')
    f['old_versions'] = len([p for p in glob.glob(os.path.join(ROOT, '9-hippocampus/archive/*.md'))
                             if not p.endswith('README.md')])
    f['tools'] = len(glob.glob(os.path.join(ROOT, '9-hippocampus/tools/*.md')))
    f['recipes'] = len(glob.glob(os.path.join(ROOT, '9-hippocampus/recipes/*.md')))
    fam = open(os.path.join(ROOT, '1-cerebrum/4-frontal-lobe/tool-families.md'), encoding='utf-8').read()
    rows = re.findall(r'^\| (TF\d+) [^|]*\|[^|]*\|[^|]*\| (\d+) \|$', fam, re.M)
    f['field_tools'] = sum(int(c) for t, c in rows if t == 'TF99')
    f['shared_tools'] = sum(int(c) for t, c in rows if t != 'TF99')
    f['families'] = sum(1 for t, _ in rows if t != 'TF99')
    mx = open(os.path.join(ROOT, '1-cerebrum/4-frontal-lobe/compatibility-matrix.md'), encoding='utf-8').read()
    sec = mx.split('## Every pair', 1)[1].split('\n## ', 1)[0]
    labs = re.findall(r'^\| [^|]+ \| [^|]+ \| (COMPATIBLE|CONDITIONALLY COMPATIBLE|OVERLAPPING|CONFLICTING) \|',
                      sec, re.M)
    f['pairs'] = len(labs)
    for k, lab in (('compatible', 'COMPATIBLE'), ('conditional', 'CONDITIONALLY COMPATIBLE'),
                   ('overlapping', 'OVERLAPPING'), ('conflicting', 'CONFLICTING')):
        f[k] = labs.count(lab)
    return {k: str(v) for k, v in f.items()}


FACT_PAGES = ['README.md', '1-cerebrum/README.md', '1-cerebrum/conductor/discovery-summary.md',
              '1-cerebrum/4-frontal-lobe/README.md']
FACT = re.compile(r'<!-- fact:([a-z_]+) -->(.*?)<!-- /fact -->')


def fill_facts(text, f):
    def sub(m):
        if m.group(1) not in f:
            raise SystemExit(f'Unknown fact: {m.group(1)}')
        return f'<!-- fact:{m.group(1)} -->{f[m.group(1)]}<!-- /fact -->'
    return FACT.sub(sub, text)


PAGES = {
    '9-hippocampus/lesson-scores.md': lesson_scores,
    '8-hypothalamus/LIVE-SETTINGS.md': live_settings,
    '9-hippocampus/runtimes-table.md': runtimes_table,
    '9-hippocampus/tools-table.md': tools_table,
    '9-hippocampus/recipes-table.md': recipes_table,
    '3-brain-stem/HEALTH.md': health,
    '3-brain-stem/GROWTH.md': growth_page,
}


def main():
    check = '--check' in sys.argv
    stale = []
    for path, fn in PAGES.items():
        full = os.path.join(ROOT, path)
        new = fn().rstrip() + '\n'
        old = open(full, encoding='utf-8').read() if os.path.exists(full) else ''
        if new != old:
            stale.append(path)
            if not check:
                open(full, 'w', encoding='utf-8').write(new)
    f = facts()
    for path in FACT_PAGES:
        full = os.path.join(ROOT, path)
        old = open(full, encoding='utf-8').read()
        new = fill_facts(old, f)
        if new != old:
            stale.append(path)
            if not check:
                open(full, 'w', encoding='utf-8').write(new)
    if check and stale:
        print('Out of date (run python 2-cerebellum/scripts/build_pages.py): ' + ', '.join(stale))
        sys.exit(1)
    red = 'RED' in open(os.path.join(ROOT, '3-brain-stem', 'HEALTH.md'), encoding='utf-8').read()
    print('Pages ' + ('checked' if check else 'built') + ('; HEALTH has RED items' if red else '; all green'))
    if red:
        sys.exit(1)


if __name__ == '__main__':
    main()
