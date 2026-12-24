"""ATLAS ARCHON system map for Notion (Kurt's request, 2026-12-24).

Builds a read-only map of this GitHub repository as hierarchy trees and
writes it to Notion. Notion is no longer a working ATLAS ARCHON system:
it only explains the GitHub version, like a map. GitHub is the source;
nobody edits the map by hand.

Runs automatically on every change to main (.github/workflows/
notion-map.yml). It needs the repository secret NOTION_TOKEN (a Notion
integration key with access to the map's root page). Without it, it
prints a notice and does nothing.

    python 2-cerebellum/scripts/notion_map.py            # sync to Notion
    python 2-cerebellum/scripts/notion_map.py --preview  # print the map

Safety: it only writes inside the root page; it never deletes a page
(child pages and databases are never removed); it only replaces the
text blocks of the map pages it owns.
"""
import glob
import json
import textwrap
import os
import re
import subprocess
import sys
import time
import urllib.error
import urllib.request
from datetime import datetime, timedelta, timezone


def _find_root():
    d = os.path.dirname(os.path.abspath(__file__))
    while not os.path.isdir(os.path.join(d, '.github')):
        parent = os.path.dirname(d)
        if parent == d:
            raise SystemExit('ATLAS ARCHON root not found')
        d = parent
    return d


ROOT = _find_root()
MAP_ROOT_DEFAULT = '4296534054ea81b2869fd69138ccda88'  # ATLAS ARCHON in Notion
REPO_URL = 'https://github.com/kurthouston/atlas-archon'
MANILA = timezone(timedelta(hours=8))
WIDTH = 64  # characters per tree line, readable on a phone
PARTS = [('1', 'Cerebrum', 'thinking', 'cerebrum'),
         ('2', 'Cerebellum', 'balance', 'cerebellum'),
         ('3', 'Brain stem', 'breathing', 'brain-stem'),
         ('4', 'Frontal lobe', 'decision', 'frontal-lobe'),
         ('5', 'Parietal lobe', 'sensation', 'parietal-lobe'),
         ('6', 'Temporal lobe', 'hearing', 'temporal-lobe'),
         ('7', 'Occipital lobe', 'vision', 'occipital-lobe'),
         ('8', 'Hypothalamus', 'internal balance', 'hypothalamus'),
         ('9', 'Hippocampus', 'memory formation', 'hippocampus')]


# ---------------------------------------------------------------- reading
def read(rel):
    p = os.path.join(ROOT, rel)
    return open(p, encoding='utf-8').read() if os.path.exists(p) else ''


def record(path):
    text = open(path, encoding='utf-8').read()
    title = re.search(r'^# (.+)$', text, re.M)
    fields = {m.group(1): m.group(2) for m in
              re.finditer(r'^\| ([^|]+?) \| (.*) \|$', text, re.M)}
    return (title.group(1) if title else ''), fields


def plain(s):
    s = re.sub(r'\[([^\]]+)\]\([^)]+\)', r'\1', s or '')
    return s.replace('<br>', ' ').replace('\\|', '|').strip()


def short(s, n=60):
    s = plain(s)
    return s if len(s) <= n else s[:n - 1].rstrip() + '…'


def commit():
    try:
        sha = subprocess.run(['git', 'rev-parse', '--short', 'HEAD'], cwd=ROOT,
                             capture_output=True, text=True).stdout.strip()
    except OSError:
        sha = ''
    return os.environ.get('GITHUB_SHA', sha)[:7] or 'unknown'


def definitions():
    """Kurt's BRAIN and RUNTIME lines for each part (Brain Standard)."""
    text = read('2-cerebellum/brain-standard/BRAIN-STANDARD-2.0.txt')
    out = {}
    for m in re.finditer(r'^(\d)\) ([^(\n]+)\(([^)]+)\):\n\s+BRAIN\s+- (.+)\n'
                         r'\s+RUNTIME - (.+)$', text, re.M):
        out[m.group(1)] = (m.group(4).strip(), m.group(5).strip())
    return out


def subparts():
    text = read('2-cerebellum/brain-standard/BRAIN-STANDARD-2.0.txt')
    out = {}
    for m in re.finditer(r'^   (\d)([a-c]) ([^\n]+)\n\s+BRAIN[^\n]*\n'
                         r'(?:\s{14,}[^\n]*\n)*\s+RUNTIME - ([^\n]+(?:\n\s{16,}[^\n]+)*)',
                         text, re.M):
        job = re.sub(r'\s*\(P\d+\.\d+[^)]*\)', '', ' '.join(m.group(4).split()))
        out.setdefault(m.group(1), []).append(
            f'{m.group(1)}{m.group(2)} {m.group(3).strip()}: {job}')
    return out


