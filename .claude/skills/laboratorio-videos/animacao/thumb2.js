// Thumbs profissionais 1920x1080. Uso: node thumb2.js CENA.js PASTA_SAIDA [PASTA_FOTOS]
// CENA.js define T={nome(){...}} e pode usar FOTO['arquivo.jpg'] (imagens da PASTA_FOTOS, padrão fotos_pd/).
const {chromium}=require('playwright'),fs=require('fs'),path=require('path');
const [arq,out,fdir=path.join(__dirname,'fotos_pd')]=process.argv.slice(2);
(async()=>{const fonte=fs.readFileSync(path.join(__dirname,'../scripts/fontes/Montserrat-Black.ttf')).toString('base64');
const fotos={};for(const f of fs.readdirSync(fdir).filter(f=>/\.(jpe?g|png)$/i.test(f)))fotos[f]='data:image/jpeg;base64,'+fs.readFileSync(path.join(fdir,f)).toString('base64');
const lib=`
const W=1920,H=1080,cv=document.getElementById('c'),g=cv.getContext('2d');
const rnd=i=>{const x=Math.sin(i*127.1+311.7)*43758.5453;return x-Math.floor(x)};
function grad(x0,y0,x1,y1,st){const d=g.createLinearGradient(x0,y0,x1,y1);st.forEach(([o,c])=>d.addColorStop(o,c));return d}
function rgrad(x,y,r0,r1,st){const d=g.createRadialGradient(x,y,r0,x,y,r1);st.forEach(([o,c])=>d.addColorStop(o,c));return d}
function fundo(st,ang=1){g.fillStyle=grad(0,0,W*(1-ang)*0,H,st);g.fillRect(0,0,W,H)}
function luz(x,y,r,c,a=1,op='lighter'){g.save();g.globalAlpha=a;g.globalCompositeOperation=op;g.fillStyle=rgrad(x,y,0,r,[[0,c],[1,'rgba(0,0,0,0)']]);g.fillRect(x-r,y-r,2*r,2*r);g.restore()}
function raios(x,y,n,len,c,a){g.save();g.globalCompositeOperation='lighter';g.globalAlpha=a;for(let i=0;i<n;i++){const an=Math.PI*(.15+.7*i/(n-1))+(rnd(i)-.5)*.08,w=.025+rnd(i+9)*.03;g.fillStyle=grad(x,y,x+Math.cos(an)*len,y+Math.sin(an)*len,[[0,c],[1,'rgba(0,0,0,0)']]);g.beginPath();g.moveTo(x,y);g.lineTo(x+Math.cos(an-w)*len,y+Math.sin(an-w)*len);g.lineTo(x+Math.cos(an+w)*len,y+Math.sin(an+w)*len);g.fill()}g.restore()}
function vinheta(a=.75,cx=W*.6,cy=H*.5){g.fillStyle=rgrad(cx,cy,H*.35,W*.85,[[0,'rgba(0,0,0,0)'],[1,'rgba(0,0,0,'+a+')']]);g.fillRect(0,0,W,H)}
function grao(a=.06){const im=g.getImageData(0,0,W,H),d=im.data;for(let i=0;i<d.length;i+=4){const n=(Math.random()-.5)*255*a;d[i]+=n;d[i+1]+=n;d[i+2]+=n}g.putImageData(im,0,0)}
function poeira(n,c,a,area=[0,0,W,H]){g.save();g.globalCompositeOperation='lighter';for(let i=0;i<n;i++){const x=area[0]+rnd(i)*area[2],y=area[1]+rnd(i+77)*area[3],r=1+rnd(i+5)*3.5;g.globalAlpha=a*(.3+rnd(i+3)*.7);g.fillStyle=c;g.beginPath();g.arc(x,y,r,0,7);g.fill()}g.restore()}
function sombra(c='rgba(0,0,0,.6)',b=40,x=0,y=14){g.shadowColor=c;g.shadowBlur=b;g.shadowOffsetX=x;g.shadowOffsetY=y}
function semSombra(){g.shadowColor='transparent';g.shadowBlur=0;g.shadowOffsetX=0;g.shadowOffsetY=0}
// título: linhas [{t,cor,tam}] alinhado à esquerda, com contorno grosso, extrusão e sombra
function titulo(L,x,y,o={}){let yy=y;L.forEach(l=>{const t=l.tam;g.save();g.font='900 '+t+'px M';g.textBaseline='alphabetic';g.lineJoin='round';
 const rot=o.rot||-.025;g.translate(x,yy+t*.82);g.rotate(rot);
 for(let k=Math.round(t*.07);k>0;k--){g.fillStyle=o.ext||'#000';g.fillText(l.t,k*.7,k)}
 sombra('rgba(0,0,0,.7)',50,0,18);g.strokeStyle=o.borda||'#000';g.lineWidth=t*.16;g.strokeText(l.t,0,0);semSombra();
 if(l.grad){g.fillStyle=grad(0,-t*.8,0,0,l.grad)}else g.fillStyle=l.cor||'#fff';g.fillText(l.t,0,0);
 g.globalAlpha=.25;g.fillStyle=grad(0,-t*.8,0,-t*.35,[[0,'#fff'],[1,'rgba(255,255,255,0)']]);g.fillText(l.t,0,0);g.restore();yy+=t*(l.gap||1.0)})}
function etiqueta(s,x,y,t,fundoC,cor='#fff',rot=-.03){g.save();g.font='900 '+t+'px M';const w=g.measureText(s).width;g.translate(x,y);g.rotate(rot);sombra('rgba(0,0,0,.55)',30,0,10);g.fillStyle=fundoC;g.beginPath();g.roundRect(-t*.45,-t*.78,w+t*.9,t*1.5,t*.18);g.fill();semSombra();g.fillStyle=cor;g.textBaseline='middle';g.fillText(s,0,0);g.restore()}
function foto(nome,x,y,w,h,{filtro='',ox=.5,oy=.5,src=null}={}){const im=FOTO[nome];const [X0,Y0,IW,IH]=src||[0,0,im.width,im.height];const r=Math.max(w/IW,h/IH),sw=w/r,sh=h/r;g.save();g.filter=filtro;g.drawImage(im,X0+(IW-sw)*ox,Y0+(IH-sh)*oy,sw,sh,x,y,w,h);g.restore()}
function tingir(c,op='color',a=1){g.save();g.globalCompositeOperation=op;g.globalAlpha=a;g.fillStyle=c;g.fillRect(0,0,W,H);g.restore()}
function marca(txtM,c1){g.save();g.font='900 34px M';const w=g.measureText(txtM).width;g.globalAlpha=.92;g.fillStyle='rgba(0,0,0,.55)';g.beginPath();g.roundRect(W-w-96,H-92,w+56,58,29);g.fill();g.fillStyle=c1;g.beginPath();g.arc(W-w-70,H-63,9,0,7);g.fill();g.fillStyle='#fff';g.textBaseline='middle';g.fillText(txtM,W-w-50,H-61);g.restore()}
`;
const html='<style>@font-face{font-family:M;src:url(data:font/ttf;base64,'+fonte+')}body{margin:0}</style><canvas id=c width=1920 height=1080></canvas><script>'+lib+'\nconst FOTO={};\n'+fs.readFileSync(arq,'utf8')+'</script>';
const b=await chromium.launch(),p=await b.newPage();p.on('pageerror',e=>{console.error('ERRO',e.message);process.exit(1)});await p.setContent(html);
await p.evaluate(async F=>{await document.fonts.load('900 40px M');await Promise.all(Object.entries(F).map(([k,v])=>new Promise(r=>{const i=new Image();i.onload=()=>{FOTO[k]=i;r()};i.src=v})))},fotos);
const nomes=await p.evaluate(()=>Object.keys(T));fs.mkdirSync(out,{recursive:true});
for(const n of nomes){const u=await p.evaluate(n=>{g.setTransform(1,0,0,1,0,0);g.globalAlpha=1;g.globalCompositeOperation='source-over';g.filter='none';g.clearRect(0,0,W,H);T[n]();return cv.toDataURL('image/jpeg',.93)},n);fs.writeFileSync(path.join(out,n+'.jpg'),Buffer.from(u.split(',')[1],'base64'));console.log('ok',n)}await b.close()})();
