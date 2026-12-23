"""Corte vertical v0.2 (camera que segue o rosto). Uso: cortar2.py CLIPE.json SAIDA.mp4
CLIPE: video, transcricao, inicio, fim, gancho (*destaque*, | quebra linha), zoom,
       enfase [[tempo_na_fonte, segundos], ...] = aproximacao lenta nesse trecho, corrige {"errado":"certo"}"""
import sys, json, subprocess, re, os
import numpy as np, cv2
D = os.path.dirname(os.path.abspath(__file__)); FPS = 30; OW, OH = 1080, 1920
c = json.load(open(sys.argv[1])); saida = sys.argv[2]; A, B = c["inicio"], c["fim"]
video = c["video"]
W, H = map(int, subprocess.run(["ffprobe","-v","error","-select_streams","v:0","-show_entries","stream=width,height","-of","csv=p=0",video],capture_output=True,text=True).stdout.strip().split(",")[:2])

# --- palavras
cor = c.get("corrige", {}); frases = []
todas = [w for s in json.load(open(c["transcricao"])) for w in s["words"]]
for s in json.load(open(c["transcricao"])):
    f = []
    for w in s["words"]:
        if not (w["s"] >= A-.05 and w["e"] <= B+.3): continue
        if f and w["w"][0] in ",.": f[-1]["w"] += w["w"]; f[-1]["e"] = w["e"]; continue   # "5" + ",5"
        f.append({**w, "w": cor.get(w["w"], w["w"])})
    if f: frases.append(f)
pal = [w for f in frases for w in f]

# --- conferencia de inicio e fim
avisos = []; ant = [w for w in todas if w["e"] <= pal[0]["s"]+.02]; dep = [w for w in todas if w["s"] >= pal[-1]["e"]-.02]
if ant and pal[0]["s"]-ant[-1]["e"] < .12: avisos.append(f"inicio colado na palavra anterior ({ant[-1]['w']})")
if dep and dep[0]["s"]-pal[-1]["e"] < .12: avisos.append(f"fim colado na palavra seguinte ({dep[0]['w']})")
if re.sub(r"\W", "", pal[0]["w"]).lower() in {"entao","então","é","e","aí","tipo","assim","né","bom","também"}: avisos.append(f"comeca com palavra fraca ({pal[0]['w']})")
if dep: B = max(pal[-1]["e"], min(B, (pal[-1]["e"]+dep[0]["s"])/2))   # nao deixa vazar a palavra seguinte
if ant: A = min(pal[0]["s"], max(A, (ant[-1]["e"]+pal[0]["s"])/2))
if not 15 <= B-A <= 90: avisos.append(f"duracao fora de 15-90 s ({B-A:.0f})")

# --- pausas longas viram 0,30 s; tudo alinhado a quadros
q = lambda t: round((t-A)*FPS)
blocos, ini = [], 0
for a, b in zip(pal, pal[1:]):
    if b["s"]-a["e"] > .55: blocos.append((ini, q(a["e"]+.15))); ini = q(b["s"]-.15)
blocos.append((ini, q(B)))
def novo(t):
    n = (t-A)*FPS; off = 0
    for a, b in blocos:
        if n < a: return off/FPS
        if n <= b: return (off+n-a)/FPS
        off += b-a
    return off/FPS
N = q(B); dur = sum(b-a for a, b in blocos)/FPS

def quadros(w, h):
    p = subprocess.Popen(["ffmpeg","-nostdin","-loglevel","error","-ss",str(A),"-t",str(N/FPS+.2),"-i",video,"-an","-frames:v",str(N),"-vf",f"fps={FPS},scale={w}:{h}","-f","rawvideo","-pix_fmt","bgr24","-"], stdout=subprocess.PIPE, bufsize=w*h*3)
    for i in range(N):
        r = p.stdout.read(w*h*3)
        if len(r) < w*h*3: break
        yield i, np.frombuffer(r, np.uint8).reshape(h, w, 3)
    p.stdout.close(); p.wait()

