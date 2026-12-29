//@imagem LOGO ../marcas/foradomapa_tela.jpg
// O LUGAR MAIS QUENTE ONDE VIVE GENTE (Dallol, Etiópia). Tempos da narração fm_dallol.wav (42,2 s).
const S2=6.26, S3=8.6, S4=13.54, S5=19.28, S6=24.5, S7=28.14, S8=31.18, S9=37.84, TC=40.36, TL=42.4, DUR=46.5, CORTES=[S2,S3,S4,S5,S6,S7,S8,S9,TL];
// calor tremendo no ar
function calor(t,a=.12){for(let i=0;i<7;i++){g.globalAlpha=a;ret(-50,300+i*230+Math.sin(t*3+i)*20,W+100,24,12,'#fff6d0')}g.globalAlpha=1}
// sol grande
function sol(x,y,r,t){brilho(x,y,r*3.2,'#ffcc33',.55);for(let i=0;i<12;i++){const a=i/12*Math.PI*2+t*.3;g.save();g.translate(x,y);g.rotate(a);pol([[r+20,-16],[r+70+Math.sin(t*4+i)*10,0],[r+20,16]],'#ffd23e');g.restore()}circ(x,y,r,'#ffe27a');circ(x,y,r*.82,'#fff0a8')}
// terreno de sal com formações coloridas
function chaoSal(y,t,cores=1){pol([[-50,y],[W+50,y],[W+50,H+50],[-50,H+50]],'#f2e6c0');
 if(cores)for(let i=0;i<10;i++){const x=rnd(i+3)*W,yy=y+70+rnd(i+13)*(H-y-200),r=60+rnd(i)*90;g.save();g.translate(x,yy);g.scale(1,.38);circ(0,0,r+26,'#f6d34a');circ(0,0,r,i%3?'#3ec48a':'#c8e04a');circ(-r*.3,-r*.2,r*.35,'rgba(255,255,255,.5)');g.restore()}
 for(let i=0;i<6;i++){const x=80+i*190,yy=y-10;pol([[x-40,yy+10],[x-20,yy-60-rnd(i)*50],[x+5,yy-30],[x+25,yy-80-rnd(i+5)*40],[x+45,yy+10]],i%2?'#e8a33a':'#d8c070')}}
// camelo
function camelo(x,y,e,t,s=0){const b=Math.sin(t*5+s)*10;g.save();g.translate(x,y);g.scale(e,e);g.strokeStyle='#8a5a2a';g.lineWidth=14;g.lineCap='round';g.beginPath();for(const [px,o] of[[-60,b],[-30,-b],[40,b],[70,-b]]){g.moveTo(px,-90);g.lineTo(px+o*.6,0)}g.stroke();
 g.beginPath();g.ellipse(0,-120,100,46,0,0,7);g.fillStyle='#c48a4a';g.fill();circ(-10,-165,40,'#c48a4a');g.lineWidth=26;g.strokeStyle='#c48a4a';g.beginPath();g.moveTo(80,-130);g.quadraticCurveTo(130,-170,120,-230);g.stroke();g.beginPath();g.ellipse(140,-236,34,18,.2,0,7);g.fillStyle='#c48a4a';g.fill();circ(146,-244,4,'#12101f');
 ret(-70,-190,100,40,6,'#f6f2ea');ret(-60,-230,90,40,6,'#ece6da');g.restore()}
function abre(t){ceu('#f6a23a','#ffe2a0');sol(CX,620,110,t);chaoSal(1150,t);calor(t);
 pilula('OUTRO PLANETA?',900,seg(t,2.0,2.3),'#12101f','#fff',58);carimbo('O MAIS QUENTE',CX,1580,seg(t,5.1,5.3),'#e2384a',90)}
function nome(t){ceu('#f0b050','#ffe8b0');chaoSal(1100,t);calor(t,.1);
 const k=sai(seg(t,S2,S2+.5));g.save();g.translate(CX,700);g.scale(k,k);pol([[-180,-140],[60,-170],[170,-80],[200,40],[110,150],[-40,170],[-170,90],[-210,-40]],'#3a7a4a');txt('ETIÓPIA',0,30,40,'#fff',{borda:0});
 const p=mola(seg(t,6.5,6.9));g.translate(40,-110);g.scale(p,p);circ(0,-40,34,'#e2384a');pol([[-24,-24],[24,-24],[0,20]],'#e2384a');circ(0,-40,12,'#fff');g.restore();
 pilula('DALLOL, DESERTO DE DANAKIL',1000,seg(t,7.0,7.3),'#ffd23e','#12101f',50)}
function termometro(t){ceu('#e8702a','#ffc070');sol(900,420,80,t);chaoSal(1250,t,0);calor(t,.15);
 const X=CX-260,Y0=1150,h=560,f=sai(seg(t,11.0,12.4));ret(X-40,Y0-h-40,80,h+60,40,'#fff');circ(X,Y0+40,80,'#fff');circ(X,Y0+40,62,'#e2384a');ret(X-22,mix(Y0,Y0-h+40,f),44,mix(0,h-40,f)+40,22,'#e2384a');
 for(let i=0;i<8;i++)ret(X+44,Y0-i*70,30,8,4,'#12101f');
 numero(t,'MÉDIA DO ANO INTEIRO',35,'~','°C',12.06,12.7,S4,0,1)}
