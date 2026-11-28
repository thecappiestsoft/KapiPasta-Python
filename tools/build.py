#!/usr/bin/env python3
"""Build & verify KapiPasta - Python course content.

Sources
  content/pl/*.py    full Polish course (CH = [...]) and extra tasks (EXTRA = {lesson_id: [...]})
  content/en/*.py    English overrides merged onto the Polish structure (CHAPTERS, LESSONS, EXTRA)
  content/both/*.py  bilingual content – every text may be a tuple ('polski', 'English'):
                     EXTRA2 = {lesson_id: [tasks]}  and/or  CH2 = [whole chapters]

Every example, quiz, fill-in, bug and model solution is RUN with python/runner.py –
the same runner the browser uses (Pyodide) – in both languages.
Answers are then SEALED (removed / hashed / obfuscated) before js/data/course.js is written.

Usage:  python3 tools/build.py              # verify + write js/data/course.js
        python3 tools/build.py --check      # verify only (exit 1 on problems)
        python3 tools/build.py --only=10    # verify only chapter 10 (number or id), no write
"""
import base64, copy, glob, importlib.util, json, os, random, re, signal, sys, tempfile
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, 'python'))
sys.setrecursionlimit(3000)
from runner import _run

LEVELS = [8, 8, 8]          # tasks per lesson on level 1 / 2 / 3 (Odkrywca 8, Praktyk 16, Mistrz 24)
SEAL = 'KapiPasta-Python/seal#2026'   # must match js/seal.js
ONLY = next((a.split('=', 1)[1] for a in sys.argv if a.startswith('--only=')), None)


def load(path):
    spec = importlib.util.spec_from_file_location(os.path.basename(path)[:-3], path)
    m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m); return m


def resolve(x, i):
    """Bilingual fields: ('polski', 'English') -> pick language i (0 = PL, 1 = EN)."""
    if isinstance(x, tuple) and len(x) == 2 and all(isinstance(v, str) for v in x):
        return x[i]
    if isinstance(x, dict):
        return {k: resolve(v, i) for k, v in x.items()}
    if isinstance(x, list):
        return [resolve(v, i) for v in x]
    return x


# ---------- load ----------
PL, EXTRA_PL, BOTH, BOTH_CH = [], {}, {}, []
for f in sorted(glob.glob(os.path.join(ROOT, 'content', 'pl', '*.py'))):
    m = load(f)
    PL += getattr(m, 'CH', [])
    for k, v in getattr(m, 'EXTRA', {}).items():
        EXTRA_PL.setdefault(k, []).extend(v)
for f in sorted(glob.glob(os.path.join(ROOT, 'content', 'both', '*.py'))):
    m = load(f)
    for k, v in getattr(m, 'EXTRA2', {}).items():
        BOTH.setdefault(k, []).extend(v)
    BOTH_CH += getattr(m, 'CH2', [])
PL += [resolve(copy.deepcopy(ch), 0) for ch in BOTH_CH]
for k, v in BOTH.items():
    EXTRA_PL.setdefault(k, []).extend(resolve(copy.deepcopy(v), 0))
_ids = {L['id']: L for ch in PL for L in ch['lessons']}
for k, v in EXTRA_PL.items():
    assert k in _ids, ('EXTRA: unknown lesson id', k)
    _ids[k]['tasks'].extend(v)

problems = []
CUR = ['pl']


def P(where, msg):
    problems.append(f'[{CUR[0]}] {where}: {msg}')


def norm(s):
    lines = [l.rstrip() for l in (s or '').replace('\r', '').split('\n')]
    while lines and lines[-1] == '':
        lines.pop()
    return '\n'.join(lines)


class TO(Exception):
    pass


def _h(*a):
    raise TO()


HAS_ALARM = hasattr(signal, 'SIGALRM')
if HAS_ALARM:
    signal.signal(signal.SIGALRM, _h)


