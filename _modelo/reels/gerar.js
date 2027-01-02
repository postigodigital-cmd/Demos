#!/usr/bin/env node
/* Vídeos 9:16 das funcionalidades, gravados sobre as páginas exemplo-*.
   node _modelo/reels/gerar.js <roteiro|todos|imagens> [--fotos 1,4.5,9]
   Precisa de playwright e ffmpeg. Saída: ig/dez3/<roteiro>.mp4, ou a pasta do roteiro (/tmp/reels com --fotos). */
const http=require('http'),fs=require('fs'),path=require('path'),{spawn,execFileSync}=require('child_process'),{chromium}=require('playwright');
const RAIZ=path.resolve(__dirname,'../..'),SAIDA=path.join(RAIZ,'ig/dez3'),FPS=30,R=require('./roteiros.js');
const TIPOS={'.html':'text/html; charset=utf-8','.js':'text/javascript','.css':'text/css','.svg':'image/svg+xml','.jpg':'image/jpeg','.png':'image/png','.woff2':'font/woff2'};
const srv=http.createServer((q,r)=>{let p=path.join(RAIZ,decodeURIComponent(new URL(q.url,'http://x').pathname));
  if(!p.startsWith(RAIZ)){r.writeHead(403);return r.end()}
  if(p.endsWith('/'))p+='index.html';
  fs.readFile(p,(e,b)=>{r.writeHead(e?404:200,{'content-type':TIPOS[path.extname(p)]||'application/octet-stream'});r.end(e?'':b)})});
const AJUDAS=fs.readFileSync(path.join(__dirname,'roteiros.js'),'utf8').replace('module.exports=','window.ROTEIROS=');
async function um(b,porta,nome,fotos){
  const r=R[nome],SAI=r.pasta?path.join(RAIZ,r.pasta):SAIDA,cx=await b.newContext({viewport:{width:1080,height:1920},locale:'pt-PT',timezoneId:'Europe/Lisbon'}),pg=await cx.newPage();
  pg.on('pageerror',e=>console.error(nome,'ERRO',e.message));
  await pg.route(u=>u.hostname!='127.0.0.1',x=>x.abort());
  await pg.clock.setFixedTime(new Date(r.data+'T10:00:00'));
  await pg.goto(`http://127.0.0.1:${porta}/_modelo/reels/${r.cartoes?'cartoes':'palco'}.html`);
  await pg.addScriptTag({content:AJUDAS});
  await pg.evaluate(async n=>{await preparar(ROTEIROS[n]);if(R.antes)R.antes(W,D)},nome);
  const tot=Math.round(r.dur*FPS);let ff,fim;
  if(!fotos){fs.mkdirSync(SAI,{recursive:true});
    ff=spawn('ffmpeg',['-y','-v','error','-f','image2pipe','-c:v','mjpeg','-framerate',FPS,'-i','-','-vf','scale=out_color_matrix=bt709:out_range=tv,format=yuv420p','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-color_range','tv','-c:v','libx264','-preset','medium','-crf','19','-movflags','+faststart',path.join(SAI,nome+'.mp4')],{stdio:['pipe','inherit','inherit']});
    fim=new Promise((k,x)=>ff.on('close',c=>c?x(Error('ffmpeg '+c)):k()))}
  else fs.mkdirSync('/tmp/reels',{recursive:true});
  const quais=fotos&&new Set(fotos.map(t=>Math.round(t*FPS)));
  for(let i=0;i<tot;i++){
    await pg.evaluate(t=>em(t),i/FPS);
    if(fotos){if(quais.has(i))await pg.screenshot({path:`/tmp/reels/${nome}-${String(i).padStart(4,'0')}.jpg`,type:'jpeg',quality:80});continue}
    const f=await pg.screenshot({type:'jpeg',quality:95});if(!ff.stdin.write(f))await new Promise(k=>ff.stdin.once('drain',k));
  }
  if(ff){ff.stdin.end();await fim;
    if(r.som){const f=path.join(SAI,nome+'.mp4'),w=`/tmp/${nome}.wav`,m=`/tmp/${nome}.mp4`;
      execFileSync('python3',[path.join(__dirname,'cenas/som.py'),r.cartoes?'cartoes':'palco',String(r.dur),w,(r.cartoes?r.cartoes.map(c=>c.em):[r.tInicio,r.dur-r.tFim,...r.acoes.filter(a=>a.tocar).map(a=>a.t)]).join()]);
      execFileSync('ffmpeg',['-y','-v','error','-i',f,'-i',w,'-c:v','copy','-c:a','aac','-b:a','160k','-shortest','-movflags','+faststart',m]);fs.copyFileSync(m,f);fs.unlinkSync(m)}}
  await cx.close();console.log(nome,'ok');
}
async function imagens(b,porta){
  const pg=await b.newPage({viewport:{width:1080,height:1920},locale:'pt-PT'});
  await pg.route(u=>u.hostname!='127.0.0.1',x=>x.abort());
  await pg.goto(`http://127.0.0.1:${porta}/_modelo/reels/imagens.html`);
  await pg.evaluate(async()=>{const d=document.querySelector('iframe').contentDocument,s=d.createElement('style');
    s.textContent='@font-face{font-family:Georgia;src:url(/_modelo/kit/lora.woff2);font-weight:400 700}html{scroll-behavior:auto!important}footer{display:none!important}body{padding-bottom:300px}';d.head.append(s);
    d.querySelector('#dt').textContent='Pintura';d.querySelector('#dd').textContent='Pintar a sala e um quarto.';
    await d.fonts.ready;await document.fonts.ready;d.defaultView.scrollTo(0,d.querySelector('.dono').getBoundingClientRect().top+d.defaultView.scrollY-14)});
  await pg.waitForTimeout(400);
  for(const [id,n] of [['post','post-empresas-orcamento-claro'],['story','story-boas-entradas-claro']])
    await pg.locator('#'+id).screenshot({path:path.join(SAIDA,n+'.jpg'),type:'jpeg',quality:92});
  console.log('imagens ok');
}
(async()=>{
  const [q,op,v]=process.argv.slice(2);const nomes=q=='todos'?Object.keys(R):q=='imagens'?[]:[q];
  if(!nomes.every(n=>R[n])){console.error('Roteiros:',Object.keys(R).join(', '));process.exit(1)}
  await new Promise(k=>srv.listen(0,'127.0.0.1',k));const b=await chromium.launch();
  try{if(q=='imagens'||(q=='todos'&&!op))await imagens(b,srv.address().port);
    for(const n of nomes)await um(b,srv.address().port,n,op=='--fotos'?v.split(',').map(Number):null)}
  finally{await b.close();srv.close()}
})();