def conductor_sections(n, slug):
    text = read(f'1-cerebrum/conductor/part-{n}-{slug}.txt')
    out = []
    for m in re.finditer(r'^(P\d+\.\d+[A-Z]?) ([A-Z][^\n]*)$', text, re.M):
        out.append(f'{m.group(1)} {nice(m.group(2))}')
    return out


ACRONYMS = {'MLI', 'CBPR', 'ISCED', 'ISCED-F', 'SI', 'OSH', 'DRRM', 'HACCP', 'ICT', 'AI',
            'ML', 'GE', 'ALS', 'PLC', 'FOI', 'APA', 'ISO', 'UHC', 'DSWD', 'IT', 'RC', 'GPS'}


def nice(name):
    """Section title in sentence case, without notes in brackets."""
    name = re.split(r'\s*\(|\s+—\s+|\s+-\s+(?=[a-z])', name.strip())[0].strip(' -─:')
    words = name.split()
    out = []
    for i, w in enumerate(words):
        if w.upper() in ACRONYMS or any(c.isdigit() for c in w) or not w.isupper():
            out.append(w if not (w.isupper() and w.upper() not in ACRONYMS and not any(c.isdigit() for c in w)) else w)
        else:
            out.append(w.capitalize() if i == 0 else w.lower())
    return ' '.join(out)


def runtime_sections(folder, n, slug):
    text = read(os.path.join(folder, f'part-{n}-{slug}.txt'))
    out = []
    for m in re.finditer(r'^(\d+\.\d+) ([A-Z][^\n]*)$', text, re.M):
        out.append(f'{m.group(1)} {nice(m.group(2))}')
    if not out:  # Dr. Meridian layout
        for m in re.finditer(r'^# ── (P\d+\.\d+) · ([^─\n]+)', text, re.M):
            out.append(f'{m.group(1)} {nice(m.group(2))}')
    return out


def runtimes():
    out = []
    for group in ('field', 'clinical', 'system'):
        for card in sorted(glob.glob(os.path.join(ROOT, '1-cerebrum/runtimes', group, '*', 'README.md'))):
            title, f = record(card)
            out.append({'group': group, 'folder': os.path.dirname(card),
                        'name': f.get('Name', title).split(' — ')[0],
                        'full': f.get('Name', title), 'f': f})
    return out


def tools_by_parent():
    out = {}
    for p in sorted(glob.glob(os.path.join(ROOT, '9-hippocampus/tools/*.md'))):
        _, f = record(p)
        parent = plain(f.get('Parent Runtime', '')) or 'No parent'
        out.setdefault(parent, []).append(f"{f.get('Tool ID', '')} {f.get('Tool Name', '')}")
    return out


# ---------------------------------------------------------------- trees
def tree(label, children):
    """children: list of str or (label, children) tuples."""
    lines = [label]

    def walk(items, prefix):
        for i, item in enumerate(items):
            last = i == len(items) - 1
            lab, kids = (item, []) if isinstance(item, str) else item
            nxt = prefix + ('    ' if last else '│   ')
            width = max(30, WIDTH - len(prefix) - 4)
            parts = textwrap.wrap(lab, width) or ['']
            lines.append(prefix + ('└── ' if last else '├── ') + parts[0])
            for more in parts[1:]:
                lines.append(nxt + ('│   ' if kids else '    ') + more)
            if kids:
                walk(kids, nxt)
    walk(children, '')
    return '\n'.join(lines)


def part_node(n, defs, subs, extra=None):
    num, name, word, _ = PARTS[int(n) - 1]
    brain, run = defs.get(n, ('', ''))
    kids = [f'BRAIN: {brain}', f'RUNTIME: {run}']
    if subs.get(n):
        kids.append(('Sub-parts', subs[n]))
    if extra:
        kids += extra
    return (f'{num} {name.upper()} ({word})', kids)


