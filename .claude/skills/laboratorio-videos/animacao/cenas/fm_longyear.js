//@imagem LOGO ../marcas/foradomapa_tela.jpg
// A CIDADE ONDE NINGUÉM PODE SER ENTERRADO (Longyearbyen). Tempos automáticos por âncora (roteiro fm_longyear.txt).
const [PRO,S2,S3,S4,S5,GRI,PRE,S6,AVI,MOR,S7,BEM,LEI,S8,TC,TL]=ancoras(['proibido','>enterrado','chão','volta','medo','gripe','preservado','Hoje','avião','morre','Dizem','bem','lei','moraria','Comenta','segue']);
const DUR=Math.max(NAR+.6,TL+4.1), CORTES=[S2,S3,S4,S5,S6,S7,S8,TL];
function aurora(t,a=1){for(let b=0;b<3;b++){g.save();g.globalAlpha=.28*a;g.globalCompositeOperation='lighter';g.beginPath();for(let x=-50;x<=W+50;x+=30){const y=360+b*110+Math.sin(x/160+t*.8+b)*60;x<0?g.moveTo(x,y):g.lineTo(x,y)}for(let x=W+50;x>=-50;x-=30)g.lineTo(x,360+b*110+Math.sin(x/160+t*.8+b)*60+220);g.closePath();const d=g.createLinearGradient(0,300,0,800);d.addColorStop(0,b%2?'#7affc8':'#59ffa0');d.addColorStop(1,'rgba(80,0,160,0)');g.fillStyle=d;g.fill();g.restore()}}
function casaCor(x,y,e,s,t){const c=['#e2384a','#f2b134','#3fa7a0','#5b7bd5','#2fae60'][s%5];g.save();g.translate(x,y);g.scale(e,e);ret(-60,-110,120,110,4,c);pol([[-72,-108],[0,-160],[72,-108]],'#f4f8ff');for(const q of[-30,10])ret(q,-80,26,30,3,rnd(s+q)>.3?'#ffd36a':'#2b2f4d');g.restore()}
function cruz(x,y,e,c='#f6f1ea'){g.save();g.translate(x,y);g.scale(e,e);ret(-10,-110,20,110,4,c);ret(-42,-82,84,18,4,c);g.restore()}
function virus(x,y,r,t,c='#ff5b7a'){g.save();g.translate(x,y);g.rotate(t*.6);for(let i=0;i<12;i++){const a=i/12*6.28;g.strokeStyle=c;g.lineWidth=r*.12;g.beginPath();g.moveTo(Math.cos(a)*r,Math.sin(a)*r);g.lineTo(Math.cos(a)*r*1.35,Math.sin(a)*r*1.35);g.stroke();circ(Math.cos(a)*r*1.4,Math.sin(a)*r*1.4,r*.13,c)}circ(0,0,r,c);circ(-r*.3,-r*.3,r*.25,'rgba(255,255,255,.35)');g.restore()}
// 1. a cidade na noite polar
function abre(t){ceu('#060a24','#14215a','#2d3f86');aurora(t);for(let i=0;i<60;i++){g.globalAlpha=.3+.6*Math.abs(Math.sin(t*2+i));circ(rnd(i)*W,rnd(i+40)*800,1.5+rnd(i+80)*2.2,'#fff')}g.globalAlpha=1;serra(1250,480,7,'#2a3570',120,'#dfe6f8');pol([[-50,1280],[1130,1280],[1130,1950],[-50,1950]],'#dfe6f8');
 for(let i=0;i<8;i++)casaCor(80+i*135,1300+(i%2)*14,.95,i,t);carimbo('PROIBIDO',540,780,seg(t,PRO,PRO+.25),'#ff4a5a',120)}
