//@imagem LOGO ../marcas/foradomapa_tela.jpg
// O FOGO NO DESERTO QUE NÃO APAGA (cratera de Darvaza, Turcomenistão). Tempos vindos da narração fm_darvaza.wav por âncoras.
const A=ancoras(['>décadas','darvaza','turcomenistão','porta','>inferno','>em','chão','cedeu','sonda','>soviéticos','fogo','gás','apagar','>dias','satélite','começou','anos','a','>de','largura','>uns','>fundo','>em','explorador','corda','fundo','bactérias','amostras','agora','segundo','chamas','encolheram','terço','apagar','você','coragem','comenta','<mapa']);
const S2=A[0],S3=A[4],S4=A[9],S5=A[13],S6=A[17],S7=A[21],S8=A[28],S9=A[34],TC=A[36],TL=A[37]+.35,DUR=Math.max(NAR+.6,TL+4.1),CORTES=[S2,S3,S4,S5,S6,S7,S8,S9,TL];
// número/texto grande no lugar do numero() do motor, sem contagem (anos e frações sem ponto)
function grande(t,rot,s,t0,fim){const a=seg(t,t0-.2,t0+.05)*(1-seg(t,fim-.2,fim));if(a<=0)return;const c=seg(t,t0,t0+.4);g.save();g.globalAlpha=a;txt(rot,CX,466,42,'#fff',{borda:12});let T=132;g.font=`900 ${T}px M`;T*=Math.min(1,900/g.measureText(s).width);txt(s,CX,605,T,c>0?'#ffd23e':'#fff',{esc:1+.35*Math.sin(Math.PI*c)+.1*c});g.restore();if(c>0&&c<1)brilho(CX,605,700,'#ffd23e',.6*(1-c))}
// céu estrelado
function estrelas(t,n=70,y1=1000){for(let i=0;i<n;i++){g.globalAlpha=.35+.45*Math.abs(Math.sin(t*1.3+i*1.7));circ(rnd(i+3)*W,rnd(i+40)*y1,1.5+rnd(i+8)*2.5,'#fff')}g.globalAlpha=1}
// duna em curva suave
function duna(y,amp,s,c){const p=[[-60,H+60]];for(let x=-60;x<=W+60;x+=30)p.push([x,y-amp*Math.sin(x/W*Math.PI*1.3+s)-amp*.3*Math.sin(x/170+s*3)]);p.push([W+60,H+60]);pol(p,c)}
// línguas de fogo
function chama(x,y,h,w,t,s,c1='#ffcf4a',c2='#ff5a1a'){const b=Math.sin(t*11+s)*w*.25,hh=h*(.8+.3*Math.sin(t*9+s*2));pol([[x-w,y],[x-w*.4+b*.5,y-hh*.55],[x+b,y-hh],[x+w*.4+b*.5,y-hh*.5],[x+w,y]],c2);pol([[x-w*.55,y],[x+b*.6,y-hh*.62],[x+w*.55,y]],c1)}
// cratera vista de lado: borda, buraco brilhando e fogo (f = intensidade 0..1)
function cratera(x,y,rx,ry,t,f=1){g.save();g.beginPath();g.ellipse(x,y+ry*.15,rx*1.12,ry*1.3,0,0,7);g.fillStyle='#3a2418';g.fill();g.beginPath();g.ellipse(x,y,rx,ry,0,0,7);g.clip();
 const d=g.createRadialGradient(x,y+ry*.3,10,x,y,rx);d.addColorStop(0,cor('#2a1810','#fff0a0',f));d.addColorStop(.45,cor('#1a0e08','#ff8a1a',f));d.addColorStop(1,cor('#120a06','#a0200a',f));g.fillStyle=d;g.fillRect(x-rx,y-ry,2*rx,2*ry);
 if(f>0)for(let i=0;i<22;i++){const px=x-rx*.9+rnd(i)*rx*1.8,py=y-ry*.2+rnd(i+5)*ry*.9;g.globalAlpha=lim(f*1.5);chama(px,py,(50+rnd(i+2)*70)*f*rx/330,16+rnd(i)*14,t,i)}g.restore();g.globalAlpha=1;
 if(f>0){for(let i=0;i<9;i++){const q=rnd(i+30)*2-1;g.globalAlpha=lim(f*1.4);chama(x+q*rx*.85,y+ry*(.15-.5*Math.sqrt(1-q*q)),(90+rnd(i)*110)*f*rx/330,24+rnd(i+1)*16,t,i+50)}g.globalAlpha=1;brilho(x,y-ry,rx*1.9,'#ff7a1a',.55*f);
  for(let i=0;i<16;i++){const q=(t*.45+rnd(i+70))%1;g.globalAlpha=f*(1-q);circ(x-rx*.7+rnd(i+90)*rx*1.4+Math.sin(t*3+i)*20,y-q*rx*1.6,3+rnd(i)*4,'#ffb03a')}g.globalAlpha=1}}
