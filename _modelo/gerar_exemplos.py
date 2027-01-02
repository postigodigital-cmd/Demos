#!/usr/bin/env python3
"""Gera os exemplos fictícios dos serviços online (um por módulo do site).

Uso: python3 _modelo/gerar_exemplos.py
Escreve exemplo-<modulo>/index.html e exemplos/index.html.
Tudo fictício: nomes inventados, fotos CC0 de modelos/img, nenhum preço.
Os formulários não enviam nada: mostram o que aconteceria num caso real.
"""
import os, html

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SITE = "https://postigodigital.pt/"
WA = "https://wa.me/351923225607?text="

CSS = r"""
:root{--v:#1E3227;--v2:#2B4536;--c:#F3EEE3;--c2:#fff8ec;--d:#E9B25A;--d2:#B5741F;--t:#22302a;--m:#4E5D53;--l:rgba(30,50,39,.12)}
*{box-sizing:border-box;margin:0;padding:0}
[hidden]{display:none!important}
html{scroll-behavior:smooth;scroll-padding-top:64px}
body{font:16.5px/1.55 system-ui,-apple-system,"Segoe UI",Roboto,sans-serif;background:var(--c);color:var(--t);-webkit-font-smoothing:antialiased}
body.pt .en,body.en .pt{display:none!important}
.faixa{background:var(--d);color:var(--v);font-size:13.5px;text-align:center;padding:7px 14px;font-weight:600}
.faixa a{color:var(--v)}
header{background:var(--v);color:var(--c);padding:30px 22px 26px;background-size:cover;background-position:center}
header.foto{padding-top:26px}
.top{display:flex;justify-content:space-between;align-items:center;gap:12px}
.marca{font:600 13px/1 system-ui;letter-spacing:.14em;text-transform:uppercase;color:var(--d)}
.lang{display:flex;gap:6px}
.lang button{border:1px solid var(--d);background:none;color:var(--d);border-radius:99px;padding:5px 13px;font:600 13px system-ui;cursor:pointer;min-height:32px}
.lang button.on{background:var(--d);color:var(--v)}
h1{font:600 30px/1.15 Georgia,"Lora",serif;margin-top:22px}
header p{opacity:.88;margin-top:8px;font-size:15.5px}
.ola{margin-top:18px;background:rgba(243,238,227,.08);border:1px solid rgba(233,178,90,.35);border-radius:14px;padding:14px 16px;font-size:15px}
.voltar{display:inline-block;margin:0 0 14px;color:var(--c);font:600 14px system-ui;text-decoration:none;opacity:.9}
main{max-width:640px;margin:0 auto;padding:6px 0 10px}
section{background:#fff;margin:14px 14px;padding:20px 18px;border-radius:16px;border:1px solid rgba(30,50,39,.08)}
h2{display:flex;align-items:center;gap:10px;font:600 21px/1.2 Georgia,"Lora",serif;color:var(--v);margin-bottom:12px}
h2 .n{flex:none;width:28px;height:28px;border-radius:50%;background:var(--d);color:var(--v);font:700 14px/28px system-ui;text-align:center}
h3{font:600 17px/1.3 Georgia,serif;color:var(--v);margin:14px 0 8px}
p{margin:0 0 10px}p:last-child{margin-bottom:0}
ul{padding-left:20px}li{margin-bottom:6px}
.nota{font-size:13.5px;color:var(--m);margin-top:10px}
.etq{display:inline-block;font-size:12px;font-weight:600;color:var(--d2);border:1px solid var(--d);border-radius:99px;padding:1px 8px;margin-left:6px;vertical-align:2px}
.btn{display:inline-flex;align-items:center;justify-content:center;min-height:44px;border:0;background:var(--v);color:var(--c);text-decoration:none;border-radius:99px;padding:11px 20px;font:600 15px system-ui;cursor:pointer}
.btn.cl{background:var(--d);color:var(--v)}
.btn.lg{width:100%;margin-top:14px}
.btn.lin{background:none;border:1.5px solid var(--v);color:var(--v)}
.acoes{display:flex;flex-wrap:wrap;gap:8px;margin-top:12px}
/* formulários */
label{display:block;font-size:14px;font-weight:600;color:var(--v);margin:12px 0 5px}
label small{font-weight:400;color:var(--m)}
input,select,textarea{width:100%;font:16px system-ui;color:var(--t);background:var(--c2);border:1px solid var(--l);border-radius:12px;padding:11px 13px;min-height:46px}
textarea{min-height:90px;resize:vertical}
input:focus,select:focus,textarea:focus{outline:2px solid var(--d);border-color:transparent}
.lin2{display:grid;grid-template-columns:1fr 1fr;gap:10px}
.lin2 label{margin-top:12px}
.check{display:flex;gap:10px;align-items:flex-start;font-weight:400;color:var(--t);font-size:14.5px}
.check input{width:20px;height:20px;min-height:0;flex:none;margin-top:2px;accent-color:var(--v)}
/* escolhas */
.chips{display:flex;flex-wrap:wrap;gap:8px}
.chip{border:1px solid var(--l);background:#fff;color:var(--v);border-radius:99px;padding:9px 15px;font:500 14.5px system-ui;cursor:pointer;min-height:42px}
.chip.on{background:var(--v);color:var(--c);border-color:var(--v)}
.chip:disabled{opacity:.4;text-decoration:line-through;cursor:default}
.opcoes{display:grid;gap:8px}
.opc{text-decoration:none;display:flex;justify-content:space-between;align-items:center;gap:10px;text-align:left;width:100%;border:1px solid var(--l);background:#fff;border-radius:14px;padding:13px 15px;font:15px system-ui;color:var(--t);cursor:pointer}
.opc b{display:block;color:var(--v)}
.opc span{color:var(--m);font-size:14px}
.opc.on{border-color:var(--v);box-shadow:inset 0 0 0 1.5px var(--v);background:var(--c2)}
.tabs{display:flex;gap:6px;background:var(--c);border-radius:99px;padding:4px;margin:0 0 14px}
.tabs button{flex:1;border:0;background:none;border-radius:99px;padding:10px 4px;font:600 14.5px system-ui;color:var(--v);cursor:pointer;min-height:42px}
@media(max-width:359px){.tabs button{font-size:13px;padding:10px 2px}}
.tabs button.on{background:var(--v);color:var(--c)}
.tabp{display:none}.tabp.on{display:block}
/* calendário */
.cal{user-select:none}
.cal-top{display:flex;justify-content:space-between;align-items:center;gap:8px;margin-bottom:10px}
.cal-top b{font:600 19px Georgia,"Lora",serif;color:var(--v);text-align:center}
.cal-top b:first-letter{text-transform:uppercase}
.cal-top button{display:grid;place-items:center;flex:none;width:44px;height:44px;border-radius:50%;border:1px solid var(--l);background:#fff;color:var(--v);cursor:pointer}
.cal-top button.md{display:flex;align-items:center;gap:4px;width:auto;padding:0 10px 0 15px;border-radius:99px;font:600 14px system-ui;white-space:nowrap}
.cal-top.d4 b{font:600 15px/1.3 system-ui;color:var(--t)}
.cal-top button:disabled{opacity:.3;cursor:default}
.cal-top svg{width:19px;height:19px;fill:none;stroke:currentColor;stroke-width:2;stroke-linecap:round;stroke-linejoin:round}
/* chegada e saída: círculos nas pontas e faixa pelo meio */
.vai{display:grid;grid-template-columns:1fr 1fr;border:1px solid var(--l);border-radius:14px;background:var(--c2);overflow:hidden;margin-bottom:14px}
.vai span{padding:10px 14px;font:600 16px/1.35 system-ui;color:var(--t)}
.vai span+span{border-left:1px solid var(--l)}
.vai small{display:block;font:600 12.5px/1.4 system-ui;color:#8a5a12}
.vai .falta{color:var(--m);font-weight:500}
.cal-g{display:grid;grid-template-columns:repeat(7,1fr);gap:4px 0;text-align:center}
.cal-g .ds{font-size:12.5px;font-weight:500;color:var(--m);padding:4px 0}
.cal-g button{position:relative;isolation:isolate;height:44px;border:0;background:none;font:500 16px system-ui;color:var(--t);cursor:pointer}
.cal-g button:disabled{color:#a3a79d;cursor:default}
.cal-g button.oc{text-decoration:line-through}
.cal-g button:before,.cal-g button:after{content:"";position:absolute;z-index:-1;inset:0}
.cal-g .in:before,.cal-g .ini.fx:before,.cal-g .fim:before{background:#f4e3c1}
.cal-g .ini.fx:before{left:50%}.cal-g .fim:before{right:50%}
.cal-g .sel{color:var(--c);font-weight:700}
.cal-g .sel:after{left:50%;width:44px;margin-left:-22px;border-radius:50%;background:var(--v)}
.cal-g button:focus-visible,.d4g button:focus-visible{outline:2px solid var(--d2);outline-offset:1px}
/* marcações: quatro dias de cada vez e horas em quadros */
.d4g,.chips.hrs{display:grid;grid-template-columns:repeat(4,1fr);gap:8px}
.d4g button{display:grid;justify-items:center;gap:1px;border:1px solid var(--l);border-radius:12px;background:#fff;color:var(--t);font:500 13px/1.3 system-ui;padding:9px 2px;cursor:pointer}
.d4g b{font:600 20px/1.2 system-ui}.d4g small{font-size:12.5px}
.d4g .sel,.hrs .chip.on{background:var(--v);color:var(--c);border-color:var(--v)}
.d4g button:disabled{opacity:.45;cursor:default}.d4g button:disabled b{text-decoration:line-through}
.hrs .chip{border-radius:12px;padding:9px 2px;min-height:44px}
.hrs>.nota{grid-column:1/-1;margin-top:0}
.leg{font-size:13px;color:var(--m);margin-top:10px}
.sync{display:flex;align-items:center;gap:8px;font-size:13.5px;color:var(--m);background:var(--c);border-radius:10px;padding:8px 12px;margin-bottom:12px}
.sync:before{content:"";width:8px;height:8px;border-radius:50%;background:#3d9a5b;flex:none}
.resumo{background:var(--c2);border-radius:12px;padding:12px 14px;margin-top:12px;font-size:15px}
.resumo b{color:var(--v)}
/* resultado e lado do dono */
.ok{display:none;background:#eaf3ec;border:1px solid #b9d8c2;border-radius:14px;padding:16px;margin-top:14px}
.ok.on{display:block}
.ok b{display:block;font:600 18px Georgia,serif;color:#1f5a33;margin-bottom:4px}
.dono{background:var(--v);color:var(--c);border:0}
.dono h2{color:var(--c)}
.dono .nota{color:rgba(243,238,227,.75)}
.dono .chip.on{background:var(--d);color:var(--v);border-color:var(--d)}
.dono .etq{color:var(--d);border-color:rgba(233,178,90,.5)}
.not{background:#fff;color:var(--t);border-radius:14px;padding:14px 15px;margin-top:10px;font-size:15px}
.not small{display:block;color:var(--m);font-size:12.5px;margin-bottom:4px}
.not b{color:var(--v)}
.not .acoes .btn{min-height:38px;padding:8px 15px;font-size:14px}
.msg{background:#dcf5d0;color:#1d2a20;border-radius:14px 14px 14px 4px;padding:12px 14px;max-width:92%;font-size:15px;margin-top:8px;box-shadow:0 1px 0 rgba(0,0,0,.06)}
.msg small{display:block;text-align:right;color:#5d7262;font-size:11.5px;margin-top:4px}
.msg a{color:#0a6b8a}
.tel{background:#e9e3d6;border-radius:18px;padding:12px}
/* listas e cartões */
.lista{list-style:none;padding:0}
.lista li{display:flex;justify-content:space-between;align-items:flex-start;gap:12px;padding:11px 0;border-bottom:1px solid rgba(30,50,39,.08);margin:0}
.lista li:last-child{border-bottom:0}
.lista li>b{flex:none;max-width:60%}
.lista.col li{flex-direction:column;gap:2px}.lista.col li>b{max-width:none}
.dono .lista li{border-color:rgba(243,238,227,.15)}.dono>.lista b{color:var(--c)}.dono>.lista span{color:rgba(243,238,227,.78)}
.estado{flex:none;white-space:nowrap}
svg{max-width:100%;height:auto;display:block}
.lista span{color:var(--m);font-size:14.5px}
.lista .q{display:flex;align-items:center;gap:8px;flex:none}
.q button{width:36px;height:36px;border-radius:50%;border:1px solid var(--l);background:#fff;font:600 18px system-ui;color:var(--v);cursor:pointer}
.q output{min-width:18px;text-align:center;font-weight:600}
.cards{display:grid;gap:12px}
.card{border:1px solid #ebe3d4;border-radius:16px;overflow:hidden;background:#fff}
.card img{display:block;width:100%;aspect-ratio:16/10;object-fit:cover}
.card div{padding:12px 14px}
.card b{display:block;font:600 17px Georgia,serif;color:var(--v)}
.card span{font-size:14px;color:var(--m)}
.estado{display:inline-block;font-size:12.5px;font-weight:600;border-radius:99px;padding:2px 10px}
.estado.r{background:#fdf0d5;color:#8a5a12}.estado.a{background:#e3eefc;color:#1e4f8c}.estado.f{background:#e3f2e6;color:#1f5a33}
.passos{display:flex;gap:6px;margin-bottom:14px}
.passos i{flex:1;height:5px;border-radius:9px;background:var(--c)}
.passos i.on{background:var(--d)}
.fotos{display:flex;flex-wrap:wrap;gap:8px;margin-top:8px}
.fotos img{width:72px;height:72px;object-fit:cover;border-radius:10px}
.vagas{font-size:13px;font-weight:600;color:var(--d2)}
footer{max-width:640px;margin:0 auto;padding:22px 20px 40px;text-align:center;font-size:14px;color:var(--m)}
footer .cta{background:var(--v);color:var(--c);border-radius:16px;padding:22px 18px;margin-bottom:18px;text-align:left}
footer .cta h3{font:600 20px/1.25 Georgia,serif;margin:0 0 6px;color:var(--c)}
footer .cta p{opacity:.85;font-size:15px}
footer a{color:var(--d2)}footer .cta a.btn{color:var(--v)}
@media(prefers-reduced-motion:reduce){html{scroll-behavior:auto}}
"""

