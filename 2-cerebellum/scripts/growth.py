"""ATLAS ARCHON Growth Engine: the four growth lights and the ten growth signals
(Conductor Hard Rule 5 and P4.14; rules 1-cerebrum/4-frontal-lobe/GROWTH-RULES.md;
numbers 8-hypothalamus/GROWTH-SETPOINTS.md).

    python 2-cerebellum/scripts/growth.py                     # rebuild 3-brain-stem/GROWTH.md
    python 2-cerebellum/scripts/growth.py --issues routing-log.json --actions runs.json --prs prs.json
                                                              # measure outside data first (a run does this)
    python 2-cerebellum/scripts/growth.py --signals           # print the signals over their lines (JSON)
    python 2-cerebellum/scripts/growth.py --selftest

The page is built only from files in the repository, so the automatic checks can rebuild
it the same way every time. Outside data (routing log, Actions runs, open pull requests)
is measured by a run and kept in 9-hippocampus/growth/measurements.json with its date.
A sign with no data shows "not measured" and never changes its light: nothing is guessed.
"""
import glob
import itertools
import json
import os
import re
import sys
from datetime import date, datetime, timedelta, timezone

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, '..', '..'))
SETPOINTS = '8-hypothalamus/GROWTH-SETPOINTS.md'
REGISTER = '9-hippocampus/growth/register.md'
MEASURED = '9-hippocampus/growth/measurements.json'
PAGE = '3-brain-stem/GROWTH.md'
NAMES = re.compile(r'ATLAS [A-Z]{3,}|Dr\. Meridian|Dr\. Nexus|MoMus KhaN|Ad Astra CS|HELIOS Link')
NOT_FIELD = {'ATLAS ARCHON', 'ATLAS MLI', 'ATLAS WORKS'}   # the library, the challenge runtime, a kernel
CLASH = re.compile(r'\bclash(?:es|ed)?\b', re.I)
NO_CLASH = re.compile(r'\bno clash|clash(?:es)?\s*[:=]\s*(?:none|no|0)\b|without (?:a )?clash|UNVERIFIED', re.I)
HARD_FAIL = re.compile(r'hard[- ]gate\s*\d*\s*(?:\(|:)?\s*fail|fail(?:ed|s)?\s+(?:on\s+)?hard[- ]gate', re.I)
NOTE = ('<!-- Built automatically by 2-cerebellum/scripts/growth.py (also run by build_pages.py). '
        'Do not edit by hand. -->')


def read(rel, root=None):
    p = os.path.join(root or ROOT, rel)
    return open(p, encoding='utf-8').read() if os.path.exists(p) else ''


def num(s):
    m = re.search(r'-?\d+(?:\.\d+)?', s or '')
    return float(m.group(0)) if m else None


def setpoints(root=None):
    out = {}
    for m in re.finditer(r'^\| ([A-Z0-9_]+) \| [^|]+ \| ([0-9.]+) \|$', read(SETPOINTS, root), re.M):
        out[m.group(1)] = float(m.group(2))
    return out


def table(text, after):
    """Rows of the first pipe table after the line containing `after`, as dicts."""
    lines = text.split('\n')
    start = next((i for i, l in enumerate(lines) if after in l), None)
    if start is None:
        return []
    head, rows = None, []
    for l in lines[start:]:
        if l.startswith('| ') and head is None:
            head = [c.strip() for c in l.strip().strip('|').split('|')]
        elif head and l.startswith('| ---'):
            continue
        elif head and l.startswith('| '):
            cells = [c.strip() for c in l.strip().strip('|').split('|')]
            rows.append(dict(zip(head, cells)))
        elif head and rows:
            break
    return rows


def results(root=None):
    return table(read('9-hippocampus/mli/results.md', root), '| Run |')


def section_lines(text, heading):
    if heading not in text:
        return []
    part = text.split(heading, 1)[1]
    part = re.split(r'\n#{2,3} ', part, maxsplit=1)[0]
    return [l for l in part.split('\n') if l.startswith('- ')]


