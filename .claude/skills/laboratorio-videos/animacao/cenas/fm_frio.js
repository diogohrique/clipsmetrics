//@imagem LOGO ../marcas/foradomapa_tela.jpg
// O LUGAR MAIS FRIO ONDE TEM GENTE MORANDO (Oymyakon). Tempos automáticos por âncora (funciona com qualquer narração do roteiro fm_frio.txt).
const [S2,MOR,S3,REC,S4,S5,GEL,S6,CONG,S7,PEQ,VEL,S8,TC,TL]=ancoras(['Esse','moradores','termômetro','recorde','chão','comida','geladeira','carros','congela','>mais','pequenas','velhos','aguentaria','Comenta','segue']);
const DUR=Math.max(NAR+.6,TL+4.1), CORTES=[S2,S3,S4,S5,S6,S7,S8,TL];
const roxo=k=>cor('#1a1f4a','#2f3a7a',k);
function termometro(x,y,h,f,t){ret(x-46,y-h-40,92,h+80,46,'#12101f');ret(x-30,y-h-24,60,h+40,30,'#e8eefc');const nv=mix(y,y-h,lim(f));g.fillStyle='#4aa8ff';ret(x-16,nv,32,y-nv+10,16,'#4aa8ff');circ(x,y+36,62,'#12101f');circ(x,y+36,48,'#4aa8ff');for(let i=0;i<=8;i++)ret(x+34,y-h+i*h/8,26,6,3,'#12101f')}
// 1. criança indo pra escola no frio
function abre(t){ceu('#1b2150','#4a4f9a','#b9a6d8');serra(1250,420,6,'#3b3f86',110,'#e8eefc');pol([[-50,1260],[1130,1260],[1130,1950],[-50,1950]],'#eef3fb');neveCai(t,160,1.4,.9);
 const x=mix(120,760,seg(t,0,S2));gente(x,1330,1.6,4,t,1);ret(x-62,1330-1.6*90,30,60,8,'#e2574c');for(let k=0;k<4;k++){const u=(t*.9+k/4)%1;g.globalAlpha=.6*(1-u);circ(x+40+u*70,1330-1.6*118-u*30,8+u*16,'#fff')}g.globalAlpha=1;
 numero(t,'TEMPERATURA',67,'−',' °C',2.3,3.2,S2,0,1)}
// 2. a vila
function vila(t){const u=t-S2;ceu('#25306a','#6a73b8','#f0b9a0');brilho(540,1100,700,'#ffb066',.45);serra(1180,380,3,'#4a5498',120,'#f4f8ff');pol([[-50,1270],[1130,1270],[1130,1950],[-50,1950]],'#eef3fb');
 for(let i=0;i<9;i++)casa(-20+i*125,1290+(i%2)*20,1.05,i+3,t);for(let i=0;i<5;i++)pinheiro(60+i*240,1190,.7+rnd(i)*.3);neveCai(t,60,.5,.7);
 pilula('OYMYAKON, SIBÉRIA',780,seg(t,S2+.45,S2+.75),'#ffd23e','#12101f',58);pilula('~500 MORADORES',940,seg(t,MOR-.1,MOR+.2),'#12101f','#fff',52)}
// 3. o termômetro despenca
function termo(t){const u=t-S3;ceu('#0e1a3a','#1f3d7a');brilho(540,900,700,'#6fc6ff',.35);neveCai(t,120,1,.8);const f=1-sai(seg(u,.2,2.2));termometro(540,1250,560,f*.9+.05,t);
 numero(t,'EM 1933',67.7,'−',' °C',S3+.2,S3+2.2,S4,0,.1);if(seg(u,.2,2.2)>=1){g.globalAlpha=.25+.15*Math.sin(t*6);g.fillStyle='#bfe6ff';g.fillRect(0,0,W,H);g.globalAlpha=1}
 carimbo('RECORDE',800,880,seg(t,REC,REC+.25),'#ff4a5a',90,.12)}
