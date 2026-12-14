import topicsEn from './topics.en.json';
import topicsDe from './topics.de.json';
import exercisesEn from './exercises.en.json';
import exercisesDe from './exercises.de.json';
import glossaryEn from './glossary.en.json';
import glossaryDe from './glossary.de.json';
import type { Exercise, GlossaryTerm, Topic } from '../types';

export type Lang = 'en' | 'de';
export interface Content { topics: Topic[]; exercises: Exercise[]; glossary: GlossaryTerm[] }

export const CATEGORIES = ['ai-fundamentals', 'ai-development', 'ai-infrastructure', 'networking', 'infrastructure', 'cybersecurity', 'programming'] as const;

export const quizId = (topicId: string, i: number) => `quiz-${topicId}-${i + 1}`;

/** Every article's knowledge-check question also becomes a Train exercise (shared progress). */
function withQuizExercises(topics: Topic[], base: Exercise[], lang: Lang): Exercise[] {
  const fromQuiz: Exercise[] = topics.flatMap((t) =>
    t.quiz.map((q, i) => ({
      id: quizId(t.id, i), title: `${t.title} · ${i + 1}`, topicId: t.id,
      difficulty: i === 0 ? 'easy' : 'medium', description: t.short, type: 'multiple-choice' as const,
      question: q.q, options: q.options, answer: q.answer,
      hints: [lang === 'de' ? `Lies im Artikel „${t.title}“ nach – Abschnitt „So funktioniert es“.` : `Re-read the article “${t.title}”, section “How it works”.`],
      solution: [q.explain],
    })),
  );
  return [...base, ...fromQuiz];
}

const topics = { en: topicsEn as Topic[], de: topicsDe as Topic[] };
export const content: Record<Lang, Content> = {
  en: { topics: topics.en, exercises: withQuizExercises(topics.en, exercisesEn as Exercise[], 'en'), glossary: glossaryEn as GlossaryTerm[] },
  de: { topics: topics.de, exercises: withQuizExercises(topics.de, exercisesDe as Exercise[], 'de'), glossary: glossaryDe as GlossaryTerm[] },
};
