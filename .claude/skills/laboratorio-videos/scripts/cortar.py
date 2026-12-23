"""Corte vertical v0.1. Uso: cortar.py VIDEO TRANSCRICAO.json CLIPE.json SAIDA.mp4
CLIPE: {"inicio","fim","gancho" (*destaque*), "rosto":[cx,cy] 0-1, "zoom": 1.0+, "enfase":["palavra"]}"""
import sys, json, subprocess, re, os
video, trans, clipe, saida = sys.argv[1:5]
c = json.load(open(clipe)); A, B = c["inicio"], c["fim"]
W, H = map(int, subprocess.run(["ffprobe","-v","error","-select_streams","v:0","-show_entries","stream=width,height","-of","csv=p=0",video],capture_output=True,text=True).stdout.strip().split(",")[:2])
frases = [[w for w in s["words"] if w["s"] >= A-.05 and w["e"] <= B+.3] for s in json.load(open(trans))]
frases = [f for f in frases if f]; pal = [w for f in frases for w in f]
# 1) pausas > MAX viram pausas de 0,30 s (0,15 de respiro de cada lado)
MAX, AR = .55, .15
blocos, ini = [], A
for a, b in zip(pal, pal[1:]):
    if b["s"] - a["e"] > MAX: blocos.append((ini, a["e"]+AR)); ini = b["s"]-AR
blocos.append((ini, B))
def novo(t):
    off = 0
    for a, b in blocos:
        if t < a: return off
        if t <= b: return off + t - a
        off += b - a
    return off
dur = sum(b-a for a, b in blocos)
# 2) enquadramento: rosto no terco superior, zoom alterna a cada corte de pausa para esconder o pulo
cx, cy = c.get("rosto", [.5, .4]); Z = c.get("zoom", 1.25); filt = []
for i, (a, b) in enumerate(blocos):
    z = Z * (1.10 if i % 2 else 1.0); h = int(H/z)//2*2; w = int(h*9/16)//2*2
    x = int(min(max(cx*W - w/2, 0), W-w)); y = int(min(max(cy*H - h*.36, 0), H-h))
    filt.append(f"[0:v]trim={a:.3f}:{b:.3f},setpts=PTS-STARTPTS,crop={w}:{h}:{x}:{y},scale=1080:1920:flags=lanczos,setsar=1[v{i}];"
                f"[0:a]atrim={a:.3f}:{b:.3f},asetpts=PTS-STARTPTS,afade=t=in:d=0.01,afade=t=out:st={b-a-.01:.3f}:d=0.01[a{i}];")
# 3) legenda: ate 3 palavras, nunca atravessa frase nem pausa; palavra falada em amarelo
AM, BR, VM = "&H0000E5FF&", "&H00FFFFFF&", "&H003C3CFF&"
def ts(t): return f"{int(t//3600)}:{int(t%3600//60):02d}:{t%60:05.2f}"
grupos = []
for f in frases:
    g = []
    for w in f:
        if g and (len(g) == 3 or w["s"]-g[-1]["e"] > .45 or len(" ".join(x["w"] for x in g+[w])) > 17 or g[-1]["w"][-1] in ",.?!"): grupos.append(g); g = []
        g.append(w)
    grupos.append(g)
limpa = lambda s: re.sub(r"[.,;:]+$", "", s).upper()
enf = {e.upper() for e in c.get("enfase", [])}; ev = []
for k, g in enumerate(grupos):
    prox = novo(grupos[k+1][0]["s"]) if k+1 < len(grupos) else dur
    for i, w in enumerate(g):
        t0 = novo(w["s"]); t1 = novo(g[i+1]["s"]) if i+1 < len(g) else min(prox, novo(w["e"])+.35)
        if t1 <= t0: continue
        txt = " ".join((f"{{\\c{VM if limpa(x['w']) in enf else AM}\\fscx108\\fscy108}}{limpa(x['w'])}{{\\r}}" if j == i else limpa(x["w"])) for j, x in enumerate(g))
        ev.append(f"Dialogue: 0,{ts(t0)},{ts(t1)},L,,0,0,0,,{txt}")
def gancho(s): return re.sub(r"\*(.+?)\*", lambda m: f"{{\\c{AM}}}{m[1]}{{\\c{BR}}}", s).replace("|", "\\N")
if c.get("gancho"): ev.append(f"Dialogue: 1,0:00:00.00,{ts(c.get('gancho_s',3.2))},G,,0,0,0,,{{\\fad(0,200)}}{gancho(c['gancho'])}")
ass = saida[:-4] + ".ass"
open(ass, "w").write("""[Script Info]
ScriptType: v4.00+
PlayResX: 1080
PlayResY: 1920
WrapStyle: 2

[V4+ Styles]
Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding
Style: L,Montserrat Black,88,&H00FFFFFF,&H0,&H00000000,&H80000000,0,0,0,0,100,100,0,0,1,8,3,2,90,150,560,1
Style: G,Montserrat Black,74,&H00FFFFFF,&H0,&H00101010,&H00101010,0,0,0,0,100,100,0,0,3,18,0,8,90,120,230,1

[Events]
Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text
""" + "\n".join(ev) + "\n")
n = len(blocos); fd = os.path.join(os.path.dirname(os.path.abspath(__file__)), "fontes")
fc = "".join(filt) + "".join(f"[v{i}][a{i}]" for i in range(n)) + f"concat=n={n}:v=1:a=1[v][a];[v]ass={ass}:fontsdir={fd}[vo];[a]loudnorm=I=-14:TP=-1.5:LRA=11,aresample=48000[ao]"
subprocess.run(["ffmpeg","-nostdin","-y","-loglevel","error","-ss","0","-i",video,"-filter_complex",fc,"-map","[vo]","-map","[ao]","-c:v","libx264","-preset","veryfast","-crf","19","-pix_fmt","yuv420p","-r","30","-c:a","aac","-b:a","192k","-movflags","+faststart",saida], check=True)
print(json.dumps({"saida": saida, "duracao": round(dur,1), "pausas_removidas": n-1, "tempo_cortado": round(B-A-dur,1)}))
