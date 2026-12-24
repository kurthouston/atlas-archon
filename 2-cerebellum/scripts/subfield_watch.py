"""ATLAS ARCHON sub-field watch (Kurt's request, 2026-12-24 15:38 and 15:43).

Decides WHEN a narrower field has outgrown its main field runtime and
deserves its own sub-field runtime (Conductor P9.14). Two kinds are
watched and kept apart, in separate tables and separate folders:

  REAL-WORLD  a sub-field of study that really exists on the official
              list (ISCED-F 4-digit code, for example 0913 Nursing).
              Folder: runtimes/field/<main>/subfields/<name>/
  DISCOVERED  a topic ATLAS ARCHON notices itself that is NOT on the
              official list (routing-log "Discovered topic").
              Folder: runtimes/field/<main>/discovered/<name>/

Four lights per field and review period, for both kinds:
  1 DEMAND     enough real questions land there
  2 STRUGGLE   the main runtime does worse there (grades or lessons)
  3 OWN RULES  answers needed rules, tools or sources the main
               runtime does not have
  4 LASTING    signs 1 to 3 held in every one of the last periods
A discovered topic needs a fifth light:
  5 REAL       independent sources show it exists in the world
               (9-hippocampus/subfields/discovered-evidence.md)

All lights green = READY TO BUILD. The build, the blind test, the map,
the plain explanation and Kurt's yes or no happen in the scheduled run
(scheduled-run.md, steps 15 to 17). This script only counts.

    python 2-cerebellum/scripts/subfield_watch.py --issues issues.json
    python 2-cerebellum/scripts/subfield_watch.py            # live (needs GITHUB_TOKEN)
    python 2-cerebellum/scripts/subfield_watch.py --selftest
"""
import glob
import json
import os
import re
import sys
import urllib.parse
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
MANILA = timezone(timedelta(hours=8))
REPO = os.environ.get('GITHUB_REPOSITORY', 'kurthouston/atlas-archon')
REPORT = '9-hippocampus/subfields/watch.md'
DECISIONS = '9-hippocampus/subfields/decisions.md'
EVIDENCE = '9-hippocampus/subfields/discovered-evidence.md'

DEFAULTS = {'period': 30, 'demand_n': 10, 'demand_share': 20, 'demand_min': 5,
            'struggle_lessons': 3, 'own_rules_n': 3, 'periods': 2, 'rest_no': 90,
            'rest_not_better': 30, 'open_cap': 1, 'pass': 85, 'pass_high': 90,
            'evidence_sources': 3, 'evidence_kinds': 2}
HIGH_STAKES = ('04', '09')  # law and money, health: pass mark for health, legal, money
REAL, DISC = 'real-world', 'discovered'


def read(rel):
    p = os.path.join(ROOT, rel)
    return open(p, encoding='utf-8').read() if os.path.exists(p) else ''


def settings(autonomy=None):
    s = dict(DEFAULTS)
    a = read('8-hypothalamus/AUTONOMY.md') if autonomy is None else autonomy

    def num(label, key, pat=r'(\d+)'):
        m = re.search(r'^\| ' + re.escape(label) + r' \| ' + pat, a, re.M)
        if m:
            s[key] = int(m.group(1))
    num('Pass mark, everyday answers and tests', 'pass')
    num('Pass mark, health, legal and money answers', 'pass_high')
    num('Sub-field watch: review period', 'period')
    num('Sub-field watch: own rules needed', 'own_rules_n')
    num('Sub-field watch: lasting', 'periods', r'.*?in (\d+) periods')
    num('Sub-field watch: rest after "no"', 'rest_no')
    num('Sub-field watch: rest after a failed test', 'rest_not_better')
    num('Sub-field proposals open at once (cap)', 'open_cap')
    num('Sub-field watch: struggle', 'struggle_lessons', r'.*? or (\d+) active lessons')
    m = re.search(r'^\| Sub-field watch: demand \| (\d+) questions.*?(\d+)%.*?at least (\d+)', a, re.M)
    if m:
        s['demand_n'], s['demand_share'], s['demand_min'] = map(int, m.groups())
    m = re.search(r'^\| Discovered sub-field: proof it is real \| (\d+) independent sources.*?(\d+) kinds', a, re.M)
    if m:
        s['evidence_sources'], s['evidence_kinds'] = map(int, m.groups())
    return s


