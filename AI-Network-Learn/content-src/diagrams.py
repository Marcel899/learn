"""Hand-built SVG diagrams with a small icon library. Each article gets its own layout."""
from html import escape as E

BLUE, ORANGE, PURPLE, GREEN, RED, TEAL, GREY = '#1565c0', '#ef6c00', '#6a1b9a', '#2e7d32', '#c62828', '#00838f', '#546e7a'
LIGHT = {BLUE: '#e3f2fd', ORANGE: '#fff3e0', PURPLE: '#f3e5f5', GREEN: '#e8f5e9', RED: '#ffebee', TEAL: '#e0f7fa', GREY: '#eceff1'}
FONT = 'font-family="system-ui, -apple-system, Segoe UI, Roboto, sans-serif"'

# ---------- icons: drawn in a 32×32 box, stroke = colour ----------
def _ic(body, x, y, c, s=1.0):
    return f'<g transform="translate({x},{y}) scale({s})" fill="none" stroke="{c}" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">{body}</g>'
ICONS = {
 'user': '<circle cx="16" cy="10" r="6"/><path d="M4 30c0-7 5-11 12-11s12 4 12 11"/>',
 'laptop': '<rect x="5" y="6" width="22" height="15" rx="2"/><path d="M2 26h28l-2-4H4z"/>',
 'server': '<rect x="5" y="3" width="22" height="8" rx="2"/><rect x="5" y="12" width="22" height="8" rx="2"/><rect x="5" y="21" width="22" height="8" rx="2"/><circle cx="10" cy="7" r="1"/><circle cx="10" cy="16" r="1"/><circle cx="10" cy="25" r="1"/>',
 'globe': '<circle cx="16" cy="16" r="13"/><ellipse cx="16" cy="16" rx="6" ry="13"/><path d="M3 16h26M5 9h22M5 23h22"/>',
 'cloud': '<path d="M9 25h15a6 6 0 0 0 0-12 8 8 0 0 0-15-2A7 7 0 0 0 9 25z"/>',
 'db': '<ellipse cx="16" cy="7" rx="11" ry="4"/><path d="M5 7v18c0 2 5 4 11 4s11-2 11-4V7"/><path d="M5 16c0 2 5 4 11 4s11-2 11-4"/>',
 'lock': '<rect x="6" y="14" width="20" height="15" rx="3"/><path d="M10 14V9a6 6 0 0 1 12 0v5"/><circle cx="16" cy="21" r="2"/>',
 'unlock': '<rect x="6" y="14" width="20" height="15" rx="3"/><path d="M10 14V9a6 6 0 0 1 11-3"/>',
 'key': '<circle cx="9" cy="16" r="6"/><path d="M15 16h15M25 16v5M29 16v4"/>',
 'shield': '<path d="M16 3l11 4v8c0 7-5 12-11 14C10 27 5 22 5 15V7z"/><path d="M11 16l4 4 7-8"/>',
 'chip': '<rect x="8" y="8" width="16" height="16" rx="2"/><path d="M12 4v4M16 4v4M20 4v4M12 24v4M16 24v4M20 24v4M4 12h4M4 16h4M4 20h4M24 12h4M24 16h4M24 20h4"/><path d="M13 19l3-6 3 6M14 17h4"/>',
 'doc': '<path d="M8 3h11l6 6v20H8z"/><path d="M19 3v6h6M12 15h9M12 20h9M12 25h6"/>',
 'code': '<path d="M11 9l-7 7 7 7M21 9l7 7-7 7M18 6l-4 20"/>',
 'gear': '<circle cx="16" cy="16" r="5"/><path d="M16 3v4M16 25v4M3 16h4M25 16h4M7 7l3 3M22 22l3 3M7 25l3-3M22 10l3-3"/>',
 'container': '<rect x="3" y="9" width="26" height="16" rx="1"/><path d="M8 9v16M13 9v16M18 9v16M23 9v16"/>',
 'terminal': '<rect x="3" y="5" width="26" height="22" rx="3"/><path d="M8 12l4 4-4 4M15 21h8"/>',
 'search': '<circle cx="13" cy="13" r="8"/><path d="M19 19l9 9"/>',
 'phone': '<rect x="9" y="3" width="14" height="26" rx="3"/><path d="M14 25h4"/>',
 'wall': '<rect x="3" y="4" width="26" height="24"/><path d="M3 10h26M3 16h26M3 22h26M12 4v6M21 10v6M12 16v6M21 22v6"/>',
 'mail': '<rect x="3" y="7" width="26" height="18" rx="2"/><path d="M3 9l13 9 13-9"/>',
 'table': '<rect x="4" y="5" width="24" height="22" rx="2"/><path d="M4 12h24M4 19h24M13 5v22"/>',
 'tool': '<path d="M20 4a6 6 0 0 0-6 8L4 22l6 6 10-10a6 6 0 0 0 8-6l-4 4-4-4 4-4z"/>',
 'brain': '<path d="M12 5a5 5 0 0 0-5 5 5 5 0 0 0-2 9 5 5 0 0 0 6 7h1V5zM20 5a5 5 0 0 1 5 5 5 5 0 0 1 2 9 5 5 0 0 1-6 7h-1V5z"/>',
 'calendar': '<rect x="4" y="6" width="24" height="22" rx="2"/><path d="M4 12h24M10 3v6M22 3v6"/>',
 'github': '<circle cx="16" cy="16" r="13"/><path d="M12 26v-4c-4 1-5-2-5-2M20 26v-4c0-2-1-3-1-3 3 0 6-2 6-6 0-2-1-3-1-3V8l-3 1a10 10 0 0 0-6 0L9 8v2s-1 1-1 3c0 4 3 6 6 6 0 0-1 1-1 3"/>',
 'bolt': '<path d="M18 3L6 18h9l-2 11 13-16h-9z"/>',
 'check': '<path d="M6 16l7 7 13-14"/>',
 'cross': '<path d="M8 8l16 16M24 8L8 24"/>',
 'py': '<path d="M16 3c-6 0-6 3-6 3v4h7v1H7s-4 0-4 6 4 6 4 6h3v-4s0-3 3-3h7s3 0 3-3V6s0-3-7-3z"/><path d="M16 29c6 0 6-3 6-3v-4h-7v-1h10s4 0 4-6-4-6-4-6h-3v4s0 3-3 3h-7s-3 0-3 3v6s0 3 7 3z"/><circle cx="13" cy="6.5" r=".8"/><circle cx="19" cy="25.5" r=".8"/>',
 'braces': '<path d="M11 4c-4 0-4 2-4 5v3c0 2-1 4-4 4 3 0 4 2 4 4v3c0 3 0 5 4 5M21 4c4 0 4 2 4 5v3c0 2 1 4 4 4-3 0-4 2-4 4v3c0 3 0 5-4 5"/>',
}
def icon(name, x, y, c, size=32):
    return _ic(ICONS[name], x, y, c, size / 32)

