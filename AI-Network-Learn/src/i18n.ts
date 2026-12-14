import type { Lang } from './data';

const en = {
  learn: 'Learn', train: 'Train', glossary: 'Glossary', flashcards: 'Flashcards', sections: 'Main sections', language: 'Language',
  searchTopics: 'Search topics', noTopics: 'No topics match.', topics: 'Topics', topicList: 'Topic list',
  glossaryTerms: 'Glossary terms', relatedTopics: 'Related topics', practice: 'Practice', diagram: 'Diagram',
  clickHint: 'Tip: underlined words are clickable – tap them for a detailed explanation.',
  completed: (a: number, b: number) => `${a} of ${b} exercises completed`, topic: 'Topic', difficulty: 'Difficulty', all: 'All',
  easy: 'Easy', medium: 'Medium', hard: 'Hard', noExercises: 'No exercises match.', score: 'score', reset: 'Reset progress',
  resetConfirm: 'Reset all progress?', selectExercise: 'Select an exercise from the list to begin.',
  stDone: 'completed', stWrong: 'incorrect, retry', stNew: 'not attempted', exercises: 'Exercises', exerciseList: 'Exercise list',
  correct: 'Correct! Well done.', wrong: 'Not quite – check the hints and try again.', hint: 'Hint', nextHint: 'Next hint',
  hints: 'Hints', showSolution: 'Show solution', hideSolution: 'Hide solution', solution: 'Step-by-step solution', answer: 'Answer',
  submit: 'Submit', method: 'Method', path: 'Path', headers: 'Headers', headerName: (i: number) => `Header ${i} name`,
  headerValue: (i: number) => `Header ${i} value`, removeHeader: (i: number) => `Remove header ${i}`, addHeader: '+ Add header',
  missingHeaders: (n: number) => `${n} required header(s) missing.`, body: 'Body (JSON)', badJson: 'Body is not valid JSON.',
  noBody: 'This request should not have a body.', simResponse: 'Simulated response', builder: 'HTTP request builder',
  yourAnswer: 'Your answer', options: 'Answer options', searchTerms: 'Search terms', termCount: (n: number) => `${n} term(s)`,
  cardOf: (a: number, b: number) => `Card ${a} of ${b}. Tap the card to flip.`, showTerm: 'Show term', showDef: 'Show definition',
  prev: '← Prev', next: 'Next →', missed: 'Missed it', gotIt: 'Got it', reshuffle: 'Reshuffle (missed first)', review: 'Needs review',
  podcasts: 'Podcasts', podcast: 'Podcast', podcastIntro: 'Short audio lessons (~3 min each). Listen from start to finish to mark an episode as done.',
  listened: (a: number, b: number) => `${a} of ${b} episodes listened`, readMore: 'Read more',
  close: 'Close', inShort: 'In short', inDetail: 'In detail', openGlossary: 'Open in glossary', moreDetails: 'More details',
};
type Strings = typeof en;
const de: Strings = {
  learn: 'Lernen', train: 'Üben', glossary: 'Glossar', flashcards: 'Karteikarten', sections: 'Hauptbereiche', language: 'Sprache',
  searchTopics: 'Themen suchen', noTopics: 'Keine passenden Themen.', topics: 'Themen', topicList: 'Themenliste',
  glossaryTerms: 'Fachbegriffe', relatedTopics: 'Verwandte Themen', practice: 'Üben', diagram: 'Diagramm',
  clickHint: 'Tipp: Unterstrichene Wörter sind anklickbar – tippe darauf für eine ausführliche Erklärung.',
  completed: (a, b) => `${a} von ${b} Übungen erledigt`, topic: 'Thema', difficulty: 'Schwierigkeit', all: 'Alle',
  easy: 'Leicht', medium: 'Mittel', hard: 'Schwer', noExercises: 'Keine passenden Übungen.', score: 'Punkte', reset: 'Fortschritt zurücksetzen',
  resetConfirm: 'Gesamten Fortschritt zurücksetzen?', selectExercise: 'Wähle links eine Übung aus, um zu beginnen.',
  stDone: 'erledigt', stWrong: 'falsch, nochmal versuchen', stNew: 'noch nicht versucht', exercises: 'Übungen', exerciseList: 'Übungsliste',
  correct: 'Richtig! Gut gemacht.', wrong: 'Nicht ganz – schau dir die Hinweise an und versuch es nochmal.', hint: 'Hinweis', nextHint: 'Nächster Hinweis',
  hints: 'Hinweise', showSolution: 'Lösung zeigen', hideSolution: 'Lösung ausblenden', solution: 'Lösung Schritt für Schritt', answer: 'Antwort',
  submit: 'Absenden', method: 'Methode', path: 'Pfad', headers: 'Header', headerName: (i) => `Header ${i} Name`,
  headerValue: (i) => `Header ${i} Wert`, removeHeader: (i) => `Header ${i} entfernen`, addHeader: '+ Header hinzufügen',
  missingHeaders: (n) => `${n} benötigte(r) Header fehlt/fehlen.`, body: 'Body (JSON)', badJson: 'Body ist kein gültiges JSON.',
  noBody: 'Diese Anfrage sollte keinen Body haben.', simResponse: 'Simulierte Antwort', builder: 'HTTP-Anfrage-Baukasten',
  yourAnswer: 'Deine Antwort', options: 'Antwortmöglichkeiten', searchTerms: 'Begriffe suchen', termCount: (n) => `${n} Begriff(e)`,
  cardOf: (a, b) => `Karte ${a} von ${b}. Tippe auf die Karte zum Umdrehen.`, showTerm: 'Begriff zeigen', showDef: 'Definition zeigen',
  prev: '← Zurück', next: 'Weiter →', missed: 'Nicht gewusst', gotIt: 'Gewusst', reshuffle: 'Neu mischen (Unbekanntes zuerst)', review: 'Wiederholen',
  podcasts: 'Podcasts', podcast: 'Podcast', podcastIntro: 'Kurze Audio-Lektionen (je ca. 3 Min.). Hör eine Folge bis zum Ende, um sie als erledigt zu markieren.',
  listened: (a, b) => `${a} von ${b} Folgen gehört`, readMore: 'Mehr lesen',
  close: 'Schließen', inShort: 'Kurz gesagt', inDetail: 'Ausführlich', openGlossary: 'Im Glossar öffnen', moreDetails: 'Mehr Details',
};
export const strings: Record<Lang, Strings> = { en, de };
export type { Strings };
