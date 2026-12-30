import json,datetime as _dt
H={(c,g,f):x for c,g,f,x in json.load(open('horarios15.json'))}
def iso(m): return (_dt.datetime(2026,12,15,0,0)+_dt.timedelta(minutes=m+180)).strftime('%Y-%m-%dT%H:%M:00.000Z')
CCT,CCY,CCI='123052674177957888','123052937504751616','123052778268004352'
FMT,FMI,FMY='123142841324666880','123143869264691200','123142800484728832'
MHI,MHY='123143573926973440','123142522683392000'
def tt(t): return {'tiktok':{'title':t,'privacyLevel':'PUBLIC_TO_EVERYONE'}}
def ig(c): return {'instagram':{'caption':c,'shareToFeed':True}}
def yt(t,d,cat): return {'youtube':{'title':t,'description':d,'categoryId':cat,'privacyStatus':'public','madeForKids':False}}
CCH='#casosdecrime #crime #investigacao #truecrime'
posts=[]
for f,eid,parte,txt,q,ytt in [
 ('M','127316252791808000',10,'pessoas armadas vigiavam o velório do outro lado da rua','Você ficaria nesse velório?','Gente armada no velório | Caso Esposa Perversa Parte 10 #shorts'),
 ('T','127316257132912640',11,'ela fez o pai casar escondido e apareceu grávida do nada','Isso foi golpe?','O casamento escondido | Caso Esposa Perversa Parte 11 #shorts'),
 ('N','127316257145495552',12,'a esposa admite que planejou a morte do marido um mês antes','Você esperava essa confissão?','A confissão | Caso Esposa Perversa Parte 12 #shorts')]:
    posts.append((iso(H[('CC','TT',f)]),eid,[(CCT,tt(f'Caso Esposa Perversa Parte {parte}: {txt} 📁 {q} Comenta 1 pra sim, 2 pra não {CCH}')),
        (CCY,yt(ytt,f'{q} Créditos: Investigação Criminal. #casosdecrime #crime #truecrime','25'))]))
for f,eid,parte,txt,q in [('M','127316252686950400',7,'A filha conta que o pai sempre dizia que a esposa estava envolvida no crime','Você acreditaria nele?'),
 ('T','127316252712116224',8,'A vizinha ouve a esposa gritando ao telefone que três encapuzados mataram o marido','Você acreditaria nessa versão?'),
 ('N','127316252733087744',9,'O suspeito pergunta à vizinha se a câmera de segurança funciona','Você desconfiaria?')]:
    posts.append((iso(H[('CC','IG',f)]),eid,[(CCI,ig(f'Caso Esposa Perversa | Parte {parte} 📁\n{txt}\n\n{q} Comenta 1 pra sim, 2 pra não 👇\n\n🎥 Investigação Criminal\n#casosdecrime #crime #investigacao'))]))
FMH='#turcomenistao #viagem #curiosidades #cortes'
for f,eid,parte,txt,q in [('M','127316837230313472',47,'o país comparado à Coreia do Norte surpreende quem chega','Você esperava isso?'),
 ('T','127316841378480128',48,'na imigração, as fiscais usam vestido típico em vez de uniforme','Você já tinha visto isso?'),
 ('N','127316844037668864',49,'a vista 360 do alto do hotel mostra as montanhas iluminadas','Você visitaria?')]:
    posts.append((iso(H[('FM','TTIG',f)]),eid,[(FMT,tt(f'Turcomenistão Parte {parte}: {txt} 🇹🇲 {q} Comenta 1 pra sim, 2 pra não {FMH}')),
        (FMI,ig(f'Turcomenistão | Parte {parte} 🇹🇲\n{txt}\n\n{q} Comenta 1 pra sim, 2 pra não 👇\n\n🎥 Vou sem volta\n{FMH}'))]))
posts.append((iso(H[('FM','YT','T')]),'127332262395645952',[(FMY,yt('O avião atravessa a rua e o trânsito para em Gibraltar 🇬🇮 #shorts','Você atravessaria essa rua? Comenta 1 pra sim, 2 pra não Créditos: Bello Mundo. #viagem #curiosidades #shorts','19'))]))
posts.append((iso(H[('FM','YT','N')]),'127121561177694208',[(FMY,yt('Suíços compram Rolex verdadeiro e usam um falso na rua 🇨🇭 #shorts','Você faria isso? Comenta 1 pra sim, 2 pra não Créditos: Via Infinda. #viagem #curiosidades #shorts','19'))]))
for f,eid,parte,txt,ytt in [('M','127106313766961152',31,'Kratos perde o irmão Deimos e tatua as marcas dele no corpo','A tatuagem do Kratos 🔥'),
 ('T','127106313771155456',32,'Cercado pelos bárbaros, Kratos entrega a vida a Ares e vira seu servo','O pacto com Ares ⚔️'),
 ('N','127106317382451200',33,'A profecia aponta Loki como o culpado pelo Ragnarok','Loki e o Ragnarok 🐍')]:
    posts.append((iso(H[('MH','IGYT',f)]),eid,[(MHI,ig(f'Saga God of War | Parte {parte} ⚔️\n{txt}\n\nVocê conhecia essa parte? Comenta 1 pra sim, 2 pra não 👇\n\n🎥 PeeWee\n#godofwar #kratos #games #cortes')),
        (MHY,yt(f'{ytt} | God of War Parte {parte} #shorts','Você conhecia essa parte? Créditos: PeeWee. #godofwar #kratos #games','20'))]))
json.dump(posts,open('posts15.json','w'),ensure_ascii=False)
us=set(json.load(open('usados.json')))
for s,e,t in posts: print(s,e,'USADO' if e in us else '',list(t[0][1].values())[0].get('title') or list(t[0][1].values())[0].get('caption','')[:50].replace('\n',' '))
