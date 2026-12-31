import json,time
from cp import r
MPT,MPI,MPY='122704531288621056','122705564513472512','122709920398835712'
TAG='#cutpro #turma14depsicanalise #psicanalise @angelasirino'
def tt(t): return {'tiktok':{'title':t,'privacyLevel':'PUBLIC_TO_EVERYONE'}}
def ig(c): return {'instagram':{'caption':c,'shareToFeed':True}}
def yt(t,d): return {'youtube':{'title':t,'description':d,'categoryId':'22','privacyStatus':'public','madeForKids':False}}
N=[('01','140067988459626496','2027-01-02T00:26:00.000Z','127550172686843904','Perdeu a filha e, um ano depois, veio o primeiro de três milagres 🙏','Qual foi o milagre da sua vida?','Três milagres depois da perda 🙏 #shorts','JesusCopy'),
 ('02','140430307819651072','2027-01-02T23:49:00.000Z','127554158148059136','Perdoar a enfermeira foi fácil. Difícil foi perdoar Deus 💔','Quem foi mais difícil de você perdoar?','O perdão mais difícil 💔 #shorts','JesusCopy'),
 ('03','140792970009518080','2027-01-03T21:44:00.000Z','127550175106957312','Uma pergunta no chão da praça curou a dor de uma mãe 🕊️','Que frase já mudou a sua vida?','A pergunta que curou uma mãe 🕊️ #shorts','JesusCopy'),
 ('04','141155153390206976','2027-01-04T22:13:00.000Z','127550657938460672','Solteira, ela servia nos encontros de casais só pra aprender sobre casamento 💍','O que você já faz hoje pelo relacionamento que quer ter?','Ela se preparou antes de casar 💍 #shorts','IANG TV')]
for D,pid,s,e,g,q,ytt,can in N:
    p=r('GET','/posts/'+pid);p=p.get('post',p)
    for it in p['items']:
        if it.get('status') in ('pending','rendering','scheduled','ready',None): r('DELETE',f"/posts/{pid}/items/{it['id']}")
        else: print('item nao pendente',pid,it.get('status'))
    T=[(MPT,tt(f'{g} {q} 👇 {TAG} #mente #autoconhecimento')),(MPI,ig(f'{g}\n\n{q} 👇\n\n🎙️ {can} • Angela Sirino\n{TAG} #mente #autoconhecimento')),(MPY,yt(ytt,f'{q} 👇 Créditos: {can} (Angela Sirino). {TAG} #mente #autoconhecimento'))]
    for k in range(5):
        try:
            q2=r('POST','/posts',{'scheduled_at':s,'videos':[{'edit_id':e,'targets':[{'connection_id':c,'metadata':m} for c,m in T]}]});npid=(q2.get('post') or q2).get('id');break
        except Exception as x: print('retry',x);time.sleep(15)
    print('ok',D,s,e,npid)
    P=json.load(open(f'posts{D}.json'));P=[x for x in P if not (x[0]==s and any(t[0]==MPI for t in x[2]))];P.append([s,e,T]);json.dump(P,open(f'posts{D}.json','w'),ensure_ascii=False)
    C=json.load(open(f'criados{D}.json'));C=[c for c in C if c[2]!=pid];C.append([s,e,npid]);json.dump(C,open(f'criados{D}.json','w'))
