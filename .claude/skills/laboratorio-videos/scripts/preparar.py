"""Junta a transcricao em frases numeradas para leitura.
Uso: preparar.py PASTA VIDEO1=TRANSC1.json [VIDEO2=TRANSC2.json ...]
Gera PASTA/leitura.txt (para ler) e PASTA/frases.json (para o pontuar.py).
Marcas: ‖1.4 = pausa antes da frase (s) | ^ fala mais alta que o normal | _ fala mais baixa"""
import sys, json, os, subprocess, re
import numpy as np
pasta = sys.argv[1]; os.makedirs(pasta, exist_ok=True); frases = []
for parte, par in enumerate(sys.argv[2:]):
    video, trans = par.rsplit("=", 1); video = os.path.abspath(video); trans = os.path.abspath(trans)
    pcm = np.frombuffer(subprocess.run(["ffmpeg","-nostdin","-loglevel","error","-i",video,"-vn","-ac","1","-ar","8000","-f","s16le","-"],capture_output=True,check=True).stdout, np.int16).astype(np.float32)
    db = lambda a, b: 20*np.log10(np.sqrt(np.mean(pcm[int(a*8000):max(int(b*8000), int(a*8000)+80)]**2)+1e-9)+1e-9)
    pal = [w for s in json.load(open(trans)) for w in s["words"]]; grupo, saida = [], []
    for i, w in enumerate(pal):
        grupo.append(w); prox = pal[i+1] if i+1 < len(pal) else None; d = w["e"]-grupo[0]["s"]
        gap = prox["s"]-w["e"] if prox else 9
        if not prox or (w["w"][-1] in ".?!" and d > 1) or gap > .9 or (d > 9 and (w["w"][-1] == "," or gap > .4)) or d > 16:
            saida.append(grupo); grupo = []
    nivel = [db(g[0]["s"], g[-1]["e"]) for g in saida]; m, dp = np.median(nivel), np.std(nivel)+1e-6
    for g, n in zip(saida, nivel):
        ant = frases[-1] if frases and frases[-1]["parte"] == parte else None
        frases.append({"id": len(frases)+1, "parte": parte, "video": video, "transcricao": trans, "inicio": g[0]["s"], "fim": g[-1]["e"],
                       "pausa": round(g[0]["s"]-(ant["fim"] if ant else 0), 2), "voz": "^" if n > m+1.2*dp else "_" if n < m-1.2*dp else "", "palavras": g})
json.dump(frases, open(f"{pasta}/frases.json", "w"), ensure_ascii=False)
with open(f"{pasta}/leitura.txt", "w") as f:
    p = -1
    for x in frases:
        if x["parte"] != p: p = x["parte"]; f.write(f"\n== PARTE {p} ({os.path.basename(x['video'])})\n")
        f.write(f"{x['id']} [{int(x['inicio']//60)}:{x['inicio']%60:04.1f}]{f' ‖{x['pausa']:.1f}' if x['pausa'] > .8 else ''} {x['voz']}{' '.join(w['w'] for w in x['palavras'])}\n")
print(len(frases), "frases")
