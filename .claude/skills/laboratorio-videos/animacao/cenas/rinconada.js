// Piloto: La Rinconada. t=0 equivale a 34,9 s da narração.
const DUR=15.8, C2=7.3, C3=10.2, TOPO=4250;
const estrada=[];for(let i=1,y=-550;y<=TOPO;i++,y+=400)estrada.push([i%2?865:215,Math.min(y,TOPO)]);
function naEstrada(wy){for(let i=1;i<estrada.length;i++)if(wy<=estrada[i][1]){const a=estrada[i-1],b=estrada[i],k=(wy-a[1])/(b[1]-a[1]);return{x:mix(a[0],b[0],k),d:Math.sign(b[0]-a[0]),ang:Math.atan2(b[1]-a[1],Math.abs(b[0]-a[0]))}}return{x:estrada.at(-1)[0],d:1,ang:0}}
function caminhao(x,y,d,a,t){g.save();g.translate(x,y+Math.sin(t*38)*2);g.scale(d,1);g.rotate(-a);ret(-74,-62,92,46,5,'#d9493a');ret(20,-76,50,60,8,'#f2efe6');ret(38,-68,28,26,4,'#5fb1d6');for(let i=0;i<5;i++)circ(-62+i*17,-64,13,i%2?'#7a5b3a':'#8f6c44');ret(-78,-20,152,10,3,'#2a2540');for(const q of[-48,44]){circ(q,-6,17,'#1b1830');circ(q,-6,7,'#9aa3b8')}brilho(82,-30,130,'#ffe9a0',.55);g.restore();
 for(let k=0;k<7;k++){const u=(t*1.6+k/7)%1;g.globalAlpha=.3*(1-u);circ(x-d*(80+u*110),y-8-u*36,10+u*24,'#d8c8bd')}g.globalAlpha=1}
