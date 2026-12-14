import { useState } from 'react';
import { Alert, Box, Button, Collapse, FormControlLabel, IconButton, MenuItem, Radio, RadioGroup, Stack, TextField, Typography } from '@mui/material';
import type { Exercise, HttpAnswer } from '../types';
import { validateHttp, validateText, type HeaderRow, type HttpResult } from '../lib/validate';
import { useProgress } from '../context/ProgressContext';
import { useLang } from '../context/LanguageContext';
import PythonExercise from './PythonExercise';
import TerminalExercise from './TerminalExercise';

const METHODS = ['GET', 'POST', 'PUT', 'PATCH', 'DELETE', 'HEAD'];

export default function ExerciseView({ exercise }: { exercise: Exercise }) {
  const { record } = useProgress();
  const { t } = useLang();
  const [attempted, setAttempted] = useState(false);
  const [correct, setCorrect] = useState<boolean | null>(null);
  const [hintCount, setHintCount] = useState(0);
  const [showSolution, setShowSolution] = useState(false);

  const onResult = (ok: boolean) => {
    setAttempted(true);
    setCorrect(ok);
    record(exercise.id, ok);
    if (!ok) setHintCount((n) => Math.min(Math.max(n, 1), exercise.hints.length));
  };

  return (
    <Box>
      <Typography className="task-brief" sx={{ mb: 2 }}>{exercise.question}</Typography>

      {exercise.type === 'python' && <PythonExercise id={exercise.id} starter={exercise.starter} tests={exercise.tests} inputs={exercise.inputs} onResult={onResult} />}
      {exercise.type === 'terminal' && <TerminalExercise files={exercise.files} dirs={exercise.dirs} cwd={exercise.cwd} tasks={exercise.tasks} onResult={onResult} />}

      {exercise.type === 'http-builder' && <HttpBuilder expected={exercise.answer} response={exercise.response} onResult={onResult} correct={correct} />}
      {exercise.type === 'dns-quiz' && <TextAnswer onSubmit={(v) => onResult(validateText(v, exercise.answer, exercise.acceptable))} />}
      {exercise.type === 'multiple-choice' && <MultipleChoice options={exercise.options} onSubmit={(i) => onResult(i === exercise.answer)} />}

      <Box aria-live="polite" sx={{ mt: 2 }}>
        {correct === true && <Alert severity="success">{t.correct}</Alert>}
        {correct === false && exercise.type !== 'terminal' && <Alert severity="error">{t.wrong}</Alert>}
      </Box>

      {hintCount > 0 && (
        <Box component="section" aria-label={t.hints} sx={{ mt: 2 }}>
          {exercise.hints.slice(0, hintCount).map((h, i) => <Alert key={i} severity="info" sx={{ mb: 1 }}>{t.hint} {i + 1}: {h}</Alert>)}
        </Box>
      )}

      <Stack direction="row" gap={1} sx={{ mt: 2 }} flexWrap="wrap">
        <Button variant="outlined" onClick={() => setHintCount((n) => Math.min(n + 1, exercise.hints.length))} disabled={hintCount >= exercise.hints.length}>
          {hintCount === 0 ? t.hint : t.nextHint}
        </Button>
        {attempted && (
          <Button variant="outlined" color="secondary" onClick={() => setShowSolution((s) => !s)} aria-expanded={showSolution} aria-controls="solution">
            {showSolution ? t.hideSolution : t.showSolution}
          </Button>
        )}
      </Stack>

      <Collapse in={showSolution}>
        <Box id="solution" component="section" aria-label={t.solution} sx={{ mt: 2, p: 2, bgcolor: 'grey.100', borderRadius: 2 }}>
          <Typography variant="h6" component="h3">{t.solution}</Typography>
          <ol>{exercise.solution.map((s, i) => <li key={i}>{s}</li>)}</ol>
          {exercise.type === 'multiple-choice' && <Typography>{t.answer}: <strong>{exercise.options[exercise.answer]}</strong></Typography>}
          {exercise.type === 'dns-quiz' && <Typography>{t.answer}: <strong>{exercise.answer}</strong></Typography>}
          {exercise.type === 'http-builder' && <Typography className="mono" component="pre">{formatRequest(exercise.answer)}</Typography>}
          {exercise.solutionCode && <pre className="solution-code">{exercise.solutionCode}</pre>}
        </Box>
      </Collapse>
    </Box>
  );
}

function formatRequest(a: HttpAnswer) {
  const head = `${a.method} ${a.path} HTTP/1.1\n${Object.entries(a.headers).map(([k, v]) => `${k}: ${v}`).join('\n')}`;
  return a.body !== undefined ? `${head}\n\n${JSON.stringify(a.body, null, 2)}` : head;
}

const ok = (v: boolean | undefined, r: HttpResult | null) => (r ? (v ? 'success' : 'error') : undefined);
const okSx = (v: boolean | undefined, r: HttpResult | null): Record<string, object> =>
  r ? { '& .MuiOutlinedInput-root': { bgcolor: v ? '#e8f5e9' : '#ffebee' } } : {};

