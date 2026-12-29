//@imagem LOGO ../marcas/foradomapa_tela.jpg
// A ILHA ONDE ACHARAM UM BOTE VAZIO (Ilha Bouvet). Tempos da narração fm_bouvet.wav (40,2 s).
const S2=5.7, S3=8.16, S4=10.7, S5=16.52, S6=24.12, S7=29.36, S8=31.16, S9=35.76, TC=38.46, TL=40.4, DUR=44.5, CORTES=[S2,S3,S4,S5,S6,S7,S8,S9,TL];
// mar escuro com ondas
function mar(y,t,c1='#2a4a6a',c2='#0a1a2e'){const d=g.createLinearGradient(0,y,0,H);d.addColorStop(0,c1);d.addColorStop(1,c2);g.fillStyle=d;g.fillRect(-50,y,W+100,H-y+50);for(let i=0;i<12;i++){g.globalAlpha=.25;ret(passa(rnd(i)*1300+t*(30+i*4),1300)-150,y+30+i*60,200+rnd(i+2)*160,8,4,'#cfe4f2')}g.globalAlpha=1}
// a ilha: domo de gelo com penhascos escuros
function ilha(x,y,e,t){g.save();g.translate(x,y);g.scale(e,e);pol([[-380,0],[-360,-120],[-300,-150],[300,-150],[360,-110],[380,0]],'#2a2a32');
 g.beginPath();g.moveTo(-330,-140);g.quadraticCurveTo(-200,-420,0,-430);g.quadraticCurveTo(200,-420,330,-140);g.closePath();g.fillStyle='#f2f8ff';g.fill();
 g.beginPath();g.moveTo(-120,-400);g.quadraticCurveTo(0,-440,140,-395);g.lineTo(60,-300);g.lineTo(-40,-330);g.closePath();g.fillStyle='#d4e6f4';g.fill();
 for(let i=0;i<5;i++)pol([[-300+i*140,-150],[-280+i*140,-60],[-250+i*140,-150]],'#1a1a22');g.restore()}
function nevoa(t,a=.5){for(let i=0;i<5;i++)nuvem(passa(rnd(i+9)*1500+t*25,1700)-400,500+i*260,1.4,'#e8eef4',a)}
function abre(t){ceu('#5a6a82','#a8b8cc');mar(1150,t);ilha(CX,1180,.9,t);nevoa(t,.35);
 // círculo de isolamento
 const k=sai(seg(t,2.9,4.6));g.save();g.setLineDash([24,18]);g.strokeStyle='#ffd23e';g.lineWidth=8;g.beginPath();g.arc(CX,1050,mix(200,520,k),0,7);g.stroke();g.restore();
 numero(t,'NENHUMA TERRA NUM RAIO DE',1600,'',' KM',3.88,4.6,S2,0,10)}
function mapa(t){ceu('#1a3a5a','#2a5a82');g.fillStyle='#24507a';g.fillRect(0,0,W,H);for(let i=0;i<9;i++){g.strokeStyle='rgba(255,255,255,.12)';g.lineWidth=3;g.beginPath();g.moveTo(0,300+i*180);g.lineTo(W,300+i*180);g.moveTo(i*140,0);g.lineTo(i*140,H);g.stroke()}
 pol([[-50,300],[260,280],[300,500],[180,700],[-50,720]],'#4a8a5a');txt('AMÉRICA DO SUL',100,500,30,'#fff',{borda:6});pol([[W+50,320],[820,300],[780,520],[880,760],[W+50,780]],'#4a8a5a');txt('ÁFRICA',960,520,30,'#fff',{borda:6});
 pol([[-50,1650],[W+50,1620],[W+50,H+50],[-50,H+50]],'#eef4fa');txt('ANTÁRTIDA',CX,1760,36,'#5a6a82',{borda:0});
 const p=mola(seg(t,6.0,6.4));g.save();g.translate(CX+80,1200);g.scale(p,p);brilho(0,0,160,'#ffd23e',.5);circ(0,0,22,'#ffd23e');g.restore();
 pilula('ILHA BOUVET',1050,seg(t,6.12,6.4),'#ffd23e','#12101f',60);pilula('ATLÂNTICO SUL',1340,seg(t,7.26,7.5),'#12101f','#fff',48)}