function plano1(t){const k=suave(seg(t,.25,5.95)),wy=mix(420,TOPO,k),cy=mix(-330,TOPO-1010,k),Y=v=>H-(v-cy);
 ceu(cor('#5a6fae','#171a4a',k),cor('#e8a27c','#5b4a94',k),cor('#ffd9a0','#f08f78',k));
 g.save();for(let i=0;i<70;i++){g.globalAlpha=k*(.35+.6*Math.abs(Math.sin(t*2+i)));circ(rnd(i)*W,rnd(i+40)*900,1.5+rnd(i+80)*2.4,'#fff')}g.restore();
 brilho(800,mix(820,1150,k),620,'#ff9a5a',.55);circ(800,mix(820,1150,k),92,'#ffe6b0');
 serra(1240+cy*.09,620,3,cor('#a78bb0','#6a5ca0',k),110,'#f3e9f4');serra(1450+cy*.17,560,8,cor('#7c6a9a','#4b4386',k),95,'#dfdcf2');
 for(let i=0;i<5;i++)nuvem(((rnd(i)*1500+t*22*(1+i%3))%1600)-350,Y(700+i*900)*.62+260,1.1+rnd(i+3)*.7,'#fff',.34);
 // montanha principal
 const esq=v=>-60+Math.max(0,v-3000)*.10+70*ruido(v/210,1),dir=v=>W+60-Math.max(0,v-3000)*.10-70*ruido(v/190,2);
 pol([[330,Y(TOPO)+40],[470,Y(TOPO+520)],[560,Y(TOPO+430)],[690,Y(TOPO+830)],[800,Y(TOPO+560)],[1130,Y(TOPO)+40]],'#453b78');pol([[690,Y(TOPO+830)],[610,Y(TOPO+580)],[665,Y(TOPO+610)],[705,Y(TOPO+520)],[745,Y(TOPO+630)],[782,Y(TOPO+600)]],'#f6f8ff');
 const p=[];for(let v=-900;v<=TOPO;v+=95)p.push([esq(v),Y(v)]);p.push([esq(TOPO),Y(TOPO)],[dir(TOPO),Y(TOPO)]);for(let v=TOPO;v>=-900;v-=95)p.push([dir(v),Y(v)]);
 g.save();pol(p,cor('#7d5648','#4c4378',k));g.clip();
 for(let i=0;i<165;i++){const v=rnd(i+20)*5000-700,y=Y(v);if(y<-260||y>H+260)continue;const x=rnd(i+300)*W,l=90+rnd(i+6)*210,q=v/TOPO;pol([[x,y-l*.75],[x-l*.6,y+l*.45],[x+l*.12,y+l*.3]],rnd(i+2)>.5?'rgba(255,220,190,.10)':'rgba(20,10,50,.20)');if(rnd(i+11)<(q-.42)*1.9)pol([[x,y-l*.42],[x-l*.62,y+l*.08],[x-l*.3,y-l*.04],[x-l*.08,y+l*.16],[x+l*.2,y-l*.03],[x+l*.58,y+l*.1]],'rgba(244,248,255,.92)')}
 g.lineJoin=g.lineCap='round';for(const[c,e,o]of[['rgba(20,12,45,.45)',74,12],['#c79f7c',58,0],['rgba(255,240,215,.5)',4,0]]){g.strokeStyle=c;g.lineWidth=e;g.setLineDash(e==4?[26,26]:[]);g.beginPath();estrada.forEach(([x,v],i)=>i?g.lineTo(x,Y(v)+o):g.moveTo(x,Y(v)+o));g.stroke()}g.setLineDash([]);
 for(let i=0;i<34;i++){const v=rnd(i+900)*2100-600,y=Y(v),x=rnd(i+700)*W;if(y>-50&&y<H+80&&Math.abs(x-naEstrada(Math.max(260,v)).x)>120){for(let j=-2;j<3;j++)pol([[x+j*5,y],[x+j*13,y-34-rnd(i+j)*12],[x+j*5+6,y]],'#c9a24c')}}
 g.restore();
 // marca do Mont Blanc
 const mb=250+(4806-3000)/2100*(TOPO-250),ym=Y(mb),am=seg(t,3.2,3.6)*(1-seg(t,4.75,4.95));if(am>0){g.save();g.globalAlpha=am;g.strokeStyle='#fff';g.lineWidth=5;g.setLineDash([22,18]);g.beginPath();g.moveTo(0,ym);g.lineTo(W,ym);g.stroke();g.setLineDash([]);ret(560,ym-74,480,62,31,'#12101f');txt('TOPO DO MONT BLANC',800,ym-42,34,'#fff',{borda:0});g.restore()}
 // vila
 for(let f=0;f<3;f++)for(let i=0;i<9;i++)casa(-10+i*118+rnd(i+f*9)*40-f*30,Y(TOPO)-100+f*52,[.8,.95,1.12][f],i+f*31,t);
 pol([[-50,Y(TOPO)+6],[W+50,Y(TOPO)+6],[W+50,Y(TOPO)+46],[600,Y(TOPO)+30],[300,Y(TOPO)+58],[-50,Y(TOPO)+34]],'#f4f8ff');
 for(let i=0;i<4;i++){const v=1500+i*760;nuvem(((rnd(i+50)*1400-t*70)%1700+1700)%1700-400,Y(v),1.7,'#fff',.55)}
 const e=naEstrada(wy);caminhao(e.x,Y(wy)+4,e.d,e.ang,t);
 neveCai(t,Math.round(90*seg(k,.55,1)),1,.8);
 // altimetro
 const alt=Math.round((3000+2100*(wy-250)/(TOPO-250))/10)*10,ch=seg(t,5.95,6.35),esc=1+.38*Math.sin(Math.PI*ch)+.12*sai(ch),a=seg(t,2.5,2.8);
 if(a>0){g.save();g.globalAlpha=a;txt('ALTITUDE',540,498,42,'#fff',{borda:12});txt(alt.toLocaleString('de-DE')+' M',540,592,132,ch>0?'#ffd23e':'#fff',{esc});g.restore()}
 if(ch>0&&ch<1)brilho(540,592,760,'#ffd23e',.7*(1-ch));
 // numero 1
 const n=seg(t,.45,.85),f=1-seg(t,2.3,2.55);if(n>0&&f>0)txt('#1',540,650,330,'#ffd23e',{esc:mix(2.6,1,sai(n))*mix(.7,1,f),a:Math.min(n*2,f),rot:-.05});
 const pl=seg(t,1.35,1.65);if(pl>0&&f>0){g.save();g.globalAlpha=pl*f;const q=mix(60,0,sai(pl));ret(190,850+q,700,104,52,'#12101f');txt('LA RINCONADA, PERU',540,904+q,54,'#fff',{borda:0});g.restore()}}
