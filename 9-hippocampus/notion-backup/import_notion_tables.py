# RETIRED 2026-12-24: Notion is frozen (switch-over). Kept for history only; do not run.
"""One-time import (stage 4, 2026-12-24): turn the Notion table snapshots
into one record file per row.

Reads 9-hippocampus/notion-backup/snapshots/*.csv and writes:
  1-cerebrum/runtimes/<group>/<slug>/README.md   current runtime cards
  3-brain-stem/kernels/card-<slug>.md            kernel cards
  9-hippocampus/archive/records/<slug>.md        retired runtime cards
  9-hippocampus/tools/<tool-id>.md               one file per tool
  9-hippocampus/recipes/<recipe-id>.md           one file per recipe
Links between records (Notion relations) become links between files.
Kept in the repository as a record of how the import was done.
"""
import csv
import json
import os
import re

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SNAP = os.path.join(ROOT, '9-hippocampus', 'notion-backup', 'snapshots')
SLUGS = ['enkyklios', 'paideia', 'mouseion', 'agora', 'emporion', 'physis',
         'techne', 'tekton', 'georgos', 'asklepion', 'hermes']


def rows(name):
    return list(csv.DictReader(open(os.path.join(SNAP, name), encoding='utf-8')))


def slugify(s):
    return re.sub(r'[^a-z0-9]+', '-', s.lower()).strip('-')


def record_id(v):
    try:
        d = json.loads(v)
        return f"{d['prefix']}-{d['number']:02d}"
    except Exception:
        return v


def short_name(name):
    return name.replace('ARCHIVED — ', '').split(' — ')[0].strip()


PATH = {}   # notion page id -> (repo path, display name)

runtimes = rows('runtimes.csv')
for r in runtimes:
    name, pid = r['Name'], r['Notion page id']
    if r['Layer'] == 'KERNEL':
        key = 'cbpr-1.5-u' if 'CBPR' in name else 'atlas-works-2.0'
        PATH[pid] = (f'3-brain-stem/kernels/card-{key}.md', short_name(name))
    elif r['Status'] == 'Retired':
        PATH[pid] = (f'9-hippocampus/archive/records/{slugify(short_name(name))}.md',
                     short_name(name) + ' (retired)')
    else:
        if 'Meridian' in name:
            p = '1-cerebrum/runtimes/clinical/dr-meridian/README.md'
        else:
            s = next(x for x in SLUGS if x.upper() in name)
            p = f'1-cerebrum/runtimes/field/{s}/README.md'
        PATH[pid] = (p, short_name(name))

tools = rows('tools.csv')
for t in tools:
    PATH[t['Notion page id']] = (f"9-hippocampus/tools/{slugify(t['Tool ID'])}.md",
                                 f"{t['Tool ID']} {t['Tool Name']}")
recipes = rows('recipes.csv')
for r in recipes:
    rid = record_id(r['Recipe ID'])
    PATH[r['Notion page id']] = (f'9-hippocampus/recipes/{slugify(rid)}.md',
                                 f"{rid} {r['Recipe Name']}")

UUID = re.compile(r'^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$')


def cell(v, here):
    v = (v or '').strip()
    parts = [p.strip() for p in v.split(';')] if v else []
    if parts and all(UUID.match(p) for p in parts):
        out = []
        for p in parts:
            if p in PATH:
                path, nm = PATH[p]
                rel = os.path.relpath(os.path.join(ROOT, path),
                                      os.path.dirname(os.path.join(ROOT, here)))
                out.append(f'[{nm}]({rel})')
            else:
                out.append(f'(unknown Notion record {p})')
        v = '; '.join(out)
    return v.replace('|', '\\|').replace('\r', '').replace('\n', '<br>')


def table(r, here, skip=()):
    lines = ['| Field | Value |', '| --- | --- |']
    for k, v in r.items():
        if k in skip or k in ('Notion page id', 'Last edited'):
            continue
        val = cell(record_id(v) if k.endswith(' ID') or k == 'Record ID' else v, here)
        if val:
            lines.append(f'| {k} | {val} |')
    lines.append(f"| Notion record (backup) | https://www.notion.so/{r['Notion page id'].replace('-', '')} |")
    lines.append(f"| Last edited in Notion | {r['Last edited'][:10]} |")
    return '\n'.join(lines)


def write(path, text):
    full = os.path.join(ROOT, path)
    os.makedirs(os.path.dirname(full), exist_ok=True)
    open(full, 'w', encoding='utf-8').write(text.rstrip() + '\n')


MARK = '<!-- RECORD:{kind} | one field per row; edit values only -->'

for r in runtimes:
    path, nm = PATH[r['Notion page id']]
    kind = 'kernel' if r['Layer'] == 'KERNEL' else 'runtime'
    head = [f"# {r['Name']}", '', MARK.format(kind=kind), '', '']
    if path.startswith('1-cerebrum'):
        head += [f"**What it does:** {r['Purpose']}", '',
                 f"**Use it for:** {r['Use When']}", '',
                 f"**Not for:** {r['Do NOT Use When']}", '',
                 'Load `part-1-cerebrum.txt` to `part-9-hippocampus.txt` in '
                 'order as ONE runtime. INSTALL & ACTIVATE is the last line of '
                 'part 9.', '', '## Card', '', '']
    body = table(r, path, skip=('Source Page',))
    body = body.replace('| Field | Value |\n| --- | --- |',
                        '| Field | Value |\n| --- | --- |\n| Source | '
                        + ('this folder' if path.startswith('1-cerebrum')
                           else ('the kernel file in this folder' if kind == 'kernel'
                                 else 'old text: see `9-hippocampus/archive/`'))
                        + ' |', 1)
    write(path, '\n'.join(head) + body)

for t in tools:
    path, nm = PATH[t['Notion page id']]
    write(path, f"# {t['Tool ID']} {t['Tool Name']}\n\n{MARK.format(kind='tool')}\n\n"
          + table(t, path))

for r in recipes:
    path, nm = PATH[r['Notion page id']]
    write(path, f"# {nm}\n\n{MARK.format(kind='recipe')}\n\n" + table(r, path))

print(len(runtimes), 'runtime records,', len(tools), 'tools,', len(recipes), 'recipes')
