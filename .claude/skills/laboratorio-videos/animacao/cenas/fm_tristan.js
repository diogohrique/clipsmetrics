//@imagem LOGO ../marcas/foradomapa_tela.jpg
// A ILHA MAIS ISOLADA DO MUNDO (Tristan da Cunha). Tempos da narração fm_tristan.wav (44,0 s).
const S2=6.52, S3=12.26, S4=19.36, S5=24.7, S6=30.66, S7=36.12, S8=39.48, TC=41.5, TL=42.45, DUR=46.6, CORTES=[S2,S3,S4,S5,S6,S7,S8,TL];
// contornos bem simplificados (estilo desenho), coordenadas da tela
const AMS=[[-80,560],[40,520],[150,600],[250,700],[310,820],[300,950],[240,1080],[170,1220],[120,1380],[60,1500],[-80,1560]];
const AFR=[[1160,420],[960,440],[880,520],[860,640],[920,760],[1010,820],[1040,960],[1010,1120],[960,1260],[1000,1380],[1160,1420]];
function oceano(t,c1='#1d5fa8',c2='#0b2f63'){ceu(c1,c2);g.strokeStyle='rgba(255,255,255,.07)';g.lineWidth=3;for(let i=0;i<40;i++){const y=rnd(i)*H,x=passa(rnd(i+3)*W+t*20,W+200)-100;g.beginPath();g.moveTo(x,y);g.quadraticCurveTo(x+30,y-12,x+60,y);g.stroke()}}
function pino(x,y,k,c='#e2384a'){if(k<=0)return;const yy=y-mix(500,0,sai(lim(k)));g.save();g.translate(x,yy);g.beginPath();g.arc(0,-60,34,Math.PI*.82,Math.PI*.18);g.lineTo(0,0);g.closePath();g.fillStyle=c;g.fill();g.strokeStyle='#12101f';g.lineWidth=6;g.stroke();circ(0,-60,13,'#fff');g.restore();if(k>=1){g.globalAlpha=.5*(1-((t0=>t0)(0)));}g.globalAlpha=1}
function linhaTracejada(x0,y0,x1,y1,k,c='#ffd23e'){if(k<=0)return;g.save();g.strokeStyle=c;g.lineWidth=9;g.setLineDash([24,18]);g.lineCap='round';g.beginPath();g.moveTo(x0,y0);g.lineTo(mix(x0,x1,k),mix(y0,y1,k));g.stroke();g.restore()}
function riscado(desenho,x,y,k,xk){if(k<=0)return;g.save();g.globalAlpha=lim(k*2);g.translate(x,y);g.scale(mix(.4,1,mola(lim(k))),mix(.4,1,mola(lim(k))));circ(0,0,150,'#fff');desenho();if(xk>0){g.strokeStyle='#e2384a';g.lineWidth=26;g.lineCap='round';g.beginPath();g.moveTo(-100,-100);g.lineTo(mix(-100,100,xk),mix(-100,100,xk));g.stroke();if(xk>=1){g.beginPath();g.moveTo(100,-100);g.lineTo(-100,100);g.stroke()}}g.restore()}
// 1. sem aeroporto, sem estrada, 2.400 km
function abre(t){oceano(t,'#2a7fc8','#0d3f7a');marOnda(1250,'#1f6fb5','#0b2f63',t,8);
 const ix=540;pol([[ix-200,1270],[ix-80,1140],[ix,1100],[ix+90,1150],[ix+200,1270]],'#3d7a4a');pol([[ix-30,1112],[ix,1100],[ix+30,1114],[ix+8,1130]],'#f4f8ff');
 riscado(()=>{g.fillStyle='#5b7bd5';pol([[-110,10],[90,-20],[120,0],[90,20],[-110,10]],'#5b7bd5');pol([[-10,-10],[-60,-90],[-30,-90],[40,-12]],'#3d5ab0');pol([[-10,10],[-60,90],[-30,90],[40,12]],'#3d5ab0');pol([[-100,0],[-130,-50],[-110,-50],[-80,0]],'#3d5ab0')},300,820,seg(t,.82,1.1),seg(t,1.25,1.5));
 riscado(()=>{pol([[-60,110],[-20,-110],[20,-110],[60,110]],'#4a4a5a');for(let i=0;i<4;i++)ret(-5,-90+i*55,10,30,3,'#ffd23e')},780,820,seg(t,2.02,2.3),seg(t,2.45,2.7));
 numero(t,'O VIZINHO MAIS PERTO',2400,'',' KM',4.3,5.3,6.5,0,100)}
