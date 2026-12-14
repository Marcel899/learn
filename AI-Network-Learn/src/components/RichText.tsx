import { useLang } from '../context/LanguageContext';

/** Renders trusted seed HTML; [[termId|label]] becomes a button that opens the term explanation. */
export function toHtml(src: string) {
  return src.replace(/\[\[([a-z0-9-]+)\|([^\]]+)\]\]/g, '<button type="button" class="term" data-term="$1">$2</button>');
}

export default function RichText({ html, as: Tag = 'div' }: { html: string; as?: 'div' | 'span' }) {
  const { openTerm } = useLang();
  return (
    <Tag
      onClick={(e) => {
        const el = (e.target as HTMLElement).closest('[data-term]');
        if (el) openTerm(el.getAttribute('data-term')!);
      }}
      dangerouslySetInnerHTML={{ __html: toHtml(html) }}
    />
  );
}
