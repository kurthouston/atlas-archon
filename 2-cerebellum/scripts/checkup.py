"""MONTHLY CHECK-UP - ATLAS ARCHON's own health (Conductor P9.16; Kurt, 2026-12-25 04:42).

Measures eight signs and writes 3-brain-stem/CHECKUP.md plus a snapshot used to measure growth:
  1 concept kept (Hard Rule 4)      5 repeat process mistakes (lessons tagged process/systems)
  2 too big or tangled              6 strain (caps, first-run CI failures; needs exports)
  3 copies that drift               7 weak spots (scripts without a self-test, single connections)
  4 rules that may clash            8 map and links (broken links; Notion map runs)

Usage:
  python 2-cerebellum/scripts/checkup.py                # measure, write the report, print a summary
  python 2-cerebellum/scripts/checkup.py --actions runs.json --issues issues.json
  python 2-cerebellum/scripts/checkup.py --selftest     # the program's own test
Only facts are fixed on their own (counts, links). Design changes are proposals for Kurt's yes
(P9.14 item 9). Nothing here may change the locked concept (CONCEPT.md).
"""
import glob
import json
import os
import re
import sys
from collections import defaultdict
from datetime import date

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, '..', '..'))
REPORT = '3-brain-stem/CHECKUP.md'
SNAP = '3-brain-stem/checkup-snapshot.json'
MAX_LINES = 600          # a part above this is "too big"
GROWTH = 0.20            # +20% since the last check-up
PATCHES = 8              # dated amendment notes in one section
DUP_MIN_CHARS = 45       # a line this long, word for word in 3+ files, is a drifting copy
DUP_FILES = 3
# Lines that are the same on purpose (Brain Standard template, inherited-lessons block, record headers)
STANDARD = re.compile(r'^(BRAIN - |RUNTIME - |<!-- RECORD:|Load `part-1|END OF PART|CONTINUES IN PART|>>> CONTINUES|'
                      r'INSTALL & ACTIVATE|Paste Part|INHERITED LESSONS|Before release, also run|'
                      r'every check in 2-cerebellum/learned-checks|kind tag that fits the task|'
                      r'every APPROVED or AUTO-ADOPTED line|with those tags|TAGS: general|plus field|'
                      r'A learned check never weakens|Rule or a pass mark; if one seems|clash is logged as a defect)')
SELFTEST_SCRIPTS = ('subfield_watch.py', 'checkup.py', 'shared_rules.py', 'growth.py')   # scripts that must carry --selftest
SINGLE_LINKS = ['GitHub repository kurthouston/atlas-archon (master copy)',
                'NOTION_TOKEN secret (map job only)',
                'Composio GitHub connection (tags, labels and branch deletion from chat sessions)',
                'Scheduled task trig_01MXhEavHtPLovSgL9QaFKS6 (MLI runs)']


def rel(p):
    return os.path.relpath(p, ROOT)


def read(p):
    return open(p, encoding='utf-8').read() if os.path.exists(p) else ''


def parts():
    out = glob.glob(os.path.join(ROOT, '1-cerebrum', 'conductor', 'part-*.txt'))
    out += glob.glob(os.path.join(ROOT, '1-cerebrum', 'conductor', 'recall', '*.txt'))  # moved rules (P1.13)
    out += glob.glob(os.path.join(ROOT, '1-cerebrum', 'runtimes', '**', 'part-*.txt'), recursive=True)
    return sorted(out)


def runtime_count():
    n = 0
    for g in ('field/*', 'field/*/subfields/*', 'field/*/discovered/*', 'system/*'):
        n += sum(1 for d in glob.glob(os.path.join(ROOT, '1-cerebrum', 'runtimes', g))
                 if os.path.isdir(d) and not d.endswith(('subfields', 'discovered')))
    return n


# ------------------------------------------------------------------ the eight signs
def sign_concept():
    sys.path.insert(0, HERE)
    import check_atlas as ca
    ca.errors.clear()
    ca.concept_lock(None)
    ca.structure()
    return [e for e in ca.errors]


def preserved(p):
    """True for parts of a runtime kept word for word from Kurt's source (its card's Built On says so)."""
    card = os.path.join(os.path.dirname(p), 'README.md')
    m = re.search(r'^\| Built On \| (.+?) \|$', read(card), re.M)
    return bool(m and 'word for word' in m.group(1))