def slug(topic):
    return re.sub(r'[^a-z0-9]+', ' ', topic.lower()).strip()


# ---------------------------------------------------------------- inputs
def section(body, label):
    """Value under a GitHub issue-form heading that starts with label."""
    m = re.search(r'^###\s*' + re.escape(label) + r'[^\n]*\n+(.*?)(?=^###|\Z)', body or '', re.M | re.S)
    v = (m.group(1).strip() if m else '')
    return '' if v in ('_No response_', 'None', '-', '—') else v


def parse_ticket(t):
    body = t.get('body') or ''
    m = re.search(r'\b(\d{4})\b\s*([^\n]*)', section(body, 'Field of study'))
    if not m:
        return None
    topic = section(body, 'Discovered topic').split('\n')[0].strip(' .')
    grade = re.match(r'\s*(\d{1,3})\b', section(body, 'Final grade'))  # a number first, else not graded
    gap = section(body, 'Needs its own rules').lower()
    kind = DISC if topic else REAL
    return {'kind': kind, 'key': slug(topic) if topic else m.group(1),
            'label': topic if topic else (m.group(2).strip(' -—:') or m.group(1)),
            'code': m.group(1),
            'date': datetime.fromisoformat(t['created_at'].replace('Z', '+00:00')),
            'grade': int(grade.group(1)) if grade else None,
            'gap': gap.startswith('yes'),
            'test': (t.get('title') or '').upper().startswith(('LOG: TEST', 'TEST'))}


def live_issues(since):
    token = os.environ.get('GITHUB_TOKEN') or os.environ.get('GH_TOKEN')
    if not token:
        raise SystemExit('No GITHUB_TOKEN: export the routing-log issues and use --issues FILE.')
    out, page = [], 1
    while True:
        url = (f'https://api.github.com/repos/{REPO}/issues?labels=routing-log&state=all'
               f'&per_page=100&page={page}&since={since.strftime("%Y-%m-%dT%H:%M:%SZ")}')
        req = urllib.request.Request(url, headers={'Authorization': 'Bearer ' + token,
                                                   'Accept': 'application/vnd.github+json'})
        with urllib.request.urlopen(req, timeout=60) as r:
            batch = json.loads(r.read())
        out += [{k: i.get(k) for k in ('number', 'title', 'created_at', 'body')}
                for i in batch if 'pull_request' not in i]
        if len(batch) < 100:
            return out
        page += 1


def main_runtimes():
    """broad code -> main runtime name; keys that already have a runtime, per kind."""
    mains, have = {}, {REAL: set(), DISC: set()}
    for card in glob.glob(os.path.join(ROOT, '1-cerebrum/runtimes/field/*/README.md')):
        t = open(card, encoding='utf-8').read()
        name = re.search(r'^\| Name \| (.+?) \|$', t, re.M)
        isced = re.search(r'^\| ISCED Fields \| (\d{2})', t, re.M)
        if name and isced:
            mains[isced.group(1)] = name.group(1).split(' — ')[0]
    for card in glob.glob(os.path.join(ROOT, '1-cerebrum/runtimes/field/*/subfields/*/README.md')):
        level = re.search(r'^\| Field Level \| .*?(\d{4})', open(card, encoding='utf-8').read(), re.M)
        if level:
            have[REAL].add(level.group(1))
    for card in glob.glob(os.path.join(ROOT, '1-cerebrum/runtimes/field/*/discovered/*/README.md')):
        level = re.search(r'^\| Field Level \| Discovered sub-field: ([^(|]+)', open(card, encoding='utf-8').read(), re.M)
        if level:
            have[DISC].add(slug(level.group(1)))
    return mains, have


def lesson_counts(text=None):
    """Lessons tagged "(field NNNN)" or "(topic: name)"; Retired ones do not count."""
    text = read('9-hippocampus/lessons.md') if text is None else text
    text = re.split(r'^#+ .*Retired', text, flags=re.M)[0]
    out = {}
    for line in text.splitlines():
        if line.startswith('- '):
            for code in re.findall(r'\(field (\d{4})\)', line):
                out[(REAL, code)] = out.get((REAL, code), 0) + 1
            for topic in re.findall(r'\(topic: ([^)]+)\)', line):
                out[(DISC, slug(topic))] = out.get((DISC, slug(topic)), 0) + 1
    return out


