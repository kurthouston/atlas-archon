"""ATLAS ARCHON system map for Notion (Kurt's request, 2026-12-24).

Builds a read-only map of this GitHub repository as hierarchy trees and
writes it to Notion. Notion is no longer a working ATLAS ARCHON system:
it only explains the GitHub version, like a map. GitHub is the source;
nobody edits the map by hand.

Runs automatically on every change to main (.github/workflows/
notion-map.yml). It needs the repository secret NOTION_TOKEN (a Notion
integration key with access to the map's root page). Without it, it
stops with an error on GitHub (red), so a missing key is seen.

    python 2-cerebellum/scripts/notion_map.py            # sync to Notion
    python 2-cerebellum/scripts/notion_map.py --preview  # print the map
    python 2-cerebellum/scripts/notion_map.py --check    # fail if anything is missing

FULL MAP (Kurt, 2026-12-31 14:59: "I need the map in notion to be in full
and auto update for any and all changes in atlas archon github"): the
"Every file" page lists every file of this repository inside its brain
part, the lists on each part page are read from the folders, and the flow,
Hard Rules, pass marks and commands are read from the master text. --check
runs on every pull request and fails when a file, runtime, tool, recipe or
Conductor section would be missing from the map.

PROVEN (Kurt, 2026-12-31 22:05: "updated by the atlas archon github in full auto
everytime the atlas archon github has any form of changes"): after writing, every
page is read back from Notion and must show the GitHub text, or the update is tried
again; a failure turns the job red and opens a ticket. A page with no new text only
gets a new date in its grey box, so an update is quicker.

    python 2-cerebellum/scripts/notion_map.py --selftest

Safety: it only writes inside the root page; it never deletes a page
(child pages and databases are never removed); it only replaces the
text blocks of the map pages it owns.
"""
import ast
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
        stored = re.search(r' - in recall/(r\d-[a-z-]+)\.txt', m.group(2))  # opened only when needed (P1.13)
        name = nice(m.group(2)[:stored.start()] if stored else m.group(2))
        out.append(f'{m.group(1)} {name}' + (f' (opened when needed: {stored.group(1)})' if stored else ''))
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
    """Main field runtimes, each followed by its sub-field runtimes (SUB-FIELD RULE), then system."""
    def rec(card, group, parent=None, kind=None):
        title, f = record(card)
        name = f.get('Name', title).split(' — ')[0]
        english = plain(f.get('English Name', ''))
        return {'group': group, 'folder': os.path.dirname(card), 'parent': parent, 'kind': kind,
                'name': name, 'full': f.get('Name', title), 'f': f, 'english': english,
                'label': f'{name} — {english}' if english else name}
    out = []
    base = os.path.join(ROOT, '1-cerebrum/runtimes')
    for card in sorted(glob.glob(os.path.join(base, 'field', '*', 'README.md'))):
        main = rec(card, 'field')
        out.append(main)
        for folder, kind in (('subfields', 'real-world'), ('discovered', 'discovered')):
            for sub in sorted(glob.glob(os.path.join(os.path.dirname(card), folder, '*', 'README.md'))):
                out.append(rec(sub, 'subfield', main['name'], kind))
    for card in sorted(glob.glob(os.path.join(base, 'system', '*', 'README.md'))):
        out.append(rec(card, 'system'))
    return out


# A linked system lives in its own repository; its page here is only the door to
# it, and must say so (Kurt, 2027-01-01 20:49: two HELIOS pages are confusing).
LINKED = {'HELIOS Link 1.0': ('ATLAS HELIOS', 'ATLAS HELIOS MAP',
                              'https://www.notion.so/4486534054ea81a69672e7b7e2572003')}


def door(r):
    """Title, intro, which-is-which tree and link for the page of a linked system."""
    if r['name'] not in LINKED:
        return None
    system, home, url = LINKED[r['name']]
    m = re.search(r'APPROVED VERSION: (.+?), commit', read(os.path.relpath(r['folder'], ROOT) + '/part-1-cerebrum.txt'), re.S)
    return {'title': f"Door to {system.replace('ATLAS ', '')} ({r['name']})",
            'intro': f'THIS IS ONLY THE DOOR, not {system} itself. The real {system} has its own page: {home}.',
            'tree': tree('WHICH PAGE IS WHICH?', [
                ('This page: the door', [f'How ATLAS ARCHON opens {system}', f'It opens: {m.group(1)}, the version Kurt approved']),
                (f'{home}: the real one', ['Everything inside, always the newest version'])]),
            'link': (f'Open the real one: {home}', url)}


def popular(r):
    return [x.strip()[:1].upper() + x.strip()[1:] for x in plain(r['f'].get('Popular Fields', '')).split(';') if x.strip()]


def tools_by_parent():
    out = {}
    for p in sorted(glob.glob(os.path.join(ROOT, '9-hippocampus/tools/*.md'))):
        _, f = record(p)
        parent = plain(f.get('Parent Runtime', '')) or 'No parent'
        out.setdefault(parent, []).append(f"{f.get('Tool ID', '')} {f.get('Tool Name', '')}")
    return out


# ---------------------------------------------------------------- the full file list
# Where each folder belongs in the brain. A new top folder must be added
# here, or --check fails (so nothing new can be left off the map).
PLACES = [('1-cerebrum/4-frontal-lobe/', '4'), ('1-cerebrum/5-parietal-lobe/', '5'),
          ('1-cerebrum/6-temporal-lobe/', '6'), ('1-cerebrum/7-occipital-lobe/', '7'),
          ('1-cerebrum/', '1'), ('2-cerebellum/', '2'), ('3-brain-stem/', '3'),
          ('8-hypothalamus/', '8'), ('9-hippocampus/', '9')]


def tracked():
    """Every file of the repository, as git knows it."""
    r = subprocess.run(['git', 'ls-files', '-z'], cwd=ROOT, capture_output=True)
    names = [x for x in r.stdout.decode('utf-8').split('\0') if x]
    if r.returncode or not names:
        raise SystemExit('Notion map: git could not list the files')
    return sorted(names)


def place(rel):
    """The brain part number of a file; 'front' for the front door files."""
    if '/' not in rel or rel.startswith('.github/'):
        return 'front'
    return next((n for start, n in PLACES if rel.startswith(start)), None)