JS = r"""
var L=function(){return document.body.className.indexOf('en')>-1?'en':'pt'};
var MES={pt:['janeiro','fevereiro','março','abril','maio','junho','julho','agosto','setembro','outubro','novembro','dezembro'],en:['January','February','March','April','May','June','July','August','September','October','November','December']};
var DSL={pt:['domingo','segunda','terça','quarta','quinta','sexta','sábado'],en:['Sunday','Monday','Tuesday','Wednesday','Thursday','Friday','Saturday']};
function fd(d,ano){var l=L();return l=='en'?(DSL.en[d.getDay()]+', '+MES.en[d.getMonth()]+' '+d.getDate()):(DSL.pt[d.getDay()]+', '+d.getDate()+' de '+MES.pt[d.getMonth()])}
function $(s,c){return (c||document).querySelector(s)}
function $$(s,c){return Array.prototype.slice.call((c||document).querySelectorAll(s))}
function tx(pt,en){return L()=='en'?en:pt}
function vt(e){return (e.innerText||e.textContent).trim()}
function pn(s){return $(s).value.trim().split(' ')[0]}
function troca(l){$$('[data-en]').forEach(function(e){if(e.dataset.pt==null)e.dataset.pt=e.textContent;e.textContent=l=='en'?e.dataset.en:e.dataset.pt});$$('[data-ph-en]').forEach(function(e){e.placeholder=l=='en'?e.dataset.phEn:e.dataset.phPt})}
$$('.lang button').forEach(function(b){b.onclick=function(){document.body.className=b.dataset.l;document.documentElement.lang=b.dataset.l;troca(b.dataset.l);$$('.lang button').forEach(function(x){x.classList.toggle('on',x===b)});$$('.cal').forEach(function(c){c._r&&c._r()});document.dispatchEvent(new Event('lang'))}});
var vlt=$('#voltar');if(vlt)vlt.onclick=function(e){if(document.referrer&&history.length>1){e.preventDefault();history.back()}};
/* ?tab=mar abre logo esse separador; ?ref=G-AL1 (vindo das páginas de anúncios) segue na mensagem de WhatsApp */
setTimeout(function(){var q=new URLSearchParams(location.search),k=q.get('tab')||'',b=/^[a-z]+$/.test(k)&&$('.tabs [data-tab='+k+']');if(b)b.click();
var o=q.get('ref')||'';if(/^[A-Z]{1,2}(-[A-Z]{2}[0-9]?)?$/.test(o))$$('a[href*="wa.me/351923225607"]').forEach(function(a){a.href+=encodeURIComponent(' (ref. '+o+')')})},0);
if($('.lang')&&(/[?&]l=en/.test(location.search)||/^en\b/i.test(navigator.language||'')&&!/[?&]l=pt/.test(location.search))){$('.lang button[data-l=en]').click()}
/* chips e opções: um grupo por contentor */
$$('.chips,.opcoes').forEach(function(g){g.addEventListener('click',function(e){var b=e.target.closest('.chip,.opc');if(!b||b.disabled)return;e.preventDefault();if(g.hasAttribute('data-multi')){b.classList.toggle('on')}else{$$('.chip,.opc',g).forEach(function(x){x.classList.toggle('on',x===b)})}g.dispatchEvent(new CustomEvent('escolha',{detail:b}))})});
/* separadores */
$$('.tabs').forEach(function(t){t.addEventListener('click',function(e){var b=e.target.closest('button');if(!b)return;$$('button',t).forEach(function(x){x.classList.toggle('on',x===b)});$$(t.dataset.grupo).forEach(function(p){p.classList.toggle('on',p.id===b.dataset.tab)})})});
/* quantidades */
$$('.q').forEach(function(q){var o=$('output',q);q.addEventListener('click',function(e){var b=e.target.closest('button');if(!b)return;var n=+o.value+(b.dataset.d=='+'?1:-1);o.value=Math.max(0,n);q.dispatchEvent(new Event('muda',{bubbles:true}))})});
/* calendário: modo 'range' (chegada e saída) ou 'single' (quatro dias de cada vez, como nos modelos);
   fechado(d) tira o dia da lista, livre(d) diz se ainda há lugar. el.sel guarda a escolha. */
var DC={pt:['dom','seg','ter','qua','qui','sex','sáb'],en:['Sun','Mon','Tue','Wed','Thu','Fri','Sat']};
function mc(d){return MES[L()][d.getMonth()].slice(0,3)}
function dmc(d){return L()=='en'?mc(d)+' '+d.getDate():d.getDate()+' '+mc(d)}
function som(d,n){return new Date(d.getFullYear(),d.getMonth(),d.getDate()+n)}
var SE=['<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M15 5l-7 7 7 7"/></svg>','<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M9 5l7 7-7 7"/></svg>'];
function cal(el,o){var hoje=new Date();hoje.setHours(0,0,0,0);var m=new Date(hoje.getFullYear(),hoje.getMonth(),1),pg=0,um=o.modo!='range';el.sel=[];
 function bt(c,t,dis,on,txt,rot){return '<button type="button" class="'+c+'" data-t="'+t+'"'+(dis?' disabled':'')+' aria-pressed="'+!!on+'" aria-label="'+rot+'">'+txt+'</button>'}
 function noites(a,b){for(var x=a;x<b;x=som(x,1))if(!o.livre(x))return false;return true}
 function quatro(){for(var l=[],n=1;l.length<pg*4+4;n++){var x=som(hoje,n);if(!o.fechado(x))l.push(x)}return l.slice(pg*4)}
 function topo(t,an){return '<div class="cal-top'+(um?' d4':'')+'"><button type="button" data-m="-1" aria-label="'+(um?tx('Dias anteriores','Earlier days'):tx('Mês anterior','Previous month'))+'"'+(an?' disabled':'')+'>'+SE[0]+'</button><b role="status">'+t+'</b><button type="button" data-m="1"'+(um?' class="md"'+(pg>7?' disabled':'')+'>'+tx('Mais dias','More days'):' aria-label="'+tx('Mês seguinte','Next month')+'">')+SE[1]+'</button></div>'}
 function r4(){var l=quatro(),h=topo(l[0].getMonth()!=l[3].getMonth()?dmc(l[0])+tx(' a ',' to ')+dmc(l[3]):tx(l[0].getDate()+' a '+dmc(l[3]),dmc(l[0])+' to '+l[3].getDate()),!pg)+'<div class="d4g">';
  l.forEach(function(x){var c=!o.livre(x),on=el.sel[0]&&+x==+el.sel[0],e=c?tx('cheio','full'):tx('livre','free');h+=bt(on?'sel':'',+x,c,on,DC[L()][x.getDay()]+'<b>'+x.getDate()+'</b><small>'+e+'</small>',fd(x)+', '+e)});return h+'</div>'}
 function rm(){var l=L(),a=el.sel[0],b=el.sel[1],v=function(d){return d?'<span>':'<span class="falta">'},s=function(d){return d?DC[l][d.getDay()]+', '+dmc(d):tx('escolha o dia','choose a day')};
  var h='<div class="vai" role="status">'+v(a)+'<small>'+tx('Chegada','Arrival')+'</small>'+s(a)+'</span>'+v(b)+'<small>'+tx('Saída','Departure')+'</small>'+s(b)+'</span></div>'+topo(MES[l][m.getMonth()]+' '+m.getFullYear(),m<=hoje)+'<div class="cal-g">';
  for(var i=1;i<8;i++)h+='<span class="ds">'+DC[l][i%7]+'</span>';for(i=(m.getDay()+6)%7;i--;)h+='<span></span>';
  for(var d=1,n=new Date(m.getFullYear(),m.getMonth()+1,0).getDate();d<=n;d++){var x=new Date(m.getFullYear(),m.getMonth(),d),ea=a&&+x==+a,eb=b&&+x==+b,sai=a&&!b&&x>a&&noites(a,x),oc=x>hoje&&!o.livre(x)&&!sai&&!eb,c=x<=hoje?'pas':oc?'oc':'';
   if(ea)c+=' sel ini'+(b?' fx':'');else if(eb)c+=' sel fim';else if(b&&x>a&&x<b)c+=' in';
   h+=bt(c,+x,x<=hoje||oc,ea||eb,d,fd(x)+(oc?tx(', ocupado',', booked'):''))}
  return h+'</div>'}
 function r(){var f=document.activeElement,k=f&&el.contains(f)?(f.dataset.t?'[data-t="'+f.dataset.t+'"]':'[data-m="'+f.dataset.m+'"]'):'';el.innerHTML=um?r4():rm();if(k&&(f=$(k,el))&&!f.disabled)f.focus({preventScroll:true})}
 el._r=r;el.classList.add('cal');
 el.addEventListener('click',function(e){var b=e.target.closest('button');if(!b||b.disabled)return;
  if(b.dataset.m){if(um)pg=Math.max(0,pg+ +b.dataset.m);else m=new Date(m.getFullYear(),m.getMonth()+ +b.dataset.m,1);r();return}
  var d=new Date(+b.dataset.t),a=el.sel[0];el.sel=!um&&el.sel.length==1&&d>a&&noites(a,d)?[a,d]:[d];
  r();o.muda&&o.muda(el.sel)});
 if(um){for(var n=1;!el.sel.length;n++){var x=som(hoje,n);if(!o.fechado(x)&&o.livre(x))el.sel=[x]}setTimeout(function(){o.muda&&o.muda(el.sel)},0)}
 r();return el}
/* dias ocupados fixos, iguais para todos os visitantes */
function slotOc(d,i){return (hashDia(d)*997+i*.618)%1<.3}
function hashDia(d){var x=d.getFullYear()*372+d.getMonth()*31+d.getDate();x=(x*2654435761)%4294967296;return x/4294967296}
/* formulários de demonstração: não enviam nada */
$$('form.demo').forEach(function(f){f.addEventListener('submit',function(e){e.preventDefault();if(f.antes&&f.antes()===false)return;var ok=$('#'+f.dataset.ok);if(ok){ok.classList.add('on');f.depois&&f.depois(ok);ok.scrollIntoView({behavior:'smooth',block:'center'})}})});
"""

ICS = '<link rel="icon" type="image/png" sizes="192x192" href="https://postigodigital.pt/favicon-192.png">'


def pagina(slug, *, titulo, desc, modulo, setor, marca, h1, sub, ola, corpo, cta_h, cta_p, wa, js="", bi=True, foto=None):
    """bi=True: página em PT e EN (os textos usam T())."""
    anc = "#online-" + setor
    fx = (f'<span class="pt">Exemplo fictício de {modulo[0]} · por <a href="{SITE}{anc}">Postigo Digital</a></span>'
          f'<span class="en">Fictional example of {modulo[1]} · by <a href="{SITE}en/{anc}">Postigo Digital</a></span>') if bi else \
         f'Exemplo fictício de {modulo[0]} · por <a href="{SITE}{anc}">Postigo Digital</a>'
    lang = '<div class="lang"><button class="on" data-l="pt">PT</button><button data-l="en">EN</button></div>' if bi else ''
    st = f' class="foto" style="background-image:linear-gradient(rgba(20,34,26,.78),rgba(20,34,26,.9)),url(../modelos/img/{foto})"' if foto else ''
    rod = (f'<span class="pt">Exemplo fictício · nomes, dados e fotografias ilustrativos · <a href="{SITE}">postigodigital.pt</a></span>'
           f'<span class="en">Fictional example · illustrative names, data and photos · <a href="{SITE}en/">postigodigital.pt</a></span>') if bi else \
          f'Exemplo fictício · nomes, dados e fotografias ilustrativos · <a href="{SITE}">postigodigital.pt</a>'
    voltar = T("← Voltar ao site", "← Back to the site") if bi else "← Voltar ao site"
    h = f"""<!doctype html>
<html lang="pt">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<meta name="robots" content="noindex,nofollow">
<meta name="color-scheme" content="only light">
<title>{titulo} · Postigo Digital</title>
<meta name="description" content="{html.escape(desc)}">
{ICS}
<style>{CSS}</style>
</head>
<body class="pt">
<div class="faixa">{fx}</div>
<header{st}>
  <a class="voltar" id="voltar" href="{SITE}{anc}">{voltar}</a>
  <div class="top"><span class="marca">{marca}</span>{lang}</div>
  <h1>{h1}</h1>
  <p>{sub}</p>
  <div class="ola">{ola}</div>
</header>
<main>
{corpo}
</main>
<footer>
  <div class="cta">
    <h3>{cta_h}</h3>
    <p>{cta_p}</p>
    <div class="acoes"><a class="btn cl" href="{WA}{wa}" target="_blank" rel="noopener">WhatsApp 923 225 607</a></div>
  </div>
  {rod}
</footer>
<script>{JS}
{js}</script>
</body>
</html>
"""
    os.makedirs(os.path.join(RAIZ, slug), exist_ok=True)
    with open(os.path.join(RAIZ, slug, "index.html"), "w", encoding="utf-8") as f:
        f.write(h)
    print("ok", slug)


def T(pt, en):
    return f'<span class="pt">{pt}</span><span class="en">{en}</span>'


def wa(txt):
    from urllib.parse import quote
    return quote(txt)


def qr_svg(url):
    import segno
    q = segno.make(url, error="m")
    import io
    b = io.BytesIO()
    q.save(b, kind="svg", scale=4, border=2, dark="#1E3227", light="#ffffff", xmldecl=False, svgns=True)
    return b.getvalue().decode()


# ---------------------------------------------------------------- ALOJAMENTOS