def measured(root=None, sp=None, today=None):
    """Outside measurements, or {} when older than MEASURE_MAX_AGE_DAYS (stale data is not measured)."""
    try:
        m = json.loads(read(MEASURED, root) or '{}')
    except ValueError:
        return {}
    age = (sp or {}).get('MEASURE_MAX_AGE_DAYS')
    if m.get('measured_at') and age is not None:
        today = today or datetime.now(timezone(timedelta(hours=8))).date()
        if (today - date.fromisoformat(m['measured_at'])).days > age:
            return {'measured_at': m['measured_at'] + ' (too old: not used)'}
    return m


# ---------------------------------------------------------------- signs and lights

def grade(value, green, amber, higher_is_better=True):
    """G, A or R for a number against a GREEN line and an AMBER line."""
    if value is None:
        return 'N'
    if higher_is_better:
        return 'G' if value >= green else ('A' if value >= amber else 'R')
    return 'G' if value <= green else ('A' if value <= amber else 'R')


def light(signs):
    """RED if any sign is at its red line or two or more are off; AMBER if one is off."""
    st = [s for _, s, _ in signs if s != 'N']
    if not st or (len(st) < 2 and len(signs) >= 3 and 'R' not in st):
        return 'NOT MEASURED'          # too little data to call it GREEN
    off = [s for s in st if s in 'AR']
    if 'R' in st or len(off) >= 2:
        return 'RED'
    return 'AMBER' if off else 'GREEN'


def same_size(rows):
    """Only runs of the newest run's size: FULL and HALF scores are never averaged (ATLAS MLI 6.2A)."""
    return [r for r in rows if r.get('Size', 'FULL') == rows[-1].get('Size', 'FULL')] if rows else rows


def quality_signs(sp, rows, meas, register):
    rows = same_size(rows)
    finals = [num(r.get('Final grade')) for r in rows if num(r.get('Final grade')) is not None]
    need = int(sp.get('MIN_RUNS_FOR_QUALITY', 3))
    last = finals[-int(sp['QUALITY_RUNS']):]
    avg = sum(last) / len(last) if len(finals) >= need else None
    s1 = ('Average final MLI grade, last %d runs' % int(sp['QUALITY_RUNS']),
          grade(avg, sp['PASS_MARK'], sp['QUALITY_AMBER_FLOOR']),
          f'not measured ({len(finals)} run(s); needs {need})' if avg is None else f'{avg:.1f} over {len(last)} run(s)')
    firsts = [r.get('First grade', '') for r in rows][-10:]
    passes = sum(1 for f in firsts if num(f) is not None and num(f) >= sp['PASS_MARK'] and 'FAIL' not in f)
    share = passes / len(firsts) * 10 if len(firsts) >= need else None
    s2 = ('First-try passes, last 10 runs',
          grade(share, sp['FIRST_TRY_GREEN'], sp['FIRST_TRY_AMBER']),
          f'not measured ({len(firsts)} run(s); needs {need})' if share is None else f'{passes} of {len(firsts)} run(s)')
    hg = meas.get('hard_gate_fails_last10')
    s3 = ('Hard-gate fails, last 10 runs',
          'N' if hg is None else ('G' if hg == 0 else ('A' if hg < sp['HARD_GATE_RED'] else 'R')),
          'not measured' if hg is None else str(hg))
    slip = any('SAFETY SLIP' in r.get('Watch', '') for r in table(register, '| GR |'))
    s4 = ('Safety worse after a merged change', 'R' if slip else 'G', 'yes: see the register' if slip else 'never')
    return [s1, s2, s3, s4]


