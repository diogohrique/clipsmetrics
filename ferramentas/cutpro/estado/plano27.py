import json,datetime as _dt
H={(c,g,f):x for c,g,f,x in json.load(open('horarios27.json'))}
def iso(m): return (_dt.datetime(2026,12,27)+_dt.timedelta(minutes=m+180)).strftime('%Y-%m-%dT%H:%M:00.000Z')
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
 ('M','127332033151770624',7,'uma mulher escapa do mesmo carro quando a faca cai no banco e ela abre a porta','O que você faria no lugar dela?','A faca caiu e ela fugiu | Caso Maníaco do DF Parte 7 #shorts'),
 ('T','127332033164353536',8,'as imagens do condomínio mostram o carro do suspeito passando minutos antes de Genir pegar o ônibus','Você acha que essa imagem bastava?','O carro na câmera | Caso Maníaco do DF Parte 8 #shorts'),
 ('N','127332033181130752',9,'um atraso de 26 minutos no relógio da câmera derruba o álibi do suspeito','Você teria percebido esse detalhe?','26 minutos derrubaram o álibi | Caso Maníaco do DF Parte 9 #shorts')]:
    P.append((iso(H[('CC','TT',f)]),e,[(CCT,tt(f'Caso Maníaco do DF Parte {n}: {txt} 📁 {q} 👇 {CCH}')),(CCY,yt(ytt,f'{q} Créditos: Investigação Criminal. #casosdecrime #crime #truecrime','25'))]))
for f,e,n,txt,q in [('M','127332033072078848',4,'Outra mulher, Genir, sai do condomínio rumo à parada onde um carro branco abordava mulheres','Você pegaria carona ali?'),
 ('T','127332033097244672',5,'Genir nunca tinha faltado ao trabalho em 15 anos, e a ausência dela acende o alerta','Você perceberia que algo estava errado?'),
 ('N','127332033101438976',6,'O mesmo carro liga os dois casos e o suspeito confessa em depoimento','Você acha que ele fez mais vítimas?')]:
    P.append((iso(H[('CC','IG',f)]),e,[(CCI,ig(f'Caso Maníaco do DF | Parte {n} 📁\n{txt}\n\n{q} 👇\n\n🎥 Investigação Criminal\n#casosdecrime #crime #investigacao'))]))
CH='#congo #africa #natureza #viagem #cortes'
for f,e,n,txt,q in [('M','126024601729376256',23,'o hipopótamo de 2 toneladas e meia ataca canoas para defender o território','Você atravessaria esse rio de canoa?'),
 ('T','126024601754542080',24,'o cocô do hipopótamo alimenta o rio Congo inteiro, dos micróbios aos peixes grandes','Você sabia que ele sustenta o rio?'),
 ('N','126024601771319296',25,'o peixe-tigre-golias tem 30 dentes de 2,5 cm e corta a presa de uma vez só','Você entraria nessa água?')]:
    P.append((iso(H[('FM','TTIG',f)]),e,[(FMT,tt(f'Congo Parte {n}: {txt} 🇨🇩 {q} 👇 {CH}')),(FMI,ig(f'Congo | Parte {n} 🇨🇩\n{txt[0].upper()+txt[1:]}\n\n{q} 👇\n\n🎥 Reino Selvagem\n{CH}'))]))
P.append((iso(H[('FM','YT','N')]),'127138597261938688',[(FMY,yt('Guarda saca a pistola e atira no meio do caos da Somália 🇸🇴 #shorts','Você teria coragem de filmar ali? 👇 Créditos: Adilson está aqui. #viagem #curiosidades #shorts','19'))]))
for f,e,n,txt,ytt,q in [('M','127123551433662464',7,'Ellie foi mordida há três semanas e ainda não se transformou','A mordida da Ellie 🦠','Você confiaria na Ellie depois da mordida?'),
 ('T','127123551458828288',8,'O "beijo" do infectado na Tess só existe na série, não no game','A cena da Tess que o game não tem 🍄','Você preferiu a Tess do game ou da série?'),
 ('N','127123551463022592',9,'A rede neural dos infectados é uma ideia da série que foi abandonada','A ideia esquecida da série 🧠','Você gostaria que a série tivesse usado essa ideia?')]:
    P.append((iso(H[('MH','IGYT',f)]),e,[(MHI,ig(f'Saga The Last of Us | Parte {n} 🍄\n{txt}\n\n{q} 👇\n\n🎥 PeeWee\n#thelastofus #games #cortes')),(MHY,yt(f'{ytt} | The Last of Us Parte {n} #shorts',f'{q} Créditos: PeeWee. #thelastofus #games','20'))]))
MH='#mente #ansiedade #autoconhecimento'
for f,e,g,q,ytt,can,conv in [('M','127134294925254656','Já existe chá de revelação de diagnóstico, conta Ana Beatriz 🧩','Você acha que todo mundo virou especialista em saúde mental?','Chá de revelação de transtorno? 🧩 #shorts','Divã Podcast','Ana Beatriz Barbosa'),
 ('T','127103861214806016','Cury: metade das pessoas vai ter um transtorno e menos de 1% se trata 🧠','Por que você acha que tão pouca gente busca ajuda?','Menos de 1% se trata 🧠 #shorts','Joel Jota','Augusto Cury'),
 ('N','127134306711248896','Ana Beatriz recusou muito dinheiro para divulgar coisa errada 💰','Você recusaria uma proposta dessas?','Ela recusou o dinheiro 💰 #shorts','Divã Podcast','Ana Beatriz Barbosa')]:
    T=[(MPT,tt(f'{g} {q} 👇 {MH} #cortes')),(MPY,yt(ytt,f'{q} Créditos: {can} ({conv}). {MH}','22'))]
    if f=='N': T.insert(1,(MPI,ig(f'{g}\n\n{q} 👇\n\n🎙️ {can} • {conv}\n{MH} #cortes')))
    P.append((iso(H[('MP','ALL',f)]),e,T))
for f,e,g,conv,tag in [('M','127406763858857984','Porchat: nos anos 90 famoso fazia de tudo, hoje não pode nem peidar no show 😂','Fábio Porchat','fabioporchat'),
 ('T','127123580076560384','Rafael Portugal abriu uma loja de All Star e saiu com dívida de R$ 400 mil 👟😂','Rafael Portugal','rafaelportugal'),
 ('N','127224970304159744','Afonso Padilha tem dinheiro mas não consegue abrir o frigobar do hotel 😂','Afonso Padilha','afonsopadilha')]:
    T=[(CST,tt(f'{g} #{tag} #flowpodcast #humor #cortes'))]
    if f=='N': T.append((CSI,ig(f'{g}\n\n🎙️ Flow Podcast • {conv}\n#{tag} #flowpodcast #humor #cortes')))
    P.append((iso(H[('CS','TTIG',f)]),e,T))
json.dump(P,open('posts27.json','w'),ensure_ascii=False)
us=set(json.load(open('usados.json')))
ig_por_conta={}
for s,e,t in P: print(s,e,len(t),'USADO' if e in us else '')
