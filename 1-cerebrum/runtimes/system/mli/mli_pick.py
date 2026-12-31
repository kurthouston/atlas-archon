"""ATLAS MLI 3.0 challenge draw (tools ML-T01 and ML-T02).

Draws a new, random challenge frame for Kurt's challenge class:
Deep Multilevel - Multidisciplinary - Multidimensional - Real-World,
futuristic, past or present Strategic Problem-Solving or combination.

It never writes a challenge. It only picks the frame (fields, levels,
dimensions, time frame, region, archetype, twist, difficulty) and
checks the no-repeat rules against the fingerprint register.

Usage:
    python 1-cerebrum/runtimes/system/mli/mli_pick.py                 # TOOL_RANDOM, fresh seed
    python 1-cerebrum/runtimes/system/mli/mli_pick.py --seed 12345    # TOOL_RANDOM, given seed
    python 1-cerebrum/runtimes/system/mli/mli_pick.py --user-seed 7   # USER_SEED formula (MLI 2.1)
    python 1-cerebrum/runtimes/system/mli/mli_pick.py --level 5       # Kurt names the level
    python 1-cerebrum/runtimes/system/mli/mli_pick.py --register FILE # other register file

Prints one JSON object: the frame, the seed, the method, the
fingerprint line to add to the register, and the rules checked.
"""
import argparse
import csv
import hashlib
import json
import os
import random
import secrets
import sys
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
REGISTER = os.path.join(ROOT, '9-hippocampus', 'mli', 'fingerprints.csv')
MANILA = timezone(timedelta(hours=8))

DOMAINS = {
    1: ('Education', ['teaching', 'school leadership',
        'curriculum and instruction', 'educational assessment',
        'early childhood education', 'special education',
        'educational technology']),
    2: ('Arts and Humanities', ['languages', 'literature', 'history',
        'philosophy', 'theology', 'fine arts', 'music', 'performing arts',
        'design', 'archaeology']),
    3: ('Social Sciences, Journalism and Information', ['psychology',
        'economics', 'political science', 'sociology', 'communication',
        'anthropology', 'journalism', 'library and information science']),
    4: ('Business, Administration and Law', ['accountancy', 'management',
        'marketing', 'finance', 'legal studies', 'human resources',
        'entrepreneurship', 'real estate']),
    5: ('Natural Sciences, Mathematics and Statistics', ['biology',
        'chemistry', 'physics', 'mathematics', 'statistics',
        'earth sciences', 'environmental science']),
    6: ('Information and Communication Technology', ['computer science',
        'information technology', 'information systems',
        'software engineering', 'data science', 'networking',
        'defensive cybersecurity']),
    7: ('Engineering, Manufacturing and Construction', [
        'civil engineering', 'mechanical engineering',
        'electrical engineering', 'chemical engineering', 'architecture',
        'manufacturing and processing', 'construction management']),
    8: ('Agriculture, Forestry, Fisheries and Veterinary', ['agriculture',
        'crop and livestock production', 'forestry',
        'fisheries and aquaculture', 'veterinary medicine']),
    9: ('Health and Welfare', ['nursing', 'medical technology', 'pharmacy',
        'physical therapy', 'social work', 'medicine', 'dentistry',
        'public health', 'midwifery']),
    10: ('Services', ['tourism', 'hospitality', 'criminology', 'transport',
         'sports', 'personal services',
         'occupational health and safety', 'security services']),
    11: ('Generic Programs and Foundational Competencies', [
         'general studies', 'basic skills', 'literacy and numeracy',
         'personal skills and development']),
}
LENSES = {
    12: ('Environmental, Climate and Sustainability Studies', [5, 7, 8]),
    13: ('Defense, Security and Strategic Studies', [10, 3]),
    14: ('Governance, Public Administration and International '
         'Development', [4, 3]),
    15: ('Research, Innovation and Advanced Methodologies', [5, 11]),
    16: ('Skilled Trades, Technical Occupations and Vocational Education',
         [7, 10]),
    17: ('Emerging and Interdisciplinary Fields', None),  # any domain
}
SCALES = ['L1 person or household', 'L2 team, organisation or community',
          'L3 city, province or sector', 'L4 nation',
          'L5 world region or bloc', 'L6 global or planetary']
DIMENSIONS = ['political', 'economic', 'social', 'technological', 'legal',
              'environmental', 'ethical', 'security', 'cultural', 'health',
              'demographic', 'informational']
TIMEFRAMES = ['PAST', 'PRESENT', 'FUTURE', 'PAST+PRESENT', 'PRESENT+FUTURE',
              'PAST+FUTURE', 'PAST+PRESENT+FUTURE']
PAST_ERAS = ['before 500', '500-1500', '1500-1800', '1800-1899',
             '1900-1945', '1946-1989', '1990-2019']
