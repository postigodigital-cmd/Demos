#!/usr/bin/env node
/* Imagens 4:3 (1200×900) para as publicações do Perfil Google, com o palco dos carrosséis.
   node _modelo/reels/google.js   Saída: ig/google/<nome>.jpg
   data = dia da publicação (os calendários dos exemplos mostram esse mês). */
const G={
'2027-01-07-encomendas':{data:'2027-01-07',unico:1,k:'Para negócios locais',slides:[{t:'A encomenda feita,<br><i>a horas de levantar.</i>',pag:'encomendas',alvo:'#prods',faz:d=>{let x=[...d.querySelectorAll('#prods *')].find(e=>!e.children.length&&/^Bolo-rei$/.test(e.innerText));if(x){while(!x.querySelector('button'))x=x.parentElement;x.style.display='none'}const m=()=>[...d.querySelectorAll('#prods button')].filter(b=>b.innerText.trim()=='+');m()[1].click();m()[1].click();m()[2].click()}}]},
'2027-01-14-datas-livres':{data:'2027-01-14',unico:1,claro:1,k:'Para alojamentos',slides:[{t:'As datas livres,<br><i>sempre à vista.</i>',pag:'reservas',alvo:'#cal',folga:8,faz:d=>{const l=()=>[...d.querySelectorAll('#cal button,#cal td,#cal div')].filter(x=>/^(16|19)$/.test(x.innerText.trim())&&!x.children.length);l()[0].click();l()[1].click()}}]},
'2027-01-21-orcamento':{data:'2027-01-21',unico:1,k:'Para empresas e ofícios',slides:[{t:'O pedido chega<br><i>bem explicado.</i>',pag:'orcamento',alvo:'#tp',folga:60,faz:d=>{d.querySelector('#ds').value='Remodelar uma cozinha com cerca de 10 m²: bancada, azulejos e pintura.'}}]},
'2027-01-28-como-trabalhamos':{data:'2027-01-28',claro:1,k:'Como trabalhamos',slides:[{t:'Sem <i>surpresas.</i>',itens:['Esboço grátis, antes de decidir','Proposta escrita, com preço fechado','50% com o esboço aprovado, 50% na entrega','Site e domínio em seu nome']}]}
};
const CSS=`body{width:1200px;height:900px}.cab{left:72px;right:auto;width:640px;top:270px}.k{font-size:23px}.t{font-size:60px}
.tel,body:not(.claro) .tel{left:auto;right:74px;top:40px;height:1136px;border-radius:70px;padding:13px;transform:scale(.72);transform-origin:100% 0}
.e{height:1110px;border-radius:58px}iframe{height:737px}
.pe{height:auto;border:0;background:none;left:72px;right:auto;bottom:64px;padding:0;flex-direction:column;align-items:flex-start;gap:16px;font-size:23px}.lg{font-size:34px}.lg img{width:48px}
.m{left:72px;right:72px;height:740px}.m .t{font-size:84px;margin-top:18px}ol{margin-top:34px}li{font-size:36px;padding:17px 0}`;
if(typeof window!='undefined')window.GOOGLE=G;else(async()=>{
  const http=require('http'),fs=require('fs'),path=require('path'),{chromium}=require('playwright'),RAIZ=path.resolve(__dirname,'../..'),SAI=path.join(RAIZ,'ig/google');
  const T={'.html':'text/html; charset=utf-8','.js':'text/javascript','.css':'text/css','.svg':'image/svg+xml','.jpg':'image/jpeg','.png':'image/png','.woff2':'font/woff2'};
  const srv=http.createServer((r,w)=>{let p=path.join(RAIZ,decodeURIComponent(new URL(r.url,'http://x').pathname));if(!p.startsWith(RAIZ)){w.writeHead(403);return w.end()}
    if(p.endsWith('/'))p+='index.html';fs.readFile(p,(e,b)=>{w.writeHead(e?404:200,{'content-type':T[path.extname(p)]||'application/octet-stream'});w.end(e?'':b)})});
  await new Promise(k=>srv.listen(0,'127.0.0.1',k));const b=await chromium.launch();fs.mkdirSync(SAI,{recursive:true});
  try{await Promise.all(Object.keys(G).map(async n=>{
    const pg=await b.newPage({viewport:{width:1200,height:900},locale:'pt-PT',timezoneId:'Europe/Lisbon'});pg.on('pageerror',e=>console.error(n,'ERRO',e.message));
    await pg.route(u=>u.hostname!='127.0.0.1',x=>x.abort());await pg.clock.setFixedTime(new Date(G[n].data+'T10:00:00'));
    await pg.goto(`http://127.0.0.1:${srv.address().port}/_modelo/reels/carrosseis.html`);await pg.addStyleTag({content:CSS});await pg.addScriptTag({path:__filename});
    await pg.evaluate(n=>mostrar(GOOGLE[n],0),n);
    if(!G[n].slides[0].pag)await pg.evaluate(()=>{document.querySelector('#d').textContent='postigodigital.pt'});
    await pg.waitForTimeout(350);await pg.screenshot({path:path.join(SAI,n+'.jpg'),type:'jpeg',quality:92});console.log(n,'ok')}))}finally{await b.close();srv.close()}
})();