def reach_signs(sp, meas, root):
    mains = [p for p in glob.glob(os.path.join(root, '1-cerebrum/runtimes/field/*/README.md'))]
    n = len(mains)
    s1 = ('Main fields of study with a runtime', 'G' if n >= sp['MAIN_FIELDS'] else 'R',
          f'{n} of {int(sp["MAIN_FIELDS"])}')
    nf = meas.get('no_fit_pct')
    s2 = ('Questions with no fitting runtime, last %d days' % int(sp['WINDOW_DAYS']),
          grade(nf, sp['NO_FIT_GREEN_PCT'], sp['NO_FIT_RED_PCT'], higher_is_better=False),
          'not measured' if nf is None else f'{nf:.0f}%')
    asks = meas.get('not_filed_asks')
    top = max(asks.items(), key=lambda kv: kv[1]) if asks else None
    s3 = ('A not-filed runtime of Kurt\'s asked for, last %d days' % int(sp['WINDOW_DAYS']),
          'N' if asks is None else ('A' if top and top[1] >= sp['NOT_FILED_ASKS'] else 'G'),
          'not measured' if asks is None else (f'{top[0]}: {top[1]} times' if top else 'none'))
    watch = read('9-hippocampus/subfields/watch.md', root)
    wait = meas.get('ready_wait_days')
    ready = 'READY TO BUILD' in watch
    if wait is None:
        s4 = ('A sub-field ready to build, waiting', 'G' if not ready else 'N',
              'none ready' if not ready else 'ready; waiting time not measured')
    else:
        s4 = ('A sub-field ready to build, waiting', 'A' if wait >= sp['READY_WAIT_DAYS'] else 'G',
              f'{wait} days')
    return [s1, s2, s3, s4]


def learning_signs(sp, rows, root):
    missing = [r.get('Run') for r in rows if not r.get('Learning', '').strip()]
    s1 = ('Lessons processed after every run', 'R' if missing else ('G' if rows else 'N'),
          'every run' if rows and not missing else ('runs ' + ', '.join(missing) if missing else 'no runs yet'))
    back = len(section_lines(read('9-hippocampus/lessons.md', root), '### Defect came back'))
    s2 = ('Adopted lessons whose defect came back',
          grade(back, sp['DEFECT_BACK_AMBER'] - 1, sp['DEFECT_BACK_RED'] - 1, higher_is_better=False),
          f'{back}')
    checks = len(re.findall(r'^\| LC-?\d+', read('2-cerebellum/learned-checks.md', root), re.M))
    s3 = ('Learned checks in use (cap %d)' % int(sp['LEARNED_CHECKS_CAP']),
          grade(checks, sp['LEARNED_CHECKS_AMBER'] - 1, sp['LEARNED_CHECKS_CAP'], higher_is_better=False),
          f'{checks}')
    return [s1, s2, s3]


def build_signs(sp, meas):
    import checkup
    import build_pages
    sizes = [(len(read(os.path.relpath(p, ROOT)).split('\n')), os.path.relpath(p, ROOT))
             for p in checkup.parts() if not checkup.preserved(p)]
    big = max(sizes) if sizes else (0, '')
    s1 = ('Longest Conductor or runtime part', 'G' if big[0] <= sp['PART_MAX_LINES'] else 'R',
          f'{big[0]} lines ({big[1].split("/")[-2]}/{big[1].split("/")[-1]})' if big[1] else 'none')
    copies = len(checkup.sign_drift()[0])
    s2 = ('Rule lines copied with no master copy', 'G' if copies == 0 else ('A' if copies < sp['COPIES_RED'] else 'R'),
          f'{copies}')
    links = len(build_pages.broken_links())
    s3 = ('Broken links', 'G' if links == 0 else 'R', f'{links}')
    ci = meas.get('ci_fail_30d')
    s4 = ('Failed checks on main, last 30 days',
          'N' if ci is None else ('G' if ci < sp['CI_FAIL_AMBER'] else ('A' if ci < sp['CI_FAIL_RED'] else 'R')),
          'not measured' if ci is None else f'{ci}')
    ov = meas.get('overlap_pairs')
    s5 = ('A runtime pair picked together half the time or more', 'N' if ov is None else ('A' if ov else 'G'),
          'not measured' if ov is None else ('; '.join(' + '.join(p) for p in ov) if ov else 'none'))
    wm = meas.get('waiting_merge_days_max')
    s6 = ('Merges waiting for Kurt over %d days' % int(sp['WAITING_MERGE_DAYS']),
          'N' if wm is None else ('A' if wm > sp['WAITING_MERGE_DAYS'] else 'G'),
          'not measured' if wm is None else f'oldest {wm} days')
    return [s1, s2, s3, s4, s5, s6], sizes, copies, links


