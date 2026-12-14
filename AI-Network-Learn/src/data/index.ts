import topicsJson from './topics.json';
import exercisesJson from './exercises.json';
import glossaryJson from './glossary.json';
import type { Exercise, GlossaryTerm, Topic } from '../types';

export const topics = topicsJson as Topic[];
export const exercises = exercisesJson as Exercise[];
export const glossary = glossaryJson as GlossaryTerm[];