function HttpBuilder({ expected, response, onResult, correct }: { expected: HttpAnswer; response: string; onResult: (ok: boolean) => void; correct: boolean | null }) {
  const { t } = useLang();
  const [method, setMethod] = useState('GET');
  const [path, setPath] = useState('/');
  const [headers, setHeaders] = useState<HeaderRow[]>([{ name: '', value: '' }]);
  const [body, setBody] = useState('');
  const [result, setResult] = useState<HttpResult | null>(null);

  const setHeader = (i: number, patch: Partial<HeaderRow>) => setHeaders((hs) => hs.map((h, j) => (j === i ? { ...h, ...patch } : h)));
  const headerOk = (name: string) => {
    if (!result) return undefined;
    const key = Object.keys(result.headers).find((k) => k.toLowerCase() === name.trim().toLowerCase());
    return key ? result.headers[key] : false; // unexpected headers shown red
  };

  const submit = (e: React.FormEvent) => {
    e.preventDefault();
    const r = validateHttp({ method, path, headers, body }, expected);
    setResult(r);
    onResult(r.correct);
  };

  const missing = result ? Object.entries(result.headers).filter(([k, v]) => !v && !headers.some((h) => h.name.trim().toLowerCase() === k.toLowerCase())).map(([k]) => k) : [];

  return (
    <Box component="form" onSubmit={submit} aria-label={t.builder}>
      <Stack direction={{ xs: 'column', sm: 'row' }} gap={2}>
        <TextField select label={t.method} value={method} onChange={(e) => setMethod(e.target.value)} sx={{ minWidth: 120, ...okSx(result?.method, result) }} color={ok(result?.method, result)} focused={!!result || undefined}>
          {METHODS.map((m) => <MenuItem key={m} value={m}>{m}</MenuItem>)}
        </TextField>
        <TextField label={t.path} value={path} onChange={(e) => setPath(e.target.value)} fullWidth sx={okSx(result?.path, result)} color={ok(result?.path, result)} focused={!!result || undefined} />
      </Stack>

      <Typography variant="subtitle1" component="h3" sx={{ mt: 2 }}>{t.headers}</Typography>
      {headers.map((h, i) => {
        const v = h.name.trim() ? headerOk(h.name) : undefined;
        return (
          <Stack key={i} direction={{ xs: 'column', sm: 'row' }} gap={1} sx={{ mb: 1 }} alignItems={{ sm: 'center' }}>
            <TextField size="small" label={t.headerName(i + 1)} value={h.name} onChange={(e) => setHeader(i, { name: e.target.value })} sx={okSx(v, v === undefined ? null : result)} />
            <TextField size="small" label={t.headerValue(i + 1)} value={h.value} onChange={(e) => setHeader(i, { value: e.target.value })} sx={{ flex: 1, ...okSx(v, v === undefined ? null : result) }} />
            <IconButton aria-label={t.removeHeader(i + 1)} onClick={() => setHeaders((hs) => hs.filter((_, j) => j !== i))}>✕</IconButton>
          </Stack>
        );
      })}
      <Button size="small" onClick={() => setHeaders((hs) => [...hs, { name: '', value: '' }])}>{t.addHeader}</Button>
      {missing.length > 0 && <Alert severity="warning" sx={{ mt: 1 }}>{t.missingHeaders(missing.length)}</Alert>}

      <TextField label={t.body} value={body} onChange={(e) => setBody(e.target.value)} multiline minRows={3} fullWidth
        sx={{ mt: 2, ...okSx(result?.body, result) }} inputProps={{ className: 'mono' }} helperText={result?.bodyError && (result.bodyError.startsWith('Body') ? t.badJson : t.noBody)} error={!!result?.bodyError} />

      <Button type="submit" variant="contained" sx={{ mt: 2 }}>{t.submit}</Button>

      {correct && (
        <Box sx={{ mt: 2 }}>
          <Typography variant="subtitle1" component="h3">{t.simResponse}</Typography>
          <Typography component="pre" className="mono" sx={{ bgcolor: '#263238', color: '#e0f2f1', p: 2, borderRadius: 2, overflowX: 'auto' }}>{response}</Typography>
        </Box>
      )}
    </Box>
  );
}

function TextAnswer({ onSubmit }: { onSubmit: (v: string) => void }) {
  const { t } = useLang();
  const [v, setV] = useState('');
  return (
    <Box component="form" onSubmit={(e) => { e.preventDefault(); onSubmit(v); }} sx={{ display: 'flex', gap: 1, flexWrap: 'wrap' }}>
      <TextField label={t.yourAnswer} value={v} onChange={(e) => setV(e.target.value)} sx={{ flex: 1, minWidth: 200 }} />
      <Button type="submit" variant="contained" disabled={!v.trim()}>{t.submit}</Button>
    </Box>
  );
}

function MultipleChoice({ options, onSubmit }: { options: string[]; onSubmit: (i: number) => void }) {
  const { t } = useLang();
  const [sel, setSel] = useState<string>('');
  return (
    <Box component="form" onSubmit={(e) => { e.preventDefault(); onSubmit(Number(sel)); }}>
      <RadioGroup aria-label={t.options} value={sel} onChange={(e) => setSel(e.target.value)}>
        {options.map((o, i) => <FormControlLabel key={i} value={String(i)} control={<Radio />} label={o} />)}
      </RadioGroup>
      <Button type="submit" variant="contained" disabled={sel === ''} sx={{ mt: 1 }}>{t.submit}</Button>
    </Box>
  );
}
