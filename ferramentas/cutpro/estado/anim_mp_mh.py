import json,os,subprocess,urllib.request,sys
from cp import r
V='/home/user/clipsmetrics/videos_skill/'
AV='Animação e narração feitas com IA; fatos conferidos em fontes públicas.'
def tt(t): return {'tiktok':{'title':t,'privacyLevel':'PUBLIC_TO_EVERYONE','isAigc':True}}
def ig(c): return {'instagram':{'caption':c,'shareToFeed':True}}
def yt(t,d,cat): return {'youtube':{'title':t,'description':d,'categoryId':cat,'privacyStatus':'public','madeForKids':False}}
MH_='#mente #ansiedade #autoconhecimento'
J={'mp':('mp_boanoticia.mp4','2027-01-05T23:31:00Z',[
  ('122704531288621056',tt('Não é na dor que você descobre quem fica 💛 O teste da boa notícia. Quem foi a primeira pessoa que vibrou com a sua última conquista? 👇 '+MH_+' #amizade')),
  ('122705564513472512',ig('NÃO É NA DOR QUE VOCÊ DESCOBRE QUEM FICA 💛\n\nConta uma boa notícia e repara na reação: "que bom" e muda de assunto, aponta o problema… ou vibra com você.\n\nQuem foi a primeira pessoa que vibrou com a sua última conquista? 👇\n\nSEGUE PRA MAIS 🧠\n'+MH_+' #amizade')),
  ('122709920398835712',yt('Não é na dor que você descobre quem fica 💛 #shorts','Quem foi a primeira pessoa que vibrou com a sua última conquista? 👇\n\nSó cerca de metade das amizades é de mão dupla (Almaatouq e outros, PLOS ONE, 2016), e a reação às boas notícias pesa nas relações próximas (Gable e outros).\n\n'+AV+'\n'+MH_,'22'))]),
 'mh':('mh_gta6.mp4','2027-01-06T22:46:00Z',[
  ('123143573926973440',ig('O JOGO QUE FOI HACKEADO DE UM QUARTO DE HOTEL 🎮\n\nO vazamento de 2022, o trailer recordista, 2 adiamentos e quase 4 bilhões de dólares até o 1º dia.\n\nVocê esperou pelo GTA 6 ou já tá jogando? 👇\n\n#gta6 #gtavi #games #rockstar')),
  ('123142522683392000',yt('O JOGO QUE FOI HACKEADO DE UM QUARTO DE HOTEL | GTA 6 #shorts','Você esperou pelo GTA 6 ou já tá jogando? 👇\n\nA história do GTA 6 até sair: o vazamento de 2022, o recorde do trailer no Guinness, os adiamentos e as vendas do lançamento (segundo a Rockstar).\n\n'+AV+'\n#gta6 #games #rockstar','20'))])}
out=[]
for k in sys.argv[1:]:
    f,q,alvos=J[k];p=V+f;sz=os.path.getsize(p);dur=float(subprocess.run(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',p],capture_output=True,text=True).stdout)
    u=r('POST','/videos/upload',{'file_name':f,'file_size':sz,'content_type':'video/mp4','destination':'editor'})
    urllib.request.urlopen(urllib.request.Request(u['upload_url'],data=open(p,'rb').read(),headers={'Content-Type':'video/mp4'},method='PUT'),timeout=600)
    c=r('POST','/videos/upload/complete',{'video_id':u['video_id'],'file_name':f,'duration':dur,'width':1080,'height':1920,'destination':'editor'})
    post=r('POST','/posts',{'scheduled_at':q,'videos':[{'edit_id':c['edit_id'],'targets':[{'connection_id':cid,'metadata':m} for cid,m in alvos]}]})
    pid=(post.get('post') or post).get('id');out.append([f,q,pid,c['edit_id']]);print('ok',f,q,pid)
a=json.load(open('animados_agendados.json'));json.dump(a+out,open('animados_agendados.json','w'))
