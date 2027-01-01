import json,datetime as _dt
H={(c,g,f):x for c,g,f,x in json.load(open('horarios05.json'))}
def iso(m): return (_dt.datetime(2027,1,5)+_dt.timedelta(minutes=m+180)).strftime('%Y-%m-%dT%H:%M:00.000Z')
CCT,CCY,CCI='123052674177957888','123052937504751616','123052778268004352'
FMT,FMI,FMY='123142841324666880','123143869264691200','123142800484728832'
MHI,MHY='123143573926973440','123142522683392000'
MPT,MPI,MPY='122704531288621056','122705564513472512','122709920398835712'
CST,CSI='123142940415102976','123143323317305344'
def tt(t): return {'tiktok':{'title':t,'privacyLevel':'PUBLIC_TO_EVERYONE'}}
def tt(t): return {'tiktok':{'title':t,'privacyLevel':'PUBLIC_TO_EVERYONE'}}
def ig(c): return {'instagram':{'caption':c,'shareToFeed':True}}
def yt(t,d,cat): return {'youtube':{'title':t,'description':d,'categoryId':cat,'privacyStatus':'public','madeForKids':False}}
CCH='#casosdecrime #crime #investigacao #truecrime'
P=[]
CT=[('M','127333280328056832','O anel na cabine telefônica | Caso Shannon Melendi Parte 5 #shorts','Caso Shannon Melendi Parte 5: a ligação é rastreada até um telefone público a 32 km, e lá está o anel dela 📁 O que você acha que isso significa? 👇 '+CCH,'O que você acha que isso significa?'),
 ('T','127303808660938752','A reportagem que mudou a versão | Caso Clodimar Parte 5 #shorts','Caso Clodimar Parte 5: uma reportagem de 2021 contradiz a versão oficial sobre onde o menino morreu 📁 Você confia na versão oficial? 👇 '+CCH,'Você confia na versão oficial?'),
 ('N','127302280634048512','O som das 4h17 | Caso Idaho Parte 4 #shorts','Caso Idaho Parte 4: a câmera de um vizinho grava um som e um baque às 4h17 da madrugada 📁 O que você acha que a câmera registrou? 👇 '+CCH,'O que você acha que a câmera registrou?')]
for f,e,ytt,ttt,q in CT:
    P.append((iso(H[('CC','TT',f)]),e,[(CCT,tt(ttt)),(CCY,yt(ytt,f'{q} Créditos: Investigação Criminal. #casosdecrime #crime #truecrime','25'))]))
for f,e,cab,txt,q in [('M','127333280319668224','Caso Shannon Melendi | Parte 4 📁','No terceiro dia de buscas, um homem liga pra família e diz que está com ela','Você acha que ele falava a verdade?'),
 ('T','127303808656744448','Caso Clodimar | Parte 4 📁','A polícia diz que o menino caiu do jipe, mas o médico vê lesões que a queda não explica','Em quem você acreditaria?'),
 ('N','127302280625659904','Caso Idaho | Parte 3 📁','Dylan ouve barulhos no andar de cima e alguém dizendo que tem uma pessoa na casa','O que você faria no lugar dela?')]:
    P.append((iso(H[('CC','IG',f)]),e,[(CCI,ig(f'{cab}\n{txt}\n\n{q} 👇\n\n🎥 Investigação Criminal\n#casosdecrime #crime #investigacao'))]))
NK='#coreiadonorte #asia #lugaresproibidos #viagem #cortes';IS='#islandia #europa #natureza #viagem #cortes';AH='#amazonia #floresta #natureza #brasil #cortes'
for f,e,tx,ix in [('M','127103691349692416',f'Coreia do Norte Parte 1: ele acabou de chegar no país onde não existe internet 🇰🇵 Você aguentaria uma semana sem internet? 👇 {NK}',f'Coreia do Norte | Parte 1 🇰🇵\nEle acabou de chegar no país onde não existe internet\n\nVocê aguentaria uma semana sem internet? 👇\n\n🎥 Estevam Pelo Mundo\n{NK}'),
 ('T','127332187518930944',f'Islândia Parte 1: 7 dias no país de gelo e fogo, e esse lago é na verdade outra coisa 🇮🇸 Você iria pra lá? 👇 {IS}',f'Islândia | Parte 1 🇮🇸\n7 dias no país de gelo e fogo, e esse lago é na verdade outra coisa\n\nVocê iria pra lá? 👇\n\n🎥 Via Infinda\n{IS}'),
 ('N','140136751330684930',f'Amazônia Parte 2: por que a onça-pintada da Amazônia parece o leopardo da África 🐆 Você sabia dessa ligação? 👇 {AH}',f'Amazônia | Parte 2 🐆\nPor que a onça-pintada da Amazônia parece o leopardo da África\n\nVocê sabia dessa ligação? 👇\n\n🎥 NatureDocs - Brasil\n{AH}')]:
    P.append((iso(H[('FM','TTIG',f)]),e,[(FMT,tt(tx)),(FMI,ig(ix))]))
