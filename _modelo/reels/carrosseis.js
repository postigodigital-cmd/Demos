#!/usr/bin/env node
/* Carrosséis 4:5 (1080×1350), um por setor, sobre as páginas exemplo-*.
   node _modelo/reels/carrosseis.js <nome|todos>   Saída: ig/setores/<nome>-1.jpg, -2.jpg, …
   data = dia da publicação (os calendários dos exemplos mostram esse mês). */
const fim=(t,de)=>({fim:1,t,p:`Esboço grátis em 48 horas, com o nome ${de}. Só avança se gostar.`});
const cartao=(d,t)=>[...d.querySelectorAll('h2,h3')].find(h=>h.innerText.includes(t)&&h.getBoundingClientRect().height).closest('.dono,section,.card,div');
const C={
alojamentos:{data:'2027-01-11',claro:1,k:'Para alojamentos',slides:[
  {t:'Da reserva<br><i>à avaliação.</i>',p:'Quatro coisas que o site da sua casa pode fazer por si.',itens:['Datas livres à vista','Check-in antes da chegada','Guia digital da casa','Pedido de avaliação']},
  {k:'1 · Reservar',t:'As datas livres,<br><i>sempre à vista.</i>',pag:'reservas',alvo:'#cal',folga:8,faz:d=>{d.querySelector('.leg').style.display='none';const l=()=>[...d.querySelectorAll('#cal button,#cal td,#cal div')].filter(x=>/^(16|19)$/.test(x.innerText.trim())&&!x.children.length);l()[0].click();l()[1].click()}},
  {k:'2 · Chegar',t:'A ficha pronta<br><i>antes da chegada.</i>',pag:'checkin',alvo:d=>cartao(d,'Do lado do alojamento')},
  {k:'3 · Ficar',t:'As respostas<br><i>no telemóvel.</i>',pag:'guia',alvo:'#chegada',folga:66},
  {k:'4 · Voltar',t:'A avaliação pedida<br><i>na altura certa.</i>',pag:'avaliacao',alvo:d=>[...d.querySelectorAll('h2')].find(h=>h.innerText.includes('A mensagem')),folga:10},
  fim('E na sua casa,<br><i>o que fazia falta?</i>','da sua casa')]},
negocios:{data:'2027-01-21',k:'Para negócios locais',slides:[
  {t:'O balcão que<br><i>não fecha.</i>',p:'Quatro coisas que os seus clientes podem fazer no seu site, a qualquer hora.',itens:['Encomendar','Marcar hora','Ver o menu','Oferecer um vale']},
  {k:'1 · Encomendar',t:'A encomenda feita,<br><i>a horas de levantar.</i>',pag:'encomendas',alvo:'#prods',faz:d=>{/* bolo-rei é só do Natal */let x=[...d.querySelectorAll('#prods *')].find(e=>!e.children.length&&/^Bolo-rei$/.test(e.innerText));while(!x.querySelector('button'))x=x.parentElement;x.style.display='none';const m=()=>[...d.querySelectorAll('#prods button')].filter(b=>b.innerText.trim()=='+');m()[1].click();m()[1].click();m()[2].click();/* para os dias ficarem à vista */d.querySelector('#prods li').style.display='none'}},
  {k:'2 · Marcar',t:'A hora marcada<br><i>sem telefonemas.</i>',pag:'encomendas',alvo:'#sv',folga:4,faz:d=>[...d.querySelectorAll('button')].find(b=>b.innerText.trim()=='Marcação').click()},
  {k:'3 · Escolher',t:'O menu certo,<br><i>sem reimprimir.</i>',pag:'menu',alvo:'#ent',folga:80},
  {k:'4 · Oferecer',t:'Um vale com<br><i>o nome da casa.</i>',pag:'vales',alvo:'#env',folga:36,faz:d=>{const m=d.querySelector('#me');m.value='Parabéns! Um miminho para quando lhe apetecer.';m.dispatchEvent(new Event('input',{bubbles:true}))}},
  fim('E no seu negócio,<br><i>o que ajudava mais?</i>','do seu negócio')]},
empresas:{data:'2027-01-28',claro:1,k:'Para empresas e ofícios',slides:[
  {t:'Menos telefonemas,<br><i>melhores pedidos.</i>',p:'Três coisas que o site da sua empresa pode tratar enquanto está em obra.',itens:['Mostrar os trabalhos feitos','Receber pedidos de orçamento','Marcar visitas técnicas']},
  {k:'1 · Mostrar',t:'Os seus trabalhos,<br><i>por tipo e por zona.</i>',pag:'obras',alvo:'#cards',folga:4},
  {k:'2 · Orçamentar',t:'O pedido chega<br><i>bem explicado.</i>',pag:'orcamento',alvo:'#tp',folga:60,faz:d=>{d.querySelector('#ds').value='Remodelar uma cozinha com cerca de 10 m²: bancada, azulejos e pintura.'}},
  {k:'3 · Visitar',t:'A visita marcada<br><i>no dia certo.</i>',pag:'visita',alvo:'#cal',folga:60,faz:d=>{d.querySelector('#cal [data-m="1"]').click();d.querySelectorAll('#cal .d4g button:not(:disabled)')[1].click()}},
  fim('E na sua empresa,<br><i>o que tira mais tempo?</i>','da sua empresa')]},
associacoes:{data:'2027-02-05',k:'Para associações',slides:[
  {t:'Mais tempo<br><i>para as atividades.</i>',p:'Três coisas que o site da sua associação pode simplificar.',itens:['Inscrições online','Lista de inscritos pronta','Avisos a quem os quer receber']},
  {k:'1 · Inscrever',t:'As inscrições,<br><i>com vagas à vista.</i>',pag:'inscricoes',alvo:d=>[...d.querySelectorAll('.card')].find(h=>h.innerText.includes('guitarra'))},
  {k:'2 · Organizar',t:'A lista pronta,<br><i>sem papéis soltos.</i>',pag:'inscricoes',alvo:d=>cartao(d,'Do lado da associação')},
  {k:'3 · Avisar',t:'O aviso certo<br><i>a quem o pediu.</i>',pag:'avisos',alvo:d=>cartao(d,'Do seu lado')},
  fim('E na sua associação,<br><i>o que dá mais trabalho?</i>','da sua associação')]},
/* republicação (Pendentes 117): um post só, versão escura */
'rep-post-empresas-orcamento':{data:'2027-03-22',unico:1,k:'Para empresas e ofícios',slides:[
  {t:'Veja o trabalho<br><i>antes de lá ir.</i>',pag:'orcamento',alvo:'#tp',folga:60,faz:d=>{[...d.querySelectorAll('#tp button,#tp .chip')].find(b=>b.innerText.trim()=='Telhado').click();d.querySelector('#ds').value='Trocar o telhado de um anexo com cerca de 20 m².'}}]}
};
if(typeof window!='undefined')window.CARROSSEIS=C;else(async()=>{
  const http=require('http'),fs=require('fs'),path=require('path'),{chromium}=require('playwright'),RAIZ=path.resolve(__dirname,'../..'),SAI=path.join(RAIZ,'ig/setores');
  const T={'.html':'text/html; charset=utf-8','.js':'text/javascript','.css':'text/css','.svg':'image/svg+xml','.jpg':'image/jpeg','.png':'image/png','.woff2':'font/woff2'};
  const q=process.argv[2],nomes=q=='todos'?Object.keys(C):[q];if(!nomes.every(n=>C[n])){console.error('Carrosséis:',Object.keys(C).join(', '));process.exit(1)}
  const srv=http.createServer((r,w)=>{let p=path.join(RAIZ,decodeURIComponent(new URL(r.url,'http://x').pathname));if(!p.startsWith(RAIZ)){w.writeHead(403);return w.end()}
    if(p.endsWith('/'))p+='index.html';fs.readFile(p,(e,b)=>{w.writeHead(e?404:200,{'content-type':T[path.extname(p)]||'application/octet-stream'});w.end(e?'':b)})});
  await new Promise(k=>srv.listen(0,'127.0.0.1',k));const b=await chromium.launch();fs.mkdirSync(SAI,{recursive:true});fs.mkdirSync(path.join(RAIZ,'ig/rep'),{recursive:true});
  try{await Promise.all(nomes.map(async n=>{
    const pg=await b.newPage({viewport:{width:1080,height:1350},locale:'pt-PT',timezoneId:'Europe/Lisbon'});pg.on('pageerror',e=>console.error(n,'ERRO',e.message));
    await pg.route(u=>u.hostname!='127.0.0.1',x=>x.abort());await pg.clock.setFixedTime(new Date(C[n].data+'T10:00:00'));
    await pg.goto(`http://127.0.0.1:${srv.address().port}/_modelo/reels/carrosseis.html`);await pg.addScriptTag({path:__filename});
    for(let i=0;i<C[n].slides.length;i++){await pg.evaluate(([n,i])=>mostrar(CARROSSEIS[n],i),[n,i]);await pg.waitForTimeout(350);await pg.screenshot({path:path.join(RAIZ,C[n].unico?`ig/rep/${n}.jpg`:`ig/setores/${n}-${i+1}.jpg`),type:'jpeg',quality:92})}
    console.log(n,'ok')}))}finally{await b.close();srv.close()}
})();