# --- 1a passada: rosto (maior rosto, proximo do anterior)
dw, dh = 640, int(640*H/W)//2*2; det = cv2.FaceDetectorYN.create(os.path.join(D,"modelos/yunet.onnx"), "", (dw, dh), .7)
ts, ps, ult = [], [], None; amostras = 0
for i, f in quadros(dw, dh):
    if i % 3: continue
    amostras += 1; _, r = det.detect(f)
    if r is None: continue
    r = max(r, key=lambda k: k[2]*k[3] - (0 if ult is None else 4*abs(k[0]+k[2]/2-ult)*k[3]/10))
    ult = r[0]+r[2]/2; ts.append(i); ps.append((ult/dw*W, (r[1]+r[3]/2)/dh*H, r[3]/dh*H))
if len(ts) < amostras*.5: avisos.append(f"rosto em so {len(ts)}/{amostras} amostras")
P = np.array(ps) if ps else np.array([[W/2, H*.4, H*.2]]); ts = ts or [0]
bruto = np.stack([np.interp(np.arange(N), ts, P[:, k]) for k in range(3)], 1)
def gauss(x, s):
    r = int(3*s*FPS); k = np.exp(-.5*(np.arange(-r, r+1)/(s*FPS))**2); k /= k.sum()
    return np.convolve(np.pad(x, r, "edge"), k, "valid")
def seguir(x, folga):   # ignora tremidas menores que a folga, acompanha o resto
    o = np.empty_like(x); p = np.median(x[:15])
    for i, v in enumerate(x):
        if abs(v-p) > folga: p = v-np.sign(v-p)*folga
        o[i] = p
    return o
fh = np.median(bruto[:, 2])
cx = gauss(seguir(gauss(bruto[:, 0], .1), fh*.05), .28); cy = gauss(seguir(gauss(bruto[:, 1], .1), fh*.08), .35)

# --- zoom: base + aproximacao lenta + enfases + leve troca a cada corte de pausa
Z = np.full(N, c.get("zoom", 1.22)); 
for k, (a, b) in enumerate(blocos): Z[a:b] *= (1.07 if k % 2 else 1.0)*np.linspace(1, 1.05, b-a)
alvo = np.zeros(N)
for t, d in c.get("enfase", []): alvo[max(0, q(t)):q(t+d)] = 1
Z *= 1+.16*gauss(alvo, .18)
# titulo: cinco entradas possiveis; SOCO = instante do soco leve de camera, junto com a virada do titulo
ANIM = c.get("animacao", "batida"); SOCO = {"batida": .55, "digitando": 1.0, "palavras": None, "deslize": .5, "tarja": 1.1}
if ANIM not in SOCO: raise SystemExit(f"animacao desconhecida: {ANIM}. Use: {', '.join(SOCO)}")
SOCO = SOCO[ANIM]
if ANIM == "palavras": SOCO = .2*len(c.get("gancho", "").split("|")[0].split())
if "|" in c.get("gancho", ""):
    s = np.arange(N)/FPS-SOCO; Z *= 1+.06*np.where(s < 0, 0, np.exp(-np.maximum(s, 0)/.22))

# --- legenda
AM, VM = "&H0000E5FF&", "&H003C3CFF&"
def tc(t): return f"{int(t//3600)}:{int(t%3600//60):02d}:{t%60:05.2f}"
grupos = []
for f in frases:
    g = []
    for w in f:
        if g and (len(g) == 3 or w["s"]-g[-1]["e"] > .45 or len(" ".join(x["w"] for x in g+[w])) > 17 or g[-1]["w"][-1] in ",.?!"): grupos.append(g); g = []
        g.append(w)
    grupos.append(g)
limpa = lambda s: re.sub(r"[.,;:]+$", "", s).upper(); ev = []
for k, g in enumerate(grupos):
    prox = novo(grupos[k+1][0]["s"]) if k+1 < len(grupos) else dur
    for i, w in enumerate(g):
        t0 = novo(w["s"]); t1 = novo(g[i+1]["s"]) if i+1 < len(g) else min(prox, novo(w["e"])+.35)
        if t1-t0 < .01: continue
        forte = any(t-.05 <= w["s"] < t+d for t, d in c.get("enfase", []))
        pop = "{\\fscx82\\fscy82\\t(0,110,\\fscx100\\fscy100)}" if i == 0 else ""
        ev.append(f"Dialogue: 0,{tc(t0)},{tc(t1)},L,,0,0,0,,{pop}" + " ".join(f"{{\\1c{VM if forte else AM}}}{limpa(x['w'])}{{\\1c&HFFFFFF&}}" if j == i else limpa(x["w"]) for j, x in enumerate(g)))
