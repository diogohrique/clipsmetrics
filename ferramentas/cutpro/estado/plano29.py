import json,datetime as _dt
H={(c,g,f):x for c,g,f,x in json.load(open('horarios29.json'))}
def iso(m): return (_dt.datetime(2026,12,29)+_dt.timedelta(minutes=m+180)).strftime('%Y-%m-%dT%H:%M:00.000Z')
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
 ('M','127332036519796736',13,'o psicólogo explica por que o assassino assume o crime menor e diz que não lembra do resto','Você acredita nesses apagões?','Os apagões eram mentira? | Caso Maníaco do DF Parte 13 #shorts'),
 ('T','127332036528185344',14,'o psicólogo afirma que nada começou aos 41 anos e que, solto, ele teria feito muito mais vítimas','Quantos crimes você acha que ficaram escondidos?','Décadas de crimes escondidos | Caso Maníaco do DF Parte 14 #shorts'),
 ('N','127332036553351168',15,'a polícia acha na casa dele objetos que não eram da família e suspeita que eram lembranças das vítimas','O que esses objetos dizem sobre ele?','Os objetos na casa dele | Caso Maníaco do DF Parte 15 #shorts')]:
    P.append((iso(H[('CC','TT',f)]),e,[(CCT,tt(f'Caso Maníaco do DF Parte {n}: {txt} 📁 {q} 👇 {CCH}')),(CCY,yt(ytt,f'{q} Créditos: Investigação Criminal. #casosdecrime #crime #truecrime','25'))]))
for f,e,n,txt,q in [('M','127332036486242304',10,'O investigador conta que ele escondeu o corpo, tomou café e passou a tarde num churrasco com a família','Como alguém consegue agir normal depois disso?'),
 ('T','127332036490436608',11,'A esposa custou a acreditar que o marido tranquilo levava uma vida dupla','Você acha que ela realmente não sabia?'),
 ('N','127332036494630912',12,'Ele proibia a esposa e a filha de usar o mesmo transporte que usava para abordar as vítimas','O que essa proibição revela sobre ele?')]:
    P.append((iso(H[('CC','IG',f)]),e,[(CCI,ig(f'Caso Maníaco do DF | Parte {n} 📁\n{txt}\n\n{q} 👇\n\n🎥 Investigação Criminal\n#casosdecrime #crime #investigacao'))]))
CH='#congo #africa #natureza #viagem #cortes'
for f,e,n,txt,q in [('M','126024690984165376',29,'o rio Congo separa chimpanzés e bonobos para sempre, porque nenhum dos dois consegue atravessar','Você sabia que um rio decidiu o destino de duas espécies?'),
 ('T','126024690992553984',30,'ao norte, chimpanzés com machos dominantes; ao sul, bonobos liderados pelas fêmeas','Qual dos dois jeitos de viver você acha melhor?'),
 ('N','126024691000942592',31,'os biólogos acham sempre o mesmo padrão: uma espécie numa margem e a espécie irmã do outro lado','Você imaginava que um rio pudesse criar espécies novas?')]:
    P.append((iso(H[('FM','TTIG',f)]),e,[(FMT,tt(f'Congo Parte {n}: {txt} 🇨🇩 {q} 👇 {CH}')),(FMI,ig(f'Congo | Parte {n} 🇨🇩\n{txt[0].upper()+txt[1:]}\n\n{q} 👇\n\n🎥 Reino Selvagem\n{CH}'))]))
for f,e,n,txt,ytt,q in [('M','127123551496577024',13,'Frank, doente, pede a Bill um último dia bom antes do fim','O último dia bom 💔','Você faria o que o Bill fez?'),
 ('T','127123551509159936',14,'O episódio de Bill e Frank é odiado por uns e chamado de melhor da série por outros','O episódio que dividiu os fãs ⚔️','Para você, é o melhor episódio ou não?'),
 ('N','127123551513354240',15,'Um fã reclama que a série só copia o game, até o mesmo cavalo','A série copiou o game? 🐴','Você prefere adaptação fiel ou com mudanças?')]:
    P.append((iso(H[('MH','IGYT',f)]),e,[(MHI,ig(f'Saga The Last of Us | Parte {n} 🍄\n{txt}\n\n{q} 👇\n\n🎥 PeeWee\n#thelastofus #games #cortes')),(MHY,yt(f'{ytt} | The Last of Us Parte {n} #shorts',f'{q} Créditos: PeeWee. #thelastofus #games','20'))]))
MH='#mente #ansiedade #autoconhecimento'
# 29/12: o longo do MP (20:10) já leva o Instagram do dia, então o post da noite fica sem IG
for f,e,g,q,ytt,can,conv in [('M','127153088959741952','Seu filho percebe toda briga que você acha que esconde 👧','O que seus filhos já viram que você achou que não viram?','Seu filho percebe toda briga 👧 #shorts','Como Você Fez Isso?','Paulo Vieira'),
 ('T','127123590985945088','Um professor viu nele o que ninguém via e mudou a vida dele com uma bolsa 🎭','Quem foi a pessoa que acreditou em você primeiro?','Um professor mudou a vida dele 🎭 #shorts','Flow Podcast','Rafael Portugal'),
 ('N','127103871268552704','Chamar de amigo quem te traiu é a maior prova de força 🤝','Você conseguiria tratar bem quem te traiu?','Chamar o traidor de amigo 🤝 #shorts','Joel Jota','Augusto Cury')]:
    T=[(MPT,tt(f'{g} {q} 👇 {MH} #cortes')),(MPY,yt(ytt,f'{q} Créditos: {can} ({conv}). {MH}','22'))]
    P.append((iso(H[('MP','ALL',f)]),e,T))
for f,e,g,conv,tag in [('M','127123586523205632','Rafael Portugal confunde leito de rio com leito de hospital na prova da escola 😂','Rafael Portugal','rafaelportugal'),
 ('T','127123579908788224','O professor elogia Rafael Portugal e fecha dizendo que ele é burro demais 😂','Rafael Portugal','rafaelportugal'),
 ('N','127123586472873984','A plateia argentina ria na hora errada da piada da Copa 😂','Rafael Portugal','rafaelportugal')]:
    T=[(CST,tt(f'{g} #{tag} #flowpodcast #humor #cortes'))]
    if f=='N': T.append((CSI,ig(f'{g}\n\n🎙️ Flow Podcast • {conv}\n#{tag} #flowpodcast #humor #cortes')))
    P.append((iso(H[('CS','TTIG',f)]),e,T))
json.dump(P,open('posts29.json','w'),ensure_ascii=False)
us=set(json.load(open('usados.json')))
for s,e,t in P: print(s,e,len(t),'USADO' if e in us else '')