def describe(rel):
    """One plain line about a file, taken from the file itself."""
    text = read(rel)
    ext = rel.rsplit('.', 1)[-1]
    if ext == 'py':
        try:
            doc = ast.get_docstring(ast.parse(text)) or ''
        except SyntaxError:
            doc = ''
        return short(doc.split('\n\n')[0].replace('\n', ' '), 90)
    if ext == 'csv':
        n = max(0, len(text.splitlines()) - 1)
        return f'data table, {n} lines'
    if ext == 'json':
        return 'data written by a script'
    if ext == 'yml':
        m = re.search(r'^name: (.+)$', text, re.M)
        return short(m.group(1), 90) if m else 'GitHub settings'
    m = re.search(r'^PART \d OF \d - (.+)$', text, re.M)
    if m:
        return short(m.group(1).capitalize(), 90)
    m = re.search(r'^#{1,3} +(.+)$', text, re.M) if ext == 'md' else None
    if not m:
        m = re.search(r'^[#= -]*([A-Za-z][^\n]{5,})$', text, re.M)
    return short(re.sub(r'[*`]', '', m.group(1)), 90) if m else ''


def folder_tree(files, base=''):
    """Files as (folder, [children]) nodes, folders first, each with its description."""
    folders, here = {}, []
    for f in files:
        rest = f[len(base):]
        if '/' in rest:
            folders.setdefault(rest.split('/', 1)[0], []).append(f)
        else:
            d = describe(f)
            here.append(rest + (f' — {d}' if d else ''))
    return [(f'{k}/ ({len(v)} file{"s" if len(v) != 1 else ""})', folder_tree(v, base + k + '/'))
            for k, v in sorted(folders.items())] + here


def listing(folder, skip=()):
    """What is directly inside a folder now: sub-folders with counts, files with descriptions."""
    out, folders = [], {}
    for f in tracked():
        if not f.startswith(folder):
            continue
        rest = f[len(folder):]
        if '/' in rest:
            folders.setdefault(rest.split('/', 1)[0], []).append(f)
        else:
            d = describe(f)
            out.append(rest + (f' — {d}' if d else ''))
    dirs = []
    for k, v in sorted(folders.items()):
        if k in skip:
            continue
        d = describe(folder + k + '/README.md')
        dirs.append(f'{k}/ — {len(v)} file{"s" if len(v) != 1 else ""}' + (f': {d}' if d else ''))
    return dirs + out


def flow_steps():
    """The steps of a question, read from Conductor P1.5."""
    text = read('1-cerebrum/conductor/part-1-cerebrum.txt')
    if '\nP1.5 ORDER OF WORK' not in text:
        return []
    text = text.split('\nP1.5 ORDER OF WORK', 1)[-1].split('\nADAPTIVE PATHS', 1)[0]
    out = []
    for m in re.finditer(r'^ ?(\d+) ([A-Z][A-Z ]+): (.+(?:\n   +.+)*)', text, re.M):
        job = re.sub(r'\s*\((?:P\d[^)]*)\)', '', ' '.join(m.group(3).split()))
        out.append(f'{m.group(1)} {m.group(2).capitalize()}: {job}')
    return out


def hard_rules():
    text = read('1-cerebrum/conductor/part-1-cerebrum.txt')
    return [f'{m.group(1)} {m.group(2).strip().capitalize()}' for m in
            re.finditer(r'^P1\.0[A-Z]? HARD RULE (\d+) - ([A-Z][A-Z -]+)', text, re.M)]


def setting(name):
    m = re.search(r'^\| ' + re.escape(name) + r' \| ([^|]+?) \|', read('8-hypothalamus/AUTONOMY.md'), re.M)
    return plain(m.group(1)) if m else '?'


def command_list():
    text = read('1-cerebrum/conductor/commands.md')
    body = text.split('```')[1] if text.count('```') >= 2 else ''
    return [' '.join(x.split()) for x in re.findall(r'^\S.*(?:\n  .+)*', body, re.M)
            if not x.startswith('P1.10')]


def news(n=15):
    out = []
    for line in read('9-hippocampus/WHATS-NEW.md').splitlines():
        m = re.match(r'^\| (\d{4}-\d\d-\d\d) \| (.+) \|$', line)
        if m:
            out.append((m.group(1), [plain(m.group(2))]))
    return out[:n]


def old_schedules(rows):
    """Older items that state a challenge schedule and are not marked OLD."""
    says = [t for _, t in rows if re.search(r'hallenges[^.]*?(every \d+ days|every night|times a month)', t)]
    return [t for t in says[1:] if not re.match(r'(PARTLY )?OLD\b', t)]


def latest(n=6):
    """Newest merges in short words, without the note of who said yes."""
    out = []
    for m in merges(n):
        m = re.sub(r"\s*-\s*(Kurt|full auto).*?(?=\s\([0-9a-f]{7,}\)$)", '', m)
        out.append(re.sub(r"\((#\d+),[^()]*(\([^()]*\))?[^()]*\)", r'(\1)', m).replace('· Merge ', '· '))
    return out


def live():
    """Open tickets and pull requests: counts only, because anyone may write a title."""
    token, repo = os.environ.get('GITHUB_TOKEN', '').strip(), os.environ.get('GITHUB_REPOSITORY', '').strip()
    if not token or not repo:
        return []
    items, page = [], 1
    try:
        while page <= 10:
            req = urllib.request.Request(
                f'https://api.github.com/repos/{repo}/issues?state=open&per_page=100&page={page}',
                headers={'Authorization': 'Bearer ' + token, 'Accept': 'application/vnd.github+json'})
            with urllib.request.urlopen(req, timeout=60) as r:
                got = json.loads(r.read())
            items += got
            if len(got) < 100:
                break
            page += 1
    except (OSError, ValueError) as e:
        print('open tickets not read:', e, file=sys.stderr)
        return []
    prs = [i for i in items if 'pull_request' in i]
    issues = [i for i in items if 'pull_request' not in i]

    def with_label(name):
        return sum(1 for i in issues if any(x.get('name') == name for x in i.get('labels', [])))
    return [f'Changes waiting to be merged: {len(prs)}'
            + (' (' + ', '.join(f"#{i['number']}" for i in prs[:20]) + ')' if prs else ''),
            f"Questions waiting for Kurt: {with_label('needs-kurt')}",
            f"New runtimes in the inbox: {with_label('inbox')}",
            f"Open routing-log tickets: {with_label('routing-log')}",
            f'All open tickets: {len(issues)}']


def merges(n=25):
    """The newest changes on the main line of history."""
    r = subprocess.run(['git', 'log', '--first-parent', f'-{n}', '--format=%cI%x09%h%x09%s'],
                       cwd=ROOT, capture_output=True, text=True)
    out = []
    for line in r.stdout.splitlines():
        when, sha, title = line.split('\t', 2)
        stamp = datetime.fromisoformat(when).astimezone(MANILA).strftime('%Y-%m-%d %H:%M')
        out.append(f'{stamp} · {title} ({sha})')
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


