import { useEffect, useState } from 'react';
import { Box, Button, Stack, TextField, Typography } from '@mui/material';
import CodeEditor from './CodeEditor';
import { preloadPython, runPython, type PyRunResult } from '../lib/python';
import { useLocalStorage } from '../hooks/useLocalStorage';
import { useLang } from '../context/LanguageContext';
import type { PyTest } from '../types';

export default function PythonExercise({ id, starter, tests, inputs, onResult }: {
  id: string; starter: string; tests: PyTest[]; inputs?: string[]; onResult: (ok: boolean) => void;
}) {
  const { t } = useLang();
  const [code, setCode] = useLocalStorage<string>(`code:${id}`, starter);
  const [stdin, setStdin] = useState((inputs ?? []).join('\n'));
  const [state, setState] = useState<'loading' | 'idle' | 'running' | 'failed'>('loading');
  const [out, setOut] = useState<PyRunResult | null>(null);
  const [mode, setMode] = useState<'run' | 'test'>('run');
  const usesInput = /\binput\s*\(/.test(code) || !!inputs?.length;

  useEffect(() => { preloadPython().then(() => setState('idle'), () => setState('failed')); }, []);

  const exec = async (m: 'run' | 'test') => {
    setMode(m); setState('running'); setOut(null);
    try {
      const r = await runPython({ code, lineWord: t.line, ...(m === 'run' ? { inputs: stdin ? stdin.split('\n') : [] } : { tests }) });
      setOut(r); setState('idle');
      if (m === 'test') onResult(!r.error && !!r.tests?.every((x) => x.ok));
    } catch { setState('failed'); }
  };

  const err = (e?: string) => (e === 'TIMEOUT' ? t.timeout : e?.startsWith('EOFError') ? `${e}\n${t.eofHint}` : e);
  const passed = out?.tests?.filter((x) => x.ok).length ?? 0;

  return (
    <Box>
      <CodeEditor value={code} onChange={setCode} onRun={() => exec('run')} label={t.editor} />

      {usesInput && (
        <TextField label={t.inputsLabel} value={stdin} onChange={(e) => setStdin(e.target.value)} multiline minRows={2} fullWidth size="small"
          sx={{ mt: 1.5 }} inputProps={{ className: 'mono' }} />
      )}

      <Stack direction="row" gap={1} sx={{ mt: 1.5 }} flexWrap="wrap" alignItems="center">
        <Button variant="outlined" onClick={() => exec('run')} disabled={state !== 'idle'}>▶ {t.run}</Button>
        <Button variant="contained" onClick={() => exec('test')} disabled={state !== 'idle'}>{t.runTests}</Button>
        <Button color="inherit" onClick={() => { setCode(starter); setOut(null); }}>{t.resetCode}</Button>
        <Typography variant="body2" color="text.secondary" sx={{ ml: 'auto' }}>
          {state === 'loading' ? t.loadingPy : state === 'running' ? t.runningPy : 'Ctrl + Enter = ' + t.run}
        </Typography>
      </Stack>
      {state === 'failed' && <Typography color="error" sx={{ mt: 1 }}>{t.pyLoadFailed}</Typography>}

      {out && mode === 'run' && (
        <div className="console" role="log" aria-label={t.output}>
          <div className="console-bar">{t.console}</div>
          <pre>{out.output || (!out.error && <span className="muted">{t.noOutput}</span>)}{out.error && <span className="err">{(out.output ? '\n' : '') + err(out.error)}</span>}</pre>
        </div>
      )}

      {out && mode === 'test' && (
        <div className="console" role="log" aria-label={t.tests}>
          <div className="console-bar">{out.tests ? t.testsPassed(passed, out.tests.length) : t.tests}</div>
          <pre>
            {out.error && <span className="err">{err(out.error)}</span>}
            {out.tests?.map((r, i) => (
              <span key={i}>
                <span className={r.ok ? 'ok' : 'err'}>{r.ok ? '✓ PASS' : '✗ FAIL'}</span>  {r.name}{'\n'}
                {!r.ok && (r.error
                  ? <span className="err">{'    ' + err(r.error)!.replace(/\n/g, '\n    ') + '\n'}</span>
                  : <span className="muted">{`    ${t.expected}: ${r.want.replace(/\n/g, '\n    ' + ' '.repeat(t.expected.length + 2))}\n    ${t.got}: ${(r.got || '—').replace(/\n/g, '\n    ' + ' '.repeat(t.got.length + 2))}\n`}</span>)}
              </span>
            ))}
          </pre>
        </div>
      )}
    </Box>
  );
}
