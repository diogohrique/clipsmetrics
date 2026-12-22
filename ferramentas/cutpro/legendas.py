import sys,json,re,time,datetime as dt;sys.path.insert(0,'.')
from cp import *
F=json.load(open('fila17.json'))
lim=(dt.datetime.now(dt.timezone.utc)+dt.timedelta(minutes=30)).strftime('%Y-%m-%dT%H:%M')
RX=re.compile(r'\s*Comenta 1 pra sim, 2 pra não( 👇)?')
def limpa(x): return RX.sub(' 👇',x).replace('👇 👇','👇') if isinstance(x,str) else x
def fix(m):
    m=json.loads(json.dumps(m))
    for net in m.values():
        for k in ('title','caption','description'):
            if k in net and isinstance(net[k],str): net[k]=limpa(net[k])
    return m
n=0
for p in F:
    s=p.get('scheduled_at') or ''
    if s<lim: continue
    its=p['items']
    if not any('Comenta 1 pra sim' in json.dumps(i.get('metadata'),ensure_ascii=False) for i in its): continue
    if any(i['status'] in('completed','published','publishing') for i in its): continue
    body={'items':[{'item_id':i['id'],'edit_id':i['edit_id'],'connection_id':i['connection_id'],'metadata':fix(i['metadata'])} for i in its]}
    if '--dry' in sys.argv:
        if n<3: print(json.dumps(body['items'][0]['metadata'],ensure_ascii=False)[:400])
    else:
        try: r('PATCH',f"/posts/{p['id']}",body)
        except Exception as x: print('ERRO',p['id'],getattr(x,'code',''),x.read()[:200] if hasattr(x,'read') else '')
        time.sleep(0.5)
    n+=1
print(n,'posts')