def reservas():
    corpo = f"""
<section id="datas">
  <h2><span class="n">1</span>{T("Escolha as datas","Choose your dates")}</h2>
  <div class="sync">{T("Disponibilidade ligada ao Booking e ao Airbnb","Availability linked to Booking and Airbnb")}</div>
  <div id="cal"></div>
  <div class="leg"><s>{T("noite ocupada","night booked")}</s></div>
  <div class="resumo" id="res">{T("Toque no dia de chegada e depois no dia de saída.","Tap your arrival day, then your departure day.")}</div>
</section>
<section id="quarto">
  <h2><span class="n">2</span>{T("Onde quer ficar","Where you'd like to stay")}</h2>
  <div class="opcoes" id="uni">
    <button class="opc on"><div><b>{T("Casa inteira","Whole house")}</b><span>{T("3 quartos · até 6 pessoas","3 bedrooms · up to 6 guests")}</span></div></button>
    <button class="opc"><div><b>{T("Quarto do Freixo","Freixo room")}</b><span>{T("Cama de casal · vista para o vale","Double bed · valley view")}</span></div></button>
    <button class="opc"><div><b>{T("Quarto do Moinho","Mill room")}</b><span>{T("Duas camas · casa de banho privada","Twin beds · private bathroom")}</span></div></button>
  </div>
  <div class="lin2">
    <div><label for="ad">{T("Adultos","Adults")}</label><select id="ad"><option>1</option><option selected>2</option><option>3</option><option>4</option><option>5</option><option>6</option></select></div>
    <div><label for="cr">{T("Crianças","Children")}</label><select id="cr"><option>0</option><option>1</option><option>2</option><option>3</option></select></div>
  </div>
</section>
<section id="pedido">
  <h2><span class="n">3</span>{T("Os seus dados","Your details")}</h2>
  <form class="demo" id="f" data-ok="ok">
    <label for="nm">{T("Nome","Name")}</label><input id="nm" required autocomplete="name">
    <div class="lin2"><div><label for="em">Email</label><input id="em" type="email" required autocomplete="email"></div>
    <div><label for="tl">{T("Telemóvel","Phone")}</label><input id="tl" type="tel" autocomplete="tel"></div></div>
    <label for="ms">{T("Mensagem","Message")} <small>{T("(opcional)","(optional)")}</small></label><textarea id="ms" placeholder=""></textarea>
    <button class="btn cl lg">{T("Pedir reserva","Request booking")}</button>
    <p class="nota">{T("Ainda não paga nada. O alojamento confirma primeiro e combina consigo o pagamento, sem comissões de plataformas.","You don't pay anything yet. The host confirms first and arranges payment with you, with no platform fees.")}</p>
  </form>
  <div class="ok" id="ok"><b>{T("Pedido enviado","Request sent")}</b><span id="okt"></span><p class="nota">{T("Isto é um exemplo: nada foi enviado.","This is an example: nothing was sent.")}</p></div>
</section>
<section class="dono">
  <h2>{T("Do lado do alojamento","On the host's side")}</h2>
  <p>{T("O pedido chega por email e WhatsApp, com tudo o que precisa para responder.","The request arrives by email and WhatsApp, with everything needed to reply.")}</p>
  <div class="not"><small>{T("Novo pedido de reserva · agora","New booking request · now")}</small><b id="dn">Ana Martins</b> · <span id="dd">{T("3 noites","3 nights")}</span><br><span id="dg">{T("Casa inteira · 2 adultos","Whole house · 2 adults")}</span>
  <div class="acoes"><a class="btn" href="#" onclick="return false">{T("Aceitar","Accept")}</a><a class="btn lin" href="#" onclick="return false">{T("Responder","Reply")}</a></div></div>
  <p class="nota">{T("Quando aceita, as datas ficam ocupadas no site e passam para o Booking e o Airbnb pela sincronização de calendários, para evitar reservas em duplicado.","Once accepted, the dates are blocked on the website and passed to Booking and Airbnb through calendar sync, to avoid double bookings.")}</p>
</section>"""
    js = r"""
var c=cal($('#cal'),{modo:'range',livre:function(d){var h=hashDia(d);return !(h<.28||(d.getDay()==6&&h<.5))},muda:mostra});
function mostra(){var s=$('#cal').sel,r=$('#res');if(!s.length){return}
 if(s.length==1){r.innerHTML=L()=='en'?'Arrival: <b>'+fd(s[0])+'</b>. Now tap your departure day.':'Chegada: <b>'+fd(s[0])+'</b>. Agora toque no dia de saída.';return}
 var n=Math.round((s[1]-s[0])/864e5);r.innerHTML=L()=='en'?'<b>'+n+' night'+(n>1?'s':'')+'</b> · '+fd(s[0])+' to '+fd(s[1]):'<b>'+n+' noite'+(n>1?'s':'')+'</b> · de '+fd(s[0])+' a '+fd(s[1]);
 $('#dd').textContent=(L()=='en'?n+(n>1?' nights · ':' night · '):n+(n>1?' noites · ':' noite · '))+s[0].getDate()+'/'+(s[0].getMonth()+1)+'–'+s[1].getDate()+'/'+(s[1].getMonth()+1)}
document.addEventListener('lang',mostra);
$('#f').antes=function(){if($('#cal').sel.length<2){alertar();return false}};
function alertar(){var r=$('#res');r.style.outline='2px solid #E9B25A';r.innerHTML=L()=='en'?'Please choose your arrival and departure days first.':'Escolha primeiro o dia de chegada e o de saída.';location.hash='#datas'}
$('#f').depois=function(){var s=$('#cal').sel,n=$('#nm').value.split(' ')[0];$('#dn').textContent=$('#nm').value;
 var u=$('#uni .on b').innerText;$('#dg').textContent=u+' · '+$('#ad').value+(L()=='en'?' adults':' adultos');
 $('#okt').textContent=L()=='en'?'Thank you, '+n+'. Casa do Freixo will reply by email within 24 hours.':'Obrigado, '+n+'. A Casa do Freixo responde por email em até 24 horas.'};
"""
    pagina("exemplo-reservas", titulo="Exemplo de calendário e reservas diretas",
           desc="Exemplo fictício de calendário com disponibilidade e pedido de reserva direta, sem comissões, feito pela Postigo Digital.",
           modulo=("calendário e reservas diretas", "a calendar with direct booking"), setor="alojamentos", marca="Casa do Freixo",
           h1=T("Reserve diretamente connosco", "Book directly with us"),
           sub=T("Veja as datas livres e envie o pedido em menos de um minuto.", "See the free dates and send your request in under a minute."),
           ola=T("Experimente: escolha datas, um quarto e envie o pedido. Nada é enviado de verdade.", "Try it: pick dates and a room, then send the request. Nothing is really sent."),
           corpo=corpo, js=js, bi=True, foto="refugio-0.jpg",
           cta_h=T("Quer reservas diretas no seu site?", "Want direct bookings on your website?"),
           cta_p=T("O calendário fica no seu site, ligado ao Booking e ao Airbnb. Os hóspedes reservam consigo e a comissão fica em casa.", "The calendar lives on your own website, linked to Booking and Airbnb. Guests book with you and you keep the commission."),
           wa=wa("Olá, gostava de saber mais sobre o calendário e as reservas diretas."))


def checkin():
    corpo = f"""
<section>
  <div class="passos" id="ps"><i class="on"></i><i></i><i></i></div>
  <div class="resumo" style="margin:0 0 6px"><b>{T("Reserva","Booking")} FRX-0412</b> · {T("Casa do Freixo · 2 hóspedes","Casa do Freixo · 2 guests")}<br><span id="dts"></span></div>
  <form class="demo" id="f" data-ok="ok">
  <div id="p1">
    <h2><span class="n">1</span>{T("Hóspede principal","Main guest")}</h2>
    <label for="a1">{T("Nome completo","Full name")}</label><input id="a1" required autocomplete="name">
    <div class="lin2"><div><label for="a2">{T("Data de nascimento","Date of birth")}</label><input id="a2" type="date" required></div>
    <div><label for="a3">{T("Nacionalidade","Nationality")}</label><input id="a3" required list="paises"></div></div>
    <div class="lin2"><div><label for="a4">{T("Documento","ID document")}</label><select id="a4">{O("Cartão de cidadão","ID card")}{O("Passaporte","Passport")}</select></div>
    <div><label for="a5">{T("N.º do documento","Document no.")}</label><input id="a5" required></div></div>
    <label for="a6">{T("País de residência","Country of residence")}</label><input id="a6" required list="paises">
    <datalist id="paises"><option>Portugal</option><option>Espanha</option><option>França</option><option>Reino Unido</option><option>Alemanha</option><option>Brasil</option><option>Países Baixos</option></datalist>
    <button type="button" class="btn cl lg" data-ir="2">{T("Continuar","Continue")}</button>
  </div>
  <div id="p2" hidden>
    <h2><span class="n">2</span>{T("Segundo hóspede","Second guest")}</h2>
    <label for="b1">{T("Nome completo","Full name")}</label><input id="b1">
    <div class="lin2"><div><label for="b2">{T("Data de nascimento","Date of birth")}</label><input id="b2" type="date"></div>
    <div><label for="b3">{T("Nacionalidade","Nationality")}</label><input id="b3" list="paises"></div></div>
    <p class="nota">{T("Os dados pedidos são os que a lei exige ao alojamento para o registo de hóspedes.","We only ask for what the law requires for guest registration.")}</p>
    <div class="acoes"><button type="button" class="btn lin" data-ir="1">{T("Voltar","Back")}</button><button type="button" class="btn cl" data-ir="3" style="flex:1">{T("Continuar","Continue")}</button></div>
  </div>
  <div id="p3" hidden>
    <h2><span class="n">3</span>{T("Chegada","Arrival")}</h2>
    <label>{T("A que horas pensa chegar?","What time do you expect to arrive?")}</label>
    <div class="chips" id="hora"><button class="chip">16h–18h</button><button class="chip on">18h–20h</button><button class="chip">20h–22h</button><button class="chip">{T("Mais tarde","Later")}</button></div>
    <label for="c2">{T("Pedidos especiais","Special requests")} <small>{T("(opcional)","(optional)")}</small></label><textarea id="c2" placeholder=""></textarea>
    <label class="check"><input type="checkbox" required>{T("Aceito as regras da casa e a política de privacidade.","I accept the house rules and the privacy policy.")}</label>
    <div class="acoes"><button type="button" class="btn lin" data-ir="2">{T("Voltar","Back")}</button><button class="btn cl" style="flex:1">{T("Concluir check-in","Complete check-in")}</button></div>
  </div>
  </form>
  <div class="ok" id="ok"><b>{T("Check-in feito","Check-in complete")}</b>{T("Obrigado! No dia da chegada recebe por mensagem o código da chave e o link do guia da casa.","Thank you! On your arrival day you'll get the key code and the house guide link by message.")}<p class="nota">{T("Isto é um exemplo: nada foi enviado nem guardado.","This is an example: nothing was sent or stored.")}</p></div>
</section>
<section class="dono">
  <h2>{T("Do lado do alojamento","On the host's side")}</h2>
  <p>{T("A ficha chega completa antes de o hóspede aparecer. À chegada é só entregar a chave.","The guest form arrives complete before the guest shows up. On arrival, you just hand over the key.")}</p>
  <div class="not"><small>{T("Check-in online recebido","Online check-in received")}</small><b>FRX-0412</b> · {T("2 hóspedes · chegada 18h–20h","2 guests · arrival 6–8 pm")}
  <ul class="lista" style="margin-top:8px"><li><b id="hn">Ana Martins</b><span id="hd">{T("Cartão de cidadão","ID card")} ✓</span></li><li><b>Rui Martins</b><span>{T("Dados completos","Details complete")} ✓</span></li></ul>
  <div class="acoes"><a class="btn" href="#" onclick="return false">{T("Ver ficha","View form")}</a></div></div>
  <p class="nota">{T("Num caso real, os dados ficam guardados com acesso só do alojamento e são apagados no prazo legal.","In a real setup, the data is stored with access for the host only and deleted when the legal period ends.")}</p>
</section>"""
    js = r"""
function datas(){var a=new Date();a.setDate(a.getDate()+9);var b=new Date(a);b.setDate(a.getDate()+3);$('#dts').textContent=fd(a)+' → '+fd(b)}datas();document.addEventListener('lang',datas);
$$('[data-ir]').forEach(function(b){b.onclick=function(){var i=+b.dataset.ir;if(i>1){var vis=$('#p'+(i-1));var bad=$$('input[required]',vis).filter(function(x){return !x.checkValidity()});if(bad.length&&i-1<3&&b.closest('#p'+(i-1))){bad[0].reportValidity();return}}
 [1,2,3].forEach(function(n){$('#p'+n).hidden=n!=i});$$('#ps i').forEach(function(x,k){x.classList.toggle('on',k<i)});$('#ps').scrollIntoView({block:'center'})}});
$('#f').depois=function(){if($('#a1').value)$('#hn').textContent=$('#a1').value;$('#hd').textContent=$('#a4').value+' ✓';$$('#ps i').forEach(function(x){x.classList.add('on')});$('#f').hidden=true};
"""
    pagina("exemplo-checkin", titulo="Exemplo de check-in online",
           desc="Exemplo fictício de check-in online para alojamentos: os dados dos hóspedes chegam antes da chegada. Feito pela Postigo Digital.",
           modulo=("check-in online", "online check-in"), setor="alojamentos", marca="Casa do Freixo",
           h1=T("Faça o check-in antes de chegar", "Check in before you arrive"),
           sub=T("Três passos no telemóvel. À chegada, é só pegar na chave.", "Three quick steps on your phone. On arrival, just pick up the key."),
           ola=T("O hóspede recebe este link alguns dias antes da estadia. Experimente preencher com dados inventados.", "Guests get this link a few days before their stay. Try it with made-up details."),
           corpo=corpo, js=js, bi=True,
           cta_h=T("Quer o check-in online no seu alojamento?", "Want online check-in for your place?"),
           cta_p=T("Menos papelada à chegada e os dados dos hóspedes organizados num só sítio, em várias línguas.", "Less paperwork on arrival and guest details organised in one place, in several languages."),
           wa=wa("Olá, gostava de saber mais sobre o check-in online."))


def avaliacao():
    corpo = f"""
<section>
  <div class="tabs" data-grupo=".tabp"><button class="on" data-tab="al">{T("Alojamento","Guesthouse")}</button><button data-tab="em">{T("Empresa","Business")}</button></div>
  <div class="tabp on" id="al">
    <h2><span class="n">1</span>{T("A mensagem","The message")}</h2>
    <p>{T("No dia a seguir à saída, o hóspede recebe uma mensagem curta, por WhatsApp ou email:","The day after check-out, the guest gets a short message by WhatsApp or email:")}</p>
    <div class="tel"><div class="msg">{T("Olá Ana! Obrigado por ter ficado na Casa do Freixo 🌿 Esperamos que tenha gostado. Se tiver um minuto, a sua opinião ajuda muito outros viajantes: <a href='#pag'>casadofreixo.pt/opiniao</a>","Hi Ana! Thank you for staying at Casa do Freixo 🌿 We hope you enjoyed it. If you have a minute, your review really helps other travellers: <a href='#pag'>casadofreixo.pt/review</a>")}<small>10:02</small></div></div>
  </div>
  <div class="tabp" id="em">
    <h2><span class="n">1</span>{T("A mensagem","The message")}</h2>
    <p>{T("Depois de cada trabalho terminado, o cliente recebe:","After each finished job, the customer gets:")}</p>
    <div class="tel"><div class="msg">{T("Bom dia Sr. Carlos. Obrigado pela confiança na Remodelações Sobral. Se ficou satisfeito com a obra da cozinha, uma avaliação no Google ajuda-nos muito: <a href='#pag'>g.page/sobral/avaliar</a>","Good morning Mr Carlos. Thank you for choosing Remodelações Sobral. If you were happy with your kitchen work, a Google review helps us a lot: <a href='#pag'>g.page/sobral/review</a>")}<small>18:30</small></div></div>
  </div>
</section>
<section id="pag">
  <h2><span class="n">2</span>{T("A página que abre","The page they open")}</h2>
  <div class="resumo" style="margin:0;text-align:center"><b style="font:600 20px Georgia,serif" id="pn">{T("Obrigado pela visita!","Thanks for staying!")}</b><p style="margin-top:6px">{T("Escolha onde prefere deixar a sua opinião:","Choose where you'd like to leave your review:")}</p>
  <div class="opcoes" style="margin-top:10px;text-align:left">
    <a class="opc" href="#" onclick="return false"><div><b>Google</b><span>{T("Abre a página de avaliação diretamente","Opens the review page directly")}</span></div>→</a>
    <a class="opc so-al" href="#" onclick="return false"><div><b>Booking</b><span>{T("Para quem reservou pelo Booking","If you booked through Booking")}</span></div>→</a>
    <a class="opc so-al" href="#" onclick="return false"><div><b>Tripadvisor</b><span>{T("Ajuda quem procura a zona","Helps people exploring the area")}</span></div>→</a>
  </div></div>
  <h3>{T("Ou deixe uma nota só para nós","Or leave a private note just for us")}</h3>
  <form class="demo" data-ok="ok"><textarea required placeholder=""></textarea><button class="btn lg">{T("Enviar nota","Send note")}</button></form>
  <div class="ok" id="ok"><b>{T("Obrigado!","Thank you!")}</b>{T("A nota chega só ao responsável. Isto é um exemplo: nada foi enviado.","The note goes only to the owner. This is an example: nothing was sent.")}</div>
  <p class="nota">{T("A mensagem vai para todos os clientes, como o Google pede: não se escolhe quem pode avaliar.","The message goes to every customer, as Google requires: there's no picking who gets to review.")}</p>
</section>
<section class="dono">
  <h2>{T("Do seu lado","On your side")}</h2>
  <ul class="lista col">
    <li><b>{T("Sem esquecimentos","Nothing forgotten")}</b><span>{T("A mensagem sai no dia certo, com o nome do cliente.","The message goes out on the right day, with the customer's name.")}</span></li>
    <li><b>{T("Um só link","One link")}</b><span>{T("Google, Booking ou outra plataforma, à escolha do cliente.","Google, Booking or another platform, the customer chooses.")}</span></li>
    <li><b>{T("Críticas em privado","Private feedback")}</b><span>{T("Quem quiser deixa uma sugestão diretamente a si.","Anyone can send a suggestion straight to you.")}</span></li>
  </ul>
</section>"""
    js = r"""
function setor(){var e=$('.tabs button.on').dataset.tab=='em';$$('.so-al').forEach(function(x){x.hidden=e});$('#pn').innerHTML=e?(L()=='en'?'Thank you for your trust!':'Obrigado pela confiança!'):(L()=='en'?'Thanks for staying!':'Obrigado pela visita!')}
$('.tabs').addEventListener('click',function(){setTimeout(setor,0)});document.addEventListener('lang',setor);
if(/[?&]s=empresa/.test(location.search))$('.tabs [data-tab=em]').click();
"""
    pagina("exemplo-avaliacao", titulo="Exemplo de pedido de avaliação",
           desc="Exemplo fictício de pedido de avaliação depois da estadia ou do trabalho, para alojamentos e empresas. Feito pela Postigo Digital.",
           modulo=("pedido de avaliação", "a review request"), setor="alojamentos", marca="Casa do Freixo · Remodelações Sobral",
           h1=T("Um pedido simples, na altura certa", "A simple request, at the right time"),
           sub=T("A mensagem e a página que o cliente vê depois da estadia ou do trabalho.", "The message and page your customer sees after their stay or job."),
           ola=T("Veja o exemplo para alojamentos e para empresas nos separadores abaixo.", "See the example for guesthouses and for businesses in the tabs below."),
           corpo=corpo, js=js, bi=True,
           cta_h=T("Quer mais avaliações sem ter de pedir uma a uma?", "Want more reviews without asking one by one?"),
           cta_p=T("Preparamos a mensagem e a página com o seu nome e as suas plataformas.", "We set up the message and page with your name and your platforms."),
           wa=wa("Olá, gostava de saber mais sobre o pedido de avaliação."))


