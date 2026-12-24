//@formato 16x9
// Cena de teste do formato deitado: usa a narração do longo do Minecraft só nos primeiros segundos.
const [S1,S2,TL]=ancoras(['chamava','maio','sete']);const DUR=TL+4.1;
function a(t){neon(t);for(let i=0;i<9;i++)ret(260+i*160,700-(i*40),140,140,10,['#5aa83a','#8a5a36','#3a6fd8'][i%3]);numero(t,'A MICROSOFT PAGOU',2.5,'US$ ',' BI',5.7,6.7,S1,0,.1);pilula('2009',500,seg(t,.3,.6),'#12101f','#fff',60,300)}
function b(t){neon(t,'#0a1a2a','#1a2a4a');pilula('MARKUS "NOTCH" PERSSON',300,seg(t,S1,S1+.3),'#ffd23e','#12101f',50);carimbo('NAS HORAS VAGAS',1500,620,seg(t,S1+3,S1+3.3),'#e2384a',70);gente(400,800,2,3,t)}
function c(t){ceu('#2a2a3a','#14141e');placa(t,1,'CAVE GAME',S2,S2+.5,TL);fita(860,.04,t,'MODO HYPE');balao(1500,500,mola(seg(t,S2+2,S2+2.4)))}
function quadro(t,n){limpa();treme(t,[.3],()=>{t<S1?a(t):t<S2?b(t):t<TL?c(t):marcaCanal(t,TL,'MODO HYPE','#7c4dff','#140a2a',icMH)});[S1,S2,TL].forEach(x=>flash(t,x));vinheta(.45);tituloDuplo(t,['DE 7 CÓPIAS POR DIA','A 300 MILHÕES'],TL);legenda(t,LEG);grao(n)}
