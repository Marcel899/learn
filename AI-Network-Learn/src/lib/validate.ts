import type { HttpAnswer } from '../types';

export interface HeaderRow { name: string; value: string }
export interface HttpSubmission { method: string; path: string; headers: HeaderRow[]; body: string }
export interface HttpResult {
  correct: boolean;
  method: boolean;
  path: boolean;
  headers: Record<string, boolean>; // expected header name -> matched
  body: boolean;
  bodyError?: string;
}

const norm = (s: string) => s.trim().toLowerCase();

/** Compare a user-built request with the expected one. Header names are case-insensitive. */
export function validateHttp(sub: HttpSubmission, exp: HttpAnswer): HttpResult {
  const method = sub.method.trim().toUpperCase() === exp.method.toUpperCase();
  const path = sub.path.trim() === exp.path;
  const given = new Map(sub.headers.filter((h) => h.name.trim()).map((h) => [norm(h.name), h.value.trim()]));
  const headers: Record<string, boolean> = {};
  for (const [k, v] of Object.entries(exp.headers)) {
    const got = given.get(norm(k));
    // media types compare case-insensitively, other values exactly
    headers[k] = got !== undefined && (k.toLowerCase().includes('type') || k === 'Accept' ? norm(got) === norm(v) : got === v);
  }
  let body = true;
  let bodyError: string | undefined;
  if (exp.body !== undefined) {
    try {
      body = JSON.stringify(sortKeys(JSON.parse(sub.body))) === JSON.stringify(sortKeys(exp.body));
    } catch {
      body = false;
      bodyError = 'Body is not valid JSON.';
    }
  } else if (sub.body.trim()) {
    body = false;
    bodyError = 'This request should not have a body.';
  }
  const correct = method && path && body && Object.values(headers).every(Boolean);
  return { correct, method, path, headers, body, bodyError };
}

function sortKeys(v: unknown): unknown {
  if (Array.isArray(v)) return v.map(sortKeys);
  if (v && typeof v === 'object')
    return Object.fromEntries(Object.entries(v as Record<string, unknown>).sort(([a], [b]) => a.localeCompare(b)).map(([k, x]) => [k, sortKeys(x)]));
  return v;
}

export function validateText(input: string, answer: string, acceptable: string[] = []): boolean {
  const n = norm(input).replace(/\.$/, '');
  return [answer, ...acceptable].some((a) => norm(a).replace(/\.$/, '') === n);
}
