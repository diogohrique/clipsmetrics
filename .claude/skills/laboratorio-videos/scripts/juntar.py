"""Junta blocos transcritos em paralelo numa linha do tempo unica.
Uso: juntar.py VIDEO_SAIDA.mp4 TRANSC_SAIDA.json V1.mp4=T1.json V2.mp4=T2.json ..."""
import sys, json, subprocess, tempfile, os
pares = [p.rsplit("=", 1) for p in sys.argv[3:]]; tot, segs = 0.0, []
with tempfile.NamedTemporaryFile("w", suffix=".txt", delete=False) as f:
    for v, _ in pares: f.write(f"file '{os.path.abspath(v)}'\n")
for v, t in pares:
    for s in json.load(open(t)):
        d = lambda x: round(x+tot, 2)
        segs.append({**s, **{k: d(s[k]) for k in ("start","end","s","e","inicio","fim") if isinstance(s.get(k), (int, float))}, "words": [{**w, "s": d(w["s"]), "e": d(w["e"])} for w in s["words"]]})
    tot += float(subprocess.run(["ffprobe","-v","error","-show_entries","format=duration","-of","csv=p=0",v],capture_output=True,text=True,check=True).stdout)
subprocess.run(["ffmpeg","-nostdin","-y","-loglevel","error","-f","concat","-safe","0","-i",f.name,"-c","copy",sys.argv[1]], check=True); os.unlink(f.name)
json.dump(segs, open(sys.argv[2], "w"), ensure_ascii=False); print(f"{tot:.2f}s, {len(segs)} segmentos")
