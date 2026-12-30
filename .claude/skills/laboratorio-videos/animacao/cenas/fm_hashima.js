//@imagem LOGO ../marcas/foradomapa_tela.jpg
// A ILHA NAVIO QUE FICOU VAZIA (Hashima / Gunkanjima, Nagasaki). Tempos da narração fm_hashima.wav (47,0 s).
const S2=6.62, S3=8.72, S4=13.72, S5=21.12, S6=24.62, S7=33.2, S8=38.74, S9=43.74, TC=45.34, TL=47.25, DUR=Math.max(NAR+.6,TL+4.1), CORTES=[S2,S3,S4,S5,S6,S7,S8,S9,TL];
// ano como texto (sem ponto de milhar), no mesmo lugar e estilo do numero()
function ano(t,rot,s,t0,fim){const a=seg(t,t0-.2,t0+.05)*(1-seg(t,fim-.2,fim));if(a<=0)return;const c=seg(t,t0,t0+.4);g.save();g.globalAlpha=a;txt(rot,CX,488,42,'#fff',{borda:12});txt(s,CX,592,132,c>0?'#ffd23e':'#fff',{esc:1+.35*Math.sin(Math.PI*c)+.1*c});g.restore();if(c>0&&c<1)brilho(CX,592,700,'#ffd23e',.6*(1-c))}
// Hashima de perfil: muro em forma de casco, morro no meio e prédios colados.
// o.c = silhueta de uma cor só; o.luz = fração de janelas acesas; o.apaga = 0..1 apaga as janelas; o.ruina = prédios quebrados
const BL=[[-450,60,70,40],[-380,80,140,40],[-290,70,110,40],[-220,100,190,40],[-120,70,160,150],[-40,90,150,185],[60,80,190,165],[150,110,160,40],[270,90,190,40],[370,80,120,40]];
function ilha(x,y,e,t,o={}){g.save();g.translate(x,y);g.scale(e,e);const S=o.c;
 pol([[-300,-40],[-200,-150],[-60,-195],[60,-175],[160,-110],[260,-40]],S||(o.ruina?'#5a6a46':'#4a5a3a'));
 BL.forEach(([bx,bw,bh,bb],i)=>{const top=-bb-bh,cb=S||(o.ruina?['#8a8680','#7a766e','#96908a'][i%3]:['#cfc6b4','#bdb6a6','#d8d0c0'][i%3]);
  if(o.ruina){const p=[[bx,-bb]];for(let k=0;k<=6;k++)p.push([bx+bw*k/6,top+(rnd(i*9+k)>.45?rnd(i*7+k)*48:0)]);p.push([bx+bw,-bb]);pol(p,cb)}else ret(bx,top,bw,bh,0,cb);
  if(!S){g.fillStyle='rgba(20,15,40,.22)';g.fillRect(bx+bw*.68,top,bw*.32,bh)}
  for(let r=0,yy=top+14;yy<-bb-16;r++,yy+=26)for(let c=0,xx=bx+9;xx<bx+bw-14;c++,xx+=22){const id=i*137+r*13+c,on=o.luz&&rnd(id)<o.luz&&rnd(id+.5)>=(o.apaga||0);if(o.ruina&&yy<top+40&&rnd(id+2)>.5)continue;if(on){ret(xx,yy,11,14,2,'#ffd36a');if(rnd(id+3)>.85)brilho(xx+5,yy+7,30,'#ffb13b',.35)}else if(!S)ret(xx,yy,11,14,2,o.ruina?'#2a2622':'#3a3a4c')}
  if(o.ruina){for(let k=0;k<2;k++)pol([[bx+bw*(.2+.4*k),top+bh*.3],[bx+bw*(.45+.4*k),top+bh*.35],[bx+bw*(.4+.4*k),top+bh*.6],[bx+bw*(.15+.4*k),top+bh*.55]].map(([a,b])=>[a,b]),'#1e1a18');circ(bx+bw*rnd(i+40),top+bh*rnd(i+41),12+rnd(i)*10,'#4f7a3a')}});
 pol([[-545,-30],[-470,-58],[470,-58],[492,-14],[470,0],[-480,0]],S||(o.ruina?'#6e6a62':'#8a857c'));if(!S){ret(-470,-58,940,8,0,'rgba(255,255,255,.18)');ret(-480,-12,950,12,0,'rgba(0,0,0,.25)')}
 g.restore()}
