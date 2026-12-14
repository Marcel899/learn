import { createContext, useContext, useEffect, useMemo, useState, type ReactNode } from 'react';
import { createLinker } from '../lib/linkify';
import { Box, Button, Dialog, DialogActions, DialogContent, DialogTitle, Typography } from '@mui/material';
import { Link } from 'react-router-dom';
import { useLocalStorage } from '../hooks/useLocalStorage';
import { content, type Content, type Lang } from '../data';
import { strings, type Strings } from '../i18n';
import RichText from '../components/RichText';

interface LangValue extends Content { lang: Lang; setLang: (l: Lang) => void; t: Strings; openTerm: (id: string) => void; linkify: (html: string, exclude?: string) => string }
const Ctx = createContext<LangValue | null>(null);

const initialLang = (): Lang => (navigator.language?.toLowerCase().startsWith('de') ? 'de' : 'en');

export function LanguageProvider({ children }: { children: ReactNode }) {
  const [lang, setLang] = useLocalStorage<Lang>('language', initialLang());
  const [termId, setTermId] = useState<string | null>(null);
  const data = content[lang];
  const t = strings[lang];
  const term = data.glossary.find((g) => g.id === termId);
  const { linkify } = useMemo(() => createLinker(data.glossary), [data.glossary]);

  useEffect(() => { document.documentElement.lang = lang; }, [lang]);

  return (
    <Ctx.Provider value={{ ...data, lang, setLang, t, openTerm: setTermId, linkify }}>
      {children}
      <Dialog open={!!term} onClose={() => setTermId(null)} fullWidth maxWidth="sm" aria-labelledby="term-title">
        {term && (
          <>
            <DialogTitle id="term-title">{term.term}</DialogTitle>
            <DialogContent dividers>
              <Typography variant="overline" color="text.secondary">{t.inShort}</Typography>
              <Typography sx={{ mb: 2, fontWeight: 500 }}>{term.definition}</Typography>
              <Typography variant="overline" color="text.secondary">{t.inDetail}</Typography>
              <Box className="topic-content"><RichText html={term.details} exclude={term.id} /></Box>
            </DialogContent>
            <DialogActions>
              {term.topicId && (
                <Button variant="outlined" component={Link} to={`/learn/${term.topicId}`} onClick={() => setTermId(null)}>{t.openArticle}</Button>
              )}
              <Button component={Link} to={`/glossary?q=${encodeURIComponent(term.term)}`} onClick={() => setTermId(null)}>{t.openGlossary}</Button>
              <Button variant="contained" onClick={() => setTermId(null)}>{t.close}</Button>
            </DialogActions>
          </>
        )}
      </Dialog>
    </Ctx.Provider>
  );
}

export function useLang() {
  const v = useContext(Ctx);
  if (!v) throw new Error('useLang must be used inside LanguageProvider');
  return v;
}
