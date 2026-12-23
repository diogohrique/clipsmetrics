"""Compara a retencao das animacoes. Uso: comparar_animacoes.py dados/previsoes.csv
Usa retencao_3s (%, do TikTok Studio) quando todas as linhas validas da conta tem; senao tempo_medio_s/duracao.
Cada post e medido contra a mediana da propria conta, para conta boa nao favorecer animacao."""
import csv, sys, random, statistics as st
from collections import defaultdict
f = lambda v: float(v.replace(",", ".")) if v and v.strip() else None
L = []
for r in csv.DictReader(open(sys.argv[1])):
    v, d, t, r3 = f(r["views_7d"]), f(r["duracao"]), f(r["tempo_medio_s"]), f(r["retencao_3s"])
    if r["animacao"] and (v or 0) >= 100: L.append((r["conta"], r["animacao"], r3, t/d if t and d else None))
contas = defaultdict(list)
for x in L: contas[x[0]].append(x)
G = defaultdict(list); base = []
for c, xs in contas.items():
    i = 2 if all(x[2] is not None for x in xs) else 3; xs = [x for x in xs if x[i]]
    if len(xs) < 5: continue
    m = st.median(x[i] for x in xs); base += [(c, x[1], x[i]/m) for x in xs]
for c, a, v in base: G[a].append(v)
if not G: sys.exit("Ainda sem dados: preciso de posts com 100+ views, animacao e retencao preenchidas (5+ por conta).")
for a, v in sorted(G.items(), key=lambda z: -st.median(z[1])): print(f"{a:10} n={len(v):3}  retencao {100*(st.median(v)-1):+.0f}% vs normal da conta")
if len(G) < 2 or min(map(len, G.values())) < 8: sys.exit("CEDO DEMAIS: minimo de 8 posts por animacao. Nao escolha vencedora ainda.")
amp = lambda g: max(map(st.median, g.values()))-min(map(st.median, g.values()))
real, k, rnd = amp(G), 0, random.Random(1)   # embaralha as animacoes dentro de cada conta
for _ in range(3000):
    H = defaultdict(list)
    for c in contas:
        xs = [x for x in base if x[0] == c]; an = [x[1] for x in xs]; rnd.shuffle(an)
        for x, a in zip(xs, an): H[a].append(x[2])
    k += amp(H) >= real
p = (k+1)/3001; print(f"chance de ser so sorte: {100*p:.0f}%"); print("VENCEDORA CONFIAVEL: "+max(G, key=lambda a: st.median(G[a])) if p < .05 else "SEM VENCEDORA: corte as duas piores e siga testando as outras")
