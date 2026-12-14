import json, re, html, textwrap, sys
import os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import ARTICLES
import a_ai, a_aidev, a_aiinfra, a_net, a_infra, a_secprog
from g_extra import EXTRA
from diagrams import DIAGRAMS
from g_exercises import EXERCISES
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
D = ROOT + '/src/data/'
PAL = [('#ffffff','#334155')]

def lines(t, w): return textwrap.wrap(t, w) or [t]
def svg_flow(nodes, label):
    n=len(nodes); W=680; gap=26; bw=(W-20-(n-1)*gap)/n; H=150
    o=[f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" role="img" aria-label="{html.escape(label)}">',
       '<defs><marker id="a" markerWidth="10" markerHeight="10" refX="9" refY="5" orient="auto"><path d="M0,0 L10,5 L0,10z" fill="#455a64"/></marker></defs>']
    for i,t in enumerate(nodes):
        x=10+i*(bw+gap); f,s=PAL[i%len(PAL)]
        o.append(f'<rect x="{x:.0f}" y="35" width="{bw:.0f}" height="80" rx="4" fill="{f}" stroke="{s}" stroke-width="1.25"/>')
        ls=lines(t, max(8,int(bw/7.6)))[:4]; y0=75-(len(ls)-1)*8
        for j,l in enumerate(ls):
            o.append(f'<text x="{x+bw/2:.0f}" y="{y0+j*16+4:.0f}" text-anchor="middle" font-family="Inter, Helvetica Neue, Arial, sans-serif" font-size="12.5" fill="#0f172a">{html.escape(l)}</text>')
        if i<n-1: o.append(f'<line x1="{x+bw+2:.0f}" y1="75" x2="{x+bw+gap-3:.0f}" y2="75" stroke="#455a64" stroke-width="2" marker-end="url(#a)"/>')
    o.append('</svg>'); return '\n'.join(o)
