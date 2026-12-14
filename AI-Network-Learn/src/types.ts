export interface Topic {
  id: string; title: string; content: string; image?: string;
  keywords?: string[]; related?: string[]; glossary?: string[];
}
export interface GlossaryTerm { id: string; term: string; definition: string; details: string }
export type Difficulty = 'easy' | 'medium' | 'hard';
export interface HttpAnswer { method: string; path: string; headers: Record<string, string>; body?: unknown }
interface Base {
  id: string; title: string; topicId: string; difficulty: Difficulty;
  description: string; question: string; hints: string[]; solution: string[];
}
export type Exercise =
  | (Base & { type: 'http-builder'; answer: HttpAnswer; response: string })
  | (Base & { type: 'dns-quiz'; answer: string; acceptable?: string[] })
  | (Base & { type: 'multiple-choice'; options: string[]; answer: number });
