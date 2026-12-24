// Uso: node thumb.js THUMBS.js PASTA_SAIDA  -> desenha cada função de THUMBS (objeto T), escrita em coordenadas 1280x720, e salva em 1920x1080 e salva NOME.jpg
const {chromium}=require('playwright'),fs=require('fs'),path=require('path');
const [arq,out]=process.argv.slice(2);(async()=>{const d=__dirname,fonte=fs.readFileSync(path.join(d,'../scripts/fontes/Montserrat-Black.ttf')).toString('base64');
const motor=(fs.readFileSync(path.join(d,'motor.js'),'utf8'));
const html=`<style>@font-face{font-family:M;src:url(data:font/ttf;base64,${fonte})}body{margin:0}</style><canvas id=c width=1920 height=1080></canvas><script>const FORMATO='16x9',PAL=[],NAR=0;\n${motor}\n${fs.readFileSync(arq,'utf8')}</script>`;
const b=await chromium.launch(),p=await b.newPage();p.on('pageerror',e=>{console.error('ERRO',e.message);process.exit(1)});await p.setContent(html);await p.evaluate(()=>document.fonts.load('900 40px M'));
const nomes=await p.evaluate(()=>Object.keys(T));fs.mkdirSync(out,{recursive:true});
for(const n of nomes){const u=await p.evaluate(n=>{g.setTransform(1.5,0,0,1.5,0,0);g.clearRect(0,0,W,H);T[n]();return cv.toDataURL('image/jpeg',.95)},n);fs.writeFileSync(path.join(out,n+'.jpg'),Buffer.from(u.split(',')[1],'base64'));console.log('ok',n)}await b.close()})();
