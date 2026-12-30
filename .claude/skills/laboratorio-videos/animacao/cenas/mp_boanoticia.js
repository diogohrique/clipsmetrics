// NÃO É NA DOR QUE VOCÊ DESCOBRE QUEM FICA (teste da boa notícia). Tempos por âncora (roteiro mp_boanoticia.txt).
const [S2,S3,S4,S5,S6,S7,S8,S9,S10,TC,TL]=ancoras(['>ainda','Num','prática','Então','Pesquisadores','>notícia','>tudo','>relação','>outros','Comenta','segue']);
const [aDif,aTeste,aCerto,aQuase,aMetade,aSaber,aRel,aAcont,aBoa,aQueBom,aAponte,aVibre,aUltimo,aFort,aRep1,aRep2]=ancoras(['difícil','teste','certo','quase','metade','saber','relações','acontece','boa','>diga','aponte','vibre','último','fortalece','repara','repara']);
const DUR=Math.max(NAR+.6,TL+4.1), CORTES=[S2,S3,S4,S5,S6,S7,S8,S9,S10,TL];
const PELE=['#8a5636','#c48657','#a9693f','#e0b08a'];
// pessoa com rosto: humor 1 sorri, 0 neutro, -1 fechado; br 1 = braços pra cima vibrando; cel 1 = olhando o celular
function pessoa(x,y,e,c,s,humor,t,br=0,cel=0,cab='#2b2440'){const p=PELE[s%4],pu=br?Math.abs(Math.sin(t*8+s))*14:0;g.save();g.translate(x,y-pu*e);g.scale(e,e);g.lineCap='round';
 g.strokeStyle='#22203c';g.lineWidth=14;g.beginPath();g.moveTo(-12,-40);g.lineTo(-14,0);g.moveTo(12,-40);g.lineTo(14,0);g.stroke();
 ret(-32,-118,64,84,22,c);g.strokeStyle=c;g.lineWidth=14;g.beginPath();
 if(br){const w=Math.sin(t*10+s)*10;g.moveTo(-26,-106);g.lineTo(-58,-170+w);g.moveTo(26,-106);g.lineTo(58,-170-w)}else if(cel){g.moveTo(-26,-104);g.lineTo(-30,-50);g.moveTo(26,-104);g.lineTo(30,-82);g.lineTo(4,-96)}else{g.moveTo(-26,-104);g.lineTo(-34,-50);g.moveTo(26,-104);g.lineTo(34,-50)}g.stroke();
 if(cel){ret(-14,-120,24,38,5,'#12101f');ret(-11,-116,18,28,3,'#7fd0ff')}
 circ(0,-148,30,p);g.beginPath();g.arc(0,-153,32,Math.PI,0);g.fillStyle=cab;g.fill();
 const oy=cel?-142:-150;circ(-10,oy,3.6,'#12101f');circ(10,oy,3.6,'#12101f');
 g.strokeStyle='#12101f';g.lineWidth=3.5;g.beginPath();if(humor>0)g.arc(0,-140,10,.15*Math.PI,.85*Math.PI);else if(humor<0){g.arc(0,-126,9,1.2*Math.PI,1.8*Math.PI);g.moveTo(-16,-160);g.lineTo(-5,-156);g.moveTo(16,-160);g.lineTo(5,-156)}else{g.moveTo(-7,-134);g.lineTo(7,-134)}g.stroke();
 if(br){g.beginPath();g.arc(0,-138,9,0,Math.PI);g.fillStyle='#12101f';g.fill()}g.restore()}
function predios(base,c,s,alt=380,jan='#ffcf5c'){for(let i=0;i<11;i++){const h=alt*(.5+rnd(i+s)*.6),x=i*104-20;ret(x,base-h,98,h,4,cor(c,'#000000',rnd(i+s+3)*.25));for(let j=0;j<Math.floor(h/80);j++)for(const q of[18,58])if(rnd(i*9+j+q+s)>.45)ret(x+q,base-h+24+j*80,22,32,3,jan)}}
function chao(y,c){ret(-50,y,W+100,H-y+50,0,c);ret(-50,y,W+100,14,0,cor(c,'#ffffff',.15))}
function confete(t,x,y,n,k=1){for(let i=0;i<n;i++){const q=passa(t*.6+rnd(i),1),a=rnd(i+4)*6.28;g.save();g.globalAlpha=k*(1-q);g.translate(x+Math.cos(a)*q*380,y-200*q+q*q*600*rnd(i+2)+Math.sin(a)*120*q);g.rotate(t*5+i);ret(-9,-5,18,10,2,['#ffd23e','#ff5b7a','#3fe0a0','#59c8ff','#ff8fb1'][i%5]);g.restore()}}
function seta(x1,y1,x2,y2,c,duplo,k,lw=16){if(k<=0)return;const a=Math.atan2(y2-y1,x2-x1),xe=mix(x1,x2,k),ye=mix(y1,y2,k);g.strokeStyle=c;g.lineWidth=lw;g.lineCap='round';g.beginPath();g.moveTo(x1,y1);g.lineTo(xe,ye);g.stroke();
 const cab=(x,y,b)=>pol([[x,y],[x-Math.cos(b-.5)*lw*2.6,y-Math.sin(b-.5)*lw*2.6],[x-Math.cos(b+.5)*lw*2.6,y-Math.sin(b+.5)*lw*2.6]],c);cab(xe,ye,a);if(duplo&&k>=1)cab(x1,y1,a+Math.PI)}
