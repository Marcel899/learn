import { AppBar, Box, Container, Tab, Tabs, ToggleButton, ToggleButtonGroup, Toolbar, Typography } from '@mui/material';
import { useLang } from './context/LanguageContext';
import { Link, Navigate, Route, Routes, useLocation } from 'react-router-dom';
import LearnPage from './components/LearnPage';
import TrainPage from './components/TrainPage';
import GlossaryPage from './components/GlossaryPage';
import Flashcards from './components/Flashcards';
import PodcastsPage from './components/PodcastsPage';


export default function App() {
  const { pathname } = useLocation();
  const { t, lang, setLang } = useLang();
  const tabs = [
    { label: t.learn, to: '/learn' },
    { label: t.train, to: '/train' },
    { label: t.podcasts, to: '/podcasts' },
    { label: t.glossary, to: '/glossary' },
    { label: t.flashcards, to: '/flashcards' },
  ];
  const current = tabs.findIndex((t) => pathname.startsWith(t.to));
  return (
    <Box sx={{ minHeight: '100vh', bgcolor: 'grey.50' }}>
      <AppBar position="sticky" component="header">
        <Toolbar sx={{ flexWrap: 'wrap', gap: 1 }}>
          <Typography variant="h6" component="h1" sx={{ mr: 2 }}>AI-Network-Learn</Typography>
          <Tabs
            value={current === -1 ? false : current}
            textColor="inherit"
            indicatorColor="secondary"
            variant="scrollable"
            allowScrollButtonsMobile
            aria-label={t.sections}
            sx={{ flex: 1 }}
            component="nav"
          >
            {tabs.map((t) => <Tab key={t.to} label={t.label} component={Link} to={t.to} />)}
          </Tabs>
          <ToggleButtonGroup
            size="small" exclusive value={lang} aria-label={t.language}
            onChange={(_, v) => v && setLang(v)}
            sx={{ bgcolor: 'rgba(255,255,255,0.15)', '& .MuiToggleButton-root': { color: 'white', px: 1.5, fontWeight: 600 }, '& .Mui-selected': { bgcolor: 'rgba(255,255,255,0.35) !important', color: 'white !important' } }}
          >
            <ToggleButton value="en" aria-label="English">EN</ToggleButton>
            <ToggleButton value="de" aria-label="Deutsch">DE</ToggleButton>
          </ToggleButtonGroup>
        </Toolbar>
      </AppBar>
      <Container component="main" maxWidth="lg" sx={{ py: 3 }}>
        <Routes>
          <Route path="/" element={<Navigate to="/learn" replace />} />
          <Route path="/learn/:topicId?" element={<LearnPage />} />
          <Route path="/train/:exerciseId?" element={<TrainPage />} />
          <Route path="/podcasts" element={<PodcastsPage />} />
          <Route path="/glossary" element={<GlossaryPage />} />
          <Route path="/flashcards" element={<Flashcards />} />
          <Route path="*" element={<Navigate to="/learn" replace />} />
        </Routes>
      </Container>
    </Box>
  );
}
