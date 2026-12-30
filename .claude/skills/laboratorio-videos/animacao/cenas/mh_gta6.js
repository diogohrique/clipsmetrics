// O JOGO QUE FOI HACKEADO DE UM QUARTO DE HOTEL (vazamento do GTA 6). Tempos por âncora (roteiro mh_gta6.txt).
// Direitos: estética própria (praia neon, palmeiras, carros genéricos); sem logo oficial e sem personagens do jogo. Hacker só em silhueta de capuz, sem rosto.
const [S2,S3,S4,S5,S6,S7,S8,LB,S9,TC,TL]=ancoras(['Foi','Um','>Guinness','Quando','foram','>Rockstar','<Justiça','mas','Você','Comenta','segue']);
// marcas internas (números via palavra anterior, nunca âncora em número)
const [D17,QUARTO,FIRE,TV,A2022,VIDEOS,CAIRAM,EXTREM,TRAILER,VAZOU2,N90,VIEWS,H24,RECORDE,A2025,ATRASOU,DUAS,D19,NOV,A2026,N38,DOLARES,PRIMEIRO,PRE,SEGUNDO,HACKER,TRES,CONFESSOU,JUSTICA,N7,MESMO,LIBERDADE,DETIDO,INTERNADO,CONTOU]=ancoras(['>de','quarto','fire','TV','>em','vídeos','caíram','extremamente','trailer','vazou','>de','views','>em','recorde','>em','atrasou','duas','>em','novembro','>de','>de','dólares','primeiro','pré-venda','segundo','hacker','três','confessou','Justiça','>pegou','mesmo','liberdade','detido','internado','contou']);
const DUR=Math.max(NAR+.6,TL+4.1), CORTES=[S2,S3,S4,S5,S6,S7,S8,LB,S9,TL];
const fade=(t,a,b,c,d)=>seg(t,a,b)*(1-seg(t,c,d));

// ===== peças desta cena =====
// pôr do sol neon de praia: sol listrado, mar e palmeiras nos cantos
function praia(t,hz=1050,pal=1){ceu('#1a0a3a','#6a1a6a','#ff4d7a','#ffa04a');const d=g.createLinearGradient(0,hz-340,0,hz);d.addColorStop(0,'#ffe066');d.addColorStop(1,'#ff4d7a');g.save();g.beginPath();g.arc(CX,hz-20,300,Math.PI,0);g.fillStyle=d;g.fill();g.restore();
 for(let i=0;i<6;i++)ret(CX-320,hz-150+i*24,640,6+i*2.5,0,'#ff6a7a');
 const m=g.createLinearGradient(0,hz,0,H);m.addColorStop(0,'#5a1a6a');m.addColorStop(1,'#12082a');g.fillStyle=m;g.fillRect(-50,hz,W+100,H-hz+50);
 g.strokeStyle='rgba(255,180,120,.45)';g.lineWidth=5;for(let i=0;i<10;i++){const y=hz+14+i*i*7,w=300-i*18+Math.sin(t*2+i)*20;g.beginPath();g.moveTo(CX-w,y);g.lineTo(CX+w,y);g.stroke()}
 if(pal){palmeira(90,hz+120,1.5,1,t);palmeira(1000,hz+160,1.25,2,t,-1);palmeira(220,hz+200,.9,3,t)}}
function palmeira(x,y,e,s,t,dir=1,c='#12082a'){g.save();g.translate(x,y);g.scale(e*dir,e);g.rotate(Math.sin(t*1.2+s)*.02);g.strokeStyle=c;g.lineCap='round';g.lineWidth=24;g.beginPath();g.moveTo(0,0);g.quadraticCurveTo(60,-220,30,-430);g.stroke();
 g.translate(30,-430);for(let i=0;i<7;i++){g.save();g.rotate(-2.9+i*.62+Math.sin(t*2+i+s)*.05);g.beginPath();g.moveTo(0,0);g.quadraticCurveTo(110,-60,220,30);g.quadraticCurveTo(110,-10,0,0);g.fillStyle=c;g.fill();g.restore()}circ(0,0,22,c);g.restore()}