// 4. chão congelado o ano todo
function chao(t){const u=t-S4;ceu('#9fc8ee','#e6f2fb');pol([[-50,900],[1130,900],[1130,1950],[-50,1950]],'#7a5a3e');const k=sai(seg(u,.2,1.5));g.fillStyle='#bfe3ff';g.fillRect(0,900+60,W,mix(0,900,k));for(let i=0;i<22;i++){const x=rnd(i)*W,y=980+rnd(i+5)*mix(0,860,k);pol([[x,y],[x+40,y+20],[x+10,y+50]],'rgba(255,255,255,.6)')}
 pol([[-50,880],[1130,880],[1130,920],[-50,920]],'#f4f8ff');for(let i=0;i<6;i++){const x=120+i*170,m=seg(u,.8+i*.1,1.6+i*.1);g.save();g.translate(x,890);g.strokeStyle=cor('#3fa35a','#8a7a5a',m);g.lineWidth=10;g.lineCap='round';g.beginPath();g.moveTo(0,0);g.quadraticCurveTo(10*m,-50,40*m,-80+60*m);g.stroke();circ(40*m,-80+60*m,16,cor('#3fa35a','#8a7a5a',m));g.restore()}
 pilula('CONGELADO O ANO TODO',640,seg(t,S4+.3,S4+.6),'#12101f','#fff',52)}
// 5. comida: carne e peixe sem geladeira
function comida(t){const u=t-S5;ceu('#2a3570','#7a86c8');pol([[-50,1250],[1130,1250],[1130,1950],[-50,1950]],'#eef3fb');neveCai(t,50,.6,.7);ret(150,880,780,40,10,'#8a5636');pol([[130,880],[540,700],[950,880]],'#e2384a');for(let i=0;i<8;i++)ret(170+i*96,890,48,22,4,i%2?'#fff':'#e2384a');ret(180,1180,720,30,8,'#6b4a2f');
 for(let i=0;i<7;i++){const x=230+i*100,k=mola(seg(t,S5+.2+i*.08,S5+.5+i*.08));if(k<=0)continue;g.save();g.translate(x,1180);g.scale(k,k);g.beginPath();g.ellipse(0,-120,30,110,0,0,7);g.fillStyle=i%3?'#a9c3da':'#c8d8e8';g.fill();pol([[0,-220],[-34,-268],[34,-268]],'#8aa6c0');circ(-8,-60,6,'#12101f');g.strokeStyle='rgba(255,255,255,.7)';g.lineWidth=4;g.beginPath();g.moveTo(-12,-180);g.lineTo(10,-150);g.stroke();g.restore()}
 if(GEL<1e9){const k=seg(t,GEL-.1,GEL+.2);if(k>0){g.save();g.globalAlpha=lim(k*2);g.translate(860,540);g.scale(.8,.8);ret(-80,-150,160,300,22,'#f6f1ea');ret(-80,-20,160,8,0,'#c8c8d0');ret(50,-110,10,60,5,'#9aa0b0');g.strokeStyle='#ff4a5a';g.lineWidth=20;g.beginPath();g.moveTo(-110,-170);g.lineTo(110,170);g.stroke();g.restore();carimbo('SEM GELADEIRA',430,560,k,'#ff4a5a',70,-.1)}}}
