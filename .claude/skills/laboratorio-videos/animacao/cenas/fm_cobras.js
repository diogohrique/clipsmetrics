//@imagem LOGO ../marcas/foradomapa_tela.jpg
// A ILHA BRASILEIRA ONDE NENHUM TURISTA PODE PISAR (Ilha da Queimada Grande). Tempos da narração fm_cobras.wav (39,04 s).
const S2=5.1, S3=8.86, S4=16.76, S5=20.3, S6=25.48, S7=28.86, S8=35.06, TC=36.78, TL=37.6, DUR=41.6, CORTES=[S2,S3,S4,S5,S6,S7,32.8,S8,TL];
const passa=(x,L)=>((x%L)+L)%L;
function mar(y,c1,c2,t,amp=10){const d=g.createLinearGradient(0,y,0,H);d.addColorStop(0,c1);d.addColorStop(1,c2);g.fillStyle=d;g.beginPath();g.moveTo(-50,H+50);for(let x=-50;x<=W+50;x+=20)g.lineTo(x,y+Math.sin(x/70+t*2.2)*amp);g.lineTo(W+50,H+50);g.fill();
 g.strokeStyle='rgba(255,255,255,.35)';g.lineWidth=5;g.lineCap='round';for(let i=0;i<14;i++){const yy=y+60+i*55,x=passa(rnd(i)*1400+t*(30+i*4),1400)-200;g.globalAlpha=.6-.03*i;g.beginPath();g.moveTo(x,yy);g.lineTo(x+60+rnd(i+3)*80,yy);g.stroke()}g.globalAlpha=1}
function arvore(x,y,e,s,t,c='#2f8f4e'){g.save();g.translate(x,y);g.scale(e,e);g.rotate(Math.sin(t*1.5+s)*.03);ret(-9,-120,18,120,6,'#6b4a2f');[[0,-150,70],[-45,-120,52],[45,-118,55],[0,-205,48]].forEach(([a,b,r],i)=>circ(a,b,r,i%2?c:cor(c,'#12301f',.18)));circ(-18,-170,20,'rgba(255,255,255,.12)');g.restore()}
// cobra estilizada: corpo dourado ao longo de uma lista de pontos, cabeça no último
function cobra(P,w,t,a=1){if(P.length<2)return;g.save();g.globalAlpha*=a;g.lineCap='round';g.lineJoin='round';const linha=()=>{g.beginPath();P.forEach(([x,y],i)=>i?g.lineTo(x,y):g.moveTo(x,y))};
 linha();g.strokeStyle='#5a4214';g.lineWidth=w+10;g.stroke();linha();g.strokeStyle='#d9b23f';g.lineWidth=w;g.stroke();linha();g.setLineDash([w*.55,w*.9]);g.strokeStyle='#9c7420';g.lineWidth=w*.55;g.stroke();g.setLineDash([]);linha();g.strokeStyle='rgba(255,240,180,.35)';g.lineWidth=w*.25;g.translate(0,-w*.18);g.stroke();g.translate(0,w*.18);
 const[x,y]=P.at(-1),[px,py]=P.at(-2),an=Math.atan2(y-py,x-px);g.translate(x,y);g.rotate(an);g.beginPath();g.ellipse(w*.35,0,w*.95,w*.68,0,0,7);g.fillStyle='#5a4214';g.fill();g.beginPath();g.ellipse(w*.35,0,w*.85,w*.58,0,0,7);g.fillStyle='#d9b23f';g.fill();
 circ(w*.6,-w*.3,w*.16,'#1a1206');circ(w*.6,w*.3,w*.16,'#1a1206');circ(w*.64,-w*.34,w*.05,'#fff');circ(w*.64,w*.26,w*.05,'#fff');
 const l=(Math.sin(t*9)>.3?1:0)*w*.9;if(l){g.strokeStyle='#d8344a';g.lineWidth=w*.1;g.beginPath();g.moveTo(w*1.15,0);g.lineTo(w*1.15+l,0);g.lineTo(w*1.15+l*1.3,-w*.2);g.moveTo(w*1.15+l,0);g.lineTo(w*1.15+l*1.3,w*.2);g.stroke()}g.restore()}
