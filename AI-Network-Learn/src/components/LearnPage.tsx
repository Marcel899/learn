import { useMemo, useState } from 'react';
import { Box, Chip, Divider, List, ListItemButton, ListItemText, Paper, Stack, TextField, Tooltip, Typography } from '@mui/material';
import { Link, useNavigate, useParams } from 'react-router-dom';
import { exercises, glossary, topics } from '../data';

export default function LearnPage() {
  const { topicId } = useParams();
  const navigate = useNavigate();
  const [query, setQuery] = useState('');
  const topic = topics.find((t) => t.id === topicId) ?? topics[0];

  const filtered = useMemo(() => {
    const q = query.trim().toLowerCase();
    if (!q) return topics;
    return topics.filter((t) => t.title.toLowerCase().includes(q) || t.keywords?.some((k) => k.includes(q)));
  }, [query]);

  const terms = glossary.filter((g) => topic.glossary?.includes(g.term));
  const related = topics.filter((t) => topic.related?.includes(t.id));
  const practice = exercises.filter((e) => e.topicId === topic.id);

  return (
    <Box sx={{ display: 'flex', flexDirection: { xs: 'column', md: 'row' }, gap: 3 }}>
      <Paper component="aside" aria-label="Topics" sx={{ width: { md: 280 }, flexShrink: 0, p: 2, alignSelf: 'flex-start' }}>
        <TextField
          fullWidth size="small" label="Search topics" value={query}
          onChange={(e) => setQuery(e.target.value)}
          inputProps={{ 'aria-label': 'Search topics by title or keyword' }}
        />
        <List component="nav" aria-label="Topic list">
          {filtered.map((t) => (
            <ListItemButton key={t.id} selected={t.id === topic.id} onClick={() => navigate(`/learn/${t.id}`)}
              aria-current={t.id === topic.id ? 'page' : undefined}>
              <ListItemText primary={t.title} />
            </ListItemButton>
          ))}
          {filtered.length === 0 && <Typography sx={{ p: 1 }} color="text.secondary">No topics match.</Typography>}
        </List>
      </Paper>

      <Paper component="article" sx={{ flex: 1, p: { xs: 2, md: 4 }, minWidth: 0 }}>
        <Typography variant="h4" component="h2" gutterBottom>{topic.title}</Typography>
        {topic.image && (
          <Box component="figure" sx={{ m: 0, mb: 2, textAlign: 'center' }}>
            <img src={import.meta.env.BASE_URL + topic.image.replace(/^\//, "")} alt={`Diagram: ${topic.title}`} style={{ maxWidth: '100%', maxHeight: 260 }} />
          </Box>
        )}
        {/* Content is trusted seed data shipped with the app */}
        <div className="topic-content" dangerouslySetInnerHTML={{ __html: topic.content }} />

        <Divider sx={{ my: 3 }} />
        <section aria-labelledby="gl-h">
          <Typography id="gl-h" variant="h6" component="h3">Glossary terms</Typography>
          <Stack direction="row" flexWrap="wrap" gap={1} sx={{ my: 1 }}>
            {terms.map((g) => (
              <Tooltip key={g.term} title={g.definition}>
                <Chip label={g.term} component={Link} to={`/glossary?q=${encodeURIComponent(g.term)}`} clickable />
              </Tooltip>
            ))}
          </Stack>
        </section>
        <section aria-labelledby="rel-h">
          <Typography id="rel-h" variant="h6" component="h3" sx={{ mt: 2 }}>Related topics</Typography>
          <Stack direction="row" flexWrap="wrap" gap={1} sx={{ my: 1 }}>
            {related.map((t) => <Chip key={t.id} color="primary" variant="outlined" label={t.title} component={Link} to={`/learn/${t.id}`} clickable />)}
          </Stack>
        </section>
        {practice.length > 0 && (
          <section aria-labelledby="pr-h">
            <Typography id="pr-h" variant="h6" component="h3" sx={{ mt: 2 }}>Practice</Typography>
            <Stack direction="row" flexWrap="wrap" gap={1} sx={{ my: 1 }}>
              {practice.map((e) => <Chip key={e.id} color="secondary" label={e.title} component={Link} to={`/train/${e.id}`} clickable />)}
            </Stack>
          </section>
        )}
      </Paper>
    </Box>
  );
}