// gente com roupa prateada de proteção
function prateado(x,y,e,t){g.save();g.translate(x,y);g.scale(e,e);g.rotate(Math.sin(t*2)*.05);ret(-34,-150,22,40,8,'#8a8f9a');ret(-26,-140,52,110,18,'#d8dce4');ret(-26,-140,18,110,10,'#f6f8fc');g.strokeStyle='#b8bcc6';g.lineWidth=14;g.lineCap='round';g.beginPath();g.moveTo(-12,-32);g.lineTo(-16,10);g.moveTo(12,-32);g.lineTo(18,8);g.moveTo(-22,-120);g.lineTo(-6,-185);g.moveTo(22,-120);g.lineTo(6,-185);g.stroke();
 circ(0,-168,30,'#e8ecf2');ret(-20,-180,40,22,10,'#2a2440');circ(-8,-174,4,'rgba(255,255,255,.7)');g.restore()}
function abre(t){ceu('#070a1f','#1a1640','#4a2440');estrelas(t);duna(1060,60,1,'#2a1c3a');duna(1180,40,3,'#3a2440');cratera(CX,1170,340,100,t,1);
 pilula('HÁ DÉCADAS',860,seg(t,3.4,3.62),'#ff7a1a','#fff',62)}
function mapa(t){ceu('#e2bf82','#f4e2b8');duna(1500,40,2,'#e0b878');
 const k=sai(seg(t,S2,S2+.5));g.save();g.translate(CX,800);g.scale(k,k);
 pol([[-470,-260],[-330,-280],[-300,-120],[-360,40],[-300,220],[-420,260],[-470,100]],'#5aa8d8','#3a7aa8',6);txt('MAR CÁSPIO',-400,0,26,'#fff',{borda:6,rot:-1.4});
 pol([[-280,-170],[-120,-240],[60,-220],[200,-150],[330,-40],[420,60],[380,200],[220,250],[60,180],[-120,200],[-260,160],[-300,20]],'#d9963f','#12101f',8);
 const p=mola(seg(t,A[1]-.1,A[1]+.3));g.save();g.translate(-30,-60);brilho(0,0,180,'#ff6a1a',.6*p);g.scale(p,p);circ(0,-46,38,'#e2384a');pol([[-27,-28],[27,-28],[0,22]],'#e2384a');circ(0,-46,14,'#fff');g.restore();g.restore();
 pilula('DARVAZA, TURCOMENISTÃO',1150,seg(t,A[1],A[1]+.25),'#ffd23e','#12101f',50);carimbo('PORTA DO INFERNO',CX,1650,seg(t,A[3],A[3]+.3),'#e2384a',72)}
