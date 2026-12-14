import type { GlossaryTerm } from '../types';

const SKIP = new Set(['CODE', 'PRE', 'BUTTON', 'A', 'H1', 'H2', 'H3', 'H4', 'H5', 'H6']);
const esc = (s: string) => s.replace(/[.*+?^${}()|[\]\\]/g, '\\$&');

export interface Linker { linkify: (html: string, exclude?: string) => string }

/**
 * Builds a function that turns every known technical term in an HTML string into a
 * clickable <button class="term">. Aliases containing capitals match exactly (TLS, Docker);
 * lowercase aliases match case-insensitively (server, Server). Code blocks are left alone.
 */
export function createLinker(glossary: GlossaryTerm[]): Linker {
  const exact = new Map<string, string>();
  const lower = new Map<string, string>();
  for (const g of glossary)
    for (const a of [...g.aliases, g.term])
      (/[A-ZÄÖÜ]/.test(a) ? exact.set(a, g.id) : lower.set(a.toLowerCase(), g.id));
  const all = [...new Set([...exact.keys(), ...lower.keys()])].sort((a, b) => b.length - a.length);
  const re = new RegExp(`(?<![\\p{L}\\p{N}_\\-/])(${all.map(esc).join('|')})(?![\\p{L}\\p{N}_])`, 'giu');

  const idFor = (m: string) => exact.get(m) ?? lower.get(m.toLowerCase());

  function linkify(src: string, exclude?: string) {
    // legacy [[id|label]] markup
    src = src.replace(/\[\[([a-z0-9-]+)\|([^\]]+)\]\]/g, '<button type="button" class="term" data-term="$1">$2</button>');
    const doc = new DOMParser().parseFromString(`<body>${src}</body>`, 'text/html');
    const walker = doc.createTreeWalker(doc.body, NodeFilter.SHOW_TEXT);
    const nodes: Text[] = [];
    for (let n = walker.nextNode(); n; n = walker.nextNode()) {
      let p = n.parentElement, skip = false;
      while (p && p !== doc.body) { if (SKIP.has(p.tagName)) { skip = true; break; } p = p.parentElement; }
      if (!skip) nodes.push(n as Text);
    }
    for (const node of nodes) {
      const text = node.data;
      let last = 0, changed = false;
      const frag = doc.createDocumentFragment();
      for (const m of text.matchAll(re)) {
        const id = idFor(m[0]);
        // exact-case aliases must match exactly; skip ids we exclude
        if (!id || id === exclude || (!lower.has(m[0].toLowerCase()) && !exact.has(m[0]))) continue;
        frag.append(text.slice(last, m.index));
        const b = doc.createElement('button');
        b.type = 'button'; b.className = 'term'; b.dataset.term = id; b.textContent = m[0];
        frag.append(b);
        last = m.index! + m[0].length; changed = true;
      }
      if (!changed) continue;
      frag.append(text.slice(last));
      node.replaceWith(frag);
    }
    return doc.body.innerHTML;
  }
  return { linkify };
}
