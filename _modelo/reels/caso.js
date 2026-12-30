#!/usr/bin/env node
/* Caso real Quinta do Circo: post, carrossel, story, capa do destaque e reel, sobre quinta-do-circo-site/.
   node _modelo/reels/caso.js <imagens|reel> [--fotos 1,4.5]   Saída: ig/caso-quinta-do-circo/ */
const http=require('http'),fs=require('fs'),path=require('path'),{spawn,execFileSync}=require('child_process'),{chromium}=require('playwright');
const RAIZ=path.resolve(__dirname,'../..'),SAI=path.join(RAIZ,'ig/caso-quinta-do-circo'),FPS=30;
const T={'.html':'text/html; charset=utf-8','.js':'text/javascript','.svg':'image/svg+xml','.jpg':'image/jpeg','.png':'image/png','.woff2':'font/woff2'};
const srv=http.createServer((q,r)=>{const p=path.join(RAIZ,decodeURIComponent(new URL(q.url,'http://x').pathname));if(!p.startsWith(RAIZ)){r.writeHead(403);return r.end()}
  fs.readFile(p,(e,b)=>{r.writeHead(e?404:200,{'content-type':T[path.extname(p)]||'application/octet-stream'});r.end(e?'':b)})});
(async()=>{const [q,op,v]=process.argv.slice(2);await new Promise(k=>srv.listen(0,'127.0.0.1',k));const b=await chromium.launch();fs.mkdirSync(SAI,{recursive:true});
  try{const c=await b.newContext({viewport:{width:1080,height:1920},locale:'pt-PT',reducedMotion:'reduce'}),pg=await c.newPage();pg.on('pageerror',e=>console.error('ERRO',e.message));
    await pg.route(u=>u.hostname!='127.0.0.1',x=>x.abort());await pg.goto(`http://127.0.0.1:${srv.address().port}/_modelo/reels/caso.html`);
    if(q=='imagens'){for(const n of await pg.evaluate(()=>Object.keys(P))){await pg.evaluate(n=>mostrar(n),n);await pg.waitForTimeout(250);await pg.locator('.a').screenshot({path:path.join(SAI,n+'.jpg'),type:'jpeg',quality:92})}
      await pg.setContent('<body style="margin:0;background:#1E3227;display:grid;place-items:center;height:1920px"><div style="width:600px;height:600px;border-radius:50%;background:#2B4335;display:grid;place-items:center"><svg width="260" height="260" viewBox="0 0 24 24" fill="none" stroke="#E9B25A" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"><path d="M3.5 11.5L12 4.5l8.5 7M6 10v9.5h12V10M10 19.5v-5h4v5"/></svg></div>');
      await pg.screenshot({path:path.join(SAI,'capa-destaque-trabalhos.png')})}
    else{await pg.evaluate(()=>reel());
      if(op=='--fotos'){for(const t of v.split(',')){await pg.evaluate(t=>em(t),+t);await pg.screenshot({path:`/tmp/caso-${t.padStart(5,'0')}.jpg`,type:'jpeg',quality:80})}}
      else{const dur=await pg.evaluate('DUR'),som='/tmp/caso.wav';execFileSync('python3',[path.join(__dirname,'cenas/som.py'),'caso',String(dur),som]);
        const ff=spawn('ffmpeg',['-y','-v','error','-f','image2pipe','-c:v','mjpeg','-framerate',FPS,'-i','-','-i',som,'-vf','scale=out_color_matrix=bt709:out_range=tv,format=yuv420p','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-color_range','tv','-c:v','libx264','-preset','medium','-crf','20','-c:a','aac','-b:a','160k','-shortest','-movflags','+faststart',path.join(SAI,'reel.mp4')],{stdio:['pipe','inherit','inherit']});
        const fim=new Promise((k,x)=>ff.on('close',c=>c?x(Error('ffmpeg '+c)):k()));
        for(let i=0;i<dur*FPS;i++){await pg.evaluate(t=>em(t),i/FPS);const f=await pg.screenshot({type:'jpeg',quality:94});if(!ff.stdin.write(f))await new Promise(k=>ff.stdin.once('drain',k))}
        ff.stdin.end();await fim}}
    console.log(q,'ok')}finally{await b.close();srv.close()}})();
