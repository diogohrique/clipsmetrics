import json,datetime as _dt
H={(c,g,f):x for c,g,f,x in json.load(open('horarios01.json'))}
def iso(m): return (_dt.datetime(2027,1,1)+_dt.timedelta(minutes=m+180)).strftime('%Y-%m-%dT%H:%M:00.000Z')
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
CT=[('M','127332038453370881','A imagem na imprensa | Caso Maníaco do DF Parte 22 #shorts','Caso Maníaco do DF Parte 22 (FINAL): depois que a foto dele saiu na imprensa, outras vítimas criaram coragem e denunciaram 📁 Você acha que a imprensa ajuda a resolver crimes? 👇 #casosdecrime #crime #investigacao #truecrime','Você acha que a imprensa ajuda a resolver crimes?'),
 ('T','127333280286113792','O carro com a chave na ignição | Caso Shannon Melendi Parte 1 #shorts','Caso Shannon Melendi Parte 1: a jovem sai para almoçar e os amigos acham o carro dela destrancado, com a chave na ignição 📁 O que você acha que aconteceu? 👇 #casosdecrime #crime #investigacao #truecrime','O que você acha que aconteceu?'),
 ('N','127303808577052672','Confessou e foi absolvido 3 vezes | Caso Clodimar Parte 1 #shorts','Caso Clodimar Parte 1: o homem atira à luz do dia em Maringá, se entrega com calma e é absolvido em três júris seguidos 📁 Por que você acha que o júri absolveu? 👇 #casosdecrime #crime #investigacao #truecrime','Por que você acha que o júri absolveu?')]
for f,e,ytt,ttt,q in CT:
    P.append((iso(H[('CC','TT',f)]),e,[(CCT,tt(ttt)),(CCY,yt(ytt,f'{q} Créditos: Investigação Criminal. #casosdecrime #crime #truecrime','25'))]))
for f,e,n,txt,q in [('M','127332036603682816',19,'O promotor conta como conseguiu provar o feminicídio mesmo sem relação entre o assassino e a vítima','Você acha que a pena foi justa?'),
 ('T','127332038444982272',20,'O psicólogo diz que crime não exige doença mental e que qualquer pessoa tem repertório para cometer um','Você concorda com o psicólogo?'),
 ('N','127332038453370880',21,'Para o psicólogo, ele sabia exatamente o que fazia e é totalmente responsável pelos crimes','Ele deveria ter pena maior?')]:
    P.append((iso(H[('CC','IG',f)]),e,[(CCI,ig(f'Caso Maníaco do DF | Parte {n} 📁\n{txt}\n\n{q} 👇\n\n🎥 Investigação Criminal\n#casosdecrime #crime #investigacao'))]))
CH='#congo #africa #natureza #viagem #cortes'
for f,e,n,txt,q in [('M','126024691097411584',38,'crocodilos de mais de 5 metros esperam os peixes atordoados na saída das quedas','Você chegaria perto dessa água?'),
 ('T','126024691109994496',39,'o rio Congo escava um cânion e passa de 220 metros de profundidade','Você imaginava um rio tão fundo?'),
 ('N','126024691118383104',40,'a coluna de água do Congo é mais alta que um prédio de 60 andares, e lá embaixo é escuridão total','O que você acha que vive nesse escuro?')]:
    P.append((iso(H[('FM','TTIG',f)]),e,[(FMT,tt(f'Congo Parte {n}: {txt} 🇨🇩 {q} 👇 {CH}')),(FMI,ig(f'Congo | Parte {n} 🇨🇩\n{txt[0].upper()+txt[1:]}\n\n{q} 👇\n\n🎥 Reino Selvagem\n{CH}'))]))
for f,e,n,txt,ytt,q in [('M','127123556051591168',22,'Ellie diz que não é a Sarah, e a resposta do Joel é uma das melhores cenas do jogo','"Você não é minha filha" 💔','Qual a sua cena favorita dos dois?'),
 ('T','127123556055785472',23,'No Colorado, Joel conta que queria ser cantor e Ellie revela que sonhava ser astronauta','Os sonhos de Joel e Ellie 🚀','Qual era o seu sonho de criança?'),
 ('N','127123556059979776',24,'Joel é empalado e Ellie fica sozinha para caçar e salvar a vida dele','Agora é a Ellie que cuida 🩸','Você acha que a Ellie salvou o Joel ou o Joel salvou a Ellie?')]:
    P.append((iso(H[('MH','IGYT',f)]),e,[(MHI,ig(f'Saga The Last of Us | Parte {n} 🍄\n{txt}\n\n{q} 👇\n\n🎥 PeeWee\n#thelastofus #games #cortes')),(MHY,yt(f'{ytt} | The Last of Us Parte {n} #shorts',f'{q} Créditos: PeeWee. #thelastofus #games','20'))]))
MH='#mente #ansiedade #autoconhecimento'
for f,e,g,q,ytt,can,conv in [('M','127134311979294720','Quem nunca admite o erro e só se justifica afasta todo mundo de perto 🙄','Você conhece alguém que nunca pede desculpa?','Quem nunca admite o erro 🙄 #shorts','Divã Podcast','Ana Beatriz Barbosa'),
 ('T','127153070668382208','O jeito que você age hoje nasceu na sua infância 🧒','O que da sua infância você ainda carrega hoje?','Tudo começa na sua infância 🧒 #shorts','Como Você Fez Isso?','Paulo Vieira'),
 ('N','127153070555136000','A mãe dele deu um soco no nariz dele por causa do boletim, e ele virou o que é hoje 👊','Você já apanhou por causa de nota?','O soco da mãe no dia do boletim 👊 #shorts','Como Você Fez Isso?','Paulo Vieira')]:
    T=[(MPT,tt(f'{g} {q} 👇 {MH} #cortes')),(MPY,yt(ytt,f'{q} Créditos: {can} ({conv}). {MH}','22'))]
    if f=='N': T.insert(1,(MPI,ig(f'{g}\n\n{q} 👇\n\n🎙️ {can} • {conv}\n{MH} #cortes')))
    P.append((iso(H[('MP','ALL',f)]),e,T))
for f,e,g,conv,tag in [('M','127123586665811968','Rafael Portugal e o amolador de Realengo: o som da bicicleta anunciava morte 😂','Rafael Portugal','rafaelportugal'),
 ('T','127123579904593920','Foi o Lázaro Ramos que mandou o Rafael Portugal fazer teatro 🎭😂','Rafael Portugal','rafaelportugal'),
 ('N','127406789213425664','Porchat: se uma piada abala a sua fé, ela não é tão forte assim 😂','Fábio Porchat','fabioporchat')]:
    T=[(CST,tt(f'{g} #{tag} #flowpodcast #humor #cortes'))]
    if f=='N': T.append((CSI,ig(f'{g}\n\n🎙️ Flow Podcast • {conv}\n#{tag} #flowpodcast #humor #cortes')))
    P.append((iso(H[('CS','TTIG',f)]),e,T))
json.dump(P,open('posts01.json','w'),ensure_ascii=False)
import glob
hist=set()
for g in glob.glob('posts*.json'):
    if g!='posts01.json': hist|={x[1] for x in json.load(open(g))}
us=set(json.load(open('usados.json')))
for s,e,t in P:
    rep=(e in us or e in hist) and t[0][0]!=CCI
    print(s,e,len(t),'USADO' if rep else '')