def mli_grades(text=None):
    """MLI final grades by ISCED broad field and date (Conductor P9.14 item 2, 2026-12-25).
    MLI domain IDs 1-10 map to ISCED broad fields 01-10; domain 11 maps to 00."""
    text = read('9-hippocampus/mli/results.md') if text is None else text
    out = []
    for line in text.splitlines():
        m = re.match(r'^\| \d+ \| (\d{4}-\d{2}-\d{2}) \|[^|]*\|[^|]*\| \d+ \(([\d, ]+)\) \|(?:[^|]*\|){3}\s*(\d+)', line)
        if not m:
            continue
        date = datetime.fromisoformat(m.group(1) + 'T12:00:00+08:00')
        for d in m.group(2).split(','):
            d = int(d.strip())
            out.append((date, '00' if d == 11 else f'{d:02d}', int(m.group(3))))
    return out


def decisions(text=None):
    """(kind, key) -> (date, decision) of the latest decision row."""
    text = read(DECISIONS) if text is None else text
    out = {}
    for line in text.splitlines():
        c = [x.strip() for x in line.strip().strip('|').split('|')]
        if len(c) < 4 or not re.match(r'\d{4}-\d\d-\d\d', c[2]):
            continue
        if re.match(r'\d{4}\b', c[0]):
            key = (REAL, c[0][:4])
        elif c[0].lower().startswith('discovered:'):
            key = (DISC, slug(c[0].split(':', 1)[1]))
        else:
            continue
        out[key] = (datetime.fromisoformat(c[2][:10]).replace(tzinfo=MANILA), c[3].upper())
    return out


def evidence(text=None):
    """discovered topic -> (independent sources, kinds of source)."""
    text = read(EVIDENCE) if text is None else text
    srcs, kinds = {}, {}
    for line in text.splitlines():
        c = [x.strip() for x in line.strip().strip('|').split('|')]
        if len(c) >= 3 and re.search(r'https?://', c[1]):
            url = re.search(r'https?://[^\s)\]]+', c[1]).group(0)
            host = urllib.parse.urlparse(url).netloc.lower().removeprefix('www.')
            k = slug(c[0])
            srcs.setdefault(k, set()).add(host)
            kinds.setdefault(k, set()).add(c[2].lower())
    return {k: (len(srcs[k]), len(kinds.get(k, ()))) for k in srcs}


