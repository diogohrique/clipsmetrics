import json,datetime as _dt
H={(c,g,f):x for c,g,f,x in json.load(open('horarios04.json'))}
def iso(m): return (_dt.datetime(2027,1,4)+_dt.timedelta(minutes=m+180)).strftime('%Y-%m-%dT%H:%M:00.000Z')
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
CT=[('M','127333280319668224','"Tenho a Shannon" | Caso Shannon Melendi Parte 4 #shorts','Caso Shannon Melendi Parte 4: no terceiro dia de buscas, um homem liga pra família e diz que está com ela 📁 Você acha que ele falava a verdade? 👇 '+CCH,'Você acha que ele falava a verdade?'),
 ('T','127303808656744448','O que a queda não explica | Caso Clodimar Parte 4 #shorts','Caso Clodimar Parte 4: a polícia diz que o menino caiu do jipe, mas o médico vê lesões que a queda não explica 📁 Em quem você acreditaria? 👇 '+CCH,'Em quem você acreditaria?'),
 ('N','127302280625659904','"Tem alguém aqui na casa" | Caso Idaho Parte 3 #shorts','Caso Idaho Parte 3: Dylan ouve barulhos no andar de cima e alguém dizendo que tem uma pessoa na casa 📁 O que você faria no lugar dela? 👇 '+CCH,'O que você faria no lugar dela?')]
for f,e,ytt,ttt,q in CT:
    P.append((iso(H[('CC','TT',f)]),e,[(CCT,tt(ttt)),(CCY,yt(ytt,f'{q} Créditos: Investigação Criminal. #casosdecrime #crime #truecrime','25'))]))
for f,e,cab,txt,q in [('M','127333280307085312','Caso Shannon Melendi | Parte 3 📁','A polícia diz que ela fugiu, e o pai de Shannon explode de raiva','Você acha que a polícia demorou demais?'),
 ('T','127303808639967232','Caso Clodimar | Parte 3 📁','Os soldados dizem ao tio que o menino foi pro hospital, e que ali só se bate em bandido','Você acreditaria nessa versão?'),
 ('N','127302280621465600','Caso Idaho | Parte 2 📁','A live de um food truck mostra duas das amigas pedindo comida à 1h30, horas antes do crime','O que você teria reparado nesse vídeo?')]:
    P.append((iso(H[('CC','IG',f)]),e,[(CCI,ig(f'{cab}\n{txt}\n\n{q} 👇\n\n🎥 Investigação Criminal\n#casosdecrime #crime #investigacao'))]))
CH='#congo #africa #natureza #viagem #cortes'
P.append((iso(H[('FM','TTIG','M')]),'126024691181297664',[(FMT,tt(f'Congo Parte 47 (FINAL): a escuridão de verdade do Congo está na água, a 200 metros de profundidade 🇨🇩 Qual lugar você quer ver na próxima série? 👇 {CH}')),(FMI,ig(f'Congo | Parte 47 (FINAL) 🇨🇩\nA escuridão de verdade do Congo está na água, a 200 metros de profundidade\n\nQual lugar você quer ver na próxima série? 👇\n\n🎥 Reino Selvagem\n{CH}'))]))
AH='#amazonia #floresta #natureza #brasil #cortes'
P.append((iso(H[('FM','TTIG','T')]),'140136751330684928',[(FMT,tt(f'Amazônia Parte 1: a Amazônia não é o pulmão do mundo, e o motivo surpreende 🌳 Você sabia disso? 👇 {AH}')),(FMI,ig(f'Amazônia | Parte 1 🌳\nA Amazônia não é o pulmão do mundo, e o motivo surpreende\n\nVocê sabia disso? 👇\n\n🎥 NatureDocs - Brasil\n{AH}'))]))
SH='#somalia #africa #lugaresperigosos #viagem #cortes'
P.append((iso(H[('FM','TTIG','N')]),'127138597282910208',[(FMT,tt(f'Somália Parte 1: o pirata que sequestrou um navio com 30 tanques de guerra 🇸🇴 Você navegaria por esse mar? 👇 {SH}')),(FMI,ig(f'Somália | Parte 1 🇸🇴\nO pirata que sequestrou um navio com 30 tanques de guerra\n\nVocê navegaria por esse mar? 👇\n\n🎥 Adilson está aqui\n{SH}'))]))
for f,e,n,ytt,q in [('M','127123556110311424',31,'As girafas que fizeram todo mundo chorar 🦒','Qual cena de game te emocionou?'),
 ('T','127123556114505728',32,'Joel propõe uma vida tranquila 🏡','Você aceitaria a proposta do Joel?'),
 ('N','127123556118700032',33,'A série copiou o game quadro a quadro 🎬','A série fez jus ao jogo?')]:
    P.append((iso(H[('MH','IGYT',f)]),e,[(MHY,yt(f'{ytt} | The Last of Us Parte {n} #shorts',f'{q} Créditos: PeeWee. #thelastofus #games','20'))]))