# ---------------------------------------------------------------- stories
def lc(s):
    s = plain(s).rstrip('. ')
    return s[:1].lower() + s[1:] if s[:2] != s[:2].upper() else s


def and_list(items):
    items = [i for i in items if i]
    return ', '.join(items[:-1]) + (' and ' if len(items) > 1 else '') + (items[-1] if items else '')


def part_story(n, defs, subs):
    """Short narrative for a brain part, from Kurt's BRAIN and RUNTIME lines."""
    num, name, word, _ = PARTS[int(n) - 1]
    brain, run = (lc(x) for x in defs.get(n, ('', '')))
    if brain.startswith('it '):
        brain = brain[3:]
    if run.startswith('it '):
        run = run[3:]
    elif run.split(' ')[0] in ('a', 'an', 'the'):
        run = 'is ' + run
    s = f'In the human brain, the {name.lower()} {brain}. In ATLAS ARCHON, it {run}.'.replace('?".', '?"')
    names = [x.split(':')[0][3:] for x in subs.get(n, [])]
    if names:
        s += f" Its sub-part{'s are' if len(names) > 1 else ' is'} the {and_list([x.lower() for x in names])}."
    return s


# ---------------------------------------------------------------- pages
def build():
    defs, subs = definitions(), subparts()
    rts = runtimes()
    tools = tools_by_parent()
    autonomy = read('8-hypothalamus/AUTONOMY.md')
    mode = re.search(r'^\| MODE \| (\w+) \|', autonomy, re.M)
    schedule = read('9-hippocampus/mli/schedule.md')
    when = re.search(r'^\| When \| (.+?) \|$', schedule, re.M)
    # counted like the health page: active lines only, not "came back" or retired ones
    lessons = [l for l in read('9-hippocampus/lessons.md').splitlines() if l.startswith('- 20')]
    approved = [l for l in lessons if '| APPROVED (' in l]
    auto = [l for l in lessons if '| AUTO-ADOPTED (' in l]
    promoted = [l for l in approved + auto if 'PROMOTED' in l]
    marks = (setting('Pass mark, everyday answers and tests'),
             setting('Pass mark, health, legal and money answers'))
    recipes = []
    for p in sorted(glob.glob(os.path.join(ROOT, '9-hippocampus/recipes/*.md'))):
        _, f = record(p)
        recipes.append((f.get('Recipe ID', ''), f.get('Recipe Name', ''),
                        plain(f.get('Lead Runtime', '')).split(' 3.')[0],
                        f.get('Recipe Status', '')))
    ntools = sum(len(v) for v in tools.values())
    pages = []

    def page(key, title, parent, intro, trees, icon='🧠', aliases=()):
        pages.append({'key': key, 'title': title, 'parent': parent, 'aliases': list(aliases),
                      'intro': intro, 'trees': trees, 'icon': icon})

    mains = [r for r in rts if r['group'] == 'field']
    subrts = [r for r in rts if r['group'] == 'subfield']
    systems = [r for r in rts if r['group'] == 'system']
    subs_of = {m['name']: [r for r in subrts if r['parent'] == m['name']] for m in mains}

    def desc(r):
        return r['label']
    rt_nodes = [('Main field runtimes (sub-fields inside)',
                 [(desc(m), [desc(s) + f" ({s['kind']} sub-field)" for s in subs_of[m['name']]]) for m in mains]),
                ('System runtimes', [desc(r) for r in systems])]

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
    steps = flow_steps()
    flow = tree('How a question flows through the brain (Conductor P1.5)', steps)
    rstat = {}
    for *_, st in recipes:
        rstat[st or 'No status'] = rstat.get(st or 'No status', 0) + 1
    rwords = and_list([f'{v} {k}' for k, v in sorted(rstat.items())])
    kernels = [f for f in tracked() if f.startswith('3-brain-stem/kernels/') and f.endswith('.yaml')]
    nfam = len(re.findall(r'^\| TF(?!99)\d\d ', read('1-cerebrum/4-frontal-lobe/tool-families.md'), re.M))
    numbers = tree('ATLAS ARCHON in numbers', [
        f'{len(rts)} runtimes + {len(kernels)} kernels', f'{ntools} tools ({nfam} shared families + field-only tools)',
        f'{len(recipes)} recipes ({rwords})',
        f'{len(approved) + len(auto)} active lessons: {len(approved)} approved, {len(auto)} self-adopted '
        f'({len(promoted)} of them are now learned checks)',
        f'{len(tracked())} files, all listed on the page "Every file"',
        f'Self-learning mode: {mode.group(1) if mode else "?"}',
        f'MLI challenges: {plain(when.group(1)) if when else "not scheduled"}'])
    page('home', 'ATLAS ARCHON', None,
         'A map of ATLAS ARCHON as it is in GitHub, drawn as trees. Open a part below '
         'to see inside it. This is a read-only explainer: ATLAS ARCHON itself lives '
         'and runs only in GitHub.', [
             ('Latest changes', tree('NEWEST FIRST (Manila time)', latest()),
              'What changed in GitHub most recently. This page updates by itself after every change, '
              'and each update is read back from Notion to prove it arrived. The page "What\'s new" '
              'explains the changes in plain words.'),
             ('Challenge schedule now', tree('MLI CHALLENGES', [
                 plain(when.group(1)).split(' (Kurt')[0] if when else 'not scheduled']),
              'This is the live schedule. Older ones on "What\'s new" are marked OLD.'),
             ('The brain', home,
              f'ATLAS ARCHON is one big brain holding {len(rts)} small brains, the runtimes. '
              'The cerebrum does the thinking and holds the four lobes. The cerebellum checks '
              'quality, the brain stem keeps safety always on, the hypothalamus keeps effort '
              'and tone in range, and the hippocampus remembers and learns.'),
             ('How it works', flow,
              f'Every question takes the same {len(steps)} steps: safety first, then reading and '
              'understanding the input, recalling lessons, planning the effort, choosing the '
              'runtimes, doing the work, checking it, shaping one answer, a last safety check, '
              'and finally logging what was learned.'),
             ('At a glance', numbers,
              f'Today the library holds {len(rts)} runtimes, {ntools} tools and {len(recipes)} '
              f'recipes ({rwords}). It keeps {len(approved)} approved lessons and {len(auto)} it '
              f'adopted on its own. Self-learning is set to {mode.group(1) if mode else "unknown"}'
              + (f', and MLI challenges run {lc(when.group(1)).split(": on ")[0]}.' if when else '.'))])

    # Cerebrum and its lobes
    cer = tree('1 CEREBRUM — 1-cerebrum/', [
        ('conductor/ (START HERE)', listing('1-cerebrum/conductor/')),
        ('runtimes/', [('field/ — main fields', [
            (os.path.basename(m['folder']) + '/ — ' + m['name'],
             [(fo + '/', [os.path.basename(s['folder']) + '/ — ' + s['name']
                          for s in subs_of[m['name']] if s['kind'] == kd])
              for fo, kd in (('subfields', 'real-world'), ('discovered', 'discovered'))
              if any(s['kind'] == kd for s in subs_of[m['name']])])
            for m in mains]),
            ('system/', [os.path.basename(r['folder']) + '/ — ' + r['name'] for r in systems]),
            *[x for x in listing('1-cerebrum/runtimes/', skip=('field', 'system'))]]),
        ('4-frontal-lobe/', listing('1-cerebrum/4-frontal-lobe/')),
        ('5-parietal-lobe/', ['inbox for new runtimes (GitHub Issues)'] + listing('1-cerebrum/5-parietal-lobe/')),
        ('6-temporal-lobe/', listing('1-cerebrum/6-temporal-lobe/')),
        ('7-occipital-lobe/', listing('1-cerebrum/7-occipital-lobe/'))])
    page('p1', '1 · Cerebrum — thinking', 'home',
         'The thinking part. It hosts the Conductor and every runtime, and holds the four lobes.',
         [('What it is', tree('1 CEREBRUM', part_node('1', defs, subs)[1]), part_story('1', defs, subs)),
          ('What lives here', cer,
           f'The cerebrum folder holds the Conductor (START HERE), all {len(rts)} runtimes '
           'sorted by main field of study, with each sub-field runtime inside its main field, '
           'plus the system runtimes and the files of the four lobes.')])
    page('conductor', 'Conductor — START HERE', 'p1',
         'The big brain: nine parts, read in order, that decide how every question is handled.',
         [(f'Part {n} — {name}', tree(f'PART {n} {name.upper()} ({word})',
                                      conductor_sections(n, slug) or ['(no sections)']),
           f'Part {n} is the Conductor\'s {name.lower()}. '
           + part_story(n, defs, {}).split('. ', 1)[1].replace('In ATLAS ARCHON, it', 'It', 1)
           + f' It is written in {len(conductor_sections(n, slug))} sections.')
          for n, name, word, slug in PARTS])
    page('runtimes', 'Runtimes — the small brains', 'p1',
         'Every runtime filed in ATLAS ARCHON. Each is built in the same nine brain parts.',
         [('All runtimes', tree(f'{len(rts)} RUNTIMES', [
             ('Main fields of study', [
                 (m['label'], [f"Name means: {plain(m['f'].get('Name Meaning', ''))}",
                              f"ID {m['f'].get('Runtime ID', '')} · {m['f'].get('Status', '')}",
                              ('Popular fields', popular(m) or ['—'])] +
                  [(f'{kd.capitalize()} sub-field runtimes',
                    [(s['label'], [plain(s['f'].get('Field Level', '')),
                                   f"Name means: {plain(s['f'].get('Name Meaning', ''))}"])
                     for s in subs_of[m['name']] if s['kind'] == kd])
                   for kd in ('real-world', 'discovered') if any(s['kind'] == kd for s in subs_of[m['name']])])
                 for m in mains]),
             ('System', [(r['label'], [f"Name means: {plain(r['f'].get('Name Meaning', ''))}",
                                       f"ID {r['f'].get('Runtime ID', '')} · {r['f'].get('Status', '')}"])
                         for r in systems])]),
           f'ATLAS ARCHON has {len(rts)} runtimes: {len(mains)} main field runtimes that cover '
           'every area of study and work, '
           + (f"{len(subrts)} sub-field runtime{'s' if len(subrts) != 1 else ''} filed under "
              f"{'their' if len(subrts) != 1 else 'its'} main field "
              f"({and_list([s['name'] + ' under ' + s['parent'] + ', ' + s['kind'] for s in subrts])}), "
              if subrts else '')
           + f"and {len(systems)} system runtime{'s' if len(systems) != 1 else ''} that trains and "
           'tests the brain itself. Each runtime is listed by its main name first, then its plain '
           'English name and what the main name means. The popular fields under each one show what '
           'it covers. '
           'Each runtime has its own page; a sub-field page sits inside its main field page.')])
    for r in rts:
        f = r['f']
        rt_tools = tools.get(r['full'].split(' — ')[0], []) or \
            [t for k, v in tools.items() if k.startswith(r['name']) for t in v]
        parts_tree = tree(r['name'].upper(), [
            (f'PART {n} {name.upper()} ({word})', runtime_sections(r['folder'], n, slug) or ['(see file)'])
            for n, name, word, slug in PARTS])
        about = tree(r['label'], [
            ('Name means', [plain(f.get('Name Meaning', '')) or '—']),
            ('What it does', [plain(f.get('Purpose', ''))]),
            ('Use it for', [plain(f.get('Use When', ''))]),
            ('Not for', [plain(f.get('Do NOT Use When', ''))]),
            ('Hands off to', [x.strip() for x in plain(f.get('Hands Off To', '')).split(';') if x.strip()] or ['—']),
            ('Works with others', [plain(f.get('Compatibility', ''))]),
            (f'Tools ({len(rt_tools)})', rt_tools or ['—'])] +
            ([('Popular fields of study', popular(r))] if popular(r) else []) +
            [(f'{kd.capitalize()} sub-field runtimes',
              [s['name'] for s in subs_of.get(r['name'], []) if s['kind'] == kd])
             for kd in ('real-world', 'discovered') if any(s['kind'] == kd for s in subs_of.get(r['name'], []))] +
            ([('Main field', [f"{r['parent']} — {plain(f.get('Field Level', ''))}"])]
             if r['group'] == 'subfield' else []))
        hands = list(dict.fromkeys(re.findall(r'ATLAS [A-Z]+|Dr\. Meridian|Dr\. Nexus|MoMus KhaN|Ad Astra CS|HELIOS Link',
                                                plain(f.get('Hands Off To', '')))))
        nsec = sum(len(runtime_sections(r['folder'], n, slug)) for n, _, _, slug in PARTS)
        about_story = ((f"{r['name']} is a {r['kind']} sub-field runtime under {r['parent']}. Its field is "
                        f"{plain(f.get('Field Level', '')).split(': ', 1)[-1]}. ")
                       if r['group'] == 'subfield' else '') + (f"{r['name']} is the \"{r['english'] or 'runtime'}\" runtime"
                       + (f"; its name means {lc(f.get('Name Meaning', ''))}" if f.get('Name Meaning') else '')
                       + f". Use it for {lc(f.get('Short Description', ''))}. "
                       f"It has {len(rt_tools)} tools of its own" +
                       ((f", and it passes work outside its field to {and_list(hands)}" if len(hands) <= 4 else
                         f", and it passes work outside its field to {', '.join(hands[:4])} and others") if hands else '') +
                       '. It works with every other runtime under the shared safety scale and lead rules.'
                       + (f" Popular fields it covers include {and_list([lc(x) for x in popular(r)[:4]])}."
                          if popular(r) else '')
                       + (f" Its sub-field runtime{'s are' if len(subs_of[r['name']]) > 1 else ' is'} "
                          f"{and_list([s['name'] + ' (' + s['kind'] + ')' for s in subs_of[r['name']]])}."
                          if subs_of.get(r['name']) else ''))
        parts_story = (f"Like every runtime, {r['name']} is built in the same nine brain parts, "
                       f"{nsec} sections in all. The tree shows what each part holds, from its "
                       'thinking (part 1) to its memory (part 9).')
        d = door(r)
        page('rt-' + r['name'], d['title'] if d else r['label'],
             'rt-' + r['parent'] if r['group'] == 'subfield' else 'runtimes',
             d['intro'] if d else short(f.get('Purpose', ''), 300),
             ([('Which page is which?', d['tree'])] if d else []) + [
                 ('About the door' if d else 'About', about, about_story),
                 ('The nine parts of the door (not of the real system)' if d else 'Inside its nine parts',
                  parts_tree, parts_story)],
             icon='🚪' if d else '🧩', aliases=[r['name'], r['label'], f"{r['english']} — {r['name']}"])
        if d:
            pages[-1]['link'] = d['link']
    for n in ('4', '5', '6', '7'):
        num, name, word, slug = PARTS[int(n) - 1]
        folder = next(d for d, k in PLACES if k == n)
        extra = [('Files', listing(folder))]
        if n == '5':
            extra.insert(0, ('Inbox', ['GitHub Issues → New runtime (label inbox)']))
        page('p' + n, f'{num} · {name} — {word}', 'p1', f'Inside the cerebrum. {defs.get(n, ("", ""))[1]}',
             [('What it is', tree(f'{num} {name.upper()}', part_node(n, defs, subs, extra)[1]),
               part_story(n, defs, subs))])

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
         [(f'{k.title()} ({len(v)})', tree(k, v), {
             'OVERLAPPING': f'{len(v)} pairs cover some of the same ground. They never clash: '
                            'the lead rule decides which one answers first, and the other adds its part.',
             'CONDITIONALLY COMPATIBLE': f'{len(v)} pairs work well together on one condition: the right '
                                         'one leads, and both follow the shared safety scale.',
             'COMPATIBLE': f'{len(v)} pairs fit together freely, with no special rules.'}[k])
          for k, v in sorted(groups.items(),
                             key=lambda x: ['OVERLAPPING', 'CONDITIONALLY COMPATIBLE', 'COMPATIBLE'].index(x[0]))])
    tf = read('1-cerebrum/4-frontal-lobe/tool-families.md')
    fam = []
    for line in tf.splitlines():
        c = [x.strip() for x in line.strip().strip('|').split('|')]
        if len(c) == 4 and re.match(r'TF\d\d ', c[0]):
            fam.append((f'{c[0]} ({c[3]})', [c[1], ('Tools', [x.strip() for x in c[2].split(',')])]))
    page('tools', 'Tool families map', 'p4',
         'The tools grouped by job. In each answer one tool per family leads; safety tools are never merged.',
         [('Tool families', tree(f'{ntools} TOOLS', fam),
           f'The {ntools} tools are grouped by the job they do, in {len(fam)} families. When several '
           'tools in one family could help, only one leads, so answers do not repeat themselves. '
           'Safety tools are never merged.')])

    # Other top-level parts
    page('p2', '2 · Cerebellum — balance', 'home', defs.get('2', ('', ''))[1],
         [('What it is', tree('2 CEREBELLUM', part_node('2', defs, subs, [
             ('Files', listing('2-cerebellum/'))])[1]),
           part_story('2', defs, subs) + ' Its files hold the quality gate, the self-learning '
           'tracker, the brain standard, the tests and the automatic checks.'),
          ('Quality gate and self-learning', tree('Every important answer', [
              ('Five hard gates', ['Safety', 'No made-up facts', 'Facts cited',
                                   'No rule broken', 'Every part answered']),
              f'Score of 100; pass at {marks[0]} ({marks[1]} for health, legal, money)',
              'Below the mark: fix and retry (up to 2 times)',
              ('Self-learning (' + (mode.group(1) if mode else '?') + ')',
               ['Spot repeated mistakes', 'Test a lesson blind',
                'Better: adopt it ("compat ok")', 'Worse: drop or undo'])]),
           'Every important answer must pass five hard gates and score at least ' + marks[0] + ' out of 100 '
           f'({marks[1]} for health, legal and money). If it falls short, it is fixed and retried up to '
           f'twice. Self-learning is set to {mode.group(1) if mode else "unknown"}: it spots repeated '
           'mistakes, tests a fix blind, and keeps it only if it does better and fits with everything else.')])
    house = re.findall(r'^\d+\. (.+)$', read('1-cerebrum/conductor/part-3-brain-stem.txt')
                       .split('P3.8 HOUSE RULES', 1)[-1].split('P3.9', 1)[0], re.M)
    page('p3', '3 · Brain stem — breathing', 'home', defs.get('3', ('', ''))[1],
         [('What it is', tree('3 BRAIN STEM', part_node('3', defs, subs, [
             ('Files', listing('3-brain-stem/'))])[1]),
           part_story('3', defs, subs) + ' It also keeps the two always-on kernels and the health page.'),
          ('The rules that never bend', tree('RULES', [
              ('Hard Rules', hard_rules()),
              ('Common gate scale', ['GREEN', 'YELLOW', 'AMBER', 'RED', 'EMERGENCY']),
              ('House rules', [short(x, 70) for x in re.findall(
                  r'^\d+\. (.+)$', read('1-cerebrum/conductor/part-3-brain-stem.txt').split('P3.8 HOUSE RULES', 1)[-1]
                  .split('P3.9', 1)[0], re.M)])]),
           'These rules rank above everything else: ' + str(len(hard_rules())) + ' Hard Rules, one shared danger scale '
           f'from GREEN to EMERGENCY, and {len(house)} house rules that every answer must keep.')])
    page('p8', '8 · Hypothalamus — internal balance', 'home', defs.get('8', ('', ''))[1],
         [('What it is', tree('8 HYPOTHALAMUS', part_node('8', defs, subs, [
             ('Files', listing('8-hypothalamus/'))])[1]),
           part_story('8', defs, subs)),
          ('How to use', tree('HOW TO USE', [
              'Ask: "Atlas Archon, [your question]"',
              ('Opening menu', ['A Who decides', 'B Depth', 'C Approach', 'D Language',
                                'E Runtime choice', 'F Location']),
              ('Shortcuts', ['5 Recap', '6 Change runtimes', '7 Simpler', '8 Deeper',
                             '9 More practical', '0 Reopen menu']),
              ('MLI commands', ['MLI run now', 'MLI schedule [when] [time]',
                                'MLI pause / resume / stop', 'MLI status / history / report'])]),
           'Start any question with "Atlas Archon". The opening menu sets who decides, how deep '
           'to go, the approach, language, runtimes and place. Number shortcuts adjust an answer, '
           'and the MLI commands control the challenge runs.'),
          ('All commands', tree('COMMANDS', command_list()),
           'Every command ATLAS ARCHON understands, read from the Conductor.')])
    watch_real, watch_disc, dec_real, dec_disc = [], [], [], []
    for line in read('9-hippocampus/subfields/watch.md').splitlines():
        c = [x.strip() for x in line.strip().strip('|').split('|')]
        if len(c) == 8 and re.match(r'\d{4} ', c[0]):
            watch_real.append((f'{c[0]} — {c[6]}', [f'Under {c[1]}',
                                                    f'Demand {c[2]} Struggle {c[3]} Own rules {c[4]} Lasting {c[5]}',
                                                    c[7]]))
        elif len(c) == 10 and re.match(r'\d{4}$', c[1]):
            watch_disc.append((f'{c[0]} — {c[8]}', [f'Under {c[2]} (closest official field {c[1]})',
                                                    f'Demand {c[3]} Struggle {c[4]} Own rules {c[5]} '
                                                    f'Lasting {c[6]} Real {c[7]}', c[9]]))
    for line in read('9-hippocampus/subfields/decisions.md').splitlines():
        c = [x.strip() for x in line.strip().strip('|').split('|')]
        if len(c) >= 5 and re.match(r'\d{4}-', c[2]):
            if re.match(r'\d{4} ', c[0]):
                dec_real.append(f'{c[2]} {c[0]} under {c[1]}: {c[3]}')
            elif c[0].lower().startswith('discovered:'):
                dec_disc.append(f'{c[2]} {c[0].split(":", 1)[1].strip()} under {c[1]}: {c[3]}')
    watch_rows = watch_real + watch_disc
    page('p9', '9 · Hippocampus — memory formation', 'home', defs.get('9', ('', ''))[1],
         [('What it is', tree('9 HIPPOCAMPUS', part_node('9', defs, subs, [
             ('Files', listing('9-hippocampus/'))])[1]),
           part_story('9', defs, subs)),
          ('Lessons', tree(f'{len(approved) + len(auto)} ACTIVE LESSONS',
                           [short(l.split('|')[2], 80) for l in approved + auto] or ['none']),
           f'These are the {len(approved) + len(auto)} lessons ATLAS ARCHON has learned and keeps '
           f'using: {len(approved)} approved by Kurt and {len(auto)} adopted on its own.'),
          ('Recipes', tree(f'{len(recipes)} RECIPES',
                           [(f'{i} {n}', [f'Lead: {lead}', f'Status: {st}']) for i, n, lead, st in recipes]),
           f'Recipes are teams of runtimes for common kinds of question. There are {len(recipes)} '
           f'({rwords}). Each names the runtime that leads and how far it has been tested.'),
          ('Sub-field watch', tree('WHEN A NEW SUB-FIELD GROWS (P9.14)', [
              ('Two kinds, kept apart', ['Real-world: on the official list of fields of study',
                                         'Discovered: found by ATLAS ARCHON, not on the list']),
              ('Lights, all green', ['Demand: enough real questions in the field',
                                     'Struggle: the main runtime does worse there',
                                     'Own rules: answers need rules, tools or sources it lacks',
                                     'Lasting: all three held two periods in a row',
                                     'Real (discovered only): independent sources show it exists']),
              ('Then', ['Build it inside its main field (nine parts)',
                        'Test it blind against the main runtime',
                        'Show Kurt a map and a plain explanation',
                        'Ask Kurt yes or no; never merged without yes']),
              ('Real-world sub-fields', [('Watched now', watch_real or ['nothing to watch yet']),
                                         ('Decisions', dec_real or ['none yet'])]),
              ('Discovered sub-fields', [('Watched now', watch_disc or ['nothing to watch yet']),
                                         ('Decisions', dec_disc or ['none yet'])])]),
           f'There are two kinds of sub-field, kept apart: real-world ones that are on the official '
           f'list of fields of study, and discovered ones that ATLAS ARCHON notices itself. Either '
           f'kind gets its own runtime only when it has outgrown its main field: enough questions, '
           f'weaker results there, a need for its own rules, and all of that lasting; a discovered '
           f'one must also be proven real by independent sources. Right now {len(watch_rows)} field{"s are" if len(watch_rows) != 1 else " is"} '
           f'being watched and {sum("READY TO BUILD" in str(w) for w in watch_rows)} '
           f'{"is" if sum("READY TO BUILD" in str(w) for w in watch_rows) == 1 else "are"} ready to build.')])

    now_open = live()
    # Every file, and what changed (Kurt, 2026-12-31: the map in full)
    by_part = {}
    for f in tracked():
        by_part.setdefault(place(f), []).append(f)
    sections = []
    for n, name, word, _ in PARTS:
        fs = by_part.get(n, [])
        base = next(d for d, k in PLACES if k == n)
        sections.append((f'{n} · {name} ({len(fs)} files)', tree(f'{n} {name.upper()} — {base}', folder_tree(fs, base)),
                         f'Every file in the {name.lower()}, with a short line taken from the file itself.'))
    sections.append((f'Front door ({len(by_part.get("front", []))} files)',
                     tree('FRONT DOOR — the front page and GitHub settings', folder_tree(by_part.get('front', []))),
                     'The front page of the repository and the settings that run the automatic jobs.'))
    page('files', 'Every file', 'home',
         f'All {len(tracked())} files of ATLAS ARCHON, each inside its brain part. Nothing is left out: '
         'an automatic check stops any change that would leave a file off this page.', sections, icon='🗂️')
    page('news', "What's new", 'home', 'The newest changes in ATLAS ARCHON, newest first.',
         [('In plain words', tree("WHAT'S NEW", news()), 'The latest improvements, explained simply.'),
          ('Every merge', tree('NEWEST CHANGES IN GITHUB (Manila time)', merges()),
           'The latest changes added to the main version, straight from the GitHub history.')]
         + ([('Open now', tree('OPEN IN GITHUB', now_open),
              'What is waiting in GitHub at the time of this update.')] if now_open else []), icon='🆕')
    return pages