function carro(x,y,e,c='#ff4d7a',dir=1){g.save();g.translate(x,y);g.scale(e*dir,e);ret(-210,-70,420,72,30,c);pol([[-120,-66],[-60,-126],[70,-126],[140,-66]],cor(c,'#12101f',.25));pol([[-96,-70],[-52,-114],[0,-114],[0,-70]],'#59c8ff');pol([[14,-70],[14,-114],[64,-114],[112,-70]],'#59c8ff');
 circ(-120,4,42,'#12101f');circ(130,4,42,'#12101f');circ(-120,4,18,'#8a8fa8');circ(130,4,18,'#8a8fa8');ret(180,-56,30,16,6,'#ffe066');ret(-212,-56,22,16,6,'#ff2a2a');brilho(220,-48,90,'#ffe066',.5);g.restore()}
// silhueta de capuz sem rosto (de costas ou de frente com o rosto em sombra)
function capuz(x,y,e,c='#07060f',frente=0,borda='#7c4dff'){g.save();g.translate(x,y);g.scale(e,e);g.beginPath();g.moveTo(-170,0);g.quadraticCurveTo(-170,-220,-90,-250);g.lineTo(90,-250);g.quadraticCurveTo(170,-220,170,0);g.closePath();g.fillStyle=c;g.fill();g.strokeStyle=borda;g.lineWidth=5;g.stroke();
 g.beginPath();g.moveTo(-100,-240);g.quadraticCurveTo(-120,-400,0,-420);g.quadraticCurveTo(120,-400,100,-240);g.closePath();g.fillStyle=c;g.fill();g.stroke();if(frente){g.beginPath();g.ellipse(0,-310,62,78,0,0,7);g.fillStyle='#000';g.fill()}g.restore()}
// monitor com código rolando
function codigo(x,y,w,h,t,c=['#3fe0a0','#7c4dff','#ff4d7a','#59c8ff'],cx=1){ret(x-10,y-10,w+20,h+20,14,'#12101f');ret(x,y,w,h,8,'#0a0f1a');g.save();g.beginPath();g.rect(x,y,w,h);g.clip();const n=Math.ceil(h/30)+2,o=passa(t*90,30);
 for(let i=0;i<n;i++){const j=i+Math.floor(t*3),yy=y+i*30-o;ret(x+16+rnd(j+5)*40,yy+8,mix(60,w*.7,rnd(j)),12,4,c[j%c.length]);if(cx&&rnd(j+9)>.6)ret(x+w*.75,yy+8,mix(20,w*.18,rnd(j+2)),12,4,c[(j+1)%c.length])}g.restore();brilho(x+w/2,y+h/2,Math.max(w,h)*.7,c[0],.18)}
function bolhaFala(x,y,k,quem,l1,l2){if(k<=0)return;g.save();g.translate(x,y);g.scale(k,k);ret(-400,-130,800,260,50,'#fff');pol([[-180,120],[-240,200],[-90,126]],'#fff');txt(quem,0,-80,40,'#7c4dff',{borda:0});txt(l1,0,-8,72,'#12101f',{borda:0});txt(l2,0,72,72,'#e2384a',{borda:0});g.restore()}
function folha(x,y,w,h,k,cab,big,small,rot=0,cc='#e2384a'){if(k<=0)return;g.save();g.translate(x,y);g.rotate(rot);g.scale(k,k);ret(-w/2+8,-h/2+10,w,h,24,'rgba(0,0,0,.35)');ret(-w/2,-h/2,w,h,24,'#f6f1ea');ret(-w/2,-h/2,w,h*.24,24,cc);ret(-w/2,-h/2+h*.12,w,h*.12,0,cc);
 for(const a of[-.3,.3]){ret(a*w-10,-h/2-30,20,60,10,'#8a8fa8')}txt(cab,0,-h/2+h*.12,h*.1,'#fff',{borda:0});txt(big,0,h*.08,h*.32,'#12101f',{borda:0});if(small)txt(small,0,h*.36,h*.1,'#5a5f72',{borda:0});g.restore()}