function chao(t){ceu('#f0a040','#ffe0a0');const Y=900;
 // régua do nível do mar
 g.setLineDash([30,20]);g.strokeStyle='#2f7fb0';g.lineWidth=10;g.beginPath();g.moveTo(-50,Y-120);g.lineTo(W+50,Y-120);g.stroke();g.setLineDash([]);pilula('NÍVEL DO MAR',Y-200,seg(t,14.68,14.9),'#2f7fb0','#fff',46);
 const d=sai(seg(t,13.6,14.4));g.save();g.translate(0,mix(-200,0,d));chaoSal(Y,t);g.restore();
 pilula('SAL',1560,seg(t,16.04,16.2),'#fff','#12101f',56,260);pilula('ENXOFRE',1560,seg(t,16.64,16.8),'#f6d34a','#12101f',56,700);pilula('LAGOAS VERDES',1680,seg(t,17.38,17.6),'#3ec48a','#fff',56)}
function acido(t){ceu('#2a3a1a','#5a7a2a');const d=g.createRadialGradient(CX,1000,60,CX,1000,520);d.addColorStop(0,'#c8f05a');d.addColorStop(1,'#2a9a5a');g.save();g.translate(CX,1000);g.scale(1,.6);g.translate(-CX,-1000);g.fillStyle=d;g.beginPath();g.arc(CX,1000,520,0,7);g.fill();g.restore();
 for(let i=0;i<16;i++){const q=(t*.6+rnd(i))%1;g.globalAlpha=1-q;circ(CX-400+rnd(i+3)*800,1000-160+rnd(i+7)*320-q*80,8+q*24,'#eaffb0')}g.globalAlpha=1;
 carimbo('NÃO CHEGUE PERTO',CX,1620,seg(t,19.64,19.9),'#e2384a',80);numero(t,'PH',1,'<','',23.88,23.95,S6,1,1)}
function vida(t){ceu('#1a2a1a','#3a5a2a');circ(CX,900,380,'#0e1a12');g.save();g.beginPath();g.arc(CX,900,360,0,7);g.clip();g.fillStyle='#b8e050';g.fillRect(CX-360,540,720,720);
 for(let i=0;i<10;i++){g.globalAlpha=.5+.5*Math.sin(t*3+i);g.beginPath();g.ellipse(CX-250+rnd(i)*500,600+rnd(i+5)*600,26,10,t+i,0,7);g.fillStyle='#3a6a2a';g.fill()}g.globalAlpha=1;g.restore();
 g.strokeStyle='#e8e0d8';g.lineWidth=26;g.beginPath();g.arc(CX,900,370,0,7);g.stroke();ret(CX+250,1160,60,300,20,'#e8e0d8');
 const k=mola(seg(t,25.48,25.9));if(k>0){g.save();g.translate(CX,560);g.scale(k,k);circ(0,0,90,'#ffd23e');txt('?',0,8,130,'#12101f',{borda:0});g.restore()}}
function gente_(t){ceu('#f07a2a','#ffd080');sol(220,500,90,t);chaoSal(1150,t,0);calor(t,.16);
 for(let i=0;i<3;i++){const x=300+i*240;gente(x,1350,1.3,i+4,t);const k=(t*2+i)%1;ret(x-60,1350-200-k*30,40,30,6,'#fff')}
 for(let i=0;i<5;i++){g.globalAlpha=.6;circ(300+i*200+Math.sin(t*4+i)*10,1050-((t*120+i*60)%200),10,'#9ad6ff')}g.globalAlpha=1;
 pilula('NESSE CALOR',830,seg(t,30.3,30.5),'#e2384a','#fff',60)}
function caravana(t){ceu('#f6b860','#ffe6b8');sol(880,520,70,t);chaoSal(1150,t,0);
 // blocos de sal
 for(let i=0;i<6;i++)ret(80+i*70,1520+(i%2)*40,60,34,6,'#f6f2ea');gente(200,1500,1.1,9,t);
 const x=mix(W+200,-600,seg(t,33.9,37.8));for(let i=0;i<4;i++)camelo(x+i*300,1350,1,t,i);
 pilula('POVO AFAR',820,seg(t,32.22,32.5),'#ffd23e','#12101f',62);pilula('HÁ SÉCULOS',920,seg(t,36.72,36.9),'#12101f','#fff',54)}
function fim(t){const u=t-S9;ceu('#3a1a0a','#a04a1a','#f6a23a');sol(CX,1000,100,t);chaoSal(1250,t);calor(t,.1);
 const k=mola(seg(u,.05,.45));if(k>0){g.save();g.translate(CX,560);g.scale(k,k);txt('VOCÊ AGUENTARIA',0,0,90,'#fff');txt('UM DIA LÁ?',0,120,130,'#ffd23e');g.restore()}balao(CX,1600,mola(seg(t,TC-.05,TC+.35)))}
function quadro(t,n){limpa();treme(t,[.3,5.1,19.64,23.88],()=>{t<S2?abre(t):t<S3?nome(t):t<S4?termometro(t):t<S5?chao(t):t<S6?acido(t):t<S7?vida(t):t<S8?gente_(t):t<S9?caravana(t):t<TL?fim(t):marcaFM(t,TL)});CORTES.forEach(c=>flash(t,c));vinheta(.42);tituloDuplo(t,['O LUGAR MAIS QUENTE','ONDE VIVE GENTE'],TL);legenda(t,LEG);grao(n)}
