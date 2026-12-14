import { useEffect, useMemo, useRef, useState } from 'react';
import { Box, Button, Stack, Typography } from '@mui/material';
import { CLEAR, Shell, checkTask } from '../lib/shell';
import { useLang } from '../context/LanguageContext';
import type { ShellCheck } from '../types';

interface Line { prompt?: string; text: string; err?: boolean }

export default function TerminalExercise({ files, dirs, cwd, tasks, onResult }: {
  files: Record<string, string>; dirs?: string[]; cwd?: string; tasks: { label: string; check: ShellCheck }[]; onResult: (ok: boolean) => void;
}) {
  const { t } = useLang();
  const make = () => new Shell({ files, dirs, cwd });
  const [sh, setSh] = useState(make);
  const [lines, setLines] = useState<Line[]>([{ text: t.termHint }]);
  const [input, setInput] = useState('');
  const [hIdx, setHIdx] = useState<number | null>(null);
  const [tick, setTick] = useState(0);
  const [reported, setReported] = useState(false);
  const inputRef = useRef<HTMLInputElement>(null);
  const endRef = useRef<HTMLDivElement>(null);

  const status = useMemo(() => tasks.map((x) => checkTask(sh, x.check)), [sh, tasks, tick]);
  const allDone = status.every(Boolean);

  useEffect(() => { if (allDone && !reported) { setReported(true); onResult(true); } }, [allDone, reported, onResult]);
  useEffect(() => { endRef.current?.scrollIntoView({ block: 'nearest' }); }, [lines]);

  const submit = () => {
    const prompt = sh.prompt();
    const out = sh.run(input);
    if (out === CLEAR) setLines([]);
    else setLines((ls) => [...ls, { prompt, text: input }, ...(out ? [{ text: out, err: /: (No such|cannot|command not found|missing|Is a|Not a|refusing|syntax)/.test(out) }] : [])]);
    setInput(''); setHIdx(null); setTick((n) => n + 1);
  };

  const onKey = (e: React.KeyboardEvent<HTMLInputElement>) => {
    const hist = sh.history;
    if (e.key === 'Enter') { e.preventDefault(); submit(); }
    else if (e.key === 'ArrowUp' && hist.length) {
      e.preventDefault(); const i = hIdx === null ? hist.length - 1 : Math.max(0, hIdx - 1); setHIdx(i); setInput(hist[i]);
    } else if (e.key === 'ArrowDown' && hIdx !== null) {
      e.preventDefault(); const i = hIdx + 1; if (i >= hist.length) { setHIdx(null); setInput(''); } else { setHIdx(i); setInput(hist[i]); }
    } else if (e.key === 'Tab') { e.preventDefault(); setInput(sh.complete(input)); }
    else if (e.key === 'l' && e.ctrlKey) { e.preventDefault(); setLines([]); }
  };

  const reset = () => { setSh(make()); setLines([{ text: t.termHint }]); setInput(''); setTick((n) => n + 1); };

  return (
    <Box>
      <div className="terminal" onClick={() => inputRef.current?.focus()}>
        <div className="ide-bar"><span className="ide-dot" /><span className="ide-dot" /><span className="ide-dot" /><span className="ide-file">{t.terminal} — bash</span></div>
        <div className="terminal-body" role="log" aria-live="polite">
          {lines.map((l, i) => (
            <div key={i} className={l.err ? 'err' : l.prompt ? '' : 'muted-out'}>
              {l.prompt && <span className="prompt">{l.prompt} </span>}{l.text}
            </div>
          ))}
          <div className="terminal-input">
            <span className="prompt">{sh.prompt()} </span>
            <input ref={inputRef} value={input} onChange={(e) => setInput(e.target.value)} onKeyDown={onKey} aria-label={t.terminal}
              spellCheck={false} autoCapitalize="off" autoComplete="off" autoCorrect="off" />
          </div>
          <div ref={endRef} />
        </div>
      </div>

      <Box component="section" aria-label={t.tasks} sx={{ mt: 2 }}>
        <Typography variant="subtitle1" component="h3" fontWeight={600}>{t.tasks}</Typography>
        <ol className="task-list">
          {tasks.map((x, i) => <li key={i} className={status[i] ? 'done' : ''}><span className="task-box" aria-hidden="true">{status[i] ? '✓' : ''}</span>{x.label}</li>)}
        </ol>
      </Box>
      <Stack direction="row" gap={1}><Button color="inherit" onClick={reset}>{t.resetTerminal}</Button></Stack>
    </Box>
  );
}