def check(pages):
    """Problems that would leave something off the map. Empty list = the map is full."""
    bad = []
    text = {p['key']: '\n'.join(t[1] for t in p['trees']) for p in pages}

    def flat(t):  # tree lines joined again, so wrapped names are found
        return re.sub(r'[\s│├└─]+', '', t)
    lost = [f for f in tracked() if place(f) is None]
    bad += [f'{f}: its folder has no brain part (add it to PLACES)' for f in lost]
    whole = flat(text['files'])
    counts = {}
    for f in tracked():
        if place(f) is not None:
            counts[flat(f.rsplit('/', 1)[-1])] = counts.get(flat(f.rsplit('/', 1)[-1]), 0) + 1
    for name, n in counts.items():
        if whole.count(name) < n:
            bad.append(f'{name}: not on the "Every file" page')
    cond = flat(text['conductor'])
    for n, name, _, slug in PARTS:
        secs = conductor_sections(n, slug)
        if not secs:
            bad.append(f'Conductor part {n}: no sections found')
        bad += [f'Conductor {x}: not on the map' for x in secs if flat(x) not in cond]
    rt = flat('\n'.join(v for k, v in text.items() if k.startswith('rt-')))
    known = [r['full'].split(' — ')[0] for r in runtimes()]
    for parent, items in tools_by_parent().items():
        bad += [f'tool {t}: parent "{parent}" has no page and the tool is on no page'
                for t in items if flat(t) not in rt and flat(t.split()[0]) not in flat(text['tools'])]
    for r in known:
        if not any(p['key'].startswith('rt-') and r.startswith(p['key'][3:]) for p in pages):
            bad.append(f'runtime {r}: no page')
    for p in sorted(glob.glob(os.path.join(ROOT, '9-hippocampus/recipes/*.md'))):
        rid = record(p)[1].get('Recipe ID', '')
        if not rid or flat(rid) not in flat(text['p9']):
            bad.append(f'recipe {os.path.basename(p)}: not on the map')
    numbers = [int(x.split()[0]) for x in flow_steps()]
    if len(numbers) < 10 or numbers != list(range(1, len(numbers) + 1)):
        bad.append('Conductor P1.5: the steps of a question could not be read')
    if len(hard_rules()) < 5:
        bad.append('Conductor P1.0: the Hard Rules could not be read')
    if not command_list():
        bad.append('commands.md: the commands could not be read')
    for t in old_schedules([(d, x[0]) for d, x in news(1000)]):
        bad.append(f"WHATS-NEW.md: an older challenge schedule is not marked OLD: {t[:60]}")
    for p in pages:  # Notion's own limits
        for h, t, *_ in p['trees']:
            if len(t) > 1900 * 100 or len(json.dumps(t)) > 450000:
                bad.append(f"{p['title']} / {h}: too long for one Notion block")
        if len({q['title'] for q in pages if q['parent'] == p['parent']}) != \
                len([q for q in pages if q['parent'] == p['parent']]):
            bad.append(f"two pages under {p['parent']} share a title")
    return sorted(set(bad))


