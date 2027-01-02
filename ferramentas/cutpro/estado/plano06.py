import json,datetime as _dt
H={(c,g,f):x for c,g,f,x in json.load(open('horarios06.json'))}
def iso(m): return (_dt.datetime(2027,1,6)+_dt.timedelta(minutes=m+180)).strftime('%Y-%m-%dT%H:%M:00.000Z')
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
CT=[('M','127333280340639744','O árbitro que largava o jogo | Caso Shannon Melendi Parte 6 #shorts','Caso Shannon Melendi Parte 6: jogadores lembram do árbitro que abandonava o jogo pra seguir a Shannon 📁 Você teria percebido o perigo? 👇 '+CCH,'Você teria percebido o perigo?'),
 ('T','127303808673521664','O coronel admitiu tudo | Caso Clodimar Parte 6 #shorts','Caso Clodimar Parte 6: no dia em que seria homenageado, o coronel admite ao tio o que aconteceu com o menino 📁 Você acha que houve justiça? 👇 '+CCH,'Você acha que houve justiça?'),
 ('N','127302280638242816','O homem de máscara | Caso Idaho Parte 5 #shorts','Caso Idaho Parte 5: Dylan descreve o homem alto, de sobrancelhas grossas e máscara, que viu dentro da casa 📁 O que você faria no lugar dela? 👇 '+CCH,'O que você faria no lugar dela?')]
for f,e,ytt,ttt,q in CT:
    P.append((iso(H[('CC','TT',f)]),e,[(CCT,tt(ttt)),(CCY,yt(ytt,f'{q} Créditos: Investigação Criminal. #casosdecrime #crime #truecrime','25'))]))
for f,e,cab,txt,q in [('M','127333280328056832','Caso Shannon Melendi | Parte 5 📁','A ligação é rastreada até um telefone público a 32 km, e lá está o anel dela','O que você acha que isso significa?'),
 ('T','127303808660938752','Caso Clodimar | Parte 5 📁','Uma reportagem de 2021 contradiz a versão oficial sobre onde o menino morreu','Você confia na versão oficial?'),
 ('N','127302280634048512','Caso Idaho | Parte 4 📁','A câmera de um vizinho grava um som e um baque às 4h17 da madrugada','O que você acha que a câmera registrou?')]:
    P.append((iso(H[('CC','IG',f)]),e,[(CCI,ig(f'{cab}\n{txt}\n\n{q} 👇\n\n🎥 Investigação Criminal\n#casosdecrime #crime #investigacao'))]))
NK='#coreiadonorte #asia #lugaresproibidos #viagem #cortes';IS='#islandia #europa #natureza #viagem #cortes';SH='#somalia #africa #lugaresperigosos #viagem #cortes'
for f,e,tx,ix in [('M','127138597291298816',f'Somália Parte 2: em Mogadíscio, segurança custa 250 por dia e vem com quatro metralhadoras 🇸🇴 Você pagaria pra ir? 👇 {SH}',f'Somália | Parte 2 🇸🇴\nEm Mogadíscio, segurança custa 250 por dia e vem com quatro metralhadoras\n\nVocê pagaria pra ir? 👇\n\n🎥 Adilson está aqui\n{SH}'),
 ('T','127103691379052544',f'Coreia do Norte Parte 2: turista lá só anda com empresa autorizada pelo governo 🇰🇵 Você toparia essa regra? 👇 {NK}',f'Coreia do Norte | Parte 2 🇰🇵\nTurista lá só anda com empresa autorizada pelo governo\n\nVocê toparia essa regra? 👇\n\n🎥 Estevam Pelo Mundo\n{NK}'),
 ('N','127332187527319552',f'Islândia Parte 2: em Reykjavik o sol nasce às 11 da manhã e some 4 horas depois 🇮🇸 Você aguentaria esse inverno? 👇 {IS}',f'Islândia | Parte 2 🇮🇸\nEm Reykjavik o sol nasce às 11 da manhã e some 4 horas depois\n\nVocê aguentaria esse inverno? 👇\n\n🎥 Via Infinda\n{IS}')]:
    P.append((iso(H[('FM','TTIG',f)]),e,[(FMT,tt(tx)),(FMI,ig(ix))]))
