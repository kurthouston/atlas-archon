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
   pull request labelled "kurt-approved-removal". The settings pages
   (AUTONOMY.md, GROWTH-SETPOINTS.md, quality-gate.md) lose no line and
   no pass mark falls or cap rises (Conductor P3.8 SETTINGS PAGES).
7. Compatibility (stage 8): every pair of filed runtimes has a row in
   1-cerebrum/4-frontal-lobe/compatibility-matrix.md, every runtime card
   has a Compatibility value from Conductor P4.7, and every runtime is
   named in the common gate scale (Conductor P1.6B).
8. Tool families (stage 8): every tool record has a Tool Family listed
   on 1-cerebrum/4-frontal-lobe/tool-families.md, and every tool named
   on that page exists.
9. Hard Rule 3, compatible by build (Conductor P1.0C): no filed runtime
   card says UNVERIFIED; every recipe uses filed runtimes and has a
   Compatibility Status that matches the pair labels of its runtimes;
   every AUTO-ADOPTED lesson ends with "compat ok".
12. Filing gate (P2.9): every runtime card has Brain Edition YES and
   Doctoral Capacity YES rows, and its parts state its doctoral depth.
11. Growth Engine (Hard Rule 5): rules G1-G13, every set point growth.py
   uses, the register, Hard Rule 5 and P4.14 in the Conductor.
10. Shared rules: every copy of a repeated rule line matches its master
   in 1-cerebrum/runtimes/SHARED-RULES.md (shared_rules.py).
13. Truth checks (P2.10): lessons counted both ways, a cause on every
   returned mistake, grader records, the locked test set (truth.py).
14. Lighter brain (P1.13): the load map and recall files lose nothing and
   no safety rule moves out (load_map.py); each setting says the same
   value everywhere (live_settings.py).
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


RT_GLOBS = ('field/*/', 'field/*/subfields/*/', 'field/*/discovered/*/', 'system/*/')  # SUB-FIELD RULE (P1.8)


def runtime_dirs():
    out = []
    for g in RT_GLOBS:
        out += [d.rstrip('/') for d in glob.glob(os.path.join(ROOT, '1-cerebrum', 'runtimes', g))
                if not d.rstrip('/').endswith(('/subfields', '/discovered'))]
    return sorted(out)


def folders():
    return [os.path.join(ROOT, '1-cerebrum', 'conductor')] + runtime_dirs()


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
            # live tests N08: an outline is not a part (smallest real part today is about 2 KB)
            if '/runtimes/' in f and (len(text.encode('utf-8')) < 1500
                                      or sum(1 for l in text.splitlines() if l.strip()) < 25):
                errors.append(f'{rel}/{os.path.basename(p)}: looks like an outline, not a full part (under 1,500 bytes or 25 lines)')
            heads = re.findall(rf'^(?:# ── )?P?{n}[._]\d+', text, re.M)  # numbered sections
            if '/runtimes/' in f and len(heads) < 3:
                errors.append(f'{rel}/{os.path.basename(p)}: under 3 numbered sections; outline?')
        if '/runtimes/' in f and not os.path.exists(os.path.join(f, 'README.md')):
            errors.append(f'{rel}: README.md (the runtime card) is missing')
        elif '/runtimes/' in f:
            card = open(os.path.join(f, 'README.md'), encoding='utf-8').read()
            for need in ('English Name', 'Name Meaning'):  # Kurt, 2026-12-24 16:12: plain English labels
                if not re.search(rf'^\| {need} \| \S', card, re.M):
                    errors.append(f'{rel}/README.md: {need} row missing (P9.8 PLAIN NAMES)')
            m = re.search(r'^\| Runtime ID \| (\S+)', card, re.M)  # live tests N08
            index = open(os.path.join(ROOT, '1-cerebrum/conductor/master-index.md'), encoding='utf-8').read()
            if not m:
                errors.append(f'{rel}/README.md: Runtime ID row missing')
            elif not re.search(rf'\| {re.escape(m.group(1))} \|', index):
                errors.append(f'{rel}: Runtime ID {m.group(1)} is not in the Master Index')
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
    removed, added, current, recall = [], set(), None, set()
    joined = {}  # added text per file, joined, so a re-wrapped line is not "lost" (live tests D13)
    for line in diff.splitlines():
        if line.startswith('+++ '):
            current = line[6:]
        elif not (current or '').endswith('.txt'):
            continue  # rule text lives in the .txt part files only
        elif line.startswith('-') and not line.startswith('---'):
            removed.append((current, line[1:]))
        elif line.startswith('+') and not line.startswith('+++'):
            added.add(' '.join(line[1:].split()))
            if current.startswith('1-cerebrum/conductor/recall/'):
                recall.add(' '.join(line[1:].split()))
            joined[current] = joined.get(current, '') + ' ' + ' '.join(line[1:].split())
            if len(line) - 1 > 72 and 'notion' not in line and 'collection' not in line \
                    and 'http' not in line:  # a web address cannot be wrapped (Dr. Nexus filing)
                errors.append(f'{current}: new line longer than 72 characters: {line[1:60]}...')
    for path, l in removed:
        s = ' '.join(l.split())
        bare = re.sub(r'\(?\bP\d+\.\d+[A-Z]?\b\)?', '', s)  # section refs are not versions (live tests)
        if len(s) < 4 or set(s) <= set('=-') or VERSIONISH.search(bare) or s in added:
            continue
        if s in joined.get(path, ''):  # same words, only re-wrapped
            continue
        errors.append(f'{path}: rule line removed: {s[:70]}')
    # P1.13 item 5: a rule leaves the always-read Parts only with Kurt's yes
    moved = [l for p, l in removed if p.startswith('1-cerebrum/conductor/part-')
             and len(l.split()) > 2 and ' '.join(l.split()) in recall]
    if moved:
        errors.append(f'{len(moved)} rule lines moved out of the always-read Conductor into recall files: '
                      'needs Kurt\'s label kurt-approved-removal (Conductor P1.13)')



