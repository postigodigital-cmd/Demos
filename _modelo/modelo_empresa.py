# Modelo "empresa": pequenas empresas de obra, instalação e assistência (Pacote Pequenas Empresas, 29/12).
# O pedido experimenta-se de verdade (nada é enviado) e aparece logo na lista "Do vosso lado", onde a empresa o faz avançar.
# Partilha a base visual e os ficheiros de instalar com modelo_freguesia.py. gerar_auto.py escolhe-o à vez com Obra e Serviço técnico.
#
# Campos no JSON (além de nome, marca, local, cor, acento, hero, hero_pos, titulo, sub, morada, telefone, email, horario, creditos, logo, etiqueta, anima):
#   "sigla":     letras do quadrado do topo e do ícone (se faltar: iniciais da marca); "marca_curta": nome no topo do telemóvel
#   "servicos":  [{nome, desc, img?, ico?}]  carregar num serviço escolhe-o no pedido
#   "zonas":     [concelhos ou distritos onde a empresa diz trabalhar]  só os verificados; sem o campo, a verificação de zona não aparece
#   "factos":    [[destaque, explicação], ...]  2 a 4 factos verificados na página ou no Google da empresa; sem o campo, não aparece
#   "detalhe":   [pergunta, [opções]]  pergunta própria do ofício (por exemplo "Que tipo de caixilho?")
#   "assistencia": [pergunta, [opções]]  problemas do segundo separador; false retira o separador
#   "horas_visita": horas de exemplo para a visita
#   "exemplos":  [[nome, trabalho, localidade, fase 0-3], ...]  pedidos inventados da lista (se faltar: tirados dos serviços)
#   "avaliacoes": [{fonte, nota, total}]  só as verificadas, como nos outros modelos; "nota_exemplo" só vale no modelo fictício ("demo")
#   "abre":      separador que aparece primeiro: orcamento (sem o campo), assistencia ou visita
#   "textos":    troca palavras para outros ofícios (ver TX), por exemplo numa oficina "Visita" passa a "Marcação" e o local passa a ser o carro
#   "faiscas":   [x, y, largura/altura]  faíscas de soldadura na abertura: ponto da fotografia em % (só quando a fotografia mostra mesmo soldadura, e com hero_pos ao centro)
#   "dia":       [[situação, resposta, botão, destino], ...]  bloco "No vosso dia a dia", antes do pedido (ver DIA); destino: orcamento, lista ou visita; false retira o bloco
#   "t_serv", "l_serv": título e texto da secção de serviços
import html, json, re
from urllib.parse import quote
import gerar_modelos as G, extras as X, modelo_freguesia as F
e = html.escape
FASES = ["Recebido", "Visita marcada", "Orçamento enviado", "Aceite"]

TX = {"visita": "Visita", "fases": FASES, "botoes": ["Marcar visita", "Enviar orçamento", "Marcar como aceite"],
      "respostas": ["recebemos o seu pedido n.º {n} ({t}). Podemos passar aí para ver o trabalho? Diga-nos, por favor, dois dias que lhe deem jeito.",
                    "a visita ficou marcada{v}. Até lá, se quiser juntar mais fotografias, basta responder a esta mensagem.",
                    "enviámos o orçamento de {t}. Ficou com alguma dúvida? Respondemos por aqui.",
                    "obrigado pela confiança. Avisamos na véspera do início do trabalho."],
      "para_que": "Para que trabalho?", "local": ["Onde é o trabalho?", "Localidade ou código postal", "Local"], "feito": "Visita pedida para",
      "cta": ["Pedir orçamento", "Orçamento"], "t_pedir": "Peça sem telefonar", "l_pedir": "Experimente: escolha, junte fotografias e veja como o pedido chega à empresa."}

