import json,datetime as _dt
H={(c,g,f):x for c,g,f,x in json.load(open('horarios20.json'))}
def iso(m): return (_dt.datetime(2026,12,20)+_dt.timedelta(minutes=m+180)).strftime('%Y-%m-%dT%H:%M:00.000Z')
CCT,CCY,CCI='123052674177957888','123052937504751616','123052778268004352'
FMT,FMI,FMY='123142841324666880','123143869264691200','123142800484728832'
MHI,MHY='123143573926973440','123142522683392000'
def tt(t): return {'tiktok':{'title':t,'privacyLevel':'PUBLIC_TO_EVERYONE'}}
def ig(c): return {'instagram':{'caption':c,'shareToFeed':True}}
def yt(t,d,cat): return {'youtube':{'title':t,'description':d,'categoryId':cat,'privacyStatus':'public','madeForKids':False}}
CCH='#casosdecrime #crime #investigacao #truecrime'
P=[]
for f,e,n,txt,q,ytt in [
 ('M','127286720990945280',13,'preso na viatura, Cícero liga para a ex e ameaça: cala a boca ou eu vou atrás','Você acha que ele cumpriria a ameaça?','A ligação da viatura | Caso Filho Herói Parte 13 #shorts'),
 ('T','127286720999333888',14,'Cícero não aceitou o fim do namoro e culpou Elder pela separação','Você vê ciúme por trás disso?','O motivo | Caso Filho Herói Parte 14 #shorts'),
 ('N','127286721011916800',15,'o especialista explica como foi o ataque no bar que começou tudo','Você sabia que começou assim?','O ataque no bar | Caso Filho Herói Parte 15 #shorts')]:
    P.append((iso(H[('CC','TT',f)]),e,[(CCT,tt(f'Caso Filho Herói Parte {n}: {txt} 📁 {q} Comenta 1 pra sim, 2 pra não {CCH}')),(CCY,yt(ytt,f'{q} Créditos: Investigação Criminal. #casosdecrime #crime #truecrime','25'))]))
for f,e,n,txt,q in [('M','127286720961585152',10,'No bar, Cícero vê a ex com Elder e parte pra cima dele com um capacete','Você imaginava que começou assim?'),
 ('T','127286720965779456',11,'Uma ligação tira Elder de casa de madrugada, e Cícero já estava esperando','Você atenderia essa ligação?'),
 ('N','127286720982556672',12,'Cícero foge e abandona Elder ao ver a viatura da PM chegando','Você acha que ele seria pego?')]:
    P.append((iso(H[('CC','IG',f)]),e,[(CCI,ig(f'Caso Filho Herói | Parte {n} 📁\n{txt}\n\n{q} Comenta 1 pra sim, 2 pra não 👇\n\n🎥 Investigação Criminal\n#casosdecrime #crime #investigacao'))]))
CH='#congo #africa #natureza #viagem #cortes'
for f,e,n,txt,q in [('M','126024601511272448',2,'esse peixe do Congo morre de um jeito que ninguém consegue explicar','Você já tinha ouvido falar disso?'),
 ('T','126024601523855360',3,'o rio Congo cruza a linha do Equador duas vezes e nunca seca','Você sabia disso?'),
 ('N','126024601528049664',4,'as árvores de 50 metros criam uma penumbra que só existe no Congo','Você entraria nessa floresta?')]:
    P.append((iso(H[('FM','TTIG',f)]),e,[(FMT,tt(f'Congo Parte {n}: {txt} 🇨🇩 {q} Comenta 1 pra sim, 2 pra não {CH}')),(FMI,ig(f'Congo | Parte {n} 🇨🇩\n{txt[0].upper()+txt[1:]}\n\n{q} Comenta 1 pra sim, 2 pra não 👇\n\n🎥 Reino Selvagem\n{CH}'))]))
P.append((iso(H[('FM','YT','T')]),'128513936630349824',[(FMY,yt('Na Lapônia, todo bebê ganha uma xícara de madeira pra vida toda 🇫🇮 #shorts','Você conhecia essa tradição? Comenta 1 pra sim, 2 pra não Créditos: Estevam Pelo Mundo. #viagem #curiosidades #shorts','19'))]))
P.append((iso(H[('FM','YT','N')]),'127211436979650560',[(FMY,yt('Numa cidade quase vazia do Japão, essa senhora ainda mantém o café aberto 🇯🇵 #shorts','Você visitaria esse café? Comenta 1 pra sim, 2 pra não Créditos: Lucas Bigodinho. #viagem #curiosidades #shorts','19'))]))
for f,e,n,txt,ytt,q in [('M','127120376169369600',13,'Resident Evil popularizou os zumbis e abriu caminho para The Walking Dead','Os zumbis antes de Walking Dead 🧟','Você sabia dessa ligação?'),
 ('T','127120376177758208',14,'Leon chega atrasado no primeiro dia de trabalho e sobrevive a Raccoon City','O pior primeiro dia 👮','Você lembra do Leon novato?'),
 ('N','127120376181952512',15,'Birkin cria o G-vírus e espalha a epidemia em Raccoon City','O G-vírus ☣️','Você jogou o RE2?')]:
    P.append((iso(H[('MH','IGYT',f)]),e,[(MHI,ig(f'Saga Resident Evil | Parte {n} 🧟\n{txt}\n\n{q} Comenta 1 pra sim, 2 pra não 👇\n\n🎥 PeeWee\n#residentevil #games #cortes')),(MHY,yt(f'{ytt} | Resident Evil Parte {n} #shorts',f'{q} Créditos: PeeWee. #residentevil #games','20'))]))
json.dump(P,open('posts20.json','w'),ensure_ascii=False)
us=set(json.load(open('usados.json')))
for s,e,t in P: print(s,e,'USADO' if e in us else '')
