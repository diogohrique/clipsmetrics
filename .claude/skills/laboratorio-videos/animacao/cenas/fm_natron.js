//@imagem LOGO ../marcas/foradomapa_tela.jpg
// O LAGO VERMELHO QUE MUMIFICA (Lago Natron, Tanzânia). Tempos da narração fm_natron.wav (38,6 s).
const S2=4.98, S3=6.26, S4=12.94, S5=15.38, S6=19.98, S7=24.7, S8=32.56, S9=34.72, TC=36.94, TL=38.9, DUR=43, CORTES=[S2,S3,S4,S5,S6,S7,S8,S9,TL];
// lago vermelho com reflexo e crosta de sal
function lago(y,t,c1='#c8303a',c2='#6a0f1e',sal=1){const d=g.createLinearGradient(0,y,0,H);d.addColorStop(0,c1);d.addColorStop(1,c2);g.fillStyle=d;g.fillRect(-50,y,W+100,H-y+50);
 for(let i=0;i<14;i++){const yy=y+30+i*55,o=Math.sin(t*1.4+i)*30;g.globalAlpha=.18;ret(80+o+rnd(i)*300,yy,260+rnd(i+3)*300,8,4,'#ffb0a0')}g.globalAlpha=1;
 if(sal)for(let i=0;i<9;i++){const x=rnd(i+20)*W,yy=y+60+rnd(i+30)*(H-y-200);g.save();g.translate(x,yy);g.scale(1,.35);circ(0,0,60+rnd(i)*90,'rgba(250,240,230,.75)');circ(20,-10,30+rnd(i+5)*40,'rgba(255,255,255,.9)');g.restore()}}
// vulcão Ol Doinyo Lengai ao fundo
function vulcao(y,e=1){g.save();g.translate(CX+180,y);g.scale(e,e);pol([[-420,0],[-60,-460],[60,-460],[420,0]],'#5a4a52');pol([[-60,-460],[60,-460],[100,-380],[-20,-400],[-110,-380]],'#e8e0d8');g.restore()}
// flamingo de perfil
function flamingo(x,y,e,t,s=0){const b=Math.sin(t*3+s)*4;g.save();g.translate(x,y);g.scale(e,e);g.strokeStyle='#e86a8a';g.lineWidth=6;g.lineCap='round';g.beginPath();g.moveTo(-6,0);g.lineTo(-6,-110);g.moveTo(8,0);g.lineTo(14,-60);g.lineTo(4,-110);g.stroke();
 g.beginPath();g.ellipse(0,-140,52,30,-.15,0,7);g.fillStyle='#ff7fa0';g.fill();g.beginPath();g.ellipse(-22,-146,30,16,-.3,0,7);g.fillStyle='#f25a82';g.fill();
 g.lineWidth=11;g.strokeStyle='#ff7fa0';g.beginPath();g.moveTo(40,-150);g.quadraticCurveTo(78,-200+b,52,-250);g.quadraticCurveTo(36,-282,64,-290);g.stroke();circ(66,-290,14,'#ff7fa0');
 pol([[74,-296],[98,-284],[92,-270],[76,-280]],'#2a1a1a');circ(64,-294,3,'#12101f');g.restore()}
// pássaro coberto de sal (silhueta deitada)
function passaroSal(x,y,e,k){g.save();g.translate(x,y);g.scale(e,e);g.globalAlpha=1;const c=cor('#4a4a5a','#f4efe6',k);g.beginPath();g.ellipse(0,0,90,40,.05,0,7);g.fillStyle=c;g.fill();pol([[-80,-10],[-170,-60],[-150,10]],c);circ(90,-20,26,c);pol([[110,-24],[150,-14],[112,-8]],c);
 if(k>0){for(let i=0;i<14;i++){g.globalAlpha=k*.8;circ(-70+rnd(i)*170,-30+rnd(i+4)*50,4+rnd(i+8)*6,'#fff')}}g.restore()}
function abre(t){ceu('#f2a65a','#f7d6a0');vulcao(980,1);lago(980,t);const k=mola(seg(t,.2,.9));g.save();g.translate(CX,1400);g.scale(k,k);brilho(0,0,420,'#ff4050',.4);g.restore();
 pilula('VERMELHO COMO SANGUE',1150,seg(t,2.24,2.5),'#e2384a','#fff',56);carimbo('QUASE NADA VIVE',CX,1580,seg(t,3.44,3.7),'#12101f',72)}
