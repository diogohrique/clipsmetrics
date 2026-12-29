import json,os,subprocess,urllib.request
from cp import r
V='/home/user/clipsmetrics/videos_skill/'
AV='Animação e narração feitas com IA; fatos conferidos em fontes públicas.'
def yt(t,d): return {'youtube':{'title':t,'description':d,'categoryId':'19','privacyStatus':'public','madeForKids':False}}
L=[('fm_natron.mp4','2027-01-03T20:37:00Z',yt('O LAGO VERMELHO QUE MUMIFICA 🦩 #shorts',f'Lago Natron, na Tanzânia: água com pH 10,5 que queima a pele, pássaros conservados pelo sal… e é ali que nascem 3 em cada 4 flamingos-pequenos do mundo. Você tocaria essa água? 👇\n\nSEGUE PRA MAIS LUGARES ASSIM 🌍\n\n{AV}\n#foradomapa #curiosidades #lugares #natureza')),
   ('fm_centralia.mp4','2027-01-06T20:23:00Z',yt('A CIDADE QUE QUEIMA POR BAIXO 🔥 #shorts',f'Centralia, Pensilvânia: um incêndio numa mina de carvão começou em 1962 e nunca apagou. A cidade tinha mais de mil moradores; no censo de 2020, sobravam 5. Você moraria aqui? 👇\n\nSEGUE PRA MAIS LUGARES ASSIM 🌍\n\n{AV}\n#foradomapa #curiosidades #lugares #cidadefantasma'))]
out=[]
for f,quando,meta in L:
    p=V+f;sz=os.path.getsize(p);dur=float(subprocess.run(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',p],capture_output=True,text=True).stdout)
    u=r('POST','/videos/upload',{'file_name':f,'file_size':sz,'content_type':'video/mp4','destination':'editor'})
    urllib.request.urlopen(urllib.request.Request(u['upload_url'],data=open(p,'rb').read(),headers={'Content-Type':'video/mp4'},method='PUT'),timeout=600)
    c=r('POST','/videos/upload/complete',{'video_id':u['video_id'],'file_name':f,'duration':dur,'width':1080,'height':1920,'destination':'editor'})
    post=r('POST','/posts',{'scheduled_at':quando,'videos':[{'edit_id':c['edit_id'],'targets':[{'connection_id':'123142800484728832','metadata':meta}]}]})
    pid=(post.get('post') or post).get('id');out.append([f,quando,pid,c['edit_id']]);print('ok',f,quando,pid)
a=json.load(open('animados_agendados.json'));json.dump(a+out,open('animados_agendados.json','w'))