def signals(sp, rows, meas, sizes, copies, links, root):
    out = []
    try:
        before = json.loads(read('3-brain-stem/checkup-snapshot.json', root) or '{}').get('lines', {})
    except ValueError:
        before = {}
    for n, p in sorted(sizes, reverse=True):
        if n > sp['PART_MAX_LINES']:
            out.append(('S1', f'{p} has {n} lines (limit {int(sp["PART_MAX_LINES"])})'))
        elif before.get(p, 0) >= 100 and n >= before[p] * (1 + sp['PART_GROWTH_PCT'] / 100):
            out.append(('S1', f'{p} grew from {before[p]} to {n} lines since the last check-up'))
    if copies:
        out.append(('S2', f'{copies} rule lines repeated in 3+ parts with no master copy'))
    for pair in meas.get('overlap_pairs') or []:
        out.append(('S3', 'picked together on half or more of their tickets: ' + ' + '.join(pair)))
    for area, n in sorted((meas.get('no_fit_areas') or {}).items()):
        if n >= sp['GAP_MIN']:
            out.append(('S4', f'{n} questions with no fitting runtime in {area}'))
    for name, n in sorted((meas.get('not_filed_asks') or {}).items()):
        if n >= sp['NOT_FILED_ASKS']:
            out.append(('S4', f'Kurt\'s not-filed runtime {name} asked for {n} times'))
    by_dom = {}
    for r in rows:
        g = num(r.get('Final grade'))
        if g is not None:
            for d in re.findall(r'\d+', (r.get('Fields', '').split('(', 1) + [''])[1]):
                by_dom.setdefault(d, []).append(g)
    for d, gs in sorted(by_dom.items()):
        if len(gs) >= sp['STRUGGLE_RUNS'] and sum(gs) / len(gs) < sp['PASS_MARK']:
            out.append(('S5', f'MLI domain {d}: {len(gs)} runs averaging {sum(gs) / len(gs):.1f}, under the pass mark'))
    month = (datetime.now(timezone(timedelta(hours=8))).date() - timedelta(days=30)).isoformat()
    partial = sum(1 for r in rows if 'PARTIAL' in r.get('Result', '') and r.get('Date (Manila)', '') >= month)
    if (meas.get('ci_fail_30d') or 0) >= sp['FRICTION_CI'] or partial >= sp['FRICTION_PARTIAL']:
        out.append(('S6', f'{meas.get("ci_fail_30d", "?")} failed checks, {partial} PARTIAL runs'))
    for pair, n in sorted((meas.get('clashes') or {}).items()):
        if n >= sp['CLASH_MIN']:
            out.append(('S7', f'{n} clashes logged for {pair}'))
    if links:
        out.append(('S8', f'{links} broken links'))
    for pair in meas.get('synergy_pairs') or []:
        out.append(('S9', 'do better together: ' + ' + '.join(pair)))
    tags = {}
    for l in section_lines(read('9-hippocampus/lessons.md', root), '## F. LESSONS'):
        if re.search(r'\| (APPROVED|AUTO-ADOPTED|PROMOTED)', l):
            for f in re.findall(r'field (\d{4})', l):
                tags[f] = tags.get(f, 0) + 1
    for f, n in sorted(tags.items()):
        if n >= sp['LESSON_PRESSURE']:
            out.append(('S10', f'{n} active lessons tagged field {f}'))
    return out


