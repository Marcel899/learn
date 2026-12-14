import { useRef } from 'react';

/** Lightweight code editor: line numbers, Tab = 4 spaces, Enter keeps indentation, Ctrl+Enter triggers onRun. */
export default function CodeEditor({ value, onChange, onRun, label, filename = 'main.py' }: {
  value: string; onChange: (v: string) => void; onRun?: () => void; label: string; filename?: string;
}) {
  const ref = useRef<HTMLTextAreaElement>(null);
  const gutter = useRef<HTMLDivElement>(null);
  const lines = value.split('\n').length;

  const insert = (text: string, start: number, end: number, caret: number) => {
    const next = value.slice(0, start) + text + value.slice(end);
    onChange(next);
    requestAnimationFrame(() => { ref.current?.setSelectionRange(caret, caret); });
  };

  const onKeyDown = (e: React.KeyboardEvent<HTMLTextAreaElement>) => {
    const ta = e.currentTarget; const { selectionStart: s, selectionEnd: en } = ta;
    if (e.key === 'Enter' && (e.ctrlKey || e.metaKey)) { e.preventDefault(); onRun?.(); return; }
    if (e.key === 'Tab' && !e.shiftKey) { e.preventDefault(); insert('    ', s, en, s + 4); return; }
    if (e.key === 'Tab' && e.shiftKey) {
      e.preventDefault();
      const ls = value.lastIndexOf('\n', s - 1) + 1;
      const n = value.slice(ls, ls + 4).match(/^ */)![0].length;
      if (n) { onChange(value.slice(0, ls) + value.slice(ls + n)); requestAnimationFrame(() => ta.setSelectionRange(s - n, s - n)); }
      return;
    }
    if (e.key === 'Enter') {
      e.preventDefault();
      const ls = value.lastIndexOf('\n', s - 1) + 1;
      const cur = value.slice(ls, s);
      let ind = cur.match(/^ */)![0];
      if (/:\s*$/.test(cur)) ind += '    ';
      insert('\n' + ind, s, en, s + 1 + ind.length);
    }
  };

  return (
    <div className="ide">
      <div className="ide-bar"><span className="ide-dot" /><span className="ide-dot" /><span className="ide-dot" /><span className="ide-file">{filename}</span></div>
      <div className="ide-body">
        <div className="ide-gutter" ref={gutter} aria-hidden="true">
          {Array.from({ length: lines }, (_, i) => <div key={i}>{i + 1}</div>)}
        </div>
        <textarea
          ref={ref} className="ide-text" value={value} spellCheck={false} autoCapitalize="off" autoComplete="off" autoCorrect="off"
          aria-label={label} rows={Math.max(10, lines + 1)}
          onChange={(e) => onChange(e.target.value)} onKeyDown={onKeyDown}
          onScroll={(e) => { if (gutter.current) gutter.current.scrollTop = e.currentTarget.scrollTop; }}
        />
      </div>
    </div>
  );
}