def svg_stack(nodes, label):
    n=len(nodes); W=560; h=48; H=20+n*(h+8)
    o=[f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" role="img" aria-label="{html.escape(label)}">']
    for i,t in enumerate(nodes):
        y=10+i*(h+8); f,s=PAL[i%len(PAL)]
        o.append(f'<rect x="40" y="{y}" width="480" height="{h}" rx="4" fill="{f}" stroke="{s}" stroke-width="1.25"/>')
        o.append(f'<text x="280" y="{y+h/2+5:.0f}" text-anchor="middle" font-family="Inter, Helvetica Neue, Arial, sans-serif" font-size="15" fill="#0f172a">{html.escape(t)}</text>')
    o.append('</svg>'); return '\n'.join(o)

out={'en':[], 'de':[]}; gloss={'en':[], 'de':[]}; aliasmap={'en':{}, 'de':{}}
def add_alias(lang, alias, gid):
    k=alias if any(c.isupper() for c in alias) else alias.lower()
    if k in aliasmap[lang] and aliasmap[lang][k]!=gid: print('ALIAS COLLISION', lang, alias, aliasmap[lang][k], gid)
    aliasmap[lang][k]=gid

ids={a['id'] for a in ARTICLES}
for a in ARTICLES:
    d=a['diagram']
    if a['id'] in DIAGRAMS:
        open(f"{ROOT}/public/images/{a['id']}.svg",'w').write(DIAGRAMS[a['id']]())
        img=f"/images/{a['id']}.svg"
    elif isinstance(d,str): img='/images/'+d
    else:
        kind,nodes=d; label=' → '.join(nodes)
        open(f"{ROOT}/public/images/{a['id']}.svg",'w').write(svg_flow(nodes,label) if kind=='flow' else svg_stack(nodes,label))
        img=f"/images/{a['id']}.svg"
    for r in a['related']: assert r in ids, (a['id'], r)
    for lang in ('en','de'):
        L=a[lang]
        out[lang].append(dict(id=a['id'],category=a['category'],title=L['title'],term=L['term'],short=L['short'],image=img,
            keywords=L['aliases'],simple=L['simple'],internals=L['internals'],example=L['example'],
            code=dict(lang=a['code'][0],source=a['code'][1]),misconceptions=L['mis'],related=a['related'],quiz=L['quiz']))
        gloss[lang].append(dict(id=a['id'],term=L['term'],aliases=L['aliases'],definition=L['short'],details=L['simple'],topicId=a['id']))
        for al in L['aliases']+[L['term']]: add_alias(lang, al, a['id'])

# keep older glossary entries that are not articles, with aliases; remap old ids
REMAP={'llm':'llms','token':'tokens','embedding':'embeddings','parameter':'parameters','rest':'rest-apis','firewall':'firewalls'}
KEEP={'client':(["client","clients"],["Client","Clients"]),'server':(["server","servers"],["Server"]),
 'request':(["request","requests"],["Anfrage","Anfragen","Request"]),'response':(["response","responses"],["Response"]),
 'port':(["port","ports"],["Port","Ports"]),'ip-address':(["IP address","IP addresses","IP","IPv4","IPv6"],["IP-Adresse","IP-Adressen","IP","IPv4","IPv6"]),
 'stateless':(["stateless"],["zustandslos"]),'handshake':(["handshake","handshakes","TLS handshake","three-way handshake"],["Handshake","Drei-Wege-Handshake","TLS-Handshake"]),
 'latency':(["latency"],["Latenz"]),'method':(["HTTP method","HTTP methods"],["HTTP-Methode","HTTP-Methoden"]),'header':(["header","headers"],["Header"]),
 'status-code':(["status code","status codes"],["Statuscode","Statuscodes"]),'resolver':(["resolver","resolvers","recursive resolver"],["Resolver","rekursiver Resolver","rekursiven Resolver"]),
 'ttl':(["TTL"],["TTL"]),'a-record':(["A record","A records","AAAA"],["A-Record","A-Records","AAAA"]),'cname':(["CNAME"],["CNAME"]),
 'transformer':(["transformer","transformers"],["Transformer","Transformers"]),'attention':(["self-attention","attention"],["Self-Attention","Attention"]),
 'context-window':(["context window","context windows"],["Kontextfenster","Kontextfensters"]),'hallucination':(["hallucination","hallucinations","hallucinate"],["Halluzination","Halluzinationen","halluzinieren"]),
 'temperature':(["temperature"],["Temperatur"]),'neuron':(["neuron","neurons"],["Neuron","Neuronen"]),'layer':(["layer","layers","hidden layer","hidden layers"],["Schicht","Schichten"]),
 'weight':(["weight","weights"],["Gewicht","Gewichte","Gewichten"]),'bias':(["bias","biases"],["Bias","Biases"]),
 'activation':(["activation function","activation functions","ReLU"],["Aktivierungsfunktion","Aktivierungsfunktionen","ReLU"]),
 'backpropagation':(["backpropagation","gradient descent"],["Backpropagation","Gradientenabstieg"])}
for li,lang in enumerate(('en','de')):
    old={g['id']:g for g in json.load(open(D+f'glossary.{lang}.json'))}
    for gid,al in KEEP.items():
        g=old[gid]; det=re.sub(r'\[\[([a-z0-9-]+)\|', lambda m: '[['+REMAP.get(m.group(1),m.group(1))+'|', g['details'])
        gloss[lang].append(dict(id=gid,term=g['term'],aliases=al[li],definition=g['definition'],details=det))
        for x in al[li]: add_alias(lang,x,gid)
    for gid,v in EXTRA.items():
        t,als,df,det=v[li*4:li*4+4]
        gloss[lang].append(dict(id=gid,term=t,aliases=als,definition=df,details=det))
        for x in als: add_alias(lang,x,gid)
    gids={g['id'] for g in gloss[lang]}
    for g in gloss[lang]:
        for m in re.findall(r'\[\[([a-z0-9-]+)\|', g['details']): assert m in gids,(g['id'],m)
    json.dump(out[lang],open(D+f'topics.{lang}.json','w'),ensure_ascii=False,indent=1)
    json.dump(gloss[lang],open(D+f'glossary.{lang}.json','w'),ensure_ascii=False,indent=1)
    # exercises: keep the interactive builder / dns ones only; quizzes come from articles
    new_ids={e['id'] for e in EXERCISES[lang]}
    ex=[e for e in json.load(open(D+f'exercises.{lang}.json')) if e['type']!='multiple-choice' and e['id'] not in new_ids]+EXERCISES[lang]
    for e in ex:
        if e['id']=='http-post-user': e['topicId']='rest-apis'
    json.dump(ex,open(D+f'exercises.{lang}.json','w'),ensure_ascii=False,indent=1)
print(len(ARTICLES),'articles;', len(gloss['en']),'glossary entries;', len(aliasmap['en']),'EN aliases')
