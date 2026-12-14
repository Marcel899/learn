import { describe, expect, it } from 'vitest';
import { validateHttp, validateText } from './validate';

const exp = { method: 'POST', path: '/api/users', headers: { Host: 'api.example.com', 'Content-Type': 'application/json' }, body: { name: 'Ada' } };

describe('validateHttp', () => {
  it('accepts a correct request with case-insensitive header names', () => {
    const r = validateHttp({ method: 'post', path: '/api/users', headers: [{ name: 'host', value: 'api.example.com' }, { name: 'content-type', value: 'application/json' }], body: '{ "name": "Ada" }' }, exp);
    expect(r.correct).toBe(true);
  });
  it('flags wrong method, missing header and bad JSON', () => {
    const r = validateHttp({ method: 'GET', path: '/api/users', headers: [{ name: 'Host', value: 'api.example.com' }], body: '{bad' }, exp);
    expect(r.correct).toBe(false);
    expect(r.method).toBe(false);
    expect(r.headers['Content-Type']).toBe(false);
    expect(r.bodyError).toBeDefined();
  });
});

describe('validateText', () => {
  it('normalises case, whitespace and alternatives', () => {
    expect(validateText('  Mx ', 'MX')).toBe(true);
    expect(validateText('root server', 'root', ['root server'])).toBe(true);
    expect(validateText('tld', 'root')).toBe(false);
  });
});
