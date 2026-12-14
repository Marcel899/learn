import { useState } from 'react';
import { Paper, TextField, Typography } from '@mui/material';
import { useSearchParams } from 'react-router-dom';
import { glossary } from '../data';

export default function GlossaryPage() {
  const [params] = useSearchParams();
  const [q, setQ] = useState(params.get('q') ?? '');
  const n = q.trim().toLowerCase();
  const items = [...glossary].sort((a, b) => a.term.localeCompare(b.term))
    .filter((g) => !n || g.term.toLowerCase().includes(n) || g.definition.toLowerCase().includes(n));
  return (
    <Paper sx={{ p: { xs: 2, md: 4 } }}>
      <Typography variant="h4" component="h2" gutterBottom>Glossary</Typography>
      <TextField fullWidth label="Search terms" value={q} onChange={(e) => setQ(e.target.value)} sx={{ mb: 2 }} />
      <Typography aria-live="polite" color="text.secondary">{items.length} term(s)</Typography>
      <dl>
        {items.map((g) => (
          <div key={g.term} style={{ marginBottom: 12 }}>
            <dt><strong>{g.term}</strong></dt>
            <dd style={{ marginLeft: 16 }}>{g.definition}</dd>
          </div>
        ))}
      </dl>
    </Paper>
  );
}