function risca(x,y,s,k){if(k<=0)return;g.save();g.translate(x,y);g.strokeStyle='#e2384a';g.lineWidth=26;g.lineCap='round';const a=lim(k*2),b=lim(k*2-1);g.beginPath();g.moveTo(-s,-s);g.lineTo(mix(-s,s,a),mix(-s,s,a));g.stroke();if(b>0){g.beginPath();g.moveTo(s,-s);g.lineTo(mix(s,-s,b),mix(-s,s,b));g.stroke()}g.restore()}
function notaD(x,y,e,rot){g.save();g.translate(x,y);g.rotate(rot);g.scale(e,e);ret(-90,-44,180,88,8,'#4f9a5a');ret(-78,-34,156,68,6,'#7ac47f');circ(0,0,26,'#4f9a5a');txt('$',0,2,36,'#e8ffe8',{borda:0});g.restore()}
function martelo(x,y,e,ang){g.save();g.translate(x,y);g.scale(e,e);g.rotate(ang);ret(-12,-10,24,220,10,'#8a5a36');g.translate(0,-10);ret(-90,-50,180,70,16,'#6b3f22');ret(-100,-46,24,62,8,'#c8a94a');ret(76,-46,24,62,8,'#c8a94a');g.restore()}
function moldura(t){ceu('#0a0718','#1c1036');g.save();g.globalAlpha=.08;for(let i=0;i<9;i++)ret(i*130-20,0,60,H,0,'#7c4dff');g.restore()}

// ===== trechos =====
function abre(t){ceu('#05040c','#140c26');// quarto de hotel escuro
 ret(0,1180,W,800,0,'#0c0818');ret(60,1040,560,160,30,'#2a1f44');ret(60,980,560,90,30,'#3a2d5c');ret(80,990,180,60,24,'#d8d2e8');// cama
 ret(760,420,250,420,8,'#0b1530');for(let i=0;i<14;i++)ret(780+rnd(i)*200,440+rnd(i+3)*380,10,14,2,rnd(i+7)>.5?'#ffcf5c':'#59c8ff');ret(752,412,266,436,8,'rgba(0,0,0,0)');g.strokeStyle='#2a1f44';g.lineWidth=14;g.strokeRect(760,420,250,420);// janela com a cidade
 const tv=seg(t,.1,.8);ret(150,600,560,340,14,'#12101f');if(tv>0){g.globalAlpha=tv;codigo(170,620,520,300,t);g.globalAlpha=1}ret(400,940,60,40,4,'#12101f');// TV
 const f=mola(seg(t,FIRE,FIRE+.35));if(f>0){g.save();g.translate(640,965);g.scale(f,f);ret(-14,-30,28,60,8,'#2a2a38');circ(0,22,6,'#59c8ff');g.restore();brilho(640,985,90,'#59c8ff',.6*f)}
 capuz(470,1460,1.15,'#07060f',0);// de costas, vendo a TV
 const c=seg(t,1.2,1.6);if(c>0){ret(650,1060,70,120,12,'#12101f');ret(656,1068,58,100,8,'#3fe0a0');brilho(685,1110,160,'#3fe0a0',.5*c)}// celular aceso
 pilula('17 ANOS',1130,fade(t,D17,D17+.3,FIRE-.3,FIRE),'#7c4dff','#fff',60,330);
 pilula('QUARTO DE HOTEL',470,fade(t,QUARTO,QUARTO+.3,S2,S2+1),'#12101f','#fff',56);
 pilula('FIRE STICK NA TV',1150,seg(t,FIRE+.1,FIRE+.4),'#59c8ff','#12101f',52)}
