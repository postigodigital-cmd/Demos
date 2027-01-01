#!/usr/bin/env node
/* Stories do destaque "Exemplos": abertura (serve de capa, com o ícone ao centro) e uma por setor, sobre palco.html.
   node _modelo/reels/destaque.js   Saída: ig/destaques/exemplos-1.jpg a -5.jpg */
const http=require('http'),fs=require('fs'),path=require('path'),{chromium}=require('playwright');
const RAIZ=path.resolve(__dirname,'../..'),SAI=path.join(RAIZ,'ig/destaques'),SITIO='demo.postigodigital.pt/exemplos';
const S=[
 {pagina:'/exemplo-guia/?l=pt',claro:1,k:'Alojamentos',x:'Reservas, check-in,<br><i>guia e avaliações</i>'},
 {pagina:'/exemplo-menu/?l=pt',k:'Negócios locais',x:'Encomendas, menu,<br><i>vales e avisos</i>'},
 {pagina:'/exemplo-obras/?l=pt',claro:1,k:'Empresas',x:'Orçamentos, obras<br><i>e visitas técnicas</i>'},
 {pagina:'/exemplo-ocorrencias/?l=pt',k:'Juntas e associações',x:'Ocorrências, inscrições<br><i>e documentos</i>'}];
const ABRE=`<style>@font-face{font-family:L;src:url(/_modelo/kit/lora.woff2);font-weight:400 700}@font-face{font-family:L;src:url(/_modelo/kit/lora-i.woff2);font-style:italic;font-weight:400 700}@font-face{font-family:D;src:url(/_modelo/kit/dmsans.woff2);font-weight:100 1000}
body{margin:0;width:1080px;height:1920px;background:#1E3227;position:relative;text-align:center;color:#F6F1E6}div{position:absolute;left:0;right:0}i{color:#E9B25A;font-weight:500}</style>
<div style="top:262px;font:700 68px/1.15 L">Experimente os exemplos<br><i>no telemóvel</i></div>
<div style="left:240px;top:660px;width:600px;height:600px;border-radius:50%;background:#2B4335;display:grid;place-items:center"><svg width="270" height="270" viewBox="0 0 24 24" fill="none" stroke="#E9B25A" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"><path d="M17 9V4.5A2 2 0 0 0 15 2.500H7a2 2 0 0 0-2 2v15a2 2 0 0 0 2 2h4M9.500 5.500h3"/><path d="M12.500 11.500l7.500 3-3.300 1.200-1.200 3.300z"/></svg></div>
<div style="top:1512px;font:600 42px D">${SITIO}</div>`;
const T={'.html':'text/html; charset=utf-8','.js':'text/javascript','.css':'text/css','.svg':'image/svg+xml','.jpg':'image/jpeg','.png':'image/png','.woff2':'font/woff2'};
const srv=http.createServer((q,r)=>{let p=path.join(RAIZ,decodeURIComponent(new URL(q.url,'http://x').pathname));if(!p.startsWith(RAIZ)){r.writeHead(403);return r.end()}
  if(p.endsWith('/'))p+='index.html';fs.readFile(p,(e,b)=>{r.writeHead(e?404:200,{'content-type':T[path.extname(p)]||'application/octet-stream'});r.end(e?'':b)})});
(async()=>{await new Promise(k=>srv.listen(0,'127.0.0.1',k));const b=await chromium.launch();fs.mkdirSync(SAI,{recursive:true});
  try{const pg=await b.newPage({viewport:{width:1080,height:1920},locale:'pt-PT'}),tira=n=>pg.screenshot({path:path.join(SAI,`exemplos-${n}.jpg`),type:'jpeg',quality:93});
    pg.on('pageerror',e=>console.error('ERRO',e.message));await pg.route(u=>u.hostname!='127.0.0.1',x=>x.abort());
    const url=`http://127.0.0.1:${srv.address().port}/_modelo/reels/palco.html`;
    for(const [i,s] of S.entries()){await pg.goto(url);
      await pg.evaluate(async([s,l])=>{await preparar({...s,dur:20,tInicio:1,tFim:2,inicio:{t:''},fim:{t:''},legendas:[{t:0,k:s.k+' · exemplo fictício',x:s.x}],acoes:s.rolar?[{t:1,rolar:s.rolar,folga:s.folga??14,d:.1}]:[]});
        document.querySelector('#cena .pe span:last-child').textContent=l;await em(2);await em(10);await document.fonts.ready},[s,SITIO]);
      await pg.waitForTimeout(300);await tira(i+2)}
    await pg.evaluate(h=>{document.documentElement.innerHTML=h},ABRE);await pg.evaluate(()=>document.fonts.ready);await pg.waitForTimeout(300);await tira(1);
    console.log('destaque ok')}finally{await b.close();srv.close()}})();