# ---------------------------------------------------------------- the lights
def assess(tickets, now, s, mains, have, lessons, decided, proof, mli=()):
    P = timedelta(days=s['period'])
    rows = [r for r in (parse_ticket(t) for t in tickets) if r and not r['test']]
    windows = [(now - P * (i + 1), now - P * i) for i in range(s['periods'])]
    seen = sorted({(r['kind'], r['key']) for r in rows if r['date'] >= windows[-1][0]})
    out = []
    for kind, key in seen:
        mine_all = [r for r in rows if (r['kind'], r['key']) == (kind, key)]
        codes = [r['code'] for r in mine_all]
        code = max(set(codes), key=codes.count)           # closest official field
        broad = code[:2]
        main = mains.get(broad, 'no main field runtime')
        labels = [r['label'] for r in mine_all]
        label = max(set(labels), key=labels.count)
        pass_mark = s['pass_high'] if broad in HIGH_STAKES else s['pass']
        n_lessons = lessons.get((kind, key), 0)
        periods = []
        for start, end in windows:
            mine = [r for r in mine_all if start <= r['date'] < end]
            parent = [r for r in rows if r['code'][:2] == broad and start <= r['date'] < end]
            grades = [r['grade'] for r in mine if r['grade'] is not None]
            avg = round(sum(grades) / len(grades), 1) if grades else None
            share = round(100 * len(mine) / len(parent)) if parent else 0
            gaps = sum(r['gap'] for r in mine)
            mg = [g for (dt, b, g) in mli if b == broad and start <= dt < end]
            mli_hard = len(mg) >= 2 and sum(mg) / len(mg) < pass_mark   # MLI runs in this field fail on average
            periods.append({'n': len(mine), 'share': share, 'avg': avg, 'gaps': gaps,
                            'demand': len(mine) >= s['demand_n'] or
                            (share >= s['demand_share'] and len(mine) >= s['demand_min']),
                            'struggle': (avg is not None and avg < pass_mark) or n_lessons >= s['struggle_lessons']
                            or (mli_hard and len(mine) > 0),
                            'mli_hard': mli_hard,
                            'own': gaps >= s['own_rules_n']})
        cur = periods[0]
        signs = {'demand': cur['demand'], 'struggle': cur['struggle'], 'own': cur['own'],
                 'lasting': all(p['demand'] and p['struggle'] and p['own'] for p in periods)}
        n_src, n_kinds = proof.get(key, (0, 0)) if kind == DISC else (0, 0)
        if kind == DISC:
            signs['real'] = n_src >= s['evidence_sources'] and n_kinds >= s['evidence_kinds']
        four = all(signs[k] for k in ('demand', 'struggle', 'own', 'lasting'))
        d = decided.get((kind, key))
        status = 'WATCHING'
        if key in have[kind]:
            status = 'HAS A RUNTIME'
        elif d and d[1] == 'PROPOSED':
            status = 'BUILT, WAITING FOR KURT'
        elif d and d[1] == 'NO' and now - d[0] < timedelta(days=s['rest_no']):
            status = 'RESTING (Kurt said no)'
        elif d and d[1] == 'NOT BETTER' and now - d[0] < timedelta(days=s['rest_not_better']):
            status = 'RESTING (test not better)'
        elif main == 'no main field runtime':
            status = 'NO MAIN FIELD RUNTIME'
        elif four and kind == DISC and not signs['real']:
            status = 'NEEDS PROOF IT IS REAL'
        elif four:
            status = 'READY TO BUILD'
        elif cur['demand'] and (cur['struggle'] or cur['own']):
            status = 'PROBE'   # steer the next MLI draw toward this field (P9.14 item 1)
        out.append({'kind': kind, 'key': key, 'label': label, 'code': code, 'main': main,
                    'pass_mark': pass_mark, 'periods': periods, 'signs': signs, 'lessons': n_lessons,
                    'sources': (n_src, n_kinds), 'status': status})
    # cap: proposals open at once, per kind (the two kinds are kept apart)
    for kind in (REAL, DISC):
        open_now = sum(1 for k, d in decided.items() if k[0] == kind and d[1] == 'PROPOSED')
        for r in sorted((r for r in out if r['kind'] == kind and r['status'] == 'READY TO BUILD'),
                        key=lambda r: (-r['periods'][0]['n'], r['key'])):
            if open_now >= s['open_cap']:
                r['status'] = 'READY (queued: proposal cap)'
            else:
                open_now += 1
    order = ['READY TO BUILD', 'NEEDS PROOF IT IS REAL', 'READY (queued: proposal cap)',
             'BUILT, WAITING FOR KURT', 'PROBE', 'WATCHING']
    return sorted(out, key=lambda r: (order.index(r['status']) if r['status'] in order else 9,
                                      -sum(r['signs'].values()), r['key']))


def light(b):
    return '🟢' if b else '⚪'


def detail(r):
    p = r['periods'][0]
    return (f"{p['n']} questions ({p['share']}% of its main field), average grade "
            f"{p['avg'] if p['avg'] is not None else '—'} (pass {r['pass_mark']}), {r['lessons']} lessons, "
            f"{p['gaps']} flagged needing own rules")


