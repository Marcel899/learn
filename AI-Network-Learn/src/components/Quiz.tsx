import { useState } from 'react';
import { Alert, Box, Button, FormControlLabel, Radio, RadioGroup, Typography } from '@mui/material';
import type { QuizItem } from '../types';
import { useLang } from '../context/LanguageContext';
import { useProgress } from '../context/ProgressContext';
import { quizId } from '../data';
import RichText from './RichText';

function Question({ item, id, n }: { item: QuizItem; id: string; n: number }) {
  const { t } = useLang();
  const { record } = useProgress();
  const [sel, setSel] = useState('');
  const [result, setResult] = useState<boolean | null>(null);
  return (
    <Box component="form" sx={{ mb: 3 }} aria-labelledby={`${id}-q`}
      onSubmit={(e) => { e.preventDefault(); const ok = Number(sel) === item.answer; setResult(ok); record(id, ok); }}>
      <Typography id={`${id}-q`} fontWeight={600}>{n}. {item.q}</Typography>
      <RadioGroup value={sel} onChange={(e) => { setSel(e.target.value); setResult(null); }}>
        {item.options.map((o, i) => <FormControlLabel key={i} value={String(i)} control={<Radio size="small" />} label={o} />)}
      </RadioGroup>
      <Button type="submit" size="small" variant="contained" disabled={sel === ''}>{t.check}</Button>
      <Box aria-live="polite">
        {result !== null && (
          <Alert severity={result ? 'success' : 'error'} sx={{ mt: 1 }}>
            {result ? t.correct : `${t.wrong} `}
            {result && <RichText as="span" html={' ' + item.explain} />}
          </Alert>
        )}
      </Box>
    </Box>
  );
}

export default function Quiz({ topicId, items }: { topicId: string; items: QuizItem[] }) {
  return <>{items.map((q, i) => <Question key={topicId + i} item={q} id={quizId(topicId, i)} n={i + 1} />)}</>;
}
