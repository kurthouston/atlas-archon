"""ATLAS ARCHON sub-field watch (Kurt's request, 2026-12-24 15:38).

Decides WHEN a narrower field of study has outgrown its main field
runtime and deserves its own sub-field runtime (Conductor P9.14). It
counts four signs for every narrow field (ISCED-F 4-digit code) seen in
the ROUTING LOG, per review period:

  1 DEMAND     enough real questions land in that field
  2 STRUGGLE   the main runtime does worse there (grades or lessons)
  3 OWN RULES  answers needed rules, tools or sources the main
               runtime does not have
  4 LASTING    signs 1 to 3 held in two review periods in a row

Only when all four are lit is a field READY TO BUILD. The build, the
blind test, the map and the plain explanation, and Kurt's yes or no
happen in the scheduled run (scheduled-run.md, step 15). This script
only counts; it never builds, merges or deletes anything.

    python 2-cerebellum/scripts/subfield_watch.py --issues issues.json
        issues.json: routing-log issues as a JSON list of
        {"number", "title", "created_at", "body"}
    python 2-cerebellum/scripts/subfield_watch.py            # live (needs GITHUB_TOKEN)
    python 2-cerebellum/scripts/subfield_watch.py --selftest # built-in tests

Writes 9-hippocampus/subfields/watch.md and prints one JSON line with
the fields that are READY TO BUILD.
"""
import glob
import json
import os
import re
import sys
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

# Defaults; AUTONOMY.md rows override them (Kurt can change any number there).
DEFAULTS = {'period': 30, 'demand_n': 10, 'demand_share': 20, 'demand_min': 5,
            'struggle_lessons': 3, 'own_rules_n': 3, 'periods': 2, 'rest_no': 90,
            'rest_not_better': 30, 'open_cap': 1, 'pass': 85, 'pass_high': 90}
HIGH_STAKES = ('04', '09')  # law and money, health: pass mark for health, legal, money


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
    return s


# ---------------------------------------------------------------- inputs
def section(body, label):
    """Value under a GitHub issue-form heading that starts with label."""
    m = re.search(r'^###\s*' + re.escape(label) + r'[^\n]*\n+(.*?)(?=^###|\Z)', body or '', re.M | re.S)
    v = (m.group(1).strip() if m else '')
    return '' if v in ('_No response_', 'None') else v