// 2. no mapa, perto do Polo Norte
const NOR=[[560,1500],[600,1380],[660,1250],[720,1120],[790,1000],[860,900],[930,840],[980,880],[920,980],[850,1100],[790,1230],[720,1380],[660,1500]];
function mapa(t){const u=t-S2;ceu('#1d5fa8','#0b2f63');contorno(NOR,'#4c9a5a');txt('NORUEGA',800,1260,40,'#fff',{borda:9,rot:-.5});pol([[380,700],[470,640],[540,690],[500,760],[420,770]],'#e8eefc','#12101f',8);
 g.save();g.translate(540,470);g.rotate(t*.5);for(let i=0;i<4;i++){g.rotate(Math.PI/2);pol([[0,0],[18,-18],[0,-70],[-18,-18]],'#ffd23e')}g.restore();txt('POLO NORTE',540,560,38,'#ffd23e',{borda:9,a:seg(u,.6,1)});
 const k=seg(t,S2+.2,S2+.5);if(k>0){const y=700-mix(400,0,sai(k));g.save();g.translate(460,y);g.beginPath();g.arc(0,-60,34,Math.PI*.82,Math.PI*.18);g.lineTo(0,0);g.closePath();g.fillStyle='#e2384a';g.fill();g.strokeStyle='#12101f';g.lineWidth=6;g.stroke();circ(0,-60,13,'#fff');g.restore()}
 pilula('LONGYEARBYEN, NORUEGA',900,seg(t,S2+.3,S2+.6),'#ffd23e','#12101f',52)}
// 3. o chão fica congelado: o corpo não se decompõe
function chao(t){const u=t-S3;ceu('#14215a','#2d3f86');aurora(t,.5);pol([[-50,820],[1130,820],[1130,1950],[-50,1950]],'#6a5a4a');const k=sai(seg(u,.2,1.6));g.fillStyle='#a9d8ff';g.fillRect(0,880,W,mix(0,1100,k));for(let i=0;i<30;i++){const x=rnd(i)*W,y=900+rnd(i+5)*mix(0,1000,k);pol([[x,y],[x+46,y+22],[x+12,y+56]],'rgba(255,255,255,.55)')}
 pol([[-50,800],[1130,800],[1130,840],[-50,840]],'#f4f8ff');for(let i=0;i<4;i++)cruz(200+i*230,820,1);
 pilula('CONGELADO O ANO TODO',640,seg(t,S3+.3,S3+.6),'#12101f','#fff',52)}
// 4. o cemitério parou de receber enterros
function cemit(t){const u=t-S4;ceu('#3a4a7a','#9aa8cc');neveCai(t,80,.6,.8);pol([[-50,1250],[1130,1250],[1130,1950],[-50,1950]],'#eef3fb');for(let i=0;i<10;i++)cruz(100+i*96,1250-(i%3)*30,.9+rnd(i)*.3);
 g.strokeStyle='#3a2f22';g.lineWidth=10;for(let i=0;i<14;i++){g.beginPath();g.moveTo(i*80,1330);g.lineTo(i*80,1180);g.stroke()}ret(0,1200,W,14,0,'#3a2f22');ret(0,1280,W,14,0,'#3a2f22');
 const p=suave(seg(u,.6,1.3));g.save();g.translate(540,1250);ret(-200*(1-p)-20,-200,20,200,4,'#3a2f22');g.restore();
 {const q=seg(t,S4+.3,S4+.6);if(q>0){txt('POR VOLTA DE',540,488,42,'#fff',{borda:12,a:q});txt(String(Math.round(mix(1900,1950,sai(seg(t,S4+.3,S4+1.2))))),540,592,150,seg(t,S4+1.2,S4+1.5)>0?'#ffd23e':'#fff',{a:q})}}carimbo('FECHADO',540,900,seg(t,S4+1.0,S4+1.25),'#ff4a5a',110)}
// 5. 1998: o vírus da gripe preservado no gelo
function lab(t){const u=t-S5;ceu('#0e2a3a','#1d5a6a');ret(140,760,800,520,40,'#bfe6ff');ret(160,780,760,480,30,'#d9f2ff');g.save();g.globalAlpha=.4;for(let i=0;i<12;i++)pol([[200+rnd(i)*660,800+rnd(i+4)*420],[250+rnd(i)*660,830+rnd(i+4)*420],[210+rnd(i)*660,860+rnd(i+4)*420]],'#fff');g.restore();
 const v=seg(t,GRI-.2,GRI+.4);if(v>0){brilho(540,1020,360,'#ff5b7a',.6*v);virus(540,1020,mix(10,90,sai(v)),t)}
 gente(880,1450,1.3,6,t);ret(905,1290,50,70,6,'#f6f1ea');
 pilula('1998',640,seg(t,S5+.6,S5+.9),'#12101f','#fff',58);pilula('GRIPE ESPANHOLA DE 1918',640,seg(t,GRI,GRI+.3),'#e2384a','#fff',46);
 carimbo('PRESERVADO NO GELO',540,1180,seg(t,PRE,PRE+.25),'#1f6fd0',58,-.06)}