// navio de guerra (silhueta)
function couracado(x,y,e,c,a=1){if(a<=0)return;g.save();g.globalAlpha*=a;g.translate(x,y);g.scale(e,e);pol([[-560,-40],[500,-62],[530,-20],[485,8],[-480,8]],c);ret(-320,-112,580,62,6,c);ret(-70,-235,130,130,6,c);ret(-40,-330,70,100,4,c);ret(-8,-420,10,100,2,c);ret(90,-205,62,100,8,c);
 for(const[a1,d]of[[-430,-1],[-300,-1],[300,1],[410,1]]){ret(a1-50,-100-(Math.abs(a1)<350?40:0),100,40,14,c);ret(d<0?a1-150:a1+40,-90-(Math.abs(a1)<350?40:0),110,11,4,c)}g.restore()}
function estrelas(t,n,a=1){for(let i=0;i<n;i++){g.globalAlpha=a*(.4+.4*Math.sin(t*2+i*3));circ(rnd(i)*W,rnd(i+50)*900,2+rnd(i+9)*2.5,'#fff')}g.globalAlpha=1}
// 1) mar e a ilha que vira navio
function abre(t){ceu('#f08a4a','#f7c27a','#f9dca8');circ(760,980,120,'#ffe7a8');brilho(760,980,360,'#ffb060',.5);marOnda(1150,'#2a4a7a','#0e1a3a',t,8);
 const w=seg(t,2.05,2.5)*(1-seg(t,3.25,3.75)),z=1+.04*Math.sin(t*1.2);ilha(CX,1160,1*z,t,{c:'#1e2238',luz:mix(.08,.75,seg(t,3.66,4.8))*(1-w)});couracado(CX,1160,.98*z,'#1e2238',w);
 g.globalAlpha=.25;ret(CX-470,1172,940,16,8,'#0a0e22');g.globalAlpha=1;
 numero(t,'PESSOAS AO MESMO TEMPO',5,'+',' MIL',3.66,4.2,S2,0,1)}
// 2) mapa do Japão com o pino
function mapa(t){ceu('#1f5f92','#2f7fb2');for(let i=0;i<12;i++){g.globalAlpha=.12;ret(passa(rnd(i)*W+t*20,W+200)-100,420+i*80,180,6,3,'#fff')}g.globalAlpha=1;
 const k=sai(seg(t,S2,S2+.5));g.save();g.translate(CX,720);g.scale(mix(.85,1.15,k),mix(.85,1.15,k));g.globalAlpha=k;
 const P=[[[170,-330],[260,-360],[330,-300],[300,-220],[220,-200],[160,-250]],[[190,-170],[240,-120],[220,0],[160,80],[60,130],[-60,170],[-160,200],[-220,190],[-200,150],[-90,110],[20,60],[110,0],[150,-90],[160,-160]],[[-110,210],[-30,190],[0,230],[-80,250]],[[-250,210],[-180,200],[-150,260],[-170,340],[-230,360],[-275,300]]];
 P.forEach(p=>contorno(p,'#5aa86a','#1d3a2a'));txt('JAPÃO',40,-40,40,'#fff',{borda:8,rot:-.5});
 const p=mola(seg(t,6.86,7.25)),r=(t*1.3)%1;g.translate(-278,300);g.strokeStyle='#ffd23e';g.lineWidth=5;g.globalAlpha=k*(1-r)*lim(p);g.beginPath();g.arc(0,0,20+r*70,0,7);g.stroke();g.globalAlpha=k;g.scale(p,p);circ(0,-46,30,'#e2384a');pol([[-22,-32],[22,-32],[0,8]],'#e2384a');circ(0,-46,11,'#fff');g.restore();
 pilula('HASHIMA, NAGASAKI',1175,seg(t,7.9,8.15),'#ffd23e','#12101f',58)}
