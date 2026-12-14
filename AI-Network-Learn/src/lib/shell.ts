/** A small simulated Linux shell with an in-memory file system, for the Train tab. */

export type FsNode = { type: 'dir' } | { type: 'file'; content: string };

export interface ShellSetup { files?: Record<string, string>; dirs?: string[]; cwd?: string }

export const USER = 'lernende';
export const HOME = `/home/${USER}`;
export const CLEAR = '\u0000clear';

const HELP = `Available commands:
  pwd                 print current directory
  ls [-l] [path]      list files
  cd [path]           change directory (cd .. = up, cd ~ = home)
  mkdir [-p] dir      create a directory
  touch file          create an empty file
  cat file            show a file
  echo text           print text   (echo text > file writes into a file)
  cp src dst          copy a file
  mv src dst          move or rename
  rm [-r] path        delete
  grep [-i] [-n] [-c] pattern file   find lines that contain a pattern
  head/tail [-n N] file              first/last lines
  wc [-l] file        count lines, words, characters
  tree [path]         show the directory tree
  whoami, history, clear, help
Also: cmd > file, cmd >> file, cmd1 | cmd2, cmd1 && cmd2`;

export class Shell {
  fs = new Map<string, FsNode>();
  cwd: string;
  history: string[] = [];

  constructor(setup: ShellSetup = {}) {
    for (const d of ['/', '/home', HOME, '/etc', '/tmp', '/var', '/var/log', ...(setup.dirs ?? [])]) this.mkdirp(this.resolve(d, '/'));
    for (const [p, c] of Object.entries(setup.files ?? {})) {
      const abs = this.resolve(p, HOME);
      this.mkdirp(parent(abs));
      this.fs.set(abs, { type: 'file', content: c });
    }
    this.cwd = this.resolve(setup.cwd ?? '~', HOME);
  }

  /** Absolute, normalised path. */
  resolve(p: string, from = this.cwd): string {
    if (p === '~' || p.startsWith('~/')) p = HOME + p.slice(1);
    const parts = (p.startsWith('/') ? p : `${from}/${p}`).split('/');
    const out: string[] = [];
    for (const s of parts) {
      if (!s || s === '.') continue;
      if (s === '..') out.pop(); else out.push(s);
    }
    return '/' + out.join('/');
  }

  prompt(): string {
    const d = this.cwd === HOME ? '~' : this.cwd.startsWith(HOME + '/') ? '~' + this.cwd.slice(HOME.length) : this.cwd;
    return `${USER}@server:${d}$`;
  }

  isDir(p: string) { return this.fs.get(p)?.type === 'dir'; }
  file(p: string) { const n = this.fs.get(p); return n?.type === 'file' ? n : undefined; }
  children(dir: string) {
    const pre = dir === '/' ? '/' : dir + '/';
    return [...this.fs.keys()].filter((k) => k !== dir && k.startsWith(pre) && !k.slice(pre.length).includes('/')).map((k) => k.slice(pre.length)).sort();
  }
  private mkdirp(p: string) {
    let cur = '';
    for (const s of p.split('/').filter(Boolean)) { cur += '/' + s; if (!this.fs.has(cur)) this.fs.set(cur, { type: 'dir' }); }
    this.fs.set('/', { type: 'dir' });
  }

  /** Run one command line; returns the text to print. */
  run(line: string): string {
    const trimmed = line.trim();
    if (!trimmed) return '';
    this.history.push(trimmed);
    const outs: string[] = [];
    for (const part of splitTop(trimmed, '&&')) {
      const r = this.pipeline(part);
      if (r.out) outs.push(r.out);
      if (!r.ok) break;
    }
    return outs.join('\n');
  }

  private pipeline(line: string): { out: string; ok: boolean } {
    let stdin: string | undefined;
    const stages = splitTop(line, '|');
    let res = { out: '', ok: true };
    for (let i = 0; i < stages.length; i++) {
      let toks = tokenize(stages[i]);
      let redirect: { path: string; append: boolean } | undefined;
      const ri = toks.findIndex((t) => t === '>' || t === '>>');
      if (ri >= 0) {
        if (!toks[ri + 1]) return { out: 'bash: syntax error near unexpected token `newline\'', ok: false };
        redirect = { path: toks[ri + 1], append: toks[ri] === '>>' };
        toks = [...toks.slice(0, ri), ...toks.slice(ri + 2)];
      }
      res = this.exec(toks, stdin);
      if (redirect) {
        const abs = this.resolve(redirect.path);
        if (!this.isDir(parent(abs))) return { out: `bash: ${redirect.path}: No such file or directory`, ok: false };
        if (this.isDir(abs)) return { out: `bash: ${redirect.path}: Is a directory`, ok: false };
        const prev = redirect.append ? this.file(abs)?.content ?? '' : '';
        const add = res.out === '' ? '' : res.out + '\n';
        this.fs.set(abs, { type: 'file', content: prev + add });
        res = { out: '', ok: res.ok };
      }
      if (!res.ok) return res;
      stdin = res.out === '' ? '' : res.out + '\n';
    }
    return res;
  }

