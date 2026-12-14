import { useMemo, useState } from 'react';
import { Box, Button, Card, CardActionArea, CardContent, Paper, Stack, Typography } from '@mui/material';
import { useLang } from '../context/LanguageContext';
import { useLocalStorage } from '../hooks/useLocalStorage';

/** Simple spaced repetition: missed terms get a higher weight and appear more often. */
export default function Flashcards() {
  const { glossary, t, openTerm } = useLang();
  const [missed, setMissed] = useLocalStorage<Record<string, number>>('flashcardMisses', {});
  const [seed, setSeed] = useState(0);
  const deck = useMemo(() => {
    const weighted = glossary.flatMap((g) => Array(1 + (missed[g.id] ?? 0) * 2).fill(g));
    const shuffled = weighted.sort(() => Math.random() - 0.5);
    return shuffled.filter((g, i) => shuffled.findIndex((x) => x.id === g.id) === i); // de-dupe, missed float up
    // eslint-disable-next-line react-hooks/exhaustive-deps
  }, [seed, glossary]);
  const [i, setI] = useState(0);
  const [flipped, setFlipped] = useState(false);
  const card = deck[i] ?? deck[0];

  const go = (d: number) => { setFlipped(false); setI((x) => (x + d + deck.length) % deck.length); };
  const mark = (gotIt: boolean) => {
    setMissed((m) => ({ ...m, [card.id]: Math.max(0, (m[card.id] ?? 0) + (gotIt ? -1 : 1)) }));
    go(1);
  };
  const missedTerms = Object.entries(missed).filter(([, n]) => n > 0).map(([id, n]) => [glossary.find((g) => g.id === id)?.term ?? id, n] as const);

  return (
    <Paper sx={{ p: { xs: 2, md: 4 }, maxWidth: 640, mx: 'auto' }}>
      <Typography variant="h4" component="h2" gutterBottom>{t.flashcards}</Typography>
      <Typography color="text.secondary">{t.cardOf(i + 1, deck.length)}</Typography>
      <Card sx={{ my: 2, minHeight: 180 }}>
        <CardActionArea onClick={() => setFlipped((f) => !f)} sx={{ minHeight: 180 }} aria-label={flipped ? t.showTerm : t.showDef}>
          <CardContent sx={{ textAlign: 'center' }} aria-live="polite">
            {flipped ? <Typography>{card.definition}</Typography> : <Typography variant="h5">{card.term}</Typography>}
          </CardContent>
        </CardActionArea>
      </Card>
      <Button size="small" onClick={() => openTerm(card.id)} sx={{ mb: 1 }}>{t.moreDetails}</Button>
      <Stack direction="row" gap={1} flexWrap="wrap" justifyContent="space-between">
        <Button onClick={() => go(-1)}>{t.prev}</Button>
        <Box sx={{ display: 'flex', gap: 1 }}>
          <Button color="error" variant="outlined" onClick={() => mark(false)}>{t.missed}</Button>
          <Button color="success" variant="contained" onClick={() => mark(true)}>{t.gotIt}</Button>
        </Box>
        <Button onClick={() => go(1)}>{t.next}</Button>
      </Stack>
      <Button sx={{ mt: 2 }} onClick={() => { setSeed((s) => s + 1); setI(0); setFlipped(false); }}>{t.reshuffle}</Button>
      {missedTerms.length > 0 && (
        <Typography sx={{ mt: 2 }} color="text.secondary">{t.review}: {missedTerms.map(([t, n]) => `${t} (${n})`).join(', ')}</Typography>
      )}
    </Paper>
  );
}
