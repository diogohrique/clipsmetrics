import json,datetime as _dt
H={(c,g,f):x for c,g,f,x in json.load(open('horarios18.json'))}
def iso(m): return (_dt.datetime(2026,12,18)+_dt.timedelta(minutes=m+180)).strftime('%Y-%m-%dT%H:%M:00.000Z')
CCT,CCY,CCI='123052674177957888','123052937504751616','123052778268004352'
FMT,FMI,FMY='123142841324666880','123143869264691200','123142800484728832'
MHI,MHY='123143573926973440','123142522683392000'
def tt(t): return {'tiktok':{'title':t,'privacyLevel':'PUBLIC_TO_EVERYONE'}}
def ig(c): return {'instagram':{'caption':c,'shareToFeed':True}}
def yt(t,d,cat): return {'youtube':{'title':t,'description':d,'categoryId':cat,'privacyStatus':'public','madeForKids':False}}
CCH='#casosdecrime #crime #investigacao #truecrime'
P=[]
for f,e,n,txt,q,ytt in [
 ('M','127286720940613632',7,'na porta da delegacia, o filho encontra as marcas deixadas pelo pai ferido','Você teria forças pra ver isso?','As marcas na delegacia | Caso Filho Herói Parte 7 #shorts'),
 ('T','127286720944807936',8,'o filho avisa os amigos do pai e alguns acham que é brincadeira','Você acreditaria na hora?','Ninguém acreditou | Caso Filho Herói Parte 8 #shorts'),
 ('N','127286720953196544',9,'o filho passa a madrugada inteira abraçado ao pai no velório','Você faria o mesmo?','A última madrugada | Caso Filho Herói Parte 9 #shorts')]:
    P.append((iso(H[('CC','TT',f)]),e,[(CCT,tt(f'Caso Filho Herói Parte {n}: {txt} 📁 {q} Comenta 1 pra sim, 2 pra não {CCH}')),(CCY,yt(ytt,f'{q} Créditos: Investigação Criminal. #casosdecrime #crime #truecrime','25'))]))
for f,e,n,txt,q in [('M','127286720915447808',4,'Ao saber da morte do pai, o filho não consegue chorar nem sentir raiva','Você reagiria assim?'),
 ('T','127286720923836416',5,'O filho pula a janela e corre 3 km atrás do carro que levava o corpo do pai','Você faria o mesmo?'),
 ('N','127286720928030720',6,'A avó conta a verdade: o pai não caiu de moto, foi assassinado','Você contaria a verdade?')]:
    P.append((iso(H[('CC','IG',f)]),e,[(CCI,ig(f'Caso Filho Herói | Parte {n} 📁\n{txt}\n\n{q} Comenta 1 pra sim, 2 pra não 👇\n\n🎥 Investigação Criminal\n#casosdecrime #crime #investigacao'))]))
CH='#colombia #bogota #viagem #cortes'
for f,e,n,txt,q in [('M','127271836651753472',20,'placas de venda mostram lotes irregulares no alto da comunidade de Bogotá','Você compraria um lote ali?'),
 ('T','127271839831035904',21,'a escola pública de Bogotá comparada com a do Brasil e a do Quênia','Você esperava isso?'),
 ('N','127271839839424512',22,'do alto dá pra ver Bogotá inteira e os teleféricos da comunidade','Você andaria nesse teleférico?')]:
    P.append((iso(H[('FM','TTIG',f)]),e,[(FMT,tt(f'Colômbia Parte {n}: {txt} 🇨🇴 {q} Comenta 1 pra sim, 2 pra não {CH}')),(FMI,ig(f'Colômbia | Parte {n} 🇨🇴\n{txt}\n\n{q} Comenta 1 pra sim, 2 pra não 👇\n\n🎥 Aldinho\n{CH}'))]))
P.append((iso(H[('FM','YT','T')]),'127138600692879360',[(FMY,yt('Na Somália, as explosões são tão frequentes que crianças ficam surdas 🇸🇴 #shorts','Você imaginava isso? Comenta 1 pra sim, 2 pra não Créditos: Adilson está aqui. #viagem #curiosidades #shorts','19'))]))
P.append((iso(H[('FM','YT','N')]),'127150385491738624',[(FMY,yt('Essa aldeia russa pede o conserto da ponte há 10 anos 🇷🇺 #shorts','Você moraria num lugar assim? Comenta 1 pra sim, 2 pra não Créditos: Adilson está aqui. #viagem #curiosidades #shorts','19'))]))
for f,e,n,txt,ytt,q in [('M','127120376144203776',7,'Rebecca Chambers encontra Billy Coen no trem tomado por zumbis','O trem dos zumbis 🚆','Você confiaria no Billy?'),
 ('T','127120376148398080',8,'Rebecca e Billy explodem o complexo de treinamento da Umbrella','A explosão do complexo 💥','Você lembra desse final?'),
 ('N','127120376152592384',9,'A equipe Alpha de Chris e Jill encontra cachorros zumbis na floresta','Os cachorros zumbis 🐕','Você levou susto nessa cena?')]:
    P.append((iso(H[('MH','IGYT',f)]),e,[(MHI,ig(f'Saga Resident Evil | Parte {n} 🧟\n{txt}\n\n{q} Comenta 1 pra sim, 2 pra não 👇\n\n🎥 PeeWee\n#residentevil #games #cortes')),(MHY,yt(f'{ytt} | Resident Evil Parte {n} #shorts',f'{q} Créditos: PeeWee. #residentevil #games','20'))]))
json.dump(P,open('posts18.json','w'),ensure_ascii=False)
us=set(json.load(open('usados.json')))
for s,e,t in P: print(s,e,'USADO' if e in us else '')
