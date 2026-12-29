//@imagem LOGO ../marcas/foradomapa_tela.jpg
// A CIDADE QUE QUEIMA POR BAIXO (Centralia, Pensilvânia). Tempos da narração fm_centralia.wav (44,3 s).
const S2=6.52, S3=8.52, S4=14.58, S5=17.38, S6=25.3, S7=30.24, S8=35.64, S9=40.28, TC=42.68, TL=44.6, DUR=48.7, CORTES=[S2,S3,S4,S5,S6,S7,S8,S9,TL];
// fumaça subindo de um ponto
function fumaca(x,y,t,n=6,e=1,a=.5){for(let i=0;i<n;i++){const q=((t*.35+i/n)%1),r=(30+q*110)*e;g.globalAlpha=a*(1-q);circ(x+Math.sin(t+i*2)*30*q*e,y-q*420*e,r,'#d8d4d0')}g.globalAlpha=1}
// brasa/carvão em brasa
function brasas(x,y,w,h,t,a=1){g.save();g.globalAlpha=a;const d=g.createLinearGradient(0,y,0,y+h);d.addColorStop(0,'#ff8a2a');d.addColorStop(1,'#a0180a');g.fillStyle=d;g.fillRect(x,y,w,h);for(let i=0;i<40;i++){const px=x+rnd(i)*w,py=y+rnd(i+7)*h;circ(px,py,6+rnd(i+3)*10,`rgba(255,${200+Math.sin(t*6+i)*50},80,${.5+.5*Math.sin(t*5+i)})`)}g.restore();brilho(x+w/2,y+h/2,Math.max(w,h)*.6,'#ff5a1a',.35*a)}
// rua com casas de madeira
function rua(t,y,cinza=0){pol([[-50,y],[W+50,y],[W+50,H+50],[-50,H+50]],cinza?'#5a5a60':'#6a6a70');ret(-50,y+120,W+100,14,0,'#e8d070');for(let i=0;i<5;i++)casa(100+i*230,y,.75,i+2,t)}
function rachadura(x,y,e,k){g.save();g.translate(x,y);g.scale(e,e);g.strokeStyle='#1a1414';g.lineWidth=8;g.lineCap='round';g.beginPath();g.moveTo(-120*k,0);g.lineTo(-60*k,-14);g.lineTo(0,6);g.lineTo(50*k,-10);g.lineTo(120*k,4);g.stroke();g.restore()}
function abre(t){ceu('#6a6a78','#b8b0a8');rua(t,1150,1);for(let i=0;i<5;i++)fumaca(150+i*200,1400+(i%2)*60,t+i,6,1,.45);brasas(-50,1600,W+100,400,t,.9);
 for(let i=0;i<6;i++){const x=80+i*190;pol([[x,1600],[x+40,1520],[x+80,1600]],'#ff9a3a')}
 numero(t,'PEGANDO FOGO DESDE','1962','','',4.24,4.25,S2,1962,1)}
function nome(t){ceu('#8a9ab8','#d8dce8');pinheiro(120,1250,1.2,'#3a5a4a',0);pinheiro(960,1250,1.3,'#3a5a4a',0);rua(t,1250,0);
 const k=mola(seg(t,6.8,7.2));g.save();g.translate(CX,980);g.scale(k,k);ret(-12,0,24,280,6,'#6a5a4a');ret(-300,-170,600,190,20,'#1f5a3a');g.strokeStyle='#fff';g.lineWidth=8;g.strokeRect(-284,-154,568,158);txt('CENTRALIA',0,-90,84,'#fff',{borda:0});txt('PENSILVÂNIA, EUA',0,-30,34,'#e8f0e0',{borda:0});g.restore()}
function corte(t){ceu('#9ab0c8','#d8e0e8');const Y=900;pol([[-50,Y],[W+50,Y],[W+50,H+50],[-50,H+50]],'#6a4a32');
 for(let i=0;i<6;i++)ret(-50,Y+80+i*130,W+100,4,0,'rgba(0,0,0,.2)');ret(-50,1350,W+100,170,0,'#1a1414');txt('VEIA DE CARVÃO',CX,1435,40,'#5a5050',{borda:0});
 // lixão pegando fogo
 for(let i=0;i<7;i++)circ(250+i*40,Y-20+rnd(i)*20,50,'#7a6a58');const f=seg(t,9.24,9.6);if(f>0){for(let i=0;i<5;i++){const h=60+Math.sin(t*9+i)*20;pol([[230+i*50,Y-20],[255+i*50,Y-20-h],[280+i*50,Y-20]],i%2?'#ffb03a':'#ff5a2a')}fumaca(380,Y-80,t,5,.8,.4)}
 // fogo descendo até o carvão
 const d=sai(seg(t,10.14,11.1));if(d>0){g.strokeStyle='#ff6a1a';g.lineWidth=26;g.lineCap='round';g.beginPath();g.moveTo(380,Y);g.lineTo(380+mix(0,120,d),mix(Y,1360,d));g.stroke();brilho(380+120*d,mix(Y,1360,d),120,'#ff7a2a',.6)}
 const c=seg(t,11.0,13.4);if(c>0)brasas(-50,1350,mix(500,W+100,sai(c)),170,t,1);
 pilula('MINA ABANDONADA',1250,seg(t,11.74,12.0),'#ffd23e','#12101f',54);carimbo('NUNCA APAGOU',CX,720,seg(t,12.86,13.1),'#e2384a',96)}
