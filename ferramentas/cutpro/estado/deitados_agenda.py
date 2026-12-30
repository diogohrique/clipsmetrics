import json,os,subprocess,urllib.request
from cp import r
V='/home/user/clipsmetrics/videos_skill/deitados/'
def yt(t,d,cat): return {'youtube':{'title':t,'description':d,'categoryId':cat,'privacyStatus':'public','madeForKids':False}}
AV='Animação e narração feitas com IA; fatos conferidos em fontes públicas.'
L=[('deitado_cc_monalisa.mp4','2027-01-04T22:23:00Z','123052937504751616',yt('Ele roubou a Mona Lisa e escondeu por mais de 2 anos',f'Em 1911, um funcionário do Louvre saiu com a Mona Lisa debaixo do braço, e o museu demorou mais de um dia para perceber. A história completa do roubo que transformou o quadro no mais famoso do mundo. Você acha que ele agiu sozinho? 👇\n\n{AV}\nFoto da capa: Mona Lisa, Detroit Publishing Co., Library of Congress (domínio público).\n#casosdecrime #monalisa #historia #truecrime','25')),
 ('deitado_mh_tetris.mp4','2027-01-05T22:38:00Z','123142522683392000',yt('O criador do Tetris ficou mais de 10 anos sem ganhar nada',f'Como um jogo feito num computador soviético atravessou a Cortina de Ferro, virou febre no Game Boy e só depois de mais de uma década deu dinheiro ao próprio criador, Alexey Pajitnov. Qual foi o seu recorde no Tetris? 👇\n\n{AV}\nFoto da capa: The Kremlin, Moscow, Library of Congress (domínio público).\n#modohype #tetris #games #historia','20')),
 ('deitado_mp_disney.mp4','2027-01-06T22:11:00Z','122709920398835712',yt('Perdeu tudo, até o próprio personagem: a virada de Walt Disney',f'Antes do Mickey, Walt Disney faliu com o primeiro estúdio e perdeu o próprio personagem para o distribuidor. A história de quem recomeçou do zero e virou o maior nome da animação. Qual foi a sua maior virada? 👇\n\n{AV}\n#menteprospera #superacao #waltdisney #historia','27')),
 ('deitado_fm_pripyat.mp4','2027-01-07T22:47:00Z','123142800484728832',yt('A cidade que parou no tempo há 40 anos (Chernobyl)',f'Em 1986, os moradores de Pripyat saíram achando que voltariam em 3 dias. Nunca voltaram. A história da cidade fantasma ao lado de Chernobyl, do acidente até hoje. Você teria coragem de visitar? 👇\n\n{AV}\n#foradomapa #chernobyl #pripyat #curiosidades','19'))]
out=[]
for f,quando,cid,m in L:
    p=V+f;sz=os.path.getsize(p);dur=float(subprocess.run(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',p],capture_output=True,text=True).stdout)
    u=r('POST','/videos/upload',{'file_name':f,'file_size':sz,'content_type':'video/mp4','destination':'editor'})
    urllib.request.urlopen(urllib.request.Request(u['upload_url'],data=open(p,'rb').read(),headers={'Content-Type':'video/mp4'},method='PUT'),timeout=900)
    c=r('POST','/videos/upload/complete',{'video_id':u['video_id'],'file_name':f,'duration':dur,'width':1920,'height':1080,'destination':'editor'})
    post=r('POST','/posts',{'scheduled_at':quando,'videos':[{'edit_id':c['edit_id'],'targets':[{'connection_id':cid,'metadata':m}]}]})
    pid=(post.get('post') or post).get('id');out.append([f,quando,pid,c['edit_id']]);print('ok',f,quando,pid,c['edit_id'])
json.dump(out,open('deitados_agendados.json','w'))