// 2. no meio do Atlântico: mapa com pino
function mapa(t){const u=t-S2,z=mix(1.25,1,sai(seg(u,0,1.2)));oceano(t);g.save();g.translate(540,1000);g.scale(z,z);g.translate(-540,-1000);contorno(AMS,'#4c9a5a');contorno(AFR,'#c9a56a');txt('AMÉRICA DO SUL',175,780,32,'#fff',{borda:9,rot:-.2});txt('ÁFRICA',1010,700,40,'#fff',{borda:9});
 const p=seg(t,7.24,7.6);if(p>=1){const r=(t*1.2)%1;g.strokeStyle=`rgba(255,210,62,${1-r})`;g.lineWidth=6;g.beginPath();g.arc(600,1180,20+r*120,0,7);g.stroke()}pino(600,1180,p);g.restore();
 pilula('TRISTAN DA CUNHA',700,seg(t,7.24,7.6),'#ffd23e','#12101f',58);pilula('MENOS DE 300 MORADORES',860,seg(t,10.96,11.3),'#12101f','#fff',50)}
// 3. só de navio, 6 dias, se o mar deixar
function travessia(t){const u=t-S3,tem=seg(t,18.0,18.6);ceu(cor('#6fb8e8','#2a3350',tem),cor('#d8eef7','#56607a',tem));for(let i=0;i<4;i++)nuvem(passa(rnd(i+3)*1500+t*40,1700)-400,520+i*120,1.3,cor('#ffffff','#7a7f92',tem),.8);
 marOnda(1150,cor('#2a8fd0','#1d3e5f',tem),'#0b2448',t,mix(14,40,tem));navio(mix(250,800,u/7),1160,1,t,1+2*tem);marOnda(1250,cor('#1f7fc0','#173450',tem),'#08203f',t+1,mix(10,34,tem));
 if(tem>0){g.globalAlpha=tem*.5;g.strokeStyle='#cfd8ea';g.lineWidth=3;for(let i=0;i<60;i++){const x=passa(rnd(i)*W-t*300,W),y=passa(rnd(i+9)*H+t*900,H);g.beginPath();g.moveTo(x,y);g.lineTo(x-14,y+40);g.stroke()}g.globalAlpha=1}
 pilula('SÓ DE NAVIO',880,seg(t,14.0,14.3)*(1-seg(t,16.7,16.9)),'#12101f','#fff',56);numero(t,'SAINDO DA ÁFRICA DO SUL',6,'',' DIAS',16.94,17.5,19.3,0,1);pilula('SE O MAR DEIXAR',880,seg(t,18.3,18.6),'#e2384a','#fff',56)}
// 4. a ilha é um vulcão, vilarejo espremido
function vulcao(t){const u=t-S4;ceu('#78bfe8','#cfeaf5');brilho(860,420,380,'#fff6c0',.5);marOnda(1300,'#2a8fd0','#0c4f8a',t,7);
 const z=1+.05*u;g.save();g.translate(540,1250);g.scale(z,z);g.translate(-540,-1250);pol([[-100,1310],[120,1180],[330,820],[470,640],[610,640],[750,820],[960,1180],[1180,1310]],'#5a6b4a');pol([[470,640],[610,640],[750,820],[960,1180],[1180,1310],[700,1310]],'rgba(0,0,0,.18)');pol([[470,640],[610,640],[590,690],[540,670],[490,700]],'#3e3a34');
 for(let i=0;i<3;i++)nuvem(380+i*110-Math.sin(t*.4+i)*20,610-i*20,.7,'#fff',.85);
 pol([[-100,1310],[60,1230],[300,1215],[600,1225],[900,1215],[1180,1310]],'#7fae5a');for(let i=0;i<11;i++)casa(40+i*92,1262,.62,i+30,t);g.restore();
 pilula('A ILHA É UM VULCÃO',880,seg(t,19.94,20.3),'#e2574c','#fff',56);pilula('UM ÚNICO VILAREJO',1070,seg(t,22.06,22.4),'#12101f','#fff',50)}
// 5. quase todo mundo é parente: poucos sobrenomes
function familia(t){const u=t-S5;ceu('#f6e7cf','#f1c98f');g.strokeStyle='#8a6a42';g.lineWidth=8;
 const N=[[540,560],[300,760],[780,760],[180,960],[420,960],[660,960],[900,960]];[[0,1],[0,2],[1,3],[1,4],[2,5],[2,6]].forEach(([a,b],i)=>{const k=seg(t,25.2+i*.12,25.6+i*.12);if(k>0){g.beginPath();g.moveTo(N[a][0],N[a][1]);g.lineTo(mix(N[a][0],N[b][0],k),mix(N[a][1],N[b][1],k));g.stroke()}});
 N.forEach(([x,y],i)=>{const k=mola(seg(t,25.1+i*.12,25.5+i*.12));if(k>0){g.save();g.translate(x,y);g.scale(k,k);circ(0,0,62,'#fff');g.restore();if(k>.5)gente(x,y+48,.75,i+2,t)}});
 const S=['GLASS','SWAIN','ROGERS','HAGAN','GREEN','REPETTO','LAVARELLO'];S.forEach((s,i)=>{const k=seg(t,27.94+i*.28,28.2+i*.28);if(k<=0)return;const x=[250,540,830,250,540,830,540][i],y=[1110,1110,1110,1200,1200,1200,1290][i];g.save();g.globalAlpha=lim(k*2);g.translate(x,y);g.scale(mix(1.6,1,sai(k)),mix(1.6,1,sai(k)));g.font='900 40px M';const w=g.measureText(s).width+50;ret(-w/2,-34,w,68,34,'#12101f');txt(s,0,2,40,'#ffd23e',{borda:0});g.restore()});
 pilula('QUASE TODO MUNDO É PARENTE',470,seg(t,26.28,26.6),'#e2574c','#fff',46)}