function onda(x0,y0,x1,y1,amp,n,fase){const P=[];for(let i=0;i<=n;i++){const k=i/n,nx=-(y1-y0),ny=x1-x0,L=Math.hypot(nx,ny),s=Math.sin(k*Math.PI*3+fase)*amp*Math.sin(Math.PI*Math.min(1,k*1.4));P.push([mix(x0,x1,k)+nx/L*s,mix(y0,y1,k)+ny/L*s])}return P}
function pilula(s,y,k,fundo='#12101f',cl='#fff',T=54){if(k<=0)return;g.save();g.font=`900 ${T}px M`;const w=g.measureText(s).width+90;g.globalAlpha=lim(k*2);g.translate(540,y+mix(60,0,sai(lim(k))));ret(-w/2,-52,w,104,52,fundo);txt(s,0,2,T,cl,{borda:0});g.restore()}
function carimbo(s,x,y,k,c='#e2384a',T=96,rot=-.12){if(k<=0)return;g.save();g.translate(x,y);g.rotate(rot);const e=mix(2.6,1,sai(lim(k*1.5)));g.scale(e,e);g.globalAlpha=lim(k*3);g.font=`900 ${T}px M`;const w=g.measureText(s).width+70;g.strokeStyle=c;g.lineWidth=14;g.strokeRect(-w/2,-T*.75,w,T*1.5);txt(s,0,4,T,c,{borda:0});g.restore()}
function barco(x,y,e,t,c='#e2574c'){g.save();g.translate(x,y+Math.sin(t*3)*6);g.rotate(Math.sin(t*2.4)*.04);g.scale(e,e);pol([[-120,0],[120,0],[90,48],[-95,48]],c);ret(-60,-55,95,55,10,'#f6f1ea');ret(-45,-42,25,22,4,'#5fb1d6');ret(-10,-42,25,22,4,'#5fb1d6');ret(-110,-6,230,12,4,'#12101f');g.restore()}
// 1. abertura: litoral de SP e o barco indo até a ilha, 35 km
function abre(t){ceu('#2b6fc0','#7cc4ee','#d8f0f7');brilho(820,380,420,'#fff6c0',.6);for(let i=0;i<3;i++)nuvem(passa(rnd(i+3)*1500+t*25,1700)-400,620+i*110,1,'#fff',.6);
 mar(1020,'#2a9fd0','#0c4f8a',t,6);
 // continente à esquerda com prédios
 pol([[-50,1010],[170,990],[260,1040],[330,1100],[300,1950],[-50,1950]],'#3d9a57');for(let i=0;i<7;i++){const h=60+rnd(i)*120,x=-30+i*42;ret(x,990-h+i*6,36,h,3,['#e9e2d0','#c9d3e0','#f2c98a'][i%3])}txt('SÃO PAULO',150,1160,40,'#fff',{borda:10});
 // ilha ao fundo à direita
 const ix=900;pol([[ix-170,1030],[ix-90,960],[ix-20,930],[ix+60,950],[ix+150,1030]],'#2f7d48');arvore(ix-40,950,.35,2,t);arvore(ix+30,955,.3,5,t);
 const k=suave(seg(t,.6,4.6));barco(mix(330,ix-210,k),1075,.6,t);g.strokeStyle='rgba(255,255,255,.8)';g.lineWidth=6;g.setLineDash([18,16]);g.beginPath();g.moveTo(330,1150);g.lineTo(mix(330,ix-90,k),1150);g.stroke();g.setLineDash([]);
 numero(t,'DA COSTA ATÉ A ILHA',35,'',' KM',2.4,3.4,5.0,0,1)}
// 2. a ilha de perfil, com farol
function ilha(t){const u=t-S2;ceu('#f4a76a','#e9806a','#6a5aa8');brilho(540,1080,700,'#ffd08a',.6);circ(540,1080,120,'#ffe0a0');mar(1180,'#2c6aa0','#0d2a5a',t,8);
 const z=1+.04*u;g.save();g.translate(540,1150);g.scale(z,z);g.translate(-540,-1150);pol([[60,1200],[180,1060],[330,960],[470,900],[600,880],[730,930],[880,1040],[1020,1200]],'#2f7d48');pol([[600,880],[730,930],[880,1040],[1020,1200],[700,1200]],'rgba(10,30,20,.25)');for(let i=0;i<14;i++)arvore(170+i*58,1150-Math.sin(i/13*Math.PI)*230-rnd(i)*30,.55+rnd(i+2)*.25,i,t,i%3?'#2f8f4e':'#3fa35a');
 pol([[90,1200],[150,1150],[230,1175],[280,1210]],'#6f6a7a');pol([[860,1200],[930,1140],[1010,1190]],'#6f6a7a');
 // farol
 ret(590,720,44,170,4,'#f6f1ea');for(let i=0;i<3;i++)ret(590,750+i*50,44,18,0,'#e2384a');ret(578,700,68,26,6,'#12101f');circ(612,690,22,'#ffe08a');brilho(612,690,220,'#ffe08a',.5+.4*Math.sin(t*5));
 g.save();g.globalAlpha=.25;g.translate(612,690);g.rotate(Math.sin(t*1.2)*.5);pol([[0,0],[-700,-120],[-700,120]],'#fff2b0');g.restore();g.restore();
 pilula('QUEIMADA GRANDE',800,seg(t,5.56,5.9)*(1-seg(t,7.45,7.6)));pilula('ILHA DAS COBRAS',800,seg(t,7.6,7.95),'#ffd23e','#12101f',62)}