# ---------------------------------------------------------------- pages
def build():
    defs, subs = definitions(), subparts()
    rts = runtimes()
    tools = tools_by_parent()
    autonomy = read('8-hypothalamus/AUTONOMY.md')
    mode = re.search(r'^\| MODE \| (\w+) \|', autonomy, re.M)
    schedule = read('9-hippocampus/mli/schedule.md')
    when = re.search(r'^\| When \| (.+?) \|$', schedule, re.M)
    lessons = [l for l in read('9-hippocampus/lessons.md').splitlines() if l.startswith('- ')]
    approved = [l for l in lessons if '| APPROVED' in l]
    auto = [l for l in lessons if '| AUTO-ADOPTED' in l]
    recipes = []
    for p in sorted(glob.glob(os.path.join(ROOT, '9-hippocampus/recipes/*.md'))):
        _, f = record(p)
        recipes.append((f.get('Recipe ID', ''), f.get('Recipe Name', ''),
                        plain(f.get('Lead Runtime', '')).split(' 3.')[0],
                        f.get('Recipe Status', '')))
    ntools = sum(len(v) for v in tools.values())
    pages = []

    def page(key, title, parent, intro, trees, icon='🧠'):
        pages.append({'key': key, 'title': title, 'parent': parent,
                      'intro': intro, 'trees': trees, 'icon': icon})

    by_group = {}
    for r in rts:
        by_group.setdefault(r['group'], []).append(r)
    rt_nodes = [(g.title() + ' runtimes', [r['name'] + ' — ' + plain(r['f'].get('Short Description', ''))
                                         for r in by_group[g]]) for g in ('field', 'clinical', 'system') if g in by_group]

    # Home
    home = tree('🧠 ATLAS ARCHON (GitHub: kurthouston/atlas-archon)', [
        part_node('1', defs, subs, [
            ('conductor/ — START HERE, the big brain (9 parts)', []),
            (f'runtimes/ — {len(rts)} small brains', rt_nodes),
            part_node('4', defs, subs),
            part_node('5', defs, subs),
            part_node('6', defs, subs),
            part_node('7', defs, subs)]),
        part_node('2', defs, subs),
        part_node('3', defs, subs),
        part_node('8', defs, subs),
        part_node('9', defs, subs)])
    flow = tree('How a question flows through the brain (Conductor P1.5)', [
        '1 Brain stem: danger scan', '2 Parietal: read every input (thalamus gate)',
        '3 Temporal: did I understand? (+ Occipital for images)',
        '4 Hippocampus: bring back lessons and settings',
        '5 Hypothalamus: plan the effort', '6 Frontal: pick runtimes and tools',
        '7 Cerebellum: predict the outcome', '8 Frontal: load the picked runtimes',
        '9 Small brains: do the field work', '10 Cerebellum: check against the goal',
        '11 Hypothalamus: tone and length', '12 Cerebrum: one answer',
        '13 Brain stem: final safety net', '14 Hippocampus: log and learn'])
    numbers = tree('ATLAS ARCHON in numbers', [
        f'{len(rts)} runtimes + 2 kernels', f'{ntools} tools (18 shared families + field-only tools)',
        f'{len(recipes)} recipes', f'{len(approved)} approved lessons, {len(auto)} self-adopted',
        f'Self-learning mode: {mode.group(1) if mode else "?"}',
        f'MLI challenges: {plain(when.group(1)) if when else "not scheduled"}'])
    page('home', 'ATLAS ARCHON', None,
         'A map of ATLAS ARCHON as it is in GitHub, drawn as trees. Open a part below '
         'to see inside it. This is a read-only explainer: ATLAS ARCHON itself lives '
         'and runs only in GitHub.', [('The brain', home), ('How it works', flow),
                                      ('At a glance', numbers)])

    # Cerebrum and its lobes
    cer = tree('1 CEREBRUM — 1-cerebrum/', [
        ('conductor/ (START HERE)', ['part-1-cerebrum.txt … part-9-hippocampus.txt',
                                     'master-index.md — every runtime, one row each',
                                     'recipe-index.md — proven runtime combinations',
                                     'discovery-summary.md — current state',
                                     'access-instructions.md — how an AI connects']),
        ('runtimes/', [(g + '/', [r['name'] for r in by_group[g]])
                       for g in ('field', 'clinical', 'system') if g in by_group]),
        ('4-frontal-lobe/', ['HOW-CHANGES-WORK.md', 'compatibility-matrix.md',
                             'tool-families.md']),
        ('5-parietal-lobe/', ['inbox for new runtimes (GitHub Issues)']),
        ('6-temporal-lobe/', ['DICTIONARY.md']),
        ('7-occipital-lobe/', ['image rules (in the Conductor, part 7)'])])
    page('p1', '1 · Cerebrum — thinking', 'home',
         'The thinking part. It hosts the Conductor and every runtime, and holds the four lobes.',
         [('What it is', tree('1 CEREBRUM', part_node('1', defs, subs)[1])),
          ('What lives here', cer)])
    page('conductor', 'Conductor — START HERE', 'p1',
         'The big brain: nine parts, read in order, that decide how every question is handled.',
         [(f'Part {n} — {name}', tree(f'PART {n} {name.upper()} ({word})',
                                      conductor_sections(n, slug) or ['(no sections)']))
          for n, name, word, slug in PARTS])
    page('runtimes', 'Runtimes — the small brains', 'p1',
         'Every runtime filed in ATLAS ARCHON. Each is built in the same nine brain parts.',
         [('All runtimes', tree(f'{len(rts)} RUNTIMES', [
             (g.title(), [(r['name'], [plain(r['f'].get('Short Description', '')),
                                       f"ID {r['f'].get('Runtime ID', '')} · {r['f'].get('Status', '')}"])
                          for r in by_group[g]]) for g in ('field', 'clinical', 'system') if g in by_group]))])
    for r in rts:
        f = r['f']
        rt_tools = tools.get(r['full'].split(' — ')[0], []) or \
            [t for k, v in tools.items() if k.startswith(r['name']) for t in v]
        parts_tree = tree(r['name'].upper(), [
            (f'PART {n} {name.upper()} ({word})', runtime_sections(r['folder'], n, slug) or ['(see file)'])
            for n, name, word, slug in PARTS])
        about = tree(r['name'], [
            ('What it does', [plain(f.get('Purpose', ''))]),
            ('Use it for', [plain(f.get('Use When', ''))]),
            ('Not for', [plain(f.get('Do NOT Use When', ''))]),
            ('Hands off to', [x.strip() for x in plain(f.get('Hands Off To', '')).split(';') if x.strip()] or ['—']),
            ('Works with others', [plain(f.get('Compatibility', ''))]),
            (f'Tools ({len(rt_tools)})', rt_tools or ['—'])])
        page('rt-' + r['name'], r['name'], 'runtimes',
             short(f.get('Purpose', ''), 300), [('About', about), ('Inside its nine parts', parts_tree)], icon='🧩')
    for n in ('4', '5', '6', '7'):
        num, name, word, slug = PARTS[int(n) - 1]
        extra = {'4': [('Files', ['HOW-CHANGES-WORK.md — how changes are approved',
                                  'compatibility-matrix.md — every pair of runtimes',
                                  'tool-families.md — how tools work together'])],
                 '5': [('Inbox', ['GitHub Issues → New runtime (label inbox)'])],
                 '6': [('Files', ['DICTIONARY.md — words explained simply'])],
                 '7': [('Files', ['none of its own; rules in Conductor part 7'])]}[n]
        page('p' + n, f'{num} · {name} — {word}', 'p1', f'Inside the cerebrum. {defs.get(n, ("", ""))[1]}',
             [('What it is', tree(f'{num} {name.upper()}', part_node(n, defs, subs, extra)[1]))])

    # Compatibility and tool families (frontal lobe)
    m = read('1-cerebrum/4-frontal-lobe/compatibility-matrix.md')
    groups = {}
    for line in m.splitlines():
        c = [x.strip() for x in line.strip().strip('|').split('|')]
        if len(c) == 4 and c[2] in ('COMPATIBLE', 'CONDITIONALLY COMPATIBLE', 'OVERLAPPING'):
            groups.setdefault(c[2], []).append(
                (f'{c[0].replace("ATLAS ", "").replace(" 3.0", "")} + '
                 f'{c[1].replace("ATLAS ", "").replace(" 3.0", "")}', [c[3]]))
    page('compat', 'Compatibility map', 'p4',
         'How every pair of runtimes works together, and who leads for what. None are in conflict.',
         [(f'{k.title()} ({len(v)})', tree(k, v)) for k, v in
          sorted(groups.items(), key=lambda x: ['OVERLAPPING', 'CONDITIONALLY COMPATIBLE', 'COMPATIBLE'].index(x[0]))])
    tf = read('1-cerebrum/4-frontal-lobe/tool-families.md')
    fam = []
    for line in tf.splitlines():
        c = [x.strip() for x in line.strip().strip('|').split('|')]
        if len(c) == 4 and re.match(r'TF\d\d ', c[0]):
            fam.append((f'{c[0]} ({c[3]})', [c[1], ('Tools', [x.strip() for x in c[2].split(',')])]))
    page('tools', 'Tool families map', 'p4',
         'The tools grouped by job. In each answer one tool per family leads; safety tools are never merged.',
         [('Tool families', tree(f'{ntools} TOOLS', fam))])

    # Other top-level parts
    page('p2', '2 · Cerebellum — balance', 'home', defs.get('2', ('', ''))[1],
         [('What it is', tree('2 CEREBELLUM', part_node('2', defs, subs, [
             ('Files', ['quality-gate.md — pass mark 85+, five hard gates, retries',
                        'autonomy-tracker.md — self-learning decisions',
                        'brain-standard/ — the nine parts every runtime follows',
                        'tests/ — ten sample enquiries', 'routing-log.md — summary of the log',
                        'scripts/ — automatic checks run on every change'])])[1])),
          ('Quality gate and self-learning', tree('Every important answer', [
              ('Five hard gates', ['Safety', 'No made-up facts', 'Facts cited',
                                   'No rule broken', 'Every part answered']),
              'Score of 100; pass at 85 (90 for health, legal, money)',
              'Below the mark: fix and retry (up to 2 times)',
              ('Self-learning (' + (mode.group(1) if mode else '?') + ')',
               ['Spot repeated mistakes', 'Test a lesson blind',
                'Better: adopt it ("compat ok")', 'Worse: drop or undo'])]))])
    page('p3', '3 · Brain stem — breathing', 'home', defs.get('3', ('', ''))[1],
         [('What it is', tree('3 BRAIN STEM', part_node('3', defs, subs, [
             ('Files', ['kernels/ — CBPR 1.5-U and ATLAS WORKS 2.0 (always on)',
                        'HEALTH.md — green or red for every part'])])[1])),
          ('The rules that never bend', tree('RULES', [
              ('Hard Rules', ['1 Full utilization: use every needed part',
                              '2 Nine-part brain: every runtime in 9 parts',
                              '3 Compatible by build: everything new must fit']),
              ('Common gate scale', ['GREEN', 'YELLOW', 'AMBER', 'RED', 'EMERGENCY']),
              ('House rules', [short(x, 70) for x in re.findall(
                  r'^\d+\. (.+)$', read('1-cerebrum/conductor/part-3-brain-stem.txt').split('P3.8 HOUSE RULES', 1)[-1]
                  .split('P3.9', 1)[0], re.M)])]))])
    page('p8', '8 · Hypothalamus — internal balance', 'home', defs.get('8', ('', ''))[1],
         [('What it is', tree('8 HYPOTHALAMUS', part_node('8', defs, subs, [
             ('Files', ['AUTONOMY.md — learning mode, pass marks, limits',
                        'how-to-use.md — menus, shortcuts, commands'])])[1])),
          ('How to use', tree('HOW TO USE', [
              'Ask: "Atlas Archon, [your question]"',
              ('Opening menu', ['A Who decides', 'B Depth', 'C Approach', 'D Language',
                                'E Runtime choice', 'F Location']),
              ('Shortcuts', ['5 Recap', '6 Change runtimes', '7 Simpler', '8 Deeper',
                             '9 More practical', '0 Reopen menu']),
              ('MLI commands', ['MLI run now', 'MLI schedule [when] [time]',
                                'MLI pause / resume / stop', 'MLI status / history / report'])]))])
    page('p9', '9 · Hippocampus — memory formation', 'home', defs.get('9', ('', ''))[1],
         [('What it is', tree('9 HIPPOCAMPUS', part_node('9', defs, subs, [
             ('Files', ['lessons.md', 'tools/ and recipes/ (one file each)',
                        'mli/ — results, no-repeat register, schedule',
                        'WHATS-NEW.md and CHANGELOG.md — history',
                        'archive/ — old versions, never used',
                        'notion-backup/ — leftovers from the Notion days'])])[1])),
          ('Lessons', tree(f'{len(approved) + len(auto)} ACTIVE LESSONS',
                           [short(l.split('|')[2], 80) for l in approved + auto] or ['none'])),
          ('Recipes', tree(f'{len(recipes)} RECIPES',
                           [(f'{i} {n}', [f'Lead: {lead}', f'Status: {st}']) for i, n, lead, st in recipes]))])
    return pages