function plano2(t){const u=t-C2,z=1+.05*u;g.save();g.translate(W/2,1000);g.scale(z,z);g.translate(-W/2,-1000);ceu('#0f1540','#2f3d86','#7f9ad0');serra(1010,560,14,'#51609f',120,'#eef3ff');serra(1190,420,21,'#37427f',90,'#dbe5ff');
 for(let f=0;f<3;f++)for(let i=0;i<7;i++)casa(-60+i*180+rnd(i+f*13)*50-u*(4+f*7),1235+f*95,[1.15,1.4,1.7][f],i+f*17+60,t);pol([[-60,1425],[300,1395],[700,1432],[1150,1398],[1150,2100],[-60,2100]],'#dfe9fb');pol([[-60,1560],[400,1500],[1150,1570],[1150,2100],[-60,2100]],'#c3d3f0');g.restore();
 // termometro
 const en=mola(seg(u,.02,.5)),q=suave(seg(u,.35,1.95)),v=mix(18,1.3,q),x=540,y=mix(-900,470,en),tr=q>=1?Math.sin(t*60)*5*(1-seg(u,1.95,2.4)):0;g.save();g.translate(tr,0);
 ret(x-92,y-20,184,660,92,'#12101f');ret(x-78,y-6,156,632,78,'#f6f8ff');ret(x-27,y+40,54,470,27,'#cfd8ea');const h=mix(400,86,q);const cm=cor('#ff4d3d','#3aa0ff',q);ret(x-27,y+500-h,54,h+10,q>.9?20:27,cm);circ(x,y+540,58,cm);circ(x-18,y+520,14,'rgba(255,255,255,.55)');g.strokeStyle='#12101f';for(let i=0;i<9;i++){g.lineWidth=i%2?4:7;g.beginPath();g.moveTo(x+38,y+80+i*48);g.lineTo(x+(i%2?54:66),y+80+i*48);g.stroke()}g.restore();
 const c=seg(u,1.95,2.3);if(u>.3)txt(v.toFixed(1).replace('.',',')+' °C',540,1195,150,cor('#ffffff','#8fd3ff',q),{esc:1+.3*Math.sin(Math.PI*c)});
 neveCai(t,190,1.7,1);const d=g.createRadialGradient(W/2,H/2,520,W/2,H/2,1150);d.addColorStop(0,'rgba(220,240,255,0)');d.addColorStop(1,`rgba(220,240,255,${.6*q})`);g.fillStyle=d;g.fillRect(0,0,W,H)}