// 3. a jararaca-ilhoa no galho
function serpente(t){const u=t-S3;ceu('#0f3d28','#1d6b3f','#2f8f4e');for(let i=0;i<26;i++){const x=rnd(i)*W,y=rnd(i+30)*H,r=90+rnd(i+60)*140;g.save();g.translate(x,y);g.rotate(rnd(i+9)*6+Math.sin(t+i)*.05);g.beginPath();g.ellipse(0,0,r,r*.38,0,0,7);g.fillStyle=['#1f6b3a','#2a7f45','#155231','#348f50'][i%4];g.globalAlpha=.85;g.fill();g.restore()}g.globalAlpha=1;
 brilho(540,900,700,'#d8ffb0',.18);
 // galho
 g.lineCap='round';g.strokeStyle='#4a2f1c';g.lineWidth=70;g.beginPath();g.moveTo(-60,1180);g.quadraticCurveTo(500,1000,1140,1120);g.stroke();g.strokeStyle='#6b4a2f';g.lineWidth=44;g.stroke();
 const k=sai(seg(u,0,1.2)),P=[];for(let i=0;i<=60;i++){const q=i/60,x=mix(-200,mix(-100,760,k),q),y=mix(1110,1055,q)-Math.sin(q*Math.PI*2.4+u*1.6)*60*q;P.push([x,y])}
 const L=P.length,hb=[P.at(-1)[0],P.at(-1)[1]];for(let i=1;i<=10;i++){const a=i/10;P.push([hb[0]+a*120,hb[1]-Math.sin(a*Math.PI*.6)*130-a*40+Math.sin(u*2)*8])}
 g.save();g.translate(0,0);cobra(P,58,t);g.restore();
 pilula('SÓ EXISTE AQUI',800,seg(t,9.3,9.65)*(1-seg(t,14.5,14.7)),'#ffd23e','#12101f',62);
 carimbo('CRITICAMENTE',540,560,seg(t,14.74,15.0),'#ff4a5a',80);carimbo('AMEAÇADA',540,660,seg(t,15.34,15.6),'#ff4a5a',96,-.08)}
// 4. o mar sobe e isola a ilha
function isola(t){const u=t-S4;ceu('#6fb8e8','#b8e2f5');for(let i=0;i<3;i++)nuvem(passa(rnd(i+7)*1500+t*20,1700)-400,620+i*90,1,'#fff',.6);
 const terra=[[-50,1950],[-50,1000],[200,1010],[380,1060],[520,1180],[600,1230],[680,1200],[760,1080],[860,980],[960,960],[1130,1000],[1130,1950]];pol(terra,'#c9a56a');pol([[-50,1000],[200,1010],[380,1060],[520,1180],[600,1230],[680,1200],[760,1080],[860,980],[960,960],[1130,1000],[1130,1030],[960,990],[860,1010],[760,1110],[680,1230],[600,1260],[520,1210],[380,1090],[200,1040],[-50,1030]],'#3d9a57');
 const nv=mix(1300,1080,suave(seg(u,1.7,3.1)));g.save();g.globalAlpha=.85;mar(nv,'#2a9fd0','#0c4f8a',t,6);g.restore();
 txt('CONTINENTE',230,860,48,'#fff',{borda:12});
 for(let i=0;i<5;i++)arvore(60+i*60,1000,.4,i,t);arvore(930,960,.5,8,t);arvore(1010,970,.45,9,t);txt('ILHA',960,800,56,'#ffd23e',{borda:12});
 numero(t,'HÁ CERCA DE',11,'',' MIL ANOS',17.2,17.9,20.3,0,1)}
