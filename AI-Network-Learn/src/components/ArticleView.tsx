import { useMemo } from 'react';
import { Box, Chip, Divider, Stack, Typography } from '@mui/material';
import { Link } from 'react-router-dom';
import type { Topic } from '../types';
import { useLang } from '../context/LanguageContext';
import RichText from './RichText';
import Quiz from './Quiz';

function Section({ n, title, children }: { n: number; title: string; children: React.ReactNode }) {
  return (
    <Box component="section" aria-labelledby={`sec-${n}`} sx={{ mb: 3 }}>
      <Typography id={`sec-${n}`} variant="h6" component="h3" sx={{ display: 'flex', alignItems: 'center', gap: 1, mb: 1 }}>
        <Box component="span" sx={{ bgcolor: 'primary.main', color: 'white', borderRadius: '50%', width: 28, height: 28, fontSize: 15, display: 'inline-flex', alignItems: 'center', justifyContent: 'center', flexShrink: 0 }} aria-hidden>{n}</Box>
        {title}
      </Typography>
      {children}
    </Box>
  );
}

export default function ArticleView({ topic }: { topic: Topic }) {
  const { t, topics, glossary, exercises, openTerm, linkify } = useLang();
  const related = topic.related.map((id) => topics.find((x) => x.id === id)).filter(Boolean) as Topic[];
  const practice = exercises.filter((e) => e.topicId === topic.id && !e.id.startsWith('quiz-'));
  // all glossary terms detected anywhere in the article
  const termIds = useMemo(() => {
    const html = linkify([topic.simple, topic.internals, topic.example, ...topic.misconceptions].join(' '), topic.id);
    return [...new Set([...html.matchAll(/data-term="([^"]+)"/g)].map((m) => m[1]))];
  }, [topic, linkify]);
  const terms = termIds.map((id) => glossary.find((g) => g.id === id)).filter(Boolean);

  return (
    <article>
      <Typography variant="overline" color="text.secondary">{t.categories[topic.category]}</Typography>
      <Typography variant="h4" component="h2" gutterBottom>{topic.title}</Typography>
      <Typography variant="body2" color="text.secondary" sx={{ mb: 3 }}>{t.clickHint}</Typography>

      <Section n={1} title={t.s1}>
        <div className="topic-content tip-box"><RichText html={topic.simple} exclude={topic.id} /></div>
      </Section>
      <Section n={2} title={t.s2}>
        <Box component="figure" sx={{ m: 0, textAlign: 'center', p: 2, bgcolor: 'grey.50', borderRadius: 2 }}>
          <img src={import.meta.env.BASE_URL + topic.image.replace(/^\//, '')} alt={`${t.diagram}: ${topic.title}`} style={{ maxWidth: '100%', maxHeight: 320 }} />
        </Box>
      </Section>
      <Section n={3} title={t.s3}>
        <div className="topic-content"><RichText html={topic.internals} exclude={topic.id} /></div>
      </Section>
      <Section n={4} title={t.s4}>
        <div className="topic-content example-box"><RichText html={topic.example} exclude={topic.id} /></div>
      </Section>
      <Section n={5} title={t.s5}>
        <Box className="code-block">
          <Box className="code-lang">{topic.code.lang}</Box>
          <pre><code>{topic.code.source}</code></pre>
        </Box>
      </Section>
      <Section n={6} title={t.s6}>
        <ul className="topic-content misconceptions">
          {topic.misconceptions.map((m, i) => <li key={i}><RichText as="span" html={m} exclude={topic.id} /></li>)}
        </ul>
      </Section>
      <Section n={7} title={t.s7}>
        <Stack direction="row" flexWrap="wrap" gap={1} sx={{ mb: 2 }}>
          {related.map((r) => <Chip key={r.id} color="primary" label={r.title} component={Link} to={`/learn/${r.id}`} clickable />)}
        </Stack>
        <Typography variant="subtitle2" color="text.secondary">{t.termsHere}</Typography>
        <Stack direction="row" flexWrap="wrap" gap={1} sx={{ mt: 1 }}>
          {terms.map((g) => <Chip key={g!.id} size="small" variant="outlined" label={g!.term} onClick={() => openTerm(g!.id)} clickable />)}
        </Stack>
        {practice.length > 0 && (
          <Stack direction="row" flexWrap="wrap" gap={1} sx={{ mt: 2 }} alignItems="center">
            <Typography variant="subtitle2" color="text.secondary">{t.practice}:</Typography>
            {practice.map((e) => <Chip key={e.id} size="small" color="secondary" label={e.title} component={Link} to={`/train/${e.id}`} clickable />)}
          </Stack>
        )}
      </Section>
      <Divider sx={{ mb: 3 }} />
      <Section n={8} title={t.s8}>
        <Quiz key={topic.id} topicId={topic.id} items={topic.quiz} />
      </Section>
    </article>
  );
}