# ---------- primitives ----------
def svg(w, h, label, body):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" role="img" aria-label="{E(label)}" {FONT}>'
            '<defs><marker id="ar" markerWidth="10" markerHeight="10" refX="8" refY="5" orient="auto"><path d="M0,0 L10,5 L0,10z" fill="#455a64"/></marker>'
            '<marker id="arr" markerWidth="10" markerHeight="10" refX="8" refY="5" orient="auto"><path d="M0,0 L10,5 L0,10z" fill="#c62828"/></marker>'
            '<marker id="arg" markerWidth="10" markerHeight="10" refX="8" refY="5" orient="auto"><path d="M0,0 L10,5 L0,10z" fill="#2e7d32"/></marker>'
            '<filter id="sh" x="-10%" y="-10%" width="120%" height="130%"><feDropShadow dx="0" dy="1.5" stdDeviation="1.5" flood-opacity="0.18"/></filter></defs>'
            + ''.join(body) + '</svg>')
def text(x, y, s, size=13, c='#263238', anchor='middle', weight='normal', mono=False, italic=False):
    fam = ' font-family="ui-monospace, Menlo, monospace"' if mono else ''
    st = ' font-style="italic"' if italic else ''
    dark_bg = c.lower() in ('#80cbc4', '#a5d6a7', '#eceff1', '#ffcc80', '#fff', '#ffffff', 'white')
    halo = '' if dark_bg else ' stroke="#ffffff" stroke-width="3" stroke-opacity=".9" stroke-linejoin="round" paint-order="stroke"'
    return f'<text x="{x:.0f}" y="{y:.0f}" font-size="{size}" fill="{c}" text-anchor="{anchor}" font-weight="{weight}"{fam}{st}{halo}>{E(s)}</text>'
def box(x, y, w, h, c, rx=10, fill=None, dash=False, shadow=True):
    d = ' stroke-dasharray="6 4"' if dash else ''
    f = ' filter="url(#sh)"' if shadow else ''
    return f'<rect x="{x:.0f}" y="{y:.0f}" width="{w:.0f}" height="{h:.0f}" rx="{rx}" fill="{fill or LIGHT.get(c, "#fff")}" stroke="{c}" stroke-width="2"{d}{f}/>'
def arrow(x1, y1, x2, y2, c='#455a64', label=None, dash=False, ly=-7, marker='ar', lsize=11.5):
    d = ' stroke-dasharray="5 4"' if dash else ''
    s = f'<line x1="{x1:.0f}" y1="{y1:.0f}" x2="{x2:.0f}" y2="{y2:.0f}" stroke="{c}" stroke-width="2"{d} marker-end="url(#{marker})"/>'
    if label: s += text((x1 + x2) / 2, (y1 + y2) / 2 + ly, label, lsize, c)
    return s
def card(x, y, w, h, c, ic, title, sub=None):
    b = [box(x, y, w, h, c), icon(ic, x + w / 2 - 16, y + 12, c)]
    b.append(text(x + w / 2, y + 62, title, 13, '#263238', weight='600'))
    if sub: b.append(text(x + w / 2, y + 78, sub, 11, GREY))
    return ''.join(b)

# ---------- layouts ----------
def flow(nodes, edges=None, label='', w=720):
    """nodes: (icon, title, sub, colour); edges: labels between nodes"""
    n = len(nodes); gap = 44; cw = (w - 20 - (n - 1) * gap) / n; ch = 92; y = 30
    b = []
    for i, (ic, t, sub, c) in enumerate(nodes):
        x = 10 + i * (cw + gap)
        b.append(card(x, y, cw, ch, c, ic, t, sub))
        if i < n - 1:
            b.append(arrow(x + cw + 3, y + ch / 2, x + cw + gap - 4, y + ch / 2, label=(edges or [None] * n)[i], ly=-9, lsize=10.5))
    return svg(w, ch + 50, label, b)

def sequence(actors, msgs, label='', w=720):
    """actors: (icon, name, colour); msgs: (from, to, text, style) style: '', 'dash', 'secure', 'bad', 'note'"""
    n = len(actors); xs = [60 + i * (w - 120) / (n - 1) for i in range(n)]
    top = 70; step = 40; h = top + 20 + len(msgs) * step + 10
    b = []
    for (ic, name, c), x in zip(actors, xs):
        b.append(icon(ic, x - 16, 6, c)); b.append(text(x, 56, name, 13, c, weight='700'))
        b.append(f'<line x1="{x:.0f}" y1="{top:.0f}" x2="{x:.0f}" y2="{h - 8:.0f}" stroke="#b0bec5" stroke-width="2" stroke-dasharray="4 4"/>')
    for i, (a, z, t, st) in enumerate(msgs):
        y = top + 28 + i * step
        if st == 'note':
            x = min(max(xs[a], 100), w - 100); b.append(box(x - 95, y - 15, 190, 26, ORANGE, rx=6, shadow=False)); b.append(text(x, y + 3, t, 11.5, ORANGE)); continue
        x1, x2 = xs[a], xs[z]; dirn = 1 if x2 > x1 else -1
        c = {'secure': GREEN, 'bad': RED}.get(st, '#455a64'); mk = {'secure': 'arg', 'bad': 'arr'}.get(st, 'ar')
        b.append(arrow(x1 + 6 * dirn, y, x2 - 8 * dirn, y, c, dash=(st == 'dash'), marker=mk))
        b.append(text((x1 + x2) / 2, y - 9, ('🔒 ' if st == 'secure' else '') + t, 12, c, mono=True))
    return svg(w, h, label, b)

def hub(center, spokes, label='', w=720, h=330, clabel=None):
    """center: (icon, title, sub, colour); spokes: list of (icon, title, sub, colour, edge label)"""
    import math
    cx, cy = w / 2, h / 2; b = []
    n = len(spokes); R = 130; rx = 260
    pos = []
    for i in range(n):
        a = -math.pi / 2 + i * 2 * math.pi / n
        pos.append((cx + rx * math.cos(a), cy + R * math.sin(a)))
    for (ic, t, sub, c, el), (x, y) in zip(spokes, pos):
        b.append(f'<line x1="{cx:.0f}" y1="{cy:.0f}" x2="{x:.0f}" y2="{y:.0f}" stroke="{c}" stroke-width="2.5" stroke-dasharray="6 4"/>')
        if el: b.append(text((cx + x) / 2, (cy + y) / 2 - 6, el, 10.5, c, weight='600'))
    b.append(card(cx - 75, cy - 48, 150, 96, center[3], center[0], center[1], center[2]))
    for (ic, t, sub, c, el), (x, y) in zip(spokes, pos):
        b.append(box(x - 62, y - 34, 124, 68, c)); b.append(icon(ic, x - 52, y - 12, c, 26))
        b.append(text(x + 14, y - 2, t, 12.5, '#263238', weight='600')); b.append(text(x + 14, y + 14, sub or '', 10.5, GREY))
    return svg(w, h, label, b)

