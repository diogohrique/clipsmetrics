import json,datetime as _dt
H={(c,g,f):x for c,g,f,x in json.load(open('horarios24.json'))}
def iso(m): return (_dt.datetime(2026,12,24)+_dt.timedelta(minutes=m+180)).strftime('%Y-%m-%dT%H:%M:00.000Z')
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
 ('M','127286726632284160',25,'ao abrir o processo, Leandro vê a foto do pai e pensa em desistir de tudo','Você teria continuado?','A foto no processo | Caso Filho Herói Parte 25 #shorts'),
 ('T','127286726640672768',26,'numa pescaria, um carona revela sem saber onde Cícero estava escondido','Você acredita nessa coincidência?','A pescaria | Caso Filho Herói Parte 26 #shorts'),
 ('N','127286726644867072',27,'Leandro espera 10 anos em silêncio para o assassino do pai baixar a guarda','Você teria essa paciência?','10 anos de espera | Caso Filho Herói Parte 27 #shorts')]:
    P.append((iso(H[('CC','TT',f)]),e,[(CCT,tt(f'Caso Filho Herói Parte {n}: {txt} 📁 {q} Comenta 1 pra sim, 2 pra não {CCH}')),(CCY,yt(ytt,f'{q} Créditos: Investigação Criminal. #casosdecrime #crime #truecrime','25'))]))
for f,e,n,txt,q in [('M','127286721058054144',22,'Meia hora de atraso faz Leandro cair justo no estágio da vara do júri','Você acha que foi destino?'),
 ('T','127286721070637056',23,'No estágio, Leandro vê o processo do assassinato do pai parado há seis meses','Você teria coragem de abrir esse processo?'),
 ('N','127286721074831360',24,'A servidora do cartório se recusa a entregar o processo do pai ao filho','Você acha que ela fez certo?')]:
    P.append((iso(H[('CC','IG',f)]),e,[(CCI,ig(f'Caso Filho Herói | Parte {n} 📁\n{txt}\n\n{q} Comenta 1 pra sim, 2 pra não 👇\n\n🎥 Investigação Criminal\n#casosdecrime #crime #investigacao'))]))
CH='#congo #africa #natureza #viagem #cortes'
for f,e,n,txt,q in [('T','126024601645490176',15,'o okapi era tratado como lenda e é parente da girafa, não da zebra','Você já tinha visto esse animal?'),
 ('N','126024601653878784',16,'as listras do okapi fazem ele sumir na penumbra da selva','Você conseguiria achar ele?')]:
    P.append((iso(H[('FM','TTIG',f)]),e,[(FMT,tt(f'Congo Parte {n}: {txt} 🇨🇩 {q} Comenta 1 pra sim, 2 pra não {CH}')),(FMI,ig(f'Congo | Parte {n} 🇨🇩\n{txt[0].upper()+txt[1:]}\n\n{q} Comenta 1 pra sim, 2 pra não 👇\n\n🎥 Reino Selvagem\n{CH}'))]))
P.append((iso(H[('FM','YT','T')]),'127138597345824769',[(FMY,yt('Na Somália, o guia conta que um comissário foi explodido na noite anterior 🇸🇴 #shorts','Você viajaria pra lá? Comenta 1 pra sim, 2 pra não Créditos: Adilson está aqui. #viagem #curiosidades #shorts','19'))]))
P.append((iso(H[('FM','YT','N')]),'127103691437772800',[(FMY,yt('O museu de guerra da Coreia do Norte é a Disney de quem curte guerra 🇰🇵 #shorts','Você visitaria? Comenta 1 pra sim, 2 pra não Créditos: Estevam Pelo Mundo. #viagem #curiosidades #shorts','19'))]))
for f,e,n,txt,ytt,q in [('M','127120378258132993',25,'A cena do galão de Code Veronica foi copiada e detonada nos filmes','A cena do galão 🎬','Você lembra dessa cena?'),
 ('T','127120378262327296',26,'Léo detona o diretor dos filmes por adaptar os games de um jeito ruim','Os filmes estragaram? 🎥','Você gosta dos filmes?'),
 ('N','127120378270715904',27,'Em todos os jogos, o Wesker só quer uma amostra de vírus','O plano do Wesker 🕶️','Qual o melhor vilão da saga?')]:
    P.append((iso(H[('MH','IGYT',f)]),e,[(MHI,ig(f'Saga Resident Evil | Parte {n} 🧟\n{txt}\n\n{q} Comenta 1 pra sim, 2 pra não 👇\n\n🎥 PeeWee\n#residentevil #games #cortes')),(MHY,yt(f'{ytt} | Resident Evil Parte {n} #shorts',f'{q} Créditos: PeeWee. #residentevil #games','20'))]))
MH='#mente #ansiedade #autoconhecimento'
for f,e,g,q,ytt,can,conv in [('M','127103875186032640','Augusto Cury dava mais atenção aos pacientes que chegavam sem dinheiro 🩺','Você admira isso?','Ele atendia melhor quem não podia pagar 🩺 #shorts','Joel Jota','Augusto Cury'),
 ('T','127134298830151680','Jovens estão levando pai e mãe pra entrevista de emprego 😳','Você já viu isso acontecer?','Levou os pais na entrevista 😳 #shorts','Divã Podcast','Ana Beatriz Barbosa'),
 ('N','127103876897308672','O recado de Augusto Cury para 8 bilhões de pessoas 🌎','Você concorda com ele?','O recado para 8 bilhões 🌎 #shorts','Joel Jota','Augusto Cury')]:
    P.append((iso(H[('MP','ALL',f)]),e,[(MPT,tt(f'{g} {q} Comenta 1 pra sim, 2 pra não {MH} #cortes')),(MPI,ig(f'{g}\n\n{q} Comenta 1 pra sim, 2 pra não 👇\n\n🎙️ {can} • {conv}\n{MH} #cortes')),(MPY,yt(ytt,f'{q} Créditos: {can} ({conv}). {MH}','22'))]))
for f,e,g,conv,tag in [('M','127123586535788544','Rafael Portugal escapou de apanhar dando a única pizza pro valentão 🍕😂','Rafael Portugal','rafaelportugal'),
 ('T','127406763837886464','Porchat deu esporro na Tatá e ela ligou das Maldivas agradecendo 😂','Fábio Porchat','fabioporchat'),
 ('N','127123586615480321','Rafael Portugal explica o pobre nível dois e o cachorro-quente dividido 🌭😂','Rafael Portugal','rafaelportugal')]:
    P.append((iso(H[('CS','TTIG',f)]),e,[(CST,tt(f'{g} #{tag} #flowpodcast #humor #cortes')),(CSI,ig(f'{g}\n\n🎙️ Flow Podcast • {conv}\n#{tag} #flowpodcast #humor #cortes'))]))
json.dump(P,open('posts24.json','w'),ensure_ascii=False)
us=set(json.load(open('usados.json')))
for s,e,t in P: print(s,e,len(t),'USADO' if e in us else '')