def run(code, stdin='', setup='', check='', files=None):
    random.seed(2026)  # deterministic output of examples that use random -> stable js/data/course.js
    d = tempfile.mkdtemp(); old = os.getcwd(); os.chdir(d)
    if HAS_ALARM: signal.alarm(5)
    try:
        return _run(code, stdin, setup, check, 2000000, files)
    except TO:
        return {'timeout': True, 'err': 'TIMEOUT', 'etype': 'TIMEOUT', 'line': None, 'out': '', 'disp': '', 'checkfail': None}
    finally:
        if HAS_ALARM: signal.alarm(0)
        os.chdir(old)


# ---------- verify ----------
def verify(CH):
    n = 0
    seen = set()
    for ch in CH:
        if ch['id'] in seen: P(ch['id'], 'duplicate chapter id')
        seen.add(ch['id'])
        for L in ch['lessons']:
            if L['id'] in seen: P(L['id'], 'duplicate lesson id')
            seen.add(L['id'])
            c = [sum(1 for t in L['tasks'] if t['l'] == k) for k in (1, 2, 3)]
            if c != LEVELS:
                P(L['id'], f'levels must be {"/".join(map(str, LEVELS))} (got {c[0]}/{c[1]}/{c[2]})')
    for ci, ch in enumerate(CH):
        if ONLY and ONLY not in (ch['id'], str(ci + 1)):
            continue
        for L in ch['lessons']:
            for i, ex in enumerate(L['ex']):
                r = run(ex['code'], ex.get('inp', ''))
                sc = ex['scene']
                if r['err'] and not (sc['s'] == 'err' and not sc.get('caught')):
                    P(f"{L['id']} ex{i}", 'example error ' + r['err'])
                ex['out'] = norm(r['disp'])
                if r['err']:
                    ex['err'] = r['err']; ex['errline'] = r['line']; ex['etype'] = r['etype']
            for j, t in enumerate(L['tasks']):
                n += 1
                w = f"{L['id']} t{j} ({t['t']})"
                t['id'] = f"{L['id']}-{j}"
                assert t['l'] in (1, 2, 3), w
                if t['t'] == 'quiz':
                    assert 0 <= t['a'] < len(t['opts']), w
                    if len(set(t['opts'])) != len(t['opts']): P(w, 'duplicate opts')
                    if t.get('err'): P(w, 'error-name quiz – not allowed (INF.04: use a "find the bug" task)')
                    if t.get('out'):
                        r = run(t['code'], t.get('inp', ''))
                        o = norm(r['out'])
                        if r['err']: P(w, 'quiz code error ' + r['err'])
                        if o != norm(t['opts'][t['a']]): P(w, f'answer mismatch: got {o!r} vs {t["opts"][t["a"]]!r}')
                        for k, op in enumerate(t['opts']):
                            if k != t['a'] and norm(op) == o: P(w, 'another option also correct')
                elif t['t'] == 'fill':
                    parts = t['code'].split('___')
                    if len(parts) - 1 != len(t['ans']): P(w, 'blank count')
                    code = parts[0]
                    for k, a in enumerate(t['ans']):
                        code += a[0] + parts[k + 1]
                    if t.get('run', True):
                        r = run(code, t.get('inp', ''))
                        if r['err']: P(w, 'fill error ' + r['err'])
                        if 'expect' in t and norm(r['out']) != t['expect']: P(w, f"fill expect {r['out']!r}")
                elif t['t'] == 'bug':
                    lines = t['code'].split('\n')
                    if not 0 <= t['line'] < len(lines): P(w, 'line out of range'); continue
                    if t.get('noerr'):
                        if t.get('loop'):
                            pass   # infinite-loop bug: not executed
                        else:
                            r = run(t['code'], t.get('inp', ''))
                            if r['err']: P(w, 'noerr but error ' + r['err'])
                            t['got'] = norm(r['out'])
                    else:
                        r = run(t['code'], t.get('inp', ''))
                        if not r['err']: P(w, 'expected error, none')
                        else:
                            t['err'] = r['err']; t['errline'] = r['line']; t['etype'] = r['etype']
                            if not t.get('cause') and r['line'] != t['line'] + 1: P(w, f"error line {r['line']} vs {t['line'] + 1}")
                            # the fix (if it is code) must remove the error from that line
                            fx = t['fix'].split('  (')[0]
                            if fx.strip() and not t.get('cause'):
                                fixed = lines[:]; fixed[t['line']] = fx
                                r2 = run('\n'.join(fixed), t.get('inp', ''))
                                if r2['err'] and r2['line'] == t['line'] + 1 and r2['etype'] not in ('SyntaxError', 'IndentationError') and r2['etype'] == r['etype']:
                                    P(w, f"fix does not remove the error: {r2['err']}")
                elif t['t'] == 'code':
                    for tc in t['tests']:
                        if tc.get('o') == '@':   # expected output computed from the model solution
                            tc['o'] = norm(run(t['sol'], tc['i'], t.get('setup', ''))['out'])
                    tests = t['tests'] or [dict(i='', o=None)]
                    for tc in tests:
                        r = run(t['sol'], tc['i'], t.get('setup', ''), t.get('check', ''))
                        if r['err'] or r['checkfail']: P(w, f"sol fail {r['err']} {r['checkfail']}")
                        if tc['o'] is not None and norm(r['out']) != norm(tc['o']): P(w, f"sol out {r['out']!r} vs {tc['o']!r}")
                    ok = True   # the starter code must NOT pass
                    for tc in tests:
                        r = run(t['start'], tc['i'], t.get('setup', ''), t.get('check', ''))
                        if r['err'] or r['checkfail'] or (tc['o'] is not None and norm(r['out']) != norm(tc['o'])): ok = False
                    if ok: P(w, 'starter passes!')
                    if not t['tests'] and not t.get('check'): P(w, 'no tests no check')
                else:
                    P(w, 'unknown type')
    return n


