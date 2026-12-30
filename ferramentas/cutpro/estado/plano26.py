import json,datetime as _dt
H={(c,g,f):x for c,g,f,x in json.load(open('horarios26.json'))}
def iso(m): return (_dt.datetime(2026,12,26)+_dt.timedelta(minutes=m+180)).strftime('%Y-%m-%dT%H:%M:00.000Z')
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
 ('M','127332033072078848',4,'outra mulher, Genir, sai do condomínio rumo à parada onde um carro branco abordava mulheres','Você pegaria carona ali?','O carro branco | Caso Maníaco do DF Parte 4 #shorts'),
 ('T','127332033097244672',5,'Genir nunca tinha faltado ao trabalho em 15 anos, e a ausência dela acende o alerta','Você perceberia que algo estava errado?','15 anos sem faltar | Caso Maníaco do DF Parte 5 #shorts'),
 ('N','127332033101438976',6,'o mesmo carro liga os dois casos e o suspeito confessa em depoimento','Você acha que ele fez mais vítimas?','O mesmo autor | Caso Maníaco do DF Parte 6 #shorts')]:
    P.append((iso(H[('CC','TT',f)]),e,[(CCT,tt(f'Caso Maníaco do DF Parte {n}: {txt} 📁 {q} Comenta 1 pra sim, 2 pra não {CCH}')),(CCY,yt(ytt,f'{q} Créditos: Investigação Criminal. #casosdecrime #crime #truecrime','25'))]))
for f,e,n,txt,q in [('M','127332033055301632',1,'Advogada de 26 anos, mãe e recém-aprovada em concurso, some a caminho do trabalho em Brasília','Você lembra desse caso?'),
 ('T','127332033076273152',2,'Letícia aceita uma carona de transporte pirata às 7h30 e nunca chega ao trabalho','Você já pegou carona pirata?'),
 ('N','127332033084661760',3,'Uma câmera filma Letícia entrando no carro do suspeito e a placa é identificada','Você acha que a câmera resolveu o caso?')]:
    P.append((iso(H[('CC','IG',f)]),e,[(CCI,ig(f'Caso Maníaco do DF | Parte {n} 📁\n{txt}\n\n{q} Comenta 1 pra sim, 2 pra não 👇\n\n🎥 Investigação Criminal\n#casosdecrime #crime #investigacao'))]))
CH='#congo #africa #natureza #viagem #cortes'
for f,e,n,txt,q in [('M','126024601691627520',20,'o leopardo do Congo caça em três dimensões e é o último grande felino da selva','Você teria coragem de entrar nessa floresta?'),
 ('T','126024601700016128',21,'a câmera infravermelha revela as manchas escondidas do leopardo preto','Você sabia que ele tem manchas?'),
 ('N','126024601712599040',22,'o citaunga afunda na água e deixa só o focinho de fora para fugir','Você já tinha visto esse antílope?')]:
    P.append((iso(H[('FM','TTIG',f)]),e,[(FMT,tt(f'Congo Parte {n}: {txt} 🇨🇩 {q} Comenta 1 pra sim, 2 pra não {CH}')),(FMI,ig(f'Congo | Parte {n} 🇨🇩\n{txt[0].upper()+txt[1:]}\n\n{q} Comenta 1 pra sim, 2 pra não 👇\n\n🎥 Reino Selvagem\n{CH}'))]))
P.append((iso(H[('FM','YT','T')]),'127138597370990592',[(FMY,yt('O maior ataque da história da Somália matou 587 pessoas 🇸🇴 #shorts','Você iria pra lá? Comenta 1 pra sim, 2 pra não Créditos: Adilson está aqui. #viagem #curiosidades #shorts','19'))]))
P.append((iso(H[('FM','YT','N')]),'127150383075819520',[(FMY,yt('O trem descarrilou no interior da Rússia e o morador respondeu com ironia 🇷🇺 #shorts','Você faria essa viagem? Comenta 1 pra sim, 2 pra não Créditos: Adilson está aqui. #viagem #curiosidades #shorts','19'))]))
for f,e,n,txt,ytt,q in [('M','127123551387525120',4,'Corredores, perseguidores e estaladores: os estágios do infectado','Os estágios do infectado 🧟','Qual infectado te dá mais medo?'),
 ('T','127123551408496640',5,'A FEDRA governa com mão de ferro e faz nascer os Vagalumes','Como nasceram os Vagalumes 🔦','Você ficaria com a FEDRA ou com os Vagalumes?'),
 ('N','127123551429468160',6,'A carga de Joel e Tess é uma garota de 14 anos: Ellie','A carga é a Ellie 🎒','Você lembra da primeira cena da Ellie?')]:
    P.append((iso(H[('MH','IGYT',f)]),e,[(MHI,ig(f'Saga The Last of Us | Parte {n} 🍄\n{txt}\n\n{q} Comenta 1 pra sim, 2 pra não 👇\n\n🎥 PeeWee\n#thelastofus #games #cortes')),(MHY,yt(f'{ytt} | The Last of Us Parte {n} #shorts',f'{q} Créditos: PeeWee. #thelastofus #games','20'))]))
MH='#mente #ansiedade #autoconhecimento'
for f,e,g,q,ytt,can,conv in [('M','127103865740460032','Augusto Cury: o amor só continua se houver admiração 💑','Você concorda?','Sem admiração, o amor acaba 💑 #shorts','Joel Jota','Augusto Cury'),
 ('T','127134306648334336','Ana Beatriz tem pavor de quem faz qualquer coisa por sucesso 😨','Você conhece alguém assim?','Cuidado com quem faz tudo por sucesso 😨 #shorts','Divã Podcast','Ana Beatriz Barbosa'),
 ('N','127103865706905600','A pior solidão é a de quem abandona a si mesmo 🪞','Você já se sentiu assim?','A pior solidão 🪞 #shorts','Joel Jota','Augusto Cury')]:
    P.append((iso(H[('MP','ALL',f)]),e,[(MPT,tt(f'{g} {q} Comenta 1 pra sim, 2 pra não {MH} #cortes')),(MPI,ig(f'{g}\n\n{q} Comenta 1 pra sim, 2 pra não 👇\n\n🎙️ {can} • {conv}\n{MH} #cortes')),(MPY,yt(ytt,f'{q} Créditos: {can} ({conv}). {MH}','22'))]))
for f,e,g,conv,tag in [('M','127406757785505792','Fã xingou o Porchat de babaca e pediu desculpa assim que ele respondeu 😂','Fábio Porchat','fabioporchat'),
 ('T','127123579837485056','O dono da casa perdeu no Street Fighter e expulsou a turma toda 🎮😂','Rafael Portugal','rafaelportugal'),
 ('N','127224962037186561','Afonso Padilha e a conta das 17 Copas se o pai do Neymar fosse mais bravo ⚽😂','Afonso Padilha','afonsopadilha')]:
    P.append((iso(H[('CS','TTIG',f)]),e,[(CST,tt(f'{g} #{tag} #flowpodcast #humor #cortes')),(CSI,ig(f'{g}\n\n🎙️ Flow Podcast • {conv}\n#{tag} #flowpodcast #humor #cortes'))]))
json.dump(P,open('posts26.json','w'),ensure_ascii=False)
us=set(json.load(open('usados.json')))
for s,e,t in P: print(s,e,len(t),'USADO' if e in us else '')
