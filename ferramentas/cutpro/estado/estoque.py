from cp import *
import collections
us=set(json.load(open('usados.json')))
# map edit_id -> channels used
P=json.load(open('fila18.json'));uso=collections.defaultdict(set)
for p in P:
    for i in p['items']: uso[i['edit_id']].add(CON.get(i['connection_id'],'?')[:2])
V=[];pg=1
while True:
    d=r('GET',f'/videos?limit=100&page={pg}');V+=d['videos']
    if not d['pagination'].get('has_next_page'):break
    pg+=1
out=[]
for v in V:
    if v['platform'].startswith('kick'): continue
    try: subs=r('GET',f"/videos/{v['id']}/submissions").get('submissions',[])
    except Exception as e: continue
    for s in subs:
        try: cl=r('GET',f"/videos/{v['id']}/submissions/{s['id']}/clips?limit=100").get('clips',[])
        except Exception: continue
        com=[c for c in cl if c.get('has_template_applied')]
        livres=[c for c in com if c['edit_id'] not in us]
        canais=sorted({x for c in cl for x in uso.get(c['edit_id'],())})
        boas=[c for c in livres if (c.get('rating') or 0)>=7]
        out.append((v['id'],s['id'],v['title'][:60].replace('\n',' '),v.get('author'),len(cl),len(com),len(livres),len(boas),canais))
json.dump(out,open('estoque18.json','w'),ensure_ascii=False)
for o in sorted(out,key=lambda o:-o[6]):
    if o[6]>0: print(o[6],o[7],'|',o[2],'|',o[3],'| usado em',','.join(o[8]) or '-')
