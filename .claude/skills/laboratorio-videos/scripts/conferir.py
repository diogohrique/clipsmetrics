"""Escuta o fim do corte pronto e ve se sobrou fala depois da ultima palavra. Uso: conferir.py CLIPE.json CORTE.mp4
Se acusar sobra: ajuste no TRECHO.json o fim ("e") da ultima palavra e o "fim" do clipe para o ponto real, e renderize de novo."""
import sys, json, re, subprocess, difflib, numpy as np
from faster_whisper import WhisperModel
c = json.load(open(sys.argv[1])); n = lambda s: re.sub(r"\W", "", s.lower())
esp = [n(c.get("corrige", {}).get(w["w"], w["w"])) for s in json.load(open(c["transcricao"])) for w in s["words"] if w["s"] >= c["inicio"]-.05 and w["e"] <= c["fim"]+.3][-3:]
pcm = subprocess.run(["ffmpeg","-nostdin","-loglevel","error","-sseof","-7","-i",sys.argv[2],"-vn","-ac","1","-ar","16000","-f","s16le","-"],capture_output=True,check=True).stdout
segs, _ = WhisperModel("small", device="cpu", compute_type="int8", cpu_threads=2).transcribe(np.frombuffer(pcm, np.int16).astype(np.float32)/32768, language="pt", condition_on_previous_text=False)
ouv = [n(w) for s in segs for w in s.text.split() if n(w)]
i = max((k for k, w in enumerate(ouv) if difflib.SequenceMatcher(None, w, esp[-1]).ratio() > .7), default=None)
sobra = None if i is None else ouv[i+1:]
print(sys.argv[2], "| ultima esperada:", esp[-1], "| ouvi:", " ".join(ouv[-5:]), "|", "CONFERIR: nao ouvi a ultima palavra" if sobra is None else "SOBRA: "+" ".join(sobra) if sobra else "OK")