P.append((iso(1147),'127138597358407680',[(FMY,yt('Na Somália, o guia mostra onde a bomba explodiu 💥 #shorts','Você andaria por essa rua? 👇 Créditos: Adilson está aqui.\n\nSEGUE PRA MAIS LUGARES ASSIM 🌍\n#foradomapa #somalia #viagem #lugaresperigosos','19'))]))
for f,e,n,ytt,q in [('M','127123556127088640',34,'Um episódio custou 35 milhões 💸','Valeu cada centavo?'),
 ('T','127123556131282944',35,'A cura exigia o cérebro de Ellie 🧠','Você concorda com a Marlene?'),
 ('N','127123558379429888',36,'Joel se recusa a sacrificar Ellie 🔥','O Joel fez certo?')]:
    P.append((iso(H[('MH','IGYT',f)]),e,[(MHY,yt(f'{ytt} | The Last of Us Parte {n} #shorts',f'{q} Créditos: PeeWee. #thelastofus #games','20'))]))
P.append((iso(1272),'127123556097728512',[(MHI,ig('Saga The Last of Us | Parte 30 🍄\nJoel acorda e vai atrás de Ellie\n\nVocê faria o mesmo que o Joel? 👇\n\n🎥 PeeWee\n#thelastofus #games #cortes'))]))
MH='#mente #ansiedade #autoconhecimento'
for f,e,g,q,ytt,can,conv,serie in [('M','127134303162867713','O Brasil é permissivo demais com quem te faz mal 🐍','Você já passou pano pra alguém que te machucou?','Permissivos com quem faz mal 🐍 #shorts','Divã Podcast','Ana Beatriz Barbosa','Pessoas difíceis | Parte 5: '),
 ('T','127024992424173568','Quem te machucou te prendeu na idade em que aconteceu 🔒','Em que idade você ficou preso?','Preso na idade do trauma 🔒 #shorts','PodPeople','Ana Beatriz Barbosa','Pessoas difíceis | Parte 6: ')]:
    P.append((iso(H[('MP','ALL',f)]),e,[(MPT,tt(f'{serie}{g} {q} 👇 {MH} #cortes')),(MPY,yt(ytt,f'{q} Créditos: {can} ({conv}). {MH}','22'))]))
P.append((iso(1120),'127134311958323200',[(MPY,yt('Só o amor aguenta o silêncio junto 🤍 #shorts','Com quem você consegue ficar em silêncio? Créditos: Divã Podcast (Ana Beatriz Barbosa). '+MH,'22'))]))
for f,e,n,g in [('M','127123591057248256',7,'Ele cobrou R$ 750 por uma foto, e o fã acreditou 📸😂'),
 ('T','127123591061442561',8,'Antes da fama, confundiram ele com outro cara e ele quase apanhou 😅😂'),
 ('N','127123586661617664',9,'O homem que vendia estrume pelas ruas de Realengo 🐴😂')]:
    T=[(CST,tt(f'Histórias do Rafael Portugal | Parte {n}: {g} #rafaelportugal #flowpodcast #humor #cortes'))]
    if f=='N': T.append((CSI,ig(f'{g}\n\n🎙️ Flow Podcast • Rafael Portugal\n#rafaelportugal #flowpodcast #humor #cortes')))
    P.append((iso(H[('CS','TTIG',f)]),e,T))
json.dump(P,open('posts05.json','w'),ensure_ascii=False)
import glob
hist=set()
for g in glob.glob('posts*.json'):
    if g!='posts05.json': hist|={x[1] for x in json.load(open(g))}
us=set(json.load(open('usados.json')))
for s,e,t in P:
    rep=(e in us or e in hist) and t[0][0] not in (CCI,MHI)
    print(s,e,len(t),'USADO' if rep else '')