function fumacaChao(t){ceu('#9a9aa4','#d0ccc8');pol([[-50,1000],[W+50,1000],[W+50,H+50],[-50,H+50]],'#5a5a62');ret(-50,1300,W+100,16,0,'#e8d070');
 const R=[[220,1150],[600,1250],[880,1420],[380,1560],[750,1700]];R.forEach(([x,y],i)=>{const k=seg(t,15.0+i*.3,15.8+i*.3);rachadura(x,y,1.2,lim(k));if(k>0)fumaca(x,y,t+i,7,1.1,.55*lim(k))});
 pilula('FUMAÇA SAINDO DO CHÃO',800,seg(t,15.92,16.2),'#12101f','#fff',54)}
function buraco(t){ceu('#a8c0d8','#e0e8f0');pol([[-50,1100],[W+50,1100],[W+50,H+50],[-50,H+50]],'#5a8a4a');casa(860,1100,1.1,4,t);
 numero(t,'EM','1981','','',17.6,17.61,18.9,1981,1);
 const h=seg(t,20.58,21.0),k=lim(h);g.save();g.translate(CX,1350);g.scale(1,.4);circ(0,0,mix(0,180,k),'#1a0e08');if(k>0)brilho(0,0,200,'#ff5a1a',.4*k);g.restore();if(k>0)fumaca(CX,1350,t,6,1,.5*k);
 // menino cai e o primo puxa
 const cai=sai(seg(t,20.6,21.2)),pux=sai(seg(t,23.86,24.9));const by=mix(1330,1420,cai)-mix(0,130,pux);if(t>18.9)gente(CX-20+mix(0,-160,pux),by,.9,3,t);
 if(t>23.3)gente(CX-260,1330,1.05,8,t);if(t>23.9){g.strokeStyle='#22203c';g.lineWidth=12;g.beginPath();g.moveTo(CX-240,1250);g.lineTo(CX-20+mix(0,-160,pux),by-80);g.stroke()}
 pilula('12 ANOS',780,seg(t,19.48,19.7),'#ffd23e','#12101f',62);if(t>23.86)pilula('O PRIMO SALVOU',880,seg(t,23.86,24.1),'#3fa35a','#fff',54)}
function embora(t){ceu('#9ab0c8','#dce4ec');pol([[-50,1150],[W+50,1150],[W+50,H+50],[-50,H+50]],'#6a8a5a');
 for(let i=0;i<6;i++){const sai_=seg(t,27.2+i*.35,27.7+i*.35),x=110+(i%3)*330,y=i<3?1150:1500;if(sai_<1){g.save();g.globalAlpha=1-lim(sai_);casa(x,y,.8,i,t);g.restore()}else{ret(x-60,y-10,120,14,4,'#8a7a62')}}
 // caminhão de mudança
 const x=mix(-300,W+300,seg(t,28.4,30.2));g.save();g.translate(x,1820);ret(-200,-170,280,170,10,'#e8e2d8');ret(80,-120,120,120,14,'#e2384a');circ(-130,0,34,'#12101f');circ(120,0,34,'#12101f');g.restore();
 pilula('O GOVERNO PAGOU',700,seg(t,27.22,27.5),'#ffd23e','#12101f',60);pilula('PRA TODO MUNDO SAIR',790,seg(t,28.56,28.8),'#12101f','#fff',52)}
function moradores(t){ceu('#5a6070','#a8a8b0');pol([[-50,1200],[W+50,1200],[W+50,H+50],[-50,H+50]],'#5a6a52');
 const antes=t<33.88;const n=antes?Math.floor(lim(seg(t,30.5,31.8))*60):5;for(let i=0;i<n;i++){const x=antes?60+(i%12)*85:CX-200+i*100,y=antes?1250+Math.floor(i/12)*110:1700;gente(x,y,antes?.7:1.1,i,t)}
 if(antes)numero(t,'MORADORES',1000,'+','',31.22,31.8,33.8,0,1);else numero(t,'NO CENSO DE 2020',5,'','',34.38,34.5,S8,5,1);
 if(!antes)carimbo('SÓ SOBROU ISSO',CX,1000,seg(t,34.5,34.8),'#e2384a',80)}
function carvao(t){ceu('#2a1a1a','#4a2a22');brasas(-50,1100,W+100,900,t,1);for(let i=0;i<8;i++)fumaca(80+i*140,1100,t+i,5,.9,.4);pol([[-50,980],[W+50,980],[W+50,1110],[-50,1110]],'#3a2a22');
 numero(t,'DE CARVÃO PRA QUEIMAR',200,'+',' ANOS',38.5,38.9,S9,0,1)}
function fim(t){const u=t-S9;ceu('#1a1420','#4a2a2a','#a04a2a');rua(t,1250,1);for(let i=0;i<5;i++)fumaca(150+i*200,1500,t+i,6,1,.45);brasas(-50,1650,W+100,400,t,.9);
 const k=mola(seg(u,.05,.45));if(k>0){g.save();g.translate(CX,560);g.scale(k,k);txt('VOCÊ MORARIA',0,0,96,'#fff');txt('AQUI?',0,120,150,'#ffd23e');g.restore()}balao(CX,950,mola(seg(t,TC-.05,TC+.35)))}
function quadro(t,n){limpa();treme(t,[.3,12.86,20.58,34.38],()=>{t<S2?abre(t):t<S3?nome(t):t<S4?corte(t):t<S5?fumacaChao(t):t<S6?buraco(t):t<S7?embora(t):t<S8?moradores(t):t<S9?carvao(t):t<TL?fim(t):marcaFM(t,TL)});CORTES.forEach(c=>flash(t,c));vinheta(.42);tituloDuplo(t,['A CIDADE QUE','QUEIMA POR BAIXO'],TL);legenda(t,LEG);grao(n)}
