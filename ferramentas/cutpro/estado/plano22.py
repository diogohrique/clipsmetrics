import json,datetime as _dt
H={(c,g,f):x for c,g,f,x in json.load(open('horarios22.json'))}
def iso(m): return (_dt.datetime(2026,12,22)+_dt.timedelta(minutes=m+180)).strftime('%Y-%m-%dT%H:%M:00.000Z')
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
 ('M','127286721032888320',19,'o policial diz ao jovem de 16 anos que é mais fácil ele achar Cícero do que a polícia','Você acredita que a polícia disse isso?','"Mais fácil você achar" | Caso Filho Herói Parte 19 #shorts'),
 ('T','127286721041276928',20,'Leandro admite que caçar o assassino do pai o fez esquecer o próprio luto','Você acha que ele deveria ter parado?','O luto esquecido | Caso Filho Herói Parte 20 #shorts'),
 ('N','127286721049665536',21,'uma policial encontrada na praia ensina Leandro a cobrar o fórum toda semana','Você faria isso por anos?','O conselho da policial | Caso Filho Herói Parte 21 #shorts')]:
    P.append((iso(H[('CC','TT',f)]),e,[(CCT,tt(f'Caso Filho Herói Parte {n}: {txt} 📁 {q} Comenta 1 pra sim, 2 pra não {CCH}')),(CCY,yt(ytt,f'{q} Créditos: Investigação Criminal. #casosdecrime #crime #truecrime','25'))]))
for f,e,n,txt,q in [('M','127286721011916801',16,'Cícero persegue o casal de moto até a delegacia e atira pelas costas','Você acha que ele planejou tudo?'),
 ('T','127286721016111104',17,'Sozinho, Leandro vai atrás de Cícero e o vizinho conta que ele fugiu de mochila','Você teria coragem de ir sozinho?'),
 ('N','127286721024499712',18,'Leandro corria 7 km por dia só para passar na frente da casa do assassino do pai','Você faria o mesmo no lugar dele?')]:
    P.append((iso(H[('CC','IG',f)]),e,[(CCI,ig(f'Caso Filho Herói | Parte {n} 📁\n{txt}\n\n{q} Comenta 1 pra sim, 2 pra não 👇\n\n🎥 Investigação Criminal\n#casosdecrime #crime #investigacao'))]))
CH='#congo #africa #natureza #viagem #cortes'
for f,e,n,txt,q in [('M','126024601561604096',8,'o macho prateado impõe respeito sem precisar brigar','Você chegaria perto dele?'),
 ('T','126024601574187008',9,'10 milhões de morcegos pousam num espaço do tamanho de dois campos de futebol','Você teria coragem de ver isso de perto?'),
 ('N','126024601595158528',10,'os morcegos do Congo replantam florestas inteiras da África','Você sabia disso?')]:
    P.append((iso(H[('FM','TTIG',f)]),e,[(FMT,tt(f'Congo Parte {n}: {txt} 🇨🇩 {q} Comenta 1 pra sim, 2 pra não {CH}')),(FMI,ig(f'Congo | Parte {n} 🇨🇩\n{txt[0].upper()+txt[1:]}\n\n{q} Comenta 1 pra sim, 2 pra não 👇\n\n🎥 Reino Selvagem\n{CH}'))]))
P.append((iso(H[('FM','YT','T')]),'127121561295134720',[(FMY,yt('Esse vilarejo da Suíça inspirou Valfenda do Senhor dos Anéis 🇨🇭 #shorts','Você moraria aqui? Comenta 1 pra sim, 2 pra não Créditos: Via Infinda. #viagem #curiosidades #shorts','19'))]))
P.append((iso(H[('FM','YT','N')]),'127138597366796288',[(FMY,yt('Ele saiu do al-Shabaab e virou engenheiro-chefe na Somália 🇸🇴 #shorts','Você daria uma segunda chance? Comenta 1 pra sim, 2 pra não Créditos: Adilson está aqui. #viagem #curiosidades #shorts','19'))]))
for f,e,n,txt,ytt,q in [('M','127120376202924032',19,'Para muitos fãs, Resident Evil 2 é o melhor jogo da franquia','O melhor da saga? 🏆','Você concorda?'),
 ('T','127120376215506944',20,'O Nemesis persegue Jill e caça todos os membros da S.T.A.R.S.','A caçada do Nemesis 😱','O Nemesis te dava medo?'),
 ('N','127120376219701248',21,'Carlos Oliveira não é brasileiro, e a resenha sobre ele rende','Carlos não é brasileiro 🇧🇷','Você achava que ele era brasileiro?')]:
    P.append((iso(H[('MH','IGYT',f)]),e,[(MHI,ig(f'Saga Resident Evil | Parte {n} 🧟\n{txt}\n\n{q} Comenta 1 pra sim, 2 pra não 👇\n\n🎥 PeeWee\n#residentevil #games #cortes')),(MHY,yt(f'{ytt} | Resident Evil Parte {n} #shorts',f'{q} Créditos: PeeWee. #residentevil #games','20'))]))
for f,e,g,q,ytt in [('M','128513816681644032','Ela fez um evento para 5 mil mulheres só em troca de divulgação 🎤','Você faria isso pelo seu sonho?','Evento para 5 mil mulheres 🎤 #shorts'),
 ('T','128513816786501632','Ela alugou uma casa de 1.200 m² só para a mentoria 🏡','Você arriscaria assim?','Uma casa de 1.200 m² 🏡 #shorts'),
 ('N','128513789569662976','O marido se apaixonou porque ela amava mais a Deus do que a ele 💍','Você entende isso?','Ela amava mais a Deus 💍 #shorts')]:
    P.append((iso(H[('MP','ALL',f)]),e,[(MPT,tt(f'{g} {q} Comenta 1 pra sim, 2 pra não {AH}')),(MPI,ig(f'{g}\n\n{q} Comenta 1 pra sim, 2 pra não 👇\n\n{AH}')),(MPY,yt(ytt,f'{q} Comenta 1 pra sim, 2 pra não {AH}','22'))]))
g,q='Ela propôs ficar solteira esperando Jesus 😂','Você faria isso?'
P.append((iso(H[('CS','TTIG','N')]),'128513789552885760',[(CST,tt(f'{g} {q} Comenta 1 pra sim, 2 pra não {AH}')),(CSI,ig(f'{g}\n\n{q} Comenta 1 pra sim, 2 pra não 👇\n\n{AH}'))]))
json.dump(P,open('posts22.json','w'),ensure_ascii=False)
us=set(json.load(open('usados.json')))
for s,e,t in P: print(s,e,len(t),'USADO' if e in us else '')