function vaza(t){moldura(t);brilho(CX,950,600,'#ff4d7a',.25);
 // 90 vídeos caindo na internet
 const k=seg(t,VIDEOS-.44,CAIRAM+.6);for(let i=0;i<90;i++){const q=lim(k*1.6-i/90*.9);if(q<=0)continue;const cx=i%10,ry=Math.floor(i/10),x=90+cx*92,yf=700+ry*58,y=mix(yf-260,yf,sai(q));g.globalAlpha=lim(q*3);ret(x,y,82,50,8,['#2a1f44','#3a2d5c','#4a1f4a'][i%3]);pol([[x+33,y+15],[x+33,y+35],[x+51,y+25]],'#fff');g.globalAlpha=1}
 numero(t,'VAZOU EM','2022','','',A2022,A2022+.01,VIDEOS-.5);
 numero(t,'VÍDEOS',90,'','',VIDEOS-.44,VIDEOS+.4,EXTREM-.1,0,1);
 carimbo('VAZOU',CX,960,seg(t,CAIRAM,CAIRAM+.3)*(1-seg(t,EXTREM-.2,EXTREM)),'#ff4d7a',120);
 bolhaFala(CX,1000,mola(seg(t,EXTREM,EXTREM+.4)),'ROCKSTAR:','EXTREMAMENTE','DECEPCIONADA')}
function trailer(t){ceu('#07060f','#1a0f30');for(let i=0;i<3;i++)for(let j=0;j<7;j++)circ(110+j*145,1270+i*80+(j%2)*10,40,'#12101f');// plateia
 const X=90,Y=700,w=900,h=500;ret(X-14,Y-14,w+28,h+28,16,'#2a1f44');g.save();g.beginPath();g.rect(X,Y,w,h);g.clip();g.translate(X,Y);g.scale(w/W,h/H*1.75);g.translate(0,-300);praia(t,1050);carro(passa(t*260,W+600)-300,1500,1.6,'#ff4d7a');g.restore();
 brilho(CX,Y+h/2,700,'#ff4d7a',.2); pilula('PRIMEIRO TRAILER',1250,fade(t,TRAILER,TRAILER+.3,H24-.2,H24),'#12101f','#fff',46);
 pilula('VAZOU ANTES DA HORA',960,fade(t,VAZOU2,VAZOU2+.3,N90-.2,N90),'#e2384a','#fff',60);
 numero(t,'VIEWS',90,'+',' MILHÕES',N90,N90+.5,1e9,0,1);
 pilula('EM 24 HORAS',1250,seg(t,H24,H24+.3),'#ffd23e','#12101f',50);
 carimbo('RECORDE',CX,950,seg(t,RECORDE,RECORDE+.3),'#3fe0a0',120,-.1)}
function calendario(t){ceu('#2a1030','#5a2050');brilho(CX,900,700,'#ffa04a',.2);
 txt('ERA PRA SAIR EM',CX,488,42,'#fff',{borda:12,a:seg(t,S4,S4+.3)});
 folha(290,930,400,460,mola(seg(t,A2025,A2025+.4)),'PREVISTO','2025','',-.05);
 risca(290,930,140,seg(t,ATRASOU,ATRASOU+.35));
 folha(790,930,400,460,mola(seg(t,ATRASOU+.15,ATRASOU+.5)),'NOVA DATA','2026','MAIO',.05,'#7c4dff');
 risca(790,930,140,seg(t,DUAS,DUAS+.35));
 pilula('ATRASOU 2 VEZES',600,seg(t,ATRASOU,ATRASOU+.3),'#e2384a','#fff',58)}
