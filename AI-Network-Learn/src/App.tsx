import { AppBar, Box, Container, Tab, Tabs, Toolbar, Typography } from '@mui/material';
import { Link, Navigate, Route, Routes, useLocation } from 'react-router-dom';
import LearnPage from './components/LearnPage';
import TrainPage from './components/TrainPage';
import GlossaryPage from './components/GlossaryPage';
import Flashcards from './components/Flashcards';

const tabs = [
  { label: 'Learn', to: '/learn' },
  { label: 'Train', to: '/train' },
  { label: 'Glossary', to: '/glossary' },
  { label: 'Flashcards', to: '/flashcards' },
];

export default function App() {
  const { pathname } = useLocation();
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
            aria-label="Main sections"
            component="nav"
          >
            {tabs.map((t) => <Tab key={t.to} label={t.label} component={Link} to={t.to} />)}
          </Tabs>
        </Toolbar>
      </AppBar>
      <Container component="main" maxWidth="lg" sx={{ py: 3 }}>
        <Routes>
          <Route path="/" element={<Navigate to="/learn" replace />} />
          <Route path="/learn/:topicId?" element={<LearnPage />} />
          <Route path="/train/:exerciseId?" element={<TrainPage />} />
          <Route path="/glossary" element={<GlossaryPage />} />
          <Route path="/flashcards" element={<Flashcards />} />
          <Route path="*" element={<Navigate to="/learn" replace />} />
        </Routes>
      </Container>
    </Box>
  );
}
