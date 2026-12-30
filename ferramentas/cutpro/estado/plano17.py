import json,datetime as _dt
H={(c,g,f):x for c,g,f,x in json.load(open('horarios17.json'))}
def iso(m): return (_dt.datetime(2026,12,17)+_dt.timedelta(minutes=m+180)).strftime('%Y-%m-%dT%H:%M:00.000Z')
CCT,CCY,CCI='123052674177957888','123052937504751616','123052778268004352'
FMT,FMI,FMY='123142841324666880','123143869264691200','123142800484728832'
MHI,MHY='123143573926973440','123142522683392000'
def tt(t): return {'tiktok':{'title':t,'privacyLevel':'PUBLIC_TO_EVERYONE'}}
def ig(c): return {'instagram':{'caption':c,'shareToFeed':True}}
def yt(t,d,cat): return {'youtube':{'title':t,'description':d,'categoryId':cat,'privacyStatus':'public','madeForKids':False}}
CCH='#casosdecrime #crime #investigacao #truecrime'
P=[]
for f,e,n,txt,q,ytt in [
 ('M','127286720915447808',4,'ao saber da morte do pai, o filho não consegue chorar nem sentir raiva','Você reagiria assim?','O choque | Caso Filho Herói Parte 4 #shorts'),
 ('T','127286720923836416',5,'o filho pula a janela e corre 3 km atrás do carro que levava o corpo do pai','Você faria o mesmo?','A corrida atrás do pai | Caso Filho Herói Parte 5 #shorts'),
 ('N','127286720928030720',6,'a avó conta a verdade: o pai não caiu de moto, foi assassinado','Você contaria a verdade?','A verdade da avó | Caso Filho Herói Parte 6 #shorts')]:
    P.append((iso(H[('CC','TT',f)]),e,[(CCT,tt(f'Caso Filho Herói Parte {n}: {txt} 📁 {q} Comenta 1 pra sim, 2 pra não {CCH}')),(CCY,yt(ytt,f'{q} Créditos: Investigação Criminal. #casosdecrime #crime #truecrime','25'))]))
for f,e,n,txt,q in [('M','127286720890281984',1,'Elder é agredido com um capacete num bar e morto a tiros horas depois','Você acha que o assassino seria pego?'),
 ('T','127286720898670592',2,'No velório, o filho de 16 anos promete ao pai no caixão que vai encontrar o assassino','Você faria essa promessa?'),
 ('N','127286720907059200',3,'A mãe diz que o pai caiu de moto, mas o filho desconfia e arranca a verdade','Você desconfiaria também?')]:
    P.append((iso(H[('CC','IG',f)]),e,[(CCI,ig(f'Caso Filho Herói | Parte {n} 📁\n{txt}\n\n{q} Comenta 1 pra sim, 2 pra não 👇\n\n🎥 Investigação Criminal\n#casosdecrime #crime #investigacao'))]))
CH='#colombia #bogota #viagem #cortes'
for f,e,n,txt,q in [('M','127271836576256000',17,'no alto da favela de Bogotá tem cavalos, crianças brincando e futebol','Você esperava isso?'),
 ('T','127271836588838912',18,'o brasileiro encontra o contrário do que esperava na Ciudad Bolívar','Você mudaria de opinião?'),
 ('N','127271836605616128',19,'os colombianos elegem o recheio favorito da empanada','Você provaria?')]:
    P.append((iso(H[('FM','TTIG',f)]),e,[(FMT,tt(f'Colômbia Parte {n}: {txt} 🇨🇴 {q} Comenta 1 pra sim, 2 pra não {CH}')),(FMI,ig(f'Colômbia | Parte {n} 🇨🇴\n{txt}\n\n{q} Comenta 1 pra sim, 2 pra não 👇\n\n🎥 Aldinho\n{CH}'))]))
P.append((iso(H[('FM','YT','T')]),'127103694067601408',[(FMY,yt('A viagem à Coreia do Norte terminou com uma lição sobre liberdade 🇰🇵 #shorts','Você iria pra Coreia do Norte? Comenta 1 pra sim, 2 pra não Créditos: Estevam Pelo Mundo. #viagem #curiosidades #shorts','19'))]))
P.append((iso(H[('FM','YT','N')]),'123165742111260673',[(FMY,yt('Papai Noel recebe 500 mil cartas por ano e responde todas 🎅 #shorts','Você já mandou carta pro Papai Noel? Comenta 1 pra sim, 2 pra não Créditos: Estevam Pelo Mundo. #viagem #curiosidades #shorts','19'))]))
for f,e,n,txt,ytt,q in [('M','127120376077094912',4,'James Marcus enlouquece e Spencer manda matar o próprio sócio','A traição na Umbrella 🔪','Você conhecia essa parte?'),
 ('T','127120376085483520',5,'Resident Evil Zero se passa 10 anos depois da morte de Marcus','Onde tudo começa 🚆','Você jogou o Zero?'),
 ('N','127120376140009472',6,'A equipe STARS cai de helicóptero na floresta de Arklay','A queda da STARS 🚁','Você lembra dessa cena?')]:
    P.append((iso(H[('MH','IGYT',f)]),e,[(MHI,ig(f'Saga Resident Evil | Parte {n} 🧟\n{txt}\n\n{q} Comenta 1 pra sim, 2 pra não 👇\n\n🎥 PeeWee\n#residentevil #games #cortes')),(MHY,yt(f'{ytt} | Resident Evil Parte {n} #shorts',f'{q} Créditos: PeeWee. #residentevil #games','20'))]))
json.dump(P,open('posts17.json','w'),ensure_ascii=False)
us=set(json.load(open('usados.json')))
for s,e,t in P: print(s,e,'USADO' if e in us else '')
