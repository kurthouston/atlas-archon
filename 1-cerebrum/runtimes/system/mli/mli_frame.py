"""ATLAS MLI answer frame (Kurt, 2026-12-31: "I will only settle for 85 and above").

Turns a challenge card into a numbered answer skeleton, then refuses release
until every slot is filled (or its gap is stated), the front page is short,
every execution item points to a section, the release checks are answered
with proof and no placeholder is left.

Real proof (Kurt, 2026-12-31, Phase 1; ATLAS MLI 2.14): a PASS names a real
section and quotes words that are really in it: [D1.1] "the words". "PASS,
see above" is refused. N/A gives its reason: N/A (why it does not apply here).

Done first and top lessons (Kurt, 2026-12-31, Phase 3; ATLAS MLI 2.15): each
deliverable says what done means, what must not happen and how it is checked,
before any solving. The mark shows if that was changed later. Each top lesson
(top_lessons.py --table) needs the same real proof as a release check.

The card and the answer live in the run's workspace only and are never
kept (ATLAS MLI Part 3, 3.6). This script reads them; it stores nothing.

    python -I mli_frame.py skeleton CARD.md ANSWER.md --lessons LESSONS.md
    python -I mli_frame.py done CARD.md ANSWER.md      # before solving: "done" is written; prints its mark
    python -I mli_frame.py check CARD.md ANSWER.md --done MARK [--front-max 400]
    python -I mli_frame.py selftest

Answer checks (Kurt, 2026-12-31: "I need to do what has not been done now. and
going forward"; ATLAS MLI 2.16). Four mistakes kept coming back although a lesson
covered them, so code now looks for them: a stale quote in a proof row; a main part
that is too long (BODY_MAX words before the annexes); and the three tables
[A-facts], [A-law] and [A-shared], plus [A-range] for the front page. A yes in a
table is not proof that it is right: the grader still checks that.

    python -I mli_frame.py reader ANSWER.md COPY.md    # the reader's copy, without the internal tables

Fewer helpers (Kurt, 2026-12-31 21:21; ATLAS MLI 2.18): three more tables for mistakes
that graders kept naming, so a script finds them before a helper is used: [A-promises]
(cost and payer of every promise), [A-misses] (a goal the plan misses) and [A-supply]
(people and things: need, supply, from when).

Card size (Kurt, 2026-12-31: "half the size but same level"; ATLAS MLI 6.2A):
skeleton refuses a card outside SIZE. A size Kurt names himself: --any-size.

Card conventions (ATLAS MLI 4.4A): level deliverables are numbered
"(1.1) text; (1.2) text" and section 7 EXECUTION REQUIREMENTS lists the
final submission items as "1 text; 2 text" or one per line ("1. text").
"""
import argparse
import hashlib
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
CHECKLIST = os.path.join(HERE, 'release-checklist.md')
MIN_WORDS = 15
QUOTE_WORDS = 4       # a proof quote has at least this many words
REASON_WORDS = 4      # an N/A reason has at least this many words
QUOTE_REUSE = 2       # one quote may prove at most this many checks
SIZE = {'required answers': '10 to 12', 'submission items': '5 to 8', 'constraints': '4 to 5'}
STAGE_MIN = 2         # required answers in each of the five stages, at least
FRONT_MAX = 400       # words on the front page
BODY_MAX = 5000       # words before the annexes
FACTS_MIN = 5         # rows of [A-facts], at least
DONE_WORDS = 3        # each cell of the "Done first" table has at least this many words


def read(p):
    with open(p, encoding='utf-8') as f:
        return f.read()


def deliverables(card):
    """(L.n) items, in card order, first text wins."""
    out = {}
    for m in re.finditer(r'\((\d)\.(\d{1,2})\)\s*([^;\n]+?)(?=;|\.\s*$|\n|\s*\(\d\.\d)', card, re.M):
        key = f'D{m.group(1)}.{m.group(2)}'
        out.setdefault(key, m.group(3).strip(' .;'))
    return out


def execution_items(card):
    """Numbered items of section 7 EXECUTION REQUIREMENTS."""
    m = re.search(r'EXECUTION REQUIREMENTS\**\s*(.*?)(?=\n[^\n]*COMPLETION GATE|\Z)', card, re.S)
    if not m:
        return {}
    block = m.group(1)
    block = block.split('Do not replace')[0]
    items = {}
    for n, text in re.findall(r'^\s*(\d{1,2})[.)]\s+(.+)$', block, re.M):
        items.setdefault(f'E{int(n)}', text.strip(' .;'))
    if not items:
        for n, text in re.findall(r'(?:^|;)\s*(\d{1,2})\s+([^;]+)', block):
            items.setdefault(f'E{int(n)}', text.strip(' .;\n'))
    return items


