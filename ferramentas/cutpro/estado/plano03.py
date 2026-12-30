import json,datetime as _dt
H={(c,g,f):x for c,g,f,x in json.load(open('horarios03.json'))}
def iso(m): return (_dt.datetime(2027,1,3)+_dt.timedelta(minutes=m+180)).strftime('%Y-%m-%dT%H:%M:00.000Z')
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
CT=[('M','127333280307085312','O pai explodiu com a polícia | Caso Shannon Melendi Parte 3 #shorts','Caso Shannon Melendi Parte 3: a polícia diz que ela fugiu, e o pai explode de raiva 📁 Você acha que a polícia demorou demais? 👇 '+CCH,'Você acha que a polícia demorou demais?'),
 ('T','127303808639967232','"Aqui só batemos em bandido" | Caso Clodimar Parte 3 #shorts','Caso Clodimar Parte 3: os soldados dizem ao tio que o menino foi pro hospital, e que ali só se bate em bandido 📁 Você acreditaria nessa versão? 👇 '+CCH,'Você acreditaria nessa versão?'),
 ('N','127302280621465600','A live do food truck | Caso Idaho Parte 2 #shorts','Caso Idaho Parte 2: a live de um food truck mostra duas das amigas pedindo comida à 1h30, horas antes do crime 📁 O que você teria reparado nesse vídeo? 👇 '+CCH,'O que você teria reparado nesse vídeo?')]
for f,e,ytt,ttt,q in CT:
    P.append((iso(H[('CC','TT',f)]),e,[(CCT,tt(ttt)),(CCY,yt(ytt,f'{q} Créditos: Investigação Criminal. #casosdecrime #crime #truecrime','25'))]))
P.append((iso(937),'127316252787613696',[(CCY,yt('A irmã jogou água na esposa que ria no velório | Caso Esposa Perversa Parte 4 #shorts','Você acha que a irmã fez certo? Créditos: Investigação Criminal. #casosdecrime #crime #truecrime','25'))]))
for f,e,cab,txt,q in [('M','127333280302891008','Caso Shannon Melendi | Parte 2 📁','Em vez de preservar a cena, a polícia manda a colega de quarto levar o carro dela embora','Você acha que foi descuido ou de propósito?'),
 ('T','127303808623190016','Caso Clodimar | Parte 2 📁','Um hóspede dá falta de dinheiro no quarto 55, e a polícia leva o menino de 14 anos','Você acha que ele pegou o dinheiro?'),
 ('N','127302280608882688','Caso Idaho | Parte 1 📁','A foto que os amigos tiraram juntos poucas horas antes de tudo acontecer na casa da King Road','O que você acha que aconteceu naquela noite?')]:
    P.append((iso(H[('CC','IG',f)]),e,[(CCI,ig(f'{cab}\n{txt}\n\n{q} 👇\n\n🎥 Investigação Criminal\n#casosdecrime #crime #investigacao'))]))
CH='#congo #africa #natureza #viagem #cortes'
for f,e,n,txt,q in [('M','126024691147743232',44,'o peixe cego do Congo só aparece morto, com bolhas embaixo da pele','O que você acha que acontece com ele?'),
 ('T','126024691156131840',45,'as correntes do Congo puxam peixes de 200 metros de fundo e cospem na superfície','Você nadaria num rio assim?'),
 ('N','126024691160326144',46,'a água do rio Congo invade o oceano e dá pra ver do espaço','Você sabia que um rio podia mudar a cor do mar?')]:
    P.append((iso(H[('FM','TTIG',f)]),e,[(FMT,tt(f'Congo Parte {n}: {txt} 🇨🇩 {q} 👇 {CH}')),(FMI,ig(f'Congo | Parte {n} 🇨🇩\n{txt[0].upper()+txt[1:]}\n\n{q} 👇\n\n🎥 Reino Selvagem\n{CH}'))]))