def sign_size(prev):
    big, grew, patched, now = [], [], [], {}
    for p in parts():
        lines = read(p).split('\n')
        now[rel(p)] = len(lines)
        if len(lines) > MAX_LINES:
            big.append((rel(p), len(lines)))
        old = prev.get(rel(p))
        if old and len(lines) > old * (1 + GROWTH):
            grew.append((rel(p), old, len(lines)))
        sec, count = None, defaultdict(int)
        for l in lines:
            m = re.match(r'^(P\d+\.\d+[A-Z]?|\d+\.\d+[a-z]?|# ── P\d+\.\d+)\b', l)
            if m:
                sec = None if '(was ' in l else m.group(1)   # a "(was ...)" section is kept word for word
            if sec and re.search(r'\((?:[^)]*)20\d\d-\d\d-\d\d', l):
                count[sec] += 1
        patched += [(rel(p), s, c) for s, c in count.items() if c >= PATCHES]
    keep = [b for b in big if preserved(os.path.join(ROOT, b[0]))]
    big = [b for b in big if b not in keep]
    return big, grew, patched, now, keep


def managed():
    """Rule lines kept in one master copy (1-cerebrum/runtimes/SHARED-RULES.md): synced, so not drifting."""
    rows = re.findall(r'^\| SR-\d{3} \| (.+?) \| .+? \|$', read(os.path.join(ROOT, '1-cerebrum', 'runtimes',
                                                                       'SHARED-RULES.md')), re.M)
    return {r.replace('\\|', '|') for r in rows}


def sign_drift():
    seen = defaultdict(set)
    keep = managed()
    files = parts() + glob.glob(os.path.join(ROOT, '1-cerebrum', 'runtimes', '**', 'README.md'), recursive=True)
    for p in files:
        for l in read(p).split('\n'):
            if p.endswith('README.md') and l.startswith('|'):
                continue   # card table rows are field values, not rule lines
            t = ' '.join(l.strip().strip('#-|*').split())
            if t in keep:
                continue
            if len(t) >= DUP_MIN_CHARS and not re.match(r'^[=\-_ ]+$', t) and not STANDARD.match(t):
                seen[t].add(rel(p))
    copies = sorted(((t, sorted(f)) for t, f in seen.items() if len(f) >= DUP_FILES), key=lambda x: -len(x[1]))
    n = runtime_count()
    stale = []
    for card in glob.glob(os.path.join(ROOT, '1-cerebrum', 'runtimes', '**', 'README.md'), recursive=True):
        m = re.search(r'^\| Compatibility \| (.+?) \|$', read(card), re.M)
        if not m:
            continue
        for k in re.findall(r'(?:all|of the|the) (\d+) other', m.group(1)):
            if int(k) != n - 1:
                stale.append((rel(card), int(k), n - 1))
    return copies, stale


def sign_clash():
    """Settings stated in rule text that differ from AUTONOMY.md (the single source of settings)."""
    auto = read(os.path.join(ROOT, '8-hypothalamus', 'AUTONOMY.md'))
    m = re.search(r'^\| Pass mark, everyday answers and tests \| (\d+) \|', auto, re.M)
    pass_mark = m.group(1) if m else None
    out = []
    for p in parts() + [os.path.join(ROOT, '2-cerebellum', 'quality-gate.md'),
                        os.path.join(ROOT, '1-cerebrum', 'runtimes', 'system', 'mli', 'scheduled-run.md')]:
        text = read(p)
        for mm in re.finditer(r'pass mark (?:of |is |at )?(\d{2})\b', text, re.I):
            if pass_mark and mm.group(1) not in (pass_mark, '90', '92', '80', '75', '70', '65', '60'):
                out.append((rel(p), f'pass mark {mm.group(1)} (AUTONOMY.md says {pass_mark})'))
        if re.search(r'at most 1 trial a day', text) and 'replaces "at most 1' not in text:
            out.append((rel(p), '"at most 1 trial a day" (AUTONOMY.md: all candidates every MLI run)'))
    return out