function garimpeiro(x,y,e,t,feliz){const c=t*1.25%1,b=feliz?0:c<.55?-1.15*suave(c/.55):-1.15+1.55*sai((c-.55)/.45),bat=!feliz&&c>.86;g.save();g.translate(x,y);g.scale(e,e);
 ret(-58,-150,48,150,12,'#2c3355');ret(12,-150,48,150,12,'#262c4a');ret(-74,-26,72,30,12,'#17142a');ret(6,-26,72,30,12,'#17142a');
 g.save();g.rotate(feliz?0:b*.09);ret(-84,-352,168,226,44,'#c8452f');ret(-84,-262,168,24,0,'#ffd23e');ret(-84,-214,168,14,0,'#f6f1dd');ret(-14,-352,28,226,0,'rgba(20,10,40,.22)');
 ret(-40,-378,80,48,20,'#3f7f86');circ(0,-420,60,'#a9693f');ret(-60,-404,120,40,20,'#3f7f86');circ(20,-428,7,'#1a1428');circ(46,-428,6,'#1a1428');if(feliz){g.strokeStyle='#1a1428';g.lineWidth=6;}
 g.beginPath();g.arc(0,-438,68,Math.PI,0);g.fillStyle='#ffc928';g.fill();ret(-74,-446,166,17,8,'#e5a90f');ret(26,-496,38,34,9,'#e8ecf5');circ(62,-479,13,'#fff7cf');
 g.save();g.translate(30,-318);g.rotate(feliz?-1.15:b);ret(-20,-16,150,42,21,'#a93823');circ(134,5,24,'#a9693f');if(!feliz){g.save();g.translate(134,5);g.rotate(-.95);ret(-10,-34,196,17,8,'#8a5a33');g.beginPath();g.moveTo(166,-108);g.quadraticCurveTo(232,-26,168,62);g.quadraticCurveTo(204,-26,166,-108);g.fillStyle='#c9d2e4';g.fill();g.restore()}else{pol([[112,-26],[150,-48],[186,-22],[180,20],[140,30],[110,8]],'#ffd23e');pol([[150,-48],[186,-22],[152,-12]],'#fff0a8');brilho(148,-8,200,'#ffd23e',.8)}g.restore();
 g.restore();g.restore();return bat}
