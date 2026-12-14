// Optional local API simulation. Never makes outbound network calls.
import express from 'express';
import { readFileSync } from 'node:fs';

const exercises = JSON.parse(readFileSync(new URL('../src/data/exercises.en.json', import.meta.url)));
const zone = {
  'example.com': { A: '93.184.216.34', MX: '10 mail.example.com.' },
  'www.example.com': { CNAME: 'example.com.' },
};

const app = express();
app.use(express.json());

app.get('/api/health', (_req, res) => res.json({ ok: true }));

// POST /api/simulateHttp { exerciseId, method, path, headers: {name: value}, body }
app.post('/api/simulateHttp', (req, res) => {
  const ex = exercises.find((e) => e.id === req.body.exerciseId && e.type === 'http-builder');
  if (!ex) return res.status(404).json({ error: 'Unknown http-builder exercise' });
  const { method = '', path = '', headers = {} } = req.body;
  const given = Object.fromEntries(Object.entries(headers).map(([k, v]) => [k.toLowerCase(), String(v).trim()]));
  const headerResults = Object.fromEntries(Object.entries(ex.answer.headers).map(([k, v]) => [k, (given[k.toLowerCase()] ?? '').toLowerCase() === v.toLowerCase()]));
  const correct = method.toUpperCase() === ex.answer.method && path === ex.answer.path && Object.values(headerResults).every(Boolean);
  res.json({ correct, method: method.toUpperCase() === ex.answer.method, path: path === ex.answer.path, headers: headerResults, response: correct ? ex.response : null });
});

// GET /api/dns?name=example.com&type=A  (simulated zone only)
app.get('/api/dns', (req, res) => {
  const rec = zone[String(req.query.name ?? '').toLowerCase()]?.[String(req.query.type ?? 'A').toUpperCase()];
  rec ? res.json({ name: req.query.name, type: req.query.type ?? 'A', value: rec, ttl: 300 }) : res.status(404).json({ error: 'NXDOMAIN (simulated)' });
});

const port = process.env.PORT ?? 4000;
app.listen(port, '127.0.0.1', () => console.log(`Simulation API on http://localhost:${port}`));
