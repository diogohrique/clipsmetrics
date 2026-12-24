// Thumbnails 1280x720 dos 4 longos deitados (24/12). Texto grande em CAPS à esquerda, imagem forte à direita.
function bloco(L,x,y,T,cores,al='left'){L.forEach((s,i)=>txt(s,x,y+i*T[i]*1.05,T[i],cores[i],{al,borda:T[i]*.16}))}
function faixa(s,x,y,T,fundo,cl){g.save();g.font=`900 ${T}px M`;const w=g.measureText(s).width;g.restore();g.save();g.translate(x,y);g.rotate(-.03);ret(-14,-T*.7,w+28,T*1.4,10,fundo);txt(s,0,0,T,cl,{al:'left',borda:0});g.restore()}
const T={
fm_pripyat(){ceu('#3a2a3a','#c86a4a','#f2a05c');brilho(950,330,420,'#ffd36a',.5);ret(0,600,W,200,0,'#2a2030');
 for(let i=0;i<5;i++){const h=140+rnd(i)*120;ret(660+i*120,600-h,100,h,4,'#3a3040');for(let j=0;j<Math.floor(h/40);j++)ret(676+i*120,620-h+j*40,24,22,3,'rgba(20,20,30,.7)')}
 g.save();g.translate(1000,330);g.strokeStyle='#ffd23e';g.lineWidth=8;g.beginPath();g.arc(0,0,210,0,7);g.stroke();for(let i=0;i<14;i++){const a=i/14*6.28;g.beginPath();g.moveTo(0,0);g.lineTo(Math.cos(a)*210,Math.sin(a)*210);g.stroke();ret(Math.cos(a)*210-14,Math.sin(a)*210,28,26,6,i%2?'#e2384a':'#3a6fd8')}pol([[-14,0],[-100,270],[-76,270],[0,16],[76,270],[100,270],[14,0]],'#ffd23e');g.restore();
 g.save();g.translate(1150,560);g.rotate(.06);ret(-100,-50,200,100,14,'#ffd23e');txt('☢',0,4,70,'#12101f',{borda:0});g.restore();
 bloco(['SAÍRAM','POR 3 DIAS'],50,200,[120,110],['#fff','#ffd23e']);faixa('E NUNCA VOLTARAM',56,470,56,'#e2384a','#fff')},
cc_monalisa(){ceu('#1a1020','#3a2030','#5a3040');brilho(940,330,380,'#ffd36a',.25);
 g.save();g.translate(960,340);g.rotate(.05);ret(-170,-230,340,460,8,'#c9a24a');ret(-154,-214,308,428,4,'#2a1a1a');txt('?',0,40,280,'#ffd23e');g.restore();
 g.save();g.translate(1160,560);ret(-60,-200,120,200,40,'#0a0810');circ(0,-240,48,'#0a0810');ret(-80,-270,160,16,6,'#0a0810');ret(-50,-320,100,56,14,'#0a0810');g.restore();
 g.save();g.translate(980,620);g.rotate(-.06);ret(-150,-30,300,60,10,'#e2384a');txt('SUMIU',0,2,40,'#fff',{borda:0});g.restore();
 bloco(['ROUBARAM','A MONA LISA'],50,200,[110,92],['#fff','#ffd23e']);faixa('E NINGUÉM VIU',56,450,60,'#e2384a','#fff')},
mh_tetris(){ceu('#120a2a','#2a0f4a');const C={I:'#3fd0e0',O:'#ffd23e',T:'#a05bd8',L:'#f29e3a',S:'#3fe0a0',Z:'#e2384a'};function b(x,y,c){ret(x,y,56,56,8,c);ret(x+8,y+8,40,10,4,'rgba(255,255,255,.35)')}
 const P=[[760,500,'L',[[0,0],[0,1],[0,2],[1,2]]],[900,560,'O',[[0,0],[1,0],[0,1],[1,1]]],[1020,500,'T',[[0,0],[1,0],[2,0],[1,1]]],[880,200,'I',[[0,0],[1,0],[2,0],[3,0]]],[1120,380,'Z',[[0,0],[1,0],[1,1],[2,1]]]];P.forEach(([x,y,k,q])=>q.forEach(([i,j])=>b(x+i*60,y+j*60,C[k])));
 g.save();g.translate(1050,140);g.rotate(.08);ret(-110,-46,220,92,14,'#e2384a');txt('URSS',0,4,60,'#ffd23e',{borda:0});g.restore();
 bloco(['O JOGO','QUE FUGIU'],50,200,[120,110],['#fff','#ffd23e']);faixa('DA UNIÃO SOVIÉTICA',56,450,52,'#7c4dff','#fff')},
mp_disney(){ceu('#2a1a3a','#6a3a5a','#f29e5c');brilho(960,360,400,'#ffd36a',.4);
 g.save();g.translate(980,600);ret(-150,-380,300,380,16,'#5a3a2a');g.save();g.scale(.3,1);ret(-150,-380,300,380,16,'#8a5a3a');g.restore();g.restore();brilho(980,410,200,'#ffe0a0',.7);
 g.save();g.translate(990,470);ret(-54,-30,108,120,44,'#8a8a9a');g.beginPath();g.ellipse(-50,-140,24,40,-.5,0,7);g.ellipse(50,-140,24,40,.5,0,7);g.fillStyle='#8a8a9a';g.fill();g.beginPath();g.ellipse(-50,-140,12,22,-.5,0,7);g.ellipse(50,-140,12,22,.5,0,7);g.fillStyle='#f2a8b8';g.fill();circ(0,-90,56,'#8a8a9a');g.beginPath();g.ellipse(0,-76,40,34,0,0,7);g.fillStyle='#f0d8b8';g.fill();circ(-15,-98,7,'#12101f');circ(15,-98,7,'#12101f');circ(0,-74,8,'#12101f');g.restore();
 g.save();g.translate(1160,190);g.rotate(.1);ret(-120,-40,240,80,12,'#e2384a');txt('FALIU',0,3,50,'#fff',{borda:0});g.restore();
 bloco(['FALIU ANTES','DE CRIAR'],50,200,[100,100],['#fff','#fff']);faixa('O MICKEY',56,440,80,'#ffd23e','#12101f')}
};
