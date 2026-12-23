"""Valida e pontua os candidatos escolhidos na leitura.
Uso: pontuar.py PASTA [--aprovar 1,3]
Le PASTA/candidatos.json: [{"de":12,"ate":19,"comeca_em":"opcional: primeiras palavras","termina_em":"opcional: ultimas palavras",
 "titulo" (nome interno),"gancho":"titulo na tela|*destaque*","outros_ganchos":[2 opcoes],"post":"titulo da publicacao","notas":{"gancho":0-10,"contexto":..,"desfecho":..,"emocao":..},"motivo","risco"}]
Gera tabela.md e resultado.json; com --aprovar, um clipe pronto por corte em PASTA/clipes/"""
import sys, json, re, os
pasta = sys.argv[1]; F = {x["id"]: x for x in json.load(open(f"{pasta}/frases.json"))}
PESO = {"gancho": 30, "contexto": 25, "desfecho": 25, "emocao": 10}   # + ritmo 10, medido
FRACA = {"então","entao","e","aí","ai","é","tipo","assim","né","bom","também","mas","porque","ou","enfim"}
VOLTA = r"\b(como eu (falei|disse)|como eu já|que eu (falei|disse|comentei) (antes|agora)|voltando|aquilo que eu falei|o anterior)\b"
VAZIO = r"\b(chocante|inacredit[aá]vel|incr[ií]vel|surpreendente|impressionante|n[aã]o vai acreditar|bomba|assustador)\b"
def titulo(c):   # todo corte precisa de titulo forte; devolve os problemas
    g = c.get("gancho", ""); L = g.replace("*", "").split("|"); p = []
    if not g.strip() or not c.get("post", "").strip(): raise SystemExit(f"ERRO: '{c['titulo']}' sem titulo de tela (gancho) ou titulo do post (post)")
    if len(c.get("outros_ganchos", [])) < 2: raise SystemExit(f"ERRO: '{c['titulo']}' precisa de 2 opcoes em outros_ganchos")
    if len(L) > 2 or max(map(len, L)) > 26: p.append("titulo longo: ate 2 linhas de 26 letras")
    if "*" not in g: p.append("titulo sem destaque")
    if re.search(VAZIO, g+" "+c["post"], re.I): p.append("titulo com adjetivo vazio")
    if len(c["post"]) > 90: p.append("titulo do post passa de 90 letras")
    return p
norm = lambda s: re.sub(r"[^\wà-ú]", "", s.lower())
def acha(pal, txt, fim=False):
    alvo = [norm(t) for t in txt.split()]; ps = [norm(w["w"]) for w in pal]
    ordem = range(len(ps)-len(alvo), -1, -1) if fim else range(len(ps)-len(alvo)+1)
    for i in ordem:
        if ps[i:i+len(alvo)] == alvo: return i+len(alvo)-1 if fim else i
    raise SystemExit(f"ERRO: nao achei '{txt}' no trecho")
R = []
for c in json.load(open(f"{pasta}/candidatos.json")):
    fr = [F[i] for i in range(c["de"], c["ate"]+1)]
    if len({x["parte"] for x in fr}) > 1: raise SystemExit(f"ERRO: '{c['titulo']}' atravessa duas partes")
    pal = [w for x in fr for w in x["palavras"]]
    i0 = acha(pal, c["comeca_em"]) if c.get("comeca_em") else 0
    i1 = acha(pal, c["termina_em"], True) if c.get("termina_em") else len(pal)-1
    pal = pal[i0:i1+1]; todas = [w for x in F.values() if x["parte"] == fr[0]["parte"] for w in x["palavras"]]
    a = next(k for k, w in enumerate(todas) if w is pal[0]); b = next(k for k, w in enumerate(todas) if w is pal[-1])
    livre0 = pal[0]["s"]-(todas[a-1]["e"] if a else 0); livre1 = (todas[b+1]["s"] if b+1 < len(todas) else pal[-1]["e"]+9)-pal[-1]["e"]
    ini = pal[0]["s"]-min(.12, max(livre0/2, 0)); fim = pal[-1]["e"]+min(.35, max(livre1/2, .05))
    pausas = sum(max(0, y["s"]-x["e"]-.3) for x, y in zip(pal, pal[1:]) if y["s"]-x["e"] > .55); dur = fim-ini-pausas
    ppm = len(pal)/dur*60; ritmo = max(0, min(10, (ppm-70)/9)) if ppm < 160 else 10
    n = c["notas"]; base = sum(PESO[k]*n[k]/10 for k in PESO)+ritmo; desc, av = [], []
    if dur < 30: desc.append((8, "menos de 30 s"))
    if dur > 90: desc.append((8, "mais de 90 s"))
    if norm(pal[0]["w"]) in FRACA: desc.append((4, f"comeca com '{pal[0]['w']}'"))
    if re.search(VOLTA, " ".join(w["w"] for w in pal), re.I): desc.append((6, "remete a algo dito antes"))
    if livre1 < .06 and pal[-1]["w"][-1] not in ".?!": av.append("conferir o fim: fala emendada")
    corta = [k for k in ("contexto", "desfecho") if n[k] < 5]
    if dur < 12: corta.append("curto demais")
    av += titulo(c)
    if c.get("risco"): av.append("risco: "+c["risco"])
    R.append({**c, "nota": round(max(0, base-sum(d for d, _ in desc))), "ritmo_ppm": round(ppm), "inicio": round(ini, 2), "fim": round(fim, 2), "dur": round(dur, 1),
              "parte": fr[0]["parte"], "video": fr[0]["video"], "transcricao": fr[0]["transcricao"], "descontos": [t for _, t in desc], "avisos": av, "reprovado": corta,
              "primeiras": " ".join(w["w"] for w in pal[:9]), "ultimas": " ".join(w["w"] for w in pal[-8:])})
