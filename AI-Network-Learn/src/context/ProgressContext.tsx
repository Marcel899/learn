import { createContext, useContext, type ReactNode } from 'react';
import { useLocalStorage } from '../hooks/useLocalStorage';

export interface Attempt { score: number; attempts: number; lastCorrect: boolean }

interface ProgressValue {
  completed: string[];
  scores: Record<string, Attempt>;
  record: (id: string, correct: boolean) => void;
  reset: () => void;
}

const Ctx = createContext<ProgressValue | null>(null);

export function ProgressProvider({ children }: { children: ReactNode }) {
  const [completed, setCompleted] = useLocalStorage<string[]>('completedExercises', []);
  const [scores, setScores] = useLocalStorage<Record<string, Attempt>>('exerciseScores', {});

  const record = (id: string, correct: boolean) => {
    // wrong answers mark the exercise incomplete so it can be revisited
    setCompleted((c) => (correct ? Array.from(new Set([...c, id])) : c.filter((x) => x !== id)));
    setScores((s) => {
      const prev = s[id] ?? { score: 0, attempts: 0, lastCorrect: false };
      const attempts = prev.attempts + 1;
      // first-try correct = 100, each extra attempt costs 25 (min 25)
      const score = correct ? Math.max(prev.score, Math.max(25, 100 - (attempts - 1) * 25)) : prev.score;
      return { ...s, [id]: { score, attempts, lastCorrect: correct } };
    });
  };
  const reset = () => { setCompleted([]); setScores({}); };

  return <Ctx.Provider value={{ completed, scores, record, reset }}>{children}</Ctx.Provider>;
}

export function useProgress() {
  const v = useContext(Ctx);
  if (!v) throw new Error('useProgress must be used inside ProgressProvider');
  return v;
}