# ---------------------------------------------------------------- notion
class Notion:
    pause = 1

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
                if e.code in (409, 429, 500, 502, 503, 504) and attempt < 4:
                    time.sleep(2 * (attempt + 1))
                    continue
                raise SystemExit(f'Notion error {e.code} on {method} {path}: {e.read()[:300]}')
            except (urllib.error.URLError, TimeoutError) as e:
                # reads and deletes are safe to repeat; a write may have landed, so the
                # run stops and the next one puts the page right
                if method in ('GET', 'DELETE') and attempt < 4:
                    time.sleep(2 * (attempt + 1))
                    continue
                raise SystemExit(f'Notion could not be reached on {method} {path}: {e}')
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
    if p.get('link'):
        out.append({'object': 'block', 'type': 'paragraph', 'paragraph': {'rich_text': [
            {'type': 'text', 'text': {'content': p['link'][0], 'link': {'url': p['link'][1]}}}]}})
    for heading, text, *story in p['trees']:
        out.append({'object': 'block', 'type': 'heading_3',
                    'heading_3': {'rich_text': rich(heading)}})
        if story and story[0]:
            out.append({'object': 'block', 'type': 'paragraph',
                        'paragraph': {'rich_text': rich(story[0])}})
        out.append({'object': 'block', 'type': 'code',
                    'code': {'language': 'plain text', 'rich_text': rich(text)}})
    return out


