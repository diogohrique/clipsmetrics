import sys,json,re,time,datetime as dt;sys.path.insert(0,'.')
from cp import *
import urllib.parse
CAN={'122704531288621056':'MP','122705564513472512':'MP','122709920398835712':'MP','123142841324666880':'FM','123143869264691200':'FM','123142800484728832':'FMYT','123142940415102976':'CS','123143323317305344':'CS','123143573926973440':'MH','123142522683392000':'MH','123052674177957888':'CC','123052778268004352':'CC','123052937504751616':'CC'}
FEITOS=set(json.load(open('fim_feitos.json'))) if __import__('os').path.exists('fim_feitos.json') else set()
def texto(canal,meta):
    if meta and '127286726644867072' in json.dumps(meta): pass
    s=json.dumps(meta,ensure_ascii=False)
    m=re.search(r'Parte (\d+)',s)
    if canal in('FM','MH','CC') and m: return f'SEGUE PRA VER A PARTE {int(m.group(1))+1} 👉'
    return {'MP':'SEGUE PRA MAIS 🧠','CS':'SEGUE PRA RIR TODO DIA 😂','FMYT':'SEGUE PRA MAIS LUGARES ASSIM 🌍'}.get(canal)
ESP={'126024691181297664':'SEGUE PRA VER A PRÓXIMA SÉRIE 👉','127332038453370881':'SEGUE PRA VER O PRÓXIMO CASO 📁','127286726644867072':'SEGUE PRA MAIS CASOS 📁','127120378270715904':'AMANHÃ: SAGA THE LAST OF US 🍄'}
def alvo():
    F=json.load(open('fila17.json'));lim=(dt.datetime.utcnow()+dt.timedelta(minutes=40)).strftime('%Y-%m-%dT%H:%M')
    out={}
    for p in F:
        s=p.get('scheduled_at') or ''
        if s<lim: continue
        for i in p['items']:
            c=CAN.get(i['connection_id'])
            if not c or i['status'] in('completed','published','failed'): continue
            e=i['edit_id']
            if e in out: continue
            out[e]=ESP.get(e) or texto(c,i.get('metadata'))
    return out
def aplica(e,t):
    d=r('GET',f'/edits/{e}/describe')
    txt=d.get('text','')
    bar=re.findall(r'\[(\w+)\] text \| [^\n]*"CURTA, COMENTE E COMPARTILHE"',txt)
    if bar:
        r('POST',f'/edits/{e}/edit',{'commands':[{'cmd':'update_element','id':bar[0],'properties':{'Content':[{'Text':t}]}}]})
        return 'ok'
    dur=float(re.search(r'duração ([\d.]+) s',txt).group(1))
    m=re.search(r'\[(\w+)\] text \| 0\.00-',txt)
    if not m: return 'sem titulo'
    el=r('GET',f'/edits/{e}/elements/{m.group(1)}')
    el=json.loads(el['text']) if 'text' in el else el
    P=el.get('Properties',el);T=el['Transform']
    ini=round(max(dur-3.4,0),2)
    r('POST',f'/edits/{e}/edit',{'commands':[{'cmd':'add_text','text':t,'role':'title','zone':'top','startSeconds':ini,'endSeconds':round(dur-0.02,2),'uppercase':True}]})
    d2=r('GET',f'/edits/{e}/describe')['text']
    new=[a for a in re.findall(r'\[(\w+)\] text \| ([\d.]+)-',d2) if abs(float(a[1])-ini)<0.05][-1][0]
    props={k:P[k] for k in ('Background','Fill','FontFamily','FontWeight','Effects','LineHeight') if k in P}
    props.update({'FontSize':min(P.get('FontSize',84),84),'VerticalAlign':'top','Content':[{'Text':t}],
      'Transform':{'HeightMode':'fixed','Height':230,'Width':T['Width'],'X':T['X'],'Y':T['Y']}})
    r('POST',f'/edits/{e}/edit',{'commands':[{'cmd':'update_element','id':new,'properties':props}]})
    return 'ok'
if __name__=='__main__':
    A=alvo();A={e:t for e,t in A.items() if e not in FEITOS and t}
    print(len(A),'cortes')
    if len(sys.argv)>1 and sys.argv[1]=='dry':
        for e,t in list(A.items())[:80]: print(e,t)
        sys.exit()
    for e,t in A.items():
        try: res=aplica(e,t)
        except Exception as x: res='ERRO '+str(getattr(x,'code',x))[:60]
        print(e,t,res)
        if res=='ok': FEITOS.add(e); json.dump(sorted(FEITOS),open('fim_feitos.json','w'))
        time.sleep(1)