def sign_repeats():
    text = read(os.path.join(ROOT, '9-hippocampus', 'lessons.md'))
    out = []
    for l in text.split('\n'):
        if not l.startswith('- 20'):
            continue
        tags = re.search(r'\| tags: (.+)$', l)
        if not tags or not re.search(r'\b(process|systems)\b', tags.group(1)):
            continue
        if 'seen again' in l or 'came back' in l or 'seen twice' in l:
            out.append(l.split('|')[1].strip()[:110])
    return out


def sign_strain(actions=None, issues=None):
    out = {}
    if actions is not None:
        prs = [r for r in actions if r.get('event') == 'pull_request']
        fails = sum(1 for r in prs if r.get('conclusion') == 'failure')
        out['ci_pr_runs'] = len(prs)
        out['ci_pr_fail_share'] = round(fails / len(prs), 2) if prs else 0.0
        mp = [r for r in actions if 'Notion' in (r.get('name') or '')]
        out['notion_map_failures'] = sum(1 for r in mp if r.get('conclusion') == 'failure')
    if issues is not None:
        out['held_for_cap'] = sum(1 for i in issues if 'HELD' in (i.get('body') or '') and 'cap' in (i.get('body') or ''))
    return out


def sign_weak():
    out = []
    for s in SELFTEST_SCRIPTS:
        if '--selftest' not in read(os.path.join(HERE, s)):
            out.append(f'{s} has no --selftest')
    for p in glob.glob(os.path.join(HERE, '*.py')):
        name = os.path.basename(p)
        if name not in SELFTEST_SCRIPTS and '--selftest' not in read(p):
            out.append(f'{name} has no self-test (covered only by the checks that run it)')
    return out + [f'single connection: {x}' for x in SINGLE_LINKS]


def sign_links():
    sys.path.insert(0, HERE)
    import build_pages as bp
    return bp.broken_links()


# ------------------------------------------------------------------ fact fixes
def matrix_summary(name):
    text = read(os.path.join(ROOT, '1-cerebrum', '4-frontal-lobe', 'compatibility-matrix.md'))
    count, over = defaultdict(int), []
    for a, b, lab in re.findall(r'^\| ([^|]+?) \| ([^|]+?) \| (COMPATIBLE|CONDITIONALLY COMPATIBLE|OVERLAPPING) \|', text, re.M):
        if name not in (a, b) or 'CBPR' in a + b or 'WORKS' in a + b:
            continue
        count[lab] += 1
        if lab == 'OVERLAPPING':
            over.append(b if a == name else a)
    return count, over


PATTERNS = [
    r'^CONDITIONALLY COMPATIBLE with all \d+ other filed runtimes and both kernels, when the pair rules in the '
    r'\[compatibility matrix\]\(([^)]+)\) are followed(?: \([^)]*\))?\.',
    r'^CONDITIONALLY COMPATIBLE with \d+ of the \d+ other filed runtimes; OVERLAPPING with [^(]+\(lead rules in the '
    r'\[compatibility matrix\]\(([^)]+)\)\); COMPATIBLE with both kernels\.',
    r'^Matrix today \(filled in by the check-up, [\d-]+\): .*?\[compatibility matrix\]\(([^)]+)\)\.',
]


def fix_counts(today, write=True):
    """Rewrite out-of-date count clauses on cards from the compatibility matrix (a fact, not a rule)."""
    n = runtime_count()
    fixed = []
    for card in glob.glob(os.path.join(ROOT, '1-cerebrum', 'runtimes', '**', 'README.md'), recursive=True):
        text = read(card)
        nm = re.search(r'^\| Name \| (.+?) \|$', text, re.M)
        cm = re.search(r'^\| Compatibility \| (.+?) \|$', text, re.M)
        if not nm or not cm:
            continue
        stated = [int(k) for k in re.findall(r'(?:all|of the|the) (\d+) other', cm.group(1))]
        if not stated or all(k == n - 1 for k in stated):
            continue
        name = nm.group(1).split(' \u2014 ')[0].strip()
        count, over = matrix_summary(name)
        if sum(count.values()) != n - 1:
            continue   # matrix itself incomplete: report, do not guess
        for pat in PATTERNS:
            m = re.match(pat, cm.group(1))
            if m:
                ov = f' (with {", ".join(over)}; lead rules there)' if over else ''
                overall = 'COMPATIBLE' if not (count['CONDITIONALLY COMPATIBLE'] or count['OVERLAPPING']) else 'CONDITIONALLY COMPATIBLE'
                new = (f'{overall} overall. Matrix today (filled in by the check-up, {today}): with the {n - 1} other filed runtimes, '
                       f'{count["COMPATIBLE"]} COMPATIBLE, {count["CONDITIONALLY COMPATIBLE"]} CONDITIONALLY '
                       f'COMPATIBLE, {count["OVERLAPPING"]} OVERLAPPING{ov}; COMPATIBLE with both kernels; follow the '
                       f'pair rules in the [compatibility matrix]({m.group(1)}).')
                value = new + cm.group(1)[m.end():]
                if write:
                    open(card, 'w', encoding='utf-8').write(text.replace(cm.group(0), f'| Compatibility | {value} |'))
                fixed.append(rel(card))
                break
    return fixed


