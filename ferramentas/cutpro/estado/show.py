import json,sys
C=json.load(open('/home/user/clipsmetrics/relatorios/estoque/cortes.json'))
us=set(json.load(open('/tmp/claude-0/s/967056741024/scratchpad/rot/usados.json')))
def show(sub,order='rating',minr=7,dur=(20,65),n=12,after=None):
    cl=[c for c in C[sub]['clips'] if c['edit_id'] not in us and (c.get('rating') or 0)>=minr]
    if dur: cl=[c for c in cl if dur[0]<=(c['end_time']-c['start_time'])<=dur[1]]
    if after is not None: cl=[c for c in cl if c['start_time']>after]
    cl.sort(key=(lambda c:-c['rating']) if order=='rating' else (lambda c:c['start_time']))
    print('==',sub,C[sub]['titulo'][:50],'livres',len(cl))
    for c in cl[:n]: print(c['edit_id'],c['rating'],round(c['start_time']),round(c['end_time']-c['start_time']),c.get('has_template_applied'),(c.get('title') or '')[:70],'|',(c.get('description') or '')[:160])
for a in sys.argv[1:]:
    s,o,m,d=a.split(':'); show(s,o,float(m),None if d=='0' else (20,65))