// 6. Santa Helena a 2.400 km
function vizinho(t){const u=t-S6;oceano(t);contorno(AFR,'#c9a56a');const A=[380,1200],B=[760,780];circ(A[0],A[1],22,'#4c9a5a');circ(B[0],B[1],22,'#4c9a5a');
 pino(A[0],A[1],seg(t,30.7,31),'#ffd23e');pino(B[0],B[1],seg(t,32.98,33.3));linhaTracejada(A[0],A[1],B[0],B[1],seg(t,33.5,34.6));
 txt('TRISTAN',A[0],A[1]+75,44,'#ffd23e',{borda:10});if(t>32.98)txt('SANTA HELENA',B[0]-40,B[1]+75,44,'#fff',{borda:10,a:seg(t,32.98,33.3)});
 numero(t,'ATÉ O VIZINHO MAIS PRÓXIMO',2400,'',' KM',34.1,35.0,36.1,0,100)}
// 7. comparação: São Paulo até Belém
const BR=[[190,700],[300,640],[420,600],[520,640],[600,600],[680,630],[760,680],[840,720],[940,800],[930,880],[880,960],[840,1080],[780,1160],[700,1230],[640,1300],[580,1380],[520,1460],[470,1440],[480,1360],[420,1290],[380,1200],[330,1120],[260,1080],[220,1000],[180,920],[170,820]];
function brasil(t){const u=t-S7;ceu('#e8f4fb','#bfe0f2');const z=mix(1.15,1,sai(seg(u,0,1)));g.save();g.translate(540,1000);g.scale(z,z);g.translate(-540,-1000);contorno(BR,'#4c9a5a');
 const SP=[640,1250],BE=[640,660];pino(SP[0],SP[1],seg(t,36.86,37.2));txt('SÃO PAULO',SP[0]+20,SP[1]+70,42,'#fff',{borda:10,a:seg(t,36.86,37.2)});
 linhaTracejada(SP[0],SP[1]-60,BE[0],BE[1],seg(t,37.66,38.6),'#ffd23e');pino(BE[0],BE[1],seg(t,38.6,38.9),'#ffd23e');txt('BELÉM',BE[0]+150,BE[1]-40,48,'#ffd23e',{borda:11,a:seg(t,38.6,38.9)});g.restore();
 pilula('A MESMA DISTÂNCIA',540,seg(t,36.3,36.6),'#12101f','#fff',52)}
// 8. pergunta final
function fim(t){const u=t-S8;ceu('#0e1238','#2c2f78','#6a4a9a');for(let i=0;i<50;i++){g.globalAlpha=.3+.6*Math.abs(Math.sin(t*2+i));circ(rnd(i)*W,rnd(i+40)*800,1.5+rnd(i+80)*2.2,'#fff')}g.globalAlpha=1;marOnda(1200,'#173a70','#08142e',t,6);
 pol([[200,1220],[420,960],[540,900],[660,960],[880,1220]],'#2c3a2e');for(let i=0;i<7;i++)casa(260+i*80,1215,.5,i+70,t);
 const k=mola(seg(u,.05,.45));if(k>0){g.save();g.translate(540,560);g.scale(k,k);txt('VOCÊ MORARIA',0,0,96,'#fff');txt('LÁ?',0,120,150,'#ffd23e');g.restore()}balao(540,1170,mola(seg(t,TC-.05,TC+.35)))}
function quadro(t,n){limpa();treme(t,[.25,1.25,2.45,18.3],()=>{t<S2?abre(t):t<S3?mapa(t):t<S4?travessia(t):t<S5?vulcao(t):t<S6?familia(t):t<S7?vizinho(t):t<S8?brasil(t):t<TL?fim(t):marcaFM(t,TL)});CORTES.forEach(c=>flash(t,c));vinheta(.42);tituloDuplo(t,['A ILHA MAIS ISOLADA','DO MUNDO'],TL);legenda(t,LEG);grao(n)}