# ---------------------------------------------------------------- NEGÓCIOS

def menu():
    url = "https://demo.postigodigital.pt/exemplo-menu/"
    cats = {
        "ent": (("Entradas", "Starters"), [
            ("Croquetes de alheira", "Alheira croquettes", "Com maionese de mostarda", "With mustard mayo", ""),
            ("Queijo da serra amanteigado", "Creamy mountain cheese", "Com tostas e doce de abóbora", "With toast and pumpkin jam", "V"),
            ("Pataniscas de bacalhau", "Salt cod fritters", "Receita da casa", "House recipe", "")]),
        "pra": (("Pratos", "Mains"), [
            ("Arroz de pato", "Duck rice", "No forno, com chouriço", "Oven-baked, with chouriço", ""),
            ("Polvo à lagareiro", "Octopus lagareiro style", "Com batata a murro", "With crushed potatoes", "SG"),
            ("Caril de grão e legumes", "Chickpea and vegetable curry", "Com arroz basmati", "With basmati rice", "V SG")]),
        "sob": (("Sobremesas", "Desserts"), [
            ("Leite-creme queimado", "Burnt custard", "Feito na hora", "Made to order", "V"),
            ("Bolo de bolacha", "Biscuit cake", "Receita da avó", "Grandma's recipe", "V")]),
    }
    tabs = "".join(f'<button class="{"on" if i == 0 else ""}" data-tab="{k}">{T(*v[0])}</button>' for i, (k, v) in enumerate(cats.items()))
    pans = ""
    for i, (k, v) in enumerate(cats.items()):
        li = ""
        for p, e, dp, de, tg in v[1]:
            tags = "".join(f'<span class="etq">{T("vegetariano" if t == "V" else "sem glúten", "vegetarian" if t == "V" else "gluten-free")}</span>' for t in tg.split())
            li += f'<li data-p="{p}"><div><b>{T(p, e)}</b>{tags}<br><span>{T(dp, de)}</span></div></li>'
        pans += f'<div class="tabp{" on" if i == 0 else ""}" id="{k}"><ul class="lista">{li}</ul></div>'
    pratos = "".join(f'<button class="chip" data-p="{p}">{T(p, e)}</button>' for v in cats.values() for p, e, *_ in v[1])
    corpo = f"""
<section>
  <div class="resumo" style="margin:0 0 14px"><b>{T("Prato do dia","Today's special")}</b> · {T("Cozido à portuguesa (só ao almoço)","Portuguese boiled dinner (lunch only)")}<br><span class="nota">{T("Atualizado hoje às 11h","Updated today at 11 am")}</span></div>
  <div class="tabs" data-grupo=".tabp">{tabs}</div>
  {pans}
  <p class="nota">{T("Alergénios: pergunte ao empregado ou veja a ficha de cada prato.","Allergens: ask your server or see each dish's details.")}</p>
</section>
<section>
  <h2>{T("O código QR","The QR code")}</h2>
  <div style="display:flex;gap:16px;align-items:center"><div style="width:120px;flex:none">{qr_svg(url)}</div>
  <p>{T("Fica na mesa, na montra ou no balcão. Imprime-se uma vez e o menu muda sempre que for preciso.","It sits on the table, in the window or at the counter. Print it once and change the menu whenever you need.")}</p></div>
</section>
<section class="dono">
  <h2>{T("Do lado do restaurante","On the restaurant's side")}</h2>
  <p>{T("Acabou um prato? Marca-se como esgotado no telemóvel e o menu muda logo. Experimente:","Ran out of a dish? Mark it as sold out on your phone and the menu updates at once. Try it:")}</p>
  <div class="chips" data-multi id="esg">{pratos}</div>
  <p class="nota">{T("Também se trocam o prato do dia, os vinhos e as sugestões da época, sem reimprimir nada.","You can also change the special, the wines and seasonal dishes, without reprinting anything.")}</p>
</section>"""
    js = r"""
$('#esg').addEventListener('escolha',function(){var off=$$('#esg .on').map(function(b){return b.dataset.p});
 $$('.tabp li').forEach(function(l){var o=off.indexOf(l.dataset.p)>-1;l.style.opacity=o?.45:1;var t=$('.esg',l);if(o&&!t){l.firstChild.insertAdjacentHTML('beforeend','<span class="etq esg" style="color:#a33;border-color:#e8b4b4"><span class=pt>esgotado</span><span class=en>sold out</span></span>')}if(!o&&t)t.remove()})});
"""
    pagina("exemplo-menu", titulo="Exemplo de menu digital com QR",
           desc="Exemplo fictício de menu digital com código QR, sempre atualizado, feito pela Postigo Digital.",
           modulo=("menu digital com QR", "a digital QR menu"), setor="negocios", marca="Tasca do Pinheiro",
           h1=T("O nosso menu", "Our menu"), sub=T("Sempre atualizado, em português e inglês.", "Always up to date, in Portuguese and English."),
           ola=T("É isto que o cliente vê ao apontar a câmara ao código QR da mesa. Os preços entram no menu real; aqui ficam de fora.", "This is what customers see when they scan the QR code on the table. Real menus show prices; this example leaves them out."),
           corpo=corpo, js=js, bi=True, foto="mesa-1.jpg",
           cta_h=T("Quer o seu menu ou catálogo assim?", "Want your menu or catalogue like this?"),
           cta_p=T("Serve para restaurantes, cafés e lojas: menu, catálogo de produtos ou lista de serviços, sempre certo.", "Works for restaurants, cafés and shops: menu, product catalogue or service list, always correct."),
           wa=wa("Olá, gostava de saber mais sobre o menu ou catálogo digital com QR."))



def O(pt, en, extra=""):
    return f'<option data-en="{en}"{extra}>{pt}</option>'


def PH(pt, en):
    return f'placeholder="{pt}" data-ph-pt="{pt}" data-ph-en="{en}"'


def encomendas():
    prods = [(("Pão de forma caseiro", "Homemade sandwich loaf"), ("Fatiado na hora, se quiser", "Sliced to order, if you like")),
             (("Broa de milho", "Corn bread"), ("Cozida em forno de lenha", "Baked in a wood oven")),
             (("Caixa de 6 pastéis de nata", "Box of 6 custard tarts"), ("Saem do forno às 8h e às 15h", "Fresh from the oven at 8 am and 3 pm")),
             (("Bolo-rei", "King cake"), ("Só nesta época", "Seasonal only")),
             (("Croissants (unidade)", "Croissants (each)"), ("Simples ou com fiambre e queijo", "Plain or with ham and cheese"))]
    li = "".join(f'<li><div><b>{T(*n)}</b><br><span>{T(*d)}</span></div><div class="q"><button type="button" data-d="-" aria-label="−">−</button><output>0</output><button type="button" data-d="+" aria-label="+">+</button></div></li>' for n, d in prods)
    serv = [(("Corte e brushing", "Cut and blow-dry"), "45 min"), (("Corte masculino", "Men's cut"), "30 min"),
            (("Coloração", "Colour"), "1h30"), (("Manicure", "Manicure"), "45 min")]
    sv = "".join(f'<button class="opc{" on" if i == 0 else ""}"><div><b>{T(*n)}</b><span>{d}</span></div></button>' for i, (n, d) in enumerate(serv))
    corpo = f"""
<section>
  <div class="tabs" data-grupo=".tabp"><button class="on" data-tab="enc">{T("Encomenda","Order")}</button><button data-tab="mar">{T("Marcação","Appointment")}</button></div>
  <div class="tabp on" id="enc">
    <h2>{T("Padaria Trigo Velho","Trigo Velho Bakery")}</h2>
    <p>{T("Escolha o que quer levantar. A encomenda fica pronta à hora marcada.","Choose what you'd like to pick up. Your order will be ready at the time you choose.")}</p>
    <ul class="lista" id="prods">{li}</ul>
    <h3>{T("Quando levanta?","When will you pick it up?")}</h3>
    <div id="dia1"></div>
    <div class="chips hrs" id="per1" style="margin-top:12px"><button class="chip">8h–10h</button><button class="chip on">10h–12h</button><button class="chip">15h–17h</button><button class="chip">17h–19h</button></div>
    <form class="demo" id="f1" data-ok="ok1">
      <div class="lin2"><div><label for="n1">{T("Nome","Name")}</label><input id="n1" required></div><div><label for="t1">{T("Telemóvel","Phone")}</label><input id="t1" type="tel" required></div></div>
      <div class="resumo" id="r1"></div>
      <button class="btn cl lg">{T("Fazer encomenda","Place order")}</button>
      <p class="nota">{T("Paga ao levantar, na loja.","You pay when you pick it up, in the shop.")}</p>
    </form>
    <div class="ok" id="ok1"><b>{T("Encomenda recebida","Order received")}</b><span id="o1"></span><p class="nota">{T("Isto é um exemplo: nada foi enviado.","This is an example: nothing was sent.")}</p></div>
  </div>
  <div class="tabp" id="mar">
    <h2>{T("Salão Glicínia","Glicínia Salon")}</h2>
    <p>{T("Escolha o serviço, o dia e a hora. Recebe um lembrete na véspera.","Choose the service, day and time. You'll get a reminder the day before.")}</p>
    <div class="opcoes" id="sv">{sv}</div>
    <h3>{T("Dia","Day")}</h3><div id="cal2"></div>
    <h3>{T("Hora","Time")}</h3><div class="chips hrs" id="horas"><span class="nota">{T("Escolha primeiro o dia.","Choose a day first.")}</span></div>
    <form class="demo" id="f2" data-ok="ok2">
      <div class="lin2"><div><label for="n2">{T("Nome","Name")}</label><input id="n2" required></div><div><label for="t2">{T("Telemóvel","Phone")}</label><input id="t2" type="tel" required></div></div>
      <div class="resumo" id="r2">{T("Escolha o dia e a hora.","Choose the day and time.")}</div>
      <button class="btn cl lg">{T("Marcar","Book")}</button>
    </form>
    <div class="ok" id="ok2"><b>{T("Marcação feita","Appointment booked")}</b><span id="o2"></span><p class="nota">{T("Isto é um exemplo: nada foi marcado.","This is an example: nothing was booked.")}</p></div>
  </div>
</section>
<section class="dono">
  <h2>{T("Do lado do negócio","On the business side")}</h2>
  <p>{T("Cada pedido chega por WhatsApp ou email, e há uma lista do dia para consultar ao balcão.","Each request arrives by WhatsApp or email, and there's a daily list to check at the counter.")}</p>
  <div class="not"><small>{T("Encomendas para levantar hoje","Orders to collect today")}</small>
  <ul class="lista"><li><b>Marta S.</b><span>{T("10h–12h · 2 broas, 1 caixa de pastéis","10–12 · 2 corn breads, 1 box of tarts")}</span></li><li><b>João P.</b><span>{T("15h–17h · 1 bolo-rei","3–5 pm · 1 king cake")}</span></li></ul></div>
  <div class="not"><small>{T("Agenda de amanhã","Tomorrow's schedule")}</small>
  <ul class="lista"><li><b>9h30 · Inês R.</b><span>{T("Corte e brushing","Cut and blow-dry")}</span></li><li><b>11h00 · Paula M.</b><span>{T("Coloração","Colour")}</span></li></ul></div>
  <p class="nota">{T("Os dias de folga, as férias e a hora de fecho definem-se uma vez e o site já não deixa marcar nesses dias.","Days off, holidays and closing time are set once, and the site won't take bookings on those days.")}</p>
</section>"""
    js = r"""
cal($('#dia1'),{modo:'single',fechado:function(d){return !d.getDay()},livre:function(d){return hashDia(d)>.12}});document.addEventListener('lang',tot);
function tot(){var it=[];$$('#prods li').forEach(function(l){var n=+$('output',l).value;if(n)it.push(n+'× '+vt($('b',l)))});$('#r1').innerHTML=it.length?'<b>'+tx('A sua encomenda:','Your order:')+'</b> '+it.join(', '):tx('Ainda não escolheu nenhum produto.','You haven\'t chosen anything yet.');return it}
tot();$('#prods').addEventListener('muda',tot);
$('#f1').antes=function(){if(!tot().length){$('#r1').style.outline='2px solid #E9B25A';return false}};
$('#f1').depois=function(){var p=vt($('#per1 .on')),d=fd($('#dia1').sel[0]);$('#o1').textContent=tx('Obrigado, '+pn('#n1')+'. Fica pronta '+d+', no período das '+p.replace('–',' às ')+'. Avisamos por mensagem se faltar alguma coisa.','Thank you, '+pn('#n1')+'. It will be ready '+'on '+d+', between '+p.replace('–',' and ')+'. We\'ll message you if anything is missing.')};
cal($('#cal2'),{modo:'single',fechado:function(d){return d.getDay()<2},livre:function(d){return hashDia(d)>.15},muda:function(s){var h='';['9h30','10h15','11h00','14h30','15h15','16h00','17h30'].forEach(function(x,i){h+='<button class="chip" '+(slotOc(s[0],i)?'disabled':'')+'>'+x+'</button>'});h+='<span class="nota"><span class="pt">As horas riscadas já estão ocupadas.</span><span class="en">Times crossed out are taken.</span></span>';$('#horas').innerHTML=h;r2()}});
$('#horas').addEventListener('escolha',r2);$('#sv').addEventListener('escolha',r2);document.addEventListener('lang',r2);
function r2(){var s=$('#cal2').sel,h=$('#horas .on');$('#r2').innerHTML='<b>'+vt($('#sv .on b'))+'</b>'+(s.length?' · '+fd(s[0]):'')+(h?' · '+h.textContent:'')}
$('#f2').antes=function(){if(!$('#cal2').sel.length||!$('#horas .on')){$('#r2').style.outline='2px solid #E9B25A';return false}};
$('#f2').depois=function(){$('#o2').textContent=vt($('#sv .on b'))+' · '+fd($('#cal2').sel[0])+tx(', às ',', at ')+$('#horas .on').textContent+tx('. Recebe um lembrete por mensagem na véspera.','. You\'ll get a reminder by message the day before.')};
"""
    pagina("exemplo-encomendas", titulo="Exemplo de marcações e encomendas online",
           desc="Exemplo fictício de encomendas e marcações online para negócios locais, feito pela Postigo Digital.",
           modulo=("marcações e encomendas online", "online orders and bookings"), setor="negocios", marca="Trigo Velho · Glicínia",
           h1=T("Os clientes marcam e encomendam a qualquer hora", "Customers book and order any time"),
           sub=T("Mesmo com a loja fechada, o pedido fica feito e chega até si.", "Even when you're closed, the request is made and reaches you."),
           ola=T("Dois exemplos: uma padaria que recebe encomendas e um salão que recebe marcações. Experimente os dois.", "Two examples: a bakery taking orders and a salon taking appointments. Try both."),
           corpo=corpo, js=js, foto="balcao-1.jpg",
           cta_h=T("Quer marcações ou encomendas no seu site?", "Want bookings or orders on your website?"),
           cta_p=T("Adaptamos aos seus produtos ou serviços, ao horário e à forma como prefere receber os pedidos.", "We adapt it to your products or services, your opening hours and how you like to receive requests."),
           wa=wa("Olá, gostava de saber mais sobre marcações ou encomendas online."))