// 3) corte do mar: a mina embaixo da ilha
function mina(t){ceu('#7ab0d8','#bfe0f0');const M=870,F=1110;g.fillStyle='#2a6aa0';g.fillRect(-50,M,W+100,F-M);marOnda(M,'#3a7ab0','#1d4f80',t,6);
 const d=g.createLinearGradient(0,F,0,H);d.addColorStop(0,'#7a5a3a');d.addColorStop(1,'#3a2a1c');g.fillStyle=d;g.fillRect(-50,F,W+100,H-F+50);for(let i=0;i<7;i++)ret(-50,F+50+i*120,W+100,5,0,'rgba(0,0,0,.18)');
 ret(-50,1530,W+100,140,0,'#14100e');for(let i=0;i<30;i++)circ(rnd(i)*W,1540+rnd(i+3)*120,6+rnd(i+6)*10,'#2a2420');
 ilha(250,M+6,.46,t,{});ret(222,F,56,450,4,'#1a1410');ret(212,F,8,450,0,'#5a4a3a');ret(280,F,8,450,0,'#5a4a3a');
 const cy=mix(F+30,1560,(Math.sin(t*1.6)+1)/2);ret(228,cy-40,44,60,4,'#e2b84a');
 const L=mix(0,780,sai(seg(t,9.0,12.4)));ret(250,1560,L,90,10,'#0a0806');for(let i=0;i<4;i++){const x=270+passa(t*120+i*200,Math.max(L,1));if(x<250+L-60){ret(x,1612,70,34,6,'#6a6a72');circ(x+16,1650,9,'#22202a');circ(x+54,1650,9,'#22202a');ret(x+6,1596,58,18,4,'#1a1614')}}
 if(L>300){gente(320+L*.4,1650,.42,4,t,1);brilho(320+L*.4,1596,60,'#ffe08a',.6);gente(250+L*.85,1650,.42,7,t,0);brilho(250+L*.85,1596,60,'#ffe08a',.6)}
 ano(t,'A MINA COMEÇOU EM','1890',9.04,S4);pilula('MITSUBISHI',990,seg(t,10.94,11.2),'#e2384a','#fff',56);pilula('CARVÃO EMBAIXO DO MAR',1790,seg(t,12.46,12.7),'#ffd23e','#12101f',52)}
// 4) régua de 480 m e o primeiro prédio de concreto subindo
function regua(t){ceu('#8ac4ec','#dff0fa');nuvem(120,560,.7,'#fff',.8);nuvem(760,700,.55,'#fff',.7);marOnda(1160,'#3a86c0','#164a7a',t,7);
 const sobe=sai(seg(t,17.0,18.3));ilha(CX,1165,1,t,{luz:.15});if(sobe>0){g.globalAlpha=.35*sobe;g.fillStyle='#0e1a3a';g.fillRect(-50,0,W+100,1100);g.globalAlpha=1}
 const r=sai(seg(t,13.95,14.9))*(1-seg(t,16.8,17.1));if(r>0){g.save();g.globalAlpha=r;const x0=CX-490,x1=mix(x0,CX+490,r),Y=800;g.strokeStyle='#ffd23e';g.lineWidth=10;g.lineCap='round';g.beginPath();g.moveTo(x0,Y);g.lineTo(x1,Y);g.moveTo(x0,Y-34);g.lineTo(x0,Y+34);g.stroke();for(let i=1;i<10;i++){const xx=x0+i*98;if(xx<x1){g.lineWidth=5;g.beginPath();g.moveTo(xx,Y-16);g.lineTo(xx,Y+16);g.stroke()}}if(r>=.99){g.lineWidth=10;g.beginPath();g.moveTo(x1,Y-34);g.lineTo(x1,Y+34);g.stroke()}g.restore()}
 numero(t,'A ILHA TEM SÓ',480,'',' M',14.52,15.1,17.0,0,10);
 if(sobe>0){const h=mix(0,400,sobe),x=CX-150;brilho(CX,1165-h/2,420,'#ffd23e',.25*sobe);ret(x,1165-58-h,300,h,0,'#b8b2a6');g.fillStyle='rgba(20,15,40,.2)';g.fillRect(x+200,1165-58-h,100,h);for(let f=0;f*62<h-30;f++){ret(x,1165-58-h+f*62,300,6,0,'#8a847a');for(let c=0;c<6;c++)ret(x+16+c*47,1165-58-h+f*62+18,28,30,3,'#3a3a4c')}ret(x-10,1165-58-h-14,320,16,4,'#8a847a')}
 ano(t,'PRIMEIRO GRANDE PRÉDIO DE CONCRETO','1916',17.82,S5);carimbo('CONCRETO ARMADO',CX,1660,seg(t,19.6,19.85),'#ffd23e',72,-.08)}