def merge(pl, en, en_full):
    out = copy.deepcopy(pl)
    for ci, ch in enumerate(out):
        if ch['id'] in en_full:
            out[ci] = copy.deepcopy(en_full[ch['id']])
            continue
        e = en['chapters'][ch['id']]; ch['name'] = e['name']; ch['topic'] = e['topic']
        for L in ch['lessons']:
            el = en['lessons'][L['id']]
            for k in ('title', 'theory', 'more'):
                if k in el: L[k] = el[k]
            assert len(el['ex']) == len(L['ex']), ('ex count', L['id'])
            for ex, ee in zip(L['ex'], el['ex']): ex.update(ee)
            assert len(el['tasks']) == len(L['tasks']), ('task count', L['id'], len(el['tasks']), len(L['tasks']))
            for t, et in zip(L['tasks'], el['tasks']): t.update(et)
    return out


PLc = copy.deepcopy(PL)
CHS = {'pl': PL}
EN = {'chapters': {}, 'lessons': {}}
for f in sorted(glob.glob(os.path.join(ROOT, 'content', 'en', '*.py'))):
    m = load(f)
    EN['chapters'].update(getattr(m, 'CHAPTERS', {})); EN['lessons'].update(getattr(m, 'LESSONS', {}))
    for k, v in getattr(m, 'EXTRA', {}).items():
        EN.setdefault('extra', {}).setdefault(k, []).extend(v)
EN_FULL = {}
for ch in BOTH_CH:
    e = resolve(copy.deepcopy(ch), 1)
    EN_FULL[e['id']] = e
for k, v in BOTH.items():
    if k in {L['id'] for ch in EN_FULL.values() for L in ch['lessons']}:
        continue  # extras of bilingual chapters are appended to EN_FULL below
    EN.setdefault('extra', {}).setdefault(k, []).extend(resolve(copy.deepcopy(v), 1))
for ch in EN_FULL.values():   # extras for bilingual chapters
    for L in ch['lessons']:
        L['tasks'] += resolve(copy.deepcopy(BOTH.get(L['id'], [])), 1)
for k, v in EN.get('extra', {}).items():
    EN['lessons'][k]['tasks'] = EN['lessons'][k]['tasks'] + v
if not os.environ.get('SKIP_EN'):
    CHS['en'] = merge(PLc, EN, EN_FULL)
for lang, CH in CHS.items():
    CUR[0] = lang
    n = verify(CH)
    print(lang, 'chapters', len(CH), 'lessons', sum(len(c['lessons']) for c in CH), 'tasks verified', n)

