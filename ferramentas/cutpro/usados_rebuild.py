from cp import *
ids=set();posts={}
for st in ['pending','processing','partial','completed','failed']:
    for p in todos(st): posts[p['id']]=p
    cur=None
    while True:
        d=r('GET',f'/posts?status={st}&limit=100'+(f'&cursor={cur}' if cur else ''))
        for p in d.get('posts',[]): posts[p['id']]=p
        cur=d.get('next_cursor') or d.get('pagination',{}).get('next_cursor')
        if not cur: break
for p in posts.values():
    for v in p.get('videos',[]) or p.get('items',[]):
        e=v.get('edit_id')
        if e: ids.add(e)
# a API às vezes deixa de listar posts antigos: juntar o histórico local (posts*.json, trocas do MP)
import glob as _g
for _f in _g.glob('posts*.json'):
    try: ids|={x[1] for x in json.load(open(_f))}
    except Exception: pass
try: ids|={x['edit'] for x in json.load(open('mp_trocar.json'))}
except Exception: pass
json.dump(sorted(ids),open('usados.json','w'))
json.dump(list(posts.values()),open('fila17.json','w'),ensure_ascii=False)
print(len(ids),len(posts))
