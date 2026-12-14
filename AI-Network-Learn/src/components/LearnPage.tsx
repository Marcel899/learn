import { useEffect, useMemo, useState } from 'react';
import { Box, List, ListItemButton, ListItemText, ListSubheader, Paper, TextField, Typography } from '@mui/material';
import { useNavigate, useParams } from 'react-router-dom';
import { useLang } from '../context/LanguageContext';
import { CATEGORIES } from '../data';
import ArticleView from './ArticleView';

export default function LearnPage() {
  const { topicId } = useParams();
  const { topics, t } = useLang();
  const navigate = useNavigate();
  const [query, setQuery] = useState('');
  const topic = topics.find((x) => x.id === topicId) ?? topics[0];
  useEffect(() => { window.scrollTo({ top: 0 }); }, [topic.id]);

  const filtered = useMemo(() => {
    const q = query.trim().toLowerCase();
    if (!q) return topics;
    return topics.filter((x) => [x.title, x.short, ...x.keywords].some((s) => s.toLowerCase().includes(q)));
  }, [query, topics]);

  return (
    <Box sx={{ display: 'flex', flexDirection: { xs: 'column', md: 'row' }, gap: 3 }}>
      <Paper component="aside" aria-label={t.topics}
        sx={{ width: { md: 290 }, flexShrink: 0, p: 2, alignSelf: 'flex-start', position: { md: 'sticky' }, top: { md: 80 }, maxHeight: { md: 'calc(100vh - 100px)' }, overflowY: 'auto' }}>
        <TextField fullWidth size="small" label={t.searchTopics} value={query} onChange={(e) => setQuery(e.target.value)} />
        <List component="nav" aria-label={t.topicList} dense>
          {CATEGORIES.map((c) => {
            const items = filtered.filter((x) => x.category === c);
            if (!items.length) return null;
            return (
              <li key={c}>
                <ul style={{ padding: 0 }}>
                  <ListSubheader sx={{ lineHeight: '32px', mt: 1, fontWeight: 700 }}>{t.categories[c]}</ListSubheader>
                  {items.map((x) => (
                    <ListItemButton key={x.id} selected={x.id === topic.id} onClick={() => navigate(`/learn/${x.id}`)}
                      aria-current={x.id === topic.id ? 'page' : undefined} sx={{ borderRadius: 1 }}>
                      <ListItemText primary={x.title} />
                    </ListItemButton>
                  ))}
                </ul>
              </li>
            );
          })}
          {filtered.length === 0 && <Typography sx={{ p: 1 }} color="text.secondary">{t.noTopics}</Typography>}
        </List>
      </Paper>
      <Paper sx={{ flex: 1, p: { xs: 2, md: 4 }, minWidth: 0 }}>
        <ArticleView topic={topic} />
      </Paper>
    </Box>
  );
}
