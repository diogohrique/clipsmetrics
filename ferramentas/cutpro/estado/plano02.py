import json,datetime as _dt
H={(c,g,f):x for c,g,f,x in json.load(open('horarios02.json'))}
def iso(m): return (_dt.datetime(2027,1,2)+_dt.timedelta(minutes=m+180)).strftime('%Y-%m-%dT%H:%M:00.000Z')
CCT,CCY,CCI='123052674177957888','123052937504751616','123052778268004352'
FMT,FMI,FMY='123142841324666880','123143869264691200','123142800484728832'
MHI,MHY='123143573926973440','123142522683392000'
MPT,MPI,MPY='122704531288621056','122705564513472512','122709920398835712'
CST,CSI='123142940415102976','123143323317305344'
def tt(t): return {'tiktok':{'title':t,'privacyLevel':'PUBLIC_TO_EVERYONE'}}
def ig(c): return {'instagram':{'caption':c,'shareToFeed':True}}
def yt(t,d,cat): return {'youtube':{'title':t,'description':d,'categoryId':cat,'privacyStatus':'public','madeForKids':False}}
CCH='#casosdecrime #crime #investigacao #truecrime'
P=[]
CT=[('M','127333280302891008','A polícia apagou as provas | Caso Shannon Melendi Parte 2 #shorts','Caso Shannon Melendi Parte 2: em vez de preservar a cena, a polícia manda a colega de quarto levar o carro dela embora 📁 Você acha que foi descuido ou de propósito? 👇 #casosdecrime #crime #investigacao #truecrime','Você acha que foi descuido ou de propósito?'),
 ('T','127303808623190016','O dinheiro do quarto 55 | Caso Clodimar Parte 2 #shorts','Caso Clodimar Parte 2: um hóspede dá falta de 340 cruzeiros novos no quarto 55 e a polícia leva o menino de 14 anos 📁 Você acha que ele pegou o dinheiro? 👇 #casosdecrime #crime #investigacao #truecrime','Você acha que ele pegou o dinheiro?'),
 ('N','127302280608882688','A foto horas antes do crime | Caso Idaho Parte 1 #shorts','Caso Idaho Parte 1: a foto que os amigos tiraram juntos poucas horas antes de tudo acontecer na casa da King Road 📁 O que você acha que aconteceu naquela noite? 👇 #casosdecrime #crime #investigacao #truecrime','O que você acha que aconteceu naquela noite?')]
for f,e,ytt,ttt,q in CT:
    P.append((iso(H[('CC','TT',f)]),e,[(CCT,tt(ttt)),(CCY,yt(ytt,f'{q} Créditos: Investigação Criminal. #casosdecrime #crime #truecrime','25'))]))
for f,e,cab,txt,q in [('M','127332038453370881','Caso Maníaco do DF | Parte 22 (FINAL) 📁','Depois que a foto dele saiu na imprensa, outras vítimas criaram coragem e denunciaram','Você acha que a imprensa ajuda a resolver crimes?'),
 ('T','127333280286113792','Caso Shannon Melendi | Parte 1 📁','A jovem sai para almoçar e os amigos acham o carro dela destrancado, com a chave na ignição','O que você acha que aconteceu?'),
 ('N','127303808577052672','Caso Clodimar | Parte 1 📁','O homem atira à luz do dia em Maringá, se entrega com calma e é absolvido em três júris seguidos','Por que você acha que o júri absolveu?')]:
    P.append((iso(H[('CC','IG',f)]),e,[(CCI,ig(f'{cab}\n{txt}\n\n{q} 👇\n\n🎥 Investigação Criminal\n#casosdecrime #crime #investigacao'))]))
CH='#congo #africa #natureza #viagem #cortes'
for f,e,n,txt,q in [('M','126024691122577408',41,'no fundo do Congo vive um peixe de 10 cm sem cor e sem olhos','Você teria coragem de mergulhar nesse rio?'),
 ('T','126024691130966016',42,'o único peixe ciclídeo cego da África vive onde nenhum humano consegue descer','Como você acha que ele encontra comida?'),
 ('N','126024691135160320',43,'o próprio rio Congo "fabricou" um peixe cego, e o DNA provou isso','Você sabia que um rio podia criar uma espécie nova?')]:
    P.append((iso(H[('FM','TTIG',f)]),e,[(FMT,tt(f'Congo Parte {n}: {txt} 🇨🇩 {q} 👇 {CH}')),(FMI,ig(f'Congo | Parte {n} 🇨🇩\n{txt[0].upper()+txt[1:]}\n\n{q} 👇\n\n🎥 Reino Selvagem\n{CH}'))]))
