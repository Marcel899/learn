import { describe, expect, it } from 'vitest';
import { HOME, Shell, checkTask, tokenize } from './shell';
import de from '../data/exercises.de.json';
import en from '../data/exercises.en.json';
import type { Exercise } from '../types';

describe('Shell', () => {
  it('tokenizes quotes and redirects', () => {
    expect(tokenize('echo "a b">>f.txt')).toEqual(['echo', 'a b', '>>', 'f.txt']);
  });
  it('navigates, writes, pipes', () => {
    const sh = new Shell({ files: { '~/a.txt': 'x\ny ERROR\nz ERROR\n' } });
    expect(sh.run('pwd')).toBe(HOME);
    sh.run('mkdir -p p/q && cd p/q');
    expect(sh.cwd).toBe(`${HOME}/p/q`);
    sh.run('cd ~ && grep ERROR a.txt | wc -l > n.txt');
    expect(sh.file(`${HOME}/n.txt`)?.content).toBe('2\n');
    expect(sh.run('cat nope')).toContain('No such file');
    expect(sh.run('foo')).toContain('command not found');
    expect(sh.complete('cat a.')).toBe('cat a.txt ');
  });
  it('refuses to delete home', () => {
    const sh = new Shell();
    expect(sh.run('rm -r ~')).toContain('refusing');
  });
});

describe('terminal exercises', () => {
  for (const [lang, list] of [['de', de], ['en', en]] as const) {
    for (const e of (list as Exercise[]).filter((x) => x.type === 'terminal')) {
      it(`${lang}/${e.id}: solution completes all tasks, fresh shell completes none`, () => {
        if (e.type !== 'terminal') return;
        const sh = new Shell({ files: e.files, dirs: e.dirs, cwd: e.cwd });
        expect(e.tasks.map((t) => checkTask(sh, t.check))).toEqual(e.tasks.map(() => false));
        for (const line of e.solutionCode!.split('\n')) sh.run(line);
        expect(e.tasks.map((t) => checkTask(sh, t.check))).toEqual(e.tasks.map(() => true));
      });
    }
  }
});