// 6. carro ligado o dia inteiro
function carro(t){const u=t-S6;ceu('#1b2150','#3b4590');neveCai(t,90,.9,.8);pol([[-50,1200],[1130,1200],[1130,1950],[-50,1950]],'#d9dfe8');casa(700,1210,1.4,20,t);
 const gel=seg(t,CONG-.1,CONG+.6),vb=gel<1?Math.sin(t*40)*3:0;g.save();g.translate(380,1230+vb);ret(-230,-150,460,140,40,'#3a6fd8');ret(-140,-240,280,110,40,'#3a6fd8');ret(-115,-225,110,80,14,'#bfe6f7');ret(10,-225,110,80,14,'#bfe6f7');circ(-130,-6,52,'#12101f');circ(130,-6,52,'#12101f');circ(-130,-6,20,'#9aa3b8');circ(130,-6,20,'#9aa3b8');
 if(gel>0){g.globalAlpha=gel*.75;ret(-240,-250,480,300,40,'#d6efff');g.globalAlpha=1}g.restore();
 if(gel<1)for(let k=0;k<8;k++){const q=(t*1.4+k/8)%1;g.globalAlpha=.5*(1-q);circ(130-q*200-260,1200-q*80,16+q*40,'#e8ecf8')}g.globalAlpha=1;
 pilula('LIGADO O DIA TODO',640,seg(t,S6+.4,S6+.7)*(1-seg(t,CONG-.2,CONG)),'#ffd23e','#12101f',54);carimbo('CONGELA',540,720,seg(t,CONG,CONG+.25),'#1f6fd0',110)}
// 7. a escola só fecha abaixo de −53 / −55
function escola(t){const u=t-S7;ceu('#5a6fae','#c8d6f0');neveCai(t,110,1.1,.85);pol([[-50,1300],[1130,1300],[1130,1950],[-50,1950]],'#eef3fb');ret(220,900,640,400,10,'#c0643f');pol([[190,910],[540,720],[890,910]],'#7a3a2a');pol([[230,890],[540,740],[850,890]],'#f4f8ff');ret(480,1150,120,150,8,'#3a2f55');for(let i=0;i<4;i++)ret(260+i*160,960,90,90,8,'#ffd36a');txt('ESCOLA',540,860,50,'#fff',{borda:10});
 for(let i=0;i<4;i++)gente(mix(-60,420+i*40,sai(seg(u,.2+i*.2,1.6+i*.2))),1300,.9,i+9,t,1);
 const a=seg(t,PEQ+.6,PEQ+.9),b=seg(t,VEL+.4,VEL+.7);if(a>0){g.save();g.globalAlpha=lim(a*2);g.translate(300,640);ret(-170,-80,340,160,30,'#12101f');txt('PEQUENOS',0,-34,36,'#8fdcff',{borda:0});txt('−53 °C',0,24,64,'#fff',{borda:0});g.restore()}
 if(b>0){g.save();g.globalAlpha=lim(b*2);g.translate(780,640);ret(-170,-80,340,160,30,'#12101f');txt('MAIS VELHOS',0,-34,36,'#ffd23e',{borda:0});txt('−55 °C',0,24,64,'#fff',{borda:0});g.restore()}}
// 8. pergunta final
function fim(t){const u=t-S8;ceu('#0e1238','#2c2f78','#6a4a9a');neveCai(t,90,.8,.8);serra(1300,420,6,'#2e3560',110,'#c8d0e8');pol([[-50,1300],[1130,1300],[1130,1950],[-50,1950]],'#3a4166');for(let i=0;i<6;i++)casa(40+i*180,1320,.9,i+40,t);
 const k=mola(seg(u,.05,.45));if(k>0){g.save();g.translate(540,560);g.scale(k,k);txt('VOCÊ',0,0,96,'#fff');txt('AGUENTARIA?',0,120,110,'#8fdcff');g.restore()}balao(540,1170,mola(seg(t,TC-.05,TC+.35)))}
function quadro(t,n){limpa();treme(t,[.3,REC,CONG],()=>{t<S2?abre(t):t<S3?vila(t):t<S4?termo(t):t<S5?chao(t):t<S6?comida(t):t<S7?carro(t):t<S8?escola(t):t<TL?fim(t):marcaFM(t,TL)});CORTES.forEach(c=>flash(t,c));vinheta(.42);tituloDuplo(t,['O LUGAR MAIS FRIO','ONDE TEM GENTE'],TL);legenda(t,LEG);grao(n)}