CSS = """
.selos{display:flex;flex-wrap:wrap;gap:8px;margin-top:14px}.selo{display:inline-flex;align-items:center;gap:6px;border-radius:99px;padding:6px 12px;font-size:.875rem;background:rgba(10,16,22,.45);border:1px solid rgba(255,255,255,.4);color:#fff}.selo em{font-style:normal;color:#F2C14E}
@media(max-width:959px){.capa:before{background:linear-gradient(180deg,rgba(10,16,22,0) 18%,rgba(10,16,22,.55) 46%,rgba(10,16,22,.88))}}.capa .cts{display:flex;flex-wrap:wrap;gap:10px;margin-top:22px}@media(max-width:619px){.capa .cts .btn{flex:1 1 auto;padding-left:12px;padding-right:12px}}.capa .btn{background:#fff;color:var(--h)}.capa .btn.t{background:rgba(10,16,22,.35);color:#fff;border-color:rgba(255,255,255,.75)}
header .btn i{display:none;font-style:normal}@media(max-width:619px){header .btn i{display:inline}}.hero.ch{padding-bottom:0}.zona{position:relative;z-index:3;margin-top:-34px;padding:18px;border-radius:18px;background:#fff;border:1px solid #D3D9DD;box-shadow:0 10px 30px rgba(20,25,30,.12)}.zona form{border:0;padding:0;gap:0}.zona .btn{width:auto}.zona .res{margin-top:12px;font-size:.9375rem}.zona .res b{color:#14191E}.zona .res a,#feito a{display:inline-flex;align-items:center;min-height:44px;font-weight:600;color:var(--h);text-underline-offset:3px}
.fct{position:relative;z-index:3;display:grid;margin-top:-34px;padding:4px 18px;list-style:none;border-radius:18px;background:#fff;border:1px solid #D3D9DD;box-shadow:0 10px 30px rgba(20,25,30,.12)}.zona+.fct{margin-top:16px;box-shadow:none}.fct li{padding:14px 0}.fct li+li{border-top:1px solid #E3E7EA}.fct b{display:block;font-size:1.25rem;line-height:1.2;color:var(--h);letter-spacing:-.015em}.fct span{display:block;margin-top:3px;font-size:.9375rem;line-height:1.4;color:#525B63}
.sv{list-style:none;display:grid;gap:14px;margin-top:24px}.sv a{display:grid;grid-template-columns:112px 1fr;min-height:112px;border-radius:16px;overflow:hidden;background:var(--c);text-decoration:none}.sv a:hover{background:var(--c2)}.sv .fo{background:#C9CFD3 center/cover}.sv .si{display:grid;place-items:center;background:var(--c2)}.sv .si .ico{width:34px;height:34px}.sv a>span{align-self:center;padding:14px 16px}.sv b{display:block;font-size:1.0625rem;line-height:1.25;color:#14191E}.sv small{display:block;margin-top:4px;font-size:.9375rem;line-height:1.4;color:#525B63}.sv em{display:block;margin-top:8px;font-style:normal;font-size:.875rem;font-weight:600;color:var(--a)}
.abas.n2{grid-template-columns:repeat(2,minmax(0,1fr))}
textarea.cp{min-height:92px;resize:vertical}.fts{display:flex;flex-wrap:wrap;gap:8px}#r-foto .fts img{width:76px;height:76px;object-fit:cover;border-radius:10px;display:block}
.recibo .fases{grid-template-columns:repeat(4,1fr);gap:4px}.recibo .fases li{font-size:.75rem;line-height:1.3}
#lado{background:var(--h);color:#fff}#lado h2{color:#fff}#lado .lead{color:#fff;opacity:.88}.pds{list-style:none;display:grid;gap:12px;margin-top:22px}.pds li{display:grid;gap:12px;padding:16px;border-radius:16px;background:#fff;color:#20252B}.pds li.eu{box-shadow:0 0 0 3px #E9B25A}.pds .ct{display:flex;justify-content:space-between;gap:12px;align-items:flex-start}.pds b{display:block;line-height:1.3;color:#14191E}.pds small{display:block;font-size:.875rem;color:#525B63;overflow-wrap:anywhere}
.fz{flex:none;padding:4px 10px;border-radius:99px;font-size:.8125rem;font-weight:600;background:#FBE9C8;color:#5B3B00}.fz.f1{background:#DCE9F7;color:#123E6B}.fz.f2{background:#E8E4F6;color:#40307A}.fz.f3{background:#D9EFDF;color:#175A2D}
.pds .ac{display:flex;flex-wrap:wrap;gap:8px}.pds button{min-height:44px;padding:8px 14px;border-radius:10px;border:1px solid var(--h);background:#fff;color:var(--h);font-size:.9375rem;font-weight:600;cursor:pointer}.pds button.av{background:var(--h);color:#fff}.pds .rs{padding:12px 14px;border-radius:12px;background:var(--c);font-size:.9375rem}.pds .rs[hidden]{display:none}#cont{margin-top:16px;font-weight:600}#lado .nota{color:#fff;opacity:.85;margin-top:14px}
.capa .ft{animation:aprox 13s ease-in-out infinite alternate}@keyframes aprox{to{transform:scale(1.16)}}
.ft:has(.sol){container-type:size}.sol{position:absolute;left:50%;top:50%;width:max(100cqw,calc(100cqh*var(--r)));aspect-ratio:var(--r);transform:translate(-50%,-50%)}.sol div{position:absolute}.sol i{position:absolute;width:4px;height:4px;border-radius:50%;background:#FFE9B0;box-shadow:0 0 6px 2px rgba(255,176,64,.85);opacity:0;animation:faisca var(--t) linear var(--a0) infinite}.parado .ft,.parado .ft *{animation-play-state:paused!important}
@keyframes faisca{0%{transform:translate(0,0) scale(var(--k));opacity:0;animation-timing-function:ease-out}6%{opacity:1}30%{transform:translate(calc(var(--x)*.5),var(--s)) scale(var(--k));opacity:1;animation-timing-function:ease-in}80%{opacity:.8}100%{transform:translate(var(--x),var(--y)) scale(.3);opacity:0}}
#dia{padding-top:8px}#dia .ante{font-size:.875rem;font-weight:600;color:var(--a);margin-bottom:6px}.dd{list-style:none;display:grid;margin-top:20px;border-bottom:1px solid #D3D9DD}.dd li{display:flex;flex-direction:column;align-items:flex-start;padding:18px 0 10px;border-top:1px solid #D3D9DD}.dd p{color:#525B63}.dd b{margin-top:4px;font-size:1.125rem;line-height:1.35;color:#14191E}.dd a{display:inline-flex;align-items:center;gap:6px;min-height:44px;margin-top:auto;font-weight:600;color:var(--h);text-underline-offset:3px}#dia .nota{margin-top:12px}#pedido{scroll-margin-top:12px}
@media(min-width:960px){#dia{padding-top:0}.dd{grid-template-columns:repeat(3,minmax(0,1fr));gap:0 32px;border:0}}
.legal{margin-top:24px;padding-top:18px;border-top:1px solid #DDE1E4}.legal a{display:inline-flex;align-items:center;min-height:44px;margin-right:20px;font-size:.9375rem;text-underline-offset:3px}
@media(min-width:620px){.sv{grid-template-columns:repeat(2,minmax(0,1fr))}.fct{grid-template-columns:repeat(auto-fit,minmax(150px,1fr));padding:22px 8px}.fct li{padding:0 18px}.fct li+li{border-top:0;border-left:1px solid #E3E7EA}}
@media(min-width:960px){.capa h1{max-width:18ch}.zona{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1fr);gap:28px;align-items:center;padding:22px 26px}.zona .res{margin:0}.sv a{grid-template-columns:168px 1fr;min-height:150px}.pds{grid-template-columns:repeat(3,minmax(0,1fr));align-items:start}.pds .ct{display:grid;gap:8px;justify-items:start}.pds .fz{order:-1}}
"""