LABELS = ('COMPATIBLE', 'CONDITIONALLY COMPATIBLE', 'OVERLAPPING',
          'CONFLICTING', 'DEPENDENCY BLOCKED', 'UNVERIFIED')


def compatibility():
    cards = {}
    for d in runtime_dirs():
        group, name = os.path.relpath(os.path.dirname(d), os.path.join(ROOT, '1-cerebrum', 'runtimes')), os.path.basename(d)
        card = os.path.join(d, 'README.md')
        if True:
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
        # name without version, without the ATLAS family prefix (live tests D13)
        key = re.sub(r'\s+\d.*$', '', short)
        key = key[len('ATLAS '):] if key.startswith('ATLAS ') else key
        card = ''
        for d in runtime_dirs():
            p = os.path.join(d, 'README.md')
            if os.path.exists(p) and f'| Name | {short}' in open(p, encoding='utf-8').read():
                card = open(p, encoding='utf-8').read()
        # a filed runtime may instead state how its levels read in its card ("Gate Levels" row)
        if key not in block and not re.search(r'^\| Gate Levels \| \S', card, re.M):
            errors.append(f'common gate scale (P1.6B): {short} is not named, and its card has no Gate Levels row')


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


def compatible_by_build():
    cards, labels = {}, {}
    for p in [os.path.join(d, 'README.md') for d in runtime_dirs()
              if os.path.exists(os.path.join(d, 'README.md'))]:
        text = open(p, encoding='utf-8').read()
        name = re.search(r'^\| Name \| (.+?) \|$', text, re.M)
        comp = re.search(r'^\| Compatibility \| (.+?) \|$', text, re.M)
        if name:
            cards[name.group(1).split(' — ')[0]] = p
        if comp and comp.group(1).startswith('UNVERIFIED'):
            errors.append(f'{os.path.relpath(p, ROOT)}: filed runtime is UNVERIFIED (Hard Rule 3)')
    mpath = os.path.join(ROOT, '1-cerebrum', '4-frontal-lobe', 'compatibility-matrix.md')
    if os.path.exists(mpath):
        for line in open(mpath, encoding='utf-8'):
            cells = [c.strip() for c in line.strip().strip('|').split('|')]
            if len(cells) >= 3 and cells[2] in LABELS:
                labels[frozenset(cells[:2])] = cells[2]
    for p in sorted(glob.glob(os.path.join(ROOT, '9-hippocampus', 'recipes', '*.md'))):
        text = open(p, encoding='utf-8').read()
        used = []
        for field in ('Lead Runtime', 'Support Runtimes'):
            m = re.search(rf'^\| {field} \| (.*) \|$', text, re.M)
            if m:
                used += re.findall(r'\[([^\]]+)\]', m.group(1))
        name = os.path.basename(p)
        for u in used:
            if u not in cards:
                errors.append(f'recipes/{name}: {u} is not a filed runtime (Hard Rule 3)')
        status = re.search(r'^\| Compatibility Status \| (.+?) \|$', text, re.M)
        status = status.group(1) if status else ''
        if not status.startswith(LABELS) or status.startswith('UNVERIFIED'):
            errors.append(f'recipes/{name}: Compatibility Status missing or UNVERIFIED (Hard Rule 3)')
            continue
        used = [u for u in dict.fromkeys(used) if u in cards]
        pairs = [labels.get(frozenset((a, b))) for i, a in enumerate(used) for b in used[i + 1:]]
        if any(x in ('OVERLAPPING', 'CONDITIONALLY COMPATIBLE') for x in pairs) and \
                not status.startswith('CONDITIONALLY COMPATIBLE'):
            errors.append(f'recipes/{name}: status does not match its pair labels (Hard Rule 3)')
    lessons = os.path.join(ROOT, '9-hippocampus', 'lessons.md')
    if os.path.exists(lessons):
        for line in open(lessons, encoding='utf-8'):
            if line.startswith('- ') and '| AUTO-ADOPTED' in line and 'compat ok' not in line:
                errors.append(f'lessons.md: AUTO-ADOPTED lesson without "compat ok": {line[2:60]}')
    # LEARN EVERY RUN (Kurt, 2026-12-25): every MLI results row has a learning result.
    results = os.path.join(ROOT, '9-hippocampus', 'mli', 'results.md')
    if os.path.exists(results):
        head = None
        for line in open(results, encoding='utf-8'):
            if not line.startswith('|'):
                continue
            cells = [c.strip() for c in line.strip().strip('|').split('|')]
            if cells[0] == 'Run':
                head = cells
                if 'Learning' not in head:
                    errors.append('mli/results.md: no Learning column (LEARN EVERY RUN)')
                    break
                if 'Size' not in head:
                    errors.append('mli/results.md: no Size column (ATLAS MLI 6.2A)')
                continue
            if head and 'Size' in head and re.match(r'\d+$', cells[0]) and cells[-1] not in ('FULL', 'HALF'):
                errors.append(f'mli/results.md: run {cells[0]} has no Size, FULL or HALF (ATLAS MLI 6.2A)')
            if head is None or set(cells[0]) <= set('- '):
                continue
            cell = cells[head.index('Learning')] if len(cells) == len(head) else ''
            if not re.match(r'(ADOPTED|NO GAIN|HELD:|NOTHING TO LEARN)', cell):
                errors.append(f'mli/results.md: run {cells[0]} has no learning result (LEARN EVERY RUN)')