def report(results, now, s):
    real = [r for r in results if r['kind'] == REAL]
    disc = [r for r in results if r['kind'] == DISC]
    lines = ['# Sub-field watch', '',
             '> Written by `2-cerebellum/scripts/subfield_watch.py`. Do not edit by hand. '
             'Rule: Conductor P9.14. Numbers: [AUTONOMY.md](../../8-hypothalamus/AUTONOMY.md).', '',
             f'Last checked: {now.astimezone(MANILA).strftime("%Y-%m-%d %H:%M")} Manila · '
             f'review period {s["period"]} days · lasting = {s["periods"]} periods in a row', '',
             'Two kinds, kept apart. A field gets its own sub-field runtime only when all its lights are '
             'green: **demand**, **struggle**, **own rules** and **lasting**; a discovered topic also needs '
             '**real** (independent sources show it exists). Then ATLAS ARCHON builds it, tests it blind '
             'against the main runtime, and asks Kurt yes or no.', '',
             '## Real-world sub-fields (on the official list, ISCED-F)', '',
             '| Field | Main runtime | Demand | Struggle | Own rules | Lasting | Status | Detail |',
             '| --- | --- | --- | --- | --- | --- | --- | --- |']
    for r in real:
        sg = r['signs']
        lines.append(f"| {r['code']} {r['label']} | {r['main']} | {light(sg['demand'])} | "
                     f"{light(sg['struggle'])} | {light(sg['own'])} | {light(sg['lasting'])} | "
                     f"{r['status']} | {detail(r)} |")
    if not real:
        lines.append('| — | — | ⚪ | ⚪ | ⚪ | ⚪ | Nothing to watch yet | No routing-log ticket names an '
                     'official narrow field in the last periods |')
    lines += ['', '## Discovered sub-fields (found by ATLAS ARCHON, not on the official list)', '',
              '| Topic | Closest official field | Main runtime | Demand | Struggle | Own rules | Lasting '
              '| Real | Status | Detail |',
              '| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |']
    for r in disc:
        sg = r['signs']
        lines.append(f"| {r['label']} | {r['code']} | {r['main']} | {light(sg['demand'])} | "
                     f"{light(sg['struggle'])} | {light(sg['own'])} | {light(sg['lasting'])} | "
                     f"{light(sg['real'])} | {r['status']} | {detail(r)}; {r['sources'][0]} independent "
                     f"sources of {r['sources'][1]} kinds |")
    if not disc:
        lines.append('| — | — | — | ⚪ | ⚪ | ⚪ | ⚪ | ⚪ | Nothing to watch yet | No routing-log ticket names '
                     'a discovered topic in the last periods |')
    return '\n'.join(lines) + '\n'


def run(tickets, now=None, write=True, s=None, mains=None, have=None, lessons=None, decided=None, proof=None, mli=None):
    now = now or datetime.now(timezone.utc)
    s = s or settings()
    if mains is None or have is None:
        mains, have = main_runtimes()
    lessons = lesson_counts() if lessons is None else lessons
    decided = decisions() if decided is None else decided
    proof = evidence() if proof is None else proof
    mli = mli_grades() if mli is None else mli
    results = assess(tickets, now, s, mains, have, lessons, decided, proof, mli)
    if write:
        path = os.path.join(ROOT, REPORT)
        os.makedirs(os.path.dirname(path), exist_ok=True)
        open(path, 'w', encoding='utf-8').write(report(results, now, s))
    return results


