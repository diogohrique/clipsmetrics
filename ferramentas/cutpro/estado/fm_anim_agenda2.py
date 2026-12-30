import json,os,subprocess,urllib.request
from cp import r
V='/home/user/clipsmetrics/videos_skill/'
AV='Animação e narração feitas com IA; fatos conferidos em fontes públicas.'
def yt(t,d): return {'youtube':{'title':t,'description':d,'categoryId':'19','privacyStatus':'public','madeForKids':False}}
L=[('fm_dallol.mp4','2027-01-09T20:41:00Z',yt('O LUGAR MAIS QUENTE ONDE VIVE GENTE 🔥 #shorts',f'Dallol, na Etiópia: média de quase 35 °C no ano inteiro, chão abaixo do nível do mar e lagoas com pH abaixo de 1. E ainda tem gente trabalhando ali. Você aguentaria um dia lá? 👇\n\nSEGUE PRA MAIS LUGARES ASSIM 🌍\n\n{AV}\n#foradomapa #curiosidades #lugares #etiopia')),
   ('fm_bouvet.mp4','2027-01-12T20:27:00Z',yt('A ILHA ONDE ACHARAM UM BOTE VAZIO 🏝️ #shorts',f'Ilha Bouvet: a ilha mais isolada do mundo, coberta de gelo e sem moradores. Em 1964, a Marinha britânica achou ali um bote salva-vidas abandonado, e até hoje ninguém sabe de onde ele veio. Você passaria uma noite lá? 👇\n\nSEGUE PRA MAIS LUGARES ASSIM 🌍\n\n{AV}\n#foradomapa #curiosidades #lugares #misterio'))]
out=[]
for f,quando,meta in L:
    p=V+f;sz=os.path.getsize(p);dur=float(subprocess.run(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',p],capture_output=True,text=True).stdout)
    u=r('POST','/videos/upload',{'file_name':f,'file_size':sz,'content_type':'video/mp4','destination':'editor'})
    urllib.request.urlopen(urllib.request.Request(u['upload_url'],data=open(p,'rb').read(),headers={'Content-Type':'video/mp4'},method='PUT'),timeout=600)
    c=r('POST','/videos/upload/complete',{'video_id':u['video_id'],'file_name':f,'duration':dur,'width':1080,'height':1920,'destination':'editor'})
    post=r('POST','/posts',{'scheduled_at':quando,'videos':[{'edit_id':c['edit_id'],'targets':[{'connection_id':'123142800484728832','metadata':meta}]}]})
    pid=(post.get('post') or post).get('id');out.append([f,quando,pid,c['edit_id']]);print('ok',f,quando,pid)
a=json.load(open('animados_agendados.json'));json.dump(a+out,open('animados_agendados.json','w'))