JS = r"""(function(){var d=document,q=function(s){return d.querySelector(s)},qa=function(s){return [].slice.call(d.querySelectorAll(s))};
var mn=q('.mn'),me=q('.menu');function fecha(){me.classList.remove('on');mn.setAttribute('aria-expanded','false')}
mn.onclick=function(){mn.setAttribute('aria-expanded',String(me.classList.toggle('on')))};me.onclick=function(x){if(x.target.closest('a'))fecha()};
d.addEventListener('keydown',function(x){if(x.key==='Escape'&&me.classList.contains('on')){fecha();mn.focus()}});
var FA=__FASES__,PD=__PEDIDOS__,ZN=__ZONAS__,f=q('#pedido'),T={orcamento:'Orçamento',assistencia:'Assistência',visita:__VIS__};
function v(n){var x=f.querySelector('[name='+n+']:checked');return x?x.value:''}
function el(t,c,x){var o=d.createElement(t);if(c)o.className=c;if(x!=null)o.textContent=x;return o}
function sem(s){return s.normalize('NFD').replace(/[\u0300-\u036f]/g,'').toLowerCase().trim()}
// zona: compara só com a lista verificada; fora dela nunca diz que não
var zf=q('#zona');if(zf)zf.onsubmit=function(x){x.preventDefault();var t=zf.z.value.trim(),o=q('#zona-r');o.textContent='';if(!t){o.textContent='Escreva o seu concelho.';zf.z.focus();return}
var k=ZN.filter(function(z){return sem(z)===sem(t)})[0];o.append(el('b','',k?'Sim, trabalhamos em '+k+'. ':t+' não está nas zonas habituais. '),k?'':'Envie o pedido na mesma e confirmamos se é possível. ');
var a=el('a','','Pedir orçamento');a.href='#pedir';a.onclick=function(){f.local.value=k||t;limpa();pinta()};o.append(a)};
// fotografias: ficam só neste aparelho
var fts=[],fi=q('#foto'),fn=q('#foto-nota'),f0=fn.textContent,fx=q('#foto-x');
function fotos(n){var c=q('#r-foto dd');c.replaceChildren.apply(c,fts);fx.hidden=!fts.length;q('#foto-b span').textContent=fts.length?'Juntar mais fotografias':'Juntar fotografias';q('#foto-b').classList.toggle('on',!!fts.length);fn.textContent=n||(fts.length?(fts.length===1?'1 fotografia junta. ':fts.length+' fotografias juntas. '):'')+f0;limpa();pinta()}
fi.onchange=function(){var l=[].slice.call(fi.files),cabe=4-fts.length,m=l.length>cabe?'Cabem até 4 fotografias neste esboço.':'';l=l.slice(0,cabe);fi.value='';if(!l.length)return fotos(m);var falta=l.length;l.forEach(function(a){var i=new Image();i.alt='Fotografia do pedido';i.onload=function(){fts.push(i);if(!--falta)fotos(m)};i.onerror=function(){URL.revokeObjectURL(i.src);m='Não foi possível abrir uma das imagens.';if(!--falta)fotos(m)};i.src=URL.createObjectURL(a)})};
fx.onclick=function(){fts.forEach(function(i){URL.revokeObjectURL(i.src)});fts=[];fotos();fi.focus()};
// dias da visita: quatro de cada vez; cheios e ocupados são inventados
var SM=['dom','seg','ter','qua','qui','sex','sáb'],MS=['jan','fev','mar','abr','mai','jun','jul','ago','set','out','nov','dez'],hj=new Date(),dsd=[];
for(var n=1;dsd.length<32;n++){var y0=new Date(hj.getFullYear(),hj.getMonth(),hj.getDate()+n);if(y0.getDay()%6&&__FER__.indexOf(y0.getDate()+'/'+(y0.getMonth()+1))<0)dsd.push(y0)}
var pg=0,dsel=null,rd=qa('[name=dia]'),rh=qa('[name=hora]'),na=q('.nd .an'),ns=q('.nd .se');
function dm(x){return x.getDate()+' '+MS[x.getMonth()]}function dv(x){return SM[x.getDay()]+', '+dm(x)}function cheio(x){return x.getDate()%9===5}
function dias(){var l=dsd.slice(pg*4,pg*4+4);if(!dsel)dsel=cheio(l[0])?l[1]:l[0];q('.nd b').textContent=(l[0].getMonth()===l[3].getMonth()?l[0].getDate():dm(l[0]))+' a '+dm(l[3]);na.disabled=!pg;ns.disabled=pg>6;
rd.forEach(function(r,k){var x=l[k],s=r.parentNode.querySelectorAll('small');r.value=dv(x);r.disabled=cheio(x);r.checked=+x===+dsel;s[0].textContent=SM[x.getDay()];r.parentNode.querySelector('b').textContent=x.getDate();s[1].textContent=r.disabled?'cheio':'livre';r.setAttribute('aria-label',dv(x)+', '+s[1].textContent)})}
function horas(){rh.forEach(function(r,k){r.disabled=(dsel.getDate()*3+k*5)%7<2});if(!rh.some(function(r){return r.checked&&!r.disabled}))rh.filter(function(r){return !r.disabled})[0].checked=true}
rd.forEach(function(r,k){r.addEventListener('input',function(){dsel=dsd[pg*4+k];horas()})});na.onclick=function(){pg--;dias()};ns.onclick=function(){pg++;dias()};dias();horas();
function assunto(t){return t==='assistencia'?v('as'):v('sv')}
function pinta(){var t=v('tipo');qa('[data-de]').forEach(function(x){x.hidden=x.dataset.de.split(' ').indexOf(t)<0});
q('#r-pedido').textContent=T[t];q('#r-assunto').textContent=assunto(t);q('#r-local').textContent=f.local.value||__LOCAL__;
var dt=t==='visita'?dv(dsel)+', '+v('hora'):t==='orcamento'?[v('dt'),v('pz')].filter(Boolean).join(' · '):'';q('#r-det').parentNode.hidden=!dt;q('#r-det').textContent=dt;q('#r-det-t').textContent=t==='visita'?__VIS__:'Detalhes';
q('#r-desc').parentNode.hidden=!f.desc.value.trim()||t==='visita';q('#r-desc').textContent=f.desc.value.trim();
q('#r-nome').textContent=f.nome.value||'Carla Dias';q('#r-resp').textContent=f.resp.value||'9xx xxx xxx';q('#r-foto').hidden=!fts.length||t==='visita'}
function limpa(){q('#feito').hidden=q('#fases').hidden=true}
f.addEventListener('input',function(){limpa();pinta()});
d.addEventListener('click',function(x){var a=x.target.closest('[data-sv]');if(!a)return;f.querySelector('[name=tipo][value=orcamento]').checked=true;f.querySelectorAll('[name=sv]')[+a.dataset.sv].checked=true;limpa();pinta()});
d.addEventListener('click',function(x){var a=x.target.closest('[data-tp]');if(!a)return;f.querySelector('[name=tipo][value='+a.dataset.tp+']').checked=true;limpa();pinta()});
function tira(){var p=PD.filter(function(z){return z.eu})[0];if(p)qa('#fases li').forEach(function(l,k){l.classList.toggle('on',k<=p.f)})}
f.addEventListener('submit',function(x){x.preventDefault();pinta();var t=v('tipo'),mk=t==='visita'?1:0;PD=PD.filter(function(z){return !z.eu});
PD.unshift({eu:1,n:128,nome:f.nome.value.trim()||'Carla Dias',t:assunto(t),l:(f.local.value.trim()||__LOCAL__)+(fts.length&&t!=='visita'?' · '+(fts.length===1?'1 fotografia':fts.length+' fotografias'):''),f:mk,vis:mk?q('#r-det').textContent:''});
lista();tira();q('#fases').hidden=false;var o=q('#feito');o.hidden=false;o.textContent='';o.append(el('b','',mk?__FEITO__+' '+q('#r-det').textContent+'. ':'Pedido n.º 128 recebido. '),'O cliente acompanha aqui as fases. Neste esboço, nada foi enviado. ');var a=el('a','','Ver do vosso lado');a.href='#lado';o.append(a)});
// do lado da empresa
var RS=__RS__,BT=__BT__;
function lista(){var u=q('.pds');u.textContent='';PD.forEach(function(p){var l=el('li',p.eu?'eu':''),c=el('div','ct'),i=el('div');i.append(el('b','',p.t),el('small','',p.nome+' · '+p.l),el('small','','Pedido n.º '+p.n+(p.eu?', o que acabou de enviar':', exemplo')));c.append(i,el('span','fz f'+p.f,FA[p.f]));l.append(c);
var a=el('div','ac'),r=el('p','rs'),b2=el('button','','Resposta pronta');r.hidden=!p.ab;r.textContent='“Olá, '+p.nome.split(' ')[0]+'! '+RS[p.f].replace('{n}',p.n).replace('{t}',p.t.toLowerCase()).replace('{v}',p.vis?' para '+p.vis:'').replace(/^./,function(z){return z.toUpperCase()})+'”';
if(p.f<3){var b=el('button','av',BT[p.f]);b.type='button';b.onclick=function(){p.f++;p.ab=0;lista();tira();var z=qa('.pds li')[PD.indexOf(p)].querySelector('button');if(z)z.focus()};a.append(b)}
b2.type='button';b2.setAttribute('aria-expanded',String(!!p.ab));b2.onclick=function(){p.ab=p.ab?0:1;r.hidden=!p.ab;b2.setAttribute('aria-expanded',String(!!p.ab))};a.append(b2);l.append(a,r);u.append(l)});
var s=PD.filter(function(p){return !p.f}).length,m=PD.filter(function(p){return p.f===2}).length;q('#cont').textContent=(s?s+(s===1?' pedido por responder':' pedidos por responder'):'Nenhum pedido por responder')+' · '+m+(m===1?' orçamento à espera do cliente':' orçamentos à espera do cliente')}
lista();pinta();
""" + X.LBL + r"""
var ss=window.speechSynthesis,b=q('.ouve'),vz=0,le=false;function cala(){vz++;if(ss)ss.cancel();le=false;lbl(b,false)}
function tx(z){return z?z.textContent.replace(/\s+/g,' ').trim():''}
if(!ss||!window.SpeechSynthesisUtterance)b.hidden=true;else{b.hidden=false;ss.getVoices();addEventListener('pagehide',cala)}
b.onclick=function(){var on=le;cala();if(on)return;var k=vz,L=[tx(q('h1')),tx(q('h1 + p'))];qa('.fct li').forEach(function(l){L.push(tx(l.querySelector('b'))+'. '+tx(l.querySelector('span')))});qa('.sv a>span').forEach(function(l){L.push(tx(l.querySelector('b'))+'. '+tx(l.querySelector('small')))});L.push('Contactos.');qa('#contactos .info span').forEach(function(z){L.push(tx(z))});
var V=ss.getVoices(),w=V.filter(function(z){return/^pt[-_]PT/i.test(z.lang)})[0]||V.filter(function(z){return/^pt/i.test(z.lang)})[0];if(V.length&&!w){b.classList.add('diz');b.querySelector('span').textContent='Sem voz em português neste aparelho';return}
le=true;lbl(b,true);L.forEach(function(t,j){var y=new SpeechSynthesisUtterance(t);y.lang='pt-PT';if(w)y.voice=w;y.rate=.95;var fim=function(){if(k===vz&&j===L.length-1)cala()};y.onend=fim;y.onerror=fim;ss.speak(y)})};
var pa=q('.par');pa.onclick=function(){lbl(pa,pa.closest('.mexe').classList.toggle('parado'))};
var fa=q('.fala'),fo=fa.querySelector('button');function fal(z){fa.classList.toggle('on',z);fo.setAttribute('aria-expanded',String(z));fo.setAttribute('aria-label',z?'Fechar contactos':'Contactar a empresa')}
function ver(){fa.classList.toggle('ver',scrollY>120)}addEventListener('scroll',ver,{passive:true});ver();
fo.onclick=function(){fal(!fa.classList.contains('on'))};d.addEventListener('click',function(x){if(!fa.contains(x.target)||x.target.closest('.fala a'))fal(false)});
d.addEventListener('keydown',function(x){if(x.key==='Escape'&&fa.classList.contains('on')){fal(false);fo.focus()}})})()"""

