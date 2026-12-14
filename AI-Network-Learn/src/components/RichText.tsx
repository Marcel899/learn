import { useMemo } from 'react';
import { useLang } from '../context/LanguageContext';

/** Renders trusted seed HTML with every known technical term turned into a clickable button. */
export default function RichText({ html, exclude, as: Tag = 'div' }: { html: string; exclude?: string; as?: 'div' | 'span' }) {
  const { openTerm, linkify } = useLang();
  const out = useMemo(() => linkify(html, exclude), [html, exclude, linkify]);
  return (
    <Tag
      onClick={(e) => {
        const el = (e.target as HTMLElement).closest('[data-term]');
        if (el) openTerm(el.getAttribute('data-term')!);
      }}
      dangerouslySetInnerHTML={{ __html: out }}
    />
  );
}