# ---------- article-specific diagrams ----------
def d_llms():
    b = [box(10, 70, 170, 80, BLUE), text(95, 98, 'Prompt', 12, BLUE, weight='700'), text(95, 120, '"The capital of', 12, mono=True), text(95, 136, 'France is"', 12, mono=True)]
    b += [arrow(184, 110, 236, 110)]
    b += [box(240, 40, 170, 140, PURPLE), icon('chip', 309, 54, PURPLE), text(325, 112, 'Transformer', 13, weight='700'),
          text(325, 130, 'tokens → embeddings', 10.5, GREY), text(325, 145, '→ self-attention ×N', 10.5, GREY), text(325, 160, '→ probabilities', 10.5, GREY)]
    b += [arrow(414, 110, 462, 110)]
    bars = [('Paris', .82, GREEN), ('Lyon', .07, GREY), ('a', .04, GREY), ('the', .03, GREY)]
    b.append(text(590, 30, 'next-token probabilities', 11.5, GREY))
    for i, (t, p, c) in enumerate(bars):
        y = 46 + i * 34
        b += [text(512, y + 17, t, 12.5, anchor='end', mono=True), f'<rect x="520" y="{y}" width="{p * 190:.0f}" height="24" rx="4" fill="{c}" opacity="{1 if c == GREEN else .45}"/>',
              text(526 + p * 190, y + 17, f'{p:.2f}', 11.5, anchor='start')]
    b.append(f'<path d="M600 192 C 600 222, 95 222, 95 156" fill="none" stroke="{GREEN}" stroke-width="2" stroke-dasharray="5 4" marker-end="url(#arg)"/>')
    b.append(text(350, 240, 'append "Paris" and repeat (autoregressive)', 11.5, GREEN))
    return svg(720, 252, 'LLM: prompt → transformer → probabilities for the next token → append and repeat', b)

def d_tokens():
    b = [text(360, 26, '"unbelievably fast"', 18, BLUE, weight='700', mono=True), arrow(360, 36, 360, 62)]
    toks = [('un', 403, BLUE), ('believ', 7891, ORANGE), ('ably', 1265, PURPLE), (' fast', 3049, GREEN)]
    x = 112
    for t, i, c in toks:
        wdt = 24 + len(t) * 12
        b += [box(x, 68, wdt, 40, c, rx=8), text(x + wdt / 2, 94, t, 15, c, weight='700', mono=True),
              arrow(x + wdt / 2, 112, x + wdt / 2, 138, c), text(x + wdt / 2, 158, f'ID {i}', 13, c, mono=True),
              arrow(x + wdt / 2, 168, x + wdt / 2, 192, c), f'<rect x="{x + wdt / 2 - 30:.0f}" y="196" width="72" height="18" rx="4" fill="#fff" stroke="{c}"/>',
              text(x + wdt / 2, 209, "[.1,-.4,…]", 10, c, mono=True)]
        x += wdt + 70
    b += [text(30, 94, 'tokens', 11.5, GREY, anchor='start'), text(30, 158, 'IDs', 11.5, GREY, anchor='start'), text(30, 208, 'vectors', 11.5, GREY, anchor='start')]
    return svg(720, 226, 'Text split into tokens, each mapped to an ID and an embedding vector', b)

def d_parameters():
    b = []; ins = [('x₁', 'w₁ = 0.8'), ('x₂', 'w₂ = −0.3'), ('x₃', 'w₃ = 1.2')]
    for i, (x, w_) in enumerate(ins):
        y = 50 + i * 70
        b += [f'<circle cx="60" cy="{y}" r="22" fill="{LIGHT[BLUE]}" stroke="{BLUE}" stroke-width="2"/>', text(60, y + 5, x, 15, BLUE, weight='700'),
              f'<line x1="84" y1="{y}" x2="298" y2="120" stroke="{ORANGE}" stroke-width="{1.5 + i}"/>', text(185, (y + 120) / 2 - 6 + (i - 1) * 4, w_, 12, ORANGE, weight='700', mono=True)]
    b += [f'<circle cx="340" cy="120" r="42" fill="{LIGHT[PURPLE]}" stroke="{PURPLE}" stroke-width="2.5" filter="url(#sh)"/>', text(340, 116, 'Σ wᵢxᵢ', 15, PURPLE, weight='700'),
          text(340, 136, '+ b', 14, PURPLE, weight='700'), text(340, 190, 'bias b = 0.1', 12, PURPLE, mono=True)]
    b += [arrow(384, 120, 444, 120), box(448, 70, 120, 100, GREEN), text(508, 90, 'ReLU', 12, GREEN, weight='700'),
          f'<path d="M462 150 L508 150 L552 100" fill="none" stroke="{GREEN}" stroke-width="3"/>', f'<line x1="462" y1="150" x2="556" y2="150" stroke="#90a4ae"/>']
    b += [arrow(572, 120, 622, 120), f'<circle cx="650" cy="120" r="24" fill="{LIGHT[TEAL]}" stroke="{TEAL}" stroke-width="2"/>', text(650, 125, 'out', 13, TEAL, weight='700')]
    b.append(text(360, 248, 'orange weights + purple bias = the learned parameters', 12, GREY, italic=True))
    return svg(720, 260, 'A neuron: inputs times weights plus bias, through ReLU, gives the output', b)

def d_prompting():
    parts = [('SYSTEM', 'You are a networking tutor. Max 3 sentences.', PURPLE), ('EXAMPLES', 'Q: What is a port? → A: Like an apartment number…', ORANGE),
             ('CONTEXT', 'Retrieved docs / facts the model should use', TEAL), ('USER', 'What is DNS?', BLUE)]
    b = [box(10, 10, 420, 250, GREY, fill='#fafafa'), text(220, 32, 'one prompt = one token sequence', 12, GREY, italic=True)]
    for i, (t, s, c) in enumerate(parts):
        y = 46 + i * 52
        b += [box(26, y, 388, 42, c, rx=6, shadow=False), text(38, y + 17, t, 11, c, anchor='start', weight='700'), text(38, y + 33, s, 11.5, anchor='start')]
    b += [arrow(434, 135, 486, 135), card(490, 89, 100, 92, PURPLE, 'chip', 'LLM'), arrow(594, 135, 626, 135)]
    b += [box(630, 95, 82, 80, GREEN), icon('doc', 655, 105, GREEN), text(671, 160, 'answer', 12, GREEN, weight='700')]
    return svg(720, 270, 'Prompt made of system instructions, examples, context and user question, sent to the LLM', b)

