import sys,json,time;sys.path.insert(0,'.')
from cp import *
MPT,MPI,MPY='122704531288621056','122705564513472512','122709920398835712'
MH='#mente #ansiedade #autoconhecimento'
def meta(g,q,ytt,can,conv):
    return {MPT:{'tiktok':{'title':f'{g} {q} 👇 {MH} #cortes','privacyLevel':'PUBLIC_TO_EVERYONE'}},
            MPI:{'instagram':{'caption':f'{g}\n\n{q} 👇\n\n🎙️ {can} • {conv}\n{MH} #cortes','shareToFeed':True}},
            MPY:{'youtube':{'title':ytt,'description':f'{q} Créditos: {can} ({conv}). {MH}','categoryId':'22','privacyStatus':'public','madeForKids':False}}}
T={
'137169693076754432':('127024992440950784','Quem foi criado por um narcisista não precisa virar um 🪞','Você já percebeu algum padrão da sua família em você?','Filho de narcisista não precisa virar narcisista 🪞 #shorts','PodPeople','Ana Beatriz Barbosa'),
'137169694150500352':('127103865736265728','Cury: nos votos de casamento, todo mundo promete o que não consegue cumprir 💍','Qual promessa você fez e não conseguiu cumprir?','Os votos de casamento são uma mentira bonita 💍 #shorts','Joel Jota','Augusto Cury'),
'137531325548199936':('127213101623410688','O marido fez 88 cirurgias e ela perdeu quase tudo, mas reconstruiu a vida 💪','O que te manteria de pé numa situação dessas?','88 cirurgias e ela não desistiu 💪 #shorts','Lutz Podcast','Ana Claudia'),
'137893552608382976':('128513801993191424','Ela faliu e foi julgada até pelas pessoas da igreja 💔','Quem ficou do seu lado quando tudo deu errado?','Quando você cai, descobre quem é quem 💔 #shorts','Karina Bacchi','Angela Sirino'),
'138256031008038912':('127153089060405248','Se alguém diz que teve uma infância sem trauma nenhum, desconfie 🧒','Qual marca da sua infância você carrega até hoje?','Infância sem trauma nenhum? Desconfie 🧒 #shorts','Como Você Fez Isso?','Paulo Vieira'),
'138256034241843200':('127213101677936640','Na sala de espera da UTI, uma risada mudou tudo pra ela 😂','Quem é a pessoa que te faz rir nos piores dias?','A risada na sala da UTI 😂 #shorts','Lutz Podcast','Ana Claudia'),
'138256037530181632':('127153070676770816','Paulo Vieira: a traição na vida adulta repete a promessa que o pai não cumpriu 💔','Você acha que repete algo que viveu com seus pais?','A traição repete a promessa do pai 💔 #shorts','Como Você Fez Isso?','Paulo Vieira'),
}
for pid,(e,g,q,ytt,can,conv) in list(T.items())[1:]:
    p=r('GET',f'/posts/{pid}');p=p.get('post',p);M=meta(g,q,ytt,can,conv)
    items=[{'item_id':i['id'],'edit_id':e,'connection_id':i['connection_id'],'metadata':M[i['connection_id']]} for i in p['items']]
    try:
        x=r('PATCH',f'/posts/{pid}',{'items':items});x=x.get('post',x)
        print(pid,[ (i['edit_id']==e, i['status']) for i in x['items']])
    except Exception as er: print(pid,'ERRO',getattr(er,'code',''),er.read()[:300] if hasattr(er,'read') else er)
    if '--one' in sys.argv: break
    time.sleep(0.5)
