// Vídeo de 13 s do esboço de um negócio no telemóvel (720x1280, sem som), para juntar à mensagem.
// Uso, na raiz do repositório: node _modelo/reels/esboco.js <slug> [<slug> ...]   ->  <slug>/<slug>-tm.mp4
const {chromium}=require('playwright'),fs=require('fs'),path=require('path'),http=require('http'),os=require('os'),{execFileSync}=require('child_process');
const RAIZ=path.resolve(__dirname,'../..'),FPS=30,N=13*FPS;
const esc=s=>s.replace(/&/g,'&amp;').replace(/</g,'&lt;');
const palco=(slug,nome,credito)=>`<!doctype html><meta charset=utf8><style>*{box-sizing:border-box;margin:0}body{width:540px;height:960px;background:radial-gradient(circle at 60% 20%,#2d4a3b,#16281f);color:#fbf8f0;overflow:hidden;position:relative;text-align:center}
h1{position:absolute;top:42px;left:20px;right:20px;font:600 ${nome.length>34?22:nome.length>22?28:34}px Georgia,serif}.sub{position:absolute;top:90px;width:100%;font:18px sans-serif;color:#e9b15b}
.tel{position:absolute;left:92px;top:130px;width:356px;height:742px;border-radius:44px;background:#0b0d0c;padding:11px;box-shadow:0 24px 60px #0008}.ecra{width:334px;height:720px;border-radius:34px;overflow:hidden;position:relative;background:#fff}
.pag{position:relative;height:677px;overflow:hidden}iframe{border:0;display:block;width:390px;height:791px;transform:scale(.8564);transform-origin:0 0}.dedo{position:absolute;width:52px;height:52px;border-radius:50%;background:#e9b15b88;border:3px solid #e9b15b;opacity:0;transform:translate(-50%,-50%)}
.pe{position:absolute;top:888px;left:20px;right:20px;font:15px/1.4 sans-serif;color:#d9dccf}.cr{font-size:11px;color:#b9c0b2}</style>
<h1>${esc(nome)}</h1><div class=sub>Esboço de site, no telemóvel</div><div class=tel><div class=ecra><div class=barra></div><div class=pag><iframe src="/${slug}/"></iframe><div class=dedo></div></div></div></div>
<div class=pe>Fotografias ilustrativas · Postigo Digital<div class=cr>${credito}</div></div>`;
const tipos={'.html':'text/html; charset=utf-8','.jpg':'image/jpeg','.png':'image/png','.webp':'image/webp'};
const cur=x=>x<0?0:x>1?1:x*x*(3-2*x);
(async()=>{
 const srv=http.createServer((q,r)=>{const u=new URL(q.url,'http://x');if(u.pathname==='/_palco'){const s=u.searchParams.get('s'),d=JSON.parse(fs.readFileSync(`${RAIZ}/_modelo/${s}.json`));
   const cr=(d.creditos||[]).map(c=>`${c.autor} (${c.licenca})`).filter((x,i,a)=>a.indexOf(x)===i).join(', ');
   r.setHeader('content-type',tipos['.html']);return r.end(palco(s,d.marca||d.nome,cr?'Wikimedia Commons: '+esc(cr):''))}
  let f=path.join(RAIZ,decodeURIComponent(u.pathname));if(f.endsWith('/'))f+='index.html';fs.readFile(f,(e,b)=>{if(e){r.statusCode=404;return r.end()}r.setHeader('content-type',tipos[path.extname(f)]||'application/octet-stream');r.end(b)})}).listen(0);
 const base=`http://localhost:${srv.address().port}`,b=await chromium.launch();
 for(const slug of process.argv.slice(2)){
  const p=await b.newPage({viewport:{width:540,height:960},deviceScaleFactor:4/3});await p.route(/cloudflareinsights/,r=>r.abort());
  await p.goto(`${base}/_palco?s=${slug}`,{waitUntil:'load'});await p.waitForTimeout(500);const f=p.frames()[1];
  await p.addScriptTag({path:path.join(RAIZ,'_modelo/moldura.js')});
  const y=await f.evaluate(async()=>{const s=document.createElement('style');s.textContent='*{scroll-behavior:auto!important;transition:none!important}*:not(.mexe *){animation:none!important}::-webkit-scrollbar{display:none}';document.head.append(s);
   document.querySelectorAll('.rv').forEach(e=>e.classList.add('vis'));await document.fonts.ready;
   const top=e=>e.getBoundingClientRect().top,secs=[...document.querySelectorAll('.hero ~ section')],ch=document.querySelector('.chega'),sec=ch.closest('section');
   // botão do formulário: o último .btn.p antes do bloco "Assim chega"
   const bt=[...document.querySelectorAll('section .btn.p')].filter(e=>e.compareDocumentPosition(ch)&4&&!ch.contains(e)).pop(),r=bt.getBoundingClientRect();
   return{um:top(secs[0]||sec)-70,sec:top(sec)-70,bt:r.top+r.height/2,bx:r.left+r.width/2,ch:top(ch),chf:ch.getBoundingClientRect().bottom}});
  const mexe=await f.evaluate(()=>!!document.querySelector('.mexe'));const s1=y.um,s3=Math.max(y.bt-560,Math.min(y.sec,y.bt-200)),s2=Math.max(s1,Math.min(s1+520,s3-250)),s4=Math.max(s3,y.chf-560);
  const seg=(t,a,c)=>cur((t-a)/(c-a)),dir=fs.mkdtempSync(path.join(os.tmpdir(),'esb-'));let ant='',ult;
  for(let i=0;i<N;i++){const t=i/FPS,s=Math.round((s1*seg(t,1.5,2.9)+(s2-s1)*seg(t,3.8,5.2)+(s3-s2)*seg(t,6,7.2)+(s4-s3)*seg(t,9.3,10.5))*2)/2;
   const k=t-8.5,o=k<0||k>.6?0:Math.sin(k/.6*Math.PI),ch=`${s}|${o}|${mexe&&s<700?i:0}`,fi=`${dir}/${String(i).padStart(4,'0')}.jpg`;
   if(ch===ant){fs.linkSync(ult,fi);continue}ant=ch;ult=fi;
   await f.evaluate(([v,t])=>new Promise(r=>{document.getAnimations().forEach(a=>{a.pause();a.currentTime=t});scrollTo(0,v);requestAnimationFrame(()=>requestAnimationFrame(r))}),[s,t*1000]);
   await p.evaluate(([o,x,yy])=>{const d=document.querySelector('.dedo'),c=MOLDURA.corTopo(document.querySelector('iframe').contentDocument),h=document.querySelector('.barra');if(h.dataset.c!=c){h.dataset.c=c;h.innerHTML=MOLDURA.barra(c)}d.style.cssText=`opacity:${o};left:${x}px;top:${yy}px`},[o,y.bx*.8564,(y.bt-s3)*.8564]);
   await p.screenshot({path:fi,type:'jpeg',quality:92})}
  await p.close();
  execFileSync('ffmpeg',['-loglevel','error','-y','-framerate',FPS,'-i',`${dir}/%04d.jpg`,'-vf','scale=out_range=tv,format=yuv420p','-c:v','libx264','-preset','fast','-crf','23','-movflags','+faststart',`${RAIZ}/${slug}/${slug}-tm.mp4`]);
  fs.rmSync(dir,{recursive:true});console.log('ok',slug,JSON.stringify(y))}
 await b.close();srv.close()})();
