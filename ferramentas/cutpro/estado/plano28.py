import json,datetime as _dt
H={(c,g,f):x for c,g,f,x in json.load(open('horarios28.json'))}
def iso(m): return (_dt.datetime(2026,12,28)+_dt.timedelta(minutes=m+180)).strftime('%Y-%m-%dT%H:%M:00.000Z')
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
 ('M','127332036486242304',10,'o investigador conta que ele escondeu o corpo, tomou café e passou a tarde num churrasco com a família','Como alguém consegue agir normal depois disso?','Matou e foi pro churrasco | Caso Maníaco do DF Parte 10 #shorts'),
 ('T','127332036490436608',11,'a esposa custou a acreditar que o marido tranquilo levava uma vida dupla','Você acha que ela realmente não sabia?','A esposa não acreditou | Caso Maníaco do DF Parte 11 #shorts'),
 ('N','127332036494630912',12,'ele proibia a esposa e a filha de usar o mesmo transporte que usava para abordar as vítimas','O que essa proibição revela sobre ele?','Ele proibia a própria família | Caso Maníaco do DF Parte 12 #shorts')]:
    P.append((iso(H[('CC','TT',f)]),e,[(CCT,tt(f'Caso Maníaco do DF Parte {n}: {txt} 📁 {q} 👇 {CCH}')),(CCY,yt(ytt,f'{q} Créditos: Investigação Criminal. #casosdecrime #crime #truecrime','25'))]))
for f,e,n,txt,q in [('M','127332033151770624',7,'Uma mulher escapa do mesmo carro quando a faca cai no banco e ela abre a porta','O que você faria no lugar dela?'),
 ('T','127332033164353536',8,'As imagens do condomínio mostram o carro do suspeito passando minutos antes de Genir pegar o ônibus','Você acha que essa imagem bastava?'),
 ('N','127332033181130752',9,'Um atraso de 26 minutos no relógio da câmera derruba o álibi do suspeito','Você teria percebido esse detalhe?')]:
    P.append((iso(H[('CC','IG',f)]),e,[(CCI,ig(f'Caso Maníaco do DF | Parte {n} 📁\n{txt}\n\n{q} 👇\n\n🎥 Investigação Criminal\n#casosdecrime #crime #investigacao'))]))
CH='#congo #africa #natureza #viagem #cortes'
for f,e,n,txt,q in [('M','126024690958999552',26,'o peixe-tigre-golias só existe na bacia do Congo, preso por milhões de anos pelas corredeiras','Você sabia que ele não existe em outro lugar?'),
 ('T','126024690963193856',27,'o peixe-elefante enxerga na água escura com centenas de pulsos elétricos por minuto','Você acha que isso é visão ou superpoder?'),
 ('N','126024690979971072',28,'o peixe-elefante tem um dos maiores cérebros em proporção ao corpo entre os vertebrados','Você imaginava um peixe tão inteligente?')]:
    P.append((iso(H[('FM','TTIG',f)]),e,[(FMT,tt(f'Congo Parte {n}: {txt} 🇨🇩 {q} 👇 {CH}')),(FMI,ig(f'Congo | Parte {n} 🇨🇩\n{txt[0].upper()+txt[1:]}\n\n{q} 👇\n\n🎥 Reino Selvagem\n{CH}'))]))
for f,e,n,txt,ytt,q in [('M','127123551479799808',10,'Uma carta do game revela que Frank fugiu de Bill','A carta que muda tudo ✉️','Você preferiu o Bill do game ou da série?'),
 ('T','127123551483994112',11,'Bill prende um invasor e descobre que é Frank, o futuro amor dele','O invasor era o Frank 🔫','O que você achou do encontro dos dois?'),
 ('N','127123551488188416',12,'Bill se abre para Frank e os dois plantam morango juntos','A cena do morango 🍓','Qual cena da série mais te emocionou?')]:
    P.append((iso(H[('MH','IGYT',f)]),e,[(MHI,ig(f'Saga The Last of Us | Parte {n} 🍄\n{txt}\n\n{q} 👇\n\n🎥 PeeWee\n#thelastofus #games #cortes')),(MHY,yt(f'{ytt} | The Last of Us Parte {n} #shorts',f'{q} Créditos: PeeWee. #thelastofus #games','20'))]))
MH='#mente #ansiedade #autoconhecimento'
for f,e,g,q,ytt,can,conv in [('M','127153070714519552','Quem foi validado na infância não precisa provar nada pra ninguém 🧒','O que você ainda tenta provar pros outros?','Quem foi validado não precisa provar nada 🧒 #shorts','Como Você Fez Isso?','Paulo Vieira'),
 ('T','127213101690519552','Ela chorava 10 minutos no carro e entrava em casa pronta para os filhos 💪','Onde você desaba quando ninguém está vendo?','Ela chorava no carro antes de entrar em casa 💪 #shorts','Lutz Podcast','Ana Claudia'),
 ('N','127153089077182464','Se você acha que seus pais nunca erraram, o problema pode ser você 👨‍👩‍👧','Você consegue apontar um erro dos seus pais sem culpa?','Seus pais nunca erraram? 👨‍👩‍👧 #shorts','Como Você Fez Isso?','Paulo Vieira')]:
    T=[(MPT,tt(f'{g} {q} 👇 {MH} #cortes')),(MPY,yt(ytt,f'{q} Créditos: {can} ({conv}). {MH}','22'))]
    if f=='N': T.insert(1,(MPI,ig(f'{g}\n\n{q} 👇\n\n🎙️ {can} • {conv}\n{MH} #cortes')))
    P.append((iso(H[('MP','ALL',f)]),e,T))
for f,e,g,conv,tag in [('M','127123586653229056','Rafael Portugal pega o violão e canta o sertanejo que compôs pro Dáblio Moreira 🎸😂','Rafael Portugal','rafaelportugal'),
 ('T','127406757764534272','Porchat: se um xingamento por dia já dói, imagina 200 comentários de ódio por hora 😂','Fábio Porchat','fabioporchat'),
 ('N','127123591036276736','Rafael Portugal acha que reconheceu o enfermeiro da colonoscopia e imagina o pior 😂','Rafael Portugal','rafaelportugal')]:
    T=[(CST,tt(f'{g} #{tag} #flowpodcast #humor #cortes'))]
    if f=='N': T.append((CSI,ig(f'{g}\n\n🎙️ Flow Podcast • {conv}\n#{tag} #flowpodcast #humor #cortes')))
    P.append((iso(H[('CS','TTIG',f)]),e,T))
json.dump(P,open('posts28.json','w'),ensure_ascii=False)
us=set(json.load(open('usados.json')))
ig_por_conta={}
for s,e,t in P: print(s,e,len(t),'USADO' if e in us else '')
