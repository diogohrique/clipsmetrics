import json,urllib.request,time
H={'X-Api-Key':'x','Content-Type':'application/json'}
B='https://api.cut.pro/api/v1'
def r(m,u,b=None,tent=3):
    for i in range(tent):
        try:
            return json.load(urllib.request.urlopen(urllib.request.Request(B+u,data=json.dumps(b).encode() if b is not None else None,headers=H,method=m),timeout=90))
        except urllib.error.HTTPError as e:
            if e.code in (502,503,504) and i<tent-1: time.sleep(5); continue
            raise
def todos(status):
    out=[];pg=1
    while True:
        d=r('GET',f'/posts?status={status}&limit=100&page={pg}')
        out+=d.get('posts',[])
        if not d.get('pagination',{}).get('has_next_page'): break
        pg+=1
    return out
CON={'122704531288621056':'MP-TT','122705564513472512':'MP-IG','122709920398835712':'MP-YT','123142841324666880':'FM-TT','123143869264691200':'FM-IG','123142800484728832':'FM-YT','123142940415102976':'CS-TT','123143323317305344':'CS-IG','123142663490371584':'CS-YT','123143573926973440':'MH-IG','123142522683392000':'MH-YT','123052674177957888':'CC-TT','123052778268004352':'CC-IG','123052937504751616':'CC-YT','130323197031219200':'PESSOAL-TT'}
