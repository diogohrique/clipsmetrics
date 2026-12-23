"""Mistura narração + trilha gerada + efeitos. Uso: mixar.py NARRACAO.wav INICIO DUR EVENTOS.json SAIDA.wav [batida: inicio,pausa,volta]"""
import sys,json,subprocess,os,numpy as np
SR=48000; nar,ini,dur,ev,out=sys.argv[1],float(sys.argv[2]),float(sys.argv[3]),json.load(open(sys.argv[4])),sys.argv[5]; D=os.path.dirname(os.path.abspath(__file__)); N=int(dur*SR)
def ler(p,*a): return np.frombuffer(subprocess.run(["ffmpeg","-nostdin","-loglevel","error",*a,"-i",p,"-ac","2","-ar",str(SR),"-f","f32le","-"],capture_output=True,check=True).stdout,np.float32).reshape(-1,2).copy()
voz=np.zeros((N,2)); v=ler(nar,"-ss",str(ini),"-t",str(dur)); voz[:len(v)]=v[:N]
if len(sys.argv)>6: PERC=[float(q) for q in sys.argv[6].split(',')]  # inicio,pausa,volta da batida
else: PERC=None
# trilha: baixo, pad e dedilhado em ré menor
bpm=96; b=60/bpm; mus=np.zeros((N+SR*3,2)); r=np.random.default_rng(3); f=lambda m:440*2**((m-69)/12)
def nota(t0,m,d,g,tipo,pan=0):
    n=int(d*SR); t=np.arange(n)/SR; h=f(m)
    if tipo=="pad": x=sum(np.sin(2*np.pi*h*k*(1+q)*t+k)/k**1.6 for k in(1,2,3) for q in(-.002,.0025))*np.minimum(1,t/.5)*np.minimum(1,(d-t)/.6)
    elif tipo=="baixo": x=(np.sin(2*np.pi*h*t)+.35*np.sin(4*np.pi*h*t))*np.exp(-t*3.2)*np.minimum(1,t/.006)
    else: x=(np.sin(2*np.pi*h*t)+.4*np.sin(4*np.pi*h*t)*np.exp(-t*9)+.15*np.sin(6*np.pi*h*t)*np.exp(-t*16))*np.exp(-t*5.5)*np.minimum(1,t/.004)
    i=int(t0*SR)
    if i<len(mus): x=x[:len(mus)-i]*g; mus[i:i+len(x)]+=np.stack([x*(1-pan),x*(1+pan)],1)
AC=[(38,[62,65,69]),(34,[58,62,65]),(41,[60,65,69]),(36,[60,64,67])]
for c in range(int(dur/(b*4))+1):
    bx,ac=AC[c%4]; T=c*4*b
    for m in ac: nota(T,m-12,4*b+.5,.045,"pad",r.uniform(-.4,.4))
    for k in(0,1.5,2,3.5): nota(T+k*b,bx,.7,.26,"baixo")
    for k in range(8): nota(T+k*b/2,ac[[0,1,2,1,0,2,1,2][k]]+12*(k%4==2),.8,.085,"pluck",.5*(-1)**k)
if PERC:
    t=np.arange(int(.3*SR))/SR; bum=np.sin(2*np.pi*(48*t+9*(1-np.exp(-t*28))))*np.exp(-t*13); tq=np.arange(int(.06*SR))/SR
    for q in range(int(dur/(b/2))):
        T=q*b/2
        if T<PERC[0] or PERC[1]<=T<PERC[2] or T>dur-1.2: continue
        i=int(T*SR)
        if q%4==0: mus[i:i+len(bum)]+=(bum*.34)[:,None]
        if q%2==1: h=np.diff(r.normal(size=len(tq)+1))*np.exp(-tq*75)*.05; mus[i:i+len(h)]+=h[:,None]
for d,g in((.27,.3),(.41,.2),(.63,.12)): k=int(d*SR); mus[k:]+=mus[:-k][:,::-1]*g*.6
mus=mus[:N]*np.minimum(1,np.arange(N)/SR/.4)[:,None]*np.minimum(1,(N-np.arange(N))/SR/.8)[:,None]
fx=np.zeros((N,2))
for e in ev:
    x=ler(f"{D}/sons/{e['som']}.wav")
    if e.get("ate"): n=int((e["ate"]-e["t"])*SR); x=np.tile(x,(n//len(x)+1,1))[:n]; q=min(n//2,SR//3); x[:q]*=np.linspace(0,1,q)[:,None]; x[-q:]*=np.linspace(1,0,q)[:,None]
    i=int(e["t"]*SR); x=x[:max(0,N-i)]; fx[i:i+len(x)]+=x*10**(e.get("db",0)/20)
env=np.abs(voz).max(1); k=int(.12*SR); env=np.convolve(env,np.ones(k)/k,"same"); duck=1-.45*np.minimum(1,env/.08)
voz=np.frombuffer(subprocess.run(["ffmpeg","-loglevel","error","-f","f32le","-ar",str(SR),"-ac","2","-i","-","-af","highpass=f=75,acompressor=threshold=-20dB:ratio=2.5:attack=8:release=140,equalizer=f=3200:t=q:w=1.1:g=2,volume=6dB","-f","f32le","-"],input=voz.astype(np.float32).tobytes(),capture_output=True,check=True).stdout,np.float32).reshape(-1,2)[:N]
mix=voz+mus*.40*duck[:,None]+fx*(1-.35*np.minimum(1,env/.08))[:,None]*.85
subprocess.run(["ffmpeg","-y","-loglevel","error","-f","f32le","-ar",str(SR),"-ac","2","-i","-","-af","loudnorm=I=-14:TP=-1.5:LRA=8,volume=3.2dB,alimiter=limit=0.86:attack=4:release=60:level=disabled","-ar",str(SR),out],input=mix.astype(np.float32).tobytes(),check=True)
rms=lambda x:20*np.log10(np.sqrt((x**2).mean())+1e-9); print("dB voz %.1f trilha %.1f efeitos %.1f"%(rms(voz),rms(mus*.40*duck[:,None]),rms(fx)))
