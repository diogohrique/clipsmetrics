"""Publicação mínima no Instagram @diogohrique (token da Meta injetado pelo proxy em graph.facebook.com)."""
import json, time, urllib.parse, urllib.request, urllib.error, sys
G='https://graph.facebook.com/v21.0/'
def call(m,p,**k):
    data=urllib.parse.urlencode(k).encode() if m=='POST' else None
    url=G+p+('' if m=='POST' else '?'+urllib.parse.urlencode(k))
    try: return json.load(urllib.request.urlopen(urllib.request.Request(url,data=data,method=m),timeout=120))
    except urllib.error.HTTPError as e:
        try: er=json.load(e).get('error',{})
        except Exception: er={}
        raise SystemExit(f"Meta erro {er.get('code')}/{er.get('error_subcode')}: {str(er.get('error_user_msg') or er.get('message'))[:120]}")
def reel(ig,url,leg,teste=None):
    """teste=None publica normal; teste='MANUAL' ou 'SS_PERFORMANCE' publica como Reel de teste
    (só para quem não segue; MANUAL = você decide no app se compartilha com os seguidores,
    SS_PERFORMANCE = o Instagram compartilha sozinho se for bem em 72 h)."""
    k=dict(media_type='REELS',video_url=url,caption=leg,share_to_feed='true')
    if teste:
        k['trial_params']=json.dumps({'graduation_strategy':teste})
    c=call('POST',f'{ig}/media',**k)['id']
    t0=time.time()
    while time.time()-t0<900:
        s=call('GET',c,fields='status_code').get('status_code')
        if s=='FINISHED': break
        if s in('ERROR','EXPIRED'): raise SystemExit('container '+s)
        time.sleep(5)
    mid=call('POST',f'{ig}/media_publish',creation_id=c)['id']
    return call('GET',mid,fields='permalink,timestamp')
