import sys, io, json, os, types

class _Tee(io.TextIOBase):
    def __init__(self):
        self.disp = []
        self.out = []
    def write(self, t):
        t = str(t)
        self.n = getattr(self, 'n', 0) + len(t)
        if self.n > 100000:
            raise RuntimeError('Za dużo wypisanego tekstu / Too much output - infinite loop?')
        self.disp.append(t)
        self.out.append(t)
        return len(t)
    def flush(self):
        pass

class _Err(io.TextIOBase):
    # stderr (e.g. unittest output) is shown in the console but not compared with expected output
    def __init__(self, tee):
        self.tee = tee
    def write(self, t):
        self.tee.disp.append(str(t))
        return len(t)
    def flush(self):
        pass

def _write_files(files):
    # extra project files (multi-file playground): written to the working folder and importable
    if not files:
        return
    if os.getcwd() not in sys.path:
        sys.path.insert(0, os.getcwd())
    for name, text in files.items():
        d = os.path.dirname(name)
        if d:
            os.makedirs(d, exist_ok=True)
        with open(name, 'w', encoding='utf-8') as f:
            f.write(text)
        mod = name[:-3].replace('/', '.') if name.endswith('.py') else None
        if mod and mod in sys.modules:
            del sys.modules[mod]

def _find_line(tb):
    line = None
    while tb is not None:
        if tb.tb_frame.f_code.co_filename == '<kod>':
            line = tb.tb_lineno
        tb = tb.tb_next
    return line

def _run(code, stdin='', setup='', check='', limit=0, files=None):
    tee = _Tee()
    old = sys.stdout
    olderr = sys.stderr
    sys.stdout = tee
    sys.stderr = _Err(tee)
    lines = stdin.split('\n') if stdin else []
    pos = [0]
    def _inp(prompt=''):
        if pos[0] >= len(lines):
            raise EOFError('input() nie ma już danych - wpisz je w polu "Dane wejściowe"')
        v = lines[pos[0]]
        pos[0] += 1
        tee.disp.append(str(prompt) + v + '\n')
        return v
    _mod = types.ModuleType('__main__')
    ns = _mod.__dict__
    ns.update({'input': _inp, '__src': code})
    _oldmain = sys.modules.get('__main__')
    sys.modules['__main__'] = _mod  # unittest.main() and pickling find user classes here
    res = {'err': None, 'etype': None, 'line': None, 'checkfail': None}
    cnt = [0]
    def _lt(frame, ev, arg):
        if ev == 'line':
            cnt[0] += 1
            if cnt[0] > limit:
                raise TimeoutError('Program działa za długo - może pętla nieskończona? / Program runs too long - infinite loop?')
        return _lt
    def _gt(frame, ev, arg):
        return _lt if frame.f_code.co_filename == '<kod>' else None
    if limit:
        sys.settrace(_gt)
    try:
        _write_files(files)
        if setup:
            exec(setup, ns)
        try:
            exec(compile(code, '<kod>', 'exec'), ns)
        except SyntaxError as e:
            res['etype'] = type(e).__name__
            res['line'] = e.lineno
            res['err'] = type(e).__name__ + ': ' + str(e.msg)
        except SystemExit as e:
            if e.code not in (0, None):
                res['etype'] = 'SystemExit'
                res['err'] = 'SystemExit: ' + str(e.code)
        except RecursionError as e:
            res['etype'] = 'RecursionError'
            res['line'] = None
            res['err'] = 'RecursionError: ' + str(e)
        except BaseException as e:
            res['etype'] = type(e).__name__
            res['line'] = _find_line(e.__traceback__)
            res['err'] = type(e).__name__ + ': ' + str(e)
        if res['err'] is None and check:
            ns['__out'] = ''.join(tee.out)
            sys.stdout = io.StringIO()
            try:
                exec(check, ns)
            except AssertionError as e:
                res['checkfail'] = str(e) or 'Wynik nie zgadza się z oczekiwanym.'
            except BaseException as e:
                res['checkfail'] = type(e).__name__ + ': ' + str(e)
    finally:
        sys.settrace(None)
        sys.stdout = old
        sys.stderr = olderr
        if _oldmain is not None:
            sys.modules['__main__'] = _oldmain
    res['disp'] = ''.join(tee.disp)
    res['out'] = ''.join(tee.out)
    return res

def _run_json(code, stdin='', setup='', check='', files=''):
    return json.dumps(_run(code, stdin, setup, check, 2000000, json.loads(files) if files else None))
