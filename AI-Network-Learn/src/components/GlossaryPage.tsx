import { useEffect, useState } from 'react';
import { Accordion, AccordionDetails, AccordionSummary, Paper, TextField, Typography } from '@mui/material';
import { useSearchParams } from 'react-router-dom';
import { useLang } from '../context/LanguageContext';
import RichText from './RichText';

export default function GlossaryPage() {
  const { glossary, t, lang } = useLang();
  const [params] = useSearchParams();
  const [q, setQ] = useState(params.get('q') ?? '');
  useEffect(() => { setQ(params.get('q') ?? ''); }, [params]);
  const n = q.trim().toLowerCase();
  const items = [...glossary].sort((a, b) => a.term.localeCompare(b.term, lang))
    .filter((g) => !n || g.term.toLowerCase().includes(n) || g.definition.toLowerCase().includes(n));
  return (
    <Paper sx={{ p: { xs: 2, md: 4 } }}>
      <Typography variant="h4" component="h2" gutterBottom>{t.glossary}</Typography>
      <TextField fullWidth label={t.searchTerms} value={q} onChange={(e) => setQ(e.target.value)} sx={{ mb: 2 }} />
      <Typography aria-live="polite" color="text.secondary" sx={{ mb: 1 }}>{t.termCount(items.length)}</Typography>
      {items.map((g) => (
        <Accordion key={g.id} defaultExpanded={items.length === 1} disableGutters>
          <AccordionSummary expandIcon={<span aria-hidden>▾</span>} aria-controls={`gl-${g.id}`} id={`gl-${g.id}-h`}>
            <Typography><strong>{g.term}</strong> — {g.definition}</Typography>
          </AccordionSummary>
          <AccordionDetails id={`gl-${g.id}`} className="topic-content">
            <RichText html={g.details} />
          </AccordionDetails>
        </Accordion>
      ))}
    </Paper>
  );
}
