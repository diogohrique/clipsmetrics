//@imagem LOGO ../marcas/foradomapa_tela.jpg
// A CIDADE INTEIRA QUE MORA NUM PRÉDIO SÓ (Whittier, Alasca). Tempos da narração fm_whittier.wav (37,96 s).
const S2=3.3, S3=5.06, S4=10.72, S5=15.66, S6=18.94, S7=25.8, S8=30.42, S9=34.46, TC=35.64, TL=36.5, DUR=40.6, CORTES=[S2,S3,S4,S5,S6,S7,S8,S9,TL];
// prédio de 14 andares (desenho), base em y, largura L
function torre(x,y,e,t,luzes=1,cor0='#e9e2d0'){g.save();g.translate(x,y);g.scale(e,e);const L=380,A=14*62+40;ret(-L/2,-A,L,A,6,cor0);g.fillStyle='rgba(20,15,40,.16)';g.fillRect(L/2-110,-A,110,A);ret(-L/2-14,-A-18,L+28,26,6,'#8a8f9e');
 for(let a=0;a<14;a++)for(let b=0;b<6;b++){const on=rnd(a*7+b)>.3;ret(-L/2+24+b*58,-A+30+a*62,36,34,4,on&&luzes?'#ffd36a':'#3a4166');if(on&&luzes&&rnd(a*3+b)>.8)brilho(-L/2+42+b*58,-A+47+a*62,40,'#ffb13b',.35)}ret(-40,-60,80,60,6,'#3a2f55');g.restore()}
function montanhasNeve(t,c='#6d7fb5'){serra(1180,620,4,c,110,'#f4f8ff');serra(1300,420,9,cor(c,'#ffffff',.25),90,'#f4f8ff')}
// 1. abertura: a cidade inteira num prédio
function abre(t){ceu('#9fd0f0','#e3f2fa');montanhasNeve(t);pol([[-50,1300],[1130,1300],[1130,1950],[-50,1950]],'#eef3fb');neveCai(t,50,.6,.7);
 const k=mola(seg(t,.3,1.1));g.save();g.translate(540,1330);g.scale(1,k);g.translate(-540,-1330);torre(540,1330,.95,t);g.restore();
 for(let i=0;i<10;i++){const q=seg(t,1.2+i*.12,1.9+i*.12),x0=i%2?-80:1160,y0=1250+rnd(i)*80;if(q<1)gente(mix(x0,540+(rnd(i+3)-.5)*60,sai(q)),mix(y0,1330,sai(q)),.6,i,t,1)}
 pilula('1 PRÉDIO',1110,seg(t,2.34,2.6),'#ffd23e','#12101f',56)}
// 2. Whittier, Alasca
function lugar(t){const u=t-S2;ceu('#5fa8e0','#cfe8f6');montanhasNeve(t,'#5d6fa8');marOnda(1220,'#2f7fb0','#123e6a',t,5);g.save();g.globalAlpha=.9;torre(560,1230,.42,t);g.restore();
 for(let i=0;i<3;i++)nuvem(passa(rnd(i+5)*1500+t*30,1700)-400,640+i*100,1,'#fff',.7);pilula('WHITTIER, ALASCA',860,seg(t,3.8,4.1),'#ffd23e','#12101f',60)}
// 3. a torre de 14 andares, antigo quartel
function andares(t){const u=t-S3;ceu('#b8dcf2','#eef6fb');montanhasNeve(t,'#7d8fc0');pol([[-50,1450],[1130,1450],[1130,1950],[-50,1950]],'#eef3fb');neveCai(t,40,.5,.6);
 const sob=suave(seg(u,0,4.8));g.save();g.translate(0,mix(60,300,sob));torre(540,1450,.95,t);g.restore();
 // régua com os andares contando
 const n=Math.min(14,Math.floor(seg(t,7.72,8.4)*14+.001));for(let i=0;i<n;i++)ret(110,1300-i*46,60,30,6,i==13?'#ffd23e':'#12101f');
 numero(t,'NA MESMA TORRE',14,'',' ANDARES',7.72,8.4,10.7,0,1);
 if(t>9.3){const k=mola(seg(t,9.42,9.8));g.save();g.translate(860,1080);g.rotate(.08);g.scale(k,k);ret(-150,-110,300,200,20,'#4a5a3a');txt('ANTIGO',0,-40,44,'#ffd23e',{borda:0});txt('QUARTEL',0,30,52,'#fff',{borda:0});g.restore()}}
