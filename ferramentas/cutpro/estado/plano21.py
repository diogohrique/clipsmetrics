import json,datetime as _dt
H={(c,g,f):x for c,g,f,x in json.load(open('horarios21.json'))}
def iso(m): return (_dt.datetime(2026,12,21)+_dt.timedelta(minutes=m+180)).strftime('%Y-%m-%dT%H:%M:00.000Z')
CCT,CCY,CCI='123052674177957888','123052937504751616','123052778268004352'
FMT,FMI,FMY='123142841324666880','123143869264691200','123142800484728832'
MHI,MHY='123143573926973440','123142522683392000'
def tt(t): return {'tiktok':{'title':t,'privacyLevel':'PUBLIC_TO_EVERYONE'}}
def ig(c): return {'instagram':{'caption':c,'shareToFeed':True}}
def yt(t,d,cat): return {'youtube':{'title':t,'description':d,'categoryId':cat,'privacyStatus':'public','madeForKids':False}}
CCH='#casosdecrime #crime #investigacao #truecrime'
P=[]
for f,e,n,txt,q,ytt in [
 ('M','127286721011916801',16,'Cícero persegue o casal de moto até a delegacia e atira pelas costas','Você acha que ele planejou tudo?','A emboscada | Caso Filho Herói Parte 16 #shorts'),
 ('T','127286721016111104',17,'sozinho, Leandro vai atrás de Cícero e o vizinho conta que ele fugiu de mochila','Você teria coragem de ir sozinho?','A fuga de mochila | Caso Filho Herói Parte 17 #shorts'),
 ('N','127286721024499712',18,'Leandro corria 7 km por dia só para passar na frente da casa do assassino do pai','Você faria o mesmo no lugar dele?','Os 7 km por dia | Caso Filho Herói Parte 18 #shorts')]:
    P.append((iso(H[('CC','TT',f)]),e,[(CCT,tt(f'Caso Filho Herói Parte {n}: {txt} 📁 {q} Comenta 1 pra sim, 2 pra não {CCH}')),(CCY,yt(ytt,f'{q} Créditos: Investigação Criminal. #casosdecrime #crime #truecrime','25'))]))
for f,e,n,txt,q in [('M','127286720990945280',13,'Preso na viatura, Cícero liga para a ex e ameaça: cala a boca ou eu vou atrás','Você acha que ele cumpriria a ameaça?'),
 ('T','127286720999333888',14,'Cícero não aceitou o fim do namoro e culpou Elder pela separação','Você vê ciúme por trás disso?'),
 ('N','127286721011916800',15,'O especialista explica como foi o ataque no bar que começou tudo','Você sabia que começou assim?')]:
    P.append((iso(H[('CC','IG',f)]),e,[(CCI,ig(f'Caso Filho Herói | Parte {n} 📁\n{txt}\n\n{q} Comenta 1 pra sim, 2 pra não 👇\n\n🎥 Investigação Criminal\n#casosdecrime #crime #investigacao'))]))
CH='#congo #africa #natureza #viagem #cortes'
for f,e,n,txt,q in [('M','126024601536438272',5,'o gorila de Grauer passa dos 200 quilos e só vive no Congo','Você sabia que existia um gorila desse tamanho?'),
 ('T','126024601544826880',6,'o mesmo gorila vive da selva quente até a floresta gelada a 2500 metros','Você imaginava gorila no frio?'),
 ('N','126024601549021184',7,'é a altitude que decide como os gorilas vivem em grupo','Você sabia disso?')]:
    P.append((iso(H[('FM','TTIG',f)]),e,[(FMT,tt(f'Congo Parte {n}: {txt} 🇨🇩 {q} Comenta 1 pra sim, 2 pra não {CH}')),(FMI,ig(f'Congo | Parte {n} 🇨🇩\n{txt[0].upper()+txt[1:]}\n\n{q} Comenta 1 pra sim, 2 pra não 👇\n\n🎥 Reino Selvagem\n{CH}'))]))
P.append((iso(H[('FM','YT','T')]),'127332187510542336',[(FMY,yt('A Islândia não tem exército e só 140 pessoas presas 🇮🇸 #shorts','Você moraria num país assim? Comenta 1 pra sim, 2 pra não Créditos: Via Infinda. #viagem #curiosidades #shorts','19'))]))
P.append((iso(H[('FM','YT','N')]),'127103694034046976',[(FMY,yt('Esse mausoléu de quase 1 bilhão de dólares proíbe câmera na Coreia do Norte 🇰🇵 #shorts','Você entraria nesse lugar? Comenta 1 pra sim, 2 pra não Créditos: Estevam Pelo Mundo. #viagem #curiosidades #shorts','19'))]))
for f,e,n,txt,ytt,q in [('M','127120376190341120',16,'O chefe de polícia de Raccoon City era corrupto, e a resenha sobre ele rende','O delegado corrupto 👮','Você lembrava dele?'),
 ('T','127120376194535424',17,'William Birkin ficou tão obcecado pelo G-vírus que esqueceu a própria família','O cientista que esqueceu a família 🧪','Você acha que valeu a pena pra ele?'),
 ('N','127120376198729728',18,'Mister X persegue o jogador o jogo inteiro de sobretudo e chapéu','O perseguidor de chapéu 🎩','O Mister X te dava medo?')]:
    P.append((iso(H[('MH','IGYT',f)]),e,[(MHI,ig(f'Saga Resident Evil | Parte {n} 🧟\n{txt}\n\n{q} Comenta 1 pra sim, 2 pra não 👇\n\n🎥 PeeWee\n#residentevil #games #cortes')),(MHY,yt(f'{ytt} | Resident Evil Parte {n} #shorts',f'{q} Créditos: PeeWee. #residentevil #games','20'))]))
json.dump(P,open('posts21.json','w'),ensure_ascii=False)
us=set(json.load(open('usados.json')))
for s,e,t in P: print(s,e,'USADO' if e in us else '')
