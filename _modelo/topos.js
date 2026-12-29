// Miniaturas da página dos modelos: modelos/img/topo-<id>.jpg. Uso, na raiz: node _modelo/topos.js [ids]
const {chromium}=require('playwright'),path=require('path'),R=path.resolve(__dirname,'../modelos');
(async()=>{const b=await chromium.launch();await Promise.all((process.argv.slice(2).join(' ')||'refugio luminosa balcao mesa loja estudio obra tecnico empresa junta associacao').split(' ').map(async i=>{
 const p=await b.newPage({viewport:{width:390,height:700}});await p.goto('file://'+R+'/'+i+'/index.html');await p.waitForTimeout(500);
 const y=await p.evaluate(()=>document.querySelector('header').offsetTop);
 await p.screenshot({path:`${R}/img/topo-${i}.jpg`,type:'jpeg',quality:80,clip:{x:0,y,width:390,height:640}});await p.close()}));await b.close()})()
