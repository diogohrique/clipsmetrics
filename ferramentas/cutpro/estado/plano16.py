import json,datetime as _dt
H={(c,g,f):x for c,g,f,x in json.load(open('horarios16.json'))}
def iso(m): return (_dt.datetime(2026,12,16)+_dt.timedelta(minutes=m+180)).strftime('%Y-%m-%dT%H:%M:00.000Z')
CCT,CCY,CCI='123052674177957888','123052937504751616','123052778268004352'
FMT,FMI,FMY='123142841324666880','123143869264691200','123142800484728832'
MHI,MHY='123143573926973440','123142522683392000'
def tt(t): return {'tiktok':{'title':t,'privacyLevel':'PUBLIC_TO_EVERYONE'}}
def ig(c): return {'instagram':{'caption':c,'shareToFeed':True}}
def yt(t,d,cat): return {'youtube':{'title':t,'description':d,'categoryId':cat,'privacyStatus':'public','madeForKids':False}}
CCH='#casosdecrime #crime #investigacao #truecrime'
P=[]
for f,e,n,txt,q,ytt in [
 ('M','127286720890281984',1,'Elder é agredido com um capacete num bar e morto a tiros horas depois','Você acha que o assassino seria pego?','O crime que mudou tudo | Caso Filho Herói Parte 1 #shorts'),
 ('T','127286720898670592',2,'no velório, o filho de 16 anos promete ao pai no caixão que vai encontrar o assassino','Você faria essa promessa?','A promessa no caixão | Caso Filho Herói Parte 2 #shorts'),
 ('N','127286720907059200',3,'a mãe diz que o pai caiu de moto, mas o filho desconfia e arranca a verdade','Você desconfiaria também?','A mentira da mãe | Caso Filho Herói Parte 3 #shorts')]:
    P.append((iso(H[('CC','TT',f)]),e,[(CCT,tt(f'Caso Filho Herói Parte {n}: {txt} 📁 {q} Comenta 1 pra sim, 2 pra não {CCH}')),(CCY,yt(ytt,f'{q} Créditos: Investigação Criminal. #casosdecrime #crime #truecrime','25'))]))
for f,e,n,txt,q in [('M','127316252791808000',10,'Pessoas armadas vigiavam o velório do outro lado da rua','Você ficaria nesse velório?'),
 ('T','127316257132912640',11,'Ela fez o pai casar escondido e apareceu grávida do nada','Isso foi golpe?'),
 ('N','127316257145495552',12,'A esposa admite que planejou a morte do marido um mês antes','Você esperava essa confissão?')]:
    P.append((iso(H[('CC','IG',f)]),e,[(CCI,ig(f'Caso Esposa Perversa | Parte {n} 📁\n{txt}\n\n{q} Comenta 1 pra sim, 2 pra não 👇\n\n🎥 Investigação Criminal\n#casosdecrime #crime #investigacao'))]))
CH='#colombia #bogota #viagem #cortes'
for f,e,n,txt,q in [('M','127271836504952832',14,'o centro da Ciudad Bolívar surpreende pela organização','Você esperava isso de uma favela?'),
 ('T','127271836517535744',15,'a 3 mil metros de altitude, o brasileiro passa mal no alto da favela','Você aguentaria essa altitude?'),
 ('N','127271836534312960',16,'no topo da Ciudad Bolívar, terrenos estão sendo vendidos e a favela não para de crescer','Você compraria um lote ali?')]:
    P.append((iso(H[('FM','TTIG',f)]),e,[(FMT,tt(f'Colômbia Parte {n}: {txt} 🇨🇴 {q} Comenta 1 pra sim, 2 pra não {CH}')),(FMI,ig(f'Colômbia | Parte {n} 🇨🇴\n{txt}\n\n{q} Comenta 1 pra sim, 2 pra não 👇\n\n🎥 Aldinho\n{CH}'))]))
P.append((iso(H[('FM','YT','T')]),'127211430423953408',[(FMY,yt('Cidade do Japão perdeu 95% da população e vende o melão mais caro do mundo 🇯🇵 #shorts','Você moraria lá? Comenta 1 pra sim, 2 pra não Créditos: Lucas Bigodinho. #viagem #curiosidades #shorts','19'))]))
P.append((iso(H[('FM','YT','N')]),'127332190262005760',[(FMY,yt('O tubarão fermentado da Islândia tem gosto de produto de limpeza 🇮🇸 #shorts','Você provaria? Comenta 1 pra sim, 2 pra não Créditos: Via Infinda. #viagem #curiosidades #shorts','19'))]))
for f,e,n,txt,ytt,q in [('M','127120376060317696',1,'Tudo começa com um vírus descoberto por três cientistas nos anos 60','O vírus que começou tudo 🧪','Você conhecia essa origem?'),
 ('T','127120376068706304',2,'A Umbrella era só fachada para fabricar armas biológicas','A verdade sobre a Umbrella ☣️','Você sabia disso?'),
 ('N','127120376072900608',3,'A mansão de Raccoon City escondia um laboratório subterrâneo','O segredo da mansão 🏚️','Você entraria nessa mansão?')]:
    P.append((iso(H[('MH','IGYT',f)]),e,[(MHI,ig(f'Saga Resident Evil | Parte {n} 🧟\n{txt}\n\n{q} Comenta 1 pra sim, 2 pra não 👇\n\n🎥 PeeWee\n#residentevil #games #cortes')),(MHY,yt(f'{ytt} | Resident Evil Parte {n} #shorts',f'{q} Créditos: PeeWee. #residentevil #games','20'))]))
json.dump(P,open('posts16.json','w'),ensure_ascii=False)
us=set(json.load(open('usados.json')))
for s,e,t in P: print(s,e,'USADO' if e in us else '')