function nome(t){ceu('#e9b070','#f8e0b0');vulcao(1000,1.1);lago(1000,t);
 // mapa da África simplificado com o pino
 const k=sai(seg(t,S2,S2+.5));g.save();g.translate(CX,700);g.scale(k,k);pol([[-150,-200],[60,-230],[150,-120],[170,10],[90,120],[40,260],[-40,240],[-90,80],[-180,0],[-200,-120]],'#3a7a4a');
 const p=mola(seg(t,5.3,5.7));g.translate(80,-20);g.scale(p,p);circ(0,-40,34,'#e2384a');pol([[-24,-24],[24,-24],[0,20]],'#e2384a');circ(0,-40,12,'#fff');g.restore();
 pilula('LAGO NATRON, TANZÂNIA',1180,seg(t,5.46,5.7),'#ffd23e','#12101f',56)}
function ph(t){ceu('#2a1a2e','#4a2a3e');lago(1250,t,'#b8283a','#4a0a18',0);
 // régua de pH
 const X0=140,X1=940,Y=700;for(let i=0;i<14;i++){const c=`hsl(${i<7?0+i*14:110+(i-7)*30},70%,55%)`;ret(X0+i*(X1-X0)/14,Y,(X1-X0)/14-4,60,6,c);txt(String(i+1),X0+i*(X1-X0)/14+26,Y+100,34,'#fff',{borda:6})}
 const m=sai(seg(t,7.3,7.9)),px=mix(X0+6*(X1-X0)/14,X0+10*(X1-X0)/14,m);pol([[px-26,Y-60],[px+26,Y-60],[px,Y-6]],'#ffd23e');
 const k=mola(seg(t,7.56,8.0));if(k>0){g.save();g.translate(CX,520);g.scale(k,k);txt('PH 10,5',0,0,150,'#ffd23e');g.restore()}
 // frasco de limpeza
 const f=mola(seg(t,8.48,8.9));if(f>0){g.save();g.translate(800,1050);g.scale(f,f);ret(-80,-160,160,230,30,'#4aa8e0');ret(-30,-210,60,60,10,'#e8e8f0');ret(-60,-90,120,70,10,'#fff');txt('AMÔNIA',0,-55,30,'#12101f',{borda:0});g.restore()}
 const q=mola(seg(t,10.24,10.6));if(q>0){g.save();g.translate(300,1080);g.scale(q,q);circ(0,0,110,'#ffcf9a');for(let i=0;i<6;i++){circ(-50+rnd(i)*100,-50+rnd(i+3)*100,14+rnd(i+6)*12,'#e2384a')}g.restore();pilula('QUEIMA A PELE',1250,seg(t,10.3,10.5),'#e2384a','#fff',58)}}
function microbios(t){ceu('#3a0a14','#6a1a2a');circ(CX,900,420,'#2a0a12');g.save();g.beginPath();g.arc(CX,900,400,0,7);g.clip();const d=g.createRadialGradient(CX,900,40,CX,900,400);d.addColorStop(0,'#ff5a6a');d.addColorStop(1,'#a01a30');g.fillStyle=d;g.fillRect(CX-400,500,800,800);
 for(let i=0;i<26;i++){const x=CX-360+rnd(i)*720+Math.sin(t*2+i)*20,y=540+rnd(i+9)*720+Math.cos(t*1.7+i)*20;g.save();g.translate(x,y);g.rotate(t+i);g.beginPath();g.ellipse(0,0,34,14,0,0,7);g.fillStyle=i%3?'#ff3a5a':'#ffd0d8';g.fill();g.restore()}
 for(let i=0;i<8;i++){g.save();g.translate(CX-300+rnd(i+40)*600,600+rnd(i+50)*600);g.rotate(.7);ret(-22,-22,44,44,4,'rgba(255,255,255,.85)');g.restore()}g.restore();
 g.strokeStyle='#e8e0d8';g.lineWidth=26;g.beginPath();g.arc(CX,900,410,0,7);g.stroke();ret(CX+270,1180,60,300,20,'#e8e0d8');
 pilula('MICRÓBIOS',1530,seg(t,13.6,13.85),'#ffd23e','#12101f',62);pilula('QUE ADORAM SAL',1620,seg(t,14.26,14.5),'#12101f','#fff',54)}
