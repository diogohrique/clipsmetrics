"""Narração provisória para adiantar a animação antes do áudio real.
Uso: python falsa.py ROTEIRO.txt SAIDA_PALAVRAS.json SAIDA.wav [palavras_por_segundo=3.3]
Gera tempos estimados por palavra e um wav silencioso do mesmo tamanho. Depois é só narrar e transcrever de verdade
e renderizar de novo: a cena usa ancoras() e se ajusta sozinha."""
import sys, json, subprocess
txt = open(sys.argv[1], encoding="utf-8").read().split(); pps = float(sys.argv[4]) if len(sys.argv) > 4 else 3.3
t, seg, ws = 0.0, [], []
for w in txt:
    d = max(.18, len(w) * .055) * 3.3 / pps; ws.append({"s": round(t, 2), "e": round(t + d, 2), "w": w}); t += d + (.35 if w[-1] in ".?!" else .05)
json.dump([{"start": 0, "end": t, "text": " ".join(txt), "words": ws}], open(sys.argv[2], "w"), ensure_ascii=False)
subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-f", "lavfi", "-i", "anullsrc=r=48000:cl=stereo", "-t", f"{t:.2f}", sys.argv[3]], check=True)
print("ok", round(t, 2), "s")