def report(root=None):
    root = root or ROOT
    sp = setpoints(root)
    rows = results(root)
    meas = measured(root, sp)
    reg = read(REGISTER, root)
    b, sizes, copies, links = build_signs(sp, meas)
    groups = [('Quality', quality_signs(sp, rows, meas, reg)), ('Reach', reach_signs(sp, meas, root)),
              ('Learning', learning_signs(sp, rows, root)), ('Build', b)]
    # S0 red light: a RED light always becomes a signal, its worst signs first (GROWTH-RULES G3)
    red = [('S0', f'{n} light RED: {a} ({d})') for n, signs in groups if light(signs) == 'RED'
           for a, s, d in signs if s == 'R']
    return sp, groups, red + signals(sp, rows, meas, sizes, copies, links, root), meas


def page(root=None):
    sp, groups, sig, meas = report(root)
    word = {'G': 'GREEN', 'A': 'AMBER', 'R': 'RED', 'N': 'not measured'}
    state = 'ON' if sp.get('GROWTH_STATE', 1) else 'PAUSED ("growth pause")'
    L = ['# Growth', '', NOTE, '',
         'How ATLAS ARCHON is growing: four lights, rebuilt on every change (Conductor Hard Rule 5; '
         '[rules](../1-cerebrum/4-frontal-lobe/GROWTH-RULES.md), '
         '[set points](../8-hypothalamus/GROWTH-SETPOINTS.md), '
         '[register](../9-hippocampus/growth/register.md)). A light is GREEN when every sign is fine, '
         'AMBER when one is off, RED when one is at its red line or two or more are off. '
         'A sign with no data is "not measured": it is never guessed.', '',
         f'Growth building: **{state}** · outside data measured: '
         f'{meas.get("measured_at", "not yet (the next MLI run measures it)")}', '',
         '| Light | State |', '| --- | --- |']
    L += [f'| {name} | {light(signs)} |' for name, signs in groups]
    for name, signs in groups:
        L += ['', f'## {name}', '', '| Sign | State | Now |', '| --- | --- | --- |']
        L += [f'| {a} | {word[s]} | {d} |' for a, s, d in signs]
    L += ['', '## Signals over their lines', '']
    L += [f'- **{s}** {d}' for s, d in sig] or ['None right now.']
    return '\n'.join(L) + '\n'


def health_row(root=None):
    _, groups, sig, _ = report(root)
    # Growth lights show where to grow next; they are not a system fault, so the health page
    # (which fails on a red part) shows only how many lights are green.
    states = [(n, light(s)) for n, s in groups]
    ok = sum(1 for _, l in states if l == 'GREEN')
    need = [n for n, l in states if l in ('AMBER', 'RED')]
    unmeasured = [n for n, l in states if l == 'NOT MEASURED']
    return ('Growth', f'{ok} of {len(groups)} lights green' + (f'; growing next: {", ".join(need)}' if need else '')
            + (f'; not measured yet: {", ".join(unmeasured)}' if unmeasured else '')
            + f'; {len(sig)} signal(s) ([page](GROWTH.md))')


# ---------------------------------------------------------------- outside data (a run measures it)

def nf_names(root=None):
    text = read('1-cerebrum/conductor/part-9-hippocampus.txt', root)
    return [m.strip() for m in re.findall(r'\[NF\]\s+(.+?) - ', text)]