function cartao(y,k,cf,tx,cl,fn){if(k<=0)return;g.save();g.translate(mix(-700,0,sai(lim(k))),y);ret(80,-125,920,250,40,'#12101f');ret(90,-115,900,230,34,cf);g.save();g.beginPath();g.roundRect(90,-115,900,230,34);g.clip();fn();g.restore();txt(tx,640,4,58,cl,{borda:0});g.restore()}
// 1) chuva: o amigo segura o guarda-chuva
function abre(t){ceu('#1c2236','#3a4560','#55607a');predios(1160,'#2a3048',1,420,'#ffcf5c');chao(1160,'#2c3044');
 for(let i=0;i<4;i++)brilho(150+i*260,1170,90,'#ffcf5c',.18);
 const x=540;pessoa(x-90,1300,2.3,'#5b7bd5',1,-1,t);pessoa(x+110,1300,2.3,'#e2574c',2,1,t);
 g.save();g.translate(x+40,1300-2.3*175);g.strokeStyle='#22203c';g.lineWidth=12;g.beginPath();g.moveTo(40,-40);g.lineTo(30,90);g.stroke();g.beginPath();g.arc(0,-40,230,Math.PI,0);g.fillStyle='#ff8fb1';g.fill();for(let i=0;i<4;i++){g.beginPath();g.arc(-172+i*115,-40,57,Math.PI,0);g.fillStyle='#2c3044';g.fill()}g.restore();
 g.globalAlpha=.45;g.strokeStyle='#b8c6e8';g.lineWidth=3;for(let i=0;i<110;i++){const xx=passa(rnd(i)*W-t*200,W),yy=passa(rnd(i+9)*H+t*1400,H);if(Math.abs(xx-580)<250&&yy>600&&yy<1300)continue;g.beginPath();g.moveTo(xx,yy);g.lineTo(xx-10,yy+44);g.stroke()}g.globalAlpha=1;
 pilula('NA HORA DIFÍCIL',440,seg(t,aDif,aDif+.3),'#ff8fb1','#12101f',54);carimbo('MAS E NA HORA BOA?',CX,555,seg(t,aTeste,aTeste+.3),'#ffd23e',58,-.05)}
// 2) sol: deu tudo certo, troféu
function trofeu(x,y,e,k=1){g.save();g.translate(x,y);g.scale(e*k,e*k);ret(-40,-30,80,30,6,'#3a2f55');pol([[-20,-30],[20,-30],[10,-110],[-10,-110]],'#f2c14e');g.beginPath();g.arc(0,-150,60,0,Math.PI);g.fillStyle='#f2c14e';g.fill();g.strokeStyle='#f2c14e';g.lineWidth=10;for(const s of[-1,1]){g.beginPath();g.arc(s*62,-130,24,0,7);g.stroke()}g.restore();brilho(x,y-120*e,220*e,'#ffd23e',.45*k)}
function sol(t){ceu('#ff9a4a','#ffd07a','#ffe9b8');g.save();g.translate(540,640);g.rotate(t*.3);for(let i=0;i<16;i++){g.rotate(Math.PI/8);pol([[-30,200],[30,200],[0,520]],'rgba(255,240,180,.35)')}g.restore();circ(540,640,170,'#fff1a8');brilho(540,640,420,'#ffd23e',.5);
 predios(1220,'#d8845a',5,300,'#fff1c8');chao(1220,'#c86a4a');const k=mola(seg(t,S2+.15,S2+.6));pessoa(540,1320,2.6,'#3fa7a0',3,1,t,1);trofeu(540,1320-2.6*215,1.1,k);confete(t,540,880,40,seg(t,S2,S2+.3));
 pilula('QUANDO DÁ TUDO CERTO',430,seg(t,aCerto,aCerto+.3),'#12101f','#ffd23e',50)}