def constraints(card):
    """Numbered items of section 4 CRITICAL CONSTRAINTS."""
    m = re.search(r'CRITICAL CONSTRAINTS\**\s*(.*?)(?=\n[^\n]*ASSESSMENT FRAMEWORK|\Z)', card, re.S)
    if not m:
        return []
    return re.findall(r'^\s*\d{1,2}[.)]\s+(.+)$', m.group(1), re.M) or \
        re.findall(r'(?:^|;)\s*\d{1,2}\s+([^;]+)', m.group(1))


def size_errors(card):
    """Half size, same level: too big and too small are both refused."""
    d = deliverables(card)
    have = {'required answers': len(d), 'submission items': len(execution_items(card)),
            'constraints': len(constraints(card))}
    errs = []
    for k, n in have.items():
        low, high = (int(x) for x in SIZE[k].split(' to '))
        if not low <= n <= high:
            errs.append(f'card size: {n} {k} (must be {SIZE[k]})')
    for s in range(1, 6):
        n = sum(k.startswith(f'D{s}.') for k in d)
        if n < STAGE_MIN:
            errs.append(f'card size: stage {s} has {n} required answers (at least {STAGE_MIN})')
    if 'CRITICAL' not in ' '.join(constraints(card)):
        errs.append('card: no constraint is marked CRITICAL')
    return errs


def checklist_ids():
    if not os.path.exists(CHECKLIST):
        return []
    return re.findall(r'^\| (C\d{2}) \|', read(CHECKLIST), re.M)


def skeleton(card_text, lessons=''):
    d, e, c = deliverables(card_text), execution_items(card_text), checklist_ids()
    s = ['# Answer', '',
         '**Completion status:** TODO (COMPLETED, or PARTIAL with each gap named)', '',
         '## FRONT', '',
         'TODO: plain summary for the owner: the decision, why, money, how sure, '
         f'the first steps. At most {FRONT_MAX} words; abbreviations defined once; '
         'no internal terms.', '']
    s += ['## Done first', '',
          '| Deliverable | Done means | Must not happen | Checked by |', '| --- | --- | --- | --- |']
    s += [f'| [{k}] {t.replace("|", "/")} | TODO | TODO | TODO |' for k, t in d.items()] + ['']
    for k, t in d.items():
        s += [f'## [{k}] {t}', '', 'TODO', '']
    s += ['## Execution map', '', '| Item | Where |', '| --- | --- |']
    s += [f'| [{k}] {t} | TODO: [D?.?] or [A-?] |' for k, t in e.items()]
    s += ['', '## Annexes (models, ledger, sources, tables)', '',
          'Annex headings start "## [A-<name>]".', '',
          '## [A-facts] Facts looked up', '',
          'The facts the decision rests on. Opened is YES (the original page was opened) or (verify).', '',
          '| Fact | Exact words or figure on the page | Original source | Opened |', '| --- | --- | --- | --- |',
          '| TODO | TODO | TODO: link | TODO: YES or (verify) |', '',
          '## [A-law] Law and safety limits behind each step', '',
          'One row per step that a law or a safety limit governs. None: write "N/A (why)" on one line instead.', '',
          '| Step | Act or standard, and section | Version date | Opened |', '| --- | --- | --- | --- |',
          '| TODO | TODO | TODO | TODO: YES or (verify) |', '',
          '## [A-shared] Assumptions used in two or more places', '',
          'The same value must stand in every section named. State the time lag of anything that must be built or trained first.', '',
          '| Assumption | Value as written | Sections |', '| --- | --- | --- |',
          '| TODO | TODO | TODO: [D?.?] [A-?] |', '',
          '## [A-range] Front page figures with their range', '',
          'Every modelled figure on the front page. The front page carries the middle result, not a better base case.', '',
          '| Figure as written on the front page | Base case | Middle run | Low to high |', '| --- | --- | --- | --- |',
          '| TODO | TODO | TODO | TODO |', '',
          '## [A-promises] Every promise, its cost and its payer', '',
          'One row per promise, service, response or reserve in the answer, small and emergency ones too. '
          'The amount stands as written in the ledger section named. No cost: write "0 (why)".', '',
          '| Promise | One payer | Amount as written | Ledger section |', '| --- | --- | --- | --- |',
          '| TODO | TODO | TODO | TODO: [A-?] |', '',
          '## [A-misses] Goals of the brief that the plan misses', '',
          'One row per goal missed in any case shown. None: write "N/A (why)" on one line instead.', '',
          '| Goal | Gap | Lever that closes it | Cost | Owner | Date |', '| --- | --- | --- | --- | --- | --- |',
          '| TODO | TODO | TODO | TODO | TODO | TODO |', '',
          '## [A-supply] People and things: need and supply', '',
          'Every kind of people, places or tools the plan needs. None: write "N/A (why)" on one line instead.', '',
          '| What | Need | Supply | From when |', '| --- | --- | --- | --- |',
          '| TODO | TODO | TODO | TODO |', '']
    if lessons:
        s += ['## Top lessons', '', lessons.strip(), '']
    s += [
          '## Release checks', '',
          '| Check | Result | Where |', '| --- | --- | --- |']
    s += [f'| {k} | TODO: PASS or N/A (reason) | TODO: [section] "exact words from it" |' for k in c]
    return '\n'.join(s) + '\n', d, e, c