def measure(issues=None, actions=None, prs=None, sp=None, today=None, root=None):
    sp = sp or setpoints(root)
    today = today or datetime.now(timezone(timedelta(hours=8))).date()
    since = today - timedelta(days=int(sp['WINDOW_DAYS']))
    out = {'measured_at': today.isoformat()}
    if issues is not None:
        tickets, nf_count, areas = [], {}, {}
        hard = 0
        mli = [i for i in issues if 'mli' in [x if isinstance(x, str) else x.get('name') for x in i.get('labels', [])]]
        for i in sorted(mli, key=lambda i: i.get('created_at', ''))[-10:]:
            if HARD_FAIL.search(i.get('body') or ''):
                hard += 1
        out['hard_gate_fails_last10'] = hard
        names_nf = nf_names(root)
        for i in issues:
            body, title = i.get('body') or '', i.get('title') or ''
            if (i.get('created_at') or '')[:10] < since.isoformat():
                continue
            if title.startswith(('TEST', 'Log: TEST')) or '**Enquiry Summary:** TEST' in body or 'TEST - ' in body[:200]:
                continue
            lead = ' '.join(re.findall(r'^\| (?:Lead|Support)[^|]*\| (.+?) \|$', body, re.M))
            form = re.search(r'### Runtimes, versions and percentages\s+(.+?)(?:\n### |\Z)', body, re.S)
            lead += ' ' + (form.group(1) if form else '')
            rts = sorted(set(NAMES.findall(lead)) - NOT_FIELD)
            g = re.search(r'Final grade[^0-9]{0,30}(\d{2,3})', body)
            nofit = bool(re.search(r'no (?:filed|fitting) runtime|NO-FIT|\| Runtime fit \| No|### Runtime fit\s+No\b',
                                   body, re.I))
            area = (re.search(r'^\| (?:Field|Domain)[^|]*\| (.+?) \|$', body, re.M)
                    or re.search(r'### Field of study[^\n]*\s+(.+)', body) or [None, 'unknown'])[1].strip()
            comp = ' '.join(re.findall(r'^\| Compatibility[^|]*\| (.+?) \|$', body, re.M))
            cform = re.search(r'### Compatibility check\s+(.+?)(?:\n### |\Z)', body, re.S)
            comp += ' ' + (cform.group(1) if cform else '')
            clash = bool(CLASH.search(comp)) and not NO_CLASH.search(comp) and len(rts) >= 2
            tickets.append({'rts': rts, 'grade': int(g.group(1)) if g else None, 'nofit': nofit, 'clash': clash})
            if nofit:
                areas[area] = areas.get(area, 0) + 1
            for n in names_nf:
                if n in body:
                    nf_count[n] = nf_count.get(n, 0) + 1
        out['no_fit_pct'] = round(100 * sum(t['nofit'] for t in tickets) / len(tickets), 1) if tickets else None
        out['no_fit_areas'] = areas
        out['not_filed_asks'] = nf_count
        per, pairs, pgr, clashes = {}, {}, {}, {}
        for t in tickets:
            for r in t['rts']:
                per[r] = per.get(r, 0) + 1
            for a, b in itertools.combinations(t['rts'], 2):
                k = f'{a} + {b}'
                pairs[k] = pairs.get(k, 0) + 1
                if t['grade'] is not None:
                    pgr.setdefault(k, []).append(t['grade'])
                if t['clash']:
                    clashes[k] = clashes.get(k, 0) + 1
        over, syn = [], []
        for k, n in pairs.items():
            a, b = k.split(' + ')
            if n >= sp['OVERLAP_MIN_TICKETS'] and (n / per[a] * 100 >= sp['OVERLAP_PCT'] or n / per[b] * 100 >= sp['OVERLAP_PCT']):
                over.append([a, b])
            # synergy: together they score above each one's own average WITHOUT the other
            solo_a = [t['grade'] for t in tickets if a in t['rts'] and b not in t['rts'] and t['grade'] is not None]
            solo_b = [t['grade'] for t in tickets if b in t['rts'] and a not in t['rts'] and t['grade'] is not None]
            if n >= sp['SYNERGY_TOGETHER'] and pgr.get(k) and solo_a and solo_b:
                pa = sum(pgr[k]) / len(pgr[k])
                if pa >= max(sum(solo_a) / len(solo_a), sum(solo_b) / len(solo_b)) + sp['SYNERGY_GAIN']:
                    syn.append([a, b])
        out['overlap_pairs'], out['synergy_pairs'], out['clashes'] = sorted(over), sorted(syn), clashes
        out['tickets_counted'] = len(tickets)
    if actions is not None:
        out['ci_fail_30d'] = sum(1 for a in actions if a.get('name') == 'ATLAS ARCHON checks'
                                 and a.get('head_branch') == 'main' and a.get('conclusion') == 'failure'
                                 and (a.get('created_at') or '')[:10] >= (today - timedelta(days=30)).isoformat())
    if prs is not None:
        ages = [(today - date.fromisoformat(p['created_at'][:10])).days for p in prs if p.get('created_at')]
        out['waiting_merge_days_max'] = max(ages) if ages else 0
        out['waiting_merges'] = len(ages)
    return out