// 5. sem ratos: sobe na árvore e caça aves
function caca(t){const u=t-S5;ceu('#8fd3f0','#d9f2e0');brilho(250,500,400,'#fffbe0',.5);for(let i=0;i<2;i++)nuvem(passa(rnd(i+11)*1500+t*20,1700)-400,560+i*120,1,'#fff',.7);
 pol([[-50,1950],[-50,1250],[400,1210],[800,1240],[1130,1220],[1130,1950]],'#3d9a57');for(let i=0;i<6;i++)arvore(80+i*90,1260,.6,i+20,t,'#3fa35a');
 // tronco grande à direita
 ret(720,620,90,700,30,'#6b4a2f');ret(720,620,30,700,12,'rgba(0,0,0,.15)');g.strokeStyle='#6b4a2f';g.lineWidth=34;g.lineCap='round';g.beginPath();g.moveTo(760,760);g.quadraticCurveTo(600,700,420,720);g.stroke();[[420,700,120],[560,640,110],[760,560,150],[900,640,120]].forEach(([a,b,r],i)=>circ(a,b,r,i%2?'#2f8f4e':'#277a42'));
 // rato riscado
 const r=seg(t,20.4,20.7),xr=seg(t,20.75,20.95);if(r>0){g.save();g.globalAlpha=r;g.translate(230,940);g.scale(1.3,1.3);g.beginPath();g.ellipse(0,0,70,42,0,0,7);g.fillStyle='#8d8a99';g.fill();circ(60,-20,30,'#8d8a99');circ(55,-48,16,'#b7b3c4');circ(78,-22,5,'#12101f');g.strokeStyle='#8d8a99';g.lineWidth=8;g.beginPath();g.moveTo(-68,10);g.quadraticCurveTo(-130,40,-150,-10);g.stroke();if(xr>0){g.strokeStyle='#e2384a';g.lineWidth=22;g.lineCap='round';g.beginPath();g.moveTo(-110,-90);g.lineTo(mix(-110,130,xr),mix(-90,90,xr));g.stroke();if(xr>=1){g.beginPath();g.moveTo(130,-90);g.lineTo(-110,90);g.stroke()}}g.restore()}
 // cobra subindo o tronco
 const sb=suave(seg(u,1.4,4.4)),topo=mix(1300,760,sb),P=[];for(let i=0;i<=40;i++){const q=i/40,y=mix(1360,topo,q);P.push([765+Math.sin(q*9+u*3)*34,y])}const h=P.at(-1);for(let i=1;i<=6;i++)P.push([h[0]-i*14*sb,h[1]-i*10]);cobra(P,34,t);
 // ave chegando e pousando no galho
 const av=sai(seg(t,22.9,23.9)),ax=mix(-120,470,av),ay=mix(420,690,av)+(av<1?Math.sin(t*6)*20:0),bat=av<1?Math.sin(t*28)*.9:0;g.save();g.translate(ax,ay);g.beginPath();g.ellipse(0,0,40,28,0,0,7);g.fillStyle='#f2b134';g.fill();circ(34,-18,20,'#f2b134');pol([[50,-20],[74,-14],[50,-8]],'#e2574c');circ(40,-22,4,'#12101f');g.save();g.rotate(-.6+bat);pol([[-10,-5],[-70,-60],[-40,10]],'#e08a1f');g.restore();g.restore()}
// 6. desembarque proibido
function proibido(t){const u=t-S6;ceu('#5aa8e0','#a8dcf2');mar(1140,'#2a9fd0','#0c4f8a',t,6);pol([[400,1950],[460,1180],[700,1120],[1130,1100],[1130,1950]],'#e8d39a');pol([[700,1120],[800,960],[1000,900],[1130,940],[1130,1110]],'#2f7d48');arvore(880,960,.7,40,t);arvore(1020,940,.6,41,t);
 barco(mix(-200,260,sai(seg(u,.1,1.6))),1220,.9,t,'#8a95a8');txt('MARINHA',mix(-200,260,sai(seg(u,.1,1.6))),1250,30,'#fff',{borda:0});
 const k=mola(seg(u,.15,.6));g.save();g.translate(720,1180);g.scale(k,k);ret(-8,-260,16,260,4,'#6b4a2f');ret(-230,-480,460,240,22,'#e2384a');ret(-216,-466,432,212,16,'#fff');txt('DESEMBARQUE',0,-400,48,'#e2384a',{borda:0});txt('PROIBIDO',0,-320,72,'#e2384a',{borda:0});g.restore();
 gente(560,1300,1.3,3,t);ret(590,1170,40,52,4,'#f6f1ea');pilula('SÓ PESQUISADORES',560,seg(t,26.18,26.5),'#12101f','#fff',52)}
