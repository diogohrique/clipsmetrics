import json,sys
d=json.load(open('/home/user/clipsmetrics/relatorios/estoque/cortes.json'))
us=set(json.load(open('/tmp/claude-0/s/967056741024/scratchpad/rot/usados.json')))
import glob
for g in glob.glob('/tmp/claude-0/s/967056741024/scratchpad/rot/posts*.json'): us|={x[1] for x in json.load(open(g))}
sub=sys.argv[1];mn=float(sys.argv[2]) if len(sys.argv)>2 else 0;st=float(sys.argv[3]) if len(sys.argv)>3 else -1;n=int(sys.argv[4]) if len(sys.argv)>4 else 8
c=d[sub]['clips'];print(d[sub].get('titulo'),len(c))
k=list(c[0].keys());
L=[x for x in c if x.get('edit_id') and x['edit_id'] not in us and (x.get('rating') or 0)>=mn and (x.get('start_time') or x.get('start') or 0)>st]
key=sys.argv[5] if len(sys.argv)>5 else 'start'
L.sort(key=lambda x:(-(x.get('rating') or 0)) if key=='nota' else (x.get('start_time') or x.get('start') or 0))
for x in L[:n]: print(x['edit_id'],x.get('rating'),x.get('start_time') or x.get('start'),round((x.get('end_time') or 0)-(x.get('start_time') or 0)),'|',(x.get('title') or x.get('titulo') or '')[:70],'|',(x.get('hook') or x.get('gancho') or x.get('description') or '')[:110])
print('restam',len(L))