function lanca(t){praia(t,1120);carro(mix(-300,700,sai(seg(t,S5,S5+2.5))),1290,1.1,'#59c8ff');
 pilula('FINALMENTE SAIU',560,seg(t,S5+.3,S5+.6),'#ffd23e','#12101f',56);
 const k=mola(seg(t,D19-.15,D19+.3));if(k>0){g.save();g.translate(CX,900);g.scale(k,k);ret(-262,-232,540,500,30,'rgba(0,0,0,.35)');ret(-270,-240,540,500,30,'#f6f1ea');ret(-270,-240,540,120,30,'#ff4d7a');ret(-270,-180,540,60,0,'#ff4d7a');
  txt('NOV',0,-180,72,'#fff',{borda:0,a:seg(t,NOV,NOV+.2)});txt('19',0,30,220,'#12101f',{borda:0});txt('2026',0,190,72,'#5a5f72',{borda:0,a:seg(t,A2026,A2026+.2)});g.restore()}
 if(t>D19)for(let i=0;i<40;i++){const q=(t-D19)*(.5+rnd(i)*.5);g.globalAlpha=lim(2-q);ret(rnd(i+3)*W,-40+q*q*500+rnd(i)*200,18,30,3,['#ffd23e','#ff4d7a','#3fe0a0','#59c8ff'][i%4]);g.globalAlpha=1}}
function vendas(t){ceu('#08130f','#123a2a');for(let i=0;i<24;i++){const y=passa(rnd(i)*H+t*(160+rnd(i+2)*120),H+200)-100;notaD(rnd(i+5)*W,y,.7,Math.sin(t*2+i)*.5)}
 const B=[.22,.35,.5,.68,1];B.forEach((v,i)=>{const k=sai(seg(t,N38+i*.15,N38+.6+i*.15)),hh=380*v*k;ret(170+i*160,1180-hh,110,hh,10,i==4?'#ffd23e':'#3fe0a0')});ret(130,1180,820,10,4,'#f6f1ea');
 numero(t,'CERCA DE','3,8','US$ ',' BILHÕES',N38,N38+.01);
 pilula('EM VENDAS ATÉ O 1º DIA',720,seg(t,DOLARES,DOLARES+.3),'#12101f','#fff',44);
 pilula('COM PRÉ-VENDA',1235,seg(t,PRE,PRE+.3),'#ffd23e','#12101f',38,300);
 pilula('SEGUNDO A ROCKSTAR',1235,seg(t,SEGUNDO,SEGUNDO+.3),'#12101f','#fff',36,790)}
function tribunal(t){ceu('#1a0f0a','#3a2214');for(let i=0;i<8;i++)ret(i*140,300,120,900,0,'rgba(90,50,25,.35)');
 ret(120,700,840,260,14,'#5a3418');ret(100,680,880,40,10,'#7a4a24');ret(420,760,240,80,10,'#c8a94a');txt('JUSTIÇA',540,800,36,'#5a3418',{borda:0});// bancada
 const s=seg(t,JUSTICA-.25,JUSTICA),b=seg(t,JUSTICA,JUSTICA+.3);martelo(800,660,1,mix(-1.2,-.15,suave(s))-.25*Math.sin(Math.PI*b));
 if(t>=JUSTICA&&t<JUSTICA+.4)brilho(760,680,260,'#ffd23e',1-(t-JUSTICA)/.4);
 ret(0,1180,W,800,0,'#24150c');capuz(CX,1460,1.4,'#07060f',0,'#c8a94a');
 pilula('3 DIAS ANTES DO LANÇAMENTO',560,seg(t,TRES,TRES+.3),'#12101f','#fff',44);
 carimbo('CONFESSOU',CX,1050,seg(t,CONFESSOU,CONFESSOU+.3),'#ffd23e',110)}