function sonda(t){ceu('#232244','#5a3a5a','#c8865a');duna(1000,50,4,'#b8784a');pol([[-50,1120],[W+50,1120],[W+50,H+50],[-50,H+50]],'#c88a52');
 const h=sai(seg(t,A[7],A[7]+.5)),c=sai(seg(t,A[7]+.15,A[7]+1.1));
 if(h>0){g.beginPath();g.ellipse(CX,1170,340*h,95*h,0,0,7);g.fillStyle='#1a0e08';g.fill();g.beginPath();g.ellipse(CX,1150,340*h,70*h,0,Math.PI,0);g.strokeStyle='#7a4a28';g.lineWidth=10;g.stroke()}
 // torre da sonda (cai dentro do buraco)
 g.save();g.beginPath();g.rect(-60,-60,W+120,1170);g.ellipse(CX,1170,340*Math.max(h,.01),95*Math.max(h,.01),0,0,7);g.clip();g.translate(CX+40*c,1130+380*c);g.rotate(.35*c);
 g.strokeStyle='#c8452f';g.lineWidth=12;g.beginPath();g.moveTo(-130,0);g.lineTo(-30,-460);g.lineTo(30,-460);g.lineTo(130,0);g.stroke();g.lineWidth=7;for(let i=0;i<5;i++){const y0=-i*92,y1=-(i+1)*92,w0=130-i*20,w1=130-(i+1)*20;g.beginPath();g.moveTo(-w0,y0);g.lineTo(w1,y1);g.moveTo(w0,y0);g.lineTo(-w1,y1);g.stroke()}ret(-170,-30,340,40,8,'#5a5f72');ret(-50,-500,100,44,8,'#e8e2d8');g.restore();
 // geólogos correndo
 const r=seg(t,A[7]+.2,S4);gente(170-r*120,1240,1,3,t,r>0);gente(900+r*120,1250,1,8,t,r>0);
 grande(t,'A HISTÓRIA DIZ','1971?',A[5],A[6]-.05);
 pilula('SONDA SOVIÉTICA',1650,seg(t,A[8],A[8]+.25),'#12101f','#fff',56)}
function gasFogo(t){ceu('#0a0a22','#24183a');estrelas(t,50,900);pol([[-50,1100],[W+50,1100],[W+50,H+50],[-50,H+50]],'#5a3a2a');const ig=seg(t,A[11],A[11]+.6);
 // gás subindo antes de acender
 for(let i=0;i<10;i++){const q=(t*.3+i/10)%1;g.globalAlpha=.28*(1-q)*(1-ig);circ(CX-200+rnd(i)*400+Math.sin(t*2+i)*40,1120-q*600,50+q*90,'#9ad8a0')}g.globalAlpha=1;
 cratera(CX,1160,320,95,t,ig);
 pilula('GÁS',830,seg(t,S4+.2,S4+.45)*(1-ig),'#3fa35a','#fff',64);
 // geólogo joga o fósforo
 gente(150,1300,1.1,5,t);const m=seg(t,A[10]-.2,A[11]);if(m>0&&m<1){const x=mix(190,CX,m),y=mix(1160,1150,m)-Math.sin(Math.PI*m)*260;circ(x,y,9,'#ffd23e');brilho(x,y,70,'#ffb03a',.9)}
 pilula('IA APAGAR EM POUCOS DIAS',1650,seg(t,A[12],A[12]+.25),'#ffd23e','#12101f',46)}
function satelite(t){ceu('#060d08','#0e1a10');const X=110,Y=400,L=860,Al=820;ret(X-24,Y-24,L+48,Al+48,18,'#2a332c');g.save();g.beginPath();g.rect(X,Y,L,Al);g.clip();
 g.fillStyle='#1e3a22';g.fillRect(X,Y,L,Al);for(let i=0;i<40;i++){g.globalAlpha=.25;g.beginPath();g.ellipse(X+rnd(i)*L,Y+rnd(i+6)*Al,40+rnd(i+2)*120,14+rnd(i+3)*30,rnd(i)*3,0,7);g.fillStyle=i%2?'#2e5634':'#14281a';g.fill()}g.globalAlpha=1;
 const zo=mix(1,1.5,suave(seg(t,S5,A[15])));g.translate(CX,Y+Al/2);g.scale(zo,zo);circ(0,0,46,'#0a140c');const f=seg(t,A[15],A[15]+.5);if(f>0){circ(0,0,30*f,'#d8ffd0');brilho(0,0,120,'#9aff9a',.8*f)}g.restore();
 g.save();g.globalAlpha=.18;for(let y=Y;y<Y+Al;y+=6){g.fillStyle='#000';g.fillRect(X,y,L,2)}g.restore();g.save();g.globalAlpha=.08+.04*Math.sin(t*20);g.fillStyle='#9aff9a';g.fillRect(X,Y+passa(t*240,Al),L,40);g.restore();
 txt('SAT',X+30,Y+40,30,'#9aff9a',{borda:0,al:'left'});txt(t<22.9?'ANOS 70':'ANOS 80',X+L-30,Y+Al-36,34,'#9aff9a',{borda:0,al:'right'});
 g.strokeStyle='#9aff9a';g.lineWidth=4;g.beginPath();g.moveTo(CX-40,Y+Al/2-90);g.lineTo(CX-40,Y+Al/2-110);g.lineTo(CX-20,Y+Al/2-110);g.moveTo(CX+40,Y+Al/2+90);g.lineTo(CX+40,Y+Al/2+110);g.lineTo(CX+20,Y+Al/2+110);g.stroke();
 if(t<A[16])pilula('IMAGENS ANTIGAS',1650,seg(t,A[14],A[14]+.25),'#12101f','#9aff9a',56);carimbo('ANOS 80',CX,1650,seg(t,A[16],A[16]+.25),'#ffd23e',96)}
