# AI-Network-Learn

An offline educational app for networking and LLM fundamentals, with a **Learn** tab (illustrated wiki) and a **Train** tab (interactive exercises). Everything runs locally. The app makes no external network calls and every exercise is simulated.

## Setup

```bash
npm install          # in AI-Network-Learn/
npm start            # React dev server with hot reload → http://localhost:3000
```

The optional simulation API is not needed by the UI:

```bash
cd server && npm install && npm start   # http://localhost:4000 (dev server proxies /api)
```

Other scripts: `npm test` (validation unit tests), `npm run build` (production build to `dist/`), `npm run preview` (serves the build on :3000).

## Stack
- React 18 + TypeScript, built with **Vite**. Create React App is deprecated, so Vite is configured to give the same `npm start` on port 3000 with hot reload.
- React Router (`/learn/:topicId`, `/train/:exerciseId`, `/glossary`, `/flashcards`)
- Material UI for tabs, forms, buttons and alerts
- React Context (`ProgressContext`) plus a `useLocalStorage` hook for progress
- Express (`server/`) for the optional `/api/simulateHttp` and `/api/dns` stubs

## File structure
```
public/images/          SVG diagrams (client-server, tcp-udp, http, dns, llm)
src/
  data/                 topics.{en,de}.json, exercises.{en,de}.json, glossary.{en,de}.json (+ index.ts)
  i18n.ts               UI strings (English / German)
  components/           LearnPage, TrainPage, ExerciseView, GlossaryPage, Flashcards
  context/              ProgressContext (completion + scores)
  hooks/                useLocalStorage
  lib/validate.ts       HTTP / text answer validation (+ tests)
  App.tsx, main.tsx, types.ts
server/index.js         Optional Express simulation API
```

## Features and how to test them
1. **Learn**: choose a topic in the sidebar. The search box filters by title or keyword (try "attention" or "ttl"). Each page shows a diagram, content and code, plus glossary chips (hover for the definition), related topics and practice links.
2. **Train → "Fetch a list of users"**: set Path `/api/users` and add the headers `Host: api.example.com` and `Accept: application/json`, then click Submit. Fields turn green or red. A correct request shows a simulated response, and a wrong one shows hints.
3. **DNS quiz**: type `93.184.216.34` or `MX`. Answers are compared without regard to case or surrounding spaces.
4. **Multiple choice**: pick an option and click Submit. After any attempt you can open **Show solution** for a step-by-step explanation.
5. **Progress**: the sidebar shows "X of 10 exercises completed" and keeps it after a refresh (localStorage keys `completedExercises` and `exerciseScores`). A wrong answer marks an exercise incomplete (❌) so you can come back to it. Scoring is 100 on the first try and 25 less for each extra attempt.
6. **Glossary**: a searchable list of terms. **Flashcards**: flip a card, then mark it Got it or Missed it. Missed terms are saved (`flashcardMisses`) and come back earlier when you reshuffle.

## Language & clickable terms
- The **EN / DE** toggle in the top bar switches the UI and all content; the choice is saved (`language` in localStorage). First visit follows the browser language.
- In topic and glossary texts, write `[[termId|label]]` to make a word clickable. It opens a dialog with a short definition and a detailed explanation, which can contain further clickable terms. `termId` must exist in both `glossary.*.json` files.

## Deploying to GitHub Pages
Rebuild the committed `docs/` folder after changes:
```bash
BASE_PATH=/learn/docs/ npm run build && rm -rf ../docs && cp -r dist ../docs && touch ../docs/.nojekyll && cp ../docs/404.html ../404.html
```

## Design notes
- Content is seed data. Topic HTML is trusted and shipped with the app.
- Accessibility: semantic `header`, `nav`, `main`, `aside`, `article`, `dl`; every input is labelled; feedback is announced in `aria-live` regions; the progress bar is labelled.
- Responsive: the sidebar stacks above the content below the `md` breakpoint, and the tabs scroll on phones.