PLW = re.compile(r'[ąćęłńóśźżĄĆĘŁŃÓŚŹŻ]|\b(Błąd|Bład|nic|brak|owoc\w*|arbuz\w*|imie|wiek|liczb\w*|lubi|ma |jest|zadanie|pętl\w*|Wypisz|Wczytaj|tekst\w*|zostaje|suma|ile|lista|slowa|wynik|klasa|Linia|Popraw|pierwsza|szukaj|plecak|kolejka|mandaryn\w*|zwierze|nogi|cena|punkty|silnia|odliczaj|potega|nwd)\b')


def scan(o, path):
    if isinstance(o, dict):
        for k, v in o.items():
            if k in ('id', 'err', 'got', 'out', 'etype', 's', 'hl'): continue
            scan(v, path + '.' + k)
    elif isinstance(o, list):
        for i, v in enumerate(o): scan(v, path + f'[{i}]')
    elif isinstance(o, str):
        m = PLW.search(o)
        if m: print('PL?', path, '|', m.group(0), '|', o[:70].replace('\n', '⏎'))


if 'en' in CHS:  # warn about leftover Polish in the English version
    for ch in CHS['en']:
        for L in ch['lessons']:
            scan({k: v for k, v in L.items() if k != 'id'}, L['id'])


# ---------- seal (hide answers in the published course) ----------
def _units(s):
    b = s.encode('utf-16-le')
    return [b[i] | (b[i + 1] << 8) for i in range(0, len(b), 2)]


def fnv(s):
    h = 0x811c9dc5
    for u in _units(s):
        h ^= u
        h = (h * 16777619) & 0xffffffff
    return h


def H(s):
    return f'{fnv(SEAL + s):08x}{fnv(s + SEAL):08x}'


def nrm(s):
    return re.sub(r'\s+', '', s).replace("'", '"')


def seal_text(obj, tid):
    data = json.dumps(obj, ensure_ascii=False).encode('utf-8')
    key = (SEAL + tid).encode('utf-8')
    out = bytes(b ^ key[i % len(key)] ^ ((i * 31) & 255) for i, b in enumerate(data))
    return base64.b64encode(out).decode('ascii')


def seal(CH):
    for ch in CH:
        for L in ch['lessons']:
            for t in L['tasks']:
                tid = t['id']
                x = {'why': t.pop('why', '')}
                if t['t'] == 'quiz':
                    good = t['opts'][t.pop('a')]
                    rnd = random.Random(tid)
                    rnd.shuffle(t['opts'])
                    t['ah'] = H(tid + '|' + good)
                    x['a'] = good
                elif t['t'] == 'fill':
                    ans = t.pop('ans')
                    t.pop('expect', None)
                    t['ansh'] = [[H(f'{tid}|{i}|{nrm(a)}') for a in alts] for i, alts in enumerate(ans)]
                    t['alen'] = [max(len(a) for a in alts) for alts in ans]
                    x['ans'] = [alts[0] for alts in ans]
                elif t['t'] == 'bug':
                    line = t.pop('line')
                    t['lh'] = H(f'{tid}|{line}')
                    x['line'] = line
                    x['fix'] = t.pop('fix', '')
                elif t['t'] == 'code':
                    x['sol'] = t.pop('sol')
                t['x'] = seal_text(x, tid)
    return CH


print('\n'.join(problems) or 'OK - no problems')
if problems:
    sys.exit(1)
if ONLY:
    print('(--only: nothing written)')
elif '--check' not in sys.argv:
    runner_src = open(os.path.join(ROOT, 'python', 'runner.py'), encoding='utf-8').read()
    out = os.path.join(ROOT, 'js', 'data', 'course.js')
    sealed = {lang: seal(CH) for lang, CH in CHS.items()}
    with open(out, 'w', encoding='utf-8') as f:
        f.write('/* GENERATED by tools/build.py - do not edit by hand. Edit content/ and rebuild. */\n')
        f.write('window.COURSE=' + json.dumps(sealed, ensure_ascii=False) + ';\n')
        f.write('window.RUNNER=' + json.dumps(runner_src) + ';\n')
    print('written', os.path.relpath(out, ROOT))
