export interface QuizItem { q: string; options: string[]; answer: number; explain: string }
export interface Topic {
  id: string; category: string; title: string; term: string; short: string; image: string;
  keywords: string[]; simple: string; internals: string; example: string;
  code: { lang: string; source: string }; misconceptions: string[]; related: string[]; quiz: QuizItem[];
}
export interface GlossaryTerm { id: string; term: string; aliases: string[]; definition: string; details: string; topicId?: string }
export type Difficulty = 'easy' | 'medium' | 'hard';
export interface HttpAnswer { method: string; path: string; headers: Record<string, string>; body?: unknown }
interface Base {
  id: string; title: string; topicId: string; difficulty: Difficulty;
  description: string; question: string; hints: string[]; solution: string[]; solutionCode?: string;
}
export interface PyTest { name: string; inputs?: string[]; expr?: string; expected?: string; stdout?: string }
export type ShellCheck =
  | { type: 'exists'; path: string } | { type: 'dir'; path: string } | { type: 'absent'; path: string }
  | { type: 'content'; path: string; contains: string[]; notContains?: string[] } | { type: 'cwd'; path: string } | { type: 'ran'; cmd: string };
export type Exercise =
  | (Base & { type: 'http-builder'; answer: HttpAnswer; response: string })
  | (Base & { type: 'dns-quiz'; answer: string; acceptable?: string[] })
  | (Base & { type: 'multiple-choice'; options: string[]; answer: number })
  | (Base & { type: 'python'; starter: string; tests: PyTest[]; inputs?: string[] })
  | (Base & { type: 'terminal'; files: Record<string, string>; dirs?: string[]; cwd?: string; tasks: { label: string; check: ShellCheck }[] });