# ---------------------------------------------------------------- notion
class Notion:
    def __init__(self, token):
        self.token = token

    def call(self, method, path, body=None):
        for attempt in range(5):
            req = urllib.request.Request(
                'https://api.notion.com/v1' + path, method=method,
                data=json.dumps(body).encode() if body is not None else None,
                headers={'Authorization': 'Bearer ' + self.token,
                         'Notion-Version': '2022-06-28',
                         'Content-Type': 'application/json'})
            try:
                with urllib.request.urlopen(req, timeout=60) as r:
                    time.sleep(0.35)
                    return json.loads(r.read() or b'{}')
            except urllib.error.HTTPError as e:
                if e.code in (429, 502, 503) and attempt < 4:
                    time.sleep(2 * (attempt + 1))
                    continue
                raise SystemExit(f'Notion error {e.code} on {method} {path}: {e.read()[:300]}')
        return {}


def rich(text):
    return [{'type': 'text', 'text': {'content': text[i:i + 1900]}}
            for i in range(0, len(text), 1900)][:100]


def blocks_for(p, sha, stamp):
    out = [{'object': 'block', 'type': 'callout', 'callout': {
        'icon': {'type': 'emoji', 'emoji': '🗺️'}, 'color': 'gray_background',
        'rich_text': rich(f'Read-only map of ATLAS ARCHON, built from GitHub '
                          f'(commit {sha}, {stamp} Manila). Do not edit here: '
                          f'changes are made in GitHub and this page updates by itself.')}},
           {'object': 'block', 'type': 'paragraph', 'paragraph': {'rich_text': rich(p['intro'])}}]
    for heading, text in p['trees']:
        out.append({'object': 'block', 'type': 'heading_3',
                    'heading_3': {'rich_text': rich(heading)}})
        out.append({'object': 'block', 'type': 'code',
                    'code': {'language': 'plain text', 'rich_text': rich(text)}})
    return out


