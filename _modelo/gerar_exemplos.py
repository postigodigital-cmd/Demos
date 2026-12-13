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
.tabs button.on{background:var(--v);color:var(--c)}
.tabp{display:none}.tabp.on{display:block}
/* calendário */
.cal{user-select:none}
.cal-top{display:flex;justify-content:space-between;align-items:center;margin-bottom:8px}
.cal-top b{font:600 17px Georgia,serif;color:var(--v);text-transform:capitalize}
.cal-top button{width:40px;height:40px;border-radius:50%;border:1px solid var(--l);background:#fff;font-size:18px;color:var(--v);cursor:pointer}
.cal-top button:disabled{opacity:.3}
.cal-g{display:grid;grid-template-columns:repeat(7,1fr);gap:4px;text-align:center}
.cal-g .ds{font-size:12px;color:var(--m);padding:4px 0}
.cal-g button{aspect-ratio:1;border:0;border-radius:10px;background:var(--c2);font:500 15px system-ui;color:var(--t);cursor:pointer;min-height:38px}
.cal-g button.oc{background:repeating-linear-gradient(135deg,#eee8dc 0 4px,#f6f1e7 4px 8px);color:#a9a99f;text-decoration:line-through;cursor:default}
.cal-g button.pas{background:none;color:#c4c1b6;cursor:default}
.cal-g button.in{background:#f1dcb2}
.cal-g button.sel{background:var(--v);color:var(--c)}
.cal-g button.hoje{box-shadow:inset 0 0 0 1.5px var(--d)}
.leg{display:flex;flex-wrap:wrap;gap:14px;font-size:13px;color:var(--m);margin-top:10px}
.leg i{display:inline-block;width:14px;height:14px;border-radius:4px;vertical-align:-2px;margin-right:5px;background:var(--c2)}
.leg i.oc{background:repeating-linear-gradient(135deg,#e4dccb 0 3px,#f6f1e7 3px 6px)}
.leg i.sel{background:var(--v)}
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
var DS={pt:['S','T','Q','Q','S','S','D'],en:['M','T','W','T','F','S','S']};
var DSL={pt:['domingo','segunda','terça','quarta','quinta','sexta','sábado'],en:['Sunday','Monday','Tuesday','Wednesday','Thursday','Friday','Saturday']};
function fd(d,ano){var l=L();return l=='en'?(DSL.en[d.getDay()]+', '+MES.en[d.getMonth()]+' '+d.getDate()):(DSL.pt[d.getDay()]+', '+d.getDate()+' de '+MES.pt[d.getMonth()])}
function $(s,c){return (c||document).querySelector(s)}
function $$(s,c){return Array.prototype.slice.call((c||document).querySelectorAll(s))}
$$('.lang button').forEach(function(b){b.onclick=function(){document.body.className=b.dataset.l;document.documentElement.lang=b.dataset.l;$$('.lang button').forEach(function(x){x.classList.toggle('on',x===b)});$$('.cal').forEach(function(c){c._r&&c._r()});document.dispatchEvent(new Event('lang'))}});
var vt=$('#voltar');if(vt)vt.onclick=function(e){if(document.referrer&&history.length>1){e.preventDefault();history.back()}};
if($('.lang')&&/^en\b/i.test(navigator.language||'')&&!/[?&]l=pt/.test(location.search)){$('.lang button[data-l=en]').click()}
/* chips e opções: um grupo por contentor */
$$('.chips,.opcoes').forEach(function(g){g.addEventListener('click',function(e){var b=e.target.closest('.chip,.opc');if(!b||b.disabled)return;e.preventDefault();if(g.hasAttribute('data-multi')){b.classList.toggle('on')}else{$$('.chip,.opc',g).forEach(function(x){x.classList.toggle('on',x===b)})}g.dispatchEvent(new CustomEvent('escolha',{detail:b}))})});
/* separadores */
$$('.tabs').forEach(function(t){t.addEventListener('click',function(e){var b=e.target.closest('button');if(!b)return;$$('button',t).forEach(function(x){x.classList.toggle('on',x===b)});$$(t.dataset.grupo).forEach(function(p){p.classList.toggle('on',p.id===b.dataset.tab)})})});
/* quantidades */
$$('.q').forEach(function(q){var o=$('output',q);q.addEventListener('click',function(e){var b=e.target.closest('button');if(!b)return;var n=+o.value+(b.dataset.d=='+'?1:-1);o.value=Math.max(0,n);q.dispatchEvent(new Event('muda',{bubbles:true}))})});
/* calendário: modo 'range' ou 'single'; livre(d) diz se o dia se pode escolher */
function cal(el,o){var hoje=new Date();hoje.setHours(0,0,0,0);var m=new Date(hoje.getFullYear(),hoje.getMonth(),1);el.sel=[];
 function r(){var l=L(),h='<div class="cal-top"><button type="button" data-m="-1" aria-label="&lt;">‹</button><b>'+MES[l][m.getMonth()]+' '+m.getFullYear()+'</b><button type="button" data-m="1" aria-label="&gt;">›</button></div><div class="cal-g">';
  DS[l].forEach(function(x){h+='<span class="ds">'+x+'</span>'});var p=(m.getDay()+6)%7;for(var i=0;i<p;i++)h+='<span></span>';
  var n=new Date(m.getFullYear(),m.getMonth()+1,0).getDate();
  for(var d=1;d<=n;d++){var dt=new Date(m.getFullYear(),m.getMonth(),d),c='',t=dt.getTime();
   if(dt<=hoje)c='pas';else if(!o.livre(dt))c='oc';
   if(el.sel[0]&&t==el.sel[0].getTime()||el.sel[1]&&t==el.sel[1].getTime())c+=' sel';else if(el.sel[1]&&dt>el.sel[0]&&dt<el.sel[1])c+=' in';
   if(t==hoje.getTime())c+=' hoje';
   h+='<button type="button" class="'+c+'" data-t="'+t+'">'+d+'</button>'}
  el.innerHTML=h+'</div>';$('[data-m="-1"]',el).disabled=m<=new Date(hoje.getFullYear(),hoje.getMonth(),1)}
 el._r=r;el.classList.add('cal');
 el.addEventListener('click',function(e){var b=e.target.closest('button');if(!b)return;
  if(b.dataset.m){m=new Date(m.getFullYear(),m.getMonth()+ +b.dataset.m,1);r();return}
  if(/pas|oc/.test(b.className))return;var d=new Date(+b.dataset.t);
  if(o.modo=='range'){if(el.sel.length!=1||d<=el.sel[0])el.sel=[d];else{for(var x=new Date(el.sel[0]);x<d;x.setDate(x.getDate()+1)){if(!o.livre(x)){el.sel=[d];r();o.muda&&o.muda(el.sel);return}}el.sel=[el.sel[0],d]}}else el.sel=[d];
  r();o.muda&&o.muda(el.sel)});r();return el}
/* dias ocupados fixos, iguais para todos os visitantes */
function slotOc(d,i){return (hashDia(d)*997+i*.618)%1<.3}
function hashDia(d){var x=d.getFullYear()*372+d.getMonth()*31+d.getDate();x=(x*2654435761)%4294967296;return x/4294967296}
/* formulários de demonstração: não enviam nada */
$$('form.demo').forEach(function(f){f.addEventListener('submit',function(e){e.preventDefault();if(f.antes&&f.antes()===false)return;var ok=$('#'+f.dataset.ok);if(ok){ok.classList.add('on');f.depois&&f.depois(ok);ok.scrollIntoView({behavior:'smooth',block:'center'})}})});
"""

ICS = '<link rel="icon" type="image/png" sizes="192x192" href="https://postigodigital.pt/favicon-192.png">'


def pagina(slug, *, titulo, desc, modulo, setor, marca, h1, sub, ola, corpo, cta_h, cta_p, wa, js="", bi=False, foto=None):
    """bi=True: página em PT e EN (os textos usam T())."""
    anc = "#online-" + setor
    fx = (f'<span class="pt">Exemplo fictício de {modulo[0]} · feito pela <a href="{SITE}{anc}">Postigo Digital</a></span>'
          f'<span class="en">Fictional example of {modulo[1]} · made by <a href="{SITE}en/{anc}">Postigo Digital</a></span>') if bi else \
         f'Exemplo fictício de {modulo[0]} · feito pela <a href="{SITE}{anc}">Postigo Digital</a>'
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
  <div class="leg"><span><i></i>{T("Livre","Available")}</span><span><i class="oc"></i>{T("Ocupado","Booked")}</span><span><i class="sel"></i>{T("A sua escolha","Your stay")}</span></div>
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
    <div class="lin2"><div><label for="a4">{T("Documento","ID document")}</label><select id="a4"><option>{T("Cartão de cidadão","ID card")}</option><option>{T("Passaporte","Passport")}</option></select></div>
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

def encomendas():
    prods = [("Pão de forma caseiro", "Fatiado na hora, se quiser"), ("Broa de milho", "Cozida em forno de lenha"),
             ("Caixa de 6 pastéis de nata", "Saem do forno às 8h e às 15h"), ("Bolo-rei", "Só nesta época"),
             ("Croissants (unidade)", "Simples ou com fiambre e queijo")]
    li = "".join(f'<li><div><b>{n}</b><br><span>{d}</span></div><div class="q"><button type="button" data-d="-">−</button><output>0</output><button type="button" data-d="+">+</button></div></li>' for n, d in prods)
    serv = [("Corte e brushing", "45 min"), ("Corte masculino", "30 min"), ("Coloração", "1h30"), ("Manicure", "45 min")]
    sv = "".join(f'<button class="opc{" on" if i == 0 else ""}"><div><b>{n}</b><span>{d}</span></div></button>' for i, (n, d) in enumerate(serv))
    corpo = f"""
<section>
  <div class="tabs" data-grupo=".tabp"><button class="on" data-tab="enc">Encomenda</button><button data-tab="mar">Marcação</button></div>
  <div class="tabp on" id="enc">
    <h2>Padaria Trigo Velho</h2>
    <p>Escolha o que quer levantar. A encomenda fica pronta à hora marcada.</p>
    <ul class="lista" id="prods">{li}</ul>
    <h3>Quando levanta?</h3>
    <div class="chips" id="dia1"></div>
    <div class="chips" style="margin-top:8px"><button class="chip">8h–10h</button><button class="chip on">10h–12h</button><button class="chip">15h–17h</button><button class="chip">17h–19h</button></div>
    <form class="demo" id="f1" data-ok="ok1">
      <div class="lin2"><div><label for="n1">Nome</label><input id="n1" required></div><div><label for="t1">Telemóvel</label><input id="t1" type="tel" required></div></div>
      <div class="resumo" id="r1">Ainda não escolheu nenhum produto.</div>
      <button class="btn cl lg">Fazer encomenda</button>
      <p class="nota">Paga ao levantar, na loja.</p>
    </form>
    <div class="ok" id="ok1"><b>Encomenda recebida</b><span id="o1"></span><p class="nota">Isto é um exemplo: nada foi enviado.</p></div>
  </div>
  <div class="tabp" id="mar">
    <h2>Salão Glicínia</h2>
    <p>Escolha o serviço, o dia e a hora. Recebe um lembrete na véspera.</p>
    <div class="opcoes" id="sv">{sv}</div>
    <h3>Dia</h3><div id="cal2"></div>
    <h3>Hora</h3><div class="chips" id="horas"><span class="nota">Escolha primeiro o dia.</span></div>
    <form class="demo" id="f2" data-ok="ok2">
      <div class="lin2"><div><label for="n2">Nome</label><input id="n2" required></div><div><label for="t2">Telemóvel</label><input id="t2" type="tel" required></div></div>
      <button class="btn cl lg">Marcar</button>
    </form>
    <div class="ok" id="ok2"><b>Marcação feita</b><span id="o2"></span><p class="nota">Isto é um exemplo: nada foi marcado.</p></div>
  </div>
</section>
<section class="dono">
  <h2>Do lado do negócio</h2>
  <p>Cada pedido chega por WhatsApp ou email, e há uma lista do dia para consultar ao balcão.</p>
  <div class="not"><small>Encomendas para levantar hoje</small>
  <ul class="lista"><li><b>Marta S.</b><span>10h–12h · 2 broas, 1 caixa de pastéis</span></li><li><b>João P.</b><span>15h–17h · 1 bolo-rei</span></li></ul></div>
  <div class="not"><small>Agenda de amanhã</small>
  <ul class="lista"><li><b>9h30 · Inês R.</b><span>Corte e brushing</span></li><li><b>11h00 · Paula M.</b><span>Coloração</span></li></ul></div>
  <p class="nota">Os dias de folga, as férias e a hora de fecho definem-se uma vez e o site já não deixa marcar nesses dias.</p>
</section>"""
    js = r"""
(function(){var h='',d=new Date();for(var i=1;i<=4;i++){var x=new Date(d);x.setDate(d.getDate()+i);if(x.getDay()==0){continue}h+='<button class="chip'+(h?'':' on')+'" data-t="'+x.getTime()+'">'+(i==1?'Amanhã':DSL.pt[x.getDay()]+' '+x.getDate())+'</button>'}$('#dia1').innerHTML=h})();
function tot(){var it=[];$$('#prods li').forEach(function(l){var n=+$('output',l).value;if(n)it.push(n+'× '+$('b',l).textContent)});$('#r1').innerHTML=it.length?'<b>A sua encomenda:</b> '+it.join(', '):'Ainda não escolheu nenhum produto.';return it}
$('#prods').addEventListener('muda',tot);
$('#f1').antes=function(){if(!tot().length){$('#r1').style.outline='2px solid #E9B25A';return false}};
$('#f1').depois=function(){$('#o1').textContent='Obrigado, '+$('#n1').value.split(' ')[0]+'. Fica pronta '+$('#dia1 .on').textContent.toLowerCase()+', no período das '+$('#dia1').nextElementSibling.querySelector('.on').textContent.replace('–',' às ')+'. Avisamos por mensagem se faltar alguma coisa.'};
cal($('#cal2'),{modo:'single',livre:function(d){return d.getDay()!=0&&d.getDay()!=1&&hashDia(d)>.15},muda:function(s){var h='',hs=['9h30','10h15','11h00','14h30','15h15','16h00','17h30'];hs.forEach(function(x,i){var o=slotOc(s[0],i);h+='<button class="chip" '+(o?'disabled':'')+'>'+x+'</button>'});$('#horas').innerHTML=h}});
$('#f2').antes=function(){if(!$('#cal2').sel.length||!$('#horas .on')){$('#horas').innerHTML=$('#horas .on')?$('#horas').innerHTML:'<span class="nota" style="color:#8a5a12">Escolha o dia e a hora.</span>'+($('#cal2').sel.length?$('#horas').innerHTML.replace(/<span[^>]*>.*?<\/span>/,''):'');return false}};
$('#f2').depois=function(){$('#o2').textContent=$('#sv .on b').textContent+' · '+fd($('#cal2').sel[0])+', às '+$('#horas .on').textContent+'. Recebe um lembrete por mensagem na véspera.'};
"""
    pagina("exemplo-encomendas", titulo="Exemplo de marcações e encomendas online",
           desc="Exemplo fictício de encomendas e marcações online para negócios locais, feito pela Postigo Digital.",
           modulo=("marcações e encomendas online",) * 2, setor="negocios", marca="Trigo Velho · Glicínia",
           h1="Os clientes marcam e encomendam a qualquer hora",
           sub="Mesmo com a loja fechada, o pedido fica feito e chega até si.",
           ola="Dois exemplos: uma padaria que recebe encomendas e um salão que recebe marcações. Experimente os dois.",
           corpo=corpo, js=js, foto="balcao-1.jpg",
           cta_h="Quer marcações ou encomendas no seu site?",
           cta_p="Adaptamos aos seus produtos ou serviços, ao horário e à forma como prefere receber os pedidos.",
           wa=wa("Olá, gostava de saber mais sobre marcações ou encomendas online."))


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
    pratos = "".join(f'<button class="chip" data-p="{p}">{p}</button>' for v in cats.values() for p, *_ in v[1])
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


def vales():
    corpo = """
<section>
  <h2><span class="n">1</span>Escolha o vale</h2>
  <div class="opcoes" id="tipo">
    <button class="opc on" data-n="Lanche para dois"><div><b>Lanche para dois</b><span>Dois cafés ou chás e dois bolos à escolha</span></div></button>
    <button class="opc" data-n="Bolo de aniversário"><div><b>Bolo de aniversário</b><span>Um bolo inteiro, por encomenda</span></div></button>
    <button class="opc" data-n="Workshop de pastelaria"><div><b>Workshop de pastelaria</b><span>Uma manhã na cozinha connosco</span></div></button>
  </div>
</section>
<section>
  <h2><span class="n">2</span>Personalize</h2>
  <form class="demo" id="f" data-ok="ok">
    <div class="lin2"><div><label for="pa">Para</label><input id="pa" required value="Mãe"></div><div><label for="de">De</label><input id="de" required value="Rita"></div></div>
    <label for="me">Mensagem</label><textarea id="me">Feliz Natal! Um miminho para quando lhe apetecer.</textarea>
    <label>Como envia?</label>
    <div class="chips" id="env"><button class="chip on">Por WhatsApp numa data</button><button class="chip">Por email</button><button class="chip">Imprimo eu</button></div>
    <h3>Pré-visualização</h3>
    <div id="vale" style="background:linear-gradient(135deg,#1E3227,#2B4536);color:#F3EEE3;border-radius:16px;padding:20px;position:relative;overflow:hidden">
      <div style="font:600 12px system-ui;letter-spacing:.14em;text-transform:uppercase;color:#E9B25A">Vale de oferta · Doces da Rosa</div>
      <div id="vt" style="font:600 24px/1.2 Georgia,serif;margin:10px 0 6px">Lanche para dois</div>
      <div id="vm" style="opacity:.9;font-size:15px"></div>
      <div style="display:flex;justify-content:space-between;margin-top:16px;font-size:13px;opacity:.8"><span id="vpd"></span><span>VAL-2412-07</span></div>
    </div>
    <button class="btn cl lg">Comprar vale</button>
    <p class="nota">O pagamento combina-se como o negócio preferir: MB WAY, transferência ou na loja.</p>
  </form>
  <div class="ok" id="ok"><b>Vale pronto</b>Num caso real, o vale segue com um código único depois de confirmado o pagamento. Isto é um exemplo: nada foi enviado.</div>
</section>
<section class="dono">
  <h2>Do lado do negócio</h2>
  <p>Quando o cliente aparece, confirma-se o código e o vale fica marcado como usado.</p>
  <div class="not"><small>Validar vale</small><div class="lin2"><input id="cod" value="VAL-2412-07" aria-label="Código"><button class="btn" id="val" type="button">Confirmar</button></div><div id="vr" class="nota"></div></div>
  <p class="nota">Vende-se mais no Natal, no Dia da Mãe e em aniversários, sem papel nem trocos.</p>
</section>"""
    js = r"""
function pv(){$('#vt').textContent=$('#tipo .on').dataset.n;$('#vm').textContent='“'+$('#me').value+'”';$('#vpd').textContent='Para '+$('#pa').value+' · de '+$('#de').value}
['pa','de','me'].forEach(function(i){$('#'+i).oninput=pv});$('#tipo').addEventListener('escolha',pv);pv();
var usado=false;$('#val').onclick=function(){var ok=/^VAL-2412-07$/i.test($('#cod').value.trim());$('#vr').innerHTML=!ok?'Código não encontrado.':usado?'⚠️ Este vale já foi usado.':'✓ Válido: '+$('#tipo .on').dataset.n+'. Marcado como usado.';if(ok)usado=true};
"""
    pagina("exemplo-vales", titulo="Exemplo de vales de oferta",
           desc="Exemplo fictício de vales de oferta online para negócios locais, feito pela Postigo Digital.",
           modulo=("vales de oferta",) * 2, setor="negocios", marca="Doces da Rosa",
           h1="Ofereça um vale da Doces da Rosa", sub="Para o Natal, aniversários e datas especiais.",
           ola="Escolha um vale, escreva a mensagem e veja como fica. Nada é comprado nem enviado.",
           corpo=corpo, js=js, foto="balcao-3.jpg",
           cta_h="Quer vender vales de oferta no seu site?",
           cta_p="Os vales levam o seu nome e as suas cores, com código único para validar ao balcão.",
           wa=wa("Olá, gostava de saber mais sobre os vales de oferta."))


def avisos():
    corpo = """
<section>
  <div class="tabs" data-grupo=".tabp"><button class="on" data-tab="neg">Negócio</button><button data-tab="ins">Instituição</button></div>
  <div class="tabp on" id="neg">
    <h2>Quinta das Romãs · produtos da época</h2>
    <p>Quer saber quando há morangos, compotas novas ou horários especiais? Inscreva-se e avisamos.</p>
    <label>O que quer receber?</label>
    <div class="chips" data-multi><button class="chip on">Produtos da época</button><button class="chip on">Promoções</button><button class="chip">Horários especiais</button></div>
    <h3>Um aviso típico</h3>
    <div class="tel"><div class="msg">🍓 Já há morangos da quinta! Esta semana na banca de sábado e por encomenda até sexta. Responda SAIR para deixar de receber.<small>09:15</small></div></div>
  </div>
  <div class="tabp" id="ins">
    <h2>Junta de Freguesia de Vale do Freixo</h2>
    <p>Receba os avisos importantes da freguesia no telemóvel ou no email.</p>
    <label>O que quer receber?</label>
    <div class="chips" data-multi><button class="chip on">Cortes de água e estradas</button><button class="chip on">Avisos importantes</button><button class="chip">Agenda cultural</button><button class="chip">Atividades seniores</button></div>
    <h3>Um aviso típico</h3>
    <div class="tel"><div class="msg">⚠️ Corte de água na Rua da Igreja amanhã, das 9h às 13h, para reparação da conduta. Pedimos desculpa pelo incómodo.<small>17:40</small></div></div>
  </div>
  <form class="demo" data-ok="ok" style="margin-top:6px">
    <div class="lin2"><div><label for="n">Nome</label><input id="n" required></div><div><label for="c">Telemóvel ou email</label><input id="c" required></div></div>
    <label class="check" style="margin-top:12px"><input type="checkbox" required>Aceito receber avisos. Posso sair a qualquer momento.</label>
    <button class="btn cl lg">Quero receber avisos</button>
  </form>
  <div class="ok" id="ok"><b>Inscrição feita</b>Vai receber só o que escolheu, e pode sair quando quiser. Isto é um exemplo: nada foi guardado.</div>
</section>
<section class="dono">
  <h2>Do seu lado</h2>
  <ul class="lista col">
    <li><b>Lista sempre em ordem</b><span>Quem se inscreve entra; quem sai, sai. Sem números perdidos em papéis.</span></li>
    <li><b>Por temas</b><span>Cada aviso vai só a quem pediu aquele tema.</span></li>
    <li><b>Com consentimento</b><span>Cada inscrição guarda a data e o que a pessoa aceitou, como pede a proteção de dados.</span></li>
  </ul>
</section>"""
    js = "if(/[?&]s=inst/.test(location.search))$('.tabs [data-tab=ins]').click();"
    pagina("exemplo-avisos", titulo="Exemplo de avisos por WhatsApp ou email",
           desc="Exemplo fictício de inscrição para avisos por WhatsApp ou email, para negócios e instituições. Feito pela Postigo Digital.",
           modulo=("avisos por WhatsApp ou email",) * 2, setor="negocios", marca="Quinta das Romãs · Vale do Freixo",
           h1="Avisos para quem os quer receber", sub="Novidades, promoções ou avisos importantes, no telemóvel.",
           ola="Veja o exemplo para um negócio e para uma junta de freguesia nos separadores abaixo.",
           corpo=corpo, js=js,
           cta_h="Quer avisar os seus clientes ou a população assim?",
           cta_p="Preparamos o formulário de inscrição no seu site e a forma simples de enviar os avisos.",
           wa=wa("Olá, gostava de saber mais sobre os avisos por WhatsApp ou email."))


# ---------------------------------------------------------------- EMPRESAS

def orcamento():
    corpo = """
<section>
  <div class="passos"><i class="on"></i><i class="on"></i><i class="on"></i></div>
  <form class="demo" id="f" data-ok="ok">
    <h2><span class="n">1</span>Que trabalho precisa?</h2>
    <div class="chips" id="tp"><button class="chip on">Cozinha</button><button class="chip">Casa de banho</button><button class="chip">Pintura</button><button class="chip">Telhado</button><button class="chip">Pavimentos</button><button class="chip">Outro</button></div>
    <label for="ds">Descreva em poucas palavras</label><textarea id="ds" required placeholder="Ex.: remodelar cozinha com cerca de 10 m², trocar bancada e azulejos."></textarea>
    <h2 style="margin-top:20px"><span class="n">2</span>Fotografias</h2>
    <p>Fotografias do espaço ajudam a dar um orçamento mais certo, muitas vezes sem visita.</p>
    <label class="btn lin" style="display:inline-flex;margin:0" for="ft">📷 Juntar fotografias</label><input id="ft" type="file" accept="image/*" multiple hidden>
    <div class="fotos" id="fts"></div>
    <p class="nota">As fotografias só aparecem no seu ecrã: neste exemplo, nada sai do telemóvel.</p>
    <h2 style="margin-top:20px"><span class="n">3</span>Onde e quando</h2>
    <div class="lin2"><div><label for="lc">Concelho</label><input id="lc" required></div>
    <div><label for="ur">Para quando?</label><select id="ur"><option>Sem pressa</option><option>Próximo mês</option><option>Urgente</option></select></div></div>
    <div class="lin2"><div><label for="nm">Nome</label><input id="nm" required></div><div><label for="tl">Telemóvel</label><input id="tl" type="tel" required></div></div>
    <label>Prefere que o contactemos por</label>
    <div class="chips"><button class="chip on">Telefone</button><button class="chip">WhatsApp</button><button class="chip">Email</button></div>
    <button class="btn cl lg">Pedir orçamento</button>
  </form>
  <div class="ok" id="ok"><b>Pedido recebido</b><span id="okt"></span><p class="nota">Isto é um exemplo: nada foi enviado.</p></div>
</section>
<section class="dono">
  <h2>Do lado da empresa</h2>
  <p>O pedido chega completo: o que é, onde, para quando e com fotografias. Dá para responder logo ou marcar só as visitas que valem a pena.</p>
  <div class="not"><small>Novo pedido de orçamento</small><b id="dt">Cozinha</b> · <span id="dl">Viseu</span> · <span id="du">Sem pressa</span><br><span id="dd" style="color:#4E5D53">Remodelar cozinha com cerca de 10 m².</span>
  <div class="fotos" id="dfts"><img src="../modelos/img/refugio-2.jpg" alt=""><img src="../modelos/img/luminosa-2.jpg" alt=""></div>
  <div class="acoes"><a class="btn" href="#" onclick="return false">Ligar</a><a class="btn lin" href="#" onclick="return false">Marcar visita</a></div></div>
</section>"""
    js = r"""
$('#ft').onchange=function(){var h='';Array.prototype.slice.call(this.files,0,6).forEach(function(f){h+='<img src="'+URL.createObjectURL(f)+'" alt="">'});$('#fts').innerHTML=h};
$('#f').depois=function(){$('#okt').textContent='Obrigado, '+$('#nm').value.split(' ')[0]+'. Respondemos em até 2 dias úteis, por '+$$('#f .chips')[1].querySelector('.on').textContent.toLowerCase()+'.';
 $('#dt').textContent=$('#tp .on').textContent;$('#dl').textContent=$('#lc').value;$('#du').textContent=$('#ur').value;$('#dd').textContent=$('#ds').value;if($('#fts').innerHTML)$('#dfts').innerHTML=$('#fts').innerHTML};
"""
    pagina("exemplo-orcamento", titulo="Exemplo de pedido de orçamento com fotografias",
           desc="Exemplo fictício de pedido de orçamento com fotografias para empresas de obras e serviços, feito pela Postigo Digital.",
           modulo=("pedido de orçamento com fotografias",) * 2, setor="empresas", marca="Remodelações Sobral",
           h1="Peça o seu orçamento", sub="Explique o trabalho e junte fotografias. Respondemos em até 2 dias úteis.",
           ola="Experimente com dados inventados. Pode juntar fotografias do telemóvel: ficam só no seu ecrã.",
           corpo=corpo, js=js, foto="obra-0.jpg",
           cta_h="Quer pedidos de orçamento mais completos?",
           cta_p="Adaptamos as perguntas aos seus trabalhos, para chegar ao primeiro contacto com tudo o que precisa.",
           wa=wa("Olá, gostava de saber mais sobre o pedido de orçamento com fotografias."))


def obras():
    obs = [("Muro em pedra à vista", "Exteriores", "Viseu", "obra-1.jpg", "Reconstrução de muro de suporte com pedra da região. 3 semanas."),
           ("Sala remodelada", "Interiores", "Mangualde", "refugio-2.jpg", "Pavimento, pintura e iluminação nova. 2 semanas."),
           ("Moradia recuperada", "Fachadas", "Tondela", "refugio-0.jpg", "Reboco, caixilharia e pintura exterior. 6 semanas."),
           ("Quarto com casa de banho", "Interiores", "Viseu", "luminosa-2.jpg", "Remodelação completa de quarto e casa de banho. 4 semanas."),
           ("Varanda e caixilharia", "Fachadas", "Nelas", "luminosa-1.jpg", "Novo pavimento exterior e janelas com corte térmico. 10 dias."),
           ("Muro de vedação", "Exteriores", "Mangualde", "obra-2.jpg", "Muro em pedra com 40 m de comprimento. 4 semanas."),
           ("Preparação de terreno", "Exteriores", "Tondela", "obra-3.jpg", "Limpeza, terraplanagem e drenagem. 1 semana.")]
    cards = "".join(f'<div class="card" data-t="{t}" data-z="{z}"><img src="../modelos/img/{img}" alt="{n}" loading="lazy"><div><b>{n}</b><span><span class="etq" style="margin:0 6px 0 0">{t}</span>{z} · {d}</span></div></div>' for n, t, z, img, d in obs)
    corpo = f"""
<section>
  <h2>Trabalhos feitos</h2>
  <label>Tipo</label>
  <div class="chips" id="ft"><button class="chip on" data-v="">Todos</button><button class="chip" data-v="Interiores">Interiores</button><button class="chip" data-v="Exteriores">Exteriores</button><button class="chip" data-v="Fachadas">Fachadas</button></div>
  <label>Zona</label>
  <div class="chips" id="fz"><button class="chip on" data-v="">Todas</button><button class="chip" data-v="Viseu">Viseu</button><button class="chip" data-v="Mangualde">Mangualde</button><button class="chip" data-v="Tondela">Tondela</button><button class="chip" data-v="Nelas">Nelas</button></div>
  <p class="nota" id="cont"></p>
  <div class="cards" id="cards">{cards}</div>
</section>
<section>
  <h2>Tem um trabalho parecido?</h2>
  <p>Peça orçamento a partir de qualquer trabalho da galeria. O pedido já leva a referência.</p>
  <div class="acoes"><a class="btn cl" href="../exemplo-orcamento/">Ver o pedido de orçamento</a></div>
</section>
<section class="dono">
  <h2>Do lado da empresa</h2>
  <p>No fim de cada obra, juntam-se 3 ou 4 fotografias, o tipo e a zona. A galeria organiza-se sozinha e quem procura um trabalho parecido encontra-o depressa.</p>
  <p class="nota">Cada trabalho também ajuda a empresa a aparecer no Google quando alguém procura esse serviço naquela zona.</p>
</section>"""
    js = r"""
function filtra(){var t=$('#ft .on').dataset.v,z=$('#fz .on').dataset.v,n=0;$$('#cards .card').forEach(function(c){var v=(!t||c.dataset.t==t)&&(!z||c.dataset.z==z);c.hidden=!v;if(v)n++});$('#cont').textContent=n?n+(n>1?' trabalhos':' trabalho'):'Ainda não há trabalhos com estes filtros.'}
$('#ft').addEventListener('escolha',filtra);$('#fz').addEventListener('escolha',filtra);filtra();
"""
    pagina("exemplo-obras", titulo="Exemplo de galeria de obras por tipo e zona",
           desc="Exemplo fictício de galeria de obras organizada por tipo e zona, feita pela Postigo Digital.",
           modulo=("galeria de obras por tipo e zona",) * 2, setor="empresas", marca="Remodelações Sobral",
           h1="Obras que já fizemos", sub="Filtre por tipo de trabalho e por zona.",
           ola="As fotografias são ilustrativas. Num site real, entram as obras da própria empresa.",
           corpo=corpo, js=js,
           cta_h="Quer mostrar os seus trabalhos assim?",
           cta_p="Organizamos as suas obras por tipo e zona, com fotografias, para quem procura algo parecido.",
           wa=wa("Olá, gostava de saber mais sobre a galeria de obras."))


def visita():
    corpo = """
<section>
  <h2><span class="n">1</span>Motivo da visita</h2>
  <div class="opcoes" id="mt">
    <button class="opc on"><div><b>Avaria</b><span>Algo deixou de funcionar</span></div></button>
    <button class="opc"><div><b>Manutenção</b><span>Limpeza e revisão anual</span></div></button>
    <button class="opc"><div><b>Instalação nova</b><span>Ar condicionado, bomba de calor ou caldeira</span></div></button>
  </div>
  <label for="cp">Código postal</label>
  <div class="lin2"><input id="cp" inputmode="numeric" placeholder="3500-000" maxlength="8"><button class="btn lin" type="button" id="vz">Verificar zona</button></div>
  <div class="nota" id="zr"></div>
</section>
<section>
  <h2><span class="n">2</span>Escolha o dia</h2>
  <div id="cal"></div>
  <div class="leg"><span><i></i>Com disponibilidade</span><span><i class="oc"></i>Sem visitas livres</span></div>
  <label>Período</label>
  <div class="chips" id="pr"><button class="chip on">Manhã (9h–13h)</button><button class="chip">Tarde (14h–18h)</button></div>
</section>
<section>
  <h2><span class="n">3</span>Morada e contacto</h2>
  <form class="demo" id="f" data-ok="ok">
    <label for="mo">Morada</label><input id="mo" required autocomplete="street-address">
    <div class="lin2"><div><label for="nm">Nome</label><input id="nm" required></div><div><label for="tl">Telemóvel</label><input id="tl" type="tel" required></div></div>
    <label for="eq">Marca e modelo do equipamento <small>(se souber)</small></label><input id="eq">
    <div class="resumo" id="rs">Escolha um dia no calendário.</div>
    <button class="btn cl lg">Pedir visita</button>
  </form>
  <div class="ok" id="ok"><b>Visita pedida</b><span id="okt"></span><p class="nota">Isto é um exemplo: nada foi marcado.</p></div>
</section>
<section class="dono">
  <h2>Do lado da empresa</h2>
  <p>As visitas ficam numa agenda, organizadas por dia e por zona, para poupar deslocações.</p>
  <div class="not"><small>Visitas de amanhã</small><ul class="lista"><li><b>Manhã · Viseu</b><span>Avaria · ar condicionado</span></li><li><b>Manhã · Viseu</b><span>Manutenção · caldeira</span></li><li><b>Tarde · Mangualde</b><span>Instalação nova</span></li></ul></div>
  <p class="nota">Os dias sem técnicos livres ficam fechados no calendário, e cada técnico vê só a sua agenda.</p>
</section>"""
    js = r"""
cal($('#cal'),{modo:'single',livre:function(d){return d.getDay()%6!=0&&hashDia(d)>.3},muda:rs});
function rs(){var s=$('#cal').sel;if(s.length)$('#rs').innerHTML='<b>'+$('#mt .on b').textContent+'</b> · '+fd(s[0])+' · '+$('#pr .on').textContent.toLowerCase()}
$('#pr').addEventListener('escolha',rs);$('#mt').addEventListener('escolha',rs);
$('#vz').onclick=function(){var v=$('#cp').value.trim();$('#zr').innerHTML=/^3[45]\d\d/.test(v)?'✓ Fazemos visitas nesta zona.':/^\d{4}/.test(v)?'Esta zona fica fora da nossa área habitual. Deixe o pedido e confirmamos se é possível.':'Escreva o código postal, por exemplo 3500-000.'};
$('#f').antes=function(){if(!$('#cal').sel.length){$('#rs').style.outline='2px solid #E9B25A';return false}};
$('#f').depois=function(){$('#okt').textContent='Para '+fd($('#cal').sel[0])+', '+$('#pr .on').textContent.toLowerCase()+'. Confirmamos a hora exata na véspera, por mensagem.'};
"""
    pagina("exemplo-visita", titulo="Exemplo de agenda de visitas técnicas",
           desc="Exemplo fictício de agenda de visitas técnicas online para empresas de serviços, feita pela Postigo Digital.",
           modulo=("agenda de visitas técnicas",) * 2, setor="empresas", marca="ClimaBeira",
           h1="Marque uma visita técnica", sub="Escolha um dia disponível. Confirmamos a hora na véspera.",
           ola="Experimente: o código postal 3500-000 está dentro da zona do exemplo.",
           corpo=corpo, js=js, foto="tecnico-1.jpg",
           cta_h="Quer que os clientes marquem as visitas sozinhos?",
           cta_p="Menos telefonemas para combinar datas e visitas organizadas por zona.",
           wa=wa("Olá, gostava de saber mais sobre a agenda de visitas técnicas."))


# ---------------------------------------------------------------- INSTITUIÇÕES

JF = "Junta de Freguesia de Vale do Freixo"


def ocorrencias():
    corpo = """
<section>
  <form class="demo" id="f" data-ok="ok">
  <h2><span class="n">1</span>O que se passa?</h2>
  <div class="chips" id="tp"><button class="chip on">Buraco na estrada</button><button class="chip">Iluminação</button><button class="chip">Lixo e limpeza</button><button class="chip">Árvores e jardins</button><button class="chip">Sinalização</button><button class="chip">Outro</button></div>
  <h2 style="margin-top:20px"><span class="n">2</span>Onde?</h2>
  <button type="button" class="btn lin" id="loc">📍 Usar a minha localização</button>
  <input id="lc" required placeholder="Ou escreva a rua e um ponto de referência" style="margin-top:10px">
  <h2 style="margin-top:20px"><span class="n">3</span>Fotografia e descrição</h2>
  <label class="btn lin" style="display:inline-flex;margin:0" for="ft">📷 Tirar ou juntar fotografia</label><input id="ft" type="file" accept="image/*" capture="environment" hidden>
  <div class="fotos" id="fts"></div>
  <label for="ds">Descrição <small>(opcional)</small></label><textarea id="ds"></textarea>
  <label for="ct">Contacto para acompanhar <small>(opcional)</small></label><input id="ct" placeholder="Telemóvel ou email">
  <button class="btn cl lg">Enviar ocorrência</button>
  </form>
  <div class="ok" id="ok"><b>Ocorrência registada</b>N.º <span id="nr"></span>. Pode acompanhar o estado nesta página. Isto é um exemplo: nada foi enviado.
    <ul class="lista" style="margin-top:10px"><li><b>Recebida</b><span class="estado r">agora</span></li><li><span>Em análise</span><span>–</span></li><li><span>Resolvida</span><span>–</span></li></ul></div>
</section>
<section>
  <h2>Ocorrências recentes</h2>
  <ul class="lista">
    <li><div><b>Iluminação · Rua do Moinho</b><br><span>Candeeiro apagado junto ao n.º 8</span></div><span class="estado f">Resolvida</span></li>
    <li><div><b>Buraco · Estrada da Ponte</b><br><span>Reportado por 3 pessoas</span></div><span class="estado a">Em análise</span></li>
    <li><div><b>Lixo · Largo da Feira</b><br><span>Monos junto ao ecoponto</span></div><span class="estado r">Recebida</span></li>
  </ul>
  <p class="nota">Quem já reportou não precisa de voltar a ligar: o estado muda aqui.</p>
</section>
<section class="dono">
  <h2>Do lado da junta</h2>
  <p>Todas as ocorrências num só sítio, com fotografia e localização, em vez de telefonemas, mensagens e papéis.</p>
  <ul class="lista col">
    <li><b>Por tipo e por rua</b><span>Fácil de passar à equipa certa.</span></li>
    <li><b>Estado à vista</b><span>Recebida, em análise, resolvida.</span></li>
    <li><b>Resumo do mês</b><span>Útil para as reuniões e para o relatório de atividades.</span></li>
  </ul>
</section>"""
    js = r"""
$('#loc').onclick=function(){$('#lc').value='Rua da Igreja, junto ao n.º 12 (exemplo)'};
$('#ft').onchange=function(){if(this.files[0])$('#fts').innerHTML='<img src="'+URL.createObjectURL(this.files[0])+'" alt="">'};
$('#f').depois=function(){$('#nr').textContent=new Date().getFullYear()+'-0'+(80+Math.floor(Math.random()*19));$('#f').hidden=true};
"""
    pagina("exemplo-ocorrencias", titulo="Exemplo de reporte de ocorrências",
           desc="Exemplo fictício de reporte de ocorrências com fotografia e localização para juntas de freguesia, feito pela Postigo Digital.",
           modulo=("reporte de ocorrências",) * 2, setor="instituicoes", marca=JF,
           h1="Reportar uma ocorrência", sub="Buracos, iluminação ou lixo: com fotografia e localização, em 30 segundos.",
           ola="Experimente. O botão de localização preenche uma morada de exemplo e a fotografia fica só no seu ecrã.",
           corpo=corpo, js=js, foto="junta-0.jpg",
           cta_h="Quer as ocorrências da sua freguesia organizadas?",
           cta_p="Um só sítio para a população reportar e para a junta acompanhar, sem instalar nenhuma app.",
           wa=wa("Olá, gostava de saber mais sobre o reporte de ocorrências."))


def marcacoes():
    corpo = """
<section>
  <h2><span class="n">1</span>O que quer marcar?</h2>
  <div class="tabs" data-grupo=".tabp"><button class="on" data-tab="at">Atendimento</button><button data-tab="es">Espaços</button><button data-tab="eq">Equipamentos</button></div>
  <div class="tabp on" id="at"><div class="opcoes g">
    <button class="opc on"><div><b>Atestados e declarações</b><span>Balcão da junta · 15 min</span></div></button>
    <button class="opc"><div><b>Espaço Cidadão</b><span>Renovações e pedidos de documentos · 20 min</span></div></button>
    <button class="opc"><div><b>Apoio social</b><span>Atendimento reservado · 30 min</span></div></button></div></div>
  <div class="tabp" id="es"><div class="opcoes g">
    <button class="opc"><div><b>Salão polivalente</b><span>Até 80 pessoas · reuniões e festas</span></div></button>
    <button class="opc"><div><b>Pavilhão desportivo</b><span>Por hora</span></div></button>
    <button class="opc"><div><b>Sala de reuniões</b><span>Até 12 pessoas</span></div></button></div></div>
  <div class="tabp" id="eq"><div class="opcoes g">
    <button class="opc"><div><b>Mesas e cadeiras</b><span>Para eventos de associações</span></div></button>
    <button class="opc"><div><b>Tenda</b><span>6 × 3 m, com montagem</span></div></button>
    <button class="opc"><div><b>Sistema de som</b><span>Colunas e microfone</span></div></button></div></div>
</section>
<section>
  <h2><span class="n">2</span>Dia e hora</h2>
  <div id="cal"></div>
  <h3>Hora</h3><div class="chips" id="hs"><span class="nota">Escolha primeiro o dia.</span></div>
</section>
<section>
  <h2><span class="n">3</span>Os seus dados</h2>
  <form class="demo" id="f" data-ok="ok">
    <div class="lin2"><div><label for="nm">Nome</label><input id="nm" required></div><div><label for="tl">Telemóvel</label><input id="tl" type="tel" required></div></div>
    <label for="as">Assunto <small>(opcional)</small></label><input id="as">
    <div class="resumo" id="rs">Escolha o serviço, o dia e a hora.</div>
    <button class="btn cl lg">Marcar</button>
  </form>
  <div class="ok" id="ok"><b>Marcação feita</b><span id="okt"></span><p class="nota">Isto é um exemplo: nada foi marcado.</p></div>
</section>
<section class="dono">
  <h2>Do lado da junta</h2>
  <p>Uma agenda por serviço e por espaço, com os pedidos do dia à vista. Os espaços ocupados deixam de aparecer como livres.</p>
  <div class="not"><small>Atendimento de amanhã</small><ul class="lista"><li><b>9h15</b><span>Atestado de residência</span></li><li><b>9h30</b><span>Espaço Cidadão</span></li><li><b>10h00</b><span>Apoio social</span></li></ul></div>
</section>"""
    js = r"""
$$('.opcoes.g').forEach(function(g){g.addEventListener('click',function(e){var b=e.target.closest('.opc');if(!b)return;$$('.opcoes.g .opc').forEach(function(x){x.classList.toggle('on',x===b)});rs()})});
cal($('#cal'),{modo:'single',livre:function(d){return d.getDay()%6!=0&&hashDia(d)>.12},muda:function(s){var h='';['9h00','9h15','9h30','10h00','10h30','11h00','14h00','14h30','15h00','16h00'].forEach(function(x,i){var o=slotOc(s[0],i);h+='<button class="chip" '+(o?'disabled':'')+'>'+x+'</button>'});$('#hs').innerHTML=h;rs()}});
$('#hs').addEventListener('escolha',rs);
function rs(){var s=$('#cal').sel,o=$('.opcoes.g .opc.on b'),h=$('#hs .on');$('#rs').innerHTML=(o?'<b>'+o.textContent+'</b>':'Escolha o serviço')+(s.length?' · '+fd(s[0]):'')+(h?' · '+h.textContent:'')}
$('#f').antes=function(){if(!$('#cal').sel.length||!$('#hs .on')||!$('.opcoes.g .opc.on')){$('#rs').style.outline='2px solid #E9B25A';return false}};
$('#f').depois=function(){$('#okt').textContent=$('.opcoes.g .opc.on b').textContent+' · '+fd($('#cal').sel[0])+', às '+$('#hs .on').textContent+'. Recebe a confirmação e um lembrete por mensagem.'};
"""
    pagina("exemplo-marcacoes", titulo="Exemplo de marcações online para instituições",
           desc="Exemplo fictício de marcações de atendimento, espaços e equipamentos para juntas de freguesia, feito pela Postigo Digital.",
           modulo=("marcações online",) * 2, setor="instituicoes", marca=JF,
           h1="Marque sem esperar ao telefone", sub="Atendimento, espaços e equipamentos, com dia e hora escolhidos por si.",
           ola="Experimente: escolha um serviço, um dia e uma hora livres.",
           corpo=corpo, js=js,
           cta_h="Quer marcações online na sua instituição?",
           cta_p="Menos filas e telefonemas, e a agenda de cada serviço organizada.",
           wa=wa("Olá, gostava de saber mais sobre as marcações online para instituições."))


def inscricoes():
    acts = [("Hidroginástica sénior", "Terças e quintas, 10h · Piscina municipal", 6, "associacao-0.jpg"),
            ("Aulas de guitarra", "Sábados, 15h · Sede da associação", 3, "associacao-1.jpg"),
            ("Caminhada da Primavera", "Domingo, 9h · Partida do Largo da Feira", 24, "junta-3.jpg"),
            ("Teatro para crianças", "Sextas, 18h · Dos 6 aos 12 anos", 0, "associacao-2.jpg")]
    cards = ""
    for n, d, v, img in acts:
        bt = f'<button class="btn cl" type="button" data-a="{n}" style="margin-top:10px">Inscrever</button>' if v else '<button class="btn lin" type="button" disabled style="margin-top:10px;opacity:.6">Lista de espera</button>'
        cards += f'<div class="card"><img src="../modelos/img/{img}" alt="" loading="lazy"><div><b>{n}</b><span>{d}</span><br><span class="vagas">{f"{v} vagas" if v else "Esgotado"}</span><br>{bt}</div></div>'
    corpo = f"""
<section>
  <h2>Atividades com inscrições abertas</h2>
  <div class="cards">{cards}</div>
</section>
<section id="form" hidden>
  <h2>Inscrição: <span id="an"></span></h2>
  <form class="demo" id="f" data-ok="ok">
    <label for="nm">Nome do participante</label><input id="nm" required>
    <div class="lin2"><div><label for="id">Idade</label><input id="id" type="number" min="1" max="110" required></div><div><label for="tl">Telemóvel</label><input id="tl" type="tel" required></div></div>
    <label for="ob">Alguma informação importante? <small>(saúde, alergias…)</small></label><textarea id="ob"></textarea>
    <label class="check"><input type="checkbox">Sou sócio da associação</label>
    <label class="check" style="margin-top:8px"><input type="checkbox" required>Autorizo o uso destes dados só para esta atividade.</label>
    <button class="btn cl lg">Confirmar inscrição</button>
  </form>
  <div class="ok" id="ok"><b>Inscrição feita</b><span id="okt"></span><p class="nota">Isto é um exemplo: nada foi enviado.</p></div>
</section>
<section class="dono">
  <h2>Do lado da associação</h2>
  <p>A lista de inscritos de cada atividade fica pronta, com as vagas a descer sozinhas. Quando esgota, abre a lista de espera.</p>
  <div class="not"><small>Inscritos · <span id="dl">Hidroginástica sénior</span></small>
  <ul class="lista" id="ls"><li><b>Maria do Céu A.</b><span>72 anos · sócia</span></li><li><b>José F.</b><span>68 anos</span></li><li><b>Lurdes P.</b><span>75 anos · sócia</span></li></ul>
  <div class="acoes"><button class="btn" type="button" id="xp">Exportar lista (Excel)</button></div></div>
  <p class="nota">O botão descarrega mesmo uma lista de exemplo, para ver como fica.</p>
</section>"""
    js = r"""
var atv='Hidroginástica sénior';
$$('[data-a]').forEach(function(b){b.onclick=function(){atv=b.dataset.a;$('#an').textContent=atv;$('#dl').textContent=atv;$('#form').hidden=false;$('#ok').classList.remove('on');$('#f').hidden=false;$('#form').scrollIntoView({behavior:'smooth'})}});
$('#f').depois=function(){$('#okt').textContent=$('#nm').value.split(' ')[0]+' está inscrito em “'+atv+'”. Recebe os detalhes e um lembrete por mensagem.';
 $('#ls').insertAdjacentHTML('beforeend','<li><b>'+$('#nm').value.replace(/</g,'')+'</b><span>'+$('#id').value+' anos · agora</span></li>');$('#f').hidden=true};
$('#xp').onclick=function(){var r=[['Atividade','Nome','Idade','Notas']];$$('#ls li').forEach(function(l){var s=$('span',l).textContent.split(' · ');r.push([atv,$('b',l).textContent,s[0].replace(' anos',''),s.slice(1).join(' ')])});
 var csv='﻿'+r.map(function(x){return x.map(function(c){return '"'+String(c).replace(/"/g,'""')+'"'}).join(';')}).join('\r\n');
 var a=document.createElement('a');a.href=URL.createObjectURL(new Blob([csv],{type:'text/csv'}));a.download='inscritos-exemplo.csv';a.click()};
"""
    pagina("exemplo-inscricoes", titulo="Exemplo de inscrições em atividades",
           desc="Exemplo fictício de inscrições online em atividades, cursos e eventos para associações e juntas, feito pela Postigo Digital.",
           modulo=("inscrições em atividades",) * 2, setor="instituicoes", marca="Associação Cultural do Freixo",
           h1="Inscreva-se nas nossas atividades", sub="Escolha a atividade e confirme em menos de um minuto.",
           ola="Experimente inscrever-se numa atividade e depois exporte a lista no fim da página.",
           corpo=corpo, js=js, foto="associacao-0.jpg",
           cta_h="Quer as inscrições da sua instituição online?",
           cta_p="Formulários simples para atividades, cursos e eventos, com a lista pronta a exportar.",
           wa=wa("Olá, gostava de saber mais sobre as inscrições em atividades."))


def documentos():
    docs = {
        "Atestado de residência": ["Cartão de cidadão", "Comprovativo de morada (fatura ou contrato)", "Duas testemunhas eleitoras na freguesia, se a junta pedir"],
        "Atestado de composição do agregado familiar": ["Cartão de cidadão de todos os membros", "Comprovativo de morada"],
        "Atestado de situação económica": ["Cartão de cidadão", "Última declaração de IRS ou comprovativo de rendimentos", "Comprovativo de morada"],
        "Prova de vida": ["Cartão de cidadão", "Documento da entidade que paga a pensão"],
    }
    ops = "".join(f'<button class="opc{" on" if i == 0 else ""}" data-d="{i}"><div><b>{n}</b></div></button>' for i, n in enumerate(docs))
    import json
    corpo = f"""
<section>
  <h2><span class="n">1</span>Que documento precisa?</h2>
  <div class="opcoes" id="dc">{ops}</div>
  <div class="resumo"><b>O que vai precisar</b><ul id="req" style="margin-top:6px"></ul></div>
  <p class="nota">A lista de documentos é ilustrativa: cada junta define a sua.</p>
</section>
<section>
  <h2><span class="n">2</span>Pedido</h2>
  <form class="demo" id="f" data-ok="ok">
    <label for="nm">Nome completo</label><input id="nm" required>
    <div class="lin2"><div><label for="tl">Telemóvel</label><input id="tl" type="tel" required></div><div><label for="em">Email</label><input id="em" type="email"></div></div>
    <label for="fi">Finalidade <small>(para que entidade é)</small></label><input id="fi" placeholder="Ex.: escola, banco, Segurança Social">
    <label class="btn lin" style="display:inline-flex;margin:12px 0 0" for="ft">📎 Juntar documentos</label><input id="ft" type="file" multiple hidden><div class="nota" id="fts"></div>
    <label>Como quer receber?</label>
    <div class="chips" id="rc"><button class="chip on">Levanto na junta</button><button class="chip">Por email, se possível</button></div>
    <button class="btn cl lg">Enviar pedido</button>
  </form>
  <div class="ok" id="ok"><b>Pedido recebido</b><span id="okt"></span><p class="nota">Isto é um exemplo: nada foi enviado.</p></div>
</section>
<section class="dono">
  <h2>Do lado da junta</h2>
  <p>O pedido chega com os documentos e a finalidade. Prepara-se com antecedência e avisa-se a pessoa quando está pronto, sem idas e voltas ao balcão.</p>
  <div class="not"><small>Pedidos de hoje</small><ul class="lista"><li><b>Atestado de residência</b><span class="estado a">Em preparação</span></li><li><b>Prova de vida</b><span class="estado f">Pronto</span></li></ul></div>
  <p class="nota">Alguns documentos exigem a presença da pessoa ou de testemunhas. A página explica isso antes do pedido.</p>
</section>"""
    js = "var REQ=" + json.dumps(list(docs.values()), ensure_ascii=False) + r""";
function req(){var i=+$('#dc .on').dataset.d;$('#req').innerHTML=REQ[i].map(function(x){return '<li>'+x+'</li>'}).join('')}
$('#dc').addEventListener('escolha',req);req();
$('#ft').onchange=function(){$('#fts').textContent=Array.prototype.map.call(this.files,function(f){return '📄 '+f.name}).join('  ')};
$('#f').depois=function(){$('#okt').textContent=$('#dc .on b').textContent+'. Avisamos por mensagem quando estiver pronto'+($('#rc .on').textContent.indexOf('junta')>-1?' para levantar.':'.')};
"""
    pagina("exemplo-documentos", titulo="Exemplo de pedido de documentos online",
           desc="Exemplo fictício de pedido de atestados e declarações online para juntas de freguesia, feito pela Postigo Digital.",
           modulo=("pedido de documentos online",) * 2, setor="instituicoes", marca=JF,
           h1="Peça atestados e declarações online", sub="Veja o que precisa, faça o pedido e levante quando estiver pronto.",
           ola="Escolha um documento para ver o que é preciso e experimente o pedido com dados inventados.",
           corpo=corpo, js=js,
           cta_h="Quer os pedidos de documentos online na sua junta?",
           cta_p="Menos idas ao balcão para a população e pedidos organizados para os serviços.",
           wa=wa("Olá, gostava de saber mais sobre os pedidos de documentos online."))


# ---------------------------------------------------------------- ÍNDICE

LISTA = [
    ("Alojamentos", "alojamentos", [("exemplo-reservas", "Calendário e reservas diretas"), ("exemplo-checkin", "Check-in online"),
                                    ("exemplo-guia", "Guia digital do hóspede"), ("exemplo-avaliacao", "Pedido de avaliação")]),
    ("Negócios locais", "negocios", [("exemplo-encomendas", "Marcações ou encomendas online"), ("exemplo-menu", "Menu ou catálogo digital com QR"),
                                     ("exemplo-vales", "Vales de oferta"), ("exemplo-avisos", "Avisos de novidades por WhatsApp")]),
    ("Empresas", "empresas", [("exemplo-orcamento", "Pedido de orçamento com fotografias"), ("exemplo-obras", "Galeria de obras por tipo e zona"),
                              ("exemplo-visita", "Agenda de visitas técnicas"), ("exemplo-avaliacao/?s=empresa", "Pedido de avaliação no Google")]),
    ("Instituições", "instituicoes", [("exemplo-ocorrencias", "Reportar ocorrências"), ("exemplo-marcacoes", "Marcações"),
                                      ("exemplo-inscricoes", "Inscrições em atividades"), ("exemplo-avisos/?s=inst", "Avisos por WhatsApp ou email"),
                                      ("exemplo-documentos", "Pedidos de documentos")]),
]


def indice():
    secs = ""
    for nome, s, it in LISTA:
        li = "".join(f'<a class="opc" href="../{u}{"" if "?" in u else "/"}"><div><b>{n}</b></div>→</a>' for u, n in it)
        secs += f'<section><h2>{nome}</h2><div class="opcoes">{li}</div></section>'
    h = f"""<!doctype html>
<html lang="pt"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><meta name="robots" content="noindex,nofollow">
<title>Exemplos de serviços online · Postigo Digital</title>{ICS}<style>{CSS}</style></head>
<body class="pt"><div class="faixa">Exemplos fictícios · feitos pela <a href="{SITE}#online-alojamentos">Postigo Digital</a></div>
<header><a class="voltar" href="{SITE}">← Voltar ao site</a><div class="top"><span class="marca">Postigo Digital</span></div>
<h1>Serviços online, em exemplos</h1><p>Um exemplo fictício de cada módulo, para ver no telemóvel como funciona.</p></header>
<main>{secs}</main>
<footer>Exemplos fictícios · nomes, dados e fotografias ilustrativos · <a href="{SITE}">postigodigital.pt</a></footer></body></html>
"""
    os.makedirs(os.path.join(RAIZ, "exemplos"), exist_ok=True)
    open(os.path.join(RAIZ, "exemplos", "index.html"), "w", encoding="utf-8").write(h)
    print("ok exemplos")


if __name__ == "__main__":
    for f in (reservas, checkin, avaliacao, encomendas, menu, vales, avisos, orcamento, obras, visita, ocorrencias, marcacoes, inscricoes, documentos, indice):
        f()
