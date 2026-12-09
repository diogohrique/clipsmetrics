"""Gera relatorios/painel/painel.json, o arquivo que alimenta a "Central dos Canais".

Uso: python3 ferramentas/painel/gerar.py

Lê:
  relatorios/metricas/dados/posts-*.json e seguidores-*.json  (coletar.py)
  relatorios/painel/manual.json            (alertas, campeonatos, tarefas, estoque, testes escritos à mão)
  relatorios/painel/historico_antigo.json  (histórico do painel até 05/12/2026)

Depois de gerar, a rotina sobe o arquivo para o painel:
  1. Artifact publish com url do painel, asset: true, file_path relatorios/painel/painel.json  -> /_blob/<id>
  2. ArtifactData batch: update em datasets/<id> trocando source.url e updated.at
     para os datasets alertas, atualizado, campeonatos, estoque, resumo, seguidores_hist, tarefas, testes, top, views_dia, youtube.
Painel: https://claude.ai/artifact/36EyobLyprxqtdHnHa4cew
"""
import glob, json, os, statistics as st, datetime as dt, collections

RAIZ = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
DADOS = os.path.join(RAIZ, 'relatorios', 'metricas', 'dados')
PAINEL = os.path.join(RAIZ, 'relatorios', 'painel')
BRT = dt.timezone(dt.timedelta(hours=-3))
CANAIS = ['Casos de Crime', 'Fora do Mapa', 'Mente Próspera', 'Corte Seco', 'Modo Hype']
ZERADO = 5  # o painel mostra "% com menos de 5 views"


def carrega(p):
    with open(p) as f:
        return json.load(f)


def main():
    agora = dt.datetime.now(BRT)
    manual = carrega(os.path.join(PAINEL, 'manual.json'))
    antigo = carrega(os.path.join(PAINEL, 'historico_antigo.json'))
    arqs = sorted(glob.glob(os.path.join(DADOS, 'posts-*.json')))
    posts = [p for p in carrega(arqs[-1]) if p['canal'] in CANAIS]

    # resumo: posts com 1 a 7 dias
    g = collections.defaultdict(list)
    for p in posts:
        idade = agora - dt.datetime.fromisoformat(p['quando'])
        if dt.timedelta(days=1) <= idade <= dt.timedelta(days=7):
            g[(p['canal'], p['rede'])].append(p)
    resumo = []
    for (c, r), ps in sorted(g.items()):
        v = [p['views'] or 0 for p in ps]
        tm = [p['tempo_medio_s'] for p in ps if p.get('tempo_medio_s')]
        resumo.append(dict(canal=c, rede=r, posts=len(v), views=sum(v), mediana=round(st.median(v)),
                           zerados_pct=round(sum(1 for x in v if x < ZERADO) / len(v) * 100),
                           ig_tempo_s=round(st.mean(tm), 1) if tm else None))

    # seguidores: histórico antigo + uma foto por arquivo de coleta
    hist = {(x['data'], x['canal'], x['rede']): x['seguidores'] for x in antigo['seguidores_hist']}
    for a in sorted(glob.glob(os.path.join(DADOS, 'seguidores-*.json'))):
        data = os.path.basename(a)[11:21]
        for c, redes in carrega(a).items():
            for r, n in redes.items():
                if n is not None and c in CANAIS:
                    hist[(data, c, r)] = n
    seguidores_hist = [dict(data=d, canal=c, rede=r, seguidores=n) for (d, c, r), n in sorted(hist.items())]

    # youtube: sem OAuth não há % assistido; inscritos e saldo vêm das fotos diárias
    yt = []
    for c in CANAIS:
        serie = sorted((d, n) for (d, cc, r), n in hist.items() if cc == c and r == 'youtube')
        if not serie:
            continue
        ult_d, ult = serie[-1]
        lim = (dt.date.fromisoformat(ult_d) - dt.timedelta(days=7)).isoformat()
        antes = [n for d, n in serie if d <= lim]
        saldo = ult - antes[-1] if antes else None
        v7 = sum(x['views'] for x in resumo if x['canal'] == c and x['rede'] == 'youtube')
        yt.append(dict(canal=c, inscritos=ult, views_7d=v7, pct_assistido=None, duracao_media_s=None,
                       ganhos=max(saldo, 0) if saldo is not None else None, perdidos=max(-saldo, 0) if saldo is not None else None))

    # views por dia de publicação (últimos 14 dias): coleta mais nova vence
    vd = {(x['data'], x['canal'], x['rede']): x['views'] for x in antigo['views_dia']}
    for a in arqs:
        soma = collections.Counter()
        for p in carrega(a):
            if p['canal'] in CANAIS:
                soma[(p['quando'][:10], p['canal'], p['rede'])] += p['views'] or 0
        vd.update(soma)
    corte = (agora - dt.timedelta(days=14)).date().isoformat()
    views_dia = [dict(data=d, canal=c, rede=r, views=v) for (d, c, r), v in sorted(vd.items()) if d >= corte]

    top = sorted((p for p in posts if agora - dt.datetime.fromisoformat(p['quando']) <= dt.timedelta(days=7)),
                 key=lambda p: -(p['views'] or 0))[:15]
    top = [dict(canal=p['canal'], rede=p['rede'], titulo=p['titulo'][:70] + ('...' if len(p['titulo']) > 70 else ''),
                views=p['views'], id=p['id']) for p in top]

    alertas = []
    for x in resumo:
        if x['posts'] >= 5 and x['zerados_pct'] >= 50:
            nome = {'tiktok': 'TikTok', 'instagram': 'Instagram', 'youtube': 'YouTube'}[x['rede']]
            alertas.append(dict(nivel='critico', titulo=f"{x['canal']} · {nome}: {x['zerados_pct']}% zerados",
                                detalhe=f"{x['posts']} posts em 7 dias, mediana de {x['mediana']} views."))
    alertas += manual['alertas']

    out = dict(resumo=resumo, youtube=yt, views_dia=views_dia, top=top, seguidores_hist=seguidores_hist,
               alertas=alertas, campeonatos=manual['campeonatos'], tarefas=manual['tarefas'],
               estoque=manual['estoque'], testes=manual['testes'],
               _meta=[dict(atualizado=dt.datetime.now(dt.timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ'),
                           base=os.path.basename(arqs[-1]))])
    destino = os.path.join(PAINEL, 'painel.json')
    with open(destino, 'w') as f:
        json.dump(out, f, ensure_ascii=False, indent=1)
    print(f'{destino}: {len(resumo)} linhas de resumo, {len(alertas)} alertas, {len(seguidores_hist)} fotos de seguidores')


if __name__ == '__main__':
    main()