FUTURE_BANDS = ['2030-2035', '2036-2050', '2051-2100']
REGIONS = ['Southeast Asia', 'East Asia', 'South Asia', 'Central Asia',
           'Middle East and North Africa', 'Sub-Saharan Africa',
           'Western Europe', 'Eastern Europe', 'North America',
           'Latin America and the Caribbean', 'Oceania and Pacific islands',
           'Polar regions, oceans, space and other global commons']
ARCHETYPES = [
    'resource scarcity and allocation', 'crisis response and recovery',
    'infrastructure or system transition',
    'market entry or competitive strategy',
    'conflict de-escalation and negotiation',
    'public health system design', 'technology adoption and governance',
    'supply chain resilience', 'institutional reform and anti-corruption',
    'migration and demographic change', 'climate adaptation',
    'food and water security', 'education and workforce transformation',
    'financial stability and debt', 'urban growth and housing',
    'information integrity', 'energy security',
    'cultural heritage versus development',
    'security and deterrence policy (analytical only)',
    'space and frontier resources', 'biodiversity and ocean governance',
    'historical turning-point decision', 'organisational turnaround',
    'justice and rights system design']
TWISTS = ['false premise in the brief', 'conflicting evidence',
          'mid-course shock', 'adversary or rival move',
          'critical data gap', 'ethical dilemma with no clean option',
          'hidden second-order effect']
# Subject depth for Kurt's class (MLI 2.1 reference VI.B, top three)
DEPTHS = ['specialized subject', 'advanced technical subject',
          'cross-disciplinary specialization']
FIELD_COUNT = '2 to 5'  # half size, same level (Kurt, 2026-12-31; ATLAS MLI 6.2A)
FIELDS = ['run', 'date_manila', 'fingerprint_id', 'method', 'seed', 'level',
          'domains', 'disciplines', 'lens', 'scales', 'dimensions',
          'timeframe', 'era', 'future_band', 'region', 'archetype', 'twist',
          'title_hash']


class Picker:
    """TOOL_RANDOM uses Python's random with a shown seed.
    USER_SEED uses the MLI 2.1 formula: for step k = 1, 2, 3...
    pick = ((seed x (k+1)^2 + k) mod list_length) + 1."""

    def __init__(self, method, seed, k0=0):
        self.method, self.seed, self.k = method, seed, k0
        self.rng = random.Random(seed)

    def index(self, n):
        if self.method == 'USER_SEED':
            self.k += 1
            return (self.seed * (self.k + 1) ** 2 + self.k) % n
        return self.rng.randrange(n)

    def choice(self, items):
        return items[self.index(len(items))]

    def sample(self, items, count, weights=None):
        """Pick count different items; on a repeat take the next one."""
        pool = list(items)
        if weights:
            # weight 0.5 = listed once where weight 1.0 is listed twice
            pool = [x for x, w in zip(items, weights)
                    for _ in range(int(round(w * 2)))]
        out = []
        while len(out) < count:
            i = self.index(len(pool))
            while pool[i] in out:
                i = (i + 1) % len(pool)
            out.append(pool[i])
        return out


def draw(p, level=None, probe=None):
    low, high = (int(x) for x in FIELD_COUNT.split(' to '))
    count = p.choice(list(range(low, high + 1)))
    ids = list(DOMAINS)
    weights = [0.5 if d == 11 else 1.0 for d in ids]
    domains = sorted(p.sample(ids, count, weights))
    if probe and probe not in domains:   # PROBE (Conductor P9.14 item 1): the watched field is always in
        domains = sorted(domains[:-1] + [probe]) if len(domains) > 1 else sorted(domains + [probe])
    disciplines = [p.choice(DOMAINS[d][1]) for d in domains]
    lens = ''
    if p.index(4) == 0:  # 25% chance (MLI 2.1 rule kept)
        fits = [k for k, (_, home) in LENSES.items()
                if home is None or set(home) & set(domains)]
        lens = p.choice(fits)
    while True:  # at least 3 scale levels, spanning low to high
        scales = sorted(p.sample(list(range(1, 7)), p.choice([3, 4, 5])))
        if scales[-1] - scales[0] >= 2:
            break
    dims = sorted(p.sample(DIMENSIONS, p.choice([4, 5, 6, 7])),
                  key=DIMENSIONS.index)
    tf = p.choice(TIMEFRAMES)
    era = p.choice(PAST_ERAS) if 'PAST' in tf else ''
    band = p.choice(FUTURE_BANDS) if 'FUTURE' in tf else ''
    depth = p.choice(DEPTHS)
    return {
        'level': level or p.choice([4, 5]),
        'subject_depth': depth,
        'domains': domains,
        'disciplines': disciplines,
        'lens': lens,
        'scales': scales,
        'dimensions': dims,
        'timeframe': tf,
        'era': era,
        'future_band': band,
        'region': p.choice(REGIONS),
        'archetype': p.choice(ARCHETYPES),
        'twist': p.choice(TWISTS),
    }