  private exec(toks: string[], stdin?: string): { out: string; ok: boolean } {
    const [cmd, ...rest] = toks;
    const flags = new Set(rest.filter((a) => /^-[a-zA-Z]+$/.test(a)).flatMap((a) => a.slice(1).split('')));
    const args = rest.filter((a) => !/^-[a-zA-Z]+$/.test(a));
    const ok = (out = '') => ({ out, ok: true });
    const err = (out: string) => ({ out, ok: false });
    const readInput = (name: string, file?: string): string | { out: string; ok: boolean } => {
      if (file === undefined) return stdin ?? '';
      const abs = this.resolve(file);
      if (this.isDir(abs)) return err(`${name}: ${file}: Is a directory`);
      const f = this.file(abs);
      return f ? f.content : err(`${name}: ${file}: No such file or directory`);
    };
    const lines = (s: string) => (s.endsWith('\n') ? s.slice(0, -1) : s).split('\n');
    const numArg = () => { const i = rest.indexOf('-n'); return i >= 0 && /^\d+$/.test(rest[i + 1] ?? '') ? Number(rest[i + 1]) : 10; };

    switch (cmd) {
      case 'help': return ok(HELP);
      case 'clear': return ok(CLEAR);
      case 'pwd': return ok(this.cwd);
      case 'whoami': return ok(USER);
      case 'history': return ok(this.history.map((h, i) => `${String(i + 1).padStart(4)}  ${h}`).join('\n'));
      case 'echo': return ok(args.join(' '));
      case 'cd': {
        const abs = this.resolve(args[0] ?? '~');
        if (!this.fs.has(abs)) return err(`bash: cd: ${args[0]}: No such file or directory`);
        if (!this.isDir(abs)) return err(`bash: cd: ${args[0]}: Not a directory`);
        this.cwd = abs; return ok();
      }
      case 'ls': {
        const target = args[0] ?? '.';
        const abs = this.resolve(target);
        if (!this.fs.has(abs)) return err(`ls: cannot access '${target}': No such file or directory`);
        if (!this.isDir(abs)) return ok(target);
        const names = this.children(abs).filter((n) => flags.has('a') || !n.startsWith('.'));
        if (flags.has('l')) {
          return ok(names.map((n) => {
            const node = this.fs.get(abs === '/' ? '/' + n : `${abs}/${n}`)!;
            const size = node.type === 'file' ? node.content.length : 4096;
            return `${node.type === 'dir' ? 'drwxr-xr-x' : '-rw-r--r--'} 1 ${USER} ${USER} ${String(size).padStart(5)} Dec 14 09:00 ${n}${node.type === 'dir' ? '/' : ''}`;
          }).join('\n'));
        }
        return ok(names.map((n) => (this.isDir(abs === '/' ? '/' + n : `${abs}/${n}`) ? n + '/' : n)).join('  '));
      }
      case 'tree': {
        const root = this.resolve(args[0] ?? '.');
        if (!this.isDir(root)) return err(`tree: ${args[0]}: No such directory`);
        const out = [args[0] ?? '.'];
        const walk = (dir: string, pre: string) => {
          const kids = this.children(dir).filter((n) => !n.startsWith('.'));
          kids.forEach((n, i) => {
            const last = i === kids.length - 1; const p = dir === '/' ? '/' + n : `${dir}/${n}`;
            out.push(`${pre}${last ? '└── ' : '├── '}${n}${this.isDir(p) ? '/' : ''}`);
            if (this.isDir(p)) walk(p, pre + (last ? '    ' : '│   '));
          });
        };
        walk(root, ''); return ok(out.join('\n'));
      }
      case 'mkdir': {
        if (!args.length) return err('mkdir: missing operand');
        for (const a of args) {
          const abs = this.resolve(a);
          if (this.fs.has(abs)) { if (flags.has('p')) continue; return err(`mkdir: cannot create directory '${a}': File exists`); }
          if (!this.isDir(parent(abs))) { if (flags.has('p')) { this.mkdirp(abs); continue; } return err(`mkdir: cannot create directory '${a}': No such file or directory`); }
          this.fs.set(abs, { type: 'dir' });
        }
        return ok();
      }
      case 'touch': {
        if (!args.length) return err('touch: missing file operand');
        for (const a of args) {
          const abs = this.resolve(a);
          if (!this.isDir(parent(abs))) return err(`touch: cannot touch '${a}': No such file or directory`);
          if (!this.fs.has(abs)) this.fs.set(abs, { type: 'file', content: '' });
        }
        return ok();
      }
      case 'cat': {
        if (!args.length) return ok((stdin ?? '').replace(/\n$/, ''));
        const parts: string[] = [];
        for (const a of args) { const c = readInput('cat', a); if (typeof c !== 'string') return c; parts.push(c); }
        return ok(parts.join('').replace(/\n$/, ''));
      }
      case 'head': case 'tail': {
        const file = args.find((a) => !/^\d+$/.test(a) || !rest.includes('-n'));
        const c = readInput(cmd, file); if (typeof c !== 'string') return c;
        const ls = lines(c); const n = numArg();
        return ok((cmd === 'head' ? ls.slice(0, n) : ls.slice(-n)).join('\n'));
      }
      case 'wc': {
        const c = readInput('wc', args[0]); if (typeof c !== 'string') return c;
        const l = c === '' ? 0 : c.split('\n').length - (c.endsWith('\n') ? 1 : 0);
        if (flags.has('l')) return ok(`${l}${args[0] ? ' ' + args[0] : ''}`);
        return ok(`${l} ${c.split(/\s+/).filter(Boolean).length} ${c.length}${args[0] ? ' ' + args[0] : ''}`);
      }
      case 'grep': {
        const [pat, file] = args;
        if (pat === undefined) return err('Usage: grep [-i] [-n] [-c] PATTERN [FILE]');
        const c = readInput('grep', file); if (typeof c !== 'string') return c;
        const ci = flags.has('i');
        const hits = lines(c).map((l, i) => ({ l, i })).filter(({ l }) => (ci ? l.toLowerCase().includes(pat.toLowerCase()) : l.includes(pat)));
        if (flags.has('c')) return ok(String(hits.length));
        return { out: hits.map(({ l, i }) => (flags.has('n') ? `${i + 1}:${l}` : l)).join('\n'), ok: hits.length > 0 };
      }
      case 'rm': case 'rmdir': {
        if (!args.length) return err(`${cmd}: missing operand`);
        for (const a of args) {
          const abs = this.resolve(a);
          if (!this.fs.has(abs)) { if (flags.has('f')) continue; return err(`${cmd}: cannot remove '${a}': No such file or directory`); }
          if (this.isDir(abs)) {
            if (cmd === 'rmdir' && this.children(abs).length) return err(`rmdir: failed to remove '${a}': Directory not empty`);
            if (cmd === 'rm' && !flags.has('r')) return err(`rm: cannot remove '${a}': Is a directory`);
            if (abs === HOME || abs === '/' || this.cwd === abs || this.cwd.startsWith(abs + '/')) return err(`rm: refusing to remove '${a}'`);
            for (const k of [...this.fs.keys()]) if (k === abs || k.startsWith(abs + '/')) this.fs.delete(k);
          } else if (cmd === 'rmdir') return err(`rmdir: failed to remove '${a}': Not a directory`);
          else this.fs.delete(abs);
        }
        return ok();
      }
      case 'cp': case 'mv': {
        if (args.length < 2) return err(`${cmd}: missing destination file operand`);
        const [srcArg, dstArg] = args;
        const src = this.resolve(srcArg);
        if (!this.fs.has(src)) return err(`${cmd}: cannot stat '${srcArg}': No such file or directory`);
        let dst = this.resolve(dstArg);
        if (this.isDir(dst)) dst = `${dst === '/' ? '' : dst}/${src.split('/').pop()}`;
        if (!this.isDir(parent(dst))) return err(`${cmd}: cannot create '${dstArg}': No such file or directory`);
        if (this.isDir(src)) {
          if (cmd === 'cp' && !flags.has('r')) return err(`cp: -r not specified; omitting directory '${srcArg}'`);
          if (dst === src || dst.startsWith(src + '/')) return err(`${cmd}: cannot move '${srcArg}' into itself`);
          for (const [k, v] of [...this.fs.entries()]) if (k === src || k.startsWith(src + '/')) {
            this.fs.set(dst + k.slice(src.length), { ...v });
            if (cmd === 'mv') this.fs.delete(k);
          }
        } else {
          this.fs.set(dst, { ...(this.fs.get(src) as FsNode) });
          if (cmd === 'mv' && dst !== src) this.fs.delete(src);
        }
        return ok();
      }
      case 'sudo': return err(`${USER} is not in the sudoers file. This incident will be reported.`);
      case 'python': case 'python3': return ok('Python 3.12 – use the Python exercises in this tab to run code.');
      default: return err(`bash: ${cmd}: command not found  (type "help" for a list)`);
    }
  }