function noruega(t){ceu('#7a8aa2','#c8d4e2');mar(1250,t);ilha(CX,1270,.7,t);
 const k=mola(seg(t,8.82,9.2));if(k>0){g.save();g.translate(CX+230,780);g.scale(k,k);ret(-8,0,16,300,4,'#6a6a72');g.translate(8,0);ret(0,0,240,170,6,'#ba0c2f');ret(66,0,40,170,0,'#fff');ret(0,64,240,40,0,'#fff');ret(76,0,20,170,0,'#00205b');ret(0,74,240,20,0,'#00205b');g.restore()}
 carimbo('NINGUÉM MORA LÁ',CX,1580,seg(t,9.8,10.0),'#e2384a',80)}
function gelo(t){ceu('#9ab4cc','#dce8f2');mar(1300,t,'#3a5a7a','#12263e');ilha(CX,1340,1.25,t);neveCai(t,80,.8,.7);
 numero(t,'COBERTA DE GELO',90,'+','%',11.02,11.8,13.4,0,1);
 if(t>13.5){const k=mola(seg(t,13.7,14.0));g.save();g.translate(CX,700);g.scale(k,k);ret(-330,-70,660,140,30,'#12101f');txt('PENHASCOS',0,0,70,'#fff',{borda:0});g.restore()}
 if(t>14.6)carimbo('QUASE IMPOSSÍVEL',CX,900,seg(t,14.68,14.9),'#e2384a',72)}
function heli(t){ceu('#6a7c94','#b8c6d6');mar(1300,t);ilha(CX,1320,1,t);nevoa(t,.3);
 numero(t,'EM','1964','','',16.7,16.71,18.4,1964,1);
 // navio ao longe
 g.save();g.translate(180,1320);pol([[-120,0],[120,0],[90,40],[-90,40]],'#c8302a');ret(-60,-50,90,50,4,'#f2f2f2');g.restore();
 const q=sai(seg(t,19.9,22.4)),x=mix(180,CX+80,q),y=mix(1200,880,Math.sin(q*Math.PI)*.4+q*.6);if(t>18.4){g.save();g.translate(x,y);ret(-90,-40,180,80,40,'#e86a2a');ret(70,-14,140,18,8,'#e86a2a');ret(-30,-30,60,40,16,'#bfe6f7');g.fillStyle='#22203c';const r=Math.sin(t*40)*140;g.fillRect(-r,-62,2*r||2,10);ret(-6,-62,12,24,4,'#22203c');for(const s of[-50,50])ret(s-4,40,8,24,2,'#22203c');ret(-80,62,160,8,4,'#22203c');g.restore()}
 pilula('MARINHA BRITÂNICA',1560,seg(t,19.12,19.4),'#12101f','#fff',54);if(t>22)carimbo('ALGO ESTRANHO',CX,720,seg(t,22.62,22.9),'#ffd23e',84)}
