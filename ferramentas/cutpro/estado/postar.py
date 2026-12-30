import json,sys,time
from cp import r
D=sys.argv[1];P=json.load(open(f'posts{D}.json'));out=[]
for s,e,T in P:
    for k in range(3):
        try:
            p=r('POST','/posts',{'scheduled_at':s,'videos':[{'edit_id':e,'targets':[{'connection_id':c,'metadata':m} for c,m in T]}]});pid=(p.get('post') or p).get('id');out.append([s,e,pid]);print('ok',s,e,pid);break
        except Exception as x: print('erro',s,e,x);time.sleep(5)
json.dump(out,open(f'criados{D}.json','w'))
print(len(out),'de',len(P))