// 7. o mito das 5 cobras por metro quadrado
function mito(t){const u=t-S7;g.fillStyle='#2a2238';g.fillRect(0,0,W,H);ceu('#2a2238','#3e3354');
 g.strokeStyle='rgba(255,255,255,.06)';g.lineWidth=3;for(let x=0;x<W;x+=90){g.beginPath();g.moveTo(x,0);g.lineTo(x,H);g.stroke()}for(let y=0;y<H;y+=90){g.beginPath();g.moveTo(0,y);g.lineTo(W,y);g.stroke()}
 const q=sai(seg(u,.1,.5));g.save();g.globalAlpha=q;g.strokeStyle='#ffd23e';g.lineWidth=10;g.setLineDash([30,20]);g.strokeRect(190,640,700,700);g.setLineDash([]);txt('1 METRO',540,600,46,'#ffd23e',{borda:10});g.restore();
 const fa=1-.85*seg(t,32.2,32.6);for(let i=0;i<5;i++){const a=sai(seg(t,30.22+i*.12,30.5+i*.12));if(a<=0)continue;const cx=300+rnd(i+3)*480,cy=760+rnd(i+8)*470,an=rnd(i+5)*6.28;cobra(onda(cx-Math.cos(an)*110,cy-Math.sin(an)*110,cx+Math.cos(an)*110*a,cy+Math.sin(an)*110*a,26,24,t*3+i),26,t+i,fa)}

 carimbo('MITO',540,990,seg(t,32.18,32.45),'#ff4a5a',190,-.15)}
// 7b. ninguém quer conferir: binóculo
function binoculo(t){const u=t-32.8;ceu('#1d2a5a','#3e5aa0','#f0937a');mar(1100,'#1f5f95','#0b2448',t,7);const z=1+.12*suave(seg(u,0,2.2));g.save();g.translate(540,1060);g.scale(z,z);g.translate(-540,-1060);pol([[300,1110],[420,1000],[540,960],[660,990],[790,1110]],'#2f7d48');for(let i=0;i<6;i++)arvore(380+i*70,1060-Math.sin(i/5*Math.PI)*80,.45,i+60,t);g.restore();
 if(!window.MB){MB=document.createElement('canvas');MB.width=W;MB.height=H;const q=MB.getContext('2d');q.fillStyle='#07060f';q.fillRect(0,0,W,H);q.globalCompositeOperation='destination-out';for(const x of[370,710]){q.beginPath();q.arc(x,1000,330,0,7);q.fill()}}g.drawImage(MB,0,0);
 pilula('DE LONGE, POR FAVOR',600,seg(t,33.62,33.95),'#ffd23e','#12101f',56)}
// 8. pergunta final
function fim(t){const u=t-S8;ceu('#0e1238','#2c2f78','#6a4a9a');for(let i=0;i<50;i++){g.globalAlpha=.3+.6*Math.abs(Math.sin(t*2+i));circ(rnd(i)*W,rnd(i+40)*800,1.5+rnd(i+80)*2.2,'#fff')}g.globalAlpha=1;mar(1180,'#173a70','#08142e',t,6);
 pol([[160,1200],[330,1030],[520,960],[700,1000],[900,1200]],'#1f4f35');ret(500,800,36,150,4,'#f6f1ea');circ(518,792,18,'#ffe08a');brilho(518,792,200,'#ffe08a',.6+.3*Math.sin(t*5));
 const k=mola(seg(u,.05,.45));if(k>0){g.save();g.translate(540,560);g.scale(k,k);txt('VOCÊ TERIA',0,0,96,'#fff');txt('CORAGEM?',0,110,120,'#ffd23e');g.restore()}
 const c=mola(seg(t,TC-.05,TC+.35));if(c>0){g.save();g.translate(540,1170);g.scale(c,c);ret(-330,-80,660,140,40,'#fff');pol([[-120,50],[-160,112],[-40,56]],'#fff');txt('COMENTA AQUI',0,-8,66,'#12101f',{borda:0});g.restore()}}
