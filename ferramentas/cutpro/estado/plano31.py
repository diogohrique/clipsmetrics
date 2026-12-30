import json,datetime as _dt
H={(c,g,f):x for c,g,f,x in json.load(open('horarios31.json'))}
def iso(m): return (_dt.datetime(2026,12,31)+_dt.timedelta(minutes=m+180)).strftime('%Y-%m-%dT%H:%M:00.000Z')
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
for f,e,n,txt,q,ytt in [
 ('M','127332036603682816',19,'o promotor conta como conseguiu provar o feminicídio mesmo sem relação entre o assassino e a vítima','Você acha que a pena foi justa?','A vitória do promotor | Caso Maníaco do DF Parte 19 #shorts'),
 ('T','127332038444982272',20,'o psicólogo diz que crime não exige doença mental e que qualquer pessoa tem repertório para cometer um','Você concorda com o psicólogo?','Crime não é doença? | Caso Maníaco do DF Parte 20 #shorts'),
 ('N','127332038453370880',21,'para o psicólogo, ele sabia exatamente o que fazia e é totalmente responsável pelos crimes','Ele deveria ter pena maior?','Ele sabia o que fazia | Caso Maníaco do DF Parte 21 #shorts')]:
    P.append((iso(H[('CC','TT',f)]),e,[(CCT,tt(f'Caso Maníaco do DF Parte {n}: {txt} 📁 {q} 👇 {CCH}')),(CCY,yt(ytt,f'{q} Créditos: Investigação Criminal. #casosdecrime #crime #truecrime','25'))]))
for f,e,n,txt,q in [('M','127332036561739776',16,'O psicólogo explica como ele foi aperfeiçoando o método a cada crime até virar um assassino em série','Em que momento alguém deveria ter percebido?'),
 ('T','127332036570128384',17,'O psicólogo reconstrói a armadilha: ponto de ônibus, carona mais barata e a vítima presa ao entrar no carro','Você já aceitou carona de desconhecido?'),
 ('N','127332036582711296',18,'No trabalho ele era o cozinheiro gentil, e usava essa imagem para atrair as vítimas','Você confiaria nele se fosse seu colega?')]:
    P.append((iso(H[('CC','IG',f)]),e,[(CCI,ig(f'Caso Maníaco do DF | Parte {n} 📁\n{txt}\n\n{q} 👇\n\n🎥 Investigação Criminal\n#casosdecrime #crime #investigacao'))]))
CH='#congo #africa #natureza #viagem #cortes'
for f,e,n,txt,q in [('M','126024691072245760',35,'o rio Congo desce 270 metros em 350 km de corredeiras dentro de um cânion de rocha','Você teria coragem de descer essas corredeiras?'),
 ('T','126024691080634368',36,'o trecho mais mortal do Congo tem redemoinhos fixos que sugam para o fundo','Você sabia que um rio podia ser tão perigoso?'),
 ('N','126024691089022976',37,'as corredeiras mantiveram a selva do Congo fechada por séculos: os barcos só subiam 150 km','O que você acha que existe lá até hoje sem ninguém ver?')]:
    P.append((iso(H[('FM','TTIG',f)]),e,[(FMT,tt(f'Congo Parte {n}: {txt} 🇨🇩 {q} 👇 {CH}')),(FMI,ig(f'Congo | Parte {n} 🇨🇩\n{txt[0].upper()+txt[1:]}\n\n{q} 👇\n\n🎥 Reino Selvagem\n{CH}'))]))
for f,e,n,txt,ytt,q in [('M','127123556034813952',19,'Na série, Ellie corta o próprio braço para tentar curar Sam com o sangue dela','O sangue da Ellie 🩸','Você gostou dessa mudança da série?'),
 ('T','127123556039008256',20,'Fazer o Sam surdo na série muda toda a relação dele com Ellie','O Sam da série 🤟','Você preferiu o Sam do game ou da série?'),
 ('N','127123556043202560',21,'O Joel com crises de pânico na série divide os fãs','O Joel ficou fraco? 😰','Você gostou do Joel mais humano?')]:
    P.append((iso(H[('MH','IGYT',f)]),e,[(MHI,ig(f'Saga The Last of Us | Parte {n} 🍄\n{txt}\n\n{q} 👇\n\n🎥 PeeWee\n#thelastofus #games #cortes')),(MHY,yt(f'{ytt} | The Last of Us Parte {n} #shorts',f'{q} Créditos: PeeWee. #thelastofus #games','20'))]))
MH='#mente #ansiedade #autoconhecimento'
for f,e,g,q,ytt,can,conv in [('M','127103876859559936','Pai bom não cria herdeiro, cria sucessor 👨‍👧','O que seus pais te ensinaram que dinheiro nenhum compra?','Pai bom cria sucessor, não herdeiro 👨‍👧 #shorts','Joel Jota','Augusto Cury'),
 ('T','128513789636771840','A própria mãe preferia ela morta a ver ela seguir a própria fé, e ela seguiu 💪','Você já precisou escolher entre você e a sua família?','A mãe preferia ela morta 💪 #shorts','Angela Sirino','Angela Sirino'),
 ('N','127134298830151680','Se seus pais ainda resolvem tudo por você, você ainda não cresceu 👨‍👩‍👦','Com quantos anos você começou a resolver as coisas sozinho?','Seus pais ainda resolvem tudo por você? 👨‍👩‍👦 #shorts','Divã Podcast','Ana Beatriz Barbosa')]:
    T=[(MPT,tt(f'{g} {q} 👇 {MH} #cortes')),(MPY,yt(ytt,f'{q} Créditos: {can} ({conv}). {MH}','22'))]
    if f=='N': T.insert(1,(MPI,ig(f'{g}\n\n{q} 👇\n\n🎙️ {can} • {conv}\n{MH} #cortes')))
    P.append((iso(H[('MP','ALL',f)]),e,T))
for f,e,g,conv,tag in [('M','127406763829497856','Porchat não tem casa nem carro: só aluga e viaja 😂','Fábio Porchat','fabioporchat'),
 ('T','127406763833692160','Porchat já foi pra 76 países e vai estrear a Tunísia no Ano Novo 😂','Fábio Porchat','fabioporchat'),
 ('N','127406768980103168','Porchat defende comer salsicha sabendo exatamente o que tem dentro 😂','Fábio Porchat','fabioporchat')]:
    T=[(CST,tt(f'{g} #{tag} #flowpodcast #humor #cortes'))]
    if f=='N': T.append((CSI,ig(f'{g}\n\n🎙️ Flow Podcast • {conv}\n#{tag} #flowpodcast #humor #cortes')))
    P.append((iso(H[('CS','TTIG',f)]),e,T))
json.dump(P,open('posts31.json','w'),ensure_ascii=False)
us=set(json.load(open('usados.json')))
for s,e,t in P: print(s,e,len(t),'USADO' if e in us else '')