// 6. quem fica doente vai de avião; quem morre é enterrado em outra cidade
function aviao(t){const u=t-S6;ceu('#5aa8e0','#cfe8f6');serra(1250,420,7,'#6d7fb5',110,'#f4f8ff');pol([[-50,1260],[1130,1260],[1130,1950],[-50,1950]],'#eef3fb');for(let i=0;i<6;i++)casaCor(60+i*110,1270,.6,i+3,t);
 const k=suave(seg(t,AVI-.3,AVI+2.4)),x=mix(120,1250,k),y=mix(1200,500,k*k);g.save();g.translate(x,y);g.rotate(-.35*Math.min(1,k*3));g.scale(1.3,1.3);pol([[-110,10],[90,-20],[120,0],[90,20],[-110,10]],'#f6f1ea','#12101f',4);pol([[-10,-10],[-60,-90],[-30,-90],[40,-12]],'#5b7bd5');pol([[-10,10],[-60,90],[-30,90],[40,12]],'#5b7bd5');pol([[-100,0],[-130,-50],[-110,-50],[-80,0]],'#e2384a');g.restore();
 pilula('PRO CONTINENTE',640,seg(t,AVI,AVI+.3)*(1-seg(t,MOR-.3,MOR-.1)),'#ffd23e','#12101f',56);pilula('ENTERRADO EM OUTRA CIDADE',640,seg(t,MOR,MOR+.3),'#12101f','#fff',46)}
// 7. "ilegal morrer?" é mito
function mito(t){const u=t-S7;g.fillStyle='#2a2238';g.fillRect(0,0,W,H);const k=mola(seg(u,.05,.45));if(k>0){g.save();g.translate(540,700);g.scale(k,k);txt('É ILEGAL',0,0,110,'#fff');txt('MORRER?',0,130,130,'#ffd23e');g.restore()}
 carimbo('MITO',540,770,seg(t,BEM,BEM+.25),'#ff4a5a',200,-.15);
 const l=seg(t,LEI,LEI+.3);if(l>0){g.save();g.globalAlpha=lim(l*2);g.translate(540,1130);ret(-400,-90,800,180,24,'#f6e7cf');txt('SÓ É PROIBIDO',0,-28,50,'#12101f',{borda:0});txt('SER ENTERRADO',0,36,56,'#e2384a',{borda:0});g.restore()}}
// 8. pergunta final
function fim(t){const u=t-S8;ceu('#060a24','#14215a','#2d3f86');aurora(t);serra(1300,420,7,'#2a3570',110,'#dfe6f8');pol([[-50,1300],[1130,1300],[1130,1950],[-50,1950]],'#3a4166');for(let i=0;i<7;i++)casaCor(80+i*150,1320,.8,i+1,t);
 const k=mola(seg(u,.05,.45));if(k>0){g.save();g.translate(540,560);g.scale(k,k);txt('VOCÊ MORARIA',0,0,96,'#fff');txt('LÁ?',0,120,150,'#7affc8');g.restore()}balao(540,1170,mola(seg(t,TC-.05,TC+.35)))}
function quadro(t,n){limpa();treme(t,[.3,PRO,S4+1.0,BEM],()=>{t<S2?abre(t):t<S3?mapa(t):t<S4?chao(t):t<S5?cemit(t):t<S6?lab(t):t<S7?aviao(t):t<S8?mito(t):t<TL?fim(t):marcaFM(t,TL)});CORTES.forEach(c=>flash(t,c));vinheta(.42);tituloDuplo(t,['A CIDADE ONDE NINGUÉM','PODE SER ENTERRADO'],TL);legenda(t,LEG);grao(n)}
