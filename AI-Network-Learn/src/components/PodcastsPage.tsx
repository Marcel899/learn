import { Card, CardContent, Chip, Paper, Stack, Typography } from '@mui/material';
import { Link } from 'react-router-dom';
import podcasts from '../data/podcasts.json';
import { useLang } from '../context/LanguageContext';
import { useLocalStorage } from '../hooks/useLocalStorage';

const fmt = (s: number) => `${Math.floor(s / 60)}:${String(s % 60).padStart(2, '0')}`;

export default function PodcastsPage() {
  const { lang, t, topics } = useLang();
  const [listened, setListened] = useLocalStorage<string[]>('listenedPodcasts', []);
  return (
    <Paper sx={{ p: { xs: 2, md: 4 } }}>
      <Typography variant="h4" component="h2" gutterBottom>{t.podcasts}</Typography>
      <Typography color="text.secondary" sx={{ mb: 1 }}>{t.podcastIntro}</Typography>
      <Typography fontWeight="bold" sx={{ mb: 2 }}>{t.listened(listened.length, podcasts.length)}</Typography>
      <Stack gap={2}>
        {podcasts.map((p, i) => (
          <Card key={p.id} variant="outlined" component="article" aria-labelledby={`${p.id}-t`}>
            <CardContent>
              <Stack direction="row" gap={1} alignItems="center" flexWrap="wrap" sx={{ mb: 1 }}>
                <Typography id={`${p.id}-t`} variant="h6" component="h3">
                  {listened.includes(p.id) ? '✅ ' : ''}{t.podcast} {i + 1} — {p.title[lang]}
                </Typography>
                <Chip size="small" label={p.level[lang]} color="primary" variant="outlined" />
                <Chip size="small" label={`⏱ ${fmt(p.duration)}`} />
              </Stack>
              <Typography color="text.secondary" sx={{ mb: 1 }}>{p.summary[lang]}</Typography>
              <audio
                controls preload="none" style={{ width: '100%' }}
                src={import.meta.env.BASE_URL + p.file}
                aria-label={`${t.podcast} ${i + 1}: ${p.title[lang]}`}
                onEnded={() => setListened((l) => Array.from(new Set([...l, p.id])))}
              />
              <Stack direction="row" gap={1} flexWrap="wrap" sx={{ mt: 1 }} alignItems="center">
                <Typography variant="body2" color="text.secondary">{t.readMore}:</Typography>
                {p.related.map((id) => {
                  const tp = topics.find((x) => x.id === id);
                  return tp && <Chip key={id} size="small" label={tp.title} component={Link} to={`/learn/${id}`} clickable />;
                })}
              </Stack>
            </CardContent>
          </Card>
        ))}
      </Stack>
    </Paper>
  );
}
