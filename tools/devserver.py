#!/usr/bin/env python3
"""KapiPasta - Python – local dev server.

Serves the app and runs student code with the LOCAL python3 (no Pyodide download),
using exactly the same python/runner.py as the browser and tools/build.py.

Usage:  python3 tools/devserver.py [port]        (default 8000)
Open:   http://localhost:8000/?kd=local          (?kd=local → code goes to POST /run)
        http://localhost:8000/                   (normal mode, Pyodide from the CDN)

For development only – it executes any code it receives. It listens on 127.0.0.1.
"""
import http.server, json, os, sys, tempfile, threading

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, 'python'))
from runner import _run_json  # noqa: E402

LOCK = threading.Lock()   # the runner swaps sys.stdin/stdout – one run at a time


class Handler(http.server.SimpleHTTPRequestHandler):
    def __init__(self, *a, **k):
        super().__init__(*a, directory=ROOT, **k)

    def end_headers(self):
        self.send_header('Cache-Control', 'no-store')
        super().end_headers()

    def do_POST(self):
        if self.path != '/run':
            self.send_error(404); return
        try:
            n = int(self.headers.get('Content-Length', 0))
            d = json.loads(self.rfile.read(n) or b'{}')
            with LOCK:
                old = os.getcwd(); tmp = tempfile.mkdtemp(prefix='kapi-')
                os.chdir(tmp)   # files written by the student land in a fresh temp dir
                try:
                    out = _run_json(d.get('code', ''), d.get('stdin', ''), d.get('setup', ''), d.get('check', ''), d.get('files', '') or '')
                finally:
                    os.chdir(old)
            body = out.encode() if isinstance(out, str) else json.dumps(out).encode()
            self.send_response(200)
            self.send_header('Content-Type', 'application/json; charset=utf-8')
            self.send_header('Content-Length', str(len(body)))
            self.end_headers()
            self.wfile.write(body)
        except Exception as e:   # report, don't crash the server
            self.send_error(500, str(e))


if __name__ == '__main__':
    port = int(sys.argv[1]) if len(sys.argv) > 1 else 8000
    srv = http.server.ThreadingHTTPServer(('127.0.0.1', port), Handler)
    print(f'KapiPasta dev server: http://localhost:{port}/?kd=local  (Ctrl+C to stop)')
    try:
        srv.serve_forever()
    except KeyboardInterrupt:
        pass
