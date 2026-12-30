import json,os,subprocess,urllib.request
from cp import r
V='/home/user/clipsmetrics/videos_skill/longos/'
def tt(t): return {'tiktok':{'title':t,'privacyLevel':'PUBLIC_TO_EVERYONE','isAigc':True}}
def ig(c): return {'instagram':{'caption':c,'shareToFeed':True}}
def yt(t,d,cat): return {'youtube':{'title':t,'description':d,'categoryId':cat,'privacyStatus':'public','madeForKids':False}}
AV='Animação e narração feitas com IA; fatos conferidos em fontes públicas.'
L=[('longo_mp_frankl.mp4','2026-12-29T23:10:00Z',[
  ('122704531288621056',tt('Tiraram tudo dele, menos isso 🧠 A história de Viktor Frankl. O que te faz levantar da cama nos dias difíceis? 👇 #menteprospera #motivacao #superacao #viktorfrankl')),
  ('122705564513472512',ig('Tiraram tudo dele, menos isso 🧠\n\nA história de Viktor Frankl e a única coisa que ninguém tira de você.\n\nO que te faz levantar da cama nos dias difíceis? 👇\n\n#menteprospera #motivacao #superacao #viktorfrankl')),
  ('122709920398835712',yt('TIRARAM TUDO DELE, MENOS ISSO | Viktor Frankl',f'A história de Viktor Frankl, o psiquiatra que sobreviveu aos campos de concentração e escreveu Em Busca de Sentido. O que te faz levantar da cama nos dias difíceis? 👇\n\n{AV}\n#menteprospera #motivacao #superacao','27'))]),
 ('longo_cc_trem.mp4','2026-12-30T23:02:00Z',[
  ('123052674177957888',tt('Pararam um trem e levaram 2,6 milhões 🚂 O Grande Roubo do Trem de 1963 e o ladrão que fugiu pro Rio. Crime perfeito ou mal planejado? 👇 #casosdecrime #crime #truecrime #historia')),
  ('123052937504751616',yt('PARARAM UM TREM E LEVARAM 2,6 MILHÕES: O ROUBO DO SÉCULO',f'O Grande Roubo do Trem de 1963, na Inglaterra: o sinal coberto com uma luva, o esconderijo com Banco Imobiliário e Ronnie Biggs, que fugiu para o Rio de Janeiro. Crime perfeito ou mal planejado? 👇\n\n{AV}\n#casosdecrime #crime #truecrime','25'))]),
 ('longo_mh_minecraft.mp4','2027-01-02T23:36:00Z',[
  ('123143573926973440',ig('De 7 cópias por dia a 300 milhões 🎮\n\nComo um jogo feito por uma pessoa virou um dos mais vendidos da história.\n\nQual foi a primeira coisa que você construiu no Minecraft? 👇\n\n#modohype #minecraft #games #curiosidades')),
  ('123142522683392000',yt('DE 7 CÓPIAS POR DIA A 300 MILHÕES: A HISTÓRIA DO MINECRAFT',f'Como o Minecraft saiu de um projeto de fim de semana do Notch para um dos jogos mais vendidos da história. Qual foi a primeira coisa que você construiu? 👇\n\n{AV}\n#modohype #minecraft #games','20'))]),
 ('longo_fm_sentinela.mp4','2027-01-03T22:59:00Z',[
  ('123142841324666880',tt('A ilha onde quem pisa não volta 🏝️ A história da Ilha Sentinela do Norte. Você acha certo deixar um povo isolado do mundo? 👇 #foradomapa #curiosidades #lugares #viagem')),
  ('123142800484728832',yt('A ILHA ONDE QUEM PISA NÃO VOLTA 🏝️',f'Ilha Sentinela do Norte: o povo que nunca aceitou contato com o resto do mundo, do sequestro de 1880 ao tsunami de 2004. Você acha certo deixar um povo isolado? 👇\n\n{AV}\n#foradomapa #curiosidades #lugares','19'))])]
out=[]
for f,quando,alvos in L:
    p=V+f;sz=os.path.getsize(p);dur=float(subprocess.run(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',p],capture_output=True,text=True).stdout)
    u=r('POST','/videos/upload',{'file_name':f,'file_size':sz,'content_type':'video/mp4','destination':'editor'})
    urllib.request.urlopen(urllib.request.Request(u['upload_url'],data=open(p,'rb').read(),headers={'Content-Type':'video/mp4'},method='PUT'),timeout=600)
    c=r('POST','/videos/upload/complete',{'video_id':u['video_id'],'file_name':f,'duration':dur,'width':1080,'height':1920,'destination':'editor'})
    post=r('POST','/posts',{'scheduled_at':quando,'videos':[{'edit_id':c['edit_id'],'targets':[{'connection_id':cid,'metadata':m} for cid,m in alvos]}]})
    pid=(post.get('post') or post).get('id');out.append([f,quando,pid,c['edit_id']]);print('ok',f,quando,pid)
json.dump(out,open('longos_agendados.json','w'))