def vales():
    corpo = f"""
<section>
  <h2><span class="n">1</span>{T("Escolha o vale","Choose a voucher")}</h2>
  <div class="opcoes" id="tipo">
    <button class="opc on"><div><b>{T("Lanche para dois","Afternoon tea for two")}</b><span>{T("Dois cafés ou chás e dois bolos à escolha","Two coffees or teas and two cakes of your choice")}</span></div></button>
    <button class="opc"><div><b>{T("Bolo de aniversário","Birthday cake")}</b><span>{T("Um bolo inteiro, por encomenda","A whole cake, made to order")}</span></div></button>
    <button class="opc"><div><b>{T("Workshop de pastelaria","Pastry workshop")}</b><span>{T("Uma manhã na cozinha connosco","A morning in the kitchen with us")}</span></div></button>
  </div>
</section>
<section>
  <h2><span class="n">2</span>{T("Personalize","Personalise it")}</h2>
  <form class="demo" id="f" data-ok="ok">
    <div class="lin2"><div><label for="pa">{T("Para","To")}</label><input id="pa" required {PH("Mãe","Mum")}></div><div><label for="de">{T("De","From")}</label><input id="de" required {PH("Rita","Rita")}></div></div>
    <label for="me">{T("Mensagem","Message")}</label><textarea id="me" {PH("Feliz Natal! Um miminho para quando lhe apetecer.","Merry Christmas! A little treat for whenever you like.")}></textarea>
    <label>{T("Como envia?","How will you send it?")}</label>
    <div class="chips" id="env"><button class="chip on">{T("Por WhatsApp numa data","By WhatsApp on a date")}</button><button class="chip">{T("Por email","By email")}</button><button class="chip">{T("Imprimo eu","I'll print it")}</button></div>
    <h3>{T("Pré-visualização","Preview")}</h3>
    <div id="vale" style="background:linear-gradient(135deg,#1E3227,#2B4536);color:#F3EEE3;border-radius:16px;padding:20px;position:relative;overflow:hidden">
      <div style="font:600 12px system-ui;letter-spacing:.14em;text-transform:uppercase;color:#E9B25A">{T("Vale de oferta","Gift voucher")} · Doces da Rosa</div>
      <div id="vt" style="font:600 24px/1.2 Georgia,serif;margin:10px 0 6px"></div>
      <div id="vm" style="opacity:.9;font-size:15px"></div>
      <div style="display:flex;justify-content:space-between;margin-top:16px;font-size:13px;opacity:.8"><span id="vpd"></span><span>VAL-2412-07</span></div>
    </div>
    <button class="btn cl lg">{T("Comprar vale","Buy voucher")}</button>
    <p class="nota">{T("O pagamento combina-se como o negócio preferir: MB WAY, transferência ou na loja.","Payment is arranged the way the business prefers: MB WAY, bank transfer or in the shop.")}</p>
  </form>
  <div class="ok" id="ok"><b>{T("Vale pronto","Voucher ready")}</b>{T("Num caso real, o vale segue com um código único depois de confirmado o pagamento. Isto é um exemplo: nada foi enviado.","In a real setup, the voucher is sent with a unique code once payment is confirmed. This is an example: nothing was sent.")}</div>
</section>
<section class="dono">
  <h2>{T("Do lado do negócio","On the business side")}</h2>
  <p>{T("Quando o cliente aparece, confirma-se o código e o vale fica marcado como usado.","When the customer comes in, you check the code and the voucher is marked as used.")}</p>
  <div class="not"><small>{T("Validar vale","Check voucher")}</small><div class="lin2"><input id="cod" value="VAL-2412-07" aria-label="Código"><button class="btn" id="val" type="button">{T("Confirmar","Check")}</button></div><div id="vr" class="nota"></div></div>
  <p class="nota">{T("Vende-se mais no Natal, no Dia da Mãe e em aniversários, sem papel nem trocos.","Popular at Christmas, on Mother's Day and for birthdays, with no paper or change.")}</p>
</section>"""
    js = r"""
function v(id){var e=$('#'+id);return e.value||e.placeholder}
function pv(){$('#vt').textContent=vt($('#tipo .on b'));$('#vm').textContent='“'+v('me')+'”';$('#vpd').textContent=tx('Para ','To ')+v('pa')+tx(' · de ',' · from ')+v('de')}
['pa','de','me'].forEach(function(i){$('#'+i).oninput=pv});$('#tipo').addEventListener('escolha',pv);document.addEventListener('lang',pv);pv();
var usado=false;$('#val').onclick=function(){var ok=/^VAL-2412-07$/i.test($('#cod').value.trim());$('#vr').innerHTML=!ok?tx('Código não encontrado.','Code not found.'):usado?tx('⚠️ Este vale já foi usado.','⚠️ This voucher has already been used.'):tx('✓ Válido: ','✓ Valid: ')+vt($('#tipo .on b'))+tx('. Marcado como usado.','. Marked as used.');if(ok)usado=true};
"""
    pagina("exemplo-vales", titulo="Exemplo de vales de oferta",
           desc="Exemplo fictício de vales de oferta online para negócios locais, feito pela Postigo Digital.",
           modulo=("vales de oferta", "gift vouchers"), setor="negocios", marca="Doces da Rosa",
           h1=T("Ofereça um vale da Doces da Rosa", "Give a Doces da Rosa voucher"),
           sub=T("Para o Natal, aniversários e datas especiais.", "For Christmas, birthdays and special days."),
           ola=T("Escolha um vale, escreva a mensagem e veja como fica. Nada é comprado nem enviado.", "Pick a voucher, write a message and see how it looks. Nothing is bought or sent."),
           corpo=corpo, js=js, foto="balcao-3.jpg",
           cta_h=T("Quer vender vales de oferta no seu site?", "Want to sell gift vouchers on your website?"),
           cta_p=T("Os vales levam o seu nome e as suas cores, com código único para validar ao balcão.", "Vouchers carry your name and colours, with a unique code to check at the counter."),
           wa=wa("Olá, gostava de saber mais sobre os vales de oferta."))


def avisos():
    corpo = f"""
<section>
  <div class="tabs" data-grupo=".tabp"><button class="on" data-tab="neg">{T("Negócio","Business")}</button><button data-tab="ins">{T("Instituição","Institution")}</button></div>
  <div class="tabp on" id="neg">
    <h2>{T("Quinta das Romãs · produtos da época","Quinta das Romãs · seasonal produce")}</h2>
    <p>{T("Quer saber quando há morangos, compotas novas ou horários especiais? Inscreva-se e avisamos.","Want to know when strawberries, new jams or special opening hours are on? Sign up and we'll let you know.")}</p>
    <label>{T("O que quer receber?","What would you like to receive?")}</label>
    <div class="chips" data-multi><button class="chip on">{T("Produtos da época","Seasonal produce")}</button><button class="chip on">{T("Promoções","Offers")}</button><button class="chip">{T("Horários especiais","Special opening hours")}</button></div>
    <h3>{T("Um aviso típico","A typical message")}</h3>
    <div class="tel"><div class="msg">{T("🍓 Já há morangos da quinta! Esta semana na banca de sábado e por encomenda até sexta. Responda SAIR para deixar de receber.","🍓 Our farm strawberries are in! At the Saturday stall this week, and to order until Friday. Reply STOP to unsubscribe.")}<small>09:15</small></div></div>
  </div>
  <div class="tabp" id="ins">
    <h2>{T("Junta de Freguesia de Vale do Freixo","Vale do Freixo Parish Council")}</h2>
    <p>{T("Receba os avisos importantes da freguesia no telemóvel ou no email.","Get important parish notices on your phone or by email.")}</p>
    <label>{T("O que quer receber?","What would you like to receive?")}</label>
    <div class="chips" data-multi><button class="chip on">{T("Cortes de água e estradas","Water cuts and road works")}</button><button class="chip on">{T("Avisos importantes","Important notices")}</button><button class="chip">{T("Agenda cultural","What's on")}</button><button class="chip">{T("Atividades seniores","Activities for seniors")}</button></div>
    <h3>{T("Um aviso típico","A typical message")}</h3>
    <div class="tel"><div class="msg">{T("⚠️ Corte de água na Rua da Igreja amanhã, das 9h às 13h, para reparação da conduta. Pedimos desculpa pelo incómodo.","⚠️ Water will be off on Rua da Igreja tomorrow, 9 am to 1 pm, for pipe repairs. Sorry for the inconvenience.")}<small>17:40</small></div></div>
  </div>
  <form class="demo" data-ok="ok" style="margin-top:6px">
    <div class="lin2"><div><label for="n">{T("Nome","Name")}</label><input id="n" required></div><div><label for="c">{T("Telemóvel ou email","Phone or email")}</label><input id="c" required></div></div>
    <label class="check" style="margin-top:12px"><input type="checkbox" required>{T("Aceito receber avisos. Posso sair a qualquer momento.","I agree to receive messages. I can unsubscribe at any time.")}</label>
    <button class="btn cl lg">{T("Quero receber avisos","Sign me up")}</button>
  </form>
  <div class="ok" id="ok"><b>{T("Inscrição feita","You're signed up")}</b>{T("Vai receber só o que escolheu, e pode sair quando quiser. Isto é um exemplo: nada foi guardado.","You'll only get what you chose, and you can leave whenever you like. This is an example: nothing was saved.")}</div>
</section>
<section class="dono">
  <h2>{T("Do seu lado","On your side")}</h2>
  <ul class="lista col">
    <li><b>{T("Lista sempre em ordem","A tidy list")}</b><span>{T("Quem se inscreve entra; quem sai, sai. Sem números perdidos em papéis.","People who sign up are in; people who leave are out. No numbers lost on scraps of paper.")}</span></li>
    <li><b>{T("Por temas","By topic")}</b><span>{T("Cada aviso vai só a quem pediu aquele tema.","Each message goes only to people who asked for that topic.")}</span></li>
    <li><b>{T("Com consentimento","With consent")}</b><span>{T("Cada inscrição guarda a data e o que a pessoa aceitou, como pede a proteção de dados.","Each sign-up records the date and what the person agreed to, as data protection rules require.")}</span></li>
  </ul>
</section>"""
    js = "if(/[?&]s=inst/.test(location.search))$('.tabs [data-tab=ins]').click();"
    pagina("exemplo-avisos", titulo="Exemplo de avisos por WhatsApp ou email",
           desc="Exemplo fictício de inscrição para avisos por WhatsApp ou email, para negócios e instituições. Feito pela Postigo Digital.",
           modulo=("avisos por WhatsApp ou email", "WhatsApp or email updates"), setor="negocios", marca="Quinta das Romãs · Vale do Freixo",
           h1=T("Avisos para quem os quer receber", "Updates for people who want them"),
           sub=T("Novidades, promoções ou avisos importantes, no telemóvel.", "News, offers or important notices, on your phone."),
           ola=T("Veja o exemplo para um negócio e para uma junta de freguesia nos separadores abaixo.", "See the example for a business and for a parish council in the tabs below."),
           corpo=corpo, js=js,
           cta_h=T("Quer avisar os seus clientes ou a população assim?", "Want to keep your customers or residents informed like this?"),
           cta_p=T("Preparamos o formulário de inscrição no seu site e a forma simples de enviar os avisos.", "We set up the sign-up form on your website and a simple way to send the messages."),
           wa=wa("Olá, gostava de saber mais sobre os avisos por WhatsApp ou email."))


# ---------------------------------------------------------------- EMPRESAS