// 4. lá dentro tem tudo: corte do prédio
function dentro(t){const u=t-S4;ceu('#2a2f55','#3e4680');const X=170,L=740,top=520,AH=130;ret(X-20,top-30,L+40,6*AH+60,20,'#e9e2d0');
 const S=[['CORREIO','#3a6fd8',12.02,'✉'],['POLÍCIA','#2b3a66',12.58,'★'],['MERCADO','#3fa35a',13.22,'🛒'],['SAÚDE','#e2384a',13.9,'+'],['IGREJA','#a06ad5',14.94,'†'],['MORADIAS','#f2b134',11.0,'⌂']];
 S.forEach(([nm,c,ts,ic],i)=>{const y=top+i*AH,k=seg(t,ts-.05,ts+.25);ret(X,y,L,AH-14,12,k>0?cor('#3a4166',c,lim(k)):'#3a4166');if(k>0){g.save();g.globalAlpha=lim(k*2);txt(nm,X+L/2+40,y+AH/2-6,64,'#fff',{borda:12,esc:mix(1.5,1,sai(lim(k)))});circ(X+90,y+AH/2-6,46,'#fff');txt(ic==='🛒'?'$':ic,X+90,y+AH/2-2,58,c,{borda:0});g.restore()}
  for(let p=0;p<3;p++){const px=X+220+passa(rnd(i*5+p)*480+t*(40+p*15)*(p%2?1:-1),480);gente(px,y+AH-16,.45,i*3+p,t,1)}});
 pilula('LÁ DENTRO TEM TUDO',430,seg(t,10.72,11.0),'#ffd23e','#12101f',54)}
// 5. no inverno: semanas sem sair
function inverno(t){const u=t-S5;ceu('#4a5778','#9aa6c4');neveCai(t,260,1.8,.95);g.save();g.globalAlpha=.35;torre(540,1500,1.2,t);g.restore();
 ret(240,640,600,560,30,'#3a2f22');ret(270,670,540,500,16,'#ffcf7a');brilho(540,920,420,'#ffb13b',.6);gente(430,1100,1.3,2,t);gente(650,1100,1.15,5,t);ret(540-6,670,12,500,0,'#3a2f22');ret(270,915,540,12,0,'#3a2f22');
 g.save();g.globalAlpha=.5;neveCai(t+3,90,2.2,.9);g.restore();
 const k=mola(seg(t,16.74,17.1));if(k>0){g.save();g.translate(540,1270);g.rotate(-.04);g.scale(k,k);ret(-230,-70,460,140,20,'#fff');txt('SEMANAS',0,0,76,'#12101f',{borda:0});g.restore()}}
// 6. o túnel de uma pista só, carro e trem
function tunel(t){const u=t-S6;ceu('#7fb3e0','#d8ecf7');serra(1250,760,13,'#5b6b8f',120,'#f4f8ff');pol([[-50,1250],[1130,1250],[1130,1950],[-50,1950]],'#d9dfe8');
 // boca do túnel
 g.save();g.beginPath();g.moveTo(330,1260);g.lineTo(330,1010);g.arc(540,1010,210,Math.PI,0);g.lineTo(750,1260);g.closePath();g.fillStyle='#14121f';g.fill();g.strokeStyle='#9aa0b0';g.lineWidth=26;g.stroke();g.restore();
 ret(300,1250,480,240,0,'#4a4a5a');for(const x of[430,650]){ret(x-6,1250,12,240,0,'#8a6a42')}for(let i=0;i<6;i++)ret(400,1265+i*40,280,10,3,'#8a6a42');
 const fase=Math.floor((u+.2)/2.2)%2,q=((u+.2)%2.2)/2.2,y=mix(1220,1700,q),e=mix(.5,1.2,q);
 if(u>1.6){if(fase){g.save();g.translate(540,y);g.scale(e,e);ret(-150,-170,300,180,20,'#e2384a');ret(-120,-150,240,70,10,'#bfe6f7');circ(-90,-30,14,'#ffe08a');circ(90,-30,14,'#ffe08a');g.restore()}else{g.save();g.translate(540,y);g.scale(e,e);ret(-110,-120,220,130,30,'#3a6fd8');ret(-85,-105,170,55,12,'#bfe6f7');circ(-70,10,26,'#12101f');circ(70,10,26,'#12101f');g.restore()}}
 pilula('1 PISTA SÓ',600,seg(t,23.34,23.6),'#ffd23e','#12101f',62);pilula('CARRO E TREM',740,seg(t,24.82,25.1),'#12101f','#fff',52)}