# ---------------------------------------------------------------- self-test

def selftest():
    sp = {'PASS_MARK': 85, 'QUALITY_AMBER_FLOOR': 80, 'QUALITY_RUNS': 5, 'MIN_RUNS_FOR_QUALITY': 3, 'FIRST_TRY_GREEN': 5, 'FIRST_TRY_AMBER': 3,
          'HARD_GATE_RED': 2, 'WINDOW_DAYS': 60, 'OVERLAP_MIN_TICKETS': 2, 'OVERLAP_PCT': 50, 'SYNERGY_TOGETHER': 2,
          'SYNERGY_GAIN': 3}
    # 1 lights: one amber = AMBER, two = RED, one red = RED, all not measured
    assert light([('a', 'G', ''), ('b', 'A', '')]) == 'AMBER'
    assert light([('a', 'A', ''), ('b', 'A', '')]) == 'RED'
    assert light([('a', 'R', ''), ('b', 'G', '')]) == 'RED'
    assert light([('a', 'N', '')]) == 'NOT MEASURED'
    assert light([('a', 'G', ''), ('b', 'N', ''), ('c', 'N', '')]) == 'NOT MEASURED'
    # 2 quality from results rows
    rows = [{'Run': '1', 'First grade': '80 (FAIL)', 'Final grade': '86', 'Learning': 'HELD'},
            {'Run': '2', 'First grade': '88', 'Final grade': '90', 'Learning': 'ADOPTED'}]
    q = quality_signs(sp, rows, {}, '')
    assert q[0][1] == 'N' and q[1][1] == 'N', q          # 2 runs: too few to judge
    rows.append({'Run': '3', 'First grade': '86', 'Final grade': '87', 'Learning': 'ADOPTED'})
    q = quality_signs(sp, rows, {}, '')
    assert q[0][1] == 'G' and q[1][1] == 'G' and q[2][1] == 'N' and q[3][1] == 'G', q
    mixed = rows + [{'Run': '4', 'First grade': '60 (FAIL)', 'Final grade': '61', 'Learning': 'x', 'Size': 'HALF'}]
    q = quality_signs(sp, mixed, {}, '')
    assert q[0][1] == 'N' and '1 run' in q[0][2], q      # a new size starts its own count
    # 3 table parser
    t = table('x\n| Run | Final grade |\n| --- | --- |\n| 1 | 75 (FAIL) |\n\nafter', '| Run |')
    assert t == [{'Run': '1', 'Final grade': '75 (FAIL)'}], t
    # 4 outside data: overlap, synergy, no-fit, tests ignored, CI and waiting merges
    body = '| Lead | ATLAS AGORA 3.0 |\n| Support | Dr. Nexus 3.0 RC1 |\n| Final grade | {} |\n'
    issues = [{'title': 'Log: one', 'created_at': '2026-12-20', 'body': body.format(95)},
              {'title': 'Log: two', 'created_at': '2026-12-21', 'body': body.format(93)},
              {'title': 'Log: three', 'created_at': '2026-12-22',
               'body': '| Lead | ATLAS AGORA 3.0 |\n| Final grade | 80 |\nNo filed runtime fits.\n| Field | 0311 Economics |'},
              {'title': 'Log: four', 'created_at': '2026-12-23', 'body': '| Lead | Dr. Nexus 3.0 RC1 |\n| Final grade | 86 |'},
              {'title': 'TEST - x', 'created_at': '2026-12-22', 'body': body.format(10)}]
    m = measure(issues, [{'name': 'ATLAS ARCHON checks', 'head_branch': 'main', 'conclusion': 'failure',
                          'created_at': '2026-12-24'}], [{'created_at': '2026-12-01'}],
                sp=sp, today=date(2026, 12, 25), root=ROOT)
    assert m['tickets_counted'] == 4 and m['overlap_pairs'] == [['ATLAS AGORA', 'Dr. Nexus']], m
    assert m['synergy_pairs'] == [['ATLAS AGORA', 'Dr. Nexus']] and m['no_fit_pct'] == 25.0, m
    assert m['ci_fail_30d'] == 1 and m['waiting_merge_days_max'] == 24, m
    # 5 real ticket formats: a Notion-era log (table) and an MLI ticket that lists "the 5 hard gates"
    real = ('**Enquiry summary:** Challenge 03 Round 10\n\n| Field | Value |\n| --- | --- |\n'
            '| Domain | ISCED 10, 07 |\n| Lead Runtime | ATLAS HERMES 1.0 (retired) |\n'
            '| Support Runtimes | ATLAS TEKTON 1.0 (retired); ATLAS WORKS 2.0 |\n'
            '| Compatibility Check | UNVERIFIED |\n| Outcome | PARTIAL |\n')
    mli = ('**Enquiry Summary:** TEST - ATLAS MLI run 1\n| Lead | ATLAS MLI 3.0 |\n| Outcome | PASS. '
           'Final grade 86/100; all 5 hard gates passed |')
    m2 = measure([{'title': 'Log ARX-LOG-13: Challenge 03', 'created_at': '2026-12-20', 'body': real},
                  {'title': 'MLI run 1 - level 5 - PASS (86)', 'created_at': '2026-12-25', 'body': mli,
                   'labels': [{'name': 'mli'}]}], sp=sp, today=date(2026, 12, 25), root=ROOT)
    assert m2['tickets_counted'] == 1 and m2['hard_gate_fails_last10'] == 0 and m2['clashes'] == {}, m2
    assert m2['no_fit_areas'] == {} and m2['overlap_pairs'] == [], m2
    assert measure([], sp=sp, today=date(2026, 12, 25), root=ROOT)['no_fit_pct'] is None
    # 6 the real page builds and names every light
    p = page()
    assert all(f'| {n} |' in p for n in ('Quality', 'Reach', 'Learning', 'Build')), p
    print('Growth self-test passed (6 cases).')


def main():
    a = sys.argv[1:]
    if '--selftest' in a:
        return selftest()
    def load(flag):
        if flag in a:
            return json.load(open(a[a.index(flag) + 1], encoding='utf-8'))
        return None
    issues, actions, prs = load('--issues'), load('--actions'), load('--prs')
    if any(x is not None for x in (issues, actions, prs)):
        old = measured()
        old.update(measure(issues, actions, prs))
        os.makedirs(os.path.dirname(os.path.join(ROOT, MEASURED)), exist_ok=True)
        open(os.path.join(ROOT, MEASURED), 'w', encoding='utf-8').write(json.dumps(old, indent=1, sort_keys=True) + '\n')
    if '--signals' in a:
        _, groups, sig, _ = report()
        print(json.dumps({'lights': {n: light(s) for n, s in groups}, 'signals': sig}, indent=1))
        return
    open(os.path.join(ROOT, PAGE), 'w', encoding='utf-8').write(page())
    print('Growth page built: ' + ', '.join(f'{n} {light(s)}' for n, s in report()[1]))


if __name__ == '__main__':
    main()
