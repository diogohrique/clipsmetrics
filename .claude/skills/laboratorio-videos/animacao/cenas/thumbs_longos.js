// Thumbnails 1280x720 dos 4 longos (24/12). Texto grande em CAPS à esquerda, imagem forte à direita.
function bloco(L,x,y,T,cores,al='left'){L.forEach((s,i)=>{g.save();g.font=`900 ${T[i]}px M`;g.restore();txt(s,x,y+i*T[i]*1.05,T[i],cores[i],{al,borda:T[i]*.16})})}
function faixa(s,x,y,T,fundo,cl){g.save();g.font=`900 ${T}px M`;const w=g.measureText(s).width;g.restore();g.save();g.translate(x,y);g.rotate(-.03);ret(-14,-T*.7,w+28,T*1.4,10,fundo);txt(s,0,0,T,cl,{al:'left',borda:0});g.restore()}
const T={
fm_sentinela(){ceu('#06223a','#0b4a6e','#0a2a40');brilho(980,300,500,'#ffd36a',.35);marOnda(520,'#0d5a8a','#052033',1,10);
 g.save();g.translate(960,470);pol([[-300,40],[-240,-60],[-120,-120],[60,-140],[220,-90],[310,30]],'#e8d29a');for(let i=0;i<16;i++){const x=-250+i*34,h=120+rnd(i)*90;ret(x,-130-h*.6,30,h,10,'#1f6b3a');circ(x+15,-130-h*.6,40+rnd(i+3)*20,i%2?'#2f8f4e':'#1f6b3a')}g.restore();
 for(let i=0;i<3;i++){g.save();g.translate(780+i*90,180+i*50);g.rotate(.5);ret(-120,-4,240,8,4,'#3a2a1a');pol([[120,-14],[150,0],[120,14]],'#d8d8d8');pol([[-120,-12],[-140,-12],[-130,0],[-140,12],[-120,12]],'#e2384a');g.restore()}
 g.save();g.translate(1130,560);g.rotate(.08);ret(-110,-70,220,140,14,'#ffd23e');ret(-96,-56,192,112,10,'#12101f');txt('PROIBIDO',0,2,34,'#ffd23e',{borda:0});g.restore();
 bloco(['NÃO PISE','AQUI'],50,230,[120,150],['#fff','#ffd23e']);faixa('VOCÊ NÃO VOLTA',56,560,52,'#e2384a','#fff')},
cc_trem(){ceu('#07060f','#1a1430','#2a1a3a');for(let i=0;i<50;i++)circ(rnd(i)*W,rnd(i+9)*300,1.5,'#fff');
 ret(0,600,W,120,0,'#15121e');for(let i=0;i<14;i++)ret(i*100,610,60,10,2,'#4a4a5a');ret(0,590,W,8,0,'#8a8a9a');
 g.save();g.translate(700,470);ret(0,0,560,130,16,'#7a1e1e');ret(-40,20,60,110,10,'#5a1414');for(let i=0;i<5;i++)ret(40+i*100,30,70,40,6,'#ffd36a');ret(0,120,560,14,4,'#12101f');for(let i=0;i<6;i++)circ(40+i*95,140,22,'#12101f');brilho(-30,70,260,'#fff2b0',.6);g.restore();
 ret(1180,200,26,400,6,'#3a3f52');ret(1150,180,86,150,20,'#12101f');circ(1193,220,30,'#ff2a2a');brilho(1193,220,220,'#ff2a2a',.9);circ(1193,290,30,'#2a3a2a');
 for(let i=0;i<4;i++){g.save();g.translate(780+i*95,660-(i%2)*30);g.beginPath();g.ellipse(0,0,55,45,0,0,7);g.fillStyle='#c8a46a';g.fill();txt('£',0,4,48,'#5a3a12',{borda:0});g.restore()}
 bloco(['PARARAM','O TREM E'],50,170,[110,110],['#fff','#fff']);faixa('LEVARAM £2,6 MI',56,450,66,'#ffd23e','#12101f')},
mh_minecraft(){ceu('#120a2a','#2a0f4a');neon(0);const B=['#5aa83a','#8a5a36','#7a7a8a','#3a6fd8'];
 for(let i=0;i<7;i++){const h=40+Math.pow(i/6,2.4)*520;for(let y=0;y<h;y+=46)ret(650+i*86,640-y-46,80,44,4,B[(i+y/46)%4|0])}
 g.save();g.strokeStyle='#ffd23e';g.lineWidth=14;g.lineCap='round';g.beginPath();g.moveTo(660,560);g.quadraticCurveTo(1000,520,1200,110);g.stroke();pol([[1200,70],[1170,140],[1235,135]],'#ffd23e');g.restore();
 bloco(['7 CÓPIAS','POR DIA'],50,150,[96,96],['#fff','#fff']);txt('↓',190,380,90,'#ffd23e',{borda:14});faixa('300 MILHÕES',56,500,78,'#3fe0a0','#12101f')},
mp_frankl(){ceu('#0b0b14','#1a1a2a','#2a1a2a');g.save();g.globalAlpha=.25;g.strokeStyle='#8a8a9a';g.lineWidth=6;for(let i=0;i<9;i++){g.beginPath();g.moveTo(640+i*70,0);g.lineTo(640+i*70,720);g.stroke()}g.restore();
 g.save();g.globalCompositeOperation='lighter';pol([[930,0],[1060,0],[1180,720],[800,720]],'rgba(255,224,160,.18)');g.restore();
 silhueta(990,650,1.7,'#07060f',0);brilho(990,420,190,'#ffd36a',.6);coracao(990,430,70,'#ffd36a',1);
 bloco(['TIRARAM','TUDO DELE.'],50,170,[110,100],['#fff','#fff']);faixa('MENOS ISSO.',56,470,96,'#ff8fb1','#12101f')}
};
