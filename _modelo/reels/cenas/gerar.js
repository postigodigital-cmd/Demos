#!/usr/bin/env node
/* Cenas desenhadas (reels, stories e posts), uma história por serviço.
   node _modelo/reels/cenas/gerar.js <cena|posts> [--fotos 1,4.5]   Saída: ig/jan2/ ; as cenas de FEV e MAR, em ig/fev/ e ig/mar/
   O som vem de som.py (sintetizado, sem direitos de terceiros). Precisa de playwright, ffmpeg e numpy. */
const http=require('http'),fs=require('fs'),path=require('path'),{spawn,execFileSync}=require('child_process'),{chromium}=require('playwright');
const RAIZ=path.resolve(__dirname,'../../..'),FPS=30;
const NOMES={candeeiro:'story-juntas-candeeiro','23h47':'reel-alojamentos-23h47',risco:'reel-bastidores-esboco-claro'};
const FEV={encomendas:'story-negocios-encomendas',guia:'story-alojamentos-guia-claro',documentos:'story-juntas-documentos'};
const MAR={marcacoes:'reel-negocios-secador-claro',orcamento:'reel-empresas-cozinha',checkin:'story-alojamentos-chuva',inscricoes:'reel-associacoes-folha-claro',menu:'story-restaurantes-esgotado-claro'};Object.assign(NOMES,FEV,MAR);
const cena=process.argv[2],SAI=path.join(RAIZ,FEV[cena]?'ig/fev':MAR[cena]?'ig/mar':'ig/jan2');
const T={'.html':'text/html; charset=utf-8','.js':'text/javascript','.css':'text/css','.svg':'image/svg+xml','.jpg':'image/jpeg','.woff2':'font/woff2'};
const srv=http.createServer((q,r)=>{const p=path.join(RAIZ,decodeURIComponent(new URL(q.url,'http://x').pathname));if(!p.startsWith(RAIZ)){r.writeHead(403);return r.end()}
  fs.readFile(p,(e,b)=>{r.writeHead(e?404:200,{'content-type':T[path.extname(p)]||'application/octet-stream'});r.end(e?'':b)})});
(async()=>{
  const [n,op,v]=process.argv.slice(2);if(n!='posts'&&!NOMES[n]){console.error('Cenas:',Object.keys(NOMES).join(', '),'ou posts');process.exit(1)}
  await new Promise(k=>srv.listen(0,'127.0.0.1',k));const b=await chromium.launch();fs.mkdirSync(SAI,{recursive:true});
  try{
    const pg=await b.newPage({viewport:{width:1080,height:1920},locale:'pt-PT'});pg.on('pageerror',e=>console.error(n,'ERRO',e.message));
    await pg.goto(`http://127.0.0.1:${srv.address().port}/_modelo/reels/cenas/${n}.html`);
    await pg.evaluate(async()=>{await Promise.all(['400 40px L','700 40px L','italic 500 40px L','500 40px D'].map(f=>document.fonts.load(f)));await document.fonts.ready;await Promise.all([...document.images].map(i=>i.decode()))});
    if(n=='posts'){for(const id of await pg.$$eval('.a',x=>x.map(e=>e.id)))await pg.locator('#'+id).screenshot({path:path.join(SAI,`post-${id}.jpg`),type:'jpeg',quality:93})}
    else if(op=='--fotos'){fs.mkdirSync('/tmp/reels',{recursive:true});for(const t of v.split(',')){await pg.evaluate(t=>em(t),+t);await pg.screenshot({path:`/tmp/reels/${n}-${t.padStart(5,'0')}.jpg`,type:'jpeg',quality:85})}}
    else{
      const som=`/tmp/${n}.wav`,dur=await pg.evaluate('DUR');execFileSync('python3',[path.join(__dirname,'som.py'),n,String(dur),som]);
      const ff=spawn('ffmpeg',['-y','-v','error','-f','image2pipe','-c:v','mjpeg','-framerate',FPS,'-i','-','-i',som,'-vf','scale=out_color_matrix=bt709:out_range=tv,format=yuv420p','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-color_range','tv','-c:v','libx264','-preset','medium','-crf','19','-c:a','aac','-b:a','160k','-shortest','-movflags','+faststart',path.join(SAI,NOMES[n]+'.mp4')],{stdio:['pipe','inherit','inherit']});
      const fim=new Promise((k,x)=>ff.on('close',c=>c?x(Error('ffmpeg '+c)):k()));
      for(let i=0;i<Math.round(dur*FPS);i++){await pg.evaluate(t=>em(t),i/FPS);const f=await pg.screenshot({type:'jpeg',quality:95});if(!ff.stdin.write(f))await new Promise(k=>ff.stdin.once('drain',k))}
      ff.stdin.end();await fim}
    console.log(n,'ok');
  }finally{await b.close();srv.close()}
})();