// 7. à noite o túnel fecha
function fecha(t){const u=t-S7;ceu('#0e1238','#2c2f78');for(let i=0;i<50;i++){g.globalAlpha=.3+.6*Math.abs(Math.sin(t*2+i));circ(rnd(i)*W,rnd(i+40)*700,1.5+rnd(i+80)*2.2,'#fff')}g.globalAlpha=1;serra(1250,760,13,'#2e3560',120,'#c8d0e8');pol([[-50,1250],[1130,1250],[1130,1950],[-50,1950]],'#5a6078');
 g.save();g.beginPath();g.moveTo(330,1260);g.lineTo(330,1010);g.arc(540,1010,210,Math.PI,0);g.lineTo(750,1260);g.closePath();g.fillStyle='#07060f';g.fill();g.strokeStyle='#6a7088';g.lineWidth=26;g.stroke();g.restore();
 const p=suave(seg(t,26.3,27.0));for(let i=0;i<9;i++){ret(345+i*45,mix(780,1000,0),28,mix(0,250,p),4,i%2?'#ffd23e':'#f6f1ea')}
 // relógio
 g.save();g.translate(860,700);circ(0,0,110,'#fff');circ(0,0,96,'#f6f1ea');g.strokeStyle='#12101f';g.lineCap='round';g.lineWidth=12;g.beginPath();g.moveTo(0,0);g.lineTo(0,-62);g.stroke();g.lineWidth=8;const a=-Math.PI/2+u*1.2;g.beginPath();g.moveTo(0,0);g.lineTo(Math.cos(a)*80,Math.sin(a)*80);g.stroke();g.restore();
 const c=sai(seg(t,27.1,28.4));g.save();g.translate(mix(-200,260,c),1240);ret(-110,-120,220,130,30,'#3a6fd8');ret(-85,-105,170,55,12,'#bfe6f7');circ(-70,10,26,'#12101f');circ(70,10,26,'#12101f');brilho(110,-40,160,'#ffe9a0',.5);g.restore();
 carimbo('FECHADO',540,620,seg(t,26.72,26.95),'#ff4a5a',110)}
// 8. brigar com o vizinho no mesmo prédio
function vizinho(t){const u=t-S8;ceu('#bfe0f2','#eef6fb');torre(540,1700,1.9,t,0);const J=[[330,880],[750,880]];
 J.forEach(([x,y],i)=>{ret(x-130,y-150,260,240,16,'#ffcf7a');gente(x,y+80,1.25,i?7:1,t);const k=mola(seg(t,31.0+i*.5,31.3+i*.5));if(k>0){g.save();g.translate(x+(i?-80:80),y-230);g.scale(k*(1+.05*Math.sin(t*14)),k);ret(-90,-60,180,110,30,'#fff');pol([[i?40:-40,45],[i?70:-70,95],[i?0:0,45]],'#fff');txt(i?'#@!':'!!!',0,-6,60,'#e2384a',{borda:0});g.restore()}});
 pilula('O MESMO PRÉDIO',1250,seg(t,32.6,32.9),'#ffd23e','#12101f',60)}
// 9. pergunta final
function fim(t){const u=t-S9;ceu('#0e1238','#2c2f78','#6a4a9a');neveCai(t,60,.6,.7);serra(1300,520,4,'#2e3560',110,'#c8d0e8');pol([[-50,1300],[1130,1300],[1130,1950],[-50,1950]],'#3a4166');torre(540,1310,.6,t);
 const k=mola(seg(u,.05,.45));if(k>0){g.save();g.translate(540,560);g.scale(k,k);txt('VOCÊ MORARIA',0,0,96,'#fff');txt('LÁ?',0,120,150,'#ffd23e');g.restore()}balao(540,1170,mola(seg(t,TC-.05,TC+.35)))}
function quadro(t,n){limpa();treme(t,[.3,26.72,31.0,31.5],()=>{t<S2?abre(t):t<S3?lugar(t):t<S4?andares(t):t<S5?dentro(t):t<S6?inverno(t):t<S7?tunel(t):t<S8?fecha(t):t<S9?vizinho(t):t<TL?fim(t):marcaFM(t,TL)});CORTES.forEach(c=>flash(t,c));vinheta(.42);tituloDuplo(t,['A CIDADE INTEIRA','NUM PRÉDIO SÓ'],TL);legenda(t,LEG);grao(n)}