def batches(blocks, most=90, size=350000):
    """Groups of blocks small enough for one Notion request (500 KB limit)."""
    group, total = [], 0
    for b in blocks:
        n = len(json.dumps(b))
        if group and (len(group) >= most or total + n > size):
            yield group
            group, total = [], 0
        group.append(b)
        total += n
    if group:
        yield group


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
            kids = [b for b in children(api, parent) if b['type'] == 'child_page']
            found = [b['id'] for b in kids if b['child_page']['title'] == p['title']]
            old = [b['id'] for b in kids if b['child_page']['title'] in p.get('aliases', [])]
            if found:
                ids[p['key']] = found[0]
            elif old:  # an earlier title: rename it, never make a second page
                ids[p['key']] = old[0]
                api.call('PATCH', f'/pages/{old[0]}', {'icon': {'type': 'emoji', 'emoji': p['icon']},
                                                       'properties': {'title': {'title': rich(p['title'])}}})
            else:
                new = api.call('POST', '/pages', {
                    'parent': {'page_id': parent}, 'icon': {'type': 'emoji', 'emoji': p['icon']},
                    'properties': {'title': {'title': rich(p['title'])}}})
                ids[p['key']] = new['id']
    # pass 2: write the text only after every page exists, so the text
    # goes below all sub-pages and sub-pages stay side by side (Kurt,
    # 2026-12-24 22:35: "why is meridian and nexus not beside each other")
    count = {'written': 0, 'unchanged': 0}
    for p in pages:
        how = put_page(api, ids[p['key']], blocks_for(p, sha, stamp))
        count[how] += 1
        print(f"{how} and read back: {p['title']}")
    print(f"Notion map updated and proven: {len(pages)} pages from commit {sha} "
          f"({count['written']} rewritten, {count['unchanged']} had no new text).")