def d_function_calling():
    return sequence([('user', 'User', BLUE), ('chip', 'LLM', PURPLE), ('code', 'Your app', ORANGE), ('globe', 'Weather API', GREEN)], [
        (0, 1, '"Weather in Berlin?"', ''), (1, 2, 'tool_use get_weather {city}', ''), (2, 2, 'validate arguments', 'note'),
        (2, 3, 'GET /weather?city=Berlin', ''), (3, 2, '{"temp_c": 4.5}', 'dash'), (2, 1, 'tool_result', 'dash'), (1, 0, '"4.5 °C and cloudy"', 'dash')],
        'Function calling sequence: user, LLM, your app and an external API')

def d_apis():
    return hub(('phone', 'Travel app', 'your code', BLUE), [
        ('cloud', 'Weather API', 'GET /weather', TEAL, 'JSON'), ('globe', 'Maps API', 'GET /route', GREEN, 'JSON'),
        ('chip', 'LLM API', 'POST /messages', PURPLE, 'JSON'), ('key', 'Payments', 'POST /charge', ORANGE, 'API key')],
        'One app combining several APIs')

def d_mcp():
    return hub(('chip', 'AI app', 'MCP host + client', PURPLE), [
        ('doc', 'Files', 'MCP server', BLUE, 'tools/call'), ('github', 'GitHub', 'MCP server', '#24292e' if False else GREY, 'JSON-RPC'),
        ('db', 'Database', 'MCP server', GREEN, 'resources'), ('calendar', 'Calendar', 'MCP server', ORANGE, 'OAuth')],
        'MCP: one AI app connected to many MCP servers through one protocol')

def d_rag():
    b = [text(14, 22, '① INDEXING (once)', 12, GREY, anchor='start', weight='700')]
    row1 = [('doc', 'Documents', BLUE), ('table', 'Chunks', ORANGE), ('brain', 'Embed', PURPLE), ('db', 'Vector DB', GREEN)]
    for i, (ic, t, c) in enumerate(row1):
        x = 20 + i * 150
        b += [box(x, 32, 110, 70, c), icon(ic, x + 39, 40, c, 30), text(x + 55, 92, t, 12.5, weight='600')]
        if i < 3: b.append(arrow(x + 114, 67, x + 146, 67))
    b.append(text(14, 140, '② QUESTION TIME', 12, GREY, anchor='start', weight='700'))
    row2 = [('user', 'Question', BLUE, 20), ('search', 'Search top-k', GREEN, 470), ('chip', 'LLM + docs', PURPLE, 600)]
    b += [box(20, 152, 110, 70, BLUE), icon('user', 59, 160, BLUE, 30), text(75, 212, 'Question', 12.5, weight='600')]
    b += [arrow(134, 187, 466, 187, label='embed question', ly=-8)]
    b += [box(470, 152, 110, 70, GREEN), icon('search', 509, 160, GREEN, 30), text(525, 212, 'Top-k search', 12.5, weight='600')]
    b += [f'<line x1="525" y1="106" x2="525" y2="148" stroke="{GREEN}" stroke-width="2" stroke-dasharray="5 4"/>']
    b += [arrow(584, 187, 604, 187), box(608, 152, 104, 70, PURPLE), icon('chip', 644, 160, PURPLE, 30), text(660, 212, 'LLM + docs', 12.5, weight='600')]
    b += [text(612, 244, '→ answer + sources', 11.5, GREEN, weight='600')]
    return svg(720, 254, 'RAG: index documents into a vector database, then retrieve the best chunks for each question', b)

def _scatter_axes(b, x0, y0, w, h):
    b.append(f'<rect x="{x0}" y="{y0}" width="{w}" height="{h}" rx="8" fill="#fafafa" stroke="#cfd8dc"/>')
    for i in range(1, 6):
        b.append(f'<line x1="{x0 + i * w / 6:.0f}" y1="{y0}" x2="{x0 + i * w / 6:.0f}" y2="{y0 + h}" stroke="#eceff1"/>')
        b.append(f'<line x1="{x0}" y1="{y0 + i * h / 6:.0f}" x2="{x0 + w}" y2="{y0 + i * h / 6:.0f}" stroke="#eceff1"/>')

def d_embeddings():
    b = []; _scatter_axes(b, 200, 10, 510, 250)
    groups = [(BLUE, 'animals', [('cat', 270, 60), ('dog', 300, 85), ('puppy', 320, 60), ('kitten', 255, 95)]),
              (ORANGE, 'fruit', [('apple', 560, 70), ('banana', 620, 95), ('cherry', 590, 45)]),
              (GREEN, 'travel', [('cheap flights', 420, 200), ('low-cost airfare', 470, 225), ('hotel deals', 560, 210)])]
    for c, g, pts in groups:
        for t, x, y in pts:
            b += [f'<circle cx="{x}" cy="{y}" r="7" fill="{c}"/>', text(x + 11, y + 4, t, 12, c, anchor='start')]
    b.append(f'<line x1="420" y1="200" x2="470" y2="225" stroke="{GREEN}" stroke-width="2" stroke-dasharray="3 3"/>')
    b.append(text(445, 250, 'close = similar meaning', 11, GREEN, italic=True))
    b += [box(10, 80, 160, 110, PURPLE), icon('brain', 74, 90, PURPLE), text(90, 145, 'embedding model', 12, weight='600'),
          text(90, 165, 'text → vector', 11, GREY), text(90, 180, '[0.12, −0.48, …]', 10.5, PURPLE, mono=True), arrow(174, 135, 196, 135)]
    return svg(720, 270, 'Embedding space: similar meanings cluster together', b)

