import json,datetime as _dt
H={(c,g,f):x for c,g,f,x in json.load(open('horarios25.json'))}
def iso(m): return (_dt.datetime(2026,12,25)+_dt.timedelta(minutes=m+180)).strftime('%Y-%m-%dT%H:%M:00.000Z')
CCT,CCY,CCI='123052674177957888','123052937504751616','123052778268004352'
FMT,FMI,FMY='123142841324666880','123143869264691200','123142800484728832'
MHI,MHY='123143573926973440','123142522683392000'
MPT,MPI,MPY='122704531288621056','122705564513472512','122709920398835712'
CST,CSI='123142940415102976','123143323317305344'
def tt(t): return {'tiktok':{'title':t,'privacyLevel':'PUBLIC_TO_EVERYONE'}}
def ig(c): return {'instagram':{'caption':c,'shareToFeed':True}}
def yt(t,d,cat): return {'youtube':{'title':t,'description':d,'categoryId':cat,'privacyStatus':'public','madeForKids':False}}
CCH='#casosdecrime #crime #investigacao #truecrime'
AH='#cutpro #turma14depsicanalise #psicanalise @angelasirino'
P=[]
for f,e,n,txt,q,ytt in [
 ('M','127286726665838592',28,'Leandro avisa onde o assassino do pai estava e ninguém vai até a fazenda conferir','Você acha que foi descaso?','Ninguém foi conferir | Caso Filho Herói Parte 28 #shorts'),
 ('T','127286726670032896',29,'sozinho, Leandro ia todo dia até a casa e jogava pedrinhas no telhado atrás do assassino','Você teria feito o mesmo?','As pedrinhas no telhado | Caso Filho Herói Parte 29 #shorts'),
 ('N','127286726674227200',30,'o silêncio da cidade sobre o paradeiro do assassino é comparado a um poema famoso sobre omissão','Você acha que a cidade foi cúmplice?','O silêncio da cidade | Caso Filho Herói Parte 30 #shorts')]:
    P.append((iso(H[('CC','TT',f)]),e,[(CCT,tt(f'Caso Filho Herói Parte {n}: {txt} 📁 {q} Comenta 1 pra sim, 2 pra não {CCH}')),(CCY,yt(ytt,f'{q} Créditos: Investigação Criminal. #casosdecrime #crime #truecrime','25'))]))
for f,e,n,txt,q in [('M','127286726632284160',25,'Ao abrir o processo, Leandro vê a foto do pai e pensa em desistir de tudo','Você teria continuado?'),
 ('T','127286726640672768',26,'Numa pescaria, um carona revela sem saber onde Cícero estava escondido','Você acredita nessa coincidência?'),
 ('N','127286726644867072',27,'Leandro espera 10 anos em silêncio para o assassino do pai baixar a guarda','Você teria essa paciência?')]:
    P.append((iso(H[('CC','IG',f)]),e,[(CCI,ig(f'Caso Filho Herói | Parte {n} 📁\n{txt}\n\n{q} Comenta 1 pra sim, 2 pra não 👇\n\n🎥 Investigação Criminal\n#casosdecrime #crime #investigacao'))]))
CH='#congo #africa #natureza #viagem #cortes'
for f,e,n,txt,q in [('M','126024601662267392',17,'o okapi deixa mensagens químicas no chão da selva a cada passo','Você sabia disso?'),
 ('T','126024601670656000',18,'o papagaio cinzento não só imita: ele liga palavras a cores e formas','Você já viu um papagaio assim?'),
 ('N','126024601679044608',19,'o papagaio cinzento tem nome próprio e decora onde fica cada árvore com fruta','Você acha que ele é mais esperto que um cachorro?')]:
    P.append((iso(H[('FM','TTIG',f)]),e,[(FMT,tt(f'Congo Parte {n}: {txt} 🇨🇩 {q} Comenta 1 pra sim, 2 pra não {CH}')),(FMI,ig(f'Congo | Parte {n} 🇨🇩\n{txt[0].upper()+txt[1:]}\n\n{q} Comenta 1 pra sim, 2 pra não 👇\n\n🎥 Reino Selvagem\n{CH}'))]))
P.append((iso(H[('FM','YT','T')]),'127332262370480128',[(FMY,yt('O rochedo de Gibraltar esconde 55 km de túneis, o dobro das ruas da cidade 🇬🇮 #shorts','Você entraria nesses túneis? Comenta 1 pra sim, 2 pra não Créditos: Bello Mundo. #viagem #curiosidades #shorts','19'))]))
P.append((iso(H[('FM','YT','N')]),'127211436937707520',[(FMY,yt('No Japão tem casa abandonada à venda por 20 a 40 mil reais 🇯🇵 #shorts','Você moraria numa dessas? Comenta 1 pra sim, 2 pra não Créditos: Lucas Bigodinho. #viagem #curiosidades #shorts','19'))]))
MH='#mente #ansiedade #autoconhecimento'
for f,e,g,q,ytt,can,conv in [('M','127134312025432064','Vibrar com o sucesso do amigo é mais difícil que ajudar na dor 🤝','Você concorda?','O teste da amizade verdadeira 🤝 #shorts','Divã Podcast','Ana Beatriz Barbosa'),
 ('T','127103876859559936','Augusto Cury: pais relevantes formam sucessores, não herdeiros 👨‍👧','Você pensa no legado que vai deixar?','Sucessor ou herdeiro? 👨‍👧 #shorts','Joel Jota','Augusto Cury'),
 ('N','127134311941545984','Amor é roupa confortável, paixão é frisson ❤️','Você já sentiu a diferença?','Amor x paixão ❤️ #shorts','Divã Podcast','Ana Beatriz Barbosa')]:
    P.append((iso(H[('MP','ALL',f)]),e,[(MPT,tt(f'{g} {q} Comenta 1 pra sim, 2 pra não {MH} #cortes')),(MPI,ig(f'{g}\n\n{q} Comenta 1 pra sim, 2 pra não 👇\n\n🎙️ {can} • {conv}\n{MH} #cortes')),(MPY,yt(ytt,f'{q} Créditos: {can} ({conv}). {MH}','22'))]))
for f,e,g,conv,tag in [('M','127123580084948992','Rafael Portugal: a loja lota no Natal e no dia 2 de janeiro só volta gente pra trocar tênis 🎄😂','Rafael Portugal','rafaelportugal'),
 ('T','127224973923844096','Afonso Padilha caiu de patinete e perdeu o dia de dirigir uma McLaren 🛴😂','Afonso Padilha','afonsopadilha'),
 ('N','127406800642904064','Fã de 94 anos saiu de casa depois de 10 anos só pra ver o Porchat 👵😂','Fábio Porchat','fabioporchat')]:
    P.append((iso(H[('CS','TTIG',f)]),e,[(CST,tt(f'{g} #{tag} #flowpodcast #humor #cortes')),(CSI,ig(f'{g}\n\n🎙️ Flow Podcast • {conv}\n#{tag} #flowpodcast #humor #cortes'))]))
json.dump(P,open('posts25.json','w'),ensure_ascii=False)
us=set(json.load(open('usados.json')))
for s,e,t in P: print(s,e,len(t),'USADO' if e in us else '')