function corte(t){ceu('#1a1a3a','#5a3a5a');const Y=780,X0=160,X1=920;
 for(let i=0;i<6;i++){g.fillStyle=['#c88a52','#b87a48','#a86a40','#8a5a38','#7a4a30','#6a3a28'][i];g.fillRect(-50,Y+i*90,W+100,90)}g.fillRect(-50,Y+540,W+100,H);
 pol([[X0,Y],[X1,Y],[X1-80,Y+250],[X1-200,Y+400],[X0+200,Y+400],[X0+80,Y+250]],'#2a1410');g.save();g.beginPath();g.moveTo(X0,Y);g.lineTo(X1,Y);g.lineTo(X1-80,Y+250);g.lineTo(X1-200,Y+400);g.lineTo(X0+200,Y+400);g.lineTo(X0+80,Y+250);g.closePath();g.clip();
 brilho(CX,Y+400,500,'#ff6a1a',.9);for(let i=0;i<14;i++)chama(X0+210+i*(X1-X0-420)/13,Y+402,80+rnd(i)*80,24,t,i);for(let i=0;i<6;i++)chama(X0+100+i*20,Y+260+i*25,40,14,t,i+20),chama(X1-100-i*20,Y+260+i*25,40,14,t,i+30);g.restore();
 gente(X0-60,Y,.7,6,t);
 const a=sai(seg(t,A[18]-.1,A[18]+.5));if(a>0){g.strokeStyle='#ffd23e';g.lineWidth=8;const xm=mix(CX,X1,a),xn=mix(CX,X0,a);g.beginPath();g.moveTo(xn,Y-60);g.lineTo(xm,Y-60);g.moveTo(xn,Y-80);g.lineTo(xn,Y-40);g.moveTo(xm,Y-80);g.lineTo(xm,Y-40);g.stroke()}
 const b=sai(seg(t,A[20]-.1,A[20]+.5));if(b>0){g.strokeStyle='#ffd23e';g.lineWidth=8;const yb=mix(Y,Y+400,b);g.beginPath();g.moveTo(990,Y);g.lineTo(990,yb);g.moveTo(970,Y);g.lineTo(1010,Y);g.moveTo(970,yb);g.lineTo(1010,yb);g.stroke();if(b>.6)txt('30 M',990,Y+200,40,'#ffd23e',{rot:-Math.PI/2,a:seg(b,.6,1)})}
 numero(t,'DE LARGURA',70,'',' M',A[18],A[18]+.5,A[20]-.1,0,1);numero(t,'DE FUNDO',30,'',' M',A[20],A[20]+.4,S7,0,1)}