def sections(answer):
    """heading id -> body text."""
    parts = re.split(r'^## ', answer, flags=re.M)
    out = {}
    for p in parts[1:]:
        head, _, body = p.partition('\n')
        m = re.match(r'\[([A-Z][\w.\-]*)\]', head)
        key = m.group(1) if m else head.strip()
        out[key] = body.strip()
    return out


def words(t):
    return len(re.findall(r"[A-Za-z0-9][\w'.%-]*", t))


def plain(t):
    """Text without Markdown marks, table bars, curly quotes and extra spaces."""
    t = t.translate(str.maketrans({'\u201c': '"', '\u201d': '"', '\u2019': "'", '\u2018': "'", '\u00a0': ' '}))
    t = re.sub(r'\[([^\]]+)\]\([^)]+\)', r'\1', t)
    return ' '.join(re.sub(r'[*_`|]', ' ', t).split()).lower()


def done_errors(sec, d):
    """Each deliverable: what done means, what must not happen, how it is checked."""
    errs, table = [], sec.get('Done first', '')
    for k in d:
        m = re.search(r'^\|\s*\[' + re.escape(k) + r'\][^|]*\|([^|]*)\|([^|]*)\|([^|]*)\|\s*$', table, re.M)
        if not m:
            errs.append(f'done first: no row for [{k}]')
            continue
        thin = [n for n, c in zip(('done means', 'must not happen', 'checked by'), m.groups())
                if words(c) < DONE_WORDS or 'TODO' in c]
        if thin:
            errs.append(f'done first [{k}]: {", ".join(thin)} not filled ({DONE_WORDS} words or more)')
    return errs


def done_mark(sec):
    """Fingerprint of the Done first rows, without later "Changed:" lines."""
    rows = [plain(l) for l in sec.get('Done first', '').split('\n') if l.startswith('| [')]
    return hashlib.sha256('\n'.join(rows).encode('utf-8')).hexdigest()[:12]


def lesson_errors(sec):
    """Each top lesson is shown with a real quote, or is N/A with a reason."""
    errs, used = [], {}
    for l in sec.get('Top lessons', '').split('\n'):
        m = re.match(r'^\|\s*(L\d+)\s*\|.*\|\s*([^|]*?)\s*\|\s*$', l)
        if not m:
            continue
        k, where = m.groups()
        if where.startswith('N/A'):
            if words(where[3:]) < REASON_WORDS:
                errs.append(f'top lesson {k}: N/A needs its reason ({REASON_WORDS} words or more)')
            continue
        at = re.search(r'\[([A-Z][\w.\-]*)\]', where)
        body = sec.get(at.group(1)) if at else None
        quotes = re.findall(r'"([^"]+)"', where.replace('\u201c', '"').replace('\u201d', '"'))
        good = [q for q in quotes if body and words(q) >= QUOTE_WORDS and plain(q) in plain(body)]
        if not good:
            errs.append(f'top lesson {k}: show it with a real section and {QUOTE_WORDS} words or more that are '
                        'really in it, or N/A with a reason')
        for q in {plain(x) for x in good}:
            used.setdefault(q, []).append(k)
    errs += [f'one quote shows {len(ks)} lessons ({", ".join(ks)}): at most {QUOTE_REUSE}'
             for ks in used.values() if len(ks) > QUOTE_REUSE]
    return errs


def rows(body, cells):
    """Data rows of a table with this many cells (header and rule lines left out)."""
    out = []
    for l in body.split('\n'):
        if not l.startswith('|') or re.match(r'^\|[\s:|-]+\|$', l):
            continue
        c = [x.strip() for x in l.strip().strip('|').split('|')]
        if len(c) == cells:
            out.append(c)
    return out[1:]


