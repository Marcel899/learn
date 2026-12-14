import topicsEn from './topics.en.json';
import topicsDe from './topics.de.json';
import exercisesEn from './exercises.en.json';
import exercisesDe from './exercises.de.json';
import glossaryEn from './glossary.en.json';
import glossaryDe from './glossary.de.json';
import type { Exercise, GlossaryTerm, Topic } from '../types';

export type Lang = 'en' | 'de';
export interface Content { topics: Topic[]; exercises: Exercise[]; glossary: GlossaryTerm[] }

export const content: Record<Lang, Content> = {
  en: { topics: topicsEn as Topic[], exercises: exercisesEn as Exercise[], glossary: glossaryEn as GlossaryTerm[] },
  de: { topics: topicsDe as Topic[], exercises: exercisesDe as Exercise[], glossary: glossaryDe as GlossaryTerm[] },
};
