import json,os,subprocess,urllib.request
from cp import r
V='/home/user/clipsmetrics/videos_skill/'
AV='Animação e narração feitas com IA; fatos conferidos em fontes públicas.'
TT,IG,YT='123142841324666880','123143869264691200','123142800484728832'
def tt(t): return {'tiktok':{'title':t,'privacyLevel':'PUBLIC_TO_EVERYONE','isAigc':True}}
def ig(c): return {'instagram':{'caption':c,'shareToFeed':True}}
def yt(t,d): return {'youtube':{'title':t,'description':d,'categoryId':'19','privacyStatus':'public','madeForKids':False}}
H='#foradomapa #curiosidades #lugares #viagem'
C={'natron':('O lago vermelho que mumifica 🦩 Lago Natron, Tanzânia. Você tocaria essa água? 👇','O LAGO VERMELHO QUE MUMIFICA 🦩\n\nNo Lago Natron, na Tanzânia, a água queima a pele… e é ali que nascem 3 em cada 4 flamingos-pequenos do mundo.\n\nVocê tocaria essa água? 👇'),
 'centralia':('A cidade que queima por baixo 🔥 Centralia, EUA: fogo embaixo da terra há décadas. Você moraria aqui? 👇','A CIDADE QUE QUEIMA POR BAIXO 🔥\n\nCentralia, nos EUA: um incêndio numa mina de carvão nunca apagou. Mais de mil moradores… sobraram 5.\n\nVocê moraria aqui? 👇'),
 'dallol':('O lugar mais quente onde vive gente 🔥 Dallol, Etiópia. Você aguentaria um dia lá? 👇','O LUGAR MAIS QUENTE ONDE VIVE GENTE 🔥\n\nDallol, na Etiópia: quase 35 °C de média no ano e lagoas com pH abaixo de 1.\n\nVocê aguentaria um dia de trabalho lá? 👇'),
 'bouvet':('A ilha onde acharam um bote vazio 🏝️ Ilha Bouvet, a mais isolada do mundo. Você passaria uma noite lá? 👇','A ILHA ONDE ACHARAM UM BOTE VAZIO 🏝️\n\nIlha Bouvet: em 1964 acharam ali um bote salva-vidas abandonado. Até hoje ninguém sabe de onde veio.\n\nVocê passaria uma noite lá? 👇'),
 'darvaza':('O fogo no deserto que não apaga 🔥 Cratera de Darvaza, a Porta do Inferno. Você chegaria na beirada? 👇','O FOGO NO DESERTO QUE NÃO APAGA 🔥\n\nA cratera de Darvaza, no Turcomenistão, a "Porta do Inferno". E a história de como começou pode estar errada.\n\nVocê teria coragem de chegar na beirada? 👇'),
 'hashima':('A ilha navio que ficou vazia 🏚️ Hashima, Japão: mais de 5 mil moradores, hoje ninguém. Você visitaria? 👇','A ILHA NAVIO QUE FICOU VAZIA 🏚️\n\nHashima, no Japão: mais de 5 mil pessoas numa ilha de 480 metros. Em 1974, todos foram embora.\n\nVocê visitaria essa ilha? 👇')}
def capt(k): t,i=C[k]; return tt(t+' '+H), ig(i+'\n\nSEGUE PRA MAIS LUGARES ASSIM 🌍\n\n'+H)
def post(q,edit,targets):
    p=r('POST','/posts',{'scheduled_at':q,'videos':[{'edit_id':edit,'targets':targets}]});return (p.get('post') or p).get('id')
a=json.load(open('animados_agendados.json'));E={x[0].split('.')[0].replace('fm_',''):x for x in a}
out=[]
# 1) Natron: tira do YouTube em 03/01 e posta nas 3 redes em 04/01
r('DELETE','/posts/140472959202099200/items/140472959202099201')
t,i=capt('natron')
ytn=yt('O LAGO VERMELHO QUE MUMIFICA 🦩 #shorts',f'Lago Natron, na Tanzânia: água com pH 10,5 que queima a pele, pássaros conservados pelo sal… e é ali que nascem 3 em cada 4 flamingos-pequenos do mundo. Você tocaria essa água? 👇\n\nSEGUE PRA MAIS LUGARES ASSIM 🌍\n\n{AV}\n#foradomapa #curiosidades #lugares #natureza')
out.append(['fm_natron.mp4','2027-01-04T20:52:00Z',post('2027-01-04T20:52:00Z',E['natron'][3],[{'connection_id':TT,'metadata':t},{'connection_id':IG,'metadata':i},{'connection_id':YT,'metadata':ytn}]),E['natron'][3],'TT+IG+YT'])
# 2) Centralia, Dallol, Bouvet: TikTok + IG no mesmo horário do YouTube
for k in ['centralia','dallol','bouvet']:
    f,q,pid,ed=E[k][:4];t,i=capt(k)
    out.append([f,q,post(q,ed,[{'connection_id':TT,'metadata':t},{'connection_id':IG,'metadata':i}]),ed,'TT+IG'])
# 3) Darvaza e Hashima: sobe e agenda nas 3 redes
N=[('darvaza','2027-01-15T20:43:00Z','O FOGO NO DESERTO QUE NÃO APAGA 🔥 #shorts','Cratera de Darvaza, no Turcomenistão, a "Porta do Inferno": a história mais contada diz 1971, mas imagens de satélite sugerem que o fogo só começou nos anos 80. Você teria coragem de chegar na beirada? 👇'),
   ('hashima','2027-01-18T20:29:00Z','A ILHA NAVIO QUE FICOU VAZIA 🏚️ #shorts','Hashima, perto de Nagasaki: mais de 5 mil pessoas numa ilha de 480 metros, uma mina embaixo do mar e uma história pesada na Segunda Guerra. Em 1974, a ilha ficou vazia. Você visitaria? 👇')]
for k,q,ti,de in N:
    f=f'fm_{k}.mp4';p=V+f;sz=os.path.getsize(p);dur=float(subprocess.run(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',p],capture_output=True,text=True).stdout)
    u=r('POST','/videos/upload',{'file_name':f,'file_size':sz,'content_type':'video/mp4','destination':'editor'})
    urllib.request.urlopen(urllib.request.Request(u['upload_url'],data=open(p,'rb').read(),headers={'Content-Type':'video/mp4'},method='PUT'),timeout=600)
    c=r('POST','/videos/upload/complete',{'video_id':u['video_id'],'file_name':f,'duration':dur,'width':1080,'height':1920,'destination':'editor'})
    t,i=capt(k);y=yt(ti,de+f'\n\nSEGUE PRA MAIS LUGARES ASSIM 🌍\n\n{AV}\n'+H)
    out.append([f,q,post(q,c['edit_id'],[{'connection_id':TT,'metadata':t},{'connection_id':IG,'metadata':i},{'connection_id':YT,'metadata':y}]),c['edit_id'],'TT+IG+YT'])
for o in out: print('ok',o)
json.dump(a+out,open('animados_agendados.json','w'))