# Bloco "No vosso dia a dia" (02/01/2027): fala com a empresa, só com o que o esboço deixa experimentar. Não faz parte do site final.
DIA = [["Pedidos sem medidas nem fotografias", "O orçamento chega com local, tipo de trabalho e fotografias", "Experimentar o pedido", "orcamento"],
       ["“Então, e o meu orçamento?”", "Cada pedido fica numa lista, com a fase em que está", "Ver a lista", "lista"],
       ["Visitas combinadas ao telefone", "O cliente escolhe um dia que esteja livre", "Marcar uma visita", "visita"]]

def faiscas(d):
    """Faíscas presas ao ponto da soldadura: a caixa .sol tem o tamanho e a posição que a fotografia ocupa com background-size:cover."""
    if not d.get("faiscas"): return ""
    x, y, r = d["faiscas"]
    h = "".join(f'<i style="--x:{a}px;--s:-{b}px;--y:{c}px;--t:{t}s;--a0:-{o}s;--k:{k}"></i>' for a, b, c, t, o, k in
                ((-46, 26, 120, 1.9, .2, 1), (34, 34, 96, 1.6, .9, .8), (-18, 42, 150, 2.3, 1.4, 1.1), (58, 18, 130, 2.1, .5, .9), (-70, 14, 84, 1.7, 1.1, .7), (14, 48, 170, 2.6, 2, 1),
                 (-34, 38, 60, 1.5, .6, .8), (44, 8, 160, 2.4, 1.7, 1.1), (-8, 20, 110, 1.8, 1.3, .7), (78, 30, 70, 2, .1, .8), (-58, 6, 150, 2.5, 1.9, .9), (24, 12, 140, 2.2, .8, .7)))
    return f'<div class="sol" style="--r:{r}"><div style="left:{x}%;top:{y}%">{h}</div></div>'