def orcamento():
    tps = [("Cozinha", "Kitchen"), ("Casa de banho", "Bathroom"), ("Pintura", "Painting"), ("Telhado", "Roof"), ("Pavimentos", "Flooring"), ("Outro", "Other")]
    chips = "".join(f'<button class="chip{" on" if i == 0 else ""}">{T(*t)}</button>' for i, t in enumerate(tps))
    corpo = f"""
<section>
  <div class="passos"><i class="on"></i><i class="on"></i><i class="on"></i></div>
  <form class="demo" id="f" data-ok="ok">
    <h2><span class="n">1</span>{T("Que trabalho precisa?","What work do you need?")}</h2>
    <div class="chips" id="tp">{chips}</div>
    <label for="ds">{T("Descreva em poucas palavras","Describe it in a few words")}</label><textarea id="ds" required {PH("Ex.: remodelar cozinha com cerca de 10 m², trocar bancada e azulejos.","E.g. renovate a kitchen of about 10 m², replace worktop and tiles.")}></textarea>
    <h2 style="margin-top:20px"><span class="n">2</span>{T("Fotografias","Photos")}</h2>
    <p>{T("Fotografias do espaço ajudam a dar um orçamento mais certo, muitas vezes sem visita.","Photos of the space help give a more accurate quote, often without a visit.")}</p>
    <label class="btn lin" style="display:inline-flex;margin:0" for="ft">📷 {T("Juntar fotografias","Add photos")}</label><input id="ft" type="file" accept="image/*" multiple hidden>
    <div class="fotos" id="fts"></div>
    <p class="nota">{T("As fotografias só aparecem no seu ecrã: neste exemplo, nada sai do telemóvel.","Photos only show on your screen: in this example, nothing leaves your phone.")}</p>
    <h2 style="margin-top:20px"><span class="n">3</span>{T("Onde e quando","Where and when")}</h2>
    <div class="lin2"><div><label for="lc">{T("Concelho","Town")}</label><input id="lc" required></div>
    <div><label for="ur">{T("Para quando?","When for?")}</label><select id="ur">{O("Sem pressa","No rush")}{O("Próximo mês","Next month")}{O("Urgente","Urgent")}</select></div></div>
    <div class="lin2"><div><label for="nm">{T("Nome","Name")}</label><input id="nm" required></div><div><label for="tl">{T("Telemóvel","Phone")}</label><input id="tl" type="tel" required></div></div>
    <label>{T("Prefere que o contactemos por","How should we contact you?")}</label>
    <div class="chips" id="pref"><button class="chip on">{T("Telefone","Phone")}</button><button class="chip">WhatsApp</button><button class="chip">Email</button></div>
    <button class="btn cl lg">{T("Pedir orçamento","Request a quote")}</button>
  </form>
  <div class="ok" id="ok"><b>{T("Pedido recebido","Request received")}</b><span id="okt"></span><p class="nota">{T("Isto é um exemplo: nada foi enviado.","This is an example: nothing was sent.")}</p></div>
</section>
<section class="dono">
  <h2>{T("Do lado da empresa","On the company's side")}</h2>
  <p>{T("O pedido chega completo: o que é, onde, para quando e com fotografias. Dá para responder logo ou marcar só as visitas que valem a pena.","The request arrives complete: what, where, when, with photos. You can reply straight away or only book the visits worth making.")}</p>
  <div class="not"><small>{T("Novo pedido de orçamento","New quote request")}</small><b id="dt">{T("Cozinha","Kitchen")}</b> · <span id="dl">Viseu</span> · <span id="du">{T("Sem pressa","No rush")}</span><br><span id="dd" style="color:#4E5D53">{T("Remodelar cozinha com cerca de 10 m².","Renovate a kitchen of about 10 m².")}</span>
  <div class="fotos" id="dfts"><img src="../modelos/img/refugio-2.jpg" alt=""><img src="../modelos/img/luminosa-2.jpg" alt=""></div>
  <div class="acoes"><a class="btn" href="#" onclick="return false">{T("Ligar","Call")}</a><a class="btn lin" href="#" onclick="return false">{T("Marcar visita","Book a visit")}</a></div></div>
</section>"""
    js = r"""
$('#ft').onchange=function(){var h='';Array.prototype.slice.call(this.files,0,6).forEach(function(f){h+='<img src="'+URL.createObjectURL(f)+'" alt="">'});$('#fts').innerHTML=h};
$('#f').depois=function(){$('#okt').textContent=tx('Obrigado, '+pn('#nm')+'. Respondemos em até 2 dias úteis, por '+vt($('#pref .on')).toLowerCase()+'.','Thank you, '+pn('#nm')+'. We\'ll reply within 2 working days, by '+vt($('#pref .on')).toLowerCase()+'.');
 $('#dt').textContent=vt($('#tp .on'));$('#dl').textContent=$('#lc').value;$('#du').textContent=$('#ur').value;$('#dd').textContent=$('#ds').value;if($('#fts').innerHTML)$('#dfts').innerHTML=$('#fts').innerHTML};
"""
    pagina("exemplo-orcamento", titulo="Exemplo de pedido de orçamento com fotografias",
           desc="Exemplo fictício de pedido de orçamento com fotografias para empresas de obras e serviços, feito pela Postigo Digital.",
           modulo=("pedido de orçamento com fotografias", "a quote request with photos"), setor="empresas", marca="Remodelações Sobral",
           h1=T("Peça o seu orçamento", "Request a quote"),
           sub=T("Explique o trabalho e junte fotografias. Respondemos em até 2 dias úteis.", "Describe the job and add photos. We reply within 2 working days."),
           ola=T("Experimente com dados inventados. Pode juntar fotografias do telemóvel: ficam só no seu ecrã.", "Try it with made-up details. You can add photos from your phone: they stay on your screen."),
           corpo=corpo, js=js, foto="obra-0.jpg",
           cta_h=T("Quer pedidos de orçamento mais completos?", "Want more complete quote requests?"),
           cta_p=T("Adaptamos as perguntas aos seus trabalhos, para chegar ao primeiro contacto com tudo o que precisa.", "We tailor the questions to your work, so the first contact already has everything you need."),
           wa=wa("Olá, gostava de saber mais sobre o pedido de orçamento com fotografias."))


TIPOS = {"Interiores": "Interiors", "Exteriores": "Outdoor", "Fachadas": "Façades"}


def obras():
    obs = [(("Muro em pedra à vista", "Exposed stone wall"), "Exteriores", "Viseu", "obra-1.jpg", ("Reconstrução de muro de suporte com pedra da região. 3 semanas.", "Retaining wall rebuilt with local stone. 3 weeks.")),
           (("Sala remodelada", "Living room makeover"), "Interiores", "Mangualde", "refugio-2.jpg", ("Pavimento, pintura e iluminação nova. 2 semanas.", "New flooring, paint and lighting. 2 weeks.")),
           (("Moradia recuperada", "Restored house"), "Fachadas", "Tondela", "refugio-0.jpg", ("Reboco, caixilharia e pintura exterior. 6 semanas.", "Rendering, window frames and exterior paint. 6 weeks.")),
           (("Quarto com casa de banho", "Bedroom with en suite"), "Interiores", "Viseu", "luminosa-2.jpg", ("Remodelação completa de quarto e casa de banho. 4 semanas.", "Full bedroom and bathroom renovation. 4 weeks.")),
           (("Varanda e caixilharia", "Balcony and windows"), "Fachadas", "Nelas", "luminosa-1.jpg", ("Novo pavimento exterior e janelas com corte térmico. 10 dias.", "New outdoor flooring and thermal-break windows. 10 days.")),
           (("Muro de vedação", "Boundary wall"), "Exteriores", "Mangualde", "obra-2.jpg", ("Muro em pedra com 40 m de comprimento. 4 semanas.", "40 m stone wall. 4 weeks.")),
           (("Preparação de terreno", "Site preparation"), "Exteriores", "Tondela", "obra-3.jpg", ("Limpeza, terraplanagem e drenagem. 1 semana.", "Clearing, levelling and drainage. 1 week."))]
    cards = "".join(f'<div class="card" data-t="{t}" data-z="{z}"><img src="../modelos/img/{img}" alt="" loading="lazy"><div><b>{T(*n)}</b><span><span class="etq" style="margin:0 6px 0 0">{T(t, TIPOS[t])}</span>{z} · {T(*d)}</span></div></div>' for n, t, z, img, d in obs)
    ft = "".join(f'<button class="chip" data-v="{k}">{T(k, v)}</button>' for k, v in TIPOS.items())
    corpo = f"""
<section>
  <h2>{T("Trabalhos feitos","Our work")}</h2>
  <label>{T("Tipo","Type")}</label>
  <div class="chips" id="ft"><button class="chip on" data-v="">{T("Todos","All")}</button>{ft}</div>
  <label>{T("Zona","Area")}</label>
  <div class="chips" id="fz"><button class="chip on" data-v="">{T("Todas","All")}</button><button class="chip" data-v="Viseu">Viseu</button><button class="chip" data-v="Mangualde">Mangualde</button><button class="chip" data-v="Tondela">Tondela</button><button class="chip" data-v="Nelas">Nelas</button></div>
  <p class="nota" id="cont"></p>
  <div class="cards" id="cards">{cards}</div>
</section>
<section>
  <h2>{T("Tem um trabalho parecido?","Got a similar job?")}</h2>
  <p>{T("Peça orçamento a partir de qualquer trabalho da galeria. O pedido já leva a referência.","Request a quote from any job in the gallery. The request includes the reference.")}</p>
  <div class="acoes"><a class="btn cl" href="../exemplo-orcamento/">{T("Ver o pedido de orçamento","See the quote request")}</a></div>
</section>
<section class="dono">
  <h2>{T("Do lado da empresa","On the company's side")}</h2>
  <p>{T("No fim de cada obra, juntam-se 3 ou 4 fotografias, o tipo e a zona. A galeria organiza-se sozinha e quem procura um trabalho parecido encontra-o depressa.","After each job, you add 3 or 4 photos, the type and the area. The gallery sorts itself, and anyone looking for similar work finds it quickly.")}</p>
  <p class="nota">{T("Cada trabalho também ajuda a empresa a aparecer no Google quando alguém procura esse serviço naquela zona.","Each job also helps the company show up on Google when someone searches for that service in that area.")}</p>
</section>"""
    js = r"""
function filtra(){var t=$('#ft .on').dataset.v,z=$('#fz .on').dataset.v,n=0;$$('#cards .card').forEach(function(c){var v=(!t||c.dataset.t==t)&&(!z||c.dataset.z==z);c.hidden=!v;if(v)n++});$('#cont').textContent=n?n+(L()=='en'?(n>1?' jobs':' job'):(n>1?' trabalhos':' trabalho')):tx('Ainda não há trabalhos com estes filtros.','No jobs match these filters yet.')}
$('#ft').addEventListener('escolha',filtra);$('#fz').addEventListener('escolha',filtra);document.addEventListener('lang',filtra);filtra();
"""
    pagina("exemplo-obras", titulo="Exemplo de galeria de obras por tipo e zona",
           desc="Exemplo fictício de galeria de obras organizada por tipo e zona, feita pela Postigo Digital.",
           modulo=("galeria de obras por tipo e zona", "a project gallery by type and area"), setor="empresas", marca="Remodelações Sobral",
           h1=T("Obras que já fizemos", "Work we've done"), sub=T("Filtre por tipo de trabalho e por zona.", "Filter by type of work and by area."),
           ola=T("As fotografias são ilustrativas. Num site real, entram as obras da própria empresa.", "Photos are illustrative. On a real site, the company's own projects go here."),
           corpo=corpo, js=js,
           cta_h=T("Quer mostrar os seus trabalhos assim?", "Want to show your work like this?"),
           cta_p=T("Organizamos as suas obras por tipo e zona, com fotografias, para quem procura algo parecido.", "We organise your projects by type and area, with photos, for people looking for something similar."),
           wa=wa("Olá, gostava de saber mais sobre a galeria de obras."))


def visita():
    corpo = f"""
<section>
  <h2><span class="n">1</span>{T("Motivo da visita","Reason for the visit")}</h2>
  <div class="opcoes" id="mt">
    <button class="opc on"><div><b>{T("Avaria","Breakdown")}</b><span>{T("Algo deixou de funcionar","Something stopped working")}</span></div></button>
    <button class="opc"><div><b>{T("Manutenção","Maintenance")}</b><span>{T("Limpeza e revisão anual","Annual cleaning and service")}</span></div></button>
    <button class="opc"><div><b>{T("Instalação nova","New installation")}</b><span>{T("Ar condicionado, bomba de calor ou caldeira","Air conditioning, heat pump or boiler")}</span></div></button>
  </div>
  <label for="cp">{T("Código postal","Postcode")}</label>
  <div class="lin2"><input id="cp" inputmode="numeric" placeholder="3500-000" maxlength="8"><button class="btn lin" type="button" id="vz">{T("Verificar zona","Check area")}</button></div>
  <div class="nota" id="zr"></div>
</section>
<section>
  <h2><span class="n">2</span>{T("Escolha o dia","Choose a day")}</h2>
  <div id="cal"></div>
  <label>{T("Período","Time of day")}</label>
  <div class="chips" id="pr"><button class="chip on">{T("Manhã (9h–13h)","Morning (9 am–1 pm)")}</button><button class="chip">{T("Tarde (14h–18h)","Afternoon (2–6 pm)")}</button></div>
</section>
<section>
  <h2><span class="n">3</span>{T("Morada e contacto","Address and contact")}</h2>
  <form class="demo" id="f" data-ok="ok">
    <label for="mo">{T("Morada","Address")}</label><input id="mo" required autocomplete="street-address">
    <div class="lin2"><div><label for="nm">{T("Nome","Name")}</label><input id="nm" required></div><div><label for="tl">{T("Telemóvel","Phone")}</label><input id="tl" type="tel" required></div></div>
    <label for="eq">{T("Marca e modelo do equipamento","Make and model of the equipment")} <small>{T("(se souber)","(if you know it)")}</small></label><input id="eq">
    <div class="resumo" id="rs">{T("Escolha um dia.","Choose a day.")}</div>
    <button class="btn cl lg">{T("Pedir visita","Request a visit")}</button>
  </form>
  <div class="ok" id="ok"><b>{T("Visita pedida","Visit requested")}</b><span id="okt"></span><p class="nota">{T("Isto é um exemplo: nada foi marcado.","This is an example: nothing was booked.")}</p></div>
</section>
<section class="dono">
  <h2>{T("Do lado da empresa","On the company's side")}</h2>
  <p>{T("As visitas ficam numa agenda, organizadas por dia e por zona, para poupar deslocações.","Visits go into a schedule, sorted by day and area, to save on travel.")}</p>
  <div class="not"><small>{T("Visitas de amanhã","Tomorrow's visits")}</small><ul class="lista"><li><b>{T("Manhã","Morning")} · Viseu</b><span>{T("Avaria · ar condicionado","Breakdown · air con")}</span></li><li><b>{T("Manhã","Morning")} · Viseu</b><span>{T("Manutenção · caldeira","Maintenance · boiler")}</span></li><li><b>{T("Tarde","Afternoon")} · Mangualde</b><span>{T("Instalação nova","New installation")}</span></li></ul></div>
  <p class="nota">{T("Os dias sem técnicos livres ficam fechados no calendário, e cada técnico vê só a sua agenda.","Days with no free technicians are closed on the calendar, and each technician sees only their own schedule.")}</p>
</section>"""
    js = r"""
cal($('#cal'),{modo:'single',fechado:function(d){return d.getDay()%6==0},livre:function(d){return hashDia(d)>.3},muda:rs});
function rs(){var s=$('#cal').sel;if(s.length)$('#rs').innerHTML='<b>'+vt($('#mt .on b'))+'</b> · '+fd(s[0])+' · '+vt($('#pr .on')).toLowerCase()}
$('#pr').addEventListener('escolha',rs);$('#mt').addEventListener('escolha',rs);document.addEventListener('lang',rs);
$('#vz').onclick=function(){var v=$('#cp').value.trim();$('#zr').innerHTML=/^3[45]\d\d/.test(v)?tx('✓ Fazemos visitas nesta zona.','✓ We cover this area.'):/^\d{4}/.test(v)?tx('Esta zona fica fora da nossa área habitual. Deixe o pedido e confirmamos se é possível.','This is outside our usual area. Leave your request and we\'ll confirm if we can come.'):tx('Escreva o código postal, por exemplo 3500-000.','Enter your postcode, for example 3500-000.')};
$('#f').antes=function(){if(!$('#cal').sel.length){$('#rs').style.outline='2px solid #E9B25A';return false}};
$('#f').depois=function(){$('#okt').textContent=tx('Para ','For ')+fd($('#cal').sel[0])+', '+vt($('#pr .on')).toLowerCase()+tx('. Confirmamos a hora exata na véspera, por mensagem.','. We\'ll confirm the exact time by message the day before.')};
"""
    pagina("exemplo-visita", titulo="Exemplo de agenda de visitas técnicas",
           desc="Exemplo fictício de agenda de visitas técnicas online para empresas de serviços, feita pela Postigo Digital.",
           modulo=("agenda de visitas técnicas", "technical visit booking"), setor="empresas", marca="ClimaBeira",
           h1=T("Marque uma visita técnica", "Book a technician visit"),
           sub=T("Escolha um dia disponível. Confirmamos a hora na véspera.", "Choose an available day. We confirm the time the day before."),
           ola=T("Experimente: o código postal 3500-000 está dentro da zona do exemplo.", "Try it: postcode 3500-000 is inside the example's area."),
           corpo=corpo, js=js, foto="tecnico-1.jpg",
           cta_h=T("Quer que os clientes marquem as visitas sozinhos?", "Want customers to book visits themselves?"),
           cta_p=T("Menos telefonemas para combinar datas e visitas organizadas por zona.", "Fewer calls to agree dates, and visits organised by area."),
           wa=wa("Olá, gostava de saber mais sobre a agenda de visitas técnicas."))