P.append((iso(1118),'127123556089339904',[(MHI,ig('Saga The Last of Us | Parte 29 🍄\nDavid revela o segredo da comunidade dele, e Ellie descobre que está em perigo\n\nQual vilão de game mais te assustou? 👇\n\n🎥 PeeWee\n#thelastofus #games #cortes'))]))
MH='#mente #ansiedade #autoconhecimento'
for f,e,g,q,ytt,can,conv,serie in [('M','127153070567718912','O soco que a mãe deu ensinou mais do que ela imaginava 💔','O que você aprendeu errado na infância?','O que um soco ensina a uma criança 💔 #shorts','Como Você Fez Isso?','Paulo Vieira','Pessoas difíceis | Parte 3: '),
 ('T','127134303162867712','A psicopata não grita: ela envenena devagar 🐍','Você já conviveu com alguém assim?','O veneno da psicopata 🐍 #shorts','Divã Podcast','Ana Beatriz Barbosa','Pessoas difíceis | Parte 4: '),
 ('N','127103865794985984','Nenhuma editora quis publicar, e ele virou o autor mais lido do país 📚','Você já foi rejeitado antes de dar certo?','Nenhuma editora quis ele 📚 #shorts','Joel Jota','Augusto Cury','')]:
    T=[(MPT,tt(f'{serie}{g} {q} 👇 {MH} #cortes')),(MPY,yt(ytt,f'{q} Créditos: {can} ({conv}). {MH}','22'))]
    if f=='N': T.insert(1,(MPI,ig(f'{g}\n\n{q} 👇\n\n🎙️ {can} • {conv}\n{MH} #cortes')))
    P.append((iso(H[('MP','ALL',f)]),e,T))
P.append((iso(1238),'127134302995095552',[(MPY,yt('Amor é escolha, paixão é burrice ❤️ #shorts','Você já confundiu paixão com amor? Créditos: Divã Podcast (Ana Beatriz Barbosa). '+MH,'22'))]))
for f,e,n,g in [('M','127123579896205312',4,'Ele pediu um celular emprestado, e isso mudou a carreira dele 📱😂'),
 ('T','127123580110114816',5,'Ele quitou as dívidas e ganhou uma turnê pela Europa ✈️😂'),
 ('N','127123586552565760',6,'A briga de adulto por causa de uma vaga de carro 🚗😂')]:
    T=[(CST,tt(f'Histórias do Rafael Portugal | Parte {n}: {g} #rafaelportugal #flowpodcast #humor #cortes'))]
    if f=='N': T.append((CSI,ig(f'{g}\n\n🎙️ Flow Podcast • Rafael Portugal\n#rafaelportugal #flowpodcast #humor #cortes')))
    P.append((iso(H[('CS','TTIG',f)]),e,T))
json.dump(P,open('posts04.json','w'),ensure_ascii=False)
import glob
hist=set()
for g in glob.glob('posts*.json'):
    if g!='posts04.json': hist|={x[1] for x in json.load(open(g))}
us=set(json.load(open('usados.json')))
for s,e,t in P:
    rep=(e in us or e in hist) and t[0][0] not in (CCI,MHI)
    print(s,e,len(t),'USADO' if rep else '')