def stale_quotes(sec, already=()):
    """Every quote in a proof row must be in the section named before it, not only one of them."""
    errs = []
    for table in ('Top lessons', 'Release checks'):
        for l in sec.get(table, '').split('\n'):
            if not re.match(r'^\|\s*(L\d+|C\d{2})\s*\|', l):
                continue
            cell = l.rstrip().rstrip('|').rsplit('|', 1)[-1].replace('\u201c', '"').replace('\u201d', '"')
            at = None
            for m in re.finditer(r'\[([A-Z][\w.\-]*)\]|"([^"]+)"', cell):
                if m.group(1):
                    at = m.group(1)
                elif at in sec and plain(m.group(2)) not in plain(sec[at]):
                    k = re.match(r'^\|\s*(L\d+|C\d{2})', l).group(1)
                    if any(k in x for x in already):
                        continue      # this row is refused already
                    errs.append(f'{table} {k}: stale quote, not in [{at}]: "{m.group(2)[:50]}"')
    return errs


def table_errors(sec, answer):
    """The four tables behind mistakes that kept coming back (ATLAS MLI 2.16)."""
    errs = []
    body = answer.split('\n## Annexes', 1)[0]
    if words(body) > BODY_MAX:
        errs.append(f'main part has {words(body)} words before the annexes (limit {BODY_MAX}): move detail to an annex')
    for k in ('A-facts', 'A-law', 'A-shared', 'A-range'):
        if k not in sec:
            errs.append(f'[{k}] table missing')
    facts = rows(sec.get('A-facts', ''), 4)
    if 'A-facts' in sec and len(facts) < FACTS_MIN:
        errs.append(f'[A-facts] has {len(facts)} rows (at least {FACTS_MIN})')
    for c in facts:
        if 'http' not in c[2]:
            errs.append(f'[A-facts] no source link: {c[0][:40]}')
    law = rows(sec.get('A-law', ''), 4)
    if 'A-law' in sec and not law:
        m = re.search(r'^N/A(.*)$', sec['A-law'], re.M)
        if not m or words(m.group(1)) < REASON_WORDS:
            errs.append('[A-law] needs its rows, or "N/A (why)" on one line')
    for name, rr in (('A-facts', facts), ('A-law', law)):
        for c in rr:
            if c[3] not in ('YES', '(verify)'):
                errs.append(f'[{name}] last cell must be YES or (verify): {c[0][:40]}')
    shared = rows(sec.get('A-shared', ''), 3)
    if 'A-shared' in sec and not shared:
        errs.append('[A-shared] needs at least one assumption')
    for c in shared:
        at = re.findall(r'\[([A-Z][\w.\-]*)\]', c[2])
        if len(at) < 2:
            errs.append(f'[A-shared] name two or more sections: {c[0][:40]}')
        for a in at:
            if a not in sec or plain(c[1]) not in plain(sec[a]):
                errs.append(f'[A-shared] "{c[1][:30]}" is not in [{a}]: {c[0][:40]}')
    rng = rows(sec.get('A-range', ''), 4)
    if 'A-range' in sec and not rng:
        errs.append('[A-range] needs the modelled figures of the front page')
    for c in rng:
        if plain(c[0]) not in plain(sec.get('FRONT', '')):
            errs.append(f'[A-range] figure is not on the front page as written: {c[0][:40]}')
        if len(re.findall(r'\d[\d,.]*', c[3])) < 2:
            errs.append(f'[A-range] needs a low and a high: {c[0][:40]}')
    return errs + plan_errors(sec)


def plan_errors(sec):
    """Costs, missed goals and supply: found by code before a helper is used (ATLAS MLI 2.18)."""
    errs, cells = [], {'A-promises': 4, 'A-misses': 6, 'A-supply': 4}
    got = {}
    for k, n in cells.items():
        if k not in sec:
            errs.append(f'[{k}] table missing')
            continue
        got[k] = rows(sec[k], n)
        if not got[k]:
            m = re.search(r'^N/A(.*)$', sec[k], re.M)
            if k == 'A-promises' or not m or words(m.group(1)) < REASON_WORDS:
                errs.append(f'[{k}] needs its rows' + ('' if k == 'A-promises' else ', or "N/A (why)" on one line'))
        for c in got[k]:
            if not all(words(x) for x in c):
                errs.append(f'[{k}] empty cell: {c[0][:40]}')
    for c in got.get('A-promises', []):
        if not re.search(r'\d', c[2]):
            errs.append(f'[A-promises] no amount: {c[0][:40]}')
            continue
        if re.match(r'0\b(?![.,]\d)', c[2]):
            if words(c[2]) < REASON_WORDS:
                errs.append(f'[A-promises] 0 needs its reason: {c[0][:40]}')
            continue
        at = re.search(r'\[([A-Z][\w.\-]*)\]', c[3])
        body = plain(sec.get(at.group(1), '')) if at and at.group(1) not in cells else ''
        if not re.search(r'(?<![\w.,])' + re.escape(plain(c[2])) + r'(?![\w]|[.,]\d)', body):
            errs.append(f'[A-promises] amount "{c[2][:30]}" is not in the ledger section named: {c[0][:40]}')
    for c in got.get('A-misses', []):
        for i, name in ((1, 'gap'), (3, 'cost'), (5, 'date')):
            if not re.search(r'\d', c[i]):
                errs.append(f'[A-misses] {name} needs a number: {c[0][:40]}')
    for c in got.get('A-supply', []):
        if not re.search(r'\d', c[1]) or not re.search(r'\d', c[2]):
            errs.append(f'[A-supply] need and supply both need a number: {c[0][:40]}')
        if not re.search(r'\d', c[3]):
            errs.append(f'[A-supply] "from when" needs a date or month: {c[0][:40]}')
    return errs