def dia(d, t):
    l = d.get("dia", DIA)
    if not l: return ""
    if "dia" not in d and t["visita"] != "Visita": l = l[:2] + [[f'{t["visita"]} combinada ao telefone', l[2][1], "Escolher o dia", "visita"]]
    li = "".join(f'<li><p>{e(a)}</p><b>{e(b)}</b><a href="#{"lado" if z == "lista" else "pedido"}"{"" if z == "lista" else f' data-tp="{z}"'}>{e(c)} <span aria-hidden="true">→</span></a></li>' for a, b, c, z in l)
    return f'<section id="dia"><div class="w"><p class="ante">No vosso dia a dia</p><h2>O que este site pode tratar por vocês</h2><ul class="dd">{li}</ul><p class="nota">Estas linhas são só do esboço, para experimentarem. Não aparecem no site final.</p></div></section>\n'

def selos(d):
    """Avaliações verificadas do prospeto ("avaliacoes") ou, só no modelo fictício ("demo"), a etiqueta de exemplo ("nota_exemplo")."""
    l = [(a["nota"], a["fonte"] + (f' · {a["total"]} avaliações' if a.get("total") else "")) for a in d.get("avaliacoes", [])]
    if d.get("demo") and d.get("nota_exemplo"): l = [(d["nota_exemplo"], "avaliação de exemplo")]
    return '<div class="selos">' + "".join(f'<span class="selo"><em aria-hidden="true">★</em><b>{e(str(n))}</b><span>{e(t)}</span></span>' for n, t in l) + "</div>" if l else ""