for f,e,n,txt,ytt,q in [('M','127123556064174080',25,'No DLC Left Behind, Ellie e Riley são mordidas no shopping abandonado, e só Ellie sobrevive','A noite no shopping 🛍️','Você jogou o Left Behind?'),
 ('T','127123556076756992',26,'Os gráficos de The Last of Us impressionaram até rodando no Play 3','Isso rodava no PS3? 🎮','Qual jogo mais te impressionou nos gráficos?'),
 ('N','127123556080951296',27,'Gustavo Santaolalla criou uma trilha que você reconhece em um acorde','A trilha de um acorde 🎸','Qual a trilha de game que você nunca esquece?')]:
    P.append((iso(H[('MH','IGYT',f)]),e,[(MHI,ig(f'Saga The Last of Us | Parte {n} 🍄\n{txt}\n\n{q} 👇\n\n🎥 PeeWee\n#thelastofus #games #cortes')),(MHY,yt(f'{ytt} | The Last of Us Parte {n} #shorts',f'{q} Créditos: PeeWee. #thelastofus #games','20'))]))
MH='#mente #ansiedade #autoconhecimento'
for f,e,g,q,ytt,can,conv in [('M','127134302986706945','Paixão é um estado alterado: você não enxerga a pessoa como ela é 💘','Você já se apaixonou por alguém que não te fazia bem?','Paixão te deixa cego 💘 #shorts','Divã Podcast','Ana Beatriz Barbosa'),
 ('T','127103865732071424','Na sua família tem predador e tem presa, e isso destrói a casa 🏠','Na sua família, quem é o predador?','Predador e presa dentro de casa 🏠 #shorts','Joel Jota','Augusto Cury'),
 ('N','127213101698908160','Ela quase morreu 15 vezes e escondeu tudo dos filhos 💪','O que você já escondeu pra proteger quem você ama?','Ela quase morreu 15 vezes 💪 #shorts','Lutz Podcast','Ana Claudia')]:
    T=[(MPT,tt(f'{g} {q} 👇 {MH} #cortes')),(MPY,yt(ytt,f'{q} Créditos: {can} ({conv}). {MH}','22'))]
    if f=='N': T.insert(1,(MPI,ig(f'{g}\n\n{q} 👇\n\n🎙️ {can} • {conv}\n{MH} #cortes')))
    P.append((iso(H[('MP','ALL',f)]),e,T))
P.append((iso(1093),'127153089068793856',[(MPY,yt('O avô rico que surrava o pai 💔 #shorts','O que você não quer repetir da sua família? Créditos: Como Você Fez Isso? (Paulo Vieira). '+MH,'22'))]))
for f,e,g,conv,tag in [('M','127123586531594240','O goleiro marcou de bater no Rafael Portugal no recreio 👊😂','Rafael Portugal','rafaelportugal'),
 ('T','127123591019499520','O colega que vomitava de propósito pra sair da aula 🤢😂','Rafael Portugal','rafaelportugal'),
 ('N','127123591048859648','Rafael Portugal chorando na rua e o fã pede: "dá um sorriso" 😂','Rafael Portugal','rafaelportugal')]:
    T=[(CST,tt(f'{g} #{tag} #flowpodcast #humor #cortes'))]
    if f=='N': T.append((CSI,ig(f'{g}\n\n🎙️ Flow Podcast • {conv}\n#{tag} #flowpodcast #humor #cortes')))
    P.append((iso(H[('CS','TTIG',f)]),e,T))
json.dump(P,open('posts02.json','w'),ensure_ascii=False)
import glob
hist=set()
for g in glob.glob('posts*.json'):
    if g!='posts02.json': hist|={x[1] for x in json.load(open(g))}
us=set(json.load(open('usados.json')))
for s,e,t in P:
    rep=(e in us or e in hist) and t[0][0]!=CCI
    print(s,e,len(t),'USADO' if rep else '')
