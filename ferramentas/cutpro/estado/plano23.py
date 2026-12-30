import json,datetime as _dt
H={(c,g,f):x for c,g,f,x in json.load(open('horarios23.json'))}
def iso(m): return (_dt.datetime(2026,12,23)+_dt.timedelta(minutes=m+180)).strftime('%Y-%m-%dT%H:%M:00.000Z')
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
 ('M','127286721058054144',22,'meia hora de atraso faz Leandro cair justo no estágio da vara do júri','Você acha que foi destino?','O estágio no júri | Caso Filho Herói Parte 22 #shorts'),
 ('T','127286721070637056',23,'no estágio, Leandro vê o processo do assassinato do pai parado há seis meses','Você teria coragem de abrir esse processo?','O processo parado | Caso Filho Herói Parte 23 #shorts'),
 ('N','127286721074831360',24,'a servidora do cartório se recusa a entregar o processo do pai ao filho','Você acha que ela fez certo?','O cartório | Caso Filho Herói Parte 24 #shorts')]:
    P.append((iso(H[('CC','TT',f)]),e,[(CCT,tt(f'Caso Filho Herói Parte {n}: {txt} 📁 {q} Comenta 1 pra sim, 2 pra não {CCH}')),(CCY,yt(ytt,f'{q} Créditos: Investigação Criminal. #casosdecrime #crime #truecrime','25'))]))
for f,e,n,txt,q in [('M','127286721032888320',19,'O policial diz ao jovem de 16 anos que é mais fácil ele achar Cícero do que a polícia','Você acredita que a polícia disse isso?'),
 ('T','127286721041276928',20,'Leandro admite que caçar o assassino do pai o fez esquecer o próprio luto','Você acha que ele deveria ter parado?'),
 ('N','127286721049665536',21,'Uma policial encontrada na praia ensina Leandro a cobrar o fórum toda semana','Você faria isso por anos?')]:
    P.append((iso(H[('CC','IG',f)]),e,[(CCI,ig(f'Caso Filho Herói | Parte {n} 📁\n{txt}\n\n{q} Comenta 1 pra sim, 2 pra não 👇\n\n🎥 Investigação Criminal\n#casosdecrime #crime #investigacao'))]))
CH='#congo #africa #natureza #viagem #cortes'
for f,e,n,txt,q in [('M','126024601603547136',11,'o elefante da floresta abre túneis verdes que passam de geração em geração','Você sabia que eles faziam isso?'),
 ('T','126024601624518656',12,'uma clareira de lama vira o ponto de encontro de todos os animais da selva','Você queria ver isso de perto?'),
 ('N','126024601632907264',13,'sem o elefante, boa parte das árvores da selva do Congo nem nasceria','Você imaginava isso?')]:
    P.append((iso(H[('FM','TTIG',f)]),e,[(FMT,tt(f'Congo Parte {n}: {txt} 🇨🇩 {q} Comenta 1 pra sim, 2 pra não {CH}')),(FMI,ig(f'Congo | Parte {n} 🇨🇩\n{txt[0].upper()+txt[1:]}\n\n{q} Comenta 1 pra sim, 2 pra não 👇\n\n🎥 Reino Selvagem\n{CH}'))]))
P.append((iso(H[('FM','YT','T')]),'127332262404034560',[(FMY,yt('John Lennon e Yoko Ono se casaram na pista do aeroporto de Gibraltar 🇬🇮 #shorts','Você sabia dessa? Comenta 1 pra sim, 2 pra não Créditos: Bello Mundo. #viagem #curiosidades #shorts','19'))]))
P.append((iso(H[('FM','YT','N')]),'127150383105179648',[(FMY,yt('A única mercearia dessa aldeia da Rússia está caindo aos pedaços 🇷🇺 #shorts','Você moraria numa aldeia assim? Comenta 1 pra sim, 2 pra não Créditos: Adilson está aqui. #viagem #curiosidades #shorts','19'))]))
for f,e,n,txt,ytt,q in [('M','127120378241355776',22,'Jill derrota o Nemesis e escapa pouco antes de Raccoon City ser destruída por uma bomba nuclear','O fim de Raccoon City ☢️','Você lembra desse final?'),
 ('T','127120378249744384',23,'Miguel elege o Resident Evil 3 o melhor da saga só pelo medo do Nemesis','O melhor por causa do medo 😨','Qual é o seu favorito?'),
 ('N','127120378258132992',24,'Em Code Veronica, a Alexia era o Alfred de peruca','A peruca do Alfred 😂','Você sabia dessa?')]:
    P.append((iso(H[('MH','IGYT',f)]),e,[(MHI,ig(f'Saga Resident Evil | Parte {n} 🧟\n{txt}\n\n{q} Comenta 1 pra sim, 2 pra não 👇\n\n🎥 PeeWee\n#residentevil #games #cortes')),(MHY,yt(f'{ytt} | Resident Evil Parte {n} #shorts',f'{q} Créditos: PeeWee. #residentevil #games','20'))]))
for f,e,g,q,ytt in [('M','127550166802235392','Ela se apaixonou pelo cliente tímido do banco e estão casados até hoje 💍','Você acredita em amor assim?','Se apaixonou no banco 💍 #shorts'),
 ('T','127550172712009728','Xingada na fila, ela respondeu oferecendo um copo d’água 💧','Você teria essa calma?','Respondeu com um copo d’água 💧 #shorts'),
 ('N','127550166860955648','O tanquinho e o carro dos sonhos nasceram de uma humilhação 🚗','Você já correu atrás de algo pra provar algo pra alguém?','A meta nasceu da humilhação 🚗 #shorts')]:
    P.append((iso(H[('MP','ALL',f)]),e,[(MPT,tt(f'{g} {q} Comenta 1 pra sim, 2 pra não {AH}')),(MPI,ig(f'{g}\n\n{q} Comenta 1 pra sim, 2 pra não 👇\n\n{AH}')),(MPY,yt(ytt,f'{q} Comenta 1 pra sim, 2 pra não {AH}','22'))]))
for f,e,g,q in [('M','127554155400790016','Empresária, ela trocou o palco de 50 mil pessoas para cuidar de 10 🎤','Você faria essa troca?'),
 ('T','127554155375624192','Na aula de psicanálise, ela respondeu Freud com um versículo 📖','Você teria coragem?'),
 ('N','127554158097727488','Por anos ela escondeu que era psicanalista 🤫','Você entende o medo dela?')]:
    P.append((iso(H[('CS','TTIG',f)]),e,[(CST,tt(f'{g} {q} Comenta 1 pra sim, 2 pra não {AH}')),(CSI,ig(f'{g}\n\n{q} Comenta 1 pra sim, 2 pra não 👇\n\n{AH}'))]))
json.dump(P,open('posts23.json','w'),ensure_ascii=False)
us=set(json.load(open('usados.json')))
for s,e,t in P: print(s,e,len(t),'USADO' if e in us else '')