R.sort(key=lambda r: (bool(r["reprovado"]), -r["nota"])); fica = []
for r in R:
    choque = next((o for o in fica if o["parte"] == r["parte"] and min(o["fim"], r["fim"])-max(o["inicio"], r["inicio"]) > .3*min(o["dur"], r["dur"])), None)
    if choque and not r["reprovado"]: r["reprovado"] = [f"repete '{choque['titulo']}'"]
    if not r["reprovado"]: fica.append(r)
R = fica+[r for r in R if r["reprovado"]]
for i, r in enumerate(R, 1): r["n"] = i
json.dump(R, open(f"{pasta}/resultado.json", "w"), ensure_ascii=False, indent=1)
mm = lambda t: f"{int(t//60)}:{int(t%60):02d}"; L = ["| # | Nota | Corte | Parte e tempo | Dur | G/C/D/E | Por que | Atenção |", "|---|---|---|---|---|---|---|---|"]
for r in R:
    s = "/".join(str(r["notas"][k]) for k in PESO); at = "; ".join(r["descontos"]+r["avisos"]) or "-"
    L.append(f"| {r['n']} | {'fora: '+', '.join(r['reprovado']) if r['reprovado'] else r['nota']} | {r['titulo']} | {r['parte']} {mm(r['inicio'])}-{mm(r['fim'])} | {r['dur']:.0f}s | {s} | {r['motivo']} | {at} |")
L += ["", "Primeiras e últimas palavras:"]+[f"{r['n']}. \"{r['primeiras']}...\" → \"...{r['ultimas']}\"" for r in R if not r["reprovado"]]
L += ["", "Títulos:"]+[f"{r['n']}. TELA: {r['gancho'].replace('|',' / ')} | OUTROS: {'; '.join(o.replace('|',' / ') for o in r['outros_ganchos'])} | POST: {r['post']}" for r in R if not r["reprovado"]]
open(f"{pasta}/tabela.md", "w").write("\n".join(L)+"\n"); print("\n".join(L))
if "--aprovar" in sys.argv:
    os.makedirs(f"{pasta}/clipes", exist_ok=True); import csv, random
    ANIMS = ["batida", "digitando", "palavras", "deslize", "tarja"]; reg = os.path.join(os.path.dirname(os.path.abspath(__file__)), "../dados/previsoes.csv")
    uso = {a: 0 for a in ANIMS}   # rodizio: usa sempre a menos testada, sorteando empate
    for l in (csv.DictReader(open(reg)) if os.path.exists(reg) else []):
        if l.get("animacao") in uso: uso[l["animacao"]] += 1
    for n in map(int, sys.argv[sys.argv.index("--aprovar")+1].split(",")):
        r = next(x for x in R if x["n"] == n); slug = re.sub(r"\W+", "-", r["titulo"].lower()).strip("-")[:40]
        anim = min(ANIMS, key=lambda a: (uso[a], random.random())); uso[anim] += 1
        json.dump({"animacao": anim} | {k: r[k] for k in ("video","transcricao","inicio","fim","gancho","post")} | {"enfase": r.get("enfase", []), "corrige": r.get("corrige", {})}, open(f"{pasta}/clipes/{n}-{slug}.json", "w"), ensure_ascii=False, indent=1)
        print("clipe:", f"{pasta}/clipes/{n}-{slug}.json", "| animacao:", anim)