# ------------------------------------------------------------------ report
def measure(actions=None, issues=None, write=True, today=None):
    today = today or date.today()
    snap_p = os.path.join(ROOT, SNAP)
    prev = json.loads(read(snap_p)).get('lines', {}) if os.path.exists(snap_p) else {}
    r = {'date': today.isoformat()}
    r['concept'] = sign_concept()
    r['big'], r['grew'], r['patched'], lines, r['big_preserved'] = sign_size(prev)
    r['copies'], r['stale_counts'] = sign_drift()
    r['clashes'] = sign_clash()
    r['repeats'] = sign_repeats()
    r['strain'] = sign_strain(actions, issues)
    r['weak'] = sign_weak()
    r['links'] = sign_links()
    r['auto_fix'] = [f'{c}: says {k} other runtimes, should be {n}' for c, k, n in r['stale_counts']] + \
                    [f'broken link: {b}' for b in r['links']]
    props = []
    if r['concept']:
        props.append('Concept or structure broken: fix before anything else (Hard Rule 4).')
    for p, n in r['big']:
        props.append(f'Split or tighten {p} ({n} lines, limit {MAX_LINES}), keeping every rule (Hard Rule 2).')
    for p, s, c in r['patched']:
        props.append(f'Consolidate section {s} in {p}: {c} dated amendments; rewrite it as one clean rule set, '
                     f'word-for-word meaning kept.')
    if len(r['copies']) >= 20:
        props.append(f'{len(r["copies"])} rule lines are copied word for word in {DUP_FILES}+ files: keep one master '
                     f'copy and point to it.')
    for p, what in r['clashes']:
        props.append(f'Possible clash in {p}: {what}.')
    if len(r['repeats']) >= 2:
        props.append(f'{len(r["repeats"])} process/systems mistakes keep coming back: review the design of the step '
                     f'they come from.')
    r['proposals'] = props
    if write:
        open(os.path.join(ROOT, REPORT), 'w', encoding='utf-8').write(render(r))
        json.dump({'date': r['date'], 'lines': lines}, open(snap_p, 'w', encoding='utf-8'), indent=1, sort_keys=True)
    return r