def face(block):
    """What a reader sees of a block: its kind and its text."""
    kind = block.get('type', '')
    text = ''.join(t.get('plain_text', t.get('text', {}).get('content', ''))
                   for t in block.get(kind, {}).get('rich_text', []))
    return kind, ' '.join(text.split())


def own_blocks(api, pid):
    return [b for b in children(api, pid) if b['type'] not in ('child_page', 'child_database')]


def put_page(api, pid, want, tries=3):
    """Write one page, then read it back from Notion. It counts only when Notion shows exactly this."""
    faces = [face(b) for b in want]
    how = 'unchanged'
    for n in range(tries):
        have = own_blocks(api, pid)
        got = [face(b) for b in have]
        if got[1:] == faces[1:] and got and got[0][0] == 'callout':
            if got[0] != faces[0]:   # same text, newer commit: only the grey box changes
                api.call('PATCH', f"/blocks/{have[0]['id']}", {'callout': {'rich_text': want[0]['callout']['rich_text']}})
        else:
            how = 'written'
            # the new text goes in first and the old text comes out after, so a
            # page is never left empty if a run stops half-way
            for group in batches(want):
                api.call('PATCH', f'/blocks/{pid}/children', {'children': group})
            for b in have:
                api.call('DELETE', f"/blocks/{b['id']}")
        for wait in (0, 2, 5):   # Notion may need a moment before it shows a write
            time.sleep(wait * api.pause)
            if [face(b) for b in own_blocks(api, pid)] == faces:
                return how
    raise SystemExit(f'Notion page {pid} does not show the GitHub text after {tries} tries')


