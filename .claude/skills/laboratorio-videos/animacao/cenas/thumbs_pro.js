// Thumbnails profissionais dos 4 longos deitados (28/12). Render: node thumb2.js cenas/thumbs_pro.js SAIDA
// Regras: 1 assunto grande, luz dramática, 2 linhas de título enormes com contorno e extrusão, 1 etiqueta, vinheta e grão.
const T={
fm_pripyat(){
 // céu de fim de tarde
 g.fillStyle=grad(0,0,0,H,[[0,'#1a1a3a'],[.35,'#6a3a5a'],[.6,'#e2683a'],[.75,'#ffb24a'],[1,'#2a1410']]);g.fillRect(0,0,W,H);
 luz(1330,560,700,'rgba(255,150,60,.9)',.75);luz(1330,600,260,'rgba(255,220,140,1)',.6);
 raios(1330,560,14,1100,'rgba(255,180,90,.35)',.5);
 // prédios ao fundo
 for(let i=0;i<14;i++){if(i>=6&&i<=10)continue;const x=i*150-40+rnd(i)*40,w=110+rnd(i+3)*60,h=140+rnd(i+1)*200;g.fillStyle=`rgba(40,28,48,${.75+rnd(i)*.2})`;g.fillRect(x,820-h,w,h+40);
  for(let r=0;r<h/34-1;r++)for(let c=0;c<w/26-1;c++){if(rnd(i*97+r*13+c)<.12){g.fillStyle='rgba(255,170,90,.18)';g.fillRect(x+10+c*26,820-h+12+r*34,14,18)}else{g.fillStyle='rgba(10,8,16,.55)';g.fillRect(x+10+c*26,820-h+12+r*34,14,18)}}}
 g.fillStyle=grad(0,700,0,860,[[0,'rgba(240,140,70,0)'],[1,'rgba(240,140,70,.35)']]);g.fillRect(0,700,W,160);
 // roda-gigante
 const cx=1340,cy=440,R=380;g.save();sombra('rgba(0,0,0,.6)',30,0,10);
 g.strokeStyle='#2a1c18';g.lineWidth=22;g.beginPath();g.moveTo(cx,cy);g.lineTo(cx-230,900);g.moveTo(cx,cy);g.lineTo(cx+230,900);g.stroke();semSombra();
 g.strokeStyle='#1e1412';g.lineWidth=7;for(let i=0;i<24;i++){const a=i/24*6.283;g.beginPath();g.moveTo(cx,cy);g.lineTo(cx+Math.cos(a)*R,cy+Math.sin(a)*R);g.stroke()}
 g.lineWidth=16;g.strokeStyle=grad(cx-R,cy-R,cx+R,cy+R,[[0,'#e8b030'],[.5,'#a87418'],[1,'#5a3a10']]);g.beginPath();g.arc(cx,cy,R,0,7);g.stroke();
 g.lineWidth=8;g.beginPath();g.arc(cx,cy,R-40,0,7);g.stroke();
 g.strokeStyle='rgba(255,200,120,.7)';g.lineWidth=4;g.beginPath();g.arc(cx,cy,R+6,Math.PI*.9,Math.PI*1.6);g.stroke();
 for(let i=0;i<12;i++){const a=i/12*6.283+.13,x=cx+Math.cos(a)*R,y=cy+Math.sin(a)*R;g.save();g.translate(x,y);sombra('rgba(0,0,0,.5)',12,0,6);
  g.fillStyle=grad(-34,0,34,60,[[0,'#f2c040'],[1,'#8a5a14']]);g.beginPath();g.roundRect(-34,4,68,58,10);g.fill();semSombra();
  g.fillStyle='rgba(30,20,20,.85)';g.fillRect(-26,14,52,22);g.fillStyle='#3a2a20';g.fillRect(-4,-8,8,14);g.restore()}
 circ0(cx,cy,30,'#2a1c18');g.restore();
 // mato e árvores na frente
 for(let i=0;i<40;i++){const x=rnd(i)*W,h=40+rnd(i+4)*100;g.fillStyle=i%2?'#0d0a0c':'#151014';g.beginPath();g.ellipse(x,900,60+rnd(i+2)*90,h,0,0,7);g.fill()}
 g.fillStyle='#0a0709';g.fillRect(0,900,W,180);
 // placa de radiação
 g.save();g.translate(1700,800);g.rotate(.12);g.fillStyle='#1a1410';g.fillRect(-8,0,16,200);sombra('rgba(255,200,0,.6)',50,0,0);
 g.fillStyle='#ffcc1a';g.beginPath();g.moveTo(0,-170);g.lineTo(150,90);g.lineTo(-150,90);g.closePath();g.fill();semSombra();g.lineWidth=12;g.strokeStyle='#111';g.stroke();
 g.fillStyle='#111';circ0(0,10,16,'#111');for(let k=0;k<3;k++){const a=-Math.PI/2+k*2.094;g.beginPath();g.moveTo(0,10);g.arc(0,10,70,a-.5,a+.5);g.closePath();g.fill()}g.restore();
 poeira(220,'#ffd0a0',.35,[0,0,W,900]);vinheta(.55,1200,520);
 titulo([{t:'SAÍRAM',tam:190},{t:'POR 3 DIAS',tam:165,grad:[[0,'#fff36a'],[1,'#ffb020']]}],70,150);
 etiqueta('E NUNCA VOLTARAM',100,600,74,'#e0242f');
 grao(.07)},

cc_monalisa(){
 // parede de museu vermelho escuro e spot de luz
 g.fillStyle=grad(0,0,W,H,[[0,'#140508'],[.6,'#3a0c14'],[1,'#12040a']]);g.fillRect(0,0,W,H);
 for(let i=0;i<60;i++){g.fillStyle=`rgba(255,255,255,${.012})`;g.fillRect(i*34,0,14,H)}
 g.save();g.globalCompositeOperation='lighter';g.fillStyle=grad(1340,0,1340,1000,[[0,'rgba(255,225,170,.55)'],[1,'rgba(255,225,170,0)']]);g.beginPath();g.moveTo(1400,0);g.lineTo(1600,0);g.lineTo(1940,1000);g.lineTo(1060,1000);g.closePath();g.fill();g.restore();
 luz(1500,500,520,'rgba(255,200,140,.8)',.55);
 // moldura dourada com a foto
 const fx=1500,fy=500,fw=430,fh=580;g.save();g.translate(fx,fy);g.rotate(.035);sombra('rgba(0,0,0,.75)',70,20,30);
 g.fillStyle=grad(-fw/2-60,-fh/2-60,fw/2+60,fh/2+60,[[0,'#f4d27a'],[.35,'#b0822a'],[.6,'#f0c870'],[1,'#6a4612']]);g.fillRect(-fw/2-60,-fh/2-60,fw+120,fh+120);semSombra();
 g.strokeStyle='rgba(60,35,5,.8)';g.lineWidth=6;g.strokeRect(-fw/2-40,-fh/2-40,fw+80,fh+80);g.strokeRect(-fw/2-8,-fh/2-8,fw+16,fh+16);
 g.save();g.beginPath();g.rect(-fw/2,-fh/2,fw,fh);g.clip();foto('monalisa_loc.jpg',-fw/2,-fh/2,fw,fh,{filtro:'sepia(.9) saturate(1.6) contrast(1.15) brightness(.95)',src:[90,70,600,860],ox:.5,oy:.3});
 g.fillStyle='rgba(120,80,20,.18)';g.fillRect(-fw/2,-fh/2,fw,fh);g.restore();
 // carimbo ROUBADA
 g.save();g.translate(0,120);g.rotate(-.22);g.font='900 96px M';g.textAlign='center';g.textBaseline='middle';g.lineWidth=12;g.strokeStyle='#e0242f';g.strokeRect(-270,-66,540,132);g.fillStyle='#e0242f';sombra('rgba(0,0,0,.5)',20,0,6);g.fillText('ROUBADA',0,5);g.restore();
 g.restore();
 // fita policial
 g.save();g.translate(W/2,960);g.rotate(-.06);sombra('rgba(0,0,0,.6)',30,0,10);g.fillStyle='#ffd21a';g.fillRect(-1100,-50,2200,100);semSombra();
 g.font='900 52px M';g.textBaseline='middle';for(let i=-4;i<4;i++){g.fillStyle='#111';g.fillText('NÃO ULTRAPASSE  ✕',i*600,4);}g.restore();
 vinheta(.75,1300,520);
 titulo([{t:'ROUBARAM',tam:170},{t:'A MONA LISA',tam:150,grad:[[0,'#fff36a'],[1,'#ffb020']]}],70,170);
 etiqueta('E NINGUÉM PERCEBEU',100,600,66,'#e0242f');
 grao(.06)},

mh_tetris(){
 // Kremlin real, escurecido e tingido de vermelho
 foto('kremlin_loc.jpg',0,0,W,H,{filtro:'grayscale(1) contrast(1.35) brightness(1.6)',src:[60,40,440,440],ox:.5,oy:.2});
 g.save();g.globalCompositeOperation='multiply';g.fillStyle='#e8303a';g.fillRect(0,0,W,H);g.restore();
 g.fillStyle=grad(0,0,W,0,[[0,'rgba(10,0,4,.9)'],[.45,'rgba(10,0,4,.45)'],[1,'rgba(10,0,4,.1)']]);g.fillRect(0,0,W,H);
 // estrela vermelha brilhando
 g.save();g.translate(1640,220);sombra('rgba(255,40,40,.9)',80,0,0);g.fillStyle=grad(0,-140,0,140,[[0,'#ff5a4a'],[1,'#b00010']]);g.beginPath();for(let i=0;i<10;i++){const r=i%2?60:150,a=-Math.PI/2+i*Math.PI/5;g.lineTo(Math.cos(a)*r,Math.sin(a)*r)}g.closePath();g.fill();semSombra();g.strokeStyle='#ffd23e';g.lineWidth=8;g.stroke();g.restore();
 // peças neon caindo
 const C={I:'#2fe6ff',O:'#ffe23a',T:'#c45bff',L:'#ff9a2a',S:'#3aff9a',Z:'#ff3a5a',J:'#4a7dff'},s=76;
 function bl(x,y,c){g.save();sombra(c,30,0,0);g.fillStyle=c;g.beginPath();g.roundRect(x,y,s-6,s-6,10);g.fill();semSombra();g.fillStyle='rgba(255,255,255,.45)';g.fillRect(x+8,y+8,s-22,10);g.fillStyle='rgba(0,0,0,.25)';g.fillRect(x+8,y+s-22,s-22,8);g.restore()}
 function pc(x,y,k,q,rot=0,rast=0){g.save();g.translate(x,y);g.rotate(rot);if(rast){g.save();g.globalAlpha=.18;g.fillStyle=C[k];q.forEach(([i,j])=>g.fillRect(i*s,j*s-rast,s-6,rast));g.restore()}q.forEach(([i,j])=>bl(i*s,j*s,C[k]));g.restore()}
 pc(1150,430,'T',[[0,0],[1,0],[2,0],[1,1]],.18,0);pc(1600,420,'I',[[0,0],[1,0],[2,0],[3,0]],-.12,0);pc(1300,120,'Z',[[0,0],[1,0],[1,1],[2,1]],.3,0);
 // pilha no chão
 const pil=[[0,0,'L'],[1,0,'L'],[2,0,'O'],[3,0,'O'],[4,0,'S'],[5,0,'J'],[6,0,'J'],[7,0,'I'],[0,1,'Z'],[1,1,'Z'],[3,1,'O'],[4,1,'S'],[5,1,'S'],[6,1,'J'],[7,1,'I'],[1,2,'Z'],[5,2,'T'],[6,2,'T'],[7,2,'I']];
 pil.forEach(([i,j,k])=>bl(1180+i*s,H-s*(j+1)-20,C[k]));
 vinheta(.45,1300,540);
 titulo([{t:'O JOGO QUE',tam:150},{t:'FUGIU DA URSS',tam:150,grad:[[0,'#fff36a'],[1,'#ffb020']]}],70,190);
 etiqueta('A HISTÓRIA REAL DO TETRIS',100,600,58,'#7a3cff');
 grao(.06)},

mp_disney(){
 // escritório escuro dos anos 1920 iluminado por um abajur
 g.fillStyle=grad(0,0,0,H,[[0,'#1a120c'],[.6,'#2e1e12'],[1,'#120c08']]);g.fillRect(0,0,W,H);
 for(let i=0;i<24;i++){g.fillStyle=i%2?'rgba(255,220,180,.025)':'rgba(0,0,0,.08)';g.fillRect(i*80,0,80,760)}
 // janela com chuva
 g.save();g.fillStyle=grad(0,80,0,520,[[0,'#1c2a3e'],[1,'#0e1622']]);g.fillRect(1560,60,320,360);g.strokeStyle='#3a2616';g.lineWidth=18;g.strokeRect(1560,60,320,360);g.beginPath();g.moveTo(1720,60);g.lineTo(1720,420);g.moveTo(1560,240);g.lineTo(1880,240);g.stroke();
 g.strokeStyle='rgba(180,210,255,.25)';g.lineWidth=2;for(let i=0;i<60;i++){const x=1570+rnd(i)*300,y=70+rnd(i+9)*340;g.beginPath();g.moveTo(x,y);g.lineTo(x-6,y+28);g.stroke()}g.restore();
 // mesa
 g.fillStyle=grad(0,760,0,H,[[0,'#5a3418'],[1,'#2a160a']]);g.fillRect(0,760,W,320);g.fillStyle='rgba(255,200,120,.12)';g.fillRect(0,760,W,8);
 luz(1250,640,700,'rgba(255,190,110,.95)',.8);
 // abajur
 g.save();g.fillStyle=grad(0,250,0,340,[[0,'#3a7a5a'],[1,'#1a4a32']]);g.beginPath();g.moveTo(1180,250);g.lineTo(1360,250);g.lineTo(1400,340);g.lineTo(1140,340);g.closePath();g.fill();g.fillStyle='#c9a24a';g.fillRect(1262,340,16,420);g.fillRect(1200,750,140,18);g.restore();
 luz(1270,360,240,'rgba(255,230,160,1)',.6);
 // folha com esboço de rato (genérico) a lápis
 g.save();g.translate(1430,620);g.rotate(-.08);sombra('rgba(0,0,0,.6)',40,10,20);g.fillStyle='#f3e8cf';g.fillRect(-230,-170,460,330);semSombra();
 g.strokeStyle='rgba(60,50,40,.75)';g.lineWidth=5;g.lineCap='round';
 g.beginPath();g.ellipse(0,0,80,70,0,0,7);g.stroke();g.beginPath();g.ellipse(-80,-75,42,52,-.4,0,7);g.stroke();g.beginPath();g.ellipse(80,-75,42,52,.4,0,7);g.stroke();
 g.beginPath();g.ellipse(0,22,46,32,0,0,7);g.stroke();circ0(-24,-14,8,'rgba(60,50,40,.8)');circ0(24,-14,8,'rgba(60,50,40,.8)');circ0(0,14,10,'rgba(60,50,40,.8)');
 g.lineWidth=2;for(let i=0;i<8;i++){g.beginPath();g.moveTo(-190+i*10,120+rnd(i)*20);g.lineTo(-100+i*10,110+rnd(i+3)*20);g.stroke()}
 g.restore();
 // aviso de falência
 g.save();g.translate(1010,820);g.scale(.8,.8);g.rotate(.07);sombra('rgba(0,0,0,.6)',30,8,14);g.fillStyle='#e9dcc0';g.fillRect(-170,-130,340,260);semSombra();
 g.fillStyle='rgba(60,50,40,.55)';for(let i=0;i<6;i++)g.fillRect(-130,-40+i*28,260-rnd(i)*80,8);
 g.rotate(-.2);g.font='900 64px M';g.textAlign='center';g.textBaseline='middle';g.strokeStyle='#d0202a';g.lineWidth=8;g.strokeRect(-150,-120,300,90);g.fillStyle='#d0202a';g.fillText('FALIDO',0,-72);g.font='900 40px M';g.fillText('1923',0,60);g.restore();
 // lápis
 g.save();g.translate(1700,840);g.rotate(-.5);g.fillStyle='#f2b81a';g.fillRect(-140,-10,260,20);g.fillStyle='#f0d0a0';g.beginPath();g.moveTo(120,-10);g.lineTo(160,0);g.lineTo(120,10);g.fill();g.restore();
 poeira(120,'#ffdca0',.3,[600,200,1000,600]);vinheta(.6,1250,600);
 titulo([{t:'FALIU ANTES',tam:150},{t:'DO MICKEY',tam:175,grad:[[0,'#fff36a'],[1,'#ffb020']]}],70,170);
 etiqueta('A VIRADA DE WALT DISNEY',100,600,58,'#1f9e6a');
 grao(.06)}
};
function circ0(x,y,r,c){g.fillStyle=c;g.beginPath();g.arc(x,y,r,0,7);g.fill()}