// 3) gráfico: quase todos acham que é recíproco
function grafico(t){ceu('#fbe3c8','#f4c49a');g.strokeStyle='rgba(120,70,40,.12)';g.lineWidth=3;for(let x=0;x<W;x+=90){g.beginPath();g.moveTo(x,0);g.lineTo(x,H);g.stroke()}for(let y=0;y<H;y+=90){g.beginPath();g.moveTo(0,y);g.lineTo(W,y);g.stroke()}
 chao(1240,'#d9915e');pessoa(220,1240,2.2,'#e2574c',0,1,t);pessoa(860,1240,2.2,'#5b7bd5',3,1,t);
 const k=sai(seg(t,S3+.3,S3+1));seta(320,880,760,880,'#2fae60',1,k);if(k>=1)seta(760,960,320,960,'#2fae60',0,1);
 numero(t,'ACHAM QUE É RECÍPROCO','94%','','',aQuase,aQuase+.01,S4);coracao(540,1080,60,'#ff5b7a',mola(seg(t,aQuase+.4,aQuase+.8)))}
// 4) na prática: só metade é de mão dupla
function pratica(t){ceu('#3a1a2e','#6a3040');const P=[[700,1],[870,0],[1040,1],[1210,0]];P.forEach(([y,d],i)=>{const q=seg(t,S4+.2+i*.25,S4+.6+i*.25);if(q<=0)return;g.globalAlpha=q;ret(70,y-80,940,150,30,'rgba(255,255,255,.07)');pessoa(200,y+60,.85,'#e2574c',i,d?1:0,t);pessoa(880,y+60,.85,'#5b7bd5',i+1,d?1:0,t);
  seta(290,y-20,790,y-20,d?'#3fe0a0':'#ff5b7a',d,sai(seg(t,S4+.4+i*.25,S4+.9+i*.25)),12);g.globalAlpha=1;
  const m=seg(t,aMetade+.2,aMetade+.5);if(m>0)txt(d?'MÃO DUPLA':'MÃO ÚNICA',540,y+40,34,d?'#3fe0a0':'#ff8fb1',{a:m,borda:8})});
 carimbo('SÓ METADE É DE MÃO DUPLA',CX,500,seg(t,aMetade,aMetade+.3),'#ffd23e',52,-.06)}
// 5) como saber? lupa sobre as duas pessoas na rua
function pergunta(t){ceu('#2a1a3a','#c86a5a','#f0a070');predios(1200,'#6a3a4a',8,340,'#ffcf5c');chao(1200,'#4a2a3a');pessoa(400,1280,2.2,'#d56fa0',1,0,t);pessoa(680,1280,2.2,'#7ab55c',2,0,t);
 const k=mola(seg(t,S5+.1,S5+.5)),x=540+Math.sin(t*2.4)*90;g.save();g.translate(x,860);g.scale(k,k);g.strokeStyle='#ffd23e';g.lineWidth=26;g.beginPath();g.arc(0,0,130,0,7);g.stroke();g.fillStyle='rgba(255,255,255,.15)';g.fill();g.lineCap='round';g.lineWidth=34;g.beginPath();g.moveTo(92,92);g.lineTo(190,190);g.stroke();txt('?',0,6,150,'#fff');g.restore();
 pilula('COMO SABER?',520,seg(t,aSaber,aSaber+.3),'#ffd23e','#12101f',60)}
// 6) a boa notícia contada no celular
function noticia(t){ceu('#ffb37a','#ff8fb1');for(let i=0;i<7;i++)circ(rnd(i)*W,300+rnd(i+3)*1200,60+rnd(i+6)*90,'rgba(255,255,255,.12)');
 pilula('ESTUDOS SOBRE RELAÇÕES PRÓXIMAS',398,seg(t,aRel,aRel+.3),'#12101f','#fff',40);
 const e=mix(.7,1.08,sai(seg(t,S6,S6+.6))),k=.5*seg(t,aAcont,aAcont+.3)+.5*seg(t,aBoa,aBoa+.3);celular(540,880,e,['>OI! ADIVINHA...','>BOA NOTÍCIA!'],t,k);
 const b=seg(t,aBoa,aBoa+.4);if(b>0){for(let i=0;i<10;i++){const a=i*.628+t,r=mix(250,420,b);g.save();g.globalAlpha=1-b*.3;g.translate(540+Math.cos(a)*r,880+Math.sin(a)*r*1.1);g.rotate(t*3);pol([[0,-26],[8,-8],[26,0],[8,8],[0,26],[-8,8],[-26,0],[-8,-8]],'#ffd23e');g.restore()}brilho(540,880,500,'#fff1a8',.35*b)}}
// 7) três reações, cada cartão entra na palavra falada
function reacoes(t){ceu('#2a1a3a','#7a3a5a');
 cartao(560,seg(t,aQueBom,aQueBom+.35),'#d8d4e0','QUE BOM...','#4a4a5a',()=>pessoa(210,200,1.55,'#8a93a8',0,0,t,0,1));
 cartao(860,seg(t,aAponte,aAponte+.35),'#ffb0b0','MAS E O RISCO?','#8a1a2a',()=>{pessoa(210,200,1.55,'#6a5a78',1,-1,t);txt('!',300,-40,70,'#e2384a',{borda:0})});
 const v=seg(t,aVibre,aVibre+.35);cartao(1160,v,'#ffe27a','ME CONTA TUDO!','#12101f',()=>{pessoa(210,210,1.55,'#2fae60',2,1,t,1);confete(t,600,40,30,v)})}