def key(f):
    return '|'.join([
        '-'.join(map(str, f['domains'])), ';'.join(f['disciplines']),
        str(f['lens']), '-'.join(map(str, f['scales'])),
        ';'.join(f['dimensions']), f['timeframe'], f['era'],
        f['future_band'], f['region'], f['archetype'], f['twist']])


def fingerprint_id(f):
    return 'FP-' + hashlib.sha256(key(f).encode()).hexdigest()[:12]


def load(path):
    if not os.path.exists(path):
        return []
    with open(path, newline='', encoding='utf-8') as fh:
        return [r for r in csv.DictReader(fh) if r.get('fingerprint_id')]


def repeat_reasons(f, past):
    """No-repeat rules R1-R5 (Part 3, rule 3.5). Empty list = new."""
    why = []
    fid = fingerprint_id(f)
    doms = '-'.join(map(str, f['domains']))
    disc = ';'.join(sorted(f['disciplines']))
    for r in past:
        if r['fingerprint_id'] == fid:
            why.append('R1 same fingerprint as run ' + r['run'])
        if (r['archetype'], r['region'], r['timeframe']) == (
                f['archetype'], f['region'], f['timeframe']):
            why.append('R2 same archetype, region and time frame as run '
                       + r['run'])
        if ';'.join(sorted(r['disciplines'].split(';'))) == disc:
            why.append('R4 same discipline set as run ' + r['run'])
    for r in past[-10:]:
        if r['domains'] == doms:
            why.append('R3 same domain set as run ' + r['run'])
    if past:
        last = set(past[-1]['domains'].split('-'))
        allowed = max(2, len(f['domains']) // 2)
        if len(last & set(map(str, f['domains']))) > allowed:
            why.append('R3 shares more than half of its domains '
                       '(or more than 2) with the last run')
    if f['archetype'] in [r['archetype'] for r in past[-5:]]:
        why.append('R5 archetype used in the last 5 runs')
    if f['region'] in [r['region'] for r in past[-3:]]:
        why.append('R5 region used in the last 3 runs')
    return why


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--seed', type=int)
    ap.add_argument('--user-seed', type=int)
    ap.add_argument('--level', type=int, choices=[1, 2, 3, 4, 5])
    ap.add_argument('--register', default=REGISTER)
    ap.add_argument('--probe', type=int, choices=range(1, 12),
                    help='MLI domain the sub-field watch wants probed (P9.14 item 1)')
    a = ap.parse_args()
    past = load(a.register)
    if a.user_seed is not None:
        method, seed = 'USER_SEED', a.user_seed
    else:
        method = 'TOOL_RANDOM'
        seed = a.seed if a.seed is not None else secrets.randbelow(10 ** 12)
    rejected = []
    for attempt in range(500):
        if method == 'USER_SEED':
            p = Picker(method, seed, k0=attempt * 100)
        else:
            p = Picker(method, seed + attempt)
        f = draw(p, a.level, a.probe)
        why = repeat_reasons(f, past)
        if not why:
            break
        rejected.append(why[0])
    else:
        print(json.dumps({'status': 'BLOCKED',
                          'reason': 'no new frame in 500 draws',
                          'rejected': rejected[:20]}, indent=2))
        sys.exit(2)
    run = str(len(past) + 1)
    now = datetime.now(MANILA).strftime('%Y-%m-%d %H:%M')
    row = {'run': run, 'date_manila': now, 'fingerprint_id':
           fingerprint_id(f), 'method': method,
           'seed': (f'{seed}+{attempt}' if method == 'TOOL_RANDOM'
                    else f'{seed}@k{attempt * 100}'),
           'level': f['level'], 'domains': '-'.join(map(str, f['domains'])),
           'disciplines': ';'.join(f['disciplines']), 'lens': f['lens'],
           'scales': '-'.join(map(str, f['scales'])),
           'dimensions': ';'.join(f['dimensions']),
           'timeframe': f['timeframe'], 'era': f['era'],
           'future_band': f['future_band'], 'region': f['region'],
           'archetype': f['archetype'], 'twist': f['twist'],
           'title_hash': ''}
    frame = dict(f)
    frame['domain_names'] = [DOMAINS[d][0] for d in f['domains']]
    frame['lens_name'] = LENSES[f['lens']][0] if f['lens'] else ''
    frame['scale_names'] = [SCALES[s - 1] for s in f['scales']]
    print(json.dumps({
        'status': 'NEW',
        'run': run,
        'method': method,
        'seed_shown': row['seed'],
        'draws_rejected_as_repeats': len(rejected),
        'rules_checked': ['R1', 'R2', 'R3', 'R4', 'R5'],
        'probe': a.probe or '',
        'size': 'HALF',
        'frame': frame,
        'register_columns': FIELDS,
        'register_row': row,
    }, indent=2))


if __name__ == '__main__':
    main()