for f,e,n,ytt,q in [('M','127123558387818496',37,'Joel virou Solid Snake no hospital 🔫','Qual fase te travou mais?'),
 ('T','127123558392012800',38,'A fase do hospital no modo mais difícil 😵','Você já zerou no punitivo?'),
 ('N','127123558396207104',39,'A escolha que dividiu os jogadores 💔','Você faria o mesmo que o Joel?')]:
    P.append((iso(H[('MH','IGYT',f)]),e,[(MHY,yt(f'{ytt} | The Last of Us Parte {n} #shorts',f'{q} Créditos: PeeWee. #thelastofus #games','20'))]))
MH='#mente #ansiedade #autoconhecimento';TAG='#cutpro #turma14depsicanalise #psicanalise @angelasirino'
for f,e,g,q,ytt,can,conv,serie in [('M','127134295009140736','Ela nunca enfrentou a mãe brava, e descobriu um jeito melhor 🤫','Como você lidava com as broncas em casa?','O jeito de escapar da bronca 🤫 #shorts','Divã Podcast','Ana Beatriz Barbosa','Pessoas difíceis | Parte 7: '),
 ('T','127134303154479104','A psicopata mais perigosa é a bonita e simpática 🐍','Você já se enganou com alguém assim?','A psicopata bonita 🐍 #shorts','Divã Podcast','Ana Beatriz Barbosa','Pessoas difíceis | Parte 8: ')]:
    P.append((iso(H[('MP','ALL',f)]),e,[(MPT,tt(f'{serie}{g} {q} 👇 {MH} #cortes')),(MPY,yt(ytt,f'{q} Créditos: {can} ({conv}). {MH}','22'))]))
g='A filha nasceu quatro dias depois da maior perda da vida dela 🤍';q='O que te ajudou a recomeçar depois de uma perda?'
P.append((iso(H[('MP','ALL','N')]),'128513801728950272',[(MPT,tt(f'{g} {q} 👇 {TAG} #mente #autoconhecimento')),(MPI,ig(f'{g}\n\n{q} 👇\n\n🎙️ Karina Bacchi • Angela Sirino\n{TAG} #mente #autoconhecimento')),(MPY,yt('Ela recomeçou quatro dias depois 🤍 #shorts',f'{q} 👇 Créditos: Karina Bacchi (Angela Sirino). {TAG} #mente #autoconhecimento','22'))]))
P.append((iso(1082),'127103871339855872',[(MPY,yt('Minhas filhas nunca me viram falar mal de ninguém 🏠 #shorts','O que seus filhos aprendem te ouvindo falar dos outros? Créditos: Joel Jota (Augusto Cury). '+MH,'22'))]))
for f,e,n,g in [('M','127123591061442560',10,'Ele se achou no quadro da Santa Ceia 🍷😂'),
 ('T','127123591065636864',11,'O brasileiro que vende chocolate em Buenos Aires virou sósia dele 🍫😂'),
 ('N','127123579933954048',12,'Ele pediu pra entrar de graça no show e o vocalista não reconheceu 🎸😂')]:
    T=[(CST,tt(f'Histórias do Rafael Portugal | Parte {n}: {g} #rafaelportugal #flowpodcast #humor #cortes'))]
    if f=='N': T.append((CSI,ig(f'{g}\n\n🎙️ Flow Podcast • Rafael Portugal\n#rafaelportugal #flowpodcast #humor #cortes')))
    P.append((iso(H[('CS','TTIG',f)]),e,T))
json.dump(P,open('posts06.json','w'),ensure_ascii=False)
import glob
hist=set()
for g2 in glob.glob('posts*.json'):
    if g2!='posts06.json': hist|={x[1] for x in json.load(open(g2))}
us=set(json.load(open('usados.json')))
for s,e,t in P:
    rep=(e in us or e in hist) and t[0][0] not in (CCI,MHI)
    print(s,e,len(t),'USADO' if rep else '')
