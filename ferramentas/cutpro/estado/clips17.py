from cp import *
us=set(json.load(open('usados.json')))
S={'FH':('nwKoykBXhgc','127285052903653376'),'CONGO':('ZsL513U0jY4','126022388042833920'),'RE':('d1UgfSeaUfo','127118739518398464'),
'COREIA':('pPwYkzUTPbU','127103491935698944'),'LAP1':('No64BbFCvek','123153211317686272'),'SOM':('npG0DVeJAM4','127133988334215168'),'RUS':('lmL5kOZgge4','127149102164742144'),'JAP':('BcThd-WVa_8','127209476633264128'),'DEV':('1Msk8J9v3Uc','127330145647861760'),'SUI':('Sge8SeRMRUk','127118742257270784'),'GIB':('xZ__9gG2hSA','127330152560066560')}
out={}
for k,(v,s) in S.items():
    d=r('GET',f'/videos/{v}/submissions/{s}/clips?limit=100')
    cl=d.get('clips',d.get('data',[]))
    out[k]=cl
    livres=[c for c in cl if c['edit_id'] not in us]
    print(f'== {k} total {len(cl)} livres {len(livres)}')
    if k in('FH','CONGO','RE'):
        for c in sorted(livres,key=lambda c:c.get('start_time',0))[:9]:
            print(' ',c['edit_id'],round(c.get('start_time',0)),c.get('score',c.get('rating')),c.get('has_template_applied'),round(c.get('end_time',0)-c.get('start_time',0)),'|',c.get('title'),'|',(c.get('description') or c.get('transcript') or '')[:160].replace('\n',' '))
json.dump(out,open('clips17.json','w'),ensure_ascii=False)
