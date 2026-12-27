// node rendu.js images 1.5 5 8   -> images fixes   |   node rendu.js 0 4  -> partie 0 sur 4 de la vidéo à 60 images/s
const {chromium}=require('playwright'),fs=require('fs'),http=require('http'),path=require('path');const a=process.argv.slice(2),T={'.html':'text/html','.json':'application/json','.png':'image/png'};
const s=http.createServer((q,r)=>fs.readFile(path.join(__dirname,path.basename(q.url)),(e,d)=>{r.writeHead(e?404:200,{'content-type':T[path.extname(q.url)]||'x/y'});r.end(d)})).listen(0,async()=>{
const b=await chromium.launch(),p=await b.newPage({viewport:{width:1080,height:1920}});p.on('pageerror',e=>{console.error(e.message);process.exitCode=1});await p.goto(`http://localhost:${s.address().port}/film.html`);const D=await p.evaluate(()=>init());
const go=async(t,o)=>{await p.evaluate(t=>draw(t),t);await p.screenshot({path:o,type:'jpeg',quality:94})};
if(a[0]=='images')for(const t of a.slice(1))await go(+t,path.join(__dirname,`fixe-${t}.jpg`));else{const [i,n]=[+a[0],+a[1]||1],N=Math.round(D*60),d=path.join(__dirname,'images');fs.mkdirSync(d,{recursive:true});for(let k=Math.floor(N*i/n);k<Math.floor(N*(i+1)/n);k++)await go(k/60,path.join(d,String(k).padStart(5,'0')+'.jpg'))}
await b.close();s.close()});
