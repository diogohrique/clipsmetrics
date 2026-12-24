// Formato deitado (1920x1080): pôr a linha //@formato 16x9 no topo da cena.
// Uso: node animar.js CENA.js NARRACAO.wav PALAVRAS.json INICIO SAIDA.mp4 [--quadros 1,2.5,6] [--audio MIX.wav]
const {chromium}=require('playwright'),fs=require('fs'),path=require('path'),{spawnSync}=require('child_process');
const [cena,nar,pal,ini0,saida]=process.argv.slice(2),op=k=>{const i=process.argv.indexOf(k);return i<0?null:process.argv[i+1]},FPS=30,ini=+ini0;
const _fx=cena.replace(/\.js$/,'.corrige.json'),FIX=fs.existsSync(_fx)?JSON.parse(fs.readFileSync(_fx)):{}; // correções de legenda só desta cena
(async()=>{const d=__dirname,fonte=fs.readFileSync(path.join(d,'../scripts/fontes/Montserrat-Black.ttf')).toString('base64');
let ws=[];for(const s of JSON.parse(fs.readFileSync(pal)))for(const w of s.words){if((/^[.,]\d/.test(w.w)||/^-[^\s\d]/.test(w.w))&&ws.length){ws.at(-1).w+=w.w;ws.at(-1).e=w.e}else ws.push({...w,w:FIX[w.w]||w.w})}
const deitado=/^\/\/@formato 16x9\s*$/m.test(fs.readFileSync(cena,'utf8'));
const html=`<style>@font-face{font-family:M;src:url(data:font/ttf;base64,${fonte})}body{margin:0}</style><canvas id=c width=${deitado?1920:1080} height=${deitado?1080:1920}></canvas><script>const FORMATO='${deitado?'16x9':'9x16'}';const PAL=${JSON.stringify(ws.map(w=>({w:w.w,s:w.s-ini,e:w.e-ini})))},NAR=${+(spawnSync('ffprobe',['-v','error','-show_entries','format=duration','-of','csv=p=0',nar]).stdout+'').trim()-ini};
${fs.readFileSync(path.join(d,'motor.js'))}\n${fs.readFileSync(cena,'utf8').replace(/^\/\/@inclui (\S+) como (\S+)$/gm,(_,f,n)=>`const ${n}=(()=>{${fs.readFileSync(path.join(path.dirname(cena),f),'utf8')};return{cena,DUR}})();`).replace(/^\/\/@imagem (\S+) (\S+)$/gm,(_,n,f)=>`const ${n}=new Image();${n}.src='data:image/jpeg;base64,${fs.readFileSync(path.join(path.dirname(cena),f)).toString('base64')}';IMGS.push(${n});`)}</script>`;
const b=await chromium.launch(),N=4,ps=await Promise.all([...Array(N)].map(async()=>{const p=await b.newPage();p.on('pageerror',e=>{console.error('ERRO',e.message);process.exit(1)});await p.setContent(html);await p.evaluate(()=>Promise.all([document.fonts.load('900 40px M'),...IMGS.map(i=>i.decode())]));return p}));
const DUR=await ps[0].evaluate(()=>DUR);ws=ws.filter(w=>w.s>=ini-.05&&w.s<ini+DUR).map(w=>({w:w.w,s:w.s-ini,e:w.e-ini}));if(ws[0]&&ws[0].w=='e')ws.shift();
for(const p of ps)await p.evaluate(w=>{LEG=blocos(w)},ws);
const tmp=saida+'_q';fs.rmSync(tmp,{recursive:true,force:true});fs.mkdirSync(tmp,{recursive:true});
const lista=op('--quadros')?op('--quadros').split(',').map(x=>Math.round(+x*FPS)):[...Array(Math.round(DUR*FPS)).keys()];let k=0;
await Promise.all(ps.map(async p=>{while(k<lista.length){const j=k++,n=lista[j],u=await p.evaluate(n=>{quadro(n/30,n);return cv.toDataURL('image/jpeg',.94)},n);fs.writeFileSync(`${tmp}/${String(j).padStart(5,'0')}.jpg`,Buffer.from(u.split(',')[1],'base64'))}}));await b.close();
if(op('--quadros'))return console.log('quadros em',tmp);
const au=op('--audio')?['-i',op('--audio')]:['-ss',ini,'-i',nar],r=spawnSync('ffmpeg',['-nostdin','-y','-loglevel','error','-framerate',FPS,'-i',`${tmp}/%05d.jpg`,...au,'-t',DUR,'-c:v','libx264','-preset','fast','-crf','23','-maxrate','14M','-bufsize','28M','-pix_fmt','yuv420p','-c:a','aac','-b:a','192k','-movflags','+faststart',saida],{stdio:'inherit'});
if(!r.status)fs.rmSync(tmp,{recursive:true});console.log('ok',saida,r.status)})();