// 9. marca do canal (igual ao Top 5)
function marca(t){const u=t-TL;g.fillStyle='#0a0a0a';g.fillRect(-60,-60,W+120,H+120);brilho(540,700,820,'#7a4a08',.55);g.save();g.strokeStyle='rgba(255,176,46,.13)';g.lineWidth=5;g.translate(540,700);g.rotate(-.2);for(let i=0;i<7;i++){const a=Math.abs(Math.cos(i*Math.PI/7+t*.5))*560;g.beginPath();g.ellipse(0,0,a,560,0,0,7);g.stroke()}for(const y of[-380,-190,0,190,380]){const w=Math.sqrt(560*560-y*y);g.beginPath();g.moveTo(-w,y);g.lineTo(w,y);g.stroke()}g.restore();
 const k=mola(seg(u,.05,.55));g.save();g.translate(540,650);g.scale(k*1.25*(1+.012*Math.sin(t*3)),k*1.25*(1+.012*Math.sin(t*3)));g.globalCompositeOperation='screen';g.drawImage(LOGO,180,300,560,310,-280,-155,560,310);g.restore();
 const n=seg(u,.32,.62);if(n>0)txt('FORA DO MAPA',540,935,112,'#fff',{esc:mix(1.6,1,sai(n)),a:n});
 const f=mola(seg(u,.75,1.15)),cl=seg(u,2.0,2.15);if(f>0){const ap=1-.09*Math.sin(Math.PI*seg(u,2,2.3)),pu=cl?1:1+.03*Math.sin(t*9);g.save();g.translate(540,1130);g.scale(f*ap*pu,f*ap*pu);ret(-350,-82,700,164,82,cl>=1?'#2fae60':'#ffb02e');txt(cl>=1?'SEGUINDO!':'SEGUE O CANAL',0,2,70,cl>=1?'#fff':'#12101f',{borda:0});g.restore();const m=seg(u,1.4,1.95);if(m>0){const x=mix(1120,790,sai(m)),y=mix(1560,1160,sai(m))+(cl>0&&cl<1?14:0);pol([[x,y],[x,y+92],[x+23,y+70],[x+42,y+110],[x+62,y+100],[x+43,y+62],[x+74,y+60]],'#fff','#12101f',8)}
  if(cl>0)for(let i=0;i<30;i++){const q=(u-2)*(.6+rnd(i)*.6),a=rnd(i+8)*6.28,d=760*sai(lim(q*.8));if(q<1.3){g.globalAlpha=lim(1.3-q);circ(540+Math.cos(a)*d,1130+Math.sin(a)*d*.8+q*q*200,7+rnd(i+5)*8,i%2?'#ffb02e':'#f6f1ea');g.globalAlpha=1}}}}
// título: entra grande no 1º segundo e depois fica fixo no topo
function titulo(t){if(t>=TL)return;const k=seg(t,.02,.3),m=suave(seg(t,1.9,2.4));const L=['A ILHA ONDE NINGUÉM','PODE PISAR'];
 L.forEach((s,i)=>{const T=i?84:62;g.font=`900 ${T}px M`;const w=g.measureText(s).width;const y0=360+i*120,y1=200+i*92,e0=mix(2.4,1.25,sai(k)),e=mix(e0,mix(1,.82,0)*(i?.9:1),m),y=mix(y0,y1,m);if(k<=0)return;g.save();g.translate(540,y);g.rotate(-.02);g.scale(e*(i?1:.9),e*(i?1:.9));g.globalAlpha=k;ret(-w/2-28,-T*.62,w+56,T*1.24,16,i?'#ffd23e':'#12101f');txt(s,0,3,T,i?'#12101f':'#fff',{borda:0});g.restore()});if(k>0&&k<1)brilho(540,400,700,'#ffd23e',.5*(1-k))}
function quadro(t,n){limpa();treme(t,[.25,14.74,32.18],()=>{t<S2?abre(t):t<S3?ilha(t):t<S4?serpente(t):t<S5?isola(t):t<S6?caca(t):t<S7?proibido(t):t<32.8?mito(t):t<S8?binoculo(t):t<TL?fim(t):marca(t)});CORTES.forEach(c=>flash(t,c));vinheta(.42);titulo(t);legenda(t,LEG);grao(n)}