# ---------------------------------------------------------------- self test
def selftest():
    now = datetime(2026, 12, 24, tzinfo=timezone.utc)
    s = dict(DEFAULTS)
    mains = {'04': 'ATLAS EMPORION 3.0', '07': 'ATLAS TEKTON 3.0', '08': 'ATLAS GEORGOS 3.0',
             '09': 'ATLAS ASKLEPION 3.0'}
    have = {REAL: {'0912'}, DISC: set()}
    n = [0]

    def make(code, name, days_ago, grade, gap, k, topic=''):
        out = []
        for i in range(k):
            n[0] += 1
            body = (f'### Field of study (ISCED-F code and name)\n\n{code} {name}\n\n'
                    f'### Discovered topic (only if no official field fits)\n\n{topic or "_No response_"}\n\n'
                    f'### Final grade (0 to 100)\n\n{grade}\n\n'
                    f'### Needs its own rules, tools or sources?\n\n{"Yes" if gap else "No"}\n')
            when = now - timedelta(days=days_ago + i % 20, hours=1)
            out.append({'number': n[0], 'title': 'Log: x', 'created_at': when.isoformat(), 'body': body})
        return out
    t = []
    for d in (1, 31):
        t += make('0913', 'Nursing and midwifery', d, 80, True, 12)            # real -> READY
        t += make('0411', 'Accounting and taxation', d, 95, False, 15)         # demand only
        t += make('0912', 'Medicine', d, 70, True, 12)                          # has Dr. Meridian
        t += make('0915', 'Therapy and rehabilitation', d, 80, True, 12)       # Kurt said no
        t += make('0914', 'Medical diagnostic technology', d, 80, True, 12)    # ready, cap -> queued
        t += make('0811', 'Crop and livestock production', d, 80, True, 12,
                  'Drone crop spraying')                                         # discovered, proven
        t += make('0811', 'Crop and livestock production', d, 80, True, 12,
                  'Moon-phase planting')                                         # discovered, no proof
    t += make('0732', 'Building and civil engineering', 1, 70, True, 12)        # one-month spike
    t += [{'number': 999, 'title': 'Log: TEST - x', 'created_at': now.isoformat(),
           'body': '### Field of study\n\n0421 Law\n'}]                          # tests never count
    decided = {(REAL, '0915'): (now - timedelta(days=10), 'NO')}
    proof = {slug('Drone crop spraying'): (3, 2), slug('Moon-phase planting'): (1, 1)}
    res = {(r['kind'], r['key']): r for r in run(t, now, False, s, mains, have, {(REAL, '0411'): 1}, decided, proof)}

    def st(kind, key):
        return res.get((kind, key), {}).get('status')
    expect = {(REAL, '0913'): 'READY TO BUILD', (REAL, '0914'): 'READY (queued: proposal cap)',
              (REAL, '0411'): 'WATCHING', (REAL, '0732'): 'PROBE', (REAL, '0912'): 'HAS A RUNTIME',
              (REAL, '0915'): 'RESTING (Kurt said no)',
              (DISC, slug('Drone crop spraying')): 'READY TO BUILD',
              (DISC, slug('Moon-phase planting')): 'NEEDS PROOF IT IS REAL'}
    bad = [f'{k}: {st(*k)} (expected {e})' for k, e in expect.items() if st(*k) != e]
    if (REAL, '0421') in res:
        bad.append('a TEST ticket was counted')
    if (REAL, '0811') in res:
        bad.append('discovered-topic tickets were also counted as the official field')
    mres = {(r['kind'], r['key']): r for r in run(t, now, False, s, mains, have, {}, decided, proof,
             [(now - timedelta(days=3), '04', 60), (now - timedelta(days=5), '04', 62)])}
    if not mres[(REAL, '0411')]['periods'][0]['mli_hard']:
        bad.append('MLI failures in field 04 did not count as hard')
    if res[(REAL, '0732')]['signs']['lasting']:
        bad.append('a one-month spike was called lasting')
    if res[(REAL, '0411')]['signs']['struggle']:
        bad.append('struggle lit although grades pass')
    text = report(list(res.values()), now, s)
    if text.index('## Real-world') > text.index('Drone') or text.index('## Discovered') > text.index('Drone'):
        bad.append('the two kinds are not in separate tables')
    s2 = settings('| Sub-field watch: demand | 7 questions in a period, or 30% of the main runtime\'s '
                  'questions (at least 4) |\n| Sub-field watch: review period | 45 days |\n'
                  '| Discovered sub-field: proof it is real | 4 independent sources, of at least 3 kinds |')
    if (s2['demand_n'], s2['demand_share'], s2['demand_min'], s2['period'],
            s2['evidence_sources'], s2['evidence_kinds']) != (7, 30, 4, 45, 4, 3):
        bad.append('AUTONOMY.md numbers not read')
    ev = evidence('| Drone crop spraying | https://www.a.edu/x | course |\n'
                  '| Drone crop spraying | https://b.org/y | journal |\n'
                  '| Drone crop spraying | https://a.edu/z | course |')
    if ev.get(slug('Drone crop spraying')) != (2, 2):
        bad.append('evidence: the same site was counted twice')
    if bad:
        print('Sub-field watch self-test FAILED:')
        for b in bad:
            print(' -', b)
        sys.exit(1)
    print('Sub-field watch self-test passed (10 cases).')


def main():
    if '--selftest' in sys.argv:
        return selftest()
    s = settings()
    now = datetime.now(timezone.utc)
    if '--issues' in sys.argv:
        tickets = json.load(open(sys.argv[sys.argv.index('--issues') + 1], encoding='utf-8'))
    else:
        tickets = live_issues(now - timedelta(days=s['period'] * s['periods']))
    results = run(tickets, now)
    pick = lambda st: [{'kind': r['kind'], 'field': r['label'], 'closest_official': r['code'],
                        'main': r['main']} for r in results if r['status'] == st]
    probe = sorted({int(r['code'][:2]) or 11 for r in results if r['status'] == 'PROBE'})
    print(json.dumps({'checked': len(results), 'ready_to_build': pick('READY TO BUILD'),
                      'needs_proof_it_is_real': pick('NEEDS PROOF IT IS REAL'),
                      'probe': pick('PROBE'), 'probe_mli_domains': probe}))


if __name__ == '__main__':
    main()