def d_vector_db():
    import math
    b = []; _scatter_axes(b, 10, 10, 440, 250)
    pts = [(60, 50), (90, 200), (130, 120), (170, 230), (210, 60), (250, 160), (275, 135), (300, 175), (260, 195), (330, 90), (380, 220), (410, 60), (150, 40), (360, 150), (60, 140)]
    q = (290, 160)
    near = sorted(pts, key=lambda p: (p[0] - q[0]) ** 2 + (p[1] - q[1]) ** 2)[:4]
    b.append(f'<circle cx="{q[0]}" cy="{q[1]}" r="52" fill="{LIGHT[GREEN]}" stroke="{GREEN}" stroke-width="2" stroke-dasharray="6 4"/>')
    for p in pts:
        c = GREEN if p in near else '#90a4ae'
        b.append(f'<circle cx="{p[0]}" cy="{p[1]}" r="6" fill="{c}"/>')
    b.append(f'<path d="M{q[0]} {q[1] - 11} l3 7 8 1-6 5 2 8-7-4-7 4 2-8-6-5 8-1z" fill="{ORANGE}" stroke="#fff"/>')
    b.append(text(q[0], q[1] + 72, 'query ★ → k = 4 nearest', 12, GREEN, weight='600'))
    b += [box(480, 20, 230, 230, PURPLE), icon('db', 579, 32, PURPLE), text(595, 86, 'Vector database', 14, weight='700')]
    rows = [('id 17', '0.94'), ('id 3', '0.91'), ('id 42', '0.88'), ('id 8', '0.85')]
    b.append(text(595, 112, 'results (cosine similarity)', 11, GREY))
    for i, (r, s) in enumerate(rows):
        y = 124 + i * 28
        b += [f'<rect x="500" y="{y}" width="190" height="22" rx="4" fill="#fff" stroke="#e1bee7"/>', text(512, y + 16, r, 12, anchor='start', mono=True), text(680, y + 16, s, 12, GREEN, anchor='end', mono=True, weight='700')]
    return svg(720, 270, 'Vector database finds the stored vectors nearest to a query vector', b)

def d_https():
    return sequence([('laptop', 'Browser', BLUE), ('server', 'Server :443', GREEN)], [
        (0, 1, 'TCP: SYN / SYN-ACK / ACK', 'dash'), (0, 1, 'ClientHello (key share)', ''), (1, 0, 'ServerHello + certificate', ''),
        (0, 0, 'verify certificate (CA)', 'note'), (0, 1, 'GET /account', 'secure'), (1, 0, '200 OK + HTML', 'secure')],
        'HTTPS: TCP connection, TLS handshake with certificate, then encrypted HTTP')

def d_tcp():
    return sequence([('laptop', 'Client', BLUE), ('server', 'Server', GREEN)], [
        (0, 1, 'SYN  seq=100', ''), (1, 0, 'SYN-ACK  seq=300 ack=101', ''), (0, 1, 'ACK  ack=301', ''),
        (0, 1, 'DATA bytes 101–1100', ''), (1, 0, 'ACK 1101', 'dash'), (0, 1, 'DATA bytes 1101–2100', 'bad'), (0, 0, 'timeout → retransmit', 'note'),
        (0, 1, 'DATA bytes 1101–2100', '')], 'TCP: three-way handshake, data with acknowledgements, retransmission after loss')

def d_udp():
    b = [card(10, 40, 120, 96, BLUE, 'laptop', 'Sender', 'no handshake'), card(590, 40, 120, 96, GREEN, 'server', 'Receiver', 'no ACKs')]
    b.append(f'<line x1="136" y1="88" x2="584" y2="88" stroke="#b0bec5" stroke-width="3"/>')
    pk = [(170, '1', BLUE, False), (260, '2', ORANGE, True), (350, '4', PURPLE, False), (440, '3', TEAL, False)]
    for x, n, c, lost in pk:
        b += [box(x, 70, 52, 36, RED if lost else c, rx=6), icon('mail', x + 12, 74, RED if lost else c, 28)]
        b.append(text(x + 26, 125, f'#{n}', 12, RED if lost else c, weight='700'))
        if lost: b += [icon('cross', x + 10, 140, RED, 32), text(x + 26, 190, 'lost – nobody re-sends', 11, RED)]
    b.append(text(440 + 26, 145, 'arrives out of order', 11, PURPLE))
    b.append(text(360, 214, 'fast & lightweight: DNS · video calls · games · QUIC/HTTP/3', 12, GREY, italic=True))
    return svg(720, 226, 'UDP datagrams: some may be lost or arrive out of order', b)

def d_vps():
    b = [box(10, 10, 700, 250, GREY, fill='#fafafa'), icon('server', 26, 22, GREY), text(66, 44, 'Physical server (shared hardware)', 13, GREY, anchor='start', weight='700')]
    vms = [('Your VPS', 'Ubuntu · nginx · app', GREEN, True), ('Customer B', 'Debian · shop', BLUE, False), ('Customer C', 'Windows', ORANGE, False)]
    for i, (t, s, c, me) in enumerate(vms):
        x = 30 + i * 226
        b += [box(x, 64, 206, 110, c, dash=not me), icon('terminal' if me else 'laptop', x + 14, 76, c), text(x + 56, 96, t, 14, c, anchor='start', weight='700'),
              text(x + 14, 130, s, 12, anchor='start'), text(x + 14, 152, '2 vCPU · 4 GB RAM · own kernel', 11, GREY, anchor='start')]
        if me: b.append(text(x + 196, 82, '★ root', 11, GREEN, anchor='end', weight='700'))
    b += [f'<rect x="30" y="188" width="660" height="30" rx="6" fill="{LIGHT[PURPLE]}" stroke="{PURPLE}" stroke-width="2"/>', text(360, 208, 'Hypervisor (KVM) – isolates the virtual machines', 12.5, PURPLE, weight='700')]
    b += [f'<rect x="30" y="224" width="660" height="26" rx="6" fill="#cfd8dc"/>', text(360, 242, 'CPU · RAM · SSD · network', 12, '#37474f')]
    return svg(720, 270, 'Physical server split by a hypervisor into several VPS', b)

def d_hosting():
    return flow([('user', 'Visitor', 'types the URL', BLUE), ('globe', 'DNS', 'name → IP', ORANGE), ('cloud', 'CDN edge', 'cached copy', TEAL),
                 ('server', 'Web server', 'nginx + HTTPS', GREEN), ('db', 'App + DB', 'dynamic data', PURPLE)],
                ['lookup', 'nearest', 'cache miss', 'query'], 'Hosting request path: visitor, DNS, CDN, web server, app and database')

