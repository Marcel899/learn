/** Runs Python in the browser with Pyodide inside a Web Worker (so endless loops can be stopped). */

export interface PyTest { name: string; inputs?: string[]; expr?: string; expected?: string; stdout?: string }
export interface PyTestResult { name: string; ok: boolean; got: string; want: string; error?: string }
export interface PyRunResult { output: string; error?: string; tests?: PyTestResult[] }

const PYODIDE = 'https://cdn.jsdelivr.net/pyodide/v0.26.4/full/';

const RUNNER = String.raw`
import sys, io, json, builtins, math, traceback

def __fmt_err(e, line_word):
    ln = None
    for fr in traceback.extract_tb(e.__traceback__):
        if fr.filename == '<code>':
            ln = fr.lineno
    if isinstance(e, SyntaxError) and e.filename == '<code>':
        ln = e.lineno
    msg = f"{type(e).__name__}: {e}" if str(e) else type(e).__name__
    if isinstance(e, SyntaxError):
        msg = f"SyntaxError: {e.msg}"
    return msg + (f"  ({line_word} {ln})" if ln else "")

def __run(code, inputs, echo, expr, line_word):
    out = io.StringIO()
    feed = list(inputs)
    def fake_input(prompt=''):
        if echo:
            out.write(str(prompt))
        if not feed:
            raise EOFError('input()')
        v = feed.pop(0)
        if echo:
            out.write(v + '\n')
        return v
    ns = {'__name__': '__main__'}
    old_out, old_in = sys.stdout, builtins.input
    sys.stdout, builtins.input = out, fake_input
    err, val = None, None
    try:
        exec(compile(code, '<code>', 'exec'), ns)
        if expr is not None:
            val = eval(expr, ns)
    except BaseException as e:
        err = __fmt_err(e, line_word)
    finally:
        sys.stdout, builtins.input = old_out, old_in
    return out.getvalue(), err, val

def __norm(s):
    return '\n'.join(l.rstrip() for l in s.strip().splitlines())

def __same(a, b):
    if isinstance(a, (int, float)) and isinstance(b, (int, float)) and not isinstance(a, bool) and not isinstance(b, bool):
        return math.isclose(a, b, rel_tol=1e-9, abs_tol=1e-9)
    if isinstance(a, bool) or isinstance(b, bool):
        return a is b
    return a == b

def __main(req):
    req = json.loads(req)
    code, lw = req['code'], req['lineWord']
    if req.get('tests') is None:
        out, err, _ = __run(code, req.get('inputs', []), True, None, lw)
        return json.dumps({'output': out, 'error': err})
    results = []
    for t in req['tests']:
        expr = t.get('expr')
        out, err, val = __run(code, t.get('inputs', []), False, expr, lw)
        if err:
            results.append({'name': t['name'], 'ok': False, 'got': '', 'want': t.get('expected', t.get('stdout', '')), 'error': err})
        elif expr is not None:
            want = eval(t['expected'])
            results.append({'name': t['name'], 'ok': __same(val, want), 'got': repr(val), 'want': repr(want)})
        else:
            results.append({'name': t['name'], 'ok': __norm(out) == __norm(t['stdout']), 'got': out.strip(), 'want': t['stdout']})
    return json.dumps({'output': '', 'tests': results})
`;

const WORKER = `
importScripts('${PYODIDE}pyodide.js');
let py;
loadPyodide({ indexURL: '${PYODIDE}' }).then(async (p) => {
  py = p; py.runPython(${JSON.stringify(RUNNER)}); postMessage({ ready: true });
}).catch((e) => postMessage({ loadError: String(e) }));
onmessage = (e) => {
  try { postMessage({ id: e.data.id, result: py.globals.get('__main')(e.data.req) }); }
  catch (err) { postMessage({ id: e.data.id, result: JSON.stringify({ output: '', error: String(err) }) }); }
};`;

let worker: Worker | null = null;
let ready: Promise<void> | null = null;
let seq = 0;

function start() {
  worker = new Worker(URL.createObjectURL(new Blob([WORKER], { type: 'text/javascript' })));
  const w = worker;
  ready = new Promise((res, rej) => {
    const on = (e: MessageEvent) => {
      if (e.data.ready) { w.removeEventListener('message', on); res(); }
      if (e.data.loadError) { w.removeEventListener('message', on); rej(new Error(e.data.loadError)); }
    };
    w.addEventListener('message', on);
  });
  ready.catch(() => { worker = null; ready = null; });
}

/** Load Pyodide early (it is ~10 MB, cached by the browser after the first time). */
export function preloadPython(): Promise<void> {
  if (!worker) start();
  return ready!;
}

export async function runPython(req: { code: string; inputs?: string[]; tests?: PyTest[]; lineWord: string }, timeoutMs = 8000): Promise<PyRunResult> {
  await preloadPython();
  const w = worker!;
  const id = ++seq;
  return new Promise((resolve) => {
    const timer = setTimeout(() => {
      w.terminate(); worker = null; ready = null;
      resolve({ output: '', error: 'TIMEOUT' });
    }, timeoutMs);
    const on = (e: MessageEvent) => {
      if (e.data.id !== id) return;
      clearTimeout(timer); w.removeEventListener('message', on);
      resolve(JSON.parse(e.data.result));
    };
    w.addEventListener('message', on);
    w.postMessage({ id, req: JSON.stringify(req) });
  });
}