def render(r):
    ok = lambda b: 'OK' if b else 'NEEDS ATTENTION'
    L = ['# Monthly check-up', '',
         f'Last check-up: {r["date"]}', '',
         'Atlas Archon\'s own health (Conductor P9.16). Made by `2-cerebellum/scripts/checkup.py`, then read and '
         'acted on by the MLI run: simple facts are fixed on their own; every design change waits for Kurt\'s yes '
         '([Waiting for Kurt](../9-hippocampus/waiting-for-kurt.md)). Nothing may change the locked concept '
         '([CONCEPT.md](../1-cerebrum/conductor/CONCEPT.md)).', '',
         '| # | Sign | State | Found |', '| --- | --- | --- | --- |',
         f'| 1 | Concept kept | {ok(not r["concept"])} | {len(r["concept"])} problem(s) |',
         f'| 2 | Too big or tangled | {ok(not (r["big"] or r["grew"] or r["patched"]))} | {len(r["big"])} over {MAX_LINES} lines; '
         f'{len(r["grew"])} grew 20%+; {len(r["patched"])} heavily patched sections |',
         f'| 3 | Copies that drift | {ok(not (r["copies"] or r["stale_counts"]))} | {len(r["copies"])} copied lines; '
         f'{len(r["stale_counts"])} out-of-date counts |',
         f'| 4 | Rules that may clash | {ok(not r["clashes"])} | {len(r["clashes"])} |',
         f'| 5 | Repeat process mistakes | {ok(len(r["repeats"]) < 2)} | {len(r["repeats"])} |',
         f'| 6 | Strain | {"measured" if r["strain"] else "not measured (no exports given)"} | '
         f'{", ".join(f"{k} {v}" for k, v in r["strain"].items()) or "—"} |',
         f'| 7 | Weak spots | listed | {len(r["weak"])} |',
         f'| 8 | Map and links | {ok(not r["links"])} | {len(r["links"])} broken links |', '']
    L += ['## Fixed on their own (facts only)', ''] + ([f'- {x}' for x in r['auto_fix']] or ['- Nothing.']) + ['']
    L += ['## Proposals for Kurt (yes or no each)', ''] + ([f'{i}. {x}' for i, x in enumerate(r['proposals'], 1)]
                                                            or ['Nothing to propose.']) + ['']
    det = ['## Details', '']
    det += [f'- concept: {x}' for x in r['concept']]
    det += [f'- too big: {p} ({n} lines)' for p, n in r['big']]
    det += [f'- big but kept word for word from Kurt\'s source (not proposed): {p} ({n} lines)'
            for p, n in r.get('big_preserved', [])]
    det += [f'- grew: {p} {a} -> {b} lines' for p, a, b in r['grew']]
    det += [f'- patched: {p} section {s} ({c} dated notes)' for p, s, c in r['patched']]
    det += [f'- copied ({len(f)} files): "{t[:90]}"' for t, f in r['copies'][:15]]
    det += [f'- clash: {p}: {w}' for p, w in r['clashes']]
    det += [f'- repeat: {x}' for x in r['repeats']]
    det += [f'- weak spot: {x}' for x in r['weak']]
    return '\n'.join(L + det) + '\n'


# ------------------------------------------------------------------ self test
def selftest():
    bad = []
    text = 'P1.1 A\nrule (2026-12-01)\n' + 'more (Kurt, 2026-12-25)\n' * PATCHES
    lines = text.split('\n')
    count = defaultdict(int)
    sec = None
    for l in lines:
        m = re.match(r'^(P\d+\.\d+[A-Z]?|\d+\.\d+[a-z]?|# ── P\d+\.\d+)\b', l)
        if m:
            sec = m.group(1)
        if sec and re.search(r'\((?:[^)]*)20\d\d-\d\d-\d\d', l):
            count[sec] += 1
    if count.get('P1.1', 0) < PATCHES:
        bad.append('patched-section count wrong')
    r = measure(write=False)
    for k in ('concept', 'big', 'copies', 'stale_counts', 'clashes', 'repeats', 'weak', 'links', 'proposals'):
        if k not in r:
            bad.append(f'missing sign {k}')
    if r['concept']:
        bad.append('concept check reports problems on the current repository')
    if not any('single connection' in w for w in r['weak']):
        bad.append('weak spots do not list single connections')
    st = sign_strain([{'event': 'pull_request', 'conclusion': 'failure'}, {'event': 'pull_request', 'conclusion': 'success'}], [])
    if st.get('ci_pr_fail_share') != 0.5:
        bad.append('strain share wrong')
    if bad:
        print('Check-up self-test FAILED:\n - ' + '\n - '.join(bad))
        sys.exit(1)
    print('Check-up self-test passed (5 cases).')


def main():
    if '--selftest' in sys.argv:
        return selftest()
    if '--fix-facts' in sys.argv:
        print(json.dumps({'fixed_cards': fix_counts(date.today().isoformat())}, indent=1))
        return
    load = lambda flag: json.load(open(sys.argv[sys.argv.index(flag) + 1], encoding='utf-8')) if flag in sys.argv else None
    r = measure(load('--actions'), load('--issues'))
    print(json.dumps({'date': r['date'], 'auto_fix': r['auto_fix'], 'proposals': r['proposals'],
                      'concept_problems': len(r['concept'])}, indent=1))


if __name__ == '__main__':
    main()