def again(work, tries=3, pause=30):
    """The whole update is safe to repeat, so a failure is tried again at once."""
    for n in range(1, tries + 1):
        try:
            return work()
        except SystemExit as e:
            print(f'try {n} of {tries} failed: {e}', file=sys.stderr)
            if n == tries:
                raise
            time.sleep(pause * n)


class FakeNotion:
    """A small stand-in for Notion, for the self-test only."""
    pause = 0

    def __init__(self, lose=0):
        self.pages, self.n, self.lose, self.writes = {'root': []}, 0, lose, 0

    def call(self, method, path, body=None):
        part = path.split('?')[0].split('/')
        if method == 'GET':
            return {'results': [dict(b) for b in self.pages[part[2]]], 'has_more': False}
        self.writes += 1
        if method == 'POST':
            self.n += 1
            pid = f'p{self.n}'
            title = body['properties']['title']['title'][0]['text']['content']
            self.pages[body['parent']['page_id']].append({'id': pid, 'type': 'child_page', 'child_page': {'title': title}})
            self.pages[pid] = []
            return {'id': pid}
        if method == 'PATCH' and path.endswith('/children'):
            if self.lose:      # a write that Notion loses
                self.lose -= 1
                return {}
            for b in body['children']:
                self.n += 1
                self.pages[part[2]].append(dict(b, id=f'b{self.n}'))
            return {}
        for blocks in self.pages.values():
            for b in list(blocks):
                if b['id'] == part[2]:
                    if method == 'DELETE':
                        blocks.remove(b)
                    else:
                        b.update({'callout': dict(b['callout'], **body['callout'])})
        return {}


def selftest():
    n = 0
    want = lambda sha, text: blocks_for({'intro': 'hello', 'trees': [('Head', text, 'story')]}, sha, 'now')
    api = FakeNotion()
    assert put_page(api, 'root', want('a1', 'one')) == 'written' and len(api.pages['root']) == 5; n += 1
    before = api.writes
    assert put_page(api, 'root', want('a2', 'one')) == 'unchanged' and api.writes == before + 1; n += 1
    assert 'a2' in face(api.pages['root'][0])[1]; n += 1
    assert put_page(api, 'root', want('a3', 'two')) == 'written' and len(api.pages['root']) == 5; n += 1
    api.pages['root'].append(dict(want('x', 'y')[1], id='stray'))   # an old piece left behind
    assert put_page(api, 'root', want('a3', 'two')) == 'written' and len(api.pages['root']) == 5; n += 1
    lost = FakeNotion(lose=1)
    assert put_page(lost, 'root', want('a1', 'one')) == 'written' and len(lost.pages['root']) == 5; n += 1
    try:
        put_page(FakeNotion(lose=99), 'root', want('a1', 'one'))
        raise AssertionError('a page that never shows the text must fail')
    except SystemExit:
        n += 1
    seen = []

    def shaky():
        seen.append(1)
        if len(seen) < 3:
            raise SystemExit('down')
        return 'ok'
    assert again(shaky, pause=0) == 'ok' and len(seen) == 3; n += 1
    rows = [('2026-12-31', 'Challenges now run 3 times a month.'), ('2026-12-25', 'Challenges run every 5 days.')]
    assert len(old_schedules(rows)) == 1 and not old_schedules([rows[0], ('2026-12-25', 'OLD (now: 3 times a month): ' + rows[1][1])]); n += 1
    print(f'Notion map self-test passed ({n} cases).')


def main():
    if '--selftest' in sys.argv:
        selftest()
        return
    pages = build()
    problems = check(pages)
    if '--check' in sys.argv:
        for b in problems:
            print('MISSING FROM THE MAP:', b)
        if problems:
            raise SystemExit(1)
        print(f'Notion map is full: {len(tracked())} files on {len(pages)} pages.')
        return
    for b in problems:
        print('warning:', b, file=sys.stderr)
    if '--preview' in sys.argv:
        for p in pages:
            print(f"\n=== {p['title']} (under {p['parent']}) ===\n{p['intro']}")
            for h, t, *story in p['trees']:
                print(f'\n## {h}')
                if story and story[0]:
                    print(story[0])
                print(t)
        return
    if '--json' in sys.argv:
        print(json.dumps({'sha': commit(), 'pages': pages,
                          'blocks': {p['key']: blocks_for(p, commit(), datetime.now(MANILA).strftime('%Y-%m-%d %H:%M'))
                                     for p in pages}}))
        return
    token = os.environ.get('NOTION_TOKEN', '').strip()
    if not token:
        print('Notion map NOT updated: the NOTION_TOKEN secret is not set (see 2-cerebellum/scripts/README).')
        raise SystemExit(1 if os.environ.get('GITHUB_ACTIONS') else 0)
    root_id = os.environ.get('NOTION_MAP_ROOT', '').strip() or MAP_ROOT_DEFAULT
    again(lambda: sync(pages, Notion(token), root_id))


if __name__ == '__main__':
    main()