if c.get("gancho"):
    c["gancho"] = c["gancho"].upper()   # titulo na tela sempre em caixa alta
    from PIL import ImageFont
    larg = max(ImageFont.truetype(f"{D}/fontes/Montserrat-Black.ttf", 1000).getlength(l) for l in c["gancho"].replace("*", "").split("|"))/1000
    fs = min(92, int(900*1.562/larg))   # 1.562 = altura da fonte (OS/2 win), como o libass mede
    if fs < 62: avisos.append("titulo pequeno na tela: encurte")
    MF = ImageFont.truetype(f"{D}/fontes/Montserrat-Black.ttf", 1000); lg = lambda s: MF.getlength(s)/1000*fs/1.562
    FIM = 4.0; linhas = c["gancho"].split("|"); AMB = "&H0000E5FF&"
    def tit(t0, t1, l, x, y, tags, cam=1, an=5, sai=True, pos=True):
        ev.append(f"Dialogue: {cam},{tc(t0)},{tc(t1)},G,,0,0,0,,{{\\an{an}"+(f"\\pos({x:.0f},{y})" if pos else "")+f"\\fs{fs}"+("\\fad(0,180)" if sai else "")+f"{tags}}}{l}")
    def bate(z0, ms): return f"\\fscx{z0}\\fscy{z0}\\t(0,140,\\fscx94\\fscy94)\\t(140,240,\\fscx100\\fscy100)\\t(240,{ms},\\fscx104\\fscy104)"
    n1 = 0
    for k, l in enumerate(linhas):
        puro = l.replace("*", ""); y = int(215+fs/2+k*(fs+26)); esq = 540-lg(puro)/2
        cor_l = re.sub(r"\*(.+?)\*", lambda m: f"{{\\1c{AMB}}}{m[1]}{{\\1c&HFFFFFF&}}", l).replace("*", "")
        amarela = "*" in l; tinta = f"\\1c{AMB}" if amarela else ""
        cabe = lambda z: min(z, int(100*1030/lg(puro)))
        if ANIM == "batida":        # linha 1 bate no quadro zero, linha 2 chega depois
            t0 = k*SOCO; tit(t0, FIM, cor_l, 540, y, bate(cabe(135 if k else 150), int((FIM-t0)*1000)), 1+k)
        elif ANIM == "digitando":   # letra por letra, com cursor; a 1a palavra ja esta no quadro zero
            ini = SOCO*k; passo = .75/max(1, len(puro)); d0 = len(puro.split()[0]) if k == 0 else 1
            for m in range(d0, len(puro)+1):
                t0 = ini+(m-d0)*passo; ult = m == len(puro)
                tit(t0, FIM if ult else t0+passo, puro[:m]+("" if ult else "|"), esq, y, tinta, 1+k, 4, ult)
        elif ANIM == "palavras":    # uma palavra por vez, no ritmo de fala
            x = esq
            for w in puro.split():
                t0 = .2*n1; tit(t0, FIM, w, x+lg(w)/2, y, tinta+f"\\fscx130\\fscy130\\t(0,110,\\fscx96\\fscy96)\\t(110,180,\\fscx100\\fscy100)", 1+n1); n1 += 1; x += lg(w+" ")
        elif ANIM == "deslize":     # linha 1 da esquerda, linha 2 da direita
            t0 = k*SOCO; x0 = 540+(900 if k else -300)
            tit(t0, FIM, cor_l, 540, y, f"\\move({x0},{y},540,{y},0,230)", 1+k, pos=False)
        elif ANIM == "tarja":       # linha 2 coberta por tarja amarela que se abre na virada
            tit(0, FIM, cor_l, 540, y, "", 1+k)
            if k:
                a, b = int(esq-16), int(540+lg(puro)/2+16); h = int(fs/2+10); msa = int(SOCO*1000)
                ev.append(f"Dialogue: 9,{tc(0)},{tc(SOCO+.4)},G,,0,0,0,,{{\\an7\\pos(0,0)\\bord0\\shad0\\1c{AMB}\\clip({a},0,{b},1920)\\t({msa},{msa+350},\\clip({b},0,{b},1920))\\p1}}m {a} {y-h} l {b} {y-h} l {b} {y+h} l {a} {y+h}{{\\p0}}")