function plano3(t){const u=t-C3,o=seg(t,13.72,14.05),z=1.02+.02*u;g.save();g.translate(W/2,H/2);g.scale(z,z);g.translate(-W/2,-H/2);
 g.fillStyle='#1c1531';g.fillRect(-100,-100,W+200,H+200);for(let i=0;i<120;i++){const x=rnd(i)*1240-80,y=rnd(i+200)*2000-40,l=80+rnd(i+31)*170;pol([[x,y-l*.6],[x-l*.6,y+l*.35],[x+l*.5,y+l*.4]],['#2a2047','#241a3d','#33274f','#3b2c50'][i%4])}
 for(let i=0;i<26;i++){const x=rnd(i+60)*W,y=300+rnd(i+90)*1300,b=.4+.6*Math.abs(Math.sin(t*2.4+i*1.7));pol([[x,y-11],[x+8,y],[x,y+11],[x-8,y]],'#ffd23e');brilho(x,y,46,'#ffb52e',.35*b)}
 for(const X of[70,950]){ret(X,300,64,1400,6,'#5e3f2a');g.fillStyle='rgba(0,0,0,.25)';g.fillRect(X+42,300,22,1400)}ret(20,430,1040,74,8,'#75502f');ret(20,488,1040,18,4,'#4a301e');
 brilho(540,480,720,'#ffb45a',.55+.04*Math.sin(t*9));pol([[-100,1330],[300,1305],[760,1328],[1200,1300],[1200,2100],[-100,2100]],'#33243a');g.strokeStyle='#76809a';g.lineWidth=11;for(const y of[1560,1612]){g.beginPath();g.moveTo(-50,y);g.lineTo(1150,y);g.stroke()}
 pol([[760,1335],[800,1060],[900,960],[1010,990],[1150,930],[1200,1340]],'#45355a');pol([[800,1060],[900,960],[930,1110],[850,1200]],'#5b4872');
 garimpeiro(425,1335,.8,t,o>0);const c=t*1.25%1;if(!o&&c>.9||(!o&&c<.18)){const q=c>.9?(c-.9):(c+.1);for(let i=0;i<12;i++){const a=-2.6+rnd(i+Math.floor(t*1.25+.1)*7)*2.4,d=q*900*(.4+rnd(i+3));circ(745+Math.cos(a)*d-40,1050+Math.sin(a)*d+q*q*1800,6+rnd(i)*6,i%3?'#ffd23e':'#b7a7c8')}brilho(745,1050,220,'#ffdf8a',.9*(1-q/.28))}
 g.restore();
 // calendario
 const en=mola(seg(u,.15,.6)),X=190,Y=mix(-900,470,en);g.save();g.translate(540,372);g.scale(.74,.74);g.translate(-540,-372);ret(X-26,Y-94,752,664,34,'#12101f');ret(X-12,Y-80,724,636,24,'#f7f3e6');ret(X-12,Y-80,724,92,24,'#c8452f');g.fillStyle='#c8452f';g.fillRect(X-12,Y-30,724,44);txt(o>0?'1 DIA PARA ELE':'30 DIAS SEM SALÁRIO',540,Y-32,52,o>0?'#ffd23e':'#fff',{borda:o>0?10:0});
 const n=30*seg(t,11.05,12.95);for(let i=0;i<30;i++){const cx=X+62+(i%6)*115,cy=Y+72+Math.floor(i/6)*98,k=lim(n-i);ret(cx-46,cy-38,92,78,12,k>0?'#cfc9c0':'#e9e2cf');txt(String(i+1),cx,cy+2,40,k>0?'#8d8794':'#2b2440',{borda:0});if(k>0){g.strokeStyle='#c8452f';g.lineWidth=10;g.lineCap='round';g.beginPath();g.moveTo(cx-28,cy-24);g.lineTo(cx-28+56*lim(k*2),cy-24+48*lim(k*2));if(k>.5){g.moveTo(cx+28,cy-24);g.lineTo(cx+28-56*(k*2-1),cy-24+48*(k*2-1))}g.stroke()}}
 if(o>0){g.fillStyle=`rgba(18,16,31,${.72*o})`;g.fillRect(X-12,Y+14,724,542);const s=mix(2.2,1,sai(o))+.03*Math.sin(t*7),cy=Y+285;brilho(540,cy,560,'#ffd23e',.75);g.save();g.translate(540,cy);g.scale(s,s);g.rotate(-.04);ret(-165,-165,330,330,40,'#12101f');ret(-150,-150,300,300,30,'#ffd23e');txt('1',0,-22,220,'#12101f',{borda:0});txt('DIA',0,102,56,'#12101f',{borda:0});g.restore();for(let i=0;i<34;i++){const q=(t-13.72)*(.55+rnd(i)*.5),a=rnd(i+8)*6.28,d=880*sai(lim(q*.8));if(q<1.3){g.globalAlpha=lim(1.3-q);circ(540+Math.cos(a)*d,cy+Math.sin(a)*d+q*q*220,7+rnd(i+5)*8,'#ffd23e');g.globalAlpha=1}}}g.restore()}
function titulo(t){const L=['A CIDADE DO OURO','ACIMA DAS NUVENS'];L.forEach((s,i)=>{const k=seg(t,.05+i*.13,.4+i*.13);if(k<=0)return;const y=232+i*92;g.font='900 78px M';const w=g.measureText(s).width;const e=mix(1.9,1,sai(k));g.save();g.translate(540,y);g.scale(e,e);g.rotate(-.018);g.globalAlpha=lim(k*2);ret(-w/2-28,-48,w+56,96,16,i?'#ffd23e':'#12101f');txt(s,0,4,78,i?'#12101f':'#fff',{borda:0});g.restore()})}
function cena(t){const im=[.62,5.98,C2+1.95,13.75].reduce((a,q)=>a+(t>=q&&t<q+.35?(1-(t-q)/.35):0),0);g.save();if(im){g.translate(540,960);g.scale(1+.02*im,1+.02*im);g.translate(-540+Math.sin(t*95)*13*im,-960+Math.cos(t*80)*13*im)}
 t<C2?plano1(t):t<C3?plano2(t):plano3(t);g.restore();
 for(const c of[C2,C3])flash(t,c)}
function quadro(t,n){limpa();cena(t);vinheta();titulo(t);legenda(t,LEG);grao(n)}