// 5) cidade mais apertada: prédios colados, janelas acesas, gente na viela
function apertado(t){ceu('#f7b26a','#f9d8a0');const k=sai(seg(t,S5,S5+.6));
 [[-60,330,'#bdb6a6'],[262,290,'#cfc6b4'],[545,280,'#c4bcac'],[818,330,'#b4ad9e']].forEach(([x,w,c],i)=>{const dx=(i<2?-1:1)*mix(140,0,k)*(i==0||i==3?1.6:1),X=x+dx,top=400+(i%2)*60;ret(X,top,w,1560-top,0,c);g.fillStyle='rgba(20,15,40,.18)';g.fillRect(X+w*.75,top,w*.25,1560-top);
  for(let r=0;top+30+r*78<1500;r++)for(let q=0;q*62+30<w-20;q++){const id=i*300+r*11+q,xx=X+28+q*62,yy=top+30+r*78;if(rnd(id)<.72){ret(xx,yy,36,48,4,'#ffd36a');if(rnd(id+1)>.6)circ(xx+18,yy+34,11,'#3a2a2a')}else ret(xx,yy,36,48,4,'#3a3a4c')}});
 for(let j=0;j<3;j++){const y=820+j*230;g.strokeStyle='#3a2a2a';g.lineWidth=3;g.beginPath();g.moveTo(250+mix(-140,0,k),y);g.quadraticCurveTo(400,y+40,560+mix(140,0,k),y);g.stroke();for(let q=0;q<4;q++)ret(300+q*60,y+14+Math.sin(q)*6,36,46,4,['#e2574c','#5b7bd5','#f2b134','#7ab55c'][(q+j)%4])}
 g.fillStyle='#5a5660';g.fillRect(-50,1560,W+100,400);for(let r=0;r<3;r++)for(let i=0;i<13;i++){const n=lim(seg(t,S5+.2,23.4)*40-(r*13+i)*.9);if(n>0)gente(20+i*84+(r%2)*40+Math.sin(t*1.2+i)*6,1690+r*95,.62+r*.08,r*20+i,t,0)}
 pilula('UMA DAS MAIS APERTADAS',660,seg(t,22.54,22.8),'#12101f','#fff',54)}
// 6) Segunda Guerra: cena sóbria, silhuetas cansadas
function guerra(t){ceu('#101016','#22222e');brilho(CX,1150,520,'#c8a060',.18);
 g.save();g.translate(CX,1500);ret(-300,-420,600,420,0,'#1a1a22');g.beginPath();g.arc(0,-260,180,Math.PI,0);g.lineTo(180,0);g.lineTo(-180,0);g.closePath();g.fillStyle='#08080c';g.fill();ret(-8,-440,16,80,3,'#2a2a34');brilho(0,-350,90,'#e8c070',.5+.08*Math.sin(t*3));g.restore();
 g.fillStyle='#0c0c12';g.fillRect(-50,1500,W+100,450);
 for(let i=0;i<7;i++){const x=passa(-60+i*175-(t-S6)*45,W+200)-100;g.save();g.translate(x,1830+Math.sin(t*4+i)*3);g.rotate(.05);silhueta(0,0,.85,'#2c2c38',0);g.restore()}
 pilula('TRABALHO FORÇADO',560,seg(t,27.38,27.65),'#3a3a48','#fff',58);
 const a=1-seg(t,29.2,29.5);if(a>0){g.save();g.globalAlpha=a;pilula('COREANOS',800,seg(t,25.68,25.9),'#2a2a36','#e8e4dc',50);pilula('PRISIONEIROS CHINESES',920,seg(t,26.28,26.5),'#2a2a36','#e8e4dc',50);g.restore()}
 const d=sai(seg(t,29.4,29.9));if(d>0){g.save();g.globalAlpha=d;g.translate(CX,mix(1100,1000,d));g.rotate(-.025);ret(-330,-260,660,520,16,'#ece6da');ret(-330,-260,660,110,16,'#3a5a9a');ret(-330,-180,660,30,0,'#3a5a9a');
  const u=seg(t,30.12,30.4);txt('UNESCO',0,-205,60,'#fff',{borda:0,a:u});for(let i=0;i<4;i++)ret(-270,-110+i*42,i==3?320:540,16,8,'#c8c0b4');
  const h=seg(t,31.88,32.3);if(h>0){ret(-280,90,560*sai(h),70,8,'#ffd23e')}txt('LEVADOS CONTRA',0,105,44,'#12101f',{borda:0,a:lim(h*2)});txt('A VONTADE',0,170,44,'#12101f',{borda:0,a:lim(h*2)});g.restore()}}