def subfield_rule():
    """SUB-FIELD RULE (Kurt, 2026-12-24): sub-fields live under their main field."""
    base = os.path.join(ROOT, '1-cerebrum', 'runtimes')
    for name in sorted(os.listdir(base)):
        if os.path.isdir(os.path.join(base, name)) and name not in ('field', 'system'):
            errors.append(f'runtimes/{name}/: not allowed; put a runtime in field/<main>/, '
                          'field/<main>/subfields/<name>/, field/<main>/discovered/<name>/ '
                          'or system/ (SUB-FIELD RULE)')

    def row(text, field):
        m = re.search(rf'^\| {field} \| (.+?) \|$', text, re.M)
        return m.group(1) if m else ''
    for main in sorted(glob.glob(os.path.join(base, 'field', '*', 'README.md'))):
        mt = open(main, encoding='utf-8').read()
        mname = row(mt, 'Name').split(' — ')[0]
        rel = os.path.relpath(main, ROOT)
        if not row(mt, 'Popular Fields'):
            errors.append(f'{rel}: Popular Fields row missing (P1.8 POPULAR FIELDS)')
        kinds = (('subfields', 'Real-world sub-field', 'Real-world Sub-fields'),
                 ('discovered', 'Discovered sub-field', 'Discovered Sub-fields'))
        for folder, level, listing in kinds:  # two kinds, kept apart (Kurt, 2026-12-24 15:43)
            for sub in sorted(glob.glob(os.path.join(os.path.dirname(main), folder, '*', 'README.md'))):
                st = open(sub, encoding='utf-8').read()
                sname = row(st, 'Name').split(' — ')[0]
                srel = os.path.relpath(sub, ROOT)
                if mname not in row(st, 'Parent Runtime'):
                    errors.append(f'{srel}: Parent Runtime must name {mname} (SUB-FIELD RULE)')
                if not row(st, 'Field Level').startswith(level):
                    errors.append(f'{srel}: Field Level row must start with "{level}" (SUB-FIELD RULE)')
                if sname not in row(mt, listing):
                    errors.append(f'{rel}: {listing} must list {sname} (SUB-FIELD RULE)')


