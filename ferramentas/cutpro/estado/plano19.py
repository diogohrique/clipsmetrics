import json,datetime as _dt
H={(c,g,f):x for c,g,f,x in json.load(open('horarios19.json'))}
def iso(m): return (_dt.datetime(2026,12,19)+_dt.timedelta(minutes=m+180)).strftime('%Y-%m-%dT%H:%M:00.000Z')
CCT,CCY,CCI='123052674177957888','123052937504751616','123052778268004352'
FMT,FMI,FMY='123142841324666880','123143869264691200','123142800484728832'
MHI,MHY='123143573926973440','123142522683392000'
def tt(t): return {'tiktok':{'title':t,'privacyLevel':'PUBLIC_TO_EVERYONE'}}
def ig(c): return {'instagram':{'caption':c,'shareToFeed':True}}
def yt(t,d,cat): return {'youtube':{'title':t,'description':d,'categoryId':cat,'privacyStatus':'public','madeForKids':False}}
CCH='#casosdecrime #crime #investigacao #truecrime'
P=[]
for f,e,n,txt,q,ytt in [
 ('M','127286720961585152',10,'no bar, Cícero vê a ex com Elder e parte pra cima dele com um capacete','Você imaginava que começou assim?','A briga no bar | Caso Filho Herói Parte 10 #shorts'),
 ('T','127286720965779456',11,'uma ligação tira Elder de casa de madrugada, e Cícero já estava esperando','Você atenderia essa ligação?','A ligação da madrugada | Caso Filho Herói Parte 11 #shorts'),
 ('N','127286720982556672',12,'Cícero foge e abandona Elder ao ver a viatura da PM chegando','Você acha que ele seria pego?','A fuga | Caso Filho Herói Parte 12 #shorts')]:
    P.append((iso(H[('CC','TT',f)]),e,[(CCT,tt(f'Caso Filho Herói Parte {n}: {txt} 📁 {q} Comenta 1 pra sim, 2 pra não {CCH}')),(CCY,yt(ytt,f'{q} Créditos: Investigação Criminal. #casosdecrime #crime #truecrime','25'))]))
for f,e,n,txt,q in [('M','127286720940613632',7,'Na porta da delegacia, o filho encontra as marcas deixadas pelo pai ferido','Você teria forças pra ver isso?'),
 ('T','127286720944807936',8,'O filho avisa os amigos do pai e alguns acham que é brincadeira','Você acreditaria na hora?'),
 ('N','127286720953196544',9,'O filho passa a madrugada inteira abraçado ao pai no velório','Você faria o mesmo?')]:
    P.append((iso(H[('CC','IG',f)]),e,[(CCI,ig(f'Caso Filho Herói | Parte {n} 📁\n{txt}\n\n{q} Comenta 1 pra sim, 2 pra não 👇\n\n🎥 Investigação Criminal\n#casosdecrime #crime #investigacao'))]))
CH='#colombia #bogota #viagem #cortes'
for f,e,n,txt,q in [('M','127271839847813120',23,'o teleférico cortou de 2 horas para 15 minutos a subida até a favela','Você andaria nele?'),
 ('T','127271839852007424',24,'o brasileiro se surpreende com a vida real na favela de Bogotá','Você esperava isso?')]:
    P.append((iso(H[('FM','TTIG',f)]),e,[(FMT,tt(f'Colômbia Parte {n}: {txt} 🇨🇴 {q} Comenta 1 pra sim, 2 pra não {CH}')),(FMI,ig(f'Colômbia | Parte {n} 🇨🇴\n{txt}\n\n{q} Comenta 1 pra sim, 2 pra não 👇\n\n🎥 Aldinho\n{CH}'))]))
P.append((iso(H[('FM','YT','T')]),'127332262387257344',[(FMY,yt('Os macacos de Gibraltar assustaram até Churchill 🇬🇮 #shorts','Você conhecia essa lenda? Comenta 1 pra sim, 2 pra não Créditos: Bello Mundo. #viagem #curiosidades #shorts','19'))]))
P.append((iso(H[('FM','YT','N')]),'127121562951884800',[(FMY,yt('Essa casa cor-de-rosa na Suíça esconde armamento de guerra 🇨🇭 #shorts','Você imaginava isso? Comenta 1 pra sim, 2 pra não Créditos: Via Infinda. #viagem #curiosidades #shorts','19'))]))
for f,e,n,txt,ytt,q in [('M','127120376156786688',10,'A mansão de Resident Evil tem zumbi, planta gigante e até tubarão','A mansão mais louca 🦈','Você lembrava do tubarão?'),
 ('T','127120376165175296',11,'Wesker é agente duplo e chantageia Barry ameaçando a família dele','A traição do Wesker 🕶️','Você confiava no Wesker?'),
 ('N','127120376165175297',12,'O piloto medroso volta no final e vira herói','A volta do piloto 🚁','Você lembra desse final?')]:
    P.append((iso(H[('MH','IGYT',f)]),e,[(MHI,ig(f'Saga Resident Evil | Parte {n} 🧟\n{txt}\n\n{q} Comenta 1 pra sim, 2 pra não 👇\n\n🎥 PeeWee\n#residentevil #games #cortes')),(MHY,yt(f'{ytt} | Resident Evil Parte {n} #shorts',f'{q} Créditos: PeeWee. #residentevil #games','20'))]))
json.dump(P,open('posts19.json','w'),ensure_ascii=False)
us=set(json.load(open('usados.json')))
for s,e,t in P: print(s,e,'USADO' if e in us else '')