# ---------------------------------------------------------------- INSTITUIÇÕES

JF = T("Junta de Freguesia de Vale do Freixo", "Vale do Freixo Parish Council")


def ocorrencias():
    tps = [("Buraco na estrada", "Pothole"), ("Iluminação", "Street lighting"), ("Lixo e limpeza", "Rubbish and cleaning"), ("Árvores e jardins", "Trees and gardens"), ("Sinalização", "Road signs"), ("Outro", "Other")]
    chips = "".join(f'<button class="chip{" on" if i == 0 else ""}">{T(*t)}</button>' for i, t in enumerate(tps))
    corpo = f"""
<section>
  <form class="demo" id="f" data-ok="ok">
  <h2><span class="n">1</span>{T("O que se passa?","What's the problem?")}</h2>
  <div class="chips" id="tp">{chips}</div>
  <h2 style="margin-top:20px"><span class="n">2</span>{T("Onde?","Where?")}</h2>
  <button type="button" class="btn lin" id="loc">📍 {T("Usar a minha localização","Use my location")}</button>
  <input id="lc" required {PH("Ou escreva a rua e um ponto de referência","Or type the street and a landmark")} style="margin-top:10px">
  <h2 style="margin-top:20px"><span class="n">3</span>{T("Fotografia e descrição","Photo and description")}</h2>
  <label class="btn lin" style="display:inline-flex;margin:0" for="ft">📷 {T("Tirar ou juntar fotografia","Take or add a photo")}</label><input id="ft" type="file" accept="image/*" capture="environment" hidden>
  <div class="fotos" id="fts"></div>
  <label for="ds">{T("Descrição","Description")} <small>{T("(opcional)","(optional)")}</small></label><textarea id="ds"></textarea>
  <label for="ct">{T("Contacto para acompanhar","Contact for updates")} <small>{T("(opcional)","(optional)")}</small></label><input id="ct" {PH("Telemóvel ou email","Phone or email")}>
  <button class="btn cl lg">{T("Enviar ocorrência","Send report")}</button>
  </form>
  <div class="ok" id="ok"><b>{T("Ocorrência registada","Report logged")}</b>{T("N.º","No.")} <span id="nr"></span>. {T("Pode acompanhar o estado nesta página. Isto é um exemplo: nada foi enviado.","You can follow its status on this page. This is an example: nothing was sent.")}
    <ul class="lista" style="margin-top:10px"><li><b>{T("Recebida","Received")}</b><span class="estado r">{T("agora","now")}</span></li><li><span>{T("Em análise","Under review")}</span><span>–</span></li><li><span>{T("Resolvida","Resolved")}</span><span>–</span></li></ul></div>
</section>
<section>
  <h2>{T("Ocorrências recentes","Recent reports")}</h2>
  <ul class="lista">
    <li><div><b>{T("Iluminação · Rua do Moinho","Lighting · Rua do Moinho")}</b><br><span>{T("Candeeiro apagado junto ao n.º 8","Street light out near no. 8")}</span></div><span class="estado f">{T("Resolvida","Resolved")}</span></li>
    <li><div><b>{T("Buraco · Estrada da Ponte","Pothole · Estrada da Ponte")}</b><br><span>{T("Reportado por 3 pessoas","Reported by 3 people")}</span></div><span class="estado a">{T("Em análise","Under review")}</span></li>
    <li><div><b>{T("Lixo · Largo da Feira","Rubbish · Largo da Feira")}</b><br><span>{T("Monos junto ao ecoponto","Bulky waste by the recycling point")}</span></div><span class="estado r">{T("Recebida","Received")}</span></li>
  </ul>
  <p class="nota">{T("Quem já reportou não precisa de voltar a ligar: o estado muda aqui.","No need to call again after reporting: the status updates here.")}</p>
</section>
<section class="dono">
  <h2>{T("Do lado da junta","On the council's side")}</h2>
  <p>{T("Todas as ocorrências num só sítio, com fotografia e localização, em vez de telefonemas, mensagens e papéis.","All reports in one place, with photo and location, instead of calls, messages and paper.")}</p>
  <ul class="lista col">
    <li><b>{T("Por tipo e por rua","By type and street")}</b><span>{T("Fácil de passar à equipa certa.","Easy to pass on to the right team.")}</span></li>
    <li><b>{T("Estado à vista","Status at a glance")}</b><span>{T("Recebida, em análise, resolvida.","Received, under review, resolved.")}</span></li>
    <li><b>{T("Resumo do mês","Monthly summary")}</b><span>{T("Útil para as reuniões e para o relatório de atividades.","Useful for meetings and the activity report.")}</span></li>
  </ul>
</section>"""
    js = r"""
$('#loc').onclick=function(){$('#lc').value=tx('Rua da Igreja, junto ao n.º 12 (exemplo)','Rua da Igreja, near no. 12 (example)')};
$('#ft').onchange=function(){if(this.files[0])$('#fts').innerHTML='<img src="'+URL.createObjectURL(this.files[0])+'" alt="">'};
$('#f').depois=function(){$('#nr').textContent=new Date().getFullYear()+'-0'+(80+Math.floor(Math.random()*19));$('#f').hidden=true};
"""
    pagina("exemplo-ocorrencias", titulo="Exemplo de reporte de ocorrências",
           desc="Exemplo fictício de reporte de ocorrências com fotografia e localização para juntas de freguesia, feito pela Postigo Digital.",
           modulo=("reporte de ocorrências", "issue reporting"), setor="instituicoes", marca=JF,
           h1=T("Reportar uma ocorrência", "Report a problem"),
           sub=T("Buracos, iluminação ou lixo: com fotografia e localização, em 30 segundos.", "Potholes, lighting or rubbish: with photo and location, in 30 seconds."),
           ola=T("Experimente. O botão de localização preenche uma morada de exemplo e a fotografia fica só no seu ecrã.", "Try it. The location button fills in an example address, and the photo stays on your screen."),
           corpo=corpo, js=js, foto="junta-0.jpg",
           cta_h=T("Quer as ocorrências da sua freguesia organizadas?", "Want your parish's reports organised?"),
           cta_p=T("Um só sítio para a população reportar e para a junta acompanhar, sem instalar nenhuma app.", "One place for residents to report and the council to follow up, with no app to install."),
           wa=wa("Olá, gostava de saber mais sobre o reporte de ocorrências."))


def marcacoes():
    def g(itens, on=False):
        return "".join(f'<button class="opc{" on" if on and i == 0 else ""}"><div><b>{T(*n)}</b><span>{T(*d)}</span></div></button>' for i, (n, d) in enumerate(itens))
    at = g([(("Atestados e declarações", "Certificates and statements"), ("Balcão da junta · 15 min", "Council desk · 15 min")),
            (("Espaço Cidadão", "Citizen's Desk"), ("Renovações e pedidos de documentos · 20 min", "Renewals and document requests · 20 min")),
            (("Apoio social", "Social support"), ("Atendimento reservado · 30 min", "Private appointment · 30 min"))], True)
    es = g([(("Salão polivalente", "Multi-purpose hall"), ("Até 80 pessoas · reuniões e festas", "Up to 80 people · meetings and parties")),
            (("Pavilhão desportivo", "Sports hall"), ("Por hora", "By the hour")),
            (("Sala de reuniões", "Meeting room"), ("Até 12 pessoas", "Up to 12 people"))])
    eq = g([(("Mesas e cadeiras", "Tables and chairs"), ("Para eventos de associações", "For local association events")),
            (("Tenda", "Marquee"), ("6 × 3 m, com montagem", "6 × 3 m, set up for you")),
            (("Sistema de som", "Sound system"), ("Colunas e microfone", "Speakers and microphone"))])
    corpo = f"""
<section>
  <h2><span class="n">1</span>{T("O que quer marcar?","What would you like to book?")}</h2>
  <div class="tabs" data-grupo=".tabp"><button class="on" data-tab="at">{T("Atendimento","Services")}</button><button data-tab="es">{T("Espaços","Spaces")}</button><button data-tab="eq">{T("Equipamentos","Equipment")}</button></div>
  <div class="tabp on" id="at"><div class="opcoes g">{at}</div></div>
  <div class="tabp" id="es"><div class="opcoes g">{es}</div></div>
  <div class="tabp" id="eq"><div class="opcoes g">{eq}</div></div>
</section>
<section>
  <h2><span class="n">2</span>{T("Dia e hora","Day and time")}</h2>
  <div id="cal"></div>
  <h3>{T("Hora","Time")}</h3><div class="chips hrs" id="hs"><span class="nota">{T("Escolha primeiro o dia.","Choose a day first.")}</span></div>
</section>
<section>
  <h2><span class="n">3</span>{T("Os seus dados","Your details")}</h2>
  <form class="demo" id="f" data-ok="ok">
    <div class="lin2"><div><label for="nm">{T("Nome","Name")}</label><input id="nm" required></div><div><label for="tl">{T("Telemóvel","Phone")}</label><input id="tl" type="tel" required></div></div>
    <label for="as">{T("Assunto","Subject")} <small>{T("(opcional)","(optional)")}</small></label><input id="as">
    <div class="resumo" id="rs"></div>
    <button class="btn cl lg">{T("Marcar","Book")}</button>
  </form>
  <div class="ok" id="ok"><b>{T("Marcação feita","Booking confirmed")}</b><span id="okt"></span><p class="nota">{T("Isto é um exemplo: nada foi marcado.","This is an example: nothing was booked.")}</p></div>
</section>
<section class="dono">
  <h2>{T("Do lado da junta","On the council's side")}</h2>
  <p>{T("Uma agenda por serviço e por espaço, com os pedidos do dia à vista. Os espaços ocupados deixam de aparecer como livres.","A schedule per service and per space, with the day's bookings at a glance. Booked spaces no longer show as free.")}</p>
  <div class="not"><small>{T("Atendimento de amanhã","Tomorrow's appointments")}</small><ul class="lista"><li><b>9h15</b><span>{T("Atestado de residência","Proof of residence")}</span></li><li><b>9h30</b><span>{T("Espaço Cidadão","Citizen's Desk")}</span></li><li><b>10h00</b><span>{T("Apoio social","Social support")}</span></li></ul></div>
</section>"""
    js = r"""
$$('.opcoes.g').forEach(function(g){g.addEventListener('click',function(e){var b=e.target.closest('.opc');if(!b)return;$$('.opcoes.g .opc').forEach(function(x){x.classList.toggle('on',x===b)});rs()})});
cal($('#cal'),{modo:'single',fechado:function(d){return d.getDay()%6==0},livre:function(d){return hashDia(d)>.12},muda:function(s){var h='';['9h00','9h15','9h30','10h00','10h30','11h00','14h00','14h30','15h00','16h00'].forEach(function(x,i){h+='<button class="chip" '+(slotOc(s[0],i)?'disabled':'')+'>'+x+'</button>'});h+='<span class="nota"><span class="pt">As horas riscadas já estão ocupadas.</span><span class="en">Times crossed out are taken.</span></span>';$('#hs').innerHTML=h;rs()}});
$('#hs').addEventListener('escolha',rs);document.addEventListener('lang',rs);
function rs(){var s=$('#cal').sel,o=$('.opcoes.g .opc.on b'),h=$('#hs .on');$('#rs').innerHTML=(o?'<b>'+vt(o)+'</b>':tx('Escolha o serviço','Choose a service'))+(s.length?' · '+fd(s[0]):'')+(h?' · '+h.textContent:'')}rs();
$('#f').antes=function(){if(!$('#cal').sel.length||!$('#hs .on')||!$('.opcoes.g .opc.on')){$('#rs').style.outline='2px solid #E9B25A';return false}};
$('#f').depois=function(){$('#okt').textContent=vt($('.opcoes.g .opc.on b'))+' · '+fd($('#cal').sel[0])+tx(', às ',', at ')+$('#hs .on').textContent+tx('. Recebe a confirmação e um lembrete por mensagem.','. You\'ll get a confirmation and a reminder by message.')};
"""
    pagina("exemplo-marcacoes", titulo="Exemplo de marcações online para instituições",
           desc="Exemplo fictício de marcações de atendimento, espaços e equipamentos para juntas de freguesia, feito pela Postigo Digital.",
           modulo=("marcações online", "online booking"), setor="instituicoes", marca=JF,
           h1=T("Marque sem esperar ao telefone", "Book without waiting on the phone"),
           sub=T("Atendimento, espaços e equipamentos, com dia e hora escolhidos por si.", "Services, spaces and equipment, on the day and time you choose."),
           ola=T("Experimente: escolha um serviço, um dia e uma hora livres.", "Try it: choose a service, then a free day and time."),
           corpo=corpo, js=js,
           cta_h=T("Quer marcações online na sua instituição?", "Want online booking for your institution?"),
           cta_p=T("Menos filas e telefonemas, e a agenda de cada serviço organizada.", "Fewer queues and calls, and each service's schedule organised."),
           wa=wa("Olá, gostava de saber mais sobre as marcações online para instituições."))


