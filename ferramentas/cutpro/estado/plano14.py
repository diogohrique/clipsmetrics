import json
H={(c,r,f):m for c,r,f,m in json.load(open('horarios14.json'))}
import datetime as _dt
def iso(m): return (_dt.datetime(2026,12,14,0,0)+_dt.timedelta(minutes=m+180)).strftime('%Y-%m-%dT%H:%M:00.000Z')
CCT,CCY,CCI='123052674177957888','123052937504751616','123052778268004352'
FMT,FMI,FMY='123142841324666880','123143869264691200','123142800484728832'
MHI,MHY='123143573926973440','123142522683392000'
def tt(t): return {'tiktok':{'title':t,'privacyLevel':'PUBLIC_TO_EVERYONE'}}
def ig(c): return {'instagram':{'caption':c,'shareToFeed':True}}
def yt(t,d,cat): return {'youtube':{'title':t,'description':d,'categoryId':cat,'privacyStatus':'public','madeForKids':False}}
CCH='#casosdecrime #crime #investigacao #truecrime'
posts=[]
# CC TikTok+YouTube P7-9
for f,eid,parte,txt,q,ytt in [
 ('M','127316252686950400',7,'a filha conta que o pai sempre dizia que a esposa estava envolvida no crime','Você acreditaria nele?','O pai já sabia | Caso Esposa Perversa Parte 7 #shorts'),
 ('T','127316252712116224',8,'a vizinha ouve a esposa gritando ao telefone que três encapuzados mataram o marido','Você acreditaria nessa versão?','O grito ao telefone | Caso Esposa Perversa Parte 8 #shorts'),
 ('N','127316252733087744',9,'o suspeito pergunta à vizinha se a câmera de segurança funciona','Você desconfiaria?','A pergunta da câmera | Caso Esposa Perversa Parte 9 #shorts')]:
    posts.append((iso(H[('CC','TT',f)]),eid,[(CCT,tt(f'Caso Esposa Perversa Parte {parte}: {txt} 📁 {q} Comenta 1 pra sim, 2 pra não {CCH}')),
                                          (CCY,yt(ytt,f'{q} Créditos: Investigação Criminal. #casosdecrime #crime #truecrime','25'))]))
# CC Instagram P4-6
for f,eid,parte,txt,q in [('M','127316252787613696',4,'A irmã joga água na cara da esposa que ria no velório','Você teria feito o mesmo?'),
 ('T','127316252796002304',5,'A esposa tentou tirar selfie com o marido no caixão','Dá pra acreditar nisso?'),
 ('N','127316252741476352',6,'Logo depois do crime, a esposa aparece toda arrumada','Você desconfiaria?')]:
    posts.append((iso(H[('CC','IG',f)]),eid,[(CCI,ig(f'Caso Esposa Perversa | Parte {parte} 📁\n{txt}\n\n{q} Comenta 1 pra sim, 2 pra não 👇\n\n🎥 Investigação Criminal\n#casosdecrime #crime #investigacao'))]))
# FM TikTok+IG P44-46
FMH='#turcomenistao #viagem #curiosidades #cortes'
for f,eid,parte,txt,q in [('M','127316844008308736',44,'o centro de Ashgabat esconde a pobreza do resto do país','Você visitaria mesmo assim?'),
 ('T','127316844016697344',45,"o que significa 'stão' no nome dos países da Ásia Central",'Você sabia disso?'),
 ('N','127316844020891648',46,'uma cidade no meio do deserto coberta de árvores plantadas','Você moraria no deserto?')]:
    posts.append((iso(H[('FM','TTIG',f)]),eid,[(FMT,tt(f'Turcomenistão Parte {parte}: {txt} 🇹🇲 {q} Comenta 1 pra sim, 2 pra não {FMH}')),
        (FMI,ig(f'Turcomenistão | Parte {parte} 🇹🇲\n{txt}\n\n{q} Comenta 1 pra sim, 2 pra não 👇\n\n🎥 Vou sem volta\n{FMH}'))]))
# FM YouTube avulsos
posts.append((iso(H[('FM','YT','T')]),'127138603729555456',[(FMY,yt('8 pessoas dividem uma cama de solteiro na Somália 🇸🇴 #shorts','Você imaginava isso? Comenta 1 pra sim, 2 pra não Créditos: Adilson está aqui. #viagem #curiosidades #shorts','19'))]))
posts.append((iso(H[('FM','YT','N')]),'127150383113568256',[(FMY,yt('A ponte caiu e isolou uma aldeia inteira na Rússia 🇷🇺 #shorts','Você moraria num lugar assim? Comenta 1 pra sim, 2 pra não Créditos: Adilson está aqui. #viagem #curiosidades #shorts','19'))]))
# MH P28-30
for f,eid,parte,txt,ytt in [('M','127106317361479680',28,'Atreus tem outro nome: Loki, o deus da mitologia','Atreus é Loki 🤯'),
 ('T','127106317369868288',29,'Thor vem vingar os filhos e o Fimbulwinter anuncia o Ragnarok','Thor está vindo ⚡'),
 ('N','127106317374062592',30,'God of War vendeu milhões no PS4 e reinventou Kratos','O sucesso no PS4 🎮')]:
    posts.append((iso(H[('MH','IGYT',f)]),eid,[(MHI,ig(f'Saga God of War | Parte {parte} ⚔️\n{txt}\n\nVocê conhecia essa parte? Comenta 1 pra sim, 2 pra não 👇\n\n🎥 PeeWee\n#godofwar #kratos #games #cortes')),
        (MHY,yt(f'{ytt} | God of War Parte {parte} #shorts','Você conhecia essa parte? Créditos: PeeWee. #godofwar #kratos #games','20'))]))
json.dump(posts,open('posts14.json','w'),ensure_ascii=False)
us=set(json.load(open('usados.json')))
for s,e,t in posts: print(s,e,'JA USADO' if e in us and not t[0][0]=='123052778268004352' else '', t[0][1].get('tiktok',t[0][1].get('instagram',t[0][1].get('youtube')))
      .get('title') or t[0][1].get('instagram',{}).get('caption','')[:60].replace('\n',' '))