ass = saida[:-4]+".ass"
open(ass, "w").write("""[Script Info]
ScriptType: v4.00+
PlayResX: 1080
PlayResY: 1920
WrapStyle: 2

[V4+ Styles]
Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding
Style: L,Montserrat Black,94,&H00FFFFFF,&H0,&H00000000,&H80000000,0,0,0,0,100,100,0,0,1,9,3,2,90,150,540,1
Style: G,Montserrat Black,66,&H00FFFFFF,&H0,&H00101010,&H00101010,0,0,0,0,100,100,0,0,3,16,0,8,60,60,215,1

[Events]
Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text
"""+"\n".join(ev)+"\n")

# --- 2a passada: desenha cada quadro com posicao fracionada (sem tremida de pixel) e codifica
au = "".join(f"[1:a]atrim={a/FPS:.4f}:{b/FPS:.4f},asetpts=PTS-STARTPTS,afade=t=in:d=0.01,afade=t=out:st={(b-a)/FPS-.01:.3f}:d=0.01[a{i}];" for i, (a, b) in enumerate(blocos))
n = len(blocos); au += "".join(f"[a{i}]" for i in range(n))+f"concat=n={n}:v=0:a=1,loudnorm=I=-14:TP=-1.5:LRA=11,aresample=48000[ao]"
enc = subprocess.Popen(["ffmpeg","-nostdin".replace("-nostdin","-y"),"-loglevel","error","-f","rawvideo","-pix_fmt","bgr24","-s",f"{OW}x{OH}","-r",str(FPS),"-i","-","-ss",str(A),"-t",str(N/FPS+.2),"-i",video,
    "-filter_complex",f"[0:v]eq=contrast=1.07:saturation=1.14:gamma=0.97,unsharp=5:5:0.5,ass={ass}:fontsdir={D}/fontes[vo];{au}","-map","[vo]","-map","[ao]","-c:v","libx264","-preset","veryfast","-crf","19","-pix_fmt","yuv420p","-c:a","aac","-b:a","192k","-movflags","+faststart",saida], stdin=subprocess.PIPE)
uso = np.zeros(N, bool)
for a, b in blocos: uso[a:b] = True
desvio, borda = [], 0
for i, f in quadros(W, H):
    if not uso[i]: continue
    h = H/Z[i]; w = h*9/16; s = OH/h
    x0 = cx[i]-w/2; y0 = cy[i]-h*.41; x = min(max(x0, 0), W-w); y = min(max(y0, 0), H-h); borda += abs(y-y0) > 1 or abs(x-x0) > 1
    desvio.append(((bruto[i, 0]-x)*s, (bruto[i, 1]-y)*s))
    enc.stdin.write(cv2.warpAffine(f, np.float32([[s, 0, -x*s], [0, s, -y*s]]), (OW, OH), flags=cv2.INTER_CUBIC, borderMode=cv2.BORDER_REPLICATE).tobytes())
enc.stdin.close(); assert enc.wait() == 0
desvio = np.array(desvio); u = bruto[uso]; s0 = OH/(H/np.median(Z))
print(json.dumps({"saida": saida, "duracao": round(dur, 1), "pausas_cortadas": n-1, "rosto_detectado": f"{len(ts)}/{amostras}",
  "rosto_anda_px_camera_parada": [int(np.ptp(u[:, 0])*s0), int(np.ptp(u[:, 1])*s0)], "rosto_anda_px_seguindo": [int(np.ptp(desvio[:, 0])), int(np.ptp(desvio[:, 1]))],
  "quadros_na_borda_%": round(100*borda/len(desvio)), "avisos": avisos}, ensure_ascii=False))