def inscricoes():
    acts = [(("Hidroginástica sénior", "Senior aqua aerobics"), ("Terças e quintas, 10h · Piscina municipal", "Tuesdays and Thursdays, 10 am · Municipal pool"), 6, "associacao-0.jpg"),
            (("Aulas de guitarra", "Guitar lessons"), ("Sábados, 15h · Sede da associação", "Saturdays, 3 pm · Association hall"), 3, "associacao-1.jpg"),
            (("Caminhada da Primavera", "Spring walk"), ("Domingo, 9h · Partida do Largo da Feira", "Sunday, 9 am · Starts at Largo da Feira"), 24, "junta-3.jpg"),
            (("Teatro para crianças", "Children's theatre"), ("Sextas, 18h · Dos 6 aos 12 anos", "Fridays, 6 pm · Ages 6 to 12"), 0, "associacao-2.jpg")]
    cards = ""
    for n, d, v, img in acts:
        bt = f'<button class="btn cl" type="button" data-a="{n[0]}" style="margin-top:10px">{T("Inscrever","Sign up")}</button>' if v else f'<button class="btn lin" type="button" disabled style="margin-top:10px;opacity:.6">{T("Lista de espera","Waiting list")}</button>'
        vg = T(f"{v} vagas", f"{v} places left") if v else T("Esgotado", "Full")
        cards += f'<div class="card"><img src="../modelos/img/{img}" alt="" loading="lazy"><div><b>{T(*n)}</b><span>{T(*d)}</span><br><span class="vagas">{vg}</span><br>{bt}</div></div>'
    corpo = f"""
<section>
  <h2>{T("Atividades com inscrições abertas","Activities open for sign-up")}</h2>
  <div class="cards">{cards}</div>
</section>
<section id="form" hidden>
  <h2>{T("Inscrição:","Sign-up:")} <span id="an"></span></h2>
  <form class="demo" id="f" data-ok="ok">
    <label for="nm">{T("Nome do participante","Participant's name")}</label><input id="nm" required>
    <div class="lin2"><div><label for="id">{T("Idade","Age")}</label><input id="id" type="number" min="1" max="110" required></div><div><label for="tl">{T("Telemóvel","Phone")}</label><input id="tl" type="tel" required></div></div>
    <label for="ob">{T("Alguma informação importante?","Anything we should know?")} <small>{T("(saúde, alergias…)","(health, allergies…)")}</small></label><textarea id="ob"></textarea>
    <label class="check"><input type="checkbox">{T("Sou sócio da associação","I'm a member of the association")}</label>
    <label class="check" style="margin-top:8px"><input type="checkbox" required>{T("Autorizo o uso destes dados só para esta atividade.","I agree to these details being used only for this activity.")}</label>
    <button class="btn cl lg">{T("Confirmar inscrição","Confirm sign-up")}</button>
  </form>
  <div class="ok" id="ok"><b>{T("Inscrição feita","You're signed up")}</b><span id="okt"></span><p class="nota">{T("Isto é um exemplo: nada foi enviado.","This is an example: nothing was sent.")}</p></div>
</section>
<section class="dono">
  <h2>{T("Do lado da associação","On the association's side")}</h2>
  <p>{T("A lista de inscritos de cada atividade fica pronta, com as vagas a descer sozinhas. Quando esgota, abre a lista de espera.","Each activity's sign-up list is ready, with places counting down by themselves. When it's full, the waiting list opens.")}</p>
  <div class="not"><small>{T("Inscritos","Signed up")} · <span id="dl">{T("Hidroginástica sénior","Senior aqua aerobics")}</span></small>
  <ul class="lista" id="ls"><li><b>Maria do Céu A.</b><span>72 · {T("sócia","member")}</span></li><li><b>José F.</b><span>68</span></li><li><b>Lurdes P.</b><span>75 · {T("sócia","member")}</span></li></ul>
  <div class="acoes"><button class="btn" type="button" id="xp">{T("Exportar lista (Excel)","Export list (Excel)")}</button></div></div>
  <p class="nota">{T("O botão descarrega mesmo uma lista de exemplo, para ver como fica.","The button really downloads a sample list, so you can see what it looks like.")}</p>
</section>"""
    js = r"""
var atv=null;
$$('[data-a]').forEach(function(b){b.onclick=function(){atv=b.closest('.card').querySelector('b');$('#an').innerHTML=atv.innerHTML;$('#dl').innerHTML=atv.innerHTML;$('#form').hidden=false;$('#ok').classList.remove('on');$('#f').hidden=false;$('#form').scrollIntoView({behavior:'smooth'})}});
$('#f').depois=function(){$('#okt').textContent=tx(pn('#nm')+' está inscrito em “'+vt(atv)+'”. Recebe os detalhes e um lembrete por mensagem.',pn('#nm')+' is signed up for “'+vt(atv)+'”. Details and a reminder will follow by message.');
 $('#ls').insertAdjacentHTML('beforeend','<li><b>'+$('#nm').value.replace(/</g,'')+'</b><span>'+$('#id').value+' · '+tx('agora','now')+'</span></li>');$('#f').hidden=true};
$('#xp').onclick=function(){var r=[tx('Atividade;Nome;Idade;Notas','Activity;Name;Age;Notes').split(';')],a=vt($('#dl'));$$('#ls li').forEach(function(l){var s=vt($('span',l)).split(' · ');r.push([a,$('b',l).textContent,s[0],s.slice(1).join(' ')])});
 var csv='﻿'+r.map(function(x){return x.map(function(c){return '"'+String(c).replace(/"/g,'""')+'"'}).join(';')}).join('\r\n');
 var e=document.createElement('a');e.href=URL.createObjectURL(new Blob([csv],{type:'text/csv'}));e.download=tx('inscritos-exemplo.csv','signups-example.csv');e.click()};
"""
    pagina("exemplo-inscricoes", titulo="Exemplo de inscrições em atividades",
           desc="Exemplo fictício de inscrições online em atividades, cursos e eventos para associações e juntas, feito pela Postigo Digital.",
           modulo=("inscrições em atividades", "activity sign-ups"), setor="instituicoes", marca=T("Associação Cultural do Freixo", "Freixo Cultural Association"),
           h1=T("Inscreva-se nas nossas atividades", "Sign up for our activities"),
           sub=T("Escolha a atividade e confirme em menos de um minuto.", "Choose an activity and confirm in under a minute."),
           ola=T("Experimente inscrever-se numa atividade e depois exporte a lista no fim da página.", "Try signing up for an activity, then export the list at the bottom of the page."),
           corpo=corpo, js=js, foto="associacao-0.jpg",
           cta_h=T("Quer as inscrições da sua instituição online?", "Want your institution's sign-ups online?"),
           cta_p=T("Formulários simples para atividades, cursos e eventos, com a lista pronta a exportar.", "Simple forms for activities, courses and events, with the list ready to export."),
           wa=wa("Olá, gostava de saber mais sobre as inscrições em atividades."))


def documentos():
    docs = [(("Atestado de residência", "Proof of residence"), [("Cartão de cidadão", "Citizen card"), ("Comprovativo de morada (fatura ou contrato)", "Proof of address (bill or contract)"), ("Duas testemunhas eleitoras na freguesia, se a junta pedir", "Two witnesses registered to vote in the parish, if the council asks")]),
            (("Atestado de composição do agregado familiar", "Household composition certificate"), [("Cartão de cidadão de todos os membros", "Citizen cards of all members"), ("Comprovativo de morada", "Proof of address")]),
            (("Atestado de situação económica", "Financial situation certificate"), [("Cartão de cidadão", "Citizen card"), ("Última declaração de IRS ou comprovativo de rendimentos", "Latest tax return or proof of income"), ("Comprovativo de morada", "Proof of address")]),
            (("Prova de vida", "Proof of life"), [("Cartão de cidadão", "Citizen card"), ("Documento da entidade que paga a pensão", "Document from the pension provider")])]
    ops = "".join(f'<button class="opc{" on" if i == 0 else ""}" data-d="{i}"><div><b>{T(*n)}</b></div></button>' for i, (n, _) in enumerate(docs))
    req = "".join(f'<ul class="req" data-d="{i}"{"" if i == 0 else " hidden"} style="margin-top:6px">' + "".join(f"<li>{T(*x)}</li>" for x in r) + "</ul>" for i, (_, r) in enumerate(docs))
    corpo = f"""
<section>
  <h2><span class="n">1</span>{T("Que documento precisa?","Which document do you need?")}</h2>
  <div class="opcoes" id="dc">{ops}</div>
  <div class="resumo"><b>{T("O que vai precisar","What you'll need")}</b>{req}</div>
  <p class="nota">{T("A lista de documentos é ilustrativa: cada junta define a sua.","This list is illustrative: each council sets its own.")}</p>
</section>
<section>
  <h2><span class="n">2</span>{T("Pedido","Request")}</h2>
  <form class="demo" id="f" data-ok="ok">
    <label for="nm">{T("Nome completo","Full name")}</label><input id="nm" required>
    <div class="lin2"><div><label for="tl">{T("Telemóvel","Phone")}</label><input id="tl" type="tel" required></div><div><label for="em">Email</label><input id="em" type="email"></div></div>
    <label for="fi">{T("Finalidade","Purpose")} <small>{T("(para que entidade é)","(who it's for)")}</small></label><input id="fi" {PH("Ex.: escola, banco, Segurança Social","E.g. school, bank, Social Security")}>
    <label class="btn lin" style="display:inline-flex;margin:12px 0 0" for="ft">📎 {T("Juntar documentos","Attach documents")}</label><input id="ft" type="file" multiple hidden><div class="nota" id="fts"></div>
    <label>{T("Como quer receber?","How would you like to receive it?")}</label>
    <div class="chips" id="rc"><button class="chip on" data-j="1">{T("Levanto na junta","I'll collect it")}</button><button class="chip">{T("Por email, se possível","By email, if possible")}</button></div>
    <button class="btn cl lg">{T("Enviar pedido","Send request")}</button>
  </form>
  <div class="ok" id="ok"><b>{T("Pedido recebido","Request received")}</b><span id="okt"></span><p class="nota">{T("Isto é um exemplo: nada foi enviado.","This is an example: nothing was sent.")}</p></div>
</section>
<section class="dono">
  <h2>{T("Do lado da junta","On the council's side")}</h2>
  <p>{T("O pedido chega com os documentos e a finalidade. Prepara-se com antecedência e avisa-se a pessoa quando está pronto, sem idas e voltas ao balcão.","The request arrives with the documents and purpose. Staff prepare it in advance and let the person know when it's ready, with no back and forth at the desk.")}</p>
  <div class="not"><small>{T("Pedidos de hoje","Today's requests")}</small><ul class="lista"><li><b>{T("Atestado de residência","Proof of residence")}</b><span class="estado a">{T("Em preparação","In progress")}</span></li><li><b>{T("Prova de vida","Proof of life")}</b><span class="estado f">{T("Pronto","Ready")}</span></li></ul></div>
  <p class="nota">{T("Alguns documentos exigem a presença da pessoa ou de testemunhas. A página explica isso antes do pedido.","Some documents require the person or witnesses to be present. The page explains this before the request.")}</p>
</section>"""
    js = r"""
$('#dc').addEventListener('escolha',function(){var i=$('#dc .on').dataset.d;$$('.req').forEach(function(u){u.hidden=u.dataset.d!=i})});
$('#ft').onchange=function(){$('#fts').textContent=Array.prototype.map.call(this.files,function(f){return '📄 '+f.name}).join('  ')};
$('#f').depois=function(){var j=$('#rc .on').dataset.j;$('#okt').textContent=vt($('#dc .on b'))+tx('. Avisamos por mensagem quando estiver pronto'+(j?' para levantar.':'.'),'. We\'ll message you when it\'s ready'+(j?' to collect.':'.'))};
"""
    pagina("exemplo-documentos", titulo="Exemplo de pedido de documentos online",
           desc="Exemplo fictício de pedido de atestados e declarações online para juntas de freguesia, feito pela Postigo Digital.",
           modulo=("pedido de documentos online", "online document requests"), setor="instituicoes", marca=JF,
           h1=T("Peça atestados e declarações online", "Request certificates online"),
           sub=T("Veja o que precisa, faça o pedido e levante quando estiver pronto.", "See what you need, send the request and collect it when it's ready."),
           ola=T("Escolha um documento para ver o que é preciso e experimente o pedido com dados inventados.", "Pick a document to see what's needed, and try the request with made-up details."),
           corpo=corpo, js=js,
           cta_h=T("Quer os pedidos de documentos online na sua junta?", "Want online document requests for your council?"),
           cta_p=T("Menos idas ao balcão para a população e pedidos organizados para os serviços.", "Fewer trips to the desk for residents, and organised requests for staff."),
           wa=wa("Olá, gostava de saber mais sobre os pedidos de documentos online."))


# ---------------------------------------------------------------- ÍNDICE

LISTA = [
    (("Alojamentos", "Accommodation"), [("exemplo-reservas", ("Calendário e reservas diretas", "Calendar and direct booking")), ("exemplo-checkin", ("Check-in online", "Online check-in")),
                                         ("exemplo-guia", ("Guia digital do hóspede", "Digital guest guide")), ("exemplo-avaliacao", ("Pedido de avaliação", "Review request"))]),
    (("Negócios locais", "Local businesses"), [("exemplo-encomendas", ("Marcações ou encomendas online", "Online bookings or orders")), ("exemplo-menu", ("Menu ou catálogo digital com QR", "Digital menu or catalogue with QR")),
                                               ("exemplo-vales", ("Vales de oferta", "Gift vouchers")), ("exemplo-avisos", ("Avisos de novidades por WhatsApp", "WhatsApp updates"))]),
    (("Empresas", "Companies"), [("exemplo-orcamento", ("Pedido de orçamento com fotografias", "Quote request with photos")), ("exemplo-obras", ("Galeria de obras por tipo e zona", "Project gallery by type and area")),
                                 ("exemplo-visita", ("Agenda de visitas técnicas", "Technical visit booking")), ("exemplo-avaliacao/?s=empresa", ("Pedido de avaliação no Google", "Google review request"))]),
    (("Instituições", "Institutions"), [("exemplo-ocorrencias", ("Reportar ocorrências", "Report a problem")), ("exemplo-marcacoes", ("Marcações", "Bookings")),
                                        ("exemplo-inscricoes", ("Inscrições em atividades", "Activity sign-ups")), ("exemplo-avisos/?s=inst", ("Avisos por WhatsApp ou email", "WhatsApp or email updates")),
                                        ("exemplo-documentos", ("Pedidos de documentos", "Document requests"))]),
]


def indice():
    secs = ""
    for nome, it in LISTA:
        li = "".join(f'<a class="opc" href="../{u}{"" if "?" in u else "/"}"><div><b>{T(*n)}</b></div>→</a>' for u, n in it)
        secs += f'<section><h2>{T(*nome)}</h2><div class="opcoes">{li}</div></section>'
    h = f"""<!doctype html>
<html lang="pt"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><meta name="robots" content="noindex,nofollow">
<title>Exemplos de serviços online · Postigo Digital</title>{ICS}<style>{CSS}</style></head>
<body class="pt"><div class="faixa">{T("Exemplos fictícios · por","Fictional examples · by")} <a href="{SITE}#online-alojamentos">Postigo Digital</a></div>
<header><a class="voltar" id="voltar" href="{SITE}">{T("← Voltar ao site","← Back to the site")}</a><div class="top"><span class="marca">Postigo Digital</span><div class="lang"><button class="on" data-l="pt">PT</button><button data-l="en">EN</button></div></div>
<h1>{T("Serviços online, em exemplos","Online services, by example")}</h1><p>{T("Um exemplo fictício de cada módulo, para ver no telemóvel como funciona.","A fictional example of each module, to see on your phone how it works.")}</p></header>
<main>{secs}</main>
<footer>{T("Exemplos fictícios · nomes, dados e fotografias ilustrativos","Fictional examples · illustrative names, data and photos")} · <a href="{SITE}">postigodigital.pt</a></footer>
<script>{JS}</script></body></html>
"""
    os.makedirs(os.path.join(RAIZ, "exemplos"), exist_ok=True)
    open(os.path.join(RAIZ, "exemplos", "index.html"), "w", encoding="utf-8").write(h)
    print("ok exemplos")


if __name__ == "__main__":
    for f in (reservas, checkin, avaliacao, encomendas, menu, vales, avisos, orcamento, obras, visita, ocorrencias, marcacoes, inscricoes, documentos, indice):
        f()
