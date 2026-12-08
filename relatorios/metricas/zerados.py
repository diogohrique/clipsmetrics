"""Resumo por canal e rede a partir da última coleta (coletar.py).

Uso: python3 relatorios/metricas/zerados.py [arquivo posts-*.json]
Só conta posts com mais de 24 h (os mais novos ainda estão subindo).
"""
import json, os, sys, glob, statistics as st, datetime as dt, collections

BASE = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'dados')
f = sys.argv[1] if len(sys.argv) > 1 else sorted(glob.glob(os.path.join(BASE, 'posts-*.json')))[-1]
posts = json.load(open(f))
agora = dt.datetime.now(dt.timezone(dt.timedelta(hours=-3)))
g = collections.defaultdict(list)
for p in posts:
    if agora - dt.datetime.fromisoformat(p['quando']) >= dt.timedelta(hours=24):
        g[(p['canal'], p['rede'])].append(p)

print(f'Base: {os.path.basename(f)} (posts com 24 h ou mais)\n')
print(f'{"canal":16} {"rede":10} {"posts":>5} {"views":>8} {"mediana":>8} {"zerados":>8} {"IG tempo":>9}')
for (c, r), ps in sorted(g.items()):
    v = [p['views'] or 0 for p in ps]
    z = sum(1 for x in v if x < 10) / len(v) * 100
    tm = [p['tempo_medio_s'] for p in ps if p.get('tempo_medio_s')]
    print(f'{c:16} {r:10} {len(v):5} {sum(v):8} {st.median(v):8.0f} {z:7.0f}% {(f"{st.mean(tm):.1f}s" if tm else ""):>9}')

print('\nMelhores e piores por rede:')
for (c, r), ps in sorted(g.items()):
    ps = sorted(ps, key=lambda p: -(p['views'] or 0))
    if len(ps) >= 2:
        print(f'- {c} / {r}: melhor {ps[0]["views"]} "{ps[0]["titulo"][:50]}" | pior {ps[-1]["views"]} "{ps[-1]["titulo"][:50]}"')