def lessons_for_expansion():
    """LESSONS FOR EXPANSION (Conductor P9.15; Kurt 2026-12-25, full auto)."""
    tagf = os.path.join(ROOT, '9-hippocampus', 'lesson-tags.md')
    lessons = os.path.join(ROOT, '9-hippocampus', 'lessons.md')
    checks = os.path.join(ROOT, '2-cerebellum', 'learned-checks.md')
    for f in (tagf, lessons, checks):
        if not os.path.exists(f):
            errors.append(f'{os.path.relpath(f, ROOT)}: missing (P9.15)')
            return
    vocab = set(re.findall(r'^\| ([a-z-]+) \|', open(tagf, encoding='utf-8').read(), re.M)) - {'tag'}
    def tag_ok(t):
        return t in vocab or re.fullmatch(r'field \d{2,4}', t) or re.fullmatch(r'topic: .+', t)
    promoted = []
    text = open(lessons, encoding='utf-8').read()
    res = os.path.join(ROOT, '9-hippocampus', 'mli', 'results.md')
    runs = re.findall(r'^\| \d+ \| (\d{4}-\d{2}-\d{2}) \|', open(res, encoding='utf-8').read(), re.M) if os.path.exists(res) else []
    last_run = max(runs) if runs else ''
    if not re.search(r'^Last lesson review: \d{4}-\d{2}-\d{2}', text, re.M):
        errors.append('lessons.md: no "Last lesson review: YYYY-MM-DD" line (P9.15)')
    section = ''
    for line in text.split('\n'):
        if line.startswith('#'):
            section = line
        if not line.startswith('- 20') or 'Defect came back' in section or 'Retired' in section:
            continue
        m = re.search(r'\| tags: (.+)$', line)
        if not m:
            errors.append(f'lessons.md: lesson without tags: {line[2:60]}')
            continue
        bad = [t.strip() for t in m.group(1).split(',') if not tag_ok(t.strip())]
        if bad:
            errors.append(f'lessons.md: unknown tag(s) {bad}: {line[2:50]}')
        active = any(k in line for k in ('| APPROVED', '| AUTO-ADOPTED', 'PROMOTED'))
        if active and not re.search(r'\| proven \d+ \|', line):
            errors.append(f'lessons.md: active lesson without "| proven N": {line[2:60]}')
        if 'PROMOTED' in line:
            promoted.append(line.split('|')[1].strip())
        if '| CANDIDATE' in line:
            # EVERY RUN, EVERY LESSON (P9.15 item 8): no candidate stays queued past the next run
            held = re.search(r'HELD: .+, held (\d+) runs', line)
            if held and int(held.group(1)) >= 5:
                errors.append(f'lessons.md: candidate held 5 runs must be retired: {line[2:50]}')
            if not held and 'queued for the next run' not in line:
                errors.append(f'lessons.md: candidate neither queued nor HELD with a reason: {line[2:50]}')
            if 'queued for the next run' in line and last_run and line[2:12] < last_run:
                errors.append(f'lessons.md: candidate from {line[2:12]} not processed by the run of {last_run}: {line[15:60]}')
    ctext = open(checks, encoding='utf-8').read()
    rows = [r for r in re.findall(r'^\| (LC-\d{3}) \|(.+)$', ctext, re.M)]
    if len(rows) > 40:
        errors.append('learned-checks.md: more than 40 checks (P9.15 cap)')
    for pat in promoted:
        if pat not in ctext:
            errors.append(f'learned-checks.md: PROMOTED lesson has no check: {pat[:50]}')
    for lc, rest in rows:
        src = rest.split('|')[2].strip() if rest.count('|') >= 3 else ''
        if src and src not in text:
            errors.append(f'learned-checks.md: {lc} source lesson not found in lessons.md')
    for d in runtime_dirs():
        p2 = os.path.join(d, 'part-2-cerebellum.txt')
        if os.path.exists(p2) and 'INHERITED LESSONS' not in open(p2, encoding='utf-8').read():
            errors.append(f'{os.path.relpath(p2, ROOT)}: no INHERITED LESSONS block (P9.15)')
    # SAME TEST FOR EVERY SUB-FIELD RUNTIME (P9.14 item 5)
    for card in glob.glob(os.path.join(ROOT, '1-cerebrum', 'runtimes', 'field', '*', '*', '*', 'README.md')):
        if '/subfields/' not in card and '/discovered/' not in card:
            continue
        m = re.search(r'^\| Blind Test \| (.+?) \|$', open(card, encoding='utf-8').read(), re.M)
        if not m or not m.group(1).startswith(('PASSED', 'PENDING', 'IMPROVING')):
            errors.append(f'{os.path.relpath(card, ROOT)}: no Blind Test row (PASSED, PENDING or IMPROVING; P9.14)')
    ck = os.path.join(ROOT, '3-brain-stem', 'CHECKUP.md')
    if not os.path.exists(ck) or not re.search(r'^Last check-up: \d{4}-\d{2}-\d{2}', open(ck, encoding='utf-8').read(), re.M):
        errors.append('3-brain-stem/CHECKUP.md: missing or no "Last check-up" date (P9.16)')
    c2 = os.path.join(ROOT, '1-cerebrum', 'conductor', 'part-2-cerebellum.txt')
    if 'LEARNED CHECKS' not in open(c2, encoding='utf-8').read():
        errors.append('conductor part-2: no LEARNED CHECKS rule (P9.15)')