def parse_ticket(t):
    body = t.get('body') or ''
    field = section(body, 'Field of study')
    m = re.search(r'\b(\d{4})\b\s*([^\n]*)', field)
    if not m:
        return None
    grade = re.search(r'\b(\d{1,3})\b', section(body, 'Final grade'))
    gap = section(body, 'Needs its own rules').lower()
    return {'code': m.group(1), 'name': m.group(2).strip(' -—:') or m.group(1),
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
    """broad code (2 digits) -> main field runtime name; plus codes that already have a sub-field runtime."""
    mains, have = {}, set()
    for card in glob.glob(os.path.join(ROOT, '1-cerebrum/runtimes/field/*/README.md')):
        t = open(card, encoding='utf-8').read()
        name = re.search(r'^\| Name \| (.+?) \|$', t, re.M)
        isced = re.search(r'^\| ISCED Fields \| (\d{2})', t, re.M)
        if name and isced:
            mains[isced.group(1)] = name.group(1).split(' — ')[0]
    for card in glob.glob(os.path.join(ROOT, '1-cerebrum/runtimes/field/*/subfields/*/README.md')):
        level = re.search(r'^\| Field Level \| .*?(\d{4})', open(card, encoding='utf-8').read(), re.M)
        if level:
            have.add(level.group(1))
    return mains, have


def lesson_counts(text=None):
    text = read('9-hippocampus/lessons.md') if text is None else text
    text = re.split(r'^#+ .*Retired', text, flags=re.M)[0]
    out = {}
    for line in text.splitlines():
        if line.startswith('- '):
            for code in re.findall(r'\(field (\d{4})\)', line):
                out[code] = out.get(code, 0) + 1
    return out


def decisions(text=None):
    """field code -> (date, decision) of the latest decision."""
    text = read(DECISIONS) if text is None else text
    out = {}
    for line in text.splitlines():
        c = [x.strip() for x in line.strip().strip('|').split('|')]
        if len(c) >= 4 and re.match(r'\d{4}\b', c[0]) and re.match(r'\d{4}-\d\d-\d\d', c[2]):
            out[c[0][:4]] = (datetime.fromisoformat(c[2][:10]).replace(tzinfo=MANILA), c[3].upper())
    return out


# ---------------------------------------------------------------- the four signs
def assess(tickets, now, s, mains, have, lessons, decided):
    P = timedelta(days=s['period'])
    rows = [r for r in (parse_ticket(t) for t in tickets) if r and not r['test']]
    windows = [(now - P * (i + 1), now - P * i) for i in range(s['periods'])]
    seen = sorted({r['code'] for r in rows if r['date'] >= windows[-1][0]})
    out = []
    for code in seen:
        broad = code[:2]
        main = mains.get(broad, 'no main field runtime')
        names = [r['name'] for r in rows if r['code'] == code]
        name = max(set(names), key=names.count)
        pass_mark = s['pass_high'] if broad in HIGH_STAKES else s['pass']
        periods = []
        for start, end in windows:
            mine = [r for r in rows if r['code'] == code and start <= r['date'] < end]
            parent = [r for r in rows if r['code'][:2] == broad and start <= r['date'] < end]
            grades = [r['grade'] for r in mine if r['grade'] is not None]
            avg = round(sum(grades) / len(grades), 1) if grades else None
            share = round(100 * len(mine) / len(parent)) if parent else 0
            demand = len(mine) >= s['demand_n'] or (share >= s['demand_share'] and len(mine) >= s['demand_min'])
            struggle = (avg is not None and avg < pass_mark) or lessons.get(code, 0) >= s['struggle_lessons']
            own = sum(r['gap'] for r in mine) >= s['own_rules_n']
            periods.append({'n': len(mine), 'share': share, 'avg': avg, 'gaps': sum(r['gap'] for r in mine),
                            'demand': demand, 'struggle': struggle, 'own': own})
        cur = periods[0]
        lasting = all(p['demand'] and p['struggle'] and p['own'] for p in periods)
        signs = {'demand': cur['demand'], 'struggle': cur['struggle'], 'own': cur['own'], 'lasting': lasting}
        status = 'WATCHING'
        d = decided.get(code)
        if code in have:
            status = 'HAS A RUNTIME'
        elif d and d[1] == 'PROPOSED':
            status = 'BUILT, WAITING FOR KURT'
        elif d and d[1] == 'NO' and now - d[0] < timedelta(days=s['rest_no']):
            status = 'RESTING (Kurt said no)'
        elif d and d[1] == 'NOT BETTER' and now - d[0] < timedelta(days=s['rest_not_better']):
            status = 'RESTING (test not better)'
        elif main == 'no main field runtime':
            status = 'NO MAIN FIELD RUNTIME'
        elif all(signs.values()):
            status = 'READY TO BUILD'
        out.append({'code': code, 'name': name, 'main': main, 'pass_mark': pass_mark,
                    'periods': periods, 'signs': signs, 'lessons': lessons.get(code, 0), 'status': status})
    # cap: only so many proposals open at once
    open_now = sum(r['status'] == 'BUILT, WAITING FOR KURT' for r in out) + \
        sum(1 for c, d in decided.items() if d[1] == 'PROPOSED' and c not in seen)
    for r in sorted((r for r in out if r['status'] == 'READY TO BUILD'),
                    key=lambda r: (-r['periods'][0]['n'], r['code'])):
        if open_now >= s['open_cap']:
            r['status'] = 'READY (queued: proposal cap)'
        else:
            open_now += 1
    order = ['READY TO BUILD', 'READY (queued: proposal cap)', 'BUILT, WAITING FOR KURT', 'WATCHING']
    return sorted(out, key=lambda r: (order.index(r['status']) if r['status'] in order else 9,
                                      -sum(r['signs'].values()), r['code']))


def light(b):
    return '🟢' if b else '⚪'


def report(results, now, s):
    lines = ['# Sub-field watch', '',
             '> Written by `2-cerebellum/scripts/subfield_watch.py`. Do not edit by hand. '
             'Rule: Conductor P9.14. Numbers: [AUTONOMY.md](../../8-hypothalamus/AUTONOMY.md).', '',
             f'Last checked: {now.astimezone(MANILA).strftime("%Y-%m-%d %H:%M")} Manila · '
             f'review period {s["period"]} days · lasting = {s["periods"]} periods in a row', '',
             'A narrow field gets its own sub-field runtime only when all four lights are green: '
             '**demand** (enough real questions), **struggle** (the main runtime does worse there), '
             '**own rules** (answers needed rules, tools or sources the main runtime lacks) and '
             '**lasting** (all three held in every period). Then ATLAS ARCHON builds it, tests it '
             'blind against the main runtime, and asks Kurt yes or no.', '',
             '| Field | Main runtime | Demand | Struggle | Own rules | Lasting | Status | Detail |',
             '| --- | --- | --- | --- | --- | --- | --- | --- |']
    for r in results:
        p = r['periods'][0]
        sg = r['signs']
        lines.append(
            f"| {r['code']} {r['name']} | {r['main']} | {light(sg['demand'])} | {light(sg['struggle'])} | "
            f"{light(sg['own'])} | {light(sg['lasting'])} | {r['status']} | "
            f"{p['n']} questions ({p['share']}% of its main field), average grade "
            f"{p['avg'] if p['avg'] is not None else '—'} (pass {r['pass_mark']}), {r['lessons']} lessons, "
            f"{p['gaps']} flagged needing own rules |")
    if not results:
        lines.append('| — | — | ⚪ | ⚪ | ⚪ | ⚪ | Nothing to watch yet | No routing-log ticket names a narrow field '
                     'in the last two periods |')
    return '\n'.join(lines) + '\n'


def run(tickets, now=None, write=True, s=None, mains=None, have=None, lessons=None, decided=None):
    now = now or datetime.now(timezone.utc)
    s = s or settings()
    if mains is None or have is None:
        mains, have = main_runtimes()
    lessons = lesson_counts() if lessons is None else lessons
    decided = decisions() if decided is None else decided
    results = assess(tickets, now, s, mains, have, lessons, decided)
    if write:
        path = os.path.join(ROOT, REPORT)
        os.makedirs(os.path.dirname(path), exist_ok=True)
        open(path, 'w', encoding='utf-8').write(report(results, now, s))
    return results


# ---------------------------------------------------------------- self test
def selftest():
    now = datetime(2026, 12, 24, tzinfo=timezone.utc)
    s = dict(DEFAULTS)
    mains = {'04': 'ATLAS EMPORION 3.0', '07': 'ATLAS TEKTON 3.0', '09': 'ATLAS ASKLEPION 3.0'}
    have = {'0912'}
    n = [0]

    def make(code, name, days_ago, grade, gap, k):
        out = []
        for i in range(k):
            n[0] += 1
            body = (f'### Field of study (ISCED-F code and name)\n\n{code} {name}\n\n'
                    f'### Final grade (0 to 100)\n\n{grade}\n\n'
                    f'### Needs its own rules, tools or sources?\n\n{"Yes - dosing tables" if gap else "No"}\n')
            when = now - timedelta(days=days_ago + i % 20, hours=1)
            out.append({'number': n[0], 'title': 'Log: x', 'created_at': when.isoformat(), 'body': body})
        return out
    t = []
    t += make('0913', 'Nursing and midwifery', 1, 80, True, 12)    # period 1
    t += make('0913', 'Nursing and midwifery', 31, 82, True, 11)   # period 2 -> READY
    t += make('0411', 'Accounting and taxation', 1, 95, False, 15)  # demand only
    t += make('0411', 'Accounting and taxation', 31, 96, False, 15)
    t += make('0732', 'Building and civil engineering', 1, 70, True, 12)  # spike: period 1 only
    t += make('0912', 'Medicine', 1, 70, True, 12)                   # already has Dr. Meridian
    t += make('0912', 'Medicine', 31, 70, True, 12)
    t += make('0915', 'Therapy and rehabilitation', 1, 80, True, 12)  # declined recently
    t += make('0915', 'Therapy and rehabilitation', 31, 80, True, 12)
    t += make('0914', 'Medical diagnostic and treatment technology', 1, 80, True, 12)  # ready, but cap
    t += make('0914', 'Medical diagnostic and treatment technology', 31, 80, True, 12)
    t += [{'number': 999, 'title': 'Log: TEST - x', 'created_at': now.isoformat(),
           'body': '### Field of study\n\n0421 Law\n'}]                # tests never count
    decided = {'0915': (now - timedelta(days=10), 'NO')}
    lessons = {'0411': 1}
    res = {r['code']: r for r in run(t, now, False, s, mains, have, lessons, decided)}
    expect = {'0913': 'READY TO BUILD', '0914': 'READY (queued: proposal cap)', '0411': 'WATCHING',
              '0732': 'WATCHING', '0912': 'HAS A RUNTIME', '0915': 'RESTING (Kurt said no)'}
    bad = [f'{c}: {res.get(c, {}).get("status")} (expected {e})' for c, e in expect.items()
           if res.get(c, {}).get('status') != e]
    if '0421' in res:
        bad.append('0421: a TEST ticket was counted')
    if res['0411']['signs']['struggle']:
        bad.append('0411: struggle lit although grades pass')
    if res['0732']['signs']['lasting']:
        bad.append('0732: a one-period spike was called lasting')
    # thresholds come from AUTONOMY.md text
    s2 = settings('| Sub-field watch: demand | 7 questions in a period, or 30% of the main runtime\'s '
                  'questions (at least 4) |\n| Sub-field watch: review period | 45 days |')
    if (s2['demand_n'], s2['demand_share'], s2['demand_min'], s2['period']) != (7, 30, 4, 45):
        bad.append('AUTONOMY.md numbers not read')
    if bad:
        print('Sub-field watch self-test FAILED:')
        for b in bad:
            print(' -', b)
        sys.exit(1)
    print('Sub-field watch self-test passed (6 cases).')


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
    ready = [{'code': r['code'], 'name': r['name'], 'main': r['main']}
             for r in results if r['status'] == 'READY TO BUILD']
    print(json.dumps({'checked': len(results), 'ready_to_build': ready}))


if __name__ == '__main__':
    main()
