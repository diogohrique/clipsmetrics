import json,random,sys
prev_f,out_f,seed=sys.argv[1],sys.argv[2],int(sys.argv[3])
prev=json.load(open(prev_f))
F={'M':(600,810),'T':(840,1050),'N':(1080,1305)}
SL=[('CS','TTIG','MTN'),('CC','TT','MTN'),('CC','IG','MTN'),('MP','ALL','MTN'),('FM','TTIG','MTN'),('FM','YT','N'),('MH','IGYT','MTN')]
random.seed(seed)
for tent in range(20000):
    res=[];ok=True;day=[]
    for c,g,fs in SL:
        pv=[x for cc,_,_,x in prev if cc==c]
        for f in fs:
            mine=[x for cc,_,_,x in res if cc==c]
            cand=[m for m in range(*F[f]) if m%15 and all(abs(m-p)>=20 for p in pv+mine) and all(abs(m-d)>=6 for d in day)]
            if not cand: ok=False;break
            m=random.choice(cand);res.append([c,g,f,m]);day.append(m)
        if not ok:break
    if ok:break
json.dump(res,open(out_f,'w'))
for c,g,f,m in res: print(c,g,f,f'{m//60:02d}:{m%60:02d}')