function pena(t){ceu('#0a0a14','#20203a');capuz(CX,1250,1.1,'#07060f',1,'#59c8ff');for(let i=0;i<9;i++){ret(40+i*125,660,26,600,12,'#8a8fa8');ret(46+i*125,660,8,600,4,'#c8cfdd')}ret(0,640,W,34,8,'#6d7690');ret(0,1250,W,34,8,'#6d7690');
 numero(t,'PEGOU','7','',' ANOS',N7,N7+.01,1e9,7,1)}
function porta(t){ceu('#0a0718','#1c1036');const ab=sai(seg(t,LB+.2,LIBERDADE+.3));ret(270,620,540,640,10,'#2a1f44');// batente
 const d=g.createLinearGradient(0,620,0,1250);d.addColorStop(0,'#fff6d0');d.addColorStop(1,'#ffd23e');g.fillStyle=d;g.fillRect(290,640,500,600);brilho(540,940,700*ab+100,'#fff2b0',.7*ab);
 g.save();g.translate(290,640);g.scale(mix(1,.12,ab),1);ret(0,0,500,600,6,'#4a3a6a');ret(40,40,420,240,6,'#3a2d5c');ret(40,320,420,240,6,'#3a2d5c');circ(440,320,18,'#c8a94a');g.restore();
 const w=sai(seg(t,LIBERDADE,DETIDO));capuz(mix(540,560,w),1240,mix(.95,.6,w),'#07060f',0,'#ffd23e');
 pilula('SAIU NO MESMO DIA',450,seg(t,MESMO,MESMO+.3),'#12101f','#fff',50);
 pilula('LIBERDADE CONDICIONAL',575,seg(t,LIBERDADE,LIBERDADE+.3),'#ffd23e','#12101f',50);
 // tempo que já tinha passado detido e internado contou
 const r=mola(seg(t,DETIDO,DETIDO+.35));if(r>0){g.save();g.translate(915,800);g.scale(r*.8,r*.8);circ(0,0,110,'#f6f1ea');circ(0,0,92,'#12101f');g.strokeStyle='#f6f1ea';g.lineWidth=12;g.lineCap='round';g.beginPath();g.moveTo(0,0);g.lineTo(0,-60);g.moveTo(0,0);g.lineTo(Math.cos(t*3)*46,Math.sin(t*3)*46);g.stroke();g.restore()}
 const ck=mola(seg(t,CONTOU,CONTOU+.3));if(ck>0){g.save();g.translate(990,880);g.scale(ck,ck);circ(0,0,46,'#3fe0a0');txt('✓',0,4,56,'#12101f',{borda:0});g.restore()}
 pilula('TEMPO DETIDO CONTOU',1170,seg(t,INTERNADO,INTERNADO+.3),'#3fe0a0','#12101f',44)}
function fim(t){praia(t,1150);carro(mix(1400,560,sai(seg(t,S9,S9+1.2))),1300,1,'#ffd23e',-1);
 const k=mola(seg(t,S9+.05,S9+.45));if(k>0){g.save();g.translate(CX,540);g.scale(k,k);txt('VOCÊ ESPEROU',0,0,100,'#fff');txt('OU JÁ TÁ JOGANDO?',0,125,86,'#ff4d7a');g.restore()}
 balao(CX,860,mola(seg(t,TC-.05,TC+.35)))}
function quadro(t,n){limpa();treme(t,[.3,A2022,CAIRAM,RECORDE,D19,N38,JUSTICA,N7],()=>{t<S2?abre(t):t<S3?vaza(t):t<S4?trailer(t):t<S5?calendario(t):t<S6?lanca(t):t<S7?vendas(t):t<S8?tribunal(t):t<LB?pena(t):t<S9?porta(t):t<TL?fim(t):marcaCanal(t,TL,'MODO HYPE','#7c4dff','#140a2a',icMH)});CORTES.forEach(c=>flash(t,c));vinheta(.5);tituloDuplo(t,['O JOGO QUE FOI HACKEADO','DE UM QUARTO DE HOTEL'],TL);legenda(t,LEG);grao(n)}
