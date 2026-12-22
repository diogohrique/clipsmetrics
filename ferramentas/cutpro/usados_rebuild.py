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
json.dump(sorted(ids),open('usados.json','w'))
json.dump(list(posts.values()),open('fila17.json','w'),ensure_ascii=False)
print(len(ids),len(posts))