  /** Tab completion for the last word of a line. */
  complete(line: string): string {
    const m = line.match(/^(.*?)(\S*)$/)!;
    const word = m[2];
    const slash = word.lastIndexOf('/');
    const dirPart = slash >= 0 ? word.slice(0, slash + 1) : '';
    const base = word.slice(slash + 1);
    const dir = this.resolve(dirPart || '.');
    if (!this.isDir(dir)) return line;
    const hits = this.children(dir).filter((n) => n.startsWith(base));
    if (hits.length !== 1) {
      let pre = base;
      if (hits.length > 1) { pre = hits[0]; for (const h of hits) while (!h.startsWith(pre)) pre = pre.slice(0, -1); }
      return m[1] + dirPart + pre;
    }
    const full = (dir === '/' ? '' : dir) + '/' + hits[0];
    return m[1] + dirPart + hits[0] + (this.isDir(full) ? '/' : ' ');
  }
}

export function parent(p: string) { const i = p.lastIndexOf('/'); return i <= 0 ? '/' : p.slice(0, i); }

/** Split at a separator that is not inside quotes. */
function splitTop(s: string, sep: string): string[] {
  const out: string[] = []; let cur = ''; let q: string | null = null;
  for (let i = 0; i < s.length; i++) {
    const ch = s[i];
    if (q) { if (ch === q) q = null; cur += ch; continue; }
    if (ch === '"' || ch === "'") { q = ch; cur += ch; continue; }
    if (s.startsWith(sep, i) && !(sep === '|' && s[i + 1] === '|')) { out.push(cur); cur = ''; i += sep.length - 1; continue; }
    cur += ch;
  }
  out.push(cur);
  return out.map((x) => x.trim()).filter(Boolean);
}