def reader_copy(answer):
    """The answer without the tables that only the run and the grader need."""
    parts = re.split(r'(?=^## )', answer, flags=re.M)
    inner = ('## Done first', '## Top lessons', '## Release checks', '## Execution map', '## [A-shared]', '## [A-range]',
             '## [A-promises]', '## [A-supply]')
    return ''.join(p for p in parts if not p.startswith(inner))


def proof_errors(sec, ids):
    """Each release check: PASS with a real section and a real quote, or N/A with a reason."""
    errs, used = [], {}
    rc = sec.get('Release checks', '')
    for k in ids:
        m = re.search(r'^\|\s*' + k + r'\s*\|\s*([^|]*?)\s*\|\s*(.*?)\s*\|\s*$', rc, re.M)
        if not m:
            errs.append(f'release check {k} has no row')
            continue
        result, where = m.group(1), m.group(2)
        if result.startswith('N/A'):
            if words(result[3:]) < REASON_WORDS:
                errs.append(f'release check {k}: N/A needs its reason in the same cell ({REASON_WORDS} words or more)')
            continue
        if result != 'PASS':
            errs.append(f'release check {k} not answered (PASS, or N/A with a reason)')
            continue
        at = re.search(r'\[([A-Z][\w.\-]*)\]', where)
        body = sec.get(at.group(1)) if at and at.group(1) != 'Release checks' else None
        if body is None:
            errs.append(f'release check {k}: PASS must name a real section, like [D1.1] or [FRONT]')
            continue
        quotes = re.findall(r'"([^"]+)"', where.replace('\u201c', '"').replace('\u201d', '"'))
        good = [q for q in quotes if words(q) >= QUOTE_WORDS and plain(q) in plain(body)]
        if not good:
            errs.append(f'release check {k}: PASS must quote {QUOTE_WORDS} words or more that are really in '
                        f'[{at.group(1)}], in "quotation marks"')
            continue
        for q in {plain(x) for x in good}:
            used.setdefault(q, []).append(k)
    for q, ks in used.items():
        if len(ks) > QUOTE_REUSE:
            errs.append(f'one quote proves {len(ks)} checks ({", ".join(ks)}): at most {QUOTE_REUSE}')
    return errs


def check(card_text, answer, front_max=FRONT_MAX, mark=''):
    errs = []
    d, e, c = deliverables(card_text), execution_items(card_text), checklist_ids()
    if not d:
        errs.append('card: no numbered deliverables "(1.1) ..." found')
    if not e:
        errs.append('card: no execution items found in section 7')
    sec = sections(answer)
    if not re.search(r'^\*\*Completion status:\*\* (COMPLETED|PARTIAL)', answer, re.M):
        errs.append('completion status line missing or not COMPLETED/PARTIAL')
    front = sec.get('FRONT', '')
    if not front:
        errs.append('FRONT section missing')
    elif words(front) > front_max:
        errs.append(f'FRONT has {words(front)} words (limit {front_max})')
    for k in d:
        body = sec.get(k)
        if body is None:
            errs.append(f'[{k}] section missing')
        elif not body.startswith('GAP:') and words(body) < MIN_WORDS:
            errs.append(f'[{k}] has {words(body)} words (at least {MIN_WORDS}, or a line starting "GAP:")')
    emap = sec.get('Execution map', '')
    for k in e:
        m = re.search(r'^\|\s*\[' + re.escape(k) + r'\][^|]*\|\s*(.+?)\s*\|\s*$', emap, re.M)
        if not m:
            errs.append(f'execution item [{k}] not in the execution map')
            continue
        targets = re.findall(r'\[([A-Z][\w.\-]*)\]', m.group(1))
        if not targets or not all(t in sec for t in targets):
            errs.append(f'execution item [{k}] points to a missing section: {m.group(1)[:40]}')
    errs += done_errors(sec, d)
    if mark and done_mark(sec) != mark and \
            not re.search(r'^Changed: .*(?:\w+\W+){4}', sec.get('Done first', ''), re.M):
        errs.append('done first was changed after the work started: add a line "Changed: what and why" under the table')
    errs += lesson_errors(sec)
    if 'Top lessons' not in sec:
        errs.append('Top lessons section missing (skeleton --lessons, from top_lessons.py --table)')
    errs += proof_errors(sec, c)
    errs += stale_quotes(sec, [x for x in errs if x.startswith(('release check', 'top lesson'))])
    errs += table_errors(sec, answer)
    for bad in ('TODO', '{{'):
        n = answer.count(bad)
        if n:
            errs.append(f'{n} leftover "{bad}" in the answer')
    return errs