def children(api, block_id):
    out, cursor = [], None
    while True:
        q = f'/blocks/{block_id}/children?page_size=100' + (f'&start_cursor={cursor}' if cursor else '')
        r = api.call('GET', q)
        out += r.get('results', [])
        if not r.get('has_more'):
            return out
        cursor = r.get('next_cursor')


def sync(pages, api, root_id):
    sha = commit()
    stamp = datetime.now(MANILA).strftime('%Y-%m-%d %H:%M')
    ids = {'home': root_id}
    for p in pages:
        if p['key'] != 'home':
            parent = ids[p['parent']]
            found = [b['id'] for b in children(api, parent)
                     if b['type'] == 'child_page' and b['child_page']['title'] == p['title']]
            if found:
                ids[p['key']] = found[0]
            else:
                new = api.call('POST', '/pages', {
                    'parent': {'page_id': parent}, 'icon': {'type': 'emoji', 'emoji': p['icon']},
                    'properties': {'title': {'title': rich(p['title'])}}})
                ids[p['key']] = new['id']
        pid = ids[p['key']]
        for b in children(api, pid):
            if b['type'] not in ('child_page', 'child_database'):
                api.call('DELETE', f"/blocks/{b['id']}")
        new_blocks = blocks_for(p, sha, stamp)
        for i in range(0, len(new_blocks), 90):
            api.call('PATCH', f'/blocks/{pid}/children', {'children': new_blocks[i:i + 90]})
        print('updated', p['title'])
    print(f'Notion map updated: {len(pages)} pages from commit {sha}.')


def main():
    pages = build()
    if '--preview' in sys.argv:
        for p in pages:
            print(f"\n=== {p['title']} (under {p['parent']}) ===\n{p['intro']}")
            for h, t in p['trees']:
                print(f'\n## {h}\n{t}')
        return
    if '--json' in sys.argv:
        print(json.dumps({'sha': commit(), 'pages': pages,
                          'blocks': {p['key']: blocks_for(p, commit(), datetime.now(MANILA).strftime('%Y-%m-%d %H:%M'))
                                     for p in pages}}))
        return
    token = os.environ.get('NOTION_TOKEN', '').strip()
    if not token:
        print('Notion map skipped: the NOTION_TOKEN secret is not set (see 2-cerebellum/scripts/README).')
        return
    sync(pages, Notion(token), os.environ.get('NOTION_MAP_ROOT', '').strip() or MAP_ROOT_DEFAULT)


if __name__ == '__main__':
    main()