def d_linux():
    cx, cy = 260, 150
    rings = [(140, BLUE, 'Applications', 'nginx · python · docker'), (105, TEAL, 'Shell', 'bash · ssh'), (70, PURPLE, 'Kernel', 'processes · files · network'), (35, GREY, 'Hardware', '')]
    b = []
    for r, c, t, s in rings:
        b.append(f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="{LIGHT[c]}" stroke="{c}" stroke-width="2"/>')
    b += [text(cx, cy - 118, 'Applications', 12, BLUE, weight='700'), text(cx, cy - 83, 'Shell', 12, TEAL, weight='700'), text(cx, cy - 46, 'Kernel', 12, PURPLE, weight='700'), icon('chip', cx - 14, cy - 14, GREY, 28)]
    b.append(text(cx, cy + 58, 'system calls', 10.5, PURPLE, italic=True))
    b += [box(440, 22, 270, 256, GREY, fill='#263238'), text(456, 48, '$ whoami', 13, '#80cbc4', anchor='start', mono=True), text(456, 68, 'ada', 13, '#eceff1', anchor='start', mono=True),
          text(456, 96, '$ ls -l /etc/ssh', 13, '#80cbc4', anchor='start', mono=True), text(456, 116, '-rw-r--r-- root sshd_config', 12, '#eceff1', anchor='start', mono=True),
          text(456, 144, '$ sudo systemctl restart nginx', 12, '#80cbc4', anchor='start', mono=True), text(456, 172, '$ tail -f /var/log/syslog', 12, '#80cbc4', anchor='start', mono=True),
          text(456, 192, 'nginx: started ✓', 12, '#a5d6a7', anchor='start', mono=True), text(456, 230, 'everything is a file  /', 12, '#ffcc80', anchor='start', mono=True),
          text(456, 250, '├─ etc  ├─ home  ├─ var', 12, '#ffcc80', anchor='start', mono=True)]
    return svg(720, 300, 'Linux layers: hardware, kernel, shell, applications, plus a shell session', b)

def d_ssh():
    return sequence([('laptop', 'Laptop (private key)', BLUE), ('server', 'Server :22', GREEN)], [
        (0, 1, 'TCP connect :22', 'dash'), (1, 0, 'host key fingerprint', ''), (0, 0, 'known_hosts ✓', 'note'), (0, 1, 'key exchange → session keys', ''),
        (1, 0, 'challenge', 'secure'), (0, 1, 'signed with private key', 'secure'), (1, 1, 'check authorized_keys ✓', 'note'), (1, 0, 'shell $', 'secure')],
        'SSH: connect, verify host key, key exchange, public-key login, encrypted shell')

def d_docker():
    b = [text(180, 22, 'Virtual machines', 14, ORANGE, weight='700'), text(540, 22, 'Containers', 14, BLUE, weight='700')]
    for i in range(3):
        x = 20 + i * 108
        b += [box(x, 34, 98, 46, ORANGE, rx=6, shadow=False), text(x + 49, 62, f'App {"ABC"[i]}', 12, weight='600'),
              box(x, 84, 98, 40, ORANGE, rx=6, fill='#ffe0b2', shadow=False), text(x + 49, 109, 'Guest OS', 11.5, ORANGE)]
    b += [f'<rect x="20" y="132" width="314" height="30" rx="6" fill="{LIGHT[PURPLE]}" stroke="{PURPLE}" stroke-width="2"/>', text(177, 152, 'Hypervisor', 12, PURPLE, weight='700'),
          f'<rect x="20" y="168" width="314" height="30" rx="6" fill="#cfd8dc"/>', text(177, 188, 'Hardware', 12, '#37474f')]
    for i in range(3):
        x = 384 + i * 108
        b += [box(x, 60, 98, 64, BLUE, rx=6, shadow=False), icon('container', x + 33, 64, BLUE, 32), text(x + 49, 114, f'App {"ABC"[i]}', 12, weight='600')]
    b += [f'<rect x="384" y="132" width="314" height="30" rx="6" fill="{LIGHT[TEAL]}" stroke="{TEAL}" stroke-width="2"/>', text(541, 152, 'Docker Engine', 12, TEAL, weight='700'),
          f'<rect x="384" y="168" width="314" height="30" rx="6" fill="{LIGHT[GREEN]}" stroke="{GREEN}" stroke-width="2"/>', text(541, 188, 'Host OS – one shared Linux kernel', 12, GREEN, weight='700')]
    b += [text(177, 222, 'heavy · boots in minutes · strong isolation', 11.5, ORANGE, italic=True), text(541, 222, 'light · starts in ms · shares the kernel', 11.5, BLUE, italic=True)]
    b.append('<line x1="359" y1="30" x2="359" y2="210" stroke="#cfd8dc" stroke-width="2" stroke-dasharray="4 4"/>')
    return svg(720, 234, 'Virtual machines each run a guest OS; containers share one host kernel', b)

def d_encryption():
    b = [text(14, 22, 'SYMMETRIC – one shared key (fast, e.g. AES)', 12, BLUE, anchor='start', weight='700')]
    def row(y, k1, k2, c1, c2):
        r = [box(20, y, 120, 56, GREY, rx=8), text(80, y + 34, '"hello"', 14, mono=True), arrow(144, y + 28, 214, y + 28, c1),
             icon('lock', 162, y - 8, c1, 30), icon('key', 188, y + 34, c1, 22), text(198, y + 70, k1, 10.5, c1),
             box(218, y, 240, 56, PURPLE, rx=8), text(338, y + 34, 'x9#Lq2!vR8…', 14, PURPLE, mono=True, weight='700'),
             arrow(462, y + 28, 532, y + 28, c2), icon('unlock', 480, y - 8, c2, 30), icon('key', 506, y + 34, c2, 22), text(516, y + 70, k2, 10.5, c2),
             box(536, y, 120, 56, GREY, rx=8), text(596, y + 34, '"hello"', 14, mono=True)]
        return r
    b += row(34, 'same key', 'same key', BLUE, BLUE)
    b.append(text(14, 140, 'ASYMMETRIC – key pair (key exchange, signatures, e.g. RSA)', 12, GREEN, anchor='start', weight='700'))
    b += row(152, 'public key', 'private key', GREEN, RED)
    b.append(text(670, 190, '', 10))
    return svg(720, 240, 'Symmetric encryption uses one key; asymmetric uses a public key to encrypt and a private key to decrypt', b)

def d_authentication():
    return sequence([('user', 'User', BLUE), ('laptop', 'Browser', TEAL), ('server', 'Server', GREEN), ('db', 'Users DB', PURPLE)], [
        (0, 1, 'password + 2FA code', ''), (1, 2, 'POST /login', 'secure'), (2, 3, 'load bcrypt hash', ''), (2, 2, 'hash(attempt) == stored? ✓', 'note'),
        (2, 1, 'access token (JWT, 1 h)', 'secure'), (1, 2, 'GET /orders  Bearer eyJ…', 'secure'), (2, 2, 'role = viewer → may read', 'note'), (2, 1, '200 OK', 'dash')],
        'Login with password and 2FA, password hash check, token issued, token used for authorized requests')

def d_firewalls():
    b = [card(10, 90, 110, 96, GREY, 'globe', 'Internet')]
    b += [f'<rect x="300" y="20" width="56" height="250" fill="{LIGHT[RED]}" stroke="{RED}" stroke-width="2"/>']
    for r in range(10):
        y = 20 + r * 25; off = 0 if r % 2 else 28
        b.append(f'<line x1="300" y1="{y}" x2="356" y2="{y}" stroke="{RED}" stroke-width="1"/>')
        b.append(f'<line x1="{300 + off}" y1="{y}" x2="{300 + off}" y2="{y + 25}" stroke="{RED}" stroke-width="1"/>')
    b.append(text(328, 288, 'firewall', 12, RED, weight='700'))
    b += [card(600, 90, 110, 96, GREEN, 'server', 'Your server')]
    rules = [(50, ':443 HTTPS', True, 'allow'), (110, ':22 SSH from admin IP', True, 'allow'), (170, ':22 SSH from anywhere', False, 'deny'), (230, ':3306 database', False, 'deny')]
    for y, t, ok, a in rules:
        if ok:
            b += [arrow(124, y, 360, y, GREEN), arrow(360, y, 594, 120 + (y - 50) / 2, GREEN, marker='arg')]
            b.append(text(212, y - 4, t, 12, GREEN, weight='700', mono=True))
            b.append(icon('check', 400, y - 30, GREEN, 24))
        else:
            b += [arrow(124, y, 292, y, RED, marker='arr'), icon("cross", 360, y - 11, RED, 22), text(190, y - 6, t, 12, RED, weight='700', mono=True)]
    return svg(720, 300, 'Firewall allows HTTPS and admin SSH, blocks other traffic', b)

def d_python():
    return flow([('doc', 'app.py', 'readable code', BLUE), ('py', 'Python', 'CPython', ORANGE), ('code', 'Bytecode', 'step by step', PURPLE),
                 ('bolt', 'C / CUDA libs', 'NumPy · PyTorch', RED), ('check', 'Result', 'output / file / API', GREEN)],
                ['', '', '', ''], 'Python: source, interpreter, bytecode, fast native libraries, result')

def d_json():
    lines = ['{', '  "name": "Ada",', '  "active": true,', '  "roles": ["admin", "editor"],', '  "address": {', '    "city": "London"', '  }', '}']
    b = [box(10, 10, 300, 230, GREY, fill='#263238'), icon('braces', 270, 18, '#ffcc80', 26)]
    for i, l in enumerate(lines):
        b.append(text(26, 40 + i * 24, l, 13, '#eceff1', anchor='start', mono=True))
    b += [arrow(316, 125, 368, 125, label='parse', ly=-8)]
    def node(x, y, t, c):
        w = 22 + len(t) * 7.4
        return box(x, y, w, 28, c, rx=6, shadow=False) + text(x + w / 2, y + 19, t, 12, c, mono=True, weight='600')
    tree = [(380, 108, 'object', PURPLE), (500, 20, 'name: "Ada"', BLUE), (500, 62, 'active: true', GREEN), (500, 108, 'roles: [2]', ORANGE), (500, 172, 'address: {…}', PURPLE),
            (640, 92, '"admin"', ORANGE), (640, 126, '"editor"', ORANGE), (640, 172, 'city', TEAL)]
    for x, y, t, c in tree[1:5]:
        b.append(f'<path d="M440 122 C 470 122, 470 {y + 14}, {x} {y + 14}" fill="none" stroke="#90a4ae" stroke-width="2"/>')
    b.append(f'<path d="M596 122 C 615 122, 615 106, 640 106 M596 122 C 615 122, 615 140, 640 140" fill="none" stroke="#90a4ae" stroke-width="2"/><line x1="606" y1="186" x2="640" y2="186" stroke="#90a4ae" stroke-width="2"/>')
    for x, y, t, c in tree: b.append(node(x, y, t, c))
    b.append(text(540, 232, 'objects · arrays · strings · numbers · true/false · null', 11, GREY, italic=True))
    return svg(720, 246, 'JSON text parsed into a tree of objects, arrays and values', b)

def d_sql():
    def tbl(x, y, name, cols, rows, c, w=200):
        cw = w / len(cols); b = [box(x, y, w, 30 + 24 * (len(rows) + 1), c, rx=6), icon('table', x + 8, y + 5, c, 20), text(x + 34, y + 20, name, 13, c, anchor='start', weight='700')]
        for j, col in enumerate(cols): b.append(text(x + cw * j + cw / 2, y + 46, col, 11.5, c, weight='700', mono=True))
        b.append(f'<line x1="{x}" y1="{y + 52}" x2="{x + w}" y2="{y + 52}" stroke="{c}"/>')
        for i, r in enumerate(rows):
            for j, v in enumerate(r): b.append(text(x + cw * j + cw / 2, y + 70 + i * 24, v, 12, mono=True))
        return ''.join(b)
    b = [tbl(10, 10, 'users', ['id 🔑', 'name'], [['1', 'Ada'], ['2', 'Linus']], BLUE, 180),
         tbl(10, 140, 'orders', ['id', 'user_id', 'total'], [['1', '1', '30.0'], ['2', '1', '12.5'], ['3', '2', '99.0']], ORANGE, 220)]
    b.append(f'<path d="M108 216 C 40 216, 30 100, 60 70" fill="none" stroke="{PURPLE}" stroke-width="2" stroke-dasharray="5 4" marker-end="url(#ar)"/>')
    b.append(text(20, 132, 'foreign key', 10.5, PURPLE, anchor='start', weight='700'))
    b += [box(250, 20, 240, 120, GREY, fill='#263238'), text(262, 44, 'SELECT u.name,', 12, '#80cbc4', anchor='start', mono=True), text(262, 62, '  SUM(o.total)', 12, '#80cbc4', anchor='start', mono=True),
          text(262, 80, 'FROM users u JOIN orders o', 12, '#80cbc4', anchor='start', mono=True), text(262, 98, '  ON o.user_id = u.id', 12, '#80cbc4', anchor='start', mono=True),
          text(262, 116, 'GROUP BY u.name;', 12, '#80cbc4', anchor='start', mono=True)]
    b += [arrow(234, 200, 252, 140), arrow(196, 70, 246, 80)]
    b += [arrow(494, 80, 520, 80), tbl(524, 40, 'result', ['name', 'revenue'], [['Linus', '99.0'], ['Ada', '42.5']], GREEN, 186)]
    return svg(720, 280, 'Two related tables joined by a foreign key, queried with SQL into a result set', b)

def d_rest():
    b = [card(10, 90, 120, 100, BLUE, 'laptop', 'Client', 'app / browser')]
    methods = [('GET', '/users', '200 list', GREEN), ('POST', '/users', '201 Created', BLUE), ('GET', '/users/7', '200 one user', GREEN),
               ('PATCH', '/users/7', '200 updated', ORANGE), ('DELETE', '/users/7', '204 No Content', RED)]
    for i, (m, p, r, c) in enumerate(methods):
        y = 20 + i * 50
        b += [arrow(134, 140, 196, y + 18, '#90a4ae'), f'<rect x="200" y="{y}" width="76" height="34" rx="6" fill="{c}"/>', text(238, y + 22, m, 12.5, '#fff', weight='700', mono=True),
              f'<rect x="276" y="{y}" width="140" height="34" rx="6" fill="#fff" stroke="{c}" stroke-width="2"/>', text(346, y + 22, p, 13, c, mono=True, weight='700'),
              arrow(420, y + 17, 486, y + 17, c), text(492, y + 22, r, 12.5, c, anchor='start', mono=True)]
    b += [box(630, 70, 82, 140, PURPLE), icon('db', 655, 82, PURPLE), text(671, 140, 'users', 13, PURPLE, weight='700'), text(671, 160, 'resource', 11, GREY), text(671, 186, 'JSON', 11, GREY, mono=True)]
    return svg(720, 270, 'REST: HTTP methods on resource URLs with their typical status codes', b)

def d_dns():
    return sequence([('laptop', 'Your device', BLUE), ('server', 'Resolver', ORANGE), ('globe', 'Root  .', PURPLE), ('globe', 'TLD .com', TEAL), ('db', 'Authoritative', GREEN)], [
        (0, 1, 'example.com A?', ''), (1, 2, 'example.com?', ''), (2, 1, 'ask .com', 'dash'), (1, 3, 'example.com?', ''), (3, 1, 'ask ns1.example', 'dash'),
        (1, 4, 'example.com A?', ''), (4, 1, '93.184.216.34', 'dash'), (1, 0, 'IP · TTL 300', 'dash')],
        'DNS lookup: device asks resolver, resolver asks root, TLD and authoritative servers')

def d_neural():
    import random; rnd = random.Random(7)
    b = []
    layers = [(70, 3, BLUE, 'Input'), (210, 4, PURPLE, 'Hidden 1'), (330, 4, PURPLE, 'Hidden 2'), (440, 2, GREEN, 'Output')]
    pos = [[(x, 60 + (200 - (n - 1) * 52) / 2 + i * 52) for i in range(n)] for x, n, c, t in layers]
    for L in range(3):
        for (x1, y1) in pos[L]:
            for (x2, y2) in pos[L + 1]:
                w = rnd.uniform(-1, 1); c = GREEN if w > 0 else RED
                b.append(f'<line x1="{x1}" y1="{y1:.0f}" x2="{x2}" y2="{y2:.0f}" stroke="{c}" stroke-width="{0.6 + 2.6 * abs(w):.1f}" opacity="{0.25 + 0.5 * abs(w):.2f}"/>')
    for (x, n, c, t), ps in zip(layers, pos):
        b.append(text(x, 40, t, 12, c, weight='700'))
        for (px, py) in ps:
            b.append(f'<circle cx="{px}" cy="{py:.0f}" r="15" fill="{LIGHT[c]}" stroke="{c}" stroke-width="2.5"/>')
    # inputs
    for (px, py), lab in zip(pos[0], ['pixel 1', 'pixel 2', 'pixel 3']):
        b.append(text(px - 22, py + 4, lab, 10.5, GREY, anchor='end'))
    b.append(f'<rect x="6" y="250" width="44" height="44" rx="4" fill="#fff" stroke="{BLUE}" stroke-width="2"/>')
    for i in range(4):
        for j in range(4):
            v = (i * 4 + j * 7) % 5
            b.append(f'<rect x="{9 + j * 10}" y="{253 + i * 10}" width="9" height="9" fill="{BLUE}" opacity="{0.15 + v * 0.18:.2f}"/>')
    b.append(text(56, 276, 'image → numbers', 10.5, BLUE, anchor='start'))
    # outputs
    for (px, py), (lab, p, c) in zip(pos[3], [('cat', .92, GREEN), ('dog', .08, GREY)]):
        b.append(f'<rect x="{px + 24}" y="{py - 9:.0f}" width="{p * 45:.0f}" height="18" rx="3" fill="{c}" opacity="{1 if c == GREEN else .45}"/>')
        b.append(text(px + 28 + p * 45, py + 4, f'{lab} {p:.2f}', 11.5, anchor='start', weight='700'))
    # zoom on one neuron
    zx, zy = pos[1][1]
    b.append(f'<line x1="{zx}" y1="{zy - 15:.0f}" x2="560" y2="74" stroke="{PURPLE}" stroke-dasharray="3 3"/>')
    b.append(box(560, 14, 152, 120, PURPLE, rx=8))
    b.append(text(636, 34, 'one neuron', 12, PURPLE, weight='700'))
    b.append(text(636, 56, 'z = Σ wᵢ·xᵢ + b', 12, mono=True))
    b.append(f'<path d="M578 116 L620 116 L660 74 L700 74" fill="none" stroke="{PURPLE}" stroke-width="1.5" opacity=".3"/>')
    b.append(f'<path d="M578 116 L630 116 L694 70" fill="none" stroke="{PURPLE}" stroke-width="2.5"/>')
    b.append(text(636, 128, 'activation (ReLU)', 10.5, PURPLE))
    # legend
    b.append(f'<line x1="566" y1="160" x2="596" y2="160" stroke="{GREEN}" stroke-width="3"/>'); b.append(text(602, 164, 'positive weight', 10.5, anchor='start'))
    b.append(f'<line x1="566" y1="180" x2="596" y2="180" stroke="{RED}" stroke-width="3"/>'); b.append(text(602, 184, 'negative weight', 10.5, anchor='start'))
    b.append(text(566, 202, 'thicker = stronger', 10.5, GREY, anchor='start', italic=True))
    # forward / backward
    b.append(arrow(110, 300, 440, 300, BLUE, label='① forward pass: compute prediction', ly=-7))
    b.append(f'<path d="M520 270 C 560 330, 300 345, 120 325" fill="none" stroke="{ORANGE}" stroke-width="2" stroke-dasharray="6 4" marker-end="url(#ar)"/>')
    b.append(text(380, 352, '② backpropagation: loss → nudge every weight', 11.5, ORANGE, weight='700'))
    return svg(720, 364, 'Neural network: inputs flow through weighted layers of neurons to output probabilities; backpropagation adjusts the weights', b)

DIAGRAMS = {'neural-networks': d_neural, 
 'llms': d_llms, 'tokens': d_tokens, 'parameters': d_parameters, 'prompting': d_prompting, 'function-calling': d_function_calling, 'apis': d_apis,
 'mcp': d_mcp, 'rag': d_rag, 'embeddings': d_embeddings, 'vector-databases': d_vector_db, 'https': d_https, 'tcp': d_tcp, 'udp': d_udp,
 'vps': d_vps, 'hosting': d_hosting, 'linux': d_linux, 'ssh': d_ssh, 'docker': d_docker, 'encryption': d_encryption,
 'authentication': d_authentication, 'firewalls': d_firewalls, 'python': d_python, 'json': d_json, 'sql': d_sql, 'rest-apis': d_rest, 'dns': d_dns,
}