function explorador(t){ceu('#1a0a08','#4a1a10');brilho(CX,1300,900,'#ff5a1a',.6);
 pol([[-50,-50],[260,-50],[200,500],[300,900],[180,1300],[-50,1300]],'#3a1e14');pol([[W+50,-50],[820,-50],[880,400],[780,800],[900,1300],[W+50,1300]],'#3a1e14');
 pol([[-50,1220],[W+50,1220],[W+50,H+50],[-50,H+50]],'#2a120c');for(let i=0;i<12;i++)chama(40+i*92,1230,70+rnd(i)*70,26,t,i);
 const d=suave(seg(t,A[23]-.3,A[25])),my=mix(960,1180,d),mx=380;g.strokeStyle='#e8d8b0';g.lineWidth=6;g.beginPath();g.moveTo(mx,-20);g.lineTo(mx,my-185);g.stroke();prateado(mx,my,1.15,t);brilho(mx,my-100,160,'#ffffff',.15);
 grande(t,'EM','2013',A[22],A[26]-.1);
 const k=mola(seg(t,A[26]-.05,A[26]+.35));if(k>0){g.save();g.translate(720,700);g.scale(k,k);g.strokeStyle='#5a5f72';g.lineWidth=34;g.lineCap='round';g.beginPath();g.moveTo(130,130);g.lineTo(230,230);g.stroke();circ(0,0,190,'#d8dce4');g.save();g.beginPath();g.arc(0,0,168,0,7);g.clip();g.fillStyle='#ffe8b0';g.fillRect(-170,-170,340,340);
  for(let i=0;i<18;i++){g.save();g.translate(-140+rnd(i)*280+Math.sin(t*2+i)*10,-140+rnd(i+9)*280+Math.cos(t*1.7+i)*10);g.rotate(t+i);g.beginPath();g.ellipse(0,0,26,10,0,0,7);g.fillStyle=i%3?'#3fa35a':'#7c4dff';g.fill();g.restore()}g.restore();brilho(-60,-60,120,'#ffffff',.3);g.restore()}
 pilula('BACTÉRIAS',960,seg(t,A[26],A[26]+.25),'#3fa35a','#fff',54,720);carimbo('NÃO ACHADAS EM VOLTA',CX,1650,seg(t,A[27],A[27]+.3),'#ffd23e',70)}
function chamas(t){ceu('#0a0a1e','#1a1430');estrelas(t,40,600);const X=CX,Y=1010,R=280;circ(X,Y,R+40,'#5a3a26');circ(X,Y,R,'#1a0c06');
 const f=mix(1,.33,suave(seg(t,A[31],A[32]+.2)));g.save();g.beginPath();g.arc(X,Y,R,0,7);g.clip();brilho(X,Y,R*1.2,'#ff6a1a',.9*f+.1);
 const n=Math.round(36*f);for(let i=0;i<n;i++){const a=rnd(i)*6.28,r=R*(.25+.7*rnd(i+4));chama(X+Math.cos(a)*r,Y+Math.sin(a)*r+30,(50+rnd(i+2)*50)*(.6+.4*f),18,t,i)}g.restore();brilho(X,Y,R*1.6,'#ff7a1a',.45*f);
 grande(t,'AS CHAMAS ENCOLHERAM','SÓ 1/3',A[32],S9);
 if(t<A[33])pilula('SEGUNDO O GOVERNO',1650,seg(t,A[29],A[29]+.25),'#12101f','#fff',54);carimbo('PLANO: APAGAR DE VEZ',CX,1650,seg(t,A[33],A[33]+.3),'#e2384a',60)}
function fim(t){const u=t-S9;ceu('#070a1f','#1a1640','#3a2440');estrelas(t);duna(1120,50,5,'#2a1c3a');cratera(CX,1790,560,150,t,.8);gente(CX+430,1680,1,4,t);
 const k=mola(seg(u,.05,.45));if(k>0){g.save();g.translate(CX,560);g.scale(k,k);txt('TERIA CORAGEM',0,0,96,'#fff');txt('DE IR NA BEIRADA?',0,125,96,'#ffd23e');g.restore()}balao(CX,900,mola(seg(t,TC-.05,TC+.35)))}
function quadro(t,n){limpa();treme(t,[.3,A[7],A[11],A[16]],()=>{t<S2?abre(t):t<S3?mapa(t):t<S4?sonda(t):t<S5?gasFogo(t):t<S6?satelite(t):t<S7?corte(t):t<S8?explorador(t):t<S9?chamas(t):t<TL?fim(t):marcaFM(t,TL)});CORTES.forEach(c=>flash(t,c));vinheta(.42);tituloDuplo(t,['O FOGO NO DESERTO','QUE NÃO APAGA'],TL);legenda(t,LEG);grao(n)}