function internet(t){ceu('#1a1a3a','#3a2a5a');const k=sai(seg(t,S5,S5+.5));g.save();g.translate(CX,mix(1300,950,k));ret(-300,-520,600,1040,60,'#12101f');ret(-270,-470,540,900,30,'#f4f4f8');
 ret(-250,-450,500,70,14,'#e2384a');txt('VIRAL',0,-414,40,'#fff',{borda:0});ret(-250,-360,500,420,14,'#d8c8b8');passaroSal(0,-150,1.3,.9);
 txt('O LAGO QUE',0,140,48,'#12101f',{borda:0});txt('VIRA PEDRA?!',0,210,60,'#e2384a',{borda:0});for(let i=0;i<3;i++)ret(-230,280+i*40,460-i*80,18,8,'#c8c8d4');g.restore();
 carimbo('NÃO É BEM ASSIM',CX,600,seg(t,18.64,18.9),'#ffd23e',78)}
function mumia(t){ceu('#f2c08a','#f8e6c8');lago(1150,t,'#d8a0a0','#a05a5a',1);const k=suave(seg(t,20.9,23.5));
 passaroSal(CX,1300,1.6,k);if(t<20.6){g.save();g.translate(CX,mix(500,1240,sai(seg(t,19.98,20.6))));g.rotate(.4);pol([[-60,0],[60,0],[0,-30]],'#4a4a5a');g.restore()}
 pilula('O SAL SECA O CORPO',800,seg(t,21.92,22.2),'#12101f','#fff',56);carimbo('MÚMIA',CX,1000,seg(t,23.98,24.2),'#e2384a',110)}
function virada(t){ceu('#f6a0b0','#ffe0c8');vulcao(1000,.9);lago(1000,t,'#e85a6a','#9a2a3a',1);
 const n=Math.floor(lim(seg(t,26.0,30.0))*40);for(let i=0;i<n;i++){const x=40+rnd(i)*1000,y=1100+rnd(i+11)*600;flamingo(x,y,.5+(y-1100)/1400,t,i)}
 const k=mola(seg(t,29.5,29.9));if(k>0){g.save();g.translate(CX,560);g.scale(k,k);ret(-430,-120,860,240,40,'#12101f');txt('3 EM CADA 4',0,-20,88,'#ffd23e',{borda:0});txt('FLAMINGOS-PEQUENOS',0,64,42,'#fff',{borda:0});g.restore()}
 pilula('NASCEM AQUI',780,seg(t,30.74,31.0),'#ff7fa0','#fff',62)}
function predadores(t){ceu('#e88a5a','#f6c890');lago(1150,t,'#d04050','#7a1a28',1);for(let i=0;i<10;i++)flamingo(160+i*85,1250+(i%3)*40,.55,t,i);
 // hiena parada na margem
 const x=mix(-200,860,sai(seg(t,32.6,33.6)));g.save();g.translate(x,1080);g.scale(-1.1,1.1);ret(-90,-80,180,70,30,'#6a5a40');circ(-100,-80,34,'#6a5a40');pol([[-120,-110],[-110,-140],[-96,-108]],'#4a3a28');for(const p of[-60,60])ret(p-8,-14,16,70,6,'#4a3a28');g.restore();
 carimbo('NÃO CHEGAM PERTO',CX,700,seg(t,33.36,33.6),'#e2384a',80)}
function fim(t){const u=t-S9;ceu('#3a0a1a','#7a1a2a','#c83a3a');vulcao(1050,1);lago(1050,t);for(let i=0;i<6;i++)flamingo(200+i*140,1500,.5,t,i);
 const k=mola(seg(u,.05,.45));if(k>0){g.save();g.translate(CX,560);g.scale(k,k);txt('VOCÊ TOCARIA',0,0,96,'#fff');txt('ESSA ÁGUA?',0,120,130,'#ffd23e');g.restore()}balao(CX,1200,mola(seg(t,TC-.05,TC+.35)))}
function quadro(t,n){limpa();treme(t,[.3,18.64,23.98,29.5],()=>{t<S2?abre(t):t<S3?nome(t):t<S4?ph(t):t<S5?microbios(t):t<S6?internet(t):t<S7?mumia(t):t<S8?virada(t):t<S9?predadores(t):t<TL?fim(t):marcaFM(t,TL)});CORTES.forEach(c=>flash(t,c));vinheta(.42);tituloDuplo(t,['O LAGO VERMELHO','QUE MUMIFICA'],TL);legenda(t,LEG);grao(n)}