function bote(t){ceu('#5a6a7e','#9aaabc');pol([[-50,1050],[W+50,1050],[W+50,H+50],[-50,H+50]],'#3a3a44');for(let i=0;i<8;i++)circ(rnd(i)*W,1150+rnd(i+4)*600,30+rnd(i+8)*40,'#4a4a56');
 // lagoa
 g.save();g.translate(CX,1250);g.scale(1,.3);circ(0,0,400,'#3a6a8a');g.restore();
 const k=mola(seg(t,24.26,24.7));g.save();g.translate(CX,1230);g.scale(k,k);g.rotate(-.06);g.beginPath();g.moveTo(-230,-40);g.quadraticCurveTo(0,90,230,-40);g.lineTo(200,-80);g.lineTo(-200,-80);g.closePath();g.fillStyle='#e8e0cc';g.fill();ret(-200,-92,400,18,8,'#c86a3a');for(const s of[-90,0,90])ret(s-8,-80,16,60,4,'#b8ae98');g.restore();
 const r=seg(t,26.42,26.7);if(r>0){g.save();g.translate(250,1520);g.rotate(.3);ret(-150,-8,300,16,8,'#8a6a42');ret(120,-24,60,48,10,'#8a6a42');g.restore()}
 const b=mola(seg(t,27.08,27.4));if(b>0){g.save();g.translate(780,1560);g.scale(b,b);ret(-60,-90,120,130,20,'#6a4a2a');for(const s of[-50,10])ret(-62,s,124,12,4,'#3a2a1a');g.restore()}
 const c=mola(seg(t,27.88,28.2));if(c>0){g.save();g.translate(520,1640);g.scale(c,c*.6);circ(0,0,70,'#c87a3a');circ(-10,-10,40,'#e09a5a');g.restore()}
 pilula('BOTE SALVA-VIDAS',800,seg(t,24.62,24.9),'#ffd23e','#12101f',60)}
function vazio(t){ceu('#2a2f3e','#4a5266');pol([[-50,1050],[W+50,1050],[W+50,H+50],[-50,H+50]],'#2a2a32');nevoa(t,.25);
 g.save();g.translate(CX,1230);g.rotate(-.06);g.beginPath();g.moveTo(-230,-40);g.quadraticCurveTo(0,90,230,-40);g.lineTo(200,-80);g.lineTo(-200,-80);g.closePath();g.fillStyle='#b8b0a0';g.fill();g.restore();
 carimbo('NINGUÉM',CX,800,seg(t,29.72,30.0),'#e2384a',120)}
function misterio(t){ceu('#141826','#2a3046');mar(1250,t,'#1a2a3e','#060c16');ilha(CX,1270,.8,t);nevoa(t,.2);
 const k=mola(seg(t,31.88,32.3));if(k>0){g.save();g.translate(CX,720);g.scale(k*(1+.04*Math.sin(t*6)),k);circ(0,0,130,'#ffd23e');txt('?',0,14,200,'#12101f',{borda:0});g.restore()}
 pilula('DE ONDE VEIO?',1600,seg(t,32.58,32.8),'#12101f','#fff',54);pilula('CADÊ QUEM ESTAVA NELE?',1700,seg(t,34.48,34.7),'#e2384a','#fff',50)}
function fim(t){const u=t-S9;ceu('#0a0e1c','#1a2440','#3a4a6a');for(let i=0;i<50;i++){g.globalAlpha=.3+.6*Math.abs(Math.sin(t*2+i));circ(rnd(i)*W,rnd(i+40)*800,1.5+rnd(i+80)*2.2,'#fff')}g.globalAlpha=1;mar(1250,t,'#1a2a3e','#060c16');ilha(CX,1270,.8,t);
 const k=mola(seg(u,.05,.45));if(k>0){g.save();g.translate(CX,560);g.scale(k,k);txt('UMA NOITE',0,0,100,'#fff');txt('NESSA ILHA?',0,120,120,'#ffd23e');g.restore()}balao(CX,1600,mola(seg(t,TC-.05,TC+.35)))}
function quadro(t,n){limpa();treme(t,[.3,9.8,22.62,29.72],()=>{t<S2?abre(t):t<S3?mapa(t):t<S4?noruega(t):t<S5?gelo(t):t<S6?heli(t):t<S7?bote(t):t<S8?vazio(t):t<S9?misterio(t):t<TL?fim(t):marcaFM(t,TL)});CORTES.forEach(c=>flash(t,c));vinheta(.42);tituloDuplo(t,['A ILHA ONDE ACHARAM','UM BOTE VAZIO'],TL);legenda(t,LEG);grao(n)}