def concept_lock(base=None):
    """HARD RULE 4 - CONCEPT LOCK (Conductor P1.0D; Kurt 2026-12-25)."""
    cp = os.path.join(ROOT, '1-cerebrum', 'conductor', 'CONCEPT.md')
    if not os.path.exists(cp):
        errors.append('1-cerebrum/conductor/CONCEPT.md: missing (Hard Rule 4)')
        return
    text = open(cp, encoding='utf-8').read()
    for n in range(1, 14):
        if not re.search(rf'^{n}\. \*\*', text, re.M):
            errors.append(f'CONCEPT.md: point {n} missing (Hard Rule 4)')
    c1 = os.path.join(ROOT, '1-cerebrum', 'conductor', 'part-1-cerebrum.txt')
    if 'HARD RULE 4 - CONCEPT LOCK' not in open(c1, encoding='utf-8').read():
        errors.append('conductor part-1: Hard Rule 4 (CONCEPT LOCK) missing')
    # point 2: the nine brain-part folders
    for d in ('1-cerebrum', '2-cerebellum', '3-brain-stem', '4-frontal-lobe', '5-parietal-lobe',
              '6-temporal-lobe', '7-occipital-lobe', '8-hypothalamus', '9-hippocampus'):
        if not glob.glob(os.path.join(ROOT, d + '*')) and not os.path.isdir(os.path.join(ROOT, '1-cerebrum', d)):
            errors.append(f'brain-part folder missing: {d} (Hard Rule 4, point 2)')
    # point 6: Notion written only by the map job
    if not os.path.exists(os.path.join(ROOT, '.github', 'workflows', 'notion-map.yml')):
        errors.append('notion-map.yml missing: Notion must be written only by the map job (Hard Rule 4, point 6)')
    if base and os.environ.get('ATLAS_CONCEPT_OK') != '1':
        changed = git('diff', '--name-only', base, '--', '1-cerebrum/conductor/CONCEPT.md').strip()
        if changed:
            if os.environ.get('ATLAS_CONCEPT_ADD_ONLY') == '1':
                # concept strengthening by a run (Conductor P3.8 item 5; Kurt 2026-12-31 10:35):
                # only added words or lines; every old line must survive inside the new text
                lost = only_added(base, '1-cerebrum/conductor/CONCEPT.md')
                for l in lost:
                    errors.append('CONCEPT.md: a strengthening may only add words or lines; '
                                  f'this line was removed or reworded: {l[:60]}')
            else:
                errors.append('CONCEPT.md changed without Kurt\'s yes: needs the pull request label '
                              'kurt-approved-concept (Hard Rule 4), or auto-concept-strengthening '
                              'for an add-only strengthening by a run (Conductor P3.8)')


