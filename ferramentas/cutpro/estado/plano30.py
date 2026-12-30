import json,datetime as _dt
H={(c,g,f):x for c,g,f,x in json.load(open('horarios30.json'))}
def iso(m): return (_dt.datetime(2026,12,30)+_dt.timedelta(minutes=m+180)).strftime('%Y-%m-%dT%H:%M:00.000Z')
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
 ('M','127332036561739776',16,'o psicólogo explica como ele foi aperfeiçoando o método a cada crime até virar um assassino em série','Em que momento alguém deveria ter percebido?','Como ele virou assassino em série | Caso Maníaco do DF Parte 16 #shorts'),
 ('T','127332036570128384',17,'o psicólogo reconstrói a armadilha: ponto de ônibus, carona mais barata e a vítima presa ao entrar no carro','Você já aceitou carona de desconhecido?','A armadilha da carona | Caso Maníaco do DF Parte 17 #shorts'),
 ('N','127332036582711296',18,'no trabalho ele era o cozinheiro gentil, e usava essa imagem para atrair as vítimas','Você confiaria nele se fosse seu colega?','A máscara do cozinheiro gentil | Caso Maníaco do DF Parte 18 #shorts')]:
    P.append((iso(H[('CC','TT',f)]),e,[(CCT,tt(f'Caso Maníaco do DF Parte {n}: {txt} 📁 {q} 👇 {CCH}')),(CCY,yt(ytt,f'{q} Créditos: Investigação Criminal. #casosdecrime #crime #truecrime','25'))]))
for f,e,n,txt,q in [('M','127332036519796736',13,'O psicólogo explica por que o assassino assume o crime menor e diz que não lembra do resto','Você acredita nesses apagões?'),
 ('T','127332036528185344',14,'O psicólogo afirma que nada começou aos 41 anos e que, solto, ele teria feito muito mais vítimas','Quantos crimes você acha que ficaram escondidos?'),
 ('N','127332036553351168',15,'A polícia acha na casa dele objetos que não eram da família e suspeita que eram lembranças das vítimas','O que esses objetos dizem sobre ele?')]:
    P.append((iso(H[('CC','IG',f)]),e,[(CCI,ig(f'Caso Maníaco do DF | Parte {n} 📁\n{txt}\n\n{q} 👇\n\n🎥 Investigação Criminal\n#casosdecrime #crime #investigacao'))]))
CH='#congo #africa #natureza #viagem #cortes'
for f,e,n,txt,q in [('M','126024691005136896',32,'os moradores já conheciam o macaco de juba loura, mas a ciência só confirmou a espécie em 2012','Quantos bichos você acha que a ciência ainda não conhece?'),
 ('T','126024691017719808',33,'uma ave do Congo foi descrita só com duas penas de museu e quase nunca é vista viva','Você acha que ainda dá para achar bichos assim?'),
 ('N','126024691051274240',34,'o peixe-boi africano mantém abertos os canais do rio Congo enquanto come','Você sabia que existe peixe-boi na África?')]:
    P.append((iso(H[('FM','TTIG',f)]),e,[(FMT,tt(f'Congo Parte {n}: {txt} 🇨🇩 {q} 👇 {CH}')),(FMI,ig(f'Congo | Parte {n} 🇨🇩\n{txt[0].upper()+txt[1:]}\n\n{q} 👇\n\n🎥 Reino Selvagem\n{CH}'))]))
for f,e,n,txt,ytt,q in [('M','127123556013842432',16,'Joel quase mata Henry antes de os dois se unirem contra os caçadores','Quase matou o aliado 🔫','Você confiaria no Henry?'),
 ('T','127123556018036736',17,'A sequência do sniper é tão difícil que o jogador admite ter errado os tiros','A fase do sniper 🎯','Qual fase do game mais te travou?'),
 ('N','127123556022231040',18,'A trama de Kathleen na série é criticada como perda de tempo','A Kathleen precisava existir? 🤔','Você gostou da Kathleen na série?')]:
    P.append((iso(H[('MH','IGYT',f)]),e,[(MHI,ig(f'Saga The Last of Us | Parte {n} 🍄\n{txt}\n\n{q} 👇\n\n🎥 PeeWee\n#thelastofus #games #cortes')),(MHY,yt(f'{ytt} | The Last of Us Parte {n} #shorts',f'{q} Créditos: PeeWee. #thelastofus #games','20'))]))
MH='#mente #ansiedade #autoconhecimento'
for f,e,g,q,ytt,can,conv in [('M','127153089001684992','Uma frase sua pode marcar seu filho pra sempre 🧒','Qual frase você ouviu na infância e nunca esqueceu?','Uma frase pode marcar seu filho 🧒 #shorts','Como Você Fez Isso?','Paulo Vieira'),
 ('T','128513801900916736','Ela deu um ultimato ao marido pra sair da empresa da família, e salvou a própria vida 💪','Você já precisou largar algo pra se salvar?','O ultimato que salvou a vida dela 💪 #shorts','Angela Sirino','Angela Sirino'),
 ('N','127213101703102464','O seu sofrimento não fica só em você: ele passa pros seus filhos 👨‍👩‍👧','O que você herdou da sua família que não quer passar adiante?','Seu sofrimento passa pros seus filhos 👨‍👩‍👧 #shorts','Lutz Podcast','Ana Claudia')]:
    T=[(MPT,tt(f'{g} {q} 👇 {MH} #cortes')),(MPY,yt(ytt,f'{q} Créditos: {can} ({conv}). {MH}','22'))]
    if f=='N': T.insert(1,(MPI,ig(f'{g}\n\n{q} 👇\n\n🎙️ {can} • {conv}\n{MH} #cortes')))
    P.append((iso(H[('MP','ALL',f)]),e,T))
for f,e,g,conv,tag in [('M','127406763787554816','Porchat e o Waze sem noção que sempre te leva parar em Nova Iguaçu 😂','Fábio Porchat','fabioporchat'),
 ('T','127406763795943424','O homem que vive pra ser o primeiro a comentar no UOL 😂','Fábio Porchat','fabioporchat'),
 ('N','127406768992686080','Porchat jura que o chip de banana tem gosto eterno de banana 😂','Fábio Porchat','fabioporchat')]:
    T=[(CST,tt(f'{g} #{tag} #flowpodcast #humor #cortes'))]
    if f=='N': T.append((CSI,ig(f'{g}\n\n🎙️ Flow Podcast • {conv}\n#{tag} #flowpodcast #humor #cortes')))
    P.append((iso(H[('CS','TTIG',f)]),e,T))
json.dump(P,open('posts30.json','w'),ensure_ascii=False)
us=set(json.load(open('usados.json')))
for s,e,t in P: print(s,e,len(t),'USADO' if e in us else '')
