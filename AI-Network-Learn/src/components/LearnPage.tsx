import { useMemo, useState } from 'react';
import { Box, Chip, Divider, List, ListItemButton, ListItemText, Paper, Stack, TextField, Tooltip, Typography } from '@mui/material';
import { Link, useNavigate, useParams } from 'react-router-dom';
import { useLang } from '../context/LanguageContext';
import RichText from './RichText';

export default function LearnPage() {
  const { topicId } = useParams();
  const { topics, exercises, glossary, t, openTerm } = useLang();
  const navigate = useNavigate();
  const [query, setQuery] = useState('');
  const topic = topics.find((t) => t.id === topicId) ?? topics[0];

  const filtered = useMemo(() => {
    const q = query.trim().toLowerCase();
    if (!q) return topics;
    return topics.filter((t) => t.title.toLowerCase().includes(q) || t.keywords?.some((k) => k.includes(q)));
  }, [query, topics]);

  const terms = glossary.filter((g) => topic.glossary?.includes(g.id));
  const related = topics.filter((t) => topic.related?.includes(t.id));
  const practice = exercises.filter((e) => e.topicId === topic.id);

  return (
    <Box sx={{ display: 'flex', flexDirection: { xs: 'column', md: 'row' }, gap: 3 }}>
      <Paper component="aside" aria-label={t.topics} sx={{ width: { md: 280 }, flexShrink: 0, p: 2, alignSelf: 'flex-start' }}>
        <TextField
          fullWidth size="small" label={t.searchTopics} value={query}
          onChange={(e) => setQuery(e.target.value)}
          inputProps={{ 'aria-label': t.searchTopics }}
        />
        <List component="nav" aria-label={t.topicList}>
          {filtered.map((t) => (
            <ListItemButton key={t.id} selected={t.id === topic.id} onClick={() => navigate(`/learn/${t.id}`)}
              aria-current={t.id === topic.id ? 'page' : undefined}>
              <ListItemText primary={t.title} />
            </ListItemButton>
          ))}
          {filtered.length === 0 && <Typography sx={{ p: 1 }} color="text.secondary">{t.noTopics}</Typography>}
        </List>
      </Paper>

      <Paper component="article" sx={{ flex: 1, p: { xs: 2, md: 4 }, minWidth: 0 }}>
        <Typography variant="h4" component="h2" gutterBottom>{topic.title}</Typography>
        {topic.image && (
          <Box component="figure" sx={{ m: 0, mb: 2, textAlign: 'center' }}>
            <img src={import.meta.env.BASE_URL + topic.image.replace(/^\//, "")} alt={`${t.diagram}: ${topic.title}`} style={{ maxWidth: '100%', maxHeight: 260 }} />
          </Box>
        )}
        <Typography variant="body2" color="text.secondary" sx={{ mb: 2 }}>{t.clickHint}</Typography>
        {/* Content is trusted seed data shipped with the app */}
        <div className="topic-content"><RichText html={topic.content} /></div>

        <Divider sx={{ my: 3 }} />
        <section aria-labelledby="gl-h">
          <Typography id="gl-h" variant="h6" component="h3">{t.glossaryTerms}</Typography>
          <Stack direction="row" flexWrap="wrap" gap={1} sx={{ my: 1 }}>
            {terms.map((g) => (
              <Tooltip key={g.id} title={g.definition}>
                <Chip label={g.term} onClick={() => openTerm(g.id)} clickable />
              </Tooltip>
            ))}
          </Stack>
        </section>
        <section aria-labelledby="rel-h">
          <Typography id="rel-h" variant="h6" component="h3" sx={{ mt: 2 }}>{t.relatedTopics}</Typography>
          <Stack direction="row" flexWrap="wrap" gap={1} sx={{ my: 1 }}>
            {related.map((t) => <Chip key={t.id} color="primary" variant="outlined" label={t.title} component={Link} to={`/learn/${t.id}`} clickable />)}
          </Stack>
        </section>
        {practice.length > 0 && (
          <section aria-labelledby="pr-h">
            <Typography id="pr-h" variant="h6" component="h3" sx={{ mt: 2 }}>{t.practice}</Typography>
            <Stack direction="row" flexWrap="wrap" gap={1} sx={{ my: 1 }}>
              {practice.map((e) => <Chip key={e.id} color="secondary" label={e.title} component={Link} to={`/train/${e.id}`} clickable />)}
            </Stack>
          </section>
        )}
      </Paper>
    </Box>
  );
}