def only_added(base, path):
    """Lines of PATH at BASE that no longer appear inside the new text (words may be
    appended to a line; nothing may be removed or reworded). Returns the lost lines."""
    diff = git('diff', '--unified=0', base, '--', path)
    removed, added = [], []
    for line in diff.splitlines():
        if line.startswith('-') and not line.startswith('---'):
            removed.append(' '.join(line[1:].split()))
        elif line.startswith('+') and not line.startswith('+++'):
            added.append(' '.join(line[1:].split()))
    joined = ' '.join(added)
    return [r for r in removed if r and r.rstrip(' |') not in joined]


SETTINGS_PAGES = ('8-hypothalamus/AUTONOMY.md', '8-hypothalamus/GROWTH-SETPOINTS.md',
                  '2-cerebellum/quality-gate.md')


def settings_guard(base):
    """Never-weaken guard for the settings pages (Conductor P3.8 SETTINGS PAGES; debug
    2026-12-31): no line removed or reworded (words may be appended), no pass mark lower
    and no cap higher than at BASE. Kurt's label kurt-approved-removal skips this check."""
    for path in SETTINGS_PAGES:
        for l in only_added(base, path):
            errors.append(f'{path}: settings line removed or reworded (needs Kurt\'s label '
                          f'kurt-approved-removal): {l[:60]}')
    try:
        old = git('show', f'{base}:8-hypothalamus/AUTONOMY.md')
    except Exception:
        return
    new = open(os.path.join(ROOT, '8-hypothalamus', 'AUTONOMY.md'), encoding='utf-8').read()

    def rows(text):
        out = {}
        for m in re.finditer(r'^\| ([^|]+?) \| (\d+)\b', text, re.M):
            out[m.group(1).strip()] = int(m.group(2))
        return out
    o, n = rows(old), rows(new)
    for k, v in o.items():
        if k not in n:
            continue
        if k.lower().startswith('pass mark') and n[k] < v:
            errors.append(f'AUTONOMY.md: "{k}" lowered from {v} to {n[k]} (needs Kurt\'s label)')
        if '(cap)' in k and n[k] > v:
            errors.append(f'AUTONOMY.md: "{k}" raised from {v} to {n[k]} (needs Kurt\'s label)')


def growth_engine():
    """HARD RULE 5 - GROWTH DUTY (Conductor P1.0E, P4.14; Kurt 2026-12-25 08:29)."""
    rules = os.path.join(ROOT, '1-cerebrum', '4-frontal-lobe', 'GROWTH-RULES.md')
    sp = os.path.join(ROOT, '8-hypothalamus', 'GROWTH-SETPOINTS.md')
    reg = os.path.join(ROOT, '9-hippocampus', 'growth', 'register.md')
    for p in (rules, sp, reg):
        if not os.path.exists(p):
            errors.append(f'{os.path.relpath(p, ROOT)}: missing (Hard Rule 5, Growth Engine)')
    if os.path.exists(rules):
        text = open(rules, encoding='utf-8').read()
        for n in range(1, 14):
            if not re.search(rf'^## G{n}\. ', text, re.M):
                errors.append(f'GROWTH-RULES.md: section G{n} missing')
    if os.path.exists(sp):
        g = open(os.path.join(ROOT, '2-cerebellum', 'scripts', 'growth.py'), encoding='utf-8').read()
        need = set(re.findall(r"sp\['([A-Z_]+)'\]", g))
        have = set(re.findall(r'^\| ([A-Z0-9_]+) \| [^|]+ \| [0-9.]+ \|$', open(sp, encoding='utf-8').read(), re.M))
        for k in sorted(need - have):
            errors.append(f'GROWTH-SETPOINTS.md: set point {k} missing or not a plain number')
    if os.path.exists(reg) and '| GR | Opened | Signal | Level |' not in open(reg, encoding='utf-8').read():
        errors.append('9-hippocampus/growth/register.md: the register table header is missing')
    c1 = open(os.path.join(ROOT, '1-cerebrum', 'conductor', 'part-1-cerebrum.txt'), encoding='utf-8').read()
    c4 = open(os.path.join(ROOT, '1-cerebrum', 'conductor', 'part-4-frontal-lobe.txt'), encoding='utf-8').read()
    r4 = os.path.join(ROOT, '1-cerebrum', 'conductor', 'recall', 'r4-growth.txt')  # P4.14 in full (P1.13)
    c4 += open(r4, encoding='utf-8').read() if os.path.exists(r4) else ''
    if 'HARD RULE 5 - GROWTH DUTY' not in c1 or '5a. HARD RULE 5' not in c1 or 'HARD RULE 5 IN FULL' not in c4:
        errors.append('conductor part-1: Hard Rule 5 (GROWTH DUTY) or its rank 5a missing')
    if 'P4.14 GROWTH GOVERNOR' not in c4:
        errors.append('conductor part-4: P4.14 GROWTH GOVERNOR missing')