// 8) o terceiro cartão cresce: elo entre as duas pessoas
function fortalece(t){const k=sai(seg(t,S8,S8+.7));ceu('#ffd27a','#ff8fb1');for(let i=0;i<5;i++)arvoreB(80+i*240,1250,1.1,i,t,'#5aa86a');chao(1250,'#c8846a');
 pessoa(320,1290,2.4,'#2fae60',2,1,t,1);pessoa(760,1290,2.4,'#ff8f5a',3,1,t);
 const p=1+.08*Math.sin(t*6);coracao(540,820,mix(60,150,k)*p,'#ff3d6e',1);
 g.strokeStyle='#e2384a';g.lineWidth=12;const e=seg(t,aFort,aFort+.4);if(e>0){g.globalAlpha=e;g.lineWidth=16;for(const s of[-1,1]){g.beginPath();g.ellipse(540+s*38,1060,62,38,0,0,7);g.stroke()}g.globalAlpha=1}
 confete(t,540,700,24,k);pilula('ME CONTA TUDO!',520,seg(t,S8,S8+.3)*(1-seg(t,aFort-.2,aFort)),'#ffe27a','#12101f',50);
 carimbo('FORTALECE A RELAÇÃO',CX,520,seg(t,aFort,aFort+.3),'#e2384a',64,-.06)}
// 9) espelho: e você, comemora a vitória dos outros?
function espelho(t){ceu('#3a2a4a','#6a4a6a');for(let x=0;x<W;x+=120)ret(x,0,60,H,0,'rgba(255,255,255,.03)');ret(0,1250,W,700,0,'#5a3a3a');ret(150,1180,780,80,10,'#8a5a3a');
 g.save();g.beginPath();g.ellipse(540,820,300,380,0,0,7);g.fillStyle='#c8a050';g.fill();g.beginPath();g.ellipse(540,820,265,345,0,0,7);g.fillStyle='#b8d8e8';g.fill();g.clip();ceu('#d8eef8','#9ac0d8');pessoa(540,1220,2.4,'#d56fa0',1,0,t);pol([[300,500],[380,500],[200,1100],[120,1100]],'rgba(255,255,255,.3)');g.restore();
 pilula('REPARA EM QUEM COMEMORA',440,seg(t,aRep1,aRep1+.3)*(1-seg(t,aRep2-.2,aRep2)),'#ffd23e','#12101f',44);
 const q=mola(seg(t,aRep2,aRep2+.4));if(q>0){g.save();g.translate(540,900);g.scale(q,q);ret(-440,-150,880,300,40,'rgba(18,16,31,.88)');txt('E VOCÊ, COMEMORA',0,-75,56,'#fff',{borda:0});txt('A VITÓRIA',0,0,60,'#ffd23e',{borda:0});txt('DOS OUTROS?',0,75,60,'#ffd23e',{borda:0});g.restore()}}
// 10) pergunta final
function fim(t){ceu('#2a0d1a','#7a2a4a','#ff8f6a');predios(1250,'#4a1a2a',11,300,'#ffcf5c');chao(1250,'#3a1a2a');
 for(let i=0;i<5;i++)pessoa(160+i*190,1300,1.4,['#e2574c','#f2b134','#3fa7a0','#5b7bd5','#d56fa0'][i],i,1,t,1);confete(t,540,900,40,1);
 const k=mola(seg(t,S10+.05,S10+.45));if(k>0){g.save();g.translate(540,520);g.scale(k,k);txt('QUEM VIBROU',0,0,100,'#fff');txt('COM VOCÊ?',0,120,110,'#ffd23e');g.restore()}balao(540,840,mola(seg(t,TC-.05,TC+.35)))}
function quadro(t,n){limpa();treme(t,[.3,S2,aMetade,aVibre,aFort],()=>{t<S2?abre(t):t<S3?sol(t):t<S4?grafico(t):t<S5?pratica(t):t<S6?pergunta(t):t<S7?noticia(t):t<S8?reacoes(t):t<S9?fortalece(t):t<S10?espelho(t):t<TL?fim(t):marcaCanal(t,TL,'MENTE PRÓSPERA','#ff8fb1','#2a0d1a',icMP)});CORTES.forEach(c=>flash(t,c));vinheta(.5);tituloDuplo(t,['NÃO É NA DOR QUE VOCÊ','DESCOBRE QUEM FICA'],TL);legenda(t,LEG);grao(n)}