SELF_CARD = """**3 FIVE-LEVEL**
- LEVEL 1. Required deliverables: (1.1) first item; (1.2) second item.
- LEVEL 2. Required deliverables: (2.1) third item.
**7 EXECUTION REQUIREMENTS**
1 summary; 2 models; 3 final assessment. Do not replace quantitative analysis.
**8 COMPLETION GATE**
"""


def selftest():
    lessons = ('| Lesson | Mistake | Do | Shown where |\n| --- | --- | --- | --- |\n'
               '| L1 | bad thing | good thing | TODO: [section] "exact words from it" |\n')
    sk, d, e, c = skeleton(SELF_CARD, lessons)
    assert list(d) == ['D1.1', 'D1.2', 'D2.1'], d
    assert list(e) == ['E1', 'E2', 'E3'], e
    assert check(SELF_CARD, sk), 'an empty skeleton must fail'
    sk = sk.replace('| TODO | TODO | TODO |', '| it answers the question | no made up facts | read it once more |')
    sk = sk.replace('| TODO: [section] "exact words from it" |\n\n## Release', '| [D1.2] "fact9 costs 9 pesos" |\n\n## Release')
    filler = ' '.join(f'fact{i} costs {i} pesos.' for i in range(1, 21))
    ans = sk.replace('TODO (COMPLETED, or PARTIAL with each gap named)', 'COMPLETED')
    ans = re.sub(r'TODO: plain summary[^\n]*', 'Short plain summary.', ans)
    ans = ans.replace('\nTODO\n', '\n' + filler + '\n')
    ans = re.sub(r'TODO: \[D\?\.\?\] or \[A-\?\]', '[D1.1]', ans)
    for i in range(1, len(c) + 1):
        ans = re.sub(r'TODO: PASS or N/A \(reason\) \| TODO[^|]*\|',
                     f'PASS | [D1.1] "fact{i} costs {i} pesos" |', ans, count=1)
    empty = {k: ans.split(f'## [{k}]', 1)[1].split('\n## ', 1)[0] for k in ('A-facts', 'A-law', 'A-shared', 'A-range', 'A-promises', 'A-misses', 'A-supply')}
    full = {
        'A-facts': '| Fact | Words | Source | Opened |\n| --- | --- | --- | --- |\n' + ''.join(
            f'| f{i} | {i} pesos | [page](https://example.org/{i}) | {"YES" if i % 2 else "(verify)"} |\n' for i in range(5)),
        'A-law': 'N/A (no law governs any step here)\n',
        'A-shared': '| Assumption | Value | Sections |\n| --- | --- | --- |\n| price | 3 pesos | [D1.1] [D1.2] |\n',
        'A-range': '| Figure | Base | Middle | Range |\n| --- | --- | --- | --- |\n| Short plain | 5 | 4 | 2 to 7 |\n',
        'A-promises': '| Promise | Payer | Amount | Ledger |\n| --- | --- | --- | --- |\n| lunch | the shop | 7 pesos | [D1.1] |\n'
                      '| a call | the shop | 0 (staff already paid for) | [D1.1] |\n',
        'A-misses': '| Goal | Gap | Lever | Cost | Owner | Date |\n| --- | --- | --- | --- | --- | --- |\n| ten shops | 2 | open late | 9 pesos | Ana | May 2030 |\n',
        'A-supply': '| What | Need | Supply | From when |\n| --- | --- | --- | --- |\n| cooks | 3 | 4 | June 2030 |\n'}
    for k in full:
        ans = ans.replace(f'## [{k}]' + empty[k], f'## [{k}] table\n\n' + full[k])
    errs = check(SELF_CARD, ans)
    assert errs == [], errs
    old = {   # one change each, and the mistake that must be named
        '| f1 | 1 pesos | [page](https://example.org/1) | YES |': ('| f1 | 1 pesos | a book | YES |', 'no source link'),
        '| f3 | 3 pesos | [page](https://example.org/3) | YES |': ('| f3 | 3 pesos | [page](https://example.org/3) | I think so |', 'YES or (verify)'),
        'N/A (no law governs any step here)': ('N/A', '[A-law] needs'),
        '| price | 3 pesos | [D1.1] [D1.2] |': ('| price | 33 pesos | [D1.1] [D1.2] |', 'is not in [D1.1]'),
        '| Short plain | 5 | 4 | 2 to 7 |': ('| Short plain | 5 | 4 | about 5 |', 'a low and a high'),
        '| lunch | the shop | 7 pesos |': ('| lunch | the shop | 77 pesos |', 'not in the ledger'),
        '| lunch | the shop | 7 pesos | [D1.1] |': ('| lunch | | 7 pesos | [D1.1] |', 'empty cell'),
        '| 0 (staff already paid for) |': ('| 0 |', '0 needs its reason'),
        '| ten shops | 2 | open late | 9 pesos |': ('| ten shops | 2 | open late | not known |', 'cost needs a number'),
        '| cooks | 3 | 4 | June 2030 |': ('| cooks | 3 | enough | June 2030 |', 'both need a number'),
    }
    for a, (b, why) in old.items():
        assert a in ans, a
        assert any(why in x for x in check(SELF_CARD, ans.replace(a, b, 1))), (why, check(SELF_CARD, ans.replace(a, b, 1)))
    two = ans.replace('[D1.2] "fact9 costs 9 pesos"', '[D1.2] "fact9 costs 9 pesos"; [D1.1] "an older draft said this"')
    assert any('stale quote' in x for x in check(SELF_CARD, two)), check(SELF_CARD, two)
    heavy = ans.replace('fact1 costs 1 pesos.', 'fact1 costs 1 pesos. ' + 'word ' * (BODY_MAX + 1), 1)
    assert any('main part has' in x for x in check(SELF_CARD, heavy))
    cut = reader_copy(ans)
    assert 'Release checks' not in cut and '[A-facts]' in cut and '## [D1.1]' in cut
    gap = ans.replace('## [D2.1] third item\n\n' + filler, '## [D2.1] third item\n\nGAP: not found, stated')
    assert check(SELF_CARD, gap) == [], check(SELF_CARD, gap)
    long_front = ans.replace('Short plain summary.', ' '.join(['w'] * 800))
    assert any('FRONT has' in x for x in check(SELF_CARD, long_front))
    good = '| C01 | PASS | [D1.1] "fact1 costs 1 pesos" |'
    assert good in ans
    cases = {
        '| C01 | PASS | see above |': 'real section',
        '| C01 | PASS | [D9.9] "fact1 costs 1 pesos" |': 'real section',
        '| C01 | PASS | [D1.1] |': 'must quote',
        '| C01 | PASS | [D1.1] "fact1 costs" |': 'must quote',
        '| C01 | PASS | [D1.1] "words that are not there" |': 'must quote',
        '| C01 | PASS | [Release checks] "fact1 costs 1 pesos" |': 'real section',
        '| C01 | N/A | none |': 'needs its reason',
        '| C01 | DONE | [D1.1] "fact1 costs 1 pesos" |': 'not answered',
    }
    for row, why in cases.items():
        got = check(SELF_CARD, ans.replace(good, row))
        assert len(got) == 1 and why in got[0], (row, got)
    na = ans.replace(good, '| C01 | N/A (this task has no money in it) | |')
    assert check(SELF_CARD, na) == [], check(SELF_CARD, na)
    marks = ans.replace(good, '| C01 | PASS | [D1.1] \u201c**fact1** costs  1 pesos\u201d |')
    assert check(SELF_CARD, marks) == [], check(SELF_CARD, marks)
    lazy = re.sub(r'"fact\d+ costs \d+ pesos"', '"fact1 costs 1 pesos"', ans)
    assert any('at most' in x for x in check(SELF_CARD, lazy))
    thin = ans.replace('| no made up facts |', '| nothing |', 1)
    assert any('must not happen not filled' in x for x in check(SELF_CARD, thin)), check(SELF_CARD, thin)
    mark = done_mark(sections(ans))
    assert check(SELF_CARD, ans, mark=mark) == []
    moved = ans.replace('| it answers the question |', '| it says something nice |', 1)
    assert any('changed after' in x for x in check(SELF_CARD, moved, mark=mark))
    told = moved.replace('\n## [D1.1]', '\nChanged: the brief asked for a list, not an answer\n\n## [D1.1]')
    assert check(SELF_CARD, told, mark=mark) == [], check(SELF_CARD, told, mark=mark)
    fake = ans.replace('[D1.2] "fact9 costs 9 pesos"', '[D1.2] "this is not in there"')
    assert any('top lesson L1' in x for x in check(SELF_CARD, fake))
    skip = ans.replace('[D1.2] "fact9 costs 9 pesos"', 'N/A')
    assert any('top lesson L1' in x for x in check(SELF_CARD, skip))
    def card(per_stage, limits=4, items=6):
        s = '**3 FIVE-LEVEL**\n'
        for n, k in enumerate(per_stage, 1):
            s += f'- LEVEL {n}. Required deliverables: ' + '; '.join(f'({n}.{i}) part {i}' for i in range(1, k + 1)) + '.\n'
        s += '**4 CRITICAL CONSTRAINTS**\n' + ''.join(
            f'{i}. limit {i}{" (CRITICAL)" if i == 1 else ""}\n' for i in range(1, limits + 1))
        s += '**5 ASSESSMENT FRAMEWORK**\n**7 EXECUTION REQUIREMENTS**\n'
        return s + ''.join(f'{i}. item {i}\n' for i in range(1, items + 1)) + '**8 COMPLETION GATE**\n'
    assert size_errors(card([2, 2, 2, 2, 2])) == [], size_errors(card([2, 2, 2, 2, 2]))
    assert size_errors(card([2, 2, 3, 2, 3], 5, 8)) == []
    assert any('20 required' in x for x in size_errors(card([4, 4, 4, 4, 4])))
    assert any('stage 5 has 1' in x for x in size_errors(card([3, 3, 2, 2, 1])))
    assert any('9 constraints' in x for x in size_errors(card([2] * 5, 9)))
    assert any('12 submission' in x for x in size_errors(card([2] * 5, 4, 12)))
    assert any('CRITICAL' in x for x in size_errors(card([2] * 5).replace(' (CRITICAL)', '')))
    print('selftest ok:', len(cases), 'bad proofs refused,', len(d), 'deliverables,', len(e), 'execution items,', len(c), 'release checks')


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('cmd', choices=['skeleton', 'done', 'check', 'reader', 'selftest'])
    ap.add_argument('card', nargs='?')
    ap.add_argument('answer', nargs='?')
    ap.add_argument('--front-max', type=int, default=FRONT_MAX)
    ap.add_argument('--lessons', help='table made by top_lessons.py --table')
    ap.add_argument('--any-size', action='store_true', help='only for a size Kurt named himself')
    ap.add_argument('--done', default='', help='the mark printed by "done"')
    a = ap.parse_args()
    if a.cmd == 'selftest':
        selftest()
        return 0
    if not (a.card and a.answer):
        ap.error('card and answer paths are needed')
    if a.cmd == 'reader':
        with open(a.answer, 'w', encoding='utf-8') as f:
            f.write(reader_copy(read(a.card)))
        print(f'reader copy written: {words(read(a.answer))} words')
        return 0
    card = read(a.card)
    if a.cmd == 'skeleton':
        if not a.lessons:
            ap.error('give the top lessons: --lessons FILE (top_lessons.py --challenge --table FILE tags...)')
        wrong = [] if a.any_size else size_errors(card)
        if wrong:
            print('\n'.join(['CARD NOT READY:'] + [f' - {x}' for x in wrong]))
            return 1
        sk, d, e, c = skeleton(card, read(a.lessons))
        if os.path.exists(a.answer):
            print('answer file exists; not overwritten', file=sys.stderr)
            return 2
        with open(a.answer, 'w', encoding='utf-8') as f:
            f.write(sk)
        print(f'skeleton written: {len(d)} deliverables, {len(e)} execution items, {len(c)} release checks')
        return 0
    if a.cmd == 'done':
        sec = sections(read(a.answer))
        errs = done_errors(sec, deliverables(card))
        started = [k for k in deliverables(card) if sec.get(k, '') not in ('', 'TODO')]
        if started:
            errs.append(f'solving has already started ({", ".join(started[:5])}): "done" is written first')
        print('\n'.join(['NOT YET:'] + [f' - {x}' for x in errs]) if errs else f'DONE IS WRITTEN. Mark: {done_mark(sec)}')
        return 1 if errs else 0
    errs = check(card, read(a.answer), a.front_max, a.done)
    if errs:
        print('NOT READY FOR RELEASE:')
        for x in errs:
            print(' -', x)
        return 1
    print('READY: every slot filled or its gap stated; front within limit; release checks proven with real quotes')
    return 0


if __name__ == '__main__':
    sys.exit(main())