// 7) 1974: janelas apagando, barco indo embora
function fechou(t){ceu('#0c1030','#1c2a5a','#2a3a6a');estrelas(t,40,.8);circ(860,620,46,'#f4f0d8');marOnda(1160,'#1a2a5a','#070c24',t,6);
 const ap=lim(seg(t,35.3,37.8));ilha(CX,1165,1,t,{c:'#141a34',luz:.8,apaga:ap});
 for(let i=0;i<10;i++){const q=seg(t,35.3,37.8);g.globalAlpha=.18*(1-q);ret(CX-400+i*80,1185+(i%3)*14,40,8,4,'#ffd36a')}g.globalAlpha=1;
 const b=seg(t,35.9,38.7);if(b>0){barco(mix(560,1250,b),1650,.85,t,'#c8452f');barco(mix(300,1180,lim(b*1.2-.15)),1820,.6,t+1,'#3a6a9a')}
 ano(t,'A MINA FECHOU EM','1974',33.44,S8);pilula('EM 3 MESES',730,seg(t,36.4,36.65),'#ffd23e','#12101f',58);carimbo('VAZIA',CX,960,seg(t,37.72,37.95),'#e2384a',110)}
// 8) hoje: ruínas, cerca e passarela de turistas
function hoje(t){ceu('#9aa8b8','#d4dae0');nuvem(80,520,.8,'#eef0f4',.8);nuvem(700,640,.6,'#eef0f4',.7);
 g.save();g.translate(CX,1500);g.scale(1.9,1.9);ilha(0,0,1,t,{ruina:1});g.restore();
 const q=seg(t,42.4,43.6);if(q>0)for(let i=0;i<10;i++){const u=passa(q*1.6+rnd(i),1);ret(240+rnd(i+3)*600,mix(800,1450,u*u),14+rnd(i)*16,12+rnd(i+1)*14,3,'#6e6a62')}
 g.fillStyle='#6a665e';g.fillRect(-50,1500,W+100,450);ret(-50,1690,W+100,90,0,'#8a6a4a');for(let i=0;i<16;i++)ret(i*70,1690,4,90,0,'rgba(0,0,0,.25)');
 const lis=seg(t,41.22,41.6);for(let x=10;x<W;x+=90)ret(x,1560,12,130,3,'#d8d4cc');for(const y of[1580,1630])ret(-50,y,W+100,12,4,lis>0?cor('#d8d4cc','#ffd23e',lis):'#d8d4cc');
 for(let i=0;i<6;i++){const x=passa(i*190+(t-S8)*60,W+200)-100;gente(x,1770,.72,i+30,t,1)}
 const a=1-seg(t,40.6,40.8);if(a>0){g.save();g.globalAlpha=a;pilula('TURISTAS',560,seg(t,39.12,39.4),'#12101f','#fff',60);g.restore()}
 pilula('SÓ NUM TRECHO CERCADO',560,seg(t,40.8,41.05),'#ffd23e','#12101f',54);carimbo('DESABANDO',CX,880,seg(t,42.58,42.82),'#e2384a',100)}
// 9) pergunta final
function fim(t){const u=t-S9;ceu('#2a1a3a','#7a3a4a','#e07a4a');marOnda(1250,'#3a2a5a','#120c24',t,7);ilha(CX,1255,.7,t,{c:'#1a1424',luz:.05});
 const k=mola(seg(u,.05,.45));if(k>0){g.save();g.translate(CX,560);g.scale(k,k);txt('VOCÊ VISITARIA',0,0,96,'#fff');txt('ESSA ILHA?',0,125,140,'#ffd23e');g.restore()}balao(CX,880,mola(seg(t,TC-.05,TC+.35)))}
function quadro(t,n){limpa();treme(t,[.3,3.66,9.04,17.82,33.44,42.58],()=>{t<S2?abre(t):t<S3?mapa(t):t<S4?mina(t):t<S5?regua(t):t<S6?apertado(t):t<S7?guerra(t):t<S8?fechou(t):t<S9?hoje(t):t<TL?fim(t):marcaFM(t,TL)});CORTES.forEach(c=>flash(t,c));vinheta(.42);tituloDuplo(t,['A ILHA NAVIO','QUE FICOU VAZIA'],TL);legenda(t,LEG);grao(n)}