/** Split a command into words; quotes group words, > and >> become their own tokens. */
export function tokenize(s: string): string[] {
  const out: string[] = []; let cur = ''; let q: string | null = null; let has = false;
  const push = () => { if (has) out.push(cur); cur = ''; has = false; };
  for (let i = 0; i < s.length; i++) {
    const ch = s[i];
    if (q) { if (ch === q) q = null; else cur += ch; continue; }
    if (ch === '"' || ch === "'") { q = ch; has = true; continue; }
    if (/\s/.test(ch)) { push(); continue; }
    if (ch === '>') { push(); if (s[i + 1] === '>') { out.push('>>'); i++; } else out.push('>'); continue; }
    cur += ch; has = true;
  }
  push();
  return out;
}

export type ShellCheck =
  | { type: 'exists'; path: string }
  | { type: 'dir'; path: string }
  | { type: 'absent'; path: string }
  | { type: 'content'; path: string; contains: string[]; notContains?: string[] }
  | { type: 'cwd'; path: string }
  | { type: 'ran'; cmd: string };

export function checkTask(sh: Shell, c: ShellCheck): boolean {
  switch (c.type) {
    case 'exists': return sh.fs.has(sh.resolve(c.path, HOME));
    case 'dir': return sh.isDir(sh.resolve(c.path, HOME));
    case 'absent': return !sh.fs.has(sh.resolve(c.path, HOME));
    case 'cwd': return sh.cwd === sh.resolve(c.path, HOME);
    case 'ran': return sh.history.some((h) => splitTop(h, '&&').flatMap((p) => splitTop(p, '|')).some((p) => tokenize(p)[0] === c.cmd));
    case 'content': {
      const f = sh.file(sh.resolve(c.path, HOME));
      return !!f && c.contains.every((x) => f.content.includes(x)) && !(c.notContains ?? []).some((x) => f.content.includes(x));
    }
  }
}
