import json,random,sys
# uso: gerar_h2.py prev.json out.json seed 'extras_prev' 'fixos_hoje'   (extras: lista [canal,minuto])
prev_f,out_f,seed=sys.argv[1],sys.argv[2],int(sys.argv[3])
xp=json.loads(sys.argv[4]) if len(sys.argv)>4 else [];fx=json.loads(sys.argv[5]) if len(sys.argv)>5 else []
prev=[(c,x) for c,_,_,x in json.load(open(prev_f))]+[tuple(a) for a in xp]
F={'M':(600,810),'T':(840,1050),'N':(1080,1305)}
SL=[('CS','TTIG','MTN'),('CC','TT','MTN'),('CC','IG','MTN'),('MP','ALL','MTN'),('FM','TTIG','MTN'),('MH','IGYT','MTN')]
random.seed(seed)
for tent in range(50000):
    res=[];ok=True;day=[m for _,m in fx]
    for c,g,fs in SL:
        pv=[x for cc,x in prev if cc==c]
        for f in fs:
            mine=[x for cc,_,_,x in res if cc==c]+[m for cc,m in fx if cc==c]
            cand=[m for m in range(*F[f]) if m%15 and all(abs(m-p)>=20 for p in pv+mine) and all(abs(m-d)>=6 for d in day)]
            if not cand: ok=False;break
            m=random.choice(cand);res.append([c,g,f,m]);day.append(m)
        if not ok:break
    if ok:break
print('ok' if ok else 'FALHOU')
res+=[[c,'FIXO','X',m] for c,m in fx]
json.dump(res,open(out_f,'w'))
for c,g,f,m in sorted(res,key=lambda r:r[3]): print(c,g,f,f'{m//60:02d}:{m%60:02d}')