def pagina(d, slug, A):
    """A = módulo gerar_auto (contraste, contagem, botão "Gostou do esboço?", próximos dias úteis)."""
    cor, ac = A.contraste(d.get("cor", "#1F3F5B"), 7), A.contraste(d.get("acento", "#2F6B8F"), 5.5)
    r, g, b = (int(cor[i:i + 2], 16) for i in (1, 3, 5)); tom = lambda k: "#%02X%02X%02X" % tuple(int(x + (255 - x) * k) for x in (r, g, b))
    marca = d.get("marca") or d["nome"]; lo = d["local"].split(" · "); terra = lo[0]; t = {**TX, **d.get("textos", {})}; sitio = t["local"][3] if len(t["local"]) > 3 else terra
    sv = d["servicos"]; nomes = [s["nome"] for s in sv]
    foto = lambda u: f"background-image:url({u})"
    serv = "".join(f'<li><a href="#pedir" data-sv="{k}">' + (f'<div class="fo" style="{foto(s["img"])}"></div>' if s.get("img") else f'<div class="si">{G.ico(s.get("ico", "chave"))}</div>') +
                   f'<span><b>{e(s["nome"])}</b><small>{e(s["desc"])}</small><em>Pedir orçamento</em></span></a></li>' for k, s in enumerate(sv))
    fct = '<ul class="fct">' + "".join(f"<li><b>{e(a)}</b><span>{e(z)}</span></li>" for a, z in d["factos"]) + "</ul>" if d.get("factos") else ""
    zonas = d.get("zonas") or []; zon = ""
    if zonas:
        zon = f'<div class="zona"><form id="zona" autocomplete="off"><label class="lb" for="z">Trabalhamos na sua zona?</label><div class="lin"><input class="cp" id="z" name="z" list="zl" placeholder="{e(d.get("zona_dica") or "O seu concelho")}"><button class="btn p" type="submit">Ver</button></div><datalist id="zl">{"".join(f"<option>{e(z)}</option>" for z in zonas)}</datalist></form><div class="res" id="zona-r" role="status">{e(", ".join(zonas[:6]))}{" e mais" if len(zonas) > 6 else ""}.</div></div>'
    dias = [x for x in A.proximos_dias(9) if x.weekday() < 5 and f"{x.day}/{x.month}" not in F.FERIADOS][:4]
    dn = "".join(f'<label><input type="radio" name="dia" value="{X.SEM[x.weekday()]}, {x.day} {X.MES[x.month - 1]}"{"" if k else " checked"}><small>{X.SEM[x.weekday()]}</small><b>{x.day}</b><small>livre</small></label>' for k, x in enumerate(dias))
    ass = d.get("assistencia", ["O que se passa?", ["Avaria", "Revisão", "Afinação", "Outro"]])
    abas = "".join(f'<label><input type="radio" name="tipo" value="{k}"{" checked" if k == d.get("abre", "orcamento") else ""}>{n}</label>' for k, n in [("orcamento", "Orçamento")] + ([("assistencia", "Assistência")] if ass else []) + [("visita", e(t["visita"]))])
    det = f'<fieldset data-de="orcamento"><legend>{e(d["detalhe"][0])}</legend>{F.radios("dt", d["detalhe"][1])}</fieldset>' if d.get("detalhe") else ""
    exs = d.get("exemplos") or [["Rui Matos", nomes[0], terra, 0], ["Helena Costa", nomes[min(1, len(nomes) - 1)], terra, 2]]
    ped = [{"n": 127 - k, "nome": n, "t": tr, "l": l, "f": z} for k, (n, tr, l, z) in enumerate(exs)]
    liga = {"pin": lambda t: "https://www.google.com/maps/search/?api=1&query=" + quote(t), "tel": lambda t: "tel:+351" + t.replace(" ", ""), "msg": lambda t: "mailto:" + t}
    info = [("pin", d.get("morada") or d["local"])] + [("rel", h) for h in d.get("horario", [])] + ([("tel", d["telefone"])] if d.get("telefone") else []) + ([("msg", d["email"])] if d.get("email") else [])
    inf = "".join(f"<div>{G.ico(i)}<span>" + (f'<a href="{e(liga[i](t))}"' + (' target="_blank" rel="noopener noreferrer"' if i == "pin" else "") + f">{e(t)}</a>" if i in liga else e(t)) + "</span></div>" for i, t in info)
    op = []
    if d.get("telefone"): op.append((liga["tel"](d["telefone"]), "tel", "Ligar", d["telefone"] + (" · rede fixa nacional" if d["telefone"][0] == "2" else " · rede móvel nacional"), ""))
    if d.get("email"): op.append((liga["msg"](d["email"]), "msg", "Enviar email", d["email"], ""))
    op += [("#pedir", "doc", t["cta"][0], "Com fotografias", "")] + ([(liga["pin"](d["morada"]), "pin", "Como chegar", "Abre o mapa", ' target="_blank" rel="noopener noreferrer"')] if d.get("morada") else [])
    fala = '<div class="fala"><div id="fala"><p>Falar connosco</p>' + "".join(f'<a href="{e(u)}"{x}>{G.ico(i)}<span><b>{t}</b><small>{e(n)}</small></span></a>' for u, i, t, n, x in op) + f'</div><button type="button" aria-label="Contactar a empresa" aria-expanded="false" aria-controls="fala">{G.ico("msg").replace("ico", "ico c", 1)}<svg class="ico x" viewBox="0 0 24 24" aria-hidden="true"><path d="M6 6l12 12M18 6L6 18"/></svg></button></div>'
    sig = d.get("sigla") or F.iniciais(marca) or marca[:1].upper()
    logo = f'<img src="{e(d["logo"])}" width="42" height="44" alt="">' if d.get("logo") else f'<span class="logo" aria-hidden="true">{e(sig)}</span>'
    topo = (f'<span class="ol">{e(marca)}</span><i>{e(d["marca_curta"])}</i>' if d.get("marca_curta") else e(marca)) + f'<small class="sb">{e(d.get("etiqueta") or d["local"])}</small>'
    ilus = " · fotografias ilustrativas" if d.get("fotos_ilustrativas") else ""
    faixa = d.get("aviso_html") or f'<b>Esboço de demonstração</b> preparado pela <a href="https://postigodigital.pt/">Postigo Digital</a> para {e(d["nome"])} · não é o site oficial{ilus} · <b>tudo ajustável ao vosso gosto</b>'
    cred = ""
    if d.get("creditos"):
        cred = '<br><span style="overflow-wrap:anywhere">Fotografias (recortadas ou reduzidas), Wikimedia Commons: ' + "; ".join(f'<a href="{e(c["foto"])}" rel="noopener">{e(c["autor"])}</a> (<a href="{e(c["url"])}" rel="noopener">{e(c["licenca"])}</a>)' for c in d["creditos"]) + "</span>"
    js = JS; J = lambda x: json.dumps(x, ensure_ascii=False).replace("</", "<\\/")
    for k, x in (("__FASES__", J(t["fases"])), ("__RS__", J(t["respostas"])), ("__BT__", J(t["botoes"])), ("__VIS__", J(t["visita"])), ("__FEITO__", J(t["feito"])), ("__PEDIDOS__", json.dumps(ped, ensure_ascii=False).replace("</", "<\\/")), ("__ZONAS__", json.dumps(zonas, ensure_ascii=False)), ("__FER__", json.dumps(F.FERIADOS)), ("__LOCAL__", J(sitio))): js = js.replace(k, x)
    menu = [("servicos", "Serviços"), ("pedir", t["cta"][0]), ("lado", "Do vosso lado"), ("contactos", "Contactos")]
    seta = lambda p: f'<svg viewBox="0 0 24 24" aria-hidden="true"><path d="{p}"/></svg>'
    fundo = f'{foto(d["hero"])};background-position:{e(d.get("hero_pos") or "center")}'
    return f'''<!DOCTYPE html><html lang="pt-PT"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><meta name="robots" content="noindex,nofollow"><meta name="color-scheme" content="only light">
<title>{e(marca)} · {"Modelo Empresa" if d.get("demo") else "Esboço"} · Postigo Digital</title><meta name="description" content="{e(d["sub"])}"><link rel="preload" as="image" href="{e(d["hero"])}" fetchpriority="high"><link rel="manifest" href="app.webmanifest"><link rel="apple-touch-icon" href="img/app-180.png"><meta name="theme-color" content="#FFFFFF"><style>:root{{--h:{cor};--a:{ac};--c:{tom(.93)};--c2:{tom(.86)}}}{F.CSS}{CSS}</style></head><body>
<a class="salta" href="#pedir">Saltar para o pedido de orçamento</a>
<div class="aviso">{faixa}</div>
<header><div class="w"><a class="marca" href="#topo">{logo}<span class="nm">{topo}</span></a><a class="btn p" href="#pedir" aria-label="{e(t["cta"][0])}"><span class="ol">{e(t["cta"][0])}</span><i>{e(t["cta"][1])}</i></a><button class="mn" type="button" aria-label="Menu" aria-expanded="false" aria-controls="menu"><svg viewBox="0 0 22 22" aria-hidden="true"><path d="M3 6h16M3 11h16M3 16h16"/></svg></button></div>
<nav class="menu" id="menu" aria-label="Secções"><div class="w">{"".join(f'<a href="#{i}">{e(t)}</a>' for i, t in menu)}</div></nav></header>
<main id="topo">
<div class="hero ch"><div class="capa mexe"><div class="ft" style="{fundo}">{faiscas(d)}</div>{F.anima(d.get("anima"))}<div class="w"><h1>{e(d["titulo"])}</h1><p>{e(d["sub"])}</p>{selos(d)}<div class="cts"><a class="btn" href="#pedir">{e(t["cta"][0])}</a><a class="btn t" href="#servicos">Ver serviços</a></div></div></div><div class="w">{zon}{fct}</div></div>
<section id="servicos"><div class="w"><h2>{e(d.get("t_serv") or "O que fazemos")}</h2>{f'<p class="lead">{e(d["l_serv"])}</p>' if d.get("l_serv") else ""}<ul class="sv">{serv}</ul></div></section>
{dia(d, t)}<section id="pedir" style="background:var(--c)"><div class="w"><h2>{e(t["t_pedir"])}</h2><p class="lead">{e(t["l_pedir"])}</p><div class="duas">
<form id="pedido" autocomplete="off"><fieldset><legend>O que precisa?</legend><div class="abas{"" if ass else " n2"}">{abas}</div></fieldset>
<fieldset data-de="orcamento visita"><legend>{e(t["para_que"])}</legend>{F.radios("sv", nomes)}</fieldset>{det}
{f'<fieldset data-de="assistencia" hidden><legend>{e(ass[0])}</legend>{F.radios("as", ass[1])}</fieldset>' if ass else ""}
<div data-de="orcamento assistencia"><span class="lb">Fotografias (opcional)</span><label class="aqui" id="foto-b"><input type="file" id="foto" accept="image/*" multiple aria-describedby="foto-nota"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M4 8h3.5L9 5.5h6L16.5 8H20v11H4z"/><circle cx="12" cy="13" r="3.4"/></svg><span>Juntar fotografias</span></label><p class="nota" id="foto-nota" role="status">Neste esboço as imagens não saem do seu telemóvel ou computador.</p><button class="tira" id="foto-x" type="button" hidden>Retirar as fotografias</button></div>
<div data-de="orcamento assistencia"><label class="lb" for="desc">Medidas ou outros pormenores (opcional)</label><textarea class="cp" id="desc" name="desc" maxlength="240" placeholder="{e(d.get("dica") or "O que já souber ajuda")}"></textarea></div>
<fieldset data-de="orcamento"><legend>Para quando?</legend>{F.radios("pz", ["Logo que possível", "Próximos meses", "Só a pedir preços"])}</fieldset>
<fieldset data-de="visita" hidden><legend>Que dia prefere?</legend><div class="nd"><button class="an" type="button" aria-label="Dias anteriores">{seta("M15 5l-7 7 7 7")}</button><b role="status"></b><button class="se" type="button">Mais dias{seta("M9 5l7 7-7 7")}</button></div><div class="ops dts">{dn}</div></fieldset>
<fieldset data-de="visita" hidden><legend>A que horas?</legend>{F.radios("hora", d.get("horas_visita") or ["9h00", "10h00", "11h00", "12h00", "14h00", "15h00", "16h00", "17h00"]).replace("ops", "ops hrs", 1)}<p class="nota" style="margin-top:8px">As horas riscadas já estão ocupadas.</p></fieldset>
<div><label class="lb" for="local">{e(t["local"][0])}</label><input class="cp" id="local" name="local" placeholder="{e(t["local"][1])}"></div>
<div><label class="lb" for="nome">Nome</label><input class="cp" id="nome" name="nome" placeholder="Nome de quem pede"></div>
<div><label class="lb" for="resp">Telemóvel ou email para a resposta</label><input class="cp" id="resp" name="resp" placeholder="Para receber o orçamento"></div>
<button class="btn p" type="submit">Enviar pedido</button><p class="nota">Formulário de demonstração: nada é enviado nem guardado. Dias e horas são exemplos.</p></form>
<div class="col"><div class="recibo chega"><h3>Assim chega o pedido</h3><dl><div><dt>Pedido</dt><dd id="r-pedido">Orçamento</dd></div><div><dt>Trabalho</dt><dd id="r-assunto">{e(nomes[0])}</dd></div><div><dt id="r-det-t">Detalhes</dt><dd id="r-det"></dd></div><div><dt>{e(t["local"][2])}</dt><dd id="r-local">{e(sitio)}</dd></div><div hidden><dt>Pormenores</dt><dd id="r-desc"></dd></div><div><dt>Nome</dt><dd id="r-nome">Carla Dias</dd></div><div><dt>Contacto</dt><dd id="r-resp">9xx xxx xxx</dd></div><div id="r-foto" hidden><dt>Fotografias</dt><dd class="fts"></dd></div></dl>
<ol class="fases" id="fases" hidden>{"".join(f"<li>{x}</li>" for x in t["fases"])}</ol><p id="feito" role="status" hidden></p><p class="nota" style="margin-top:14px">Chega por email, já com o que é preciso para responder. O nome e o contacto são inventados.</p></div></div>
</div></div></section>
<section id="lado"><div class="w"><h2>Do vosso lado: nenhum pedido esquecido</h2><p class="lead">Todos os pedidos num só sítio, no telemóvel. Experimente fazer avançar um.</p><p id="cont" role="status"></p><ul class="pds"></ul><p class="nota">Pedidos e nomes inventados. É uma lista opcional, que se junta ao site se fizer sentido.</p></div></section>
<section id="contactos"><div class="w"><h2>Contactos</h2><div class="info">{inf}</div><div class="legal"><a href="https://www.livroreclamacoes.pt/" target="_blank" rel="noopener noreferrer">Livro de Reclamações</a><span class="nota">No site final, a política de privacidade também fica aqui.</span></div></div></section>
{"" if d.get("demo") else A.gostou(marca, slug, *([d["gostou"]] if d.get("gostou") else []))}</main>
<footer>{e(d["nome"])} · {e(d["local"])}<br>Esboço preparado pela Postigo Digital · postigodigital.pt{cred}</footer>{"" if d.get("demo") else A.BEACON}
{fala}
<script>{js}</script></body></html>'''