# MH: YouTube 3/dia; IG só 1 à noite (decisão 30/12), com a contagem própria do IG
for f,e,n,ytt,q in [('M','127123556085145600',28,'A série mudou David 🤔','A série acertou no David?'),
 ('T','127123556089339904',29,'O segredo da vila de David 😨','Qual vilão de game mais te assustou?'),
 ('N','127123556097728512',30,'Joel acorda e vai atrás de Ellie 🔥','Você faria o mesmo que o Joel?')]:
    P.append((iso(H[('MH','IGYT',f)]),e,[(MHY,yt(f'{ytt} | The Last of Us Parte {n} #shorts',f'{q} Créditos: PeeWee. #thelastofus #games','20'))]))
P.append((iso(H[('MH','IGYT','N')]+13),'127123556085145600',[(MHI,ig('Saga The Last of Us | Parte 28 🍄\nSem os infectados, a série faz Ellie confiar em David rápido demais\n\nA série acertou no David? 👇\n\n🎥 PeeWee\n#thelastofus #games #cortes'))]))
MH='#mente #ansiedade #autoconhecimento'
# MP: série numerada no TikTok "Pessoas difíceis | Parte N" (teste 7 dias, decisão 30/12)
for f,e,g,q,ytt,can,conv,serie in [('M','127103861395161088','Quando alguém te trai, quem perdeu foi ele, não você 💔','Você já precisou virar esse jogo?','Quem perdeu foi o traidor 💔 #shorts','Joel Jota','Augusto Cury','Pessoas difíceis | Parte 1: '),
 ('T','127134303125118976','A presa aprendeu a sentir o cheiro do psicopata 🐍','Você já conviveu com alguém assim?','O cheiro do psicopata 🐍 #shorts','Divã Podcast','Ana Beatriz Barbosa','Pessoas difíceis | Parte 2: '),
 ('N','127213101539524608','Ganhou 1 milhão de reais… picado em pedacinhos 💸','O que você faria com esse presente?','1 milhão picado de presente 💸 #shorts','Lutz Podcast','Ana Claudia','')]:
    T=[(MPT,tt(f'{serie}{g} {q} 👇 {MH} #cortes')),(MPY,yt(ytt,f'{q} Créditos: {can} ({conv}). {MH}','22'))]
    if f=='N': T.insert(1,(MPI,ig(f'{g}\n\n{q} 👇\n\n🎙️ {can} • {conv}\n{MH} #cortes')))
    P.append((iso(H[('MP','ALL',f)]),e,T))
P.append((iso(1068),'127153089010073600',[(MPY,yt('A tinta que os pais jogam no filho 🎨 #shorts','Que tinta jogaram em você na infância? Créditos: Como Você Fez Isso? (Paulo Vieira). '+MH,'22'))]))
# CS: série numerada no TikTok "Histórias do Rafael Portugal | Parte N" (teste 7 dias)
for f,e,n,g in [('M','127123580135280640',1,'O padre italiano reconheceu ele dentro da igreja de São Pedro ⛪😂'),
 ('T','127123579992674304',2,'Ele foi pedir desculpa ao Felipe Neto por ter sido ingrato 🙏😂'),
 ('N','127123586544177152',3,'A única briga de rua dele: só apanhou e descobriu o pavor da gravata 👊😂')]:
    T=[(CST,tt(f'Histórias do Rafael Portugal | Parte {n}: {g} #rafaelportugal #flowpodcast #humor #cortes'))]
    if f=='N': T.append((CSI,ig(f'{g}\n\n🎙️ Flow Podcast • Rafael Portugal\n#rafaelportugal #flowpodcast #humor #cortes')))
    P.append((iso(H[('CS','TTIG',f)]),e,T))
json.dump(P,open('posts03.json','w'),ensure_ascii=False)
import glob
hist=set()
for g in glob.glob('posts*.json'):
    if g!='posts03.json': hist|={x[1] for x in json.load(open(g))}
us=set(json.load(open('usados.json')))
for s,e,t in P:
    rep=(e in us or e in hist) and t[0][0] not in (CCI,MHI) and e!='127316252787613696'
    print(s,e,len(t),'USADO' if rep else '')