def filing_gate():
    """P2.9 FILING GATE (Kurt 2026-12-25 10:05): every runtime is a Brain Edition with doctoral capacity."""
    base = os.path.join(ROOT, '1-cerebrum', 'runtimes')
    cards = []
    for g in ('field/*', 'field/*/subfields/*', 'field/*/discovered/*', 'system/*'):
        cards += glob.glob(os.path.join(base, g, 'README.md'))
    for card in sorted(cards):
        rel = os.path.relpath(card, ROOT)
        text = open(card, encoding='utf-8').read()
        if not re.search(r'^\| Brain Edition \| YES', text, re.M):
            errors.append(f'{rel}: no "Brain Edition | YES" row (P2.9 filing gate, Hard Rule 2)')
        if not re.search(r'^\| Doctoral Capacity \| YES', text, re.M):
            errors.append(f'{rel}: no "Doctoral Capacity | YES" row (P2.9 filing gate, CONCEPT point 11)')
        parts = ''.join(open(p, encoding='utf-8').read() for p in glob.glob(os.path.join(os.path.dirname(card), 'part-*.txt')))
        if 'doctoral' not in parts.lower():
            errors.append(f'{os.path.dirname(rel)}: its parts never state its doctoral depth (P2.9 filing gate)')


def truth_checks():
    """Fair lesson scores, grader checks and the fixed test set (Conductor P2.10)."""
    import truth
    errors.extend(truth.problems())


def lighter_brain():
    """Load map, recall files and one live value per setting (Conductor P1.13, P3.8 rule 17)."""
    import live_settings
    import load_map
    errors.extend(load_map.problems())
    errors.extend(live_settings.problems())


def improve_safely(base=None):
    """Phase 4 (Kurt 2026-12-31: "finish phase 4"): facts with an end date, the safety filter on
    saved text, and experiment records (Conductor P9.16, P5.4, P2.10)."""
    import experiment
    import facts
    import text_filter
    errors.extend(facts.problems(facts.load(), facts.texts()))
    errors.extend(text_filter.problems())
    errors.extend(experiment.problems())
    import case_file
    errors.extend(case_file.problems())
    if base and os.environ.get('ATLAS_TEXT_OK') != '1' and \
            git('ls-tree', '--name-only', base, text_filter.APPROVED).strip() and \
            git('diff', '--name-only', base, '--', text_filter.APPROVED).strip():
        errors.append(f"{text_filter.APPROVED} changed without Kurt's yes: needs the pull request label kurt-approved-text")


def brain_concept():
    """Is the whole system still built like a brain? (Kurt 2026-12-31 22:45; BRAIN-ARCHITECTURE.md)"""
    import brain_check
    errors.extend(brain_check.problems())


def shared_rules():
    """One master copy for repeated rule lines (Kurt's yes 2026-12-25, #95):
    every copy listed in 1-cerebrum/runtimes/SHARED-RULES.md must match it."""
    sys.path.insert(0, os.path.join(ROOT, '2-cerebellum', 'scripts'))
    import shared_rules as sr
    errors.extend(sr.check(ROOT))


if __name__ == '__main__':
    structure()
    brain_concept()
    shared_rules()
    truth_checks()
    lighter_brain()
    growth_engine()
    filing_gate()
    subfield_rule()
    compatibility()
    tool_families()
    compatible_by_build()
    lessons_for_expansion()
    cbase = sys.argv[1] if len(sys.argv) > 1 else os.environ.get('ATLAS_BASE', '')
    cbase = cbase if cbase and not cbase.endswith('/') else None
    concept_lock(cbase)
    improve_safely(cbase)
    if len(sys.argv) > 1:
        lost_rules(sys.argv[1])
        settings_guard(sys.argv[1])
    if errors:
        print('ATLAS ARCHON checks FAILED:')
        for e in errors:
            print(' -', e)
        sys.exit(1)
    print('ATLAS ARCHON checks passed.')
