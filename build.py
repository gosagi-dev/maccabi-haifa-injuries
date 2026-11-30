import json
d=json.load(open('players.json'))
def iso(s):
    if not s: return None
    a,b,c=s.split('/'); return f"{c}-{b}-{a}"
for x in d:
    x['inj']=[{'s':r[0],'t':r[1],'from':iso(r[2]),'to':iso(r[3]),'days':r[4],'games':r[5],'unk':len(r)>6} for r in x['inj']]
    x['name']=x.pop('n',None) or x.get('name')
html=open('template.html',encoding='utf-8').read().replace('/*DATA*/[]',json.dumps(d,ensure_ascii=False))
open('index.html','w',encoding='utf-8').write(html)
