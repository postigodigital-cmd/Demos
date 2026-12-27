# 10 modelos de esboço (pendente 56): 2 por tipo, com negócios fictícios e fotos livres (CC0).
# Uso: python3 _modelo/gerar_modelos.py   -> modelos/<id>/index.html + modelos/index.html (comparação)
# Os geradores atuais (gerar.py, gerar_local.py) não mudam: o Francisco escolhe primeiro quais modelos ficam.
import html, os, sys, datetime, random
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import extras as X  # peças comuns de 27/12 (movimento, contactos, aviso, calendário, acompanhar, instalar)
e = html.escape
RAIZ = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "modelos")

# ---------- peças comuns ----------
BASE = """
:root{color-scheme:only light}
*{box-sizing:border-box;margin:0;padding:0}html{scroll-behavior:smooth;scroll-padding-top:70px}
body{font-family:var(--fb);background:var(--bg);color:var(--tx);line-height:1.55;padding-bottom:96px;-webkit-font-smoothing:antialiased}
img{display:block;max-width:100%}
a{color:inherit}
.aviso{background:#E9B25A;color:#1E3227;font:12px/1.4 system-ui,sans-serif;text-align:center;padding:7px 12px}.aviso b{color:#1E3227}
header{position:sticky;top:0;z-index:20;display:flex;align-items:center;gap:10px;padding:10px 16px;background:var(--hbg);border-bottom:1px solid var(--ln);backdrop-filter:blur(8px)}
.marca{flex:1;min-width:0;font:var(--fm);color:var(--hc);text-decoration:none;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.marca.cp{font-size:15.5px;line-height:1.2}
.lg{font:600 12.5px system-ui,sans-serif;color:var(--hc);opacity:.8;white-space:nowrap}
.hb{flex:none;display:inline-flex;align-items:center;min-height:44px;font:600 14px system-ui,sans-serif;color:var(--bt);background:var(--a);border-radius:var(--r2);padding:0 14px;text-decoration:none;white-space:nowrap}
.mn{flex:none;width:44px;height:44px;border:1px solid var(--ln);border-radius:var(--r2);background:transparent;display:grid;place-items:center;cursor:pointer}
.mn i,.mn i:before,.mn i:after{display:block;width:18px;height:1.6px;background:var(--hc);position:relative;content:""}
.mn i:before{position:absolute;top:-6px}.mn i:after{position:absolute;top:6px}
a:focus-visible,button:focus-visible{outline:3px solid var(--a2);outline-offset:2px}
.gav{position:fixed;inset:0;z-index:30;overflow:hidden;background:rgba(0,0,0,.4);opacity:0;visibility:hidden;transition:opacity .2s,visibility .2s}
.gav.on{opacity:1;visibility:visible}
.gav nav{position:absolute;top:0;right:0;bottom:0;width:min(82vw,320px);background:var(--bg);padding:22px;transform:translateX(100%);transition:transform .25s;display:flex;flex-direction:column;gap:4px}
.gav.on nav{transform:none}
.gav nav a{font:500 19px var(--ft);color:var(--tx);text-decoration:none;padding:12px 0;border-bottom:1px solid var(--ln)}
.gav nav .x{align-self:flex-end;width:44px;height:44px;margin-right:-10px;border:0;background:none;font:28px/1 system-ui;color:var(--tx);cursor:pointer;margin-bottom:8px}
@media(max-width:420px){.lg{display:none}}
.gav .lgd{font:600 14px system-ui,sans-serif;color:var(--sv);margin-top:14px}
.k{font:600 11.5px system-ui,sans-serif;letter-spacing:.16em;text-transform:uppercase;color:var(--a2)}
h1,h2,h3{font-family:var(--ft);font-weight:var(--fw);line-height:1.1;letter-spacing:var(--ls);text-wrap:balance}
h2{font-size:30px;color:var(--h);margin:8px 0 14px}
section{padding:44px 20px}
.lead{color:var(--sv);max-width:36ch}
.btn{display:flex;justify-content:center;align-items:center;gap:8px;text-decoration:none;font:600 16px system-ui,sans-serif;padding:15px 18px;border-radius:var(--r2);min-height:50px}
.p{background:var(--a);color:var(--bt)}.o{border:1.5px solid currentColor}
.ctas{display:grid;gap:10px;margin-top:22px}
.card{background:var(--cb);border:1px solid var(--ln);border-radius:var(--r);overflow:hidden}
.foto{aspect-ratio:16/10;background:#ddd center/cover}
.ct{padding:14px 16px}.ct b{display:block;font:var(--fw) 20px/1.2 var(--ft);color:var(--h);margin-bottom:3px}.ct span{color:var(--sv);font-size:15px}
.grid{display:grid;gap:14px}
.nota{font:12.5px system-ui,sans-serif;color:var(--sv)}
.lista{list-style:none}.lista li{display:flex;justify-content:space-between;gap:14px;padding:13px 0;border-bottom:1px solid var(--ln)}
.lista li b{font-weight:600}.lista li small{display:block;color:var(--sv);font-size:14px}.lista .pr{white-space:nowrap;font-weight:600;color:var(--h)}
.chips{display:flex;flex-wrap:wrap;gap:8px}.chips span{border:1px solid var(--ln);border-radius:99px;padding:8px 13px;font:500 14px system-ui,sans-serif;background:var(--cb)}
.chips span.on{background:var(--a);color:var(--bt);border-color:var(--a)}.chips span.x{opacity:.4;text-decoration:line-through}
.form{background:var(--cb);border:1px solid var(--ln);border-radius:var(--r);padding:18px;display:grid;gap:12px}
.campo{border:1px solid var(--ln);border-radius:calc(var(--r2) - 2px);padding:12px 14px;font:15px system-ui,sans-serif;color:var(--sv);background:var(--bg)}
.campo.alto{min-height:84px}.campo .ico{display:inline-block;vertical-align:middle;margin:-3px 6px 0 0}
a.form,.grid>.form{align-content:start}
.lbl{font:600 12.5px system-ui,sans-serif;color:var(--sv);text-transform:uppercase;letter-spacing:.08em}
.info{display:grid;gap:10px;font-size:15.5px}.info div{display:flex;gap:12px;align-items:flex-start}
.ico{flex:none;width:22px;height:22px;stroke:var(--a2);stroke-width:1.5;fill:none;stroke-linecap:round;stroke-linejoin:round;margin-top:1px}
.mapa{position:relative;height:160px;border-radius:var(--r);overflow:hidden;background:var(--c1);border:1px solid var(--ln)}.mapa svg{display:block;width:100%;height:100%}.mapa span{position:absolute;left:12px;bottom:12px;background:var(--cb);color:var(--tx);border:1px solid var(--ln);border-radius:99px;padding:6px 12px;font:600 13px system-ui,sans-serif}
footer{padding:28px 20px 34px;text-align:center;font:13px system-ui,sans-serif;color:var(--sv)}
.barra{position:fixed;left:0;right:0;bottom:0;z-index:15;display:grid;grid-template-columns:1fr 1fr;gap:10px;padding:10px 16px 22px;background:var(--hbg);border-top:1px solid var(--ln);backdrop-filter:blur(8px);transform:translateY(110%);transition:transform .25s}
.barra.on{transform:none}.barra .btn{padding:12px 8px;font-size:15px;min-height:46px}.barra .w{border:1.5px solid var(--hc);color:var(--hc)}
.selos{display:flex;flex-wrap:wrap;gap:8px;margin-top:14px}.selo{display:inline-flex;align-items:center;gap:6px;border-radius:99px;padding:6px 12px;font:500 13.5px system-ui,sans-serif;background:var(--cb);border:1px solid var(--ln);color:var(--tx)}.selo em{font-style:normal;color:#E0A21B}.selo b{font-size:15px}.hf .selo,.hb2 .selo{background:rgba(255,255,255,.14);border-color:rgba(255,255,255,.35);color:#fff}
.rv{opacity:0;transform:translateY(14px);transition:opacity .5s ease,transform .5s ease}.rv.vis{opacity:1;transform:none}
@media (prefers-reduced-motion:reduce){.rv{opacity:1;transform:none;transition:none}html{scroll-behavior:auto}.gav,.gav nav,.barra{transition:none}}
@media(min-width:760px){body{max-width:760px;margin:0 auto;box-shadow:0 0 0 1px var(--ln)}header{max-width:760px;margin:0 auto}.barra{max-width:760px;margin:0 auto}}
"""

ICO = {
 "pin": '<path d="M12 21s-6-5.5-6-11a6 6 0 0 1 12 0c0 5.5-6 11-6 11z"/><circle cx="12" cy="10" r="2.2"/>',
 "rel": '<circle cx="12" cy="12" r="8.5"/><path d="M12 7.5V12l3 2"/>',
 "tel": '<path d="M5 4h4l2 5-2.5 1.5a11 11 0 0 0 5 5L15 13l5 2v4a2 2 0 0 1-2 2A16 16 0 0 1 3 6a2 2 0 0 1 2-2"/>',
 "msg": '<path d="M4 5h16v11H9l-5 4z"/>',
 "ok": '<path d="M4 12.5l5 5L20 6.5"/>',
 "cam": '<path d="M4 8h3l2-2h6l2 2h3v11H4z"/><circle cx="12" cy="13" r="3.5"/>',
 "doc": '<path d="M7 3h7l4 4v14H7z"/><path d="M14 3v4h4M10 12h5M10 16h5"/>',
 "cal": '<rect x="4" y="5" width="16" height="15" rx="2"/><path d="M4 10h16M9 3v4M15 3v4"/>',
 "alerta": '<path d="M12 4l9 16H3z"/><path d="M12 10v4M12 17v.5"/>',
 "neve": '<path d="M12 3v18M4.2 7.5l15.6 9M19.8 7.5l-15.6 9M9.5 4.5L12 7l2.5-2.5M9.5 19.5L12 17l2.5 2.5"/>',
 "gota": '<path d="M12 3.5s6 6.5 6 10.5a6 6 0 0 1-12 0c0-4 6-10.5 6-10.5z"/>',
 "chave": '<path d="M20 6.5a4.5 4.5 0 0 1-6 5.6L7 19a2 2 0 0 1-3-3l6.9-7A4.5 4.5 0 0 1 17 3.500l-2.800 2.800 2.500 2.500z"/>',
 "casa": '<path d="M4 11l8-7 8 7M6 9.500V20h12V9.500M10 20v-6h4v6"/>',
 "loja": '<path d="M5 20V5h9v15M14 10h5v10M3 20h18M8 8.500h3M8 12h3M8 15.500h3"/>',
 "sol": '<circle cx="12" cy="12" r="3.500"/><path d="M12 4v2M12 18v2M4 12h2M18 12h2M6.300 6.300l1.400 1.400M16.300 16.300l1.400 1.400M17.700 6.300l-1.400 1.400M7.700 16.300l-1.400 1.400"/>',
 "tomada": '<rect x="5" y="3.500" width="14" height="17" rx="2"/><circle cx="12" cy="13" r="4"/><path d="M8 7h3"/>',
 "pessoas": '<circle cx="9" cy="9" r="3"/><path d="M3.5 19a5.5 5.5 0 0 1 11 0"/><circle cx="17" cy="10" r="2.3"/><path d="M15.5 19a4.5 4.5 0 0 1 5.5-4.3"/>',
}
def ico(n): return f'<svg class="ico" viewBox="0 0 24 24" aria-hidden="true">{ICO[n]}</svg>'

# Mapa desenhado (sem serviços externos): ruas, um jardim, um rio e o marcador, nas cores do modelo
MAPA = '<div class="mapa" style="margin-top:16px"><svg viewBox="0 0 360 160" preserveAspectRatio="xMidYMid slice" aria-hidden="true"><path d="M-10 128c70-26 120 18 190-4s120-34 190-14v60H-10z" fill="#9CC3D5" opacity=".45"/><rect x="28" y="18" width="78" height="46" rx="8" fill="#9DB88A" opacity=".45"/><g fill="none" stroke="var(--cb)" stroke-linecap="round"><path d="M-10 84c90-12 150 16 380-26" stroke-width="11"/><path d="M132-10l22 180M262-10l-16 180" stroke-width="8"/><path d="M-10 34l150-14M154 34l120-20 100 12M200 74l12 60M60 84l-10 60M310 62l14 60" stroke-width="5"/></g><g transform="translate(196 72)"><ellipse cy="2" rx="9" ry="3" opacity=".25"/><path d="M0 0s-14-13-14-25a14 14 0 0 1 28 0C14-13 0 0 0 0z" fill="var(--a2)"/><circle cy="-25" r="5" fill="#fff"/></g></svg><span>Mapa ilustrativo</span></div>'

def info(m):
    return f'''<div class="info">{''.join(f"<div>{ico(i)}<span>{e(t)}</span></div>" for i,t in m["info"])}</div>'''

def calendario(seed):
    hoje = datetime.date.today(); m = (hoje.replace(day=1) + datetime.timedelta(days=32)).replace(day=1)
    MES = ["janeiro","fevereiro","março","abril","maio","junho","julho","agosto","setembro","outubro","novembro","dezembro"]
    rnd = random.Random(seed); dias = ((m.replace(day=28) + datetime.timedelta(days=4)).replace(day=1) - m).days
    oc = set()
    for _ in range(4):
        i = rnd.randint(1, dias - 3); oc.update(range(i, i + rnd.randint(2, 4)))
    ini = next(x for x in range(9, dias - 4) if not set(range(x, x + 3)) & oc)
    cel = "".join("<i></i>" for _ in range(m.weekday()))
    for d in range(1, dias + 1):
        c = "o" if d in oc else ("s" if ini <= d < ini + 3 else "")
        cel += f'<span class="{c}">{d}</span>'
    return f'''<div class="form cal" data-mes="{m.year}-{m.month}" data-ini="{ini}"><div style="display:flex;justify-content:space-between;align-items:baseline"><b style="font:var(--fw) 19px var(--ft);color:var(--h)">Disponibilidade</b><span class="nota" style="text-transform:capitalize">{MES[m.month-1]} {m.year}</span></div>
<div class="sem"><i>S</i><i>T</i><i>Q</i><i>Q</i><i>S</i><i>S</i><i>D</i></div><div class="dias">{cel}</div>
<div class="nota">Livre · <s>ocupado</s> · a sua estadia. Calendário ligado ao Booking e ao Airbnb.</div>
<a class="btn p" href="#">Pedir reserva para {ini}–{ini+3} {MES[m.month-1][:3]}</a><div class="nota">O pedido chega por email e WhatsApp, sem comissões. Datas ilustrativas.</div></div>'''
# Esboço aberto meses depois: se o mês do calendário já passou, redesenha-o para o mês seguinte ao de hoje (datas ilustrativas)
CAL_JS = """
<script>(function(){var c=document.querySelector('.cal[data-mes]'),h=new Date(),q=c.dataset.mes.split('-');if(new Date(+q[0],+q[1],1)>h)return;
var M=['janeiro','fevereiro','março','abril','maio','junho','julho','agosto','setembro','outubro','novembro','dezembro'],p=new Date(h.getFullYear(),h.getMonth()+1,1),n=new Date(p.getFullYear(),p.getMonth()+1,0).getDate(),i=+c.dataset.ini,v=(p.getDay()+6)%7,o='',d,k;
var cl=[].map.call(c.querySelectorAll('.dias span'),function(x){return x.className});
for(k=0;k<v;k++)o+='<i></i>';for(d=1;d<=n;d++)o+='<span class="'+(cl[d-1]||'')+'">'+d+'</span>';
c.dataset.mes=p.getFullYear()+'-'+(p.getMonth()+1);c.querySelector('.dias').innerHTML=o;c.querySelector('.nota').textContent=M[p.getMonth()]+' '+p.getFullYear();
c.querySelector('.btn').textContent='Pedir reserva para '+i+'–'+(i+3)+' '+M[p.getMonth()].slice(0,3)})()</script>"""
CAL_CSS = """.sem,.dias{display:grid;grid-template-columns:repeat(7,1fr);gap:4px;text-align:center}.sem i{font:600 11px system-ui;color:var(--sv);font-style:normal}
.dias span{font:14px system-ui;padding:8px 0;border-radius:8px;background:var(--c2)}.dias span.o{border:0;opacity:.45;text-decoration:line-through;background:transparent}.dias span.s{background:var(--a);color:var(--bt);font-weight:600}"""

def pagina(m, corpo, css_extra=""):
    v = m["vars"]
    varcss = ":root{" + ";".join(f"--{k}:{x}" for k, x in v.items()) + "}"
    menu = "".join(f'<a href="#{i}">{e(t)}</a>' for i, t in m["menu"])
    return f'''<!DOCTYPE html><html lang="pt"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><meta name="robots" content="noindex,nofollow"><meta name="color-scheme" content="only light">
<meta name="description" content="{e(m["sub"])}">
<link rel="preload" as="image" href="{img(m, m.get("foto_topo", 0))}" fetchpriority="high">
<title>{e(m["nome"])} · {m.get("titulo_pag") or ("Modelo "+e(m["modelo"]))} · Postigo Digital</title><style>{varcss}{BASE}{CAL_CSS}{css_extra}{X.CSS}</style>{X.cabeca(m)}</head><body>
<div class="aviso">{m.get("aviso_html") or ('<b>Modelo "'+e(m["modelo"])+'"</b> · negócio fictício · fotografias ilustrativas · <b>tudo ajustável</b>')}</div>
<header><a class="marca{" cp" if len(m["nome"]) > 16 else ""}" href="#"><span class="nm">{e(m["nome"])}</span>{f'<span class="sb">{e(X.etiqueta(m))}</span>' if X.etiqueta(m) else ""}</a><span class="lg">PT · EN</span><a class="hb" href="#{m["cta_id"]}">{e(m["cta_curto"])}</a><button class="mn" type="button" aria-label="Menu" aria-expanded="false"><i></i></button></header>
<div class="gav" inert><nav aria-label="Secções"><button class="x" type="button" aria-label="Fechar">×</button>{menu}<a href="#contactos">Contactos</a><span class="lgd">PT · EN</span></nav></div>
<main>
{corpo}
{X.instalar(m)}
<section id="contactos" class="rv"><div class="k">Contactos</div><h2>{e(m["t_contactos"])}</h2>{info(m)}{MAPA}</section>
{X.publicar(m)}
</main>
<footer>{e(m["nome"])} · {e(m["local"])}<br><span style="font-size:12px">{m.get("rodape") or "Modelo de esboço da Postigo Digital · postigodigital.pt"}</span></footer>{m.get("beacon","")}
{X.contactos(m)}
<script>(function(){{var g=document.querySelector('.gav'),b=document.querySelector('.mn');function t(o){{g.classList.toggle('on',o);b.setAttribute('aria-expanded',o);g.inert=!o;if(o)g.querySelector('.x').focus();else b.focus({{preventScroll:true}})}}
b.onclick=function(){{t(true)}};document.addEventListener('keydown',function(x){{if(x.key==='Escape'&&g.classList.contains('on'))t(false)}});g.onclick=function(x){{if(x.target===g||x.target.closest('a')||x.target.closest('.x'))t(false)}};
var br=document.querySelector('.barra'),h=document.querySelector('.hero');if('IntersectionObserver' in window){{new IntersectionObserver(function(x){{br.classList.toggle('on',!x[0].isIntersecting)}}).observe(h);
var io=new IntersectionObserver(function(x){{x.forEach(function(y){{if(y.isIntersecting){{y.target.classList.add('vis');io.unobserve(y.target)}}}})}},{{rootMargin:'0px 0px -8% 0px'}});document.querySelectorAll('.rv').forEach(function(r){{io.observe(r)}})}}else{{br.classList.add('on');document.querySelectorAll('.rv').forEach(function(r){{r.classList.add('vis')}})}}}})()</script>{CAL_JS if "form cal" in corpo else ""}{X.js(m)}
</body></html>'''

# Fotografias escolhidas a 26/12 para os modelos; as antigas (sem "b") continuam nas páginas exemplo-*
NOVAS = {"refugio-0", "refugio-1", "refugio-2", "luminosa-0", "loja-2", "loja-3", "estudio-0", "obra-2", "obra-3", "tecnico-3", "junta-0", "junta-1", "associacao-2"}
def img(m, i):
    if m.get("imgs"): return m["imgs"][i % len(m["imgs"])]
    n = f"{m['id']}-{i}"; return f"../img/{n}{'b' if n in NOVAS else ''}.jpg"
def cards(m, itens):
    return '<div class="grid">' + "".join(f'<div class="card rv"><div class="foto" style="background-image:url({img(m,i)})"></div><div class="ct"><b>{e(n)}</b><span>{e(d)}</span></div></div>' for i, n, d in itens) + "</div>"

# ---------- heróis ----------
# As quatro aberturas começam com a fotografia a toda a largura (27/12); muda a forma como o texto assenta nela.
def _abre(m, classe, dentro, ctas):
    return f'''<div class="hero {classe}"><div class="mexe">{X.capa(m, img(m, m.get("foto_topo", 0)))}{dentro if classe in ("hf", "hb2") else ""}</div>{"" if classe in ("hf", "hb2") else dentro}</div>{X.destaque(m)}{X.ouvir(m)}'''.replace("@CTAS@", ctas)

def _texto(m, lead=""):
    return f'''<div class="k">{e(X.kicker(m))}</div><h1>{e(m["titulo"])}</h1><p{lead}>{e(m["sub"])}</p>{m.get("selos","")}<div class="ctas">@CTAS@</div>'''

LEAD = ' class="lead"'

def hero_full(m):  # fotografia a toda a altura, texto em baixo (escuro)
    return _abre(m, "hf", f'<div class="in">{_texto(m)}</div>', f'<a class="btn p" href="#{m["cta_id"]}">{e(m["cta"])} →</a><a class="btn o" style="color:#fff" href="#">Falar por WhatsApp</a>')
HF = ".hf .mexe{min-height:min(82vh,760px);min-height:min(82svh,760px);color:#fff;display:flex;flex-direction:column;justify-content:flex-end}.hf .mexe:after{content:'';position:absolute;inset:0;z-index:1;background:linear-gradient(180deg,rgba(0,0,0,.1),rgba(0,0,0,.45) 50%,rgba(0,0,0,.85))}.hf .in{padding:90px 20px 34px}.hf .k{color:#fff;opacity:.9}.hf h1{font-size:40px;margin:12px 0}.hf p{opacity:.92;font-size:17px;max-width:32ch}@media(min-width:760px){.hf h1{font-size:58px;max-width:16ch}.hf p{font-size:20px;max-width:44ch}.hf .in{padding-bottom:64px}}"

def hero_split(m):  # fotografia que se desfaz no fundo claro da página, texto por baixo
    return _abre(m, "hs", f'<div class="in">{_texto(m, LEAD)}</div>', f'<a class="btn p" href="#{m["cta_id"]}">{e(m["cta"])}</a><a class="btn o" style="color:var(--h)" href="#">WhatsApp</a>')
HS = ".hs .mexe{height:clamp(300px,50vh,560px);height:clamp(300px,50svh,560px)}.hs .mexe:after{content:'';position:absolute;inset:auto 0 0;height:45%;z-index:1;background:linear-gradient(180deg,transparent,var(--bg) 96%)}.hs .in{position:relative;z-index:2;padding:0 20px 8px;margin-top:-14px}.hs h1{font-size:40px;color:var(--h);margin:10px 0}.hs .ctas{grid-template-columns:1fr 1fr}@media(min-width:760px){.hs h1{font-size:56px}.hs .lead{font-size:19px}.hs .in{padding:0 max(20px,calc(50% - 500px)) 16px}}"

def hero_bloco(m):  # fotografia que entra num bloco da cor do cliente
    return _abre(m, "hb2", f'<div class="in">{_texto(m)}</div>', f'<a class="btn p" href="#{m["cta_id"]}">{e(m["cta"])} →</a>')
HB = ".hb2 .mexe{min-height:min(80vh,720px);min-height:min(80svh,720px);color:var(--bg);background:var(--h);display:flex;flex-direction:column;justify-content:flex-end}.hb2 .ft{bottom:34%}.hb2 .mexe:after{content:'';position:absolute;inset:0;z-index:1;background:linear-gradient(180deg,transparent 24%,var(--h) 58%)}.hb2 .in{padding:min(44vh,360px) 20px 34px;padding-top:min(40svh,340px)}.hb2 .k{color:var(--ae,var(--a))}.hb2 h1{font-size:38px;margin:12px 0}.hb2 p{opacity:.9;max-width:34ch}@media(min-width:760px){.hb2 h1{font-size:54px;max-width:18ch}.hb2 p{font-size:19px;max-width:46ch}.hb2 .ft{bottom:0}.hb2 .mexe:after{background:linear-gradient(90deg,var(--h) 34%,transparent 78%)}.hb2 .in{padding-top:120px;padding-bottom:72px}.hb2 .mexe{justify-content:center;min-height:560px}.hb2 .in>*{max-width:480px}}"

def hero_cartao(m):  # fotografia com cartão de informação por cima
    return _abre(m, "hc", f'<div class="hcc">{_texto(m, LEAD)}</div>', f'<a class="btn p" href="#{m["cta_id"]}">{e(m["cta"])} →</a><a class="btn o" style="color:var(--h)" href="#">Ligar ou WhatsApp</a>')
HC = ".hc .mexe{height:clamp(320px,54vh,600px);height:clamp(320px,54svh,600px)}.hcc{margin:-96px 14px 0;position:relative;z-index:2;background:var(--cb);border:1px solid var(--ln);border-radius:var(--r);padding:22px 18px;box-shadow:0 10px 30px rgba(0,0,0,.08)}.hcc h1{font-size:33px;color:var(--h);margin:10px 0}@media(min-width:760px){.hcc{width:560px;margin:-150px 0 0 max(20px,calc(50% - 500px));padding:32px}.hcc h1{font-size:44px}}"

# ---------- os 10 modelos ----------
MODELOS = []
def modelo(**k): MODELOS.append(k); return k

modelo(id="refugio", anima="aves", tipo="Alojamentos", modelo="Refúgio", nome="Casa da Azenha", local="Beira Interior", kicker="Turismo rural · Beira Interior",
  titulo="Pedra, silêncio e o rio ao fundo.", sub="Uma casa de campo para 6 pessoas, com lareira e jardim. Reserve diretamente connosco.",
  cta="Ver datas e reservar", cta_curto="Reservar", cta_id="reservar", hero=hero_full, hcss=HF,
  vars=dict(bg="#F6F2EA", tx="#23261F", h="#2C3A2E", sv="#65685B", a="#8C5A2B", a2="#8C5A2B", bt="#fff", cb="#fff", ln="#E4DCCD", hbg="rgba(246,242,234,.94)", hc="#2C3A2E",
    ft="Georgia,'Times New Roman',serif", fb="system-ui,-apple-system,'Segoe UI',Roboto,sans-serif", fm="400 21px Georgia,serif", fw="400", ls="0", r="14px", r2="10px", c1="#EAE3D6", c2="#F1EBDF"),
  menu=[("casa","A casa"),("reservar","Reservar"),("perto","Por perto")], t_contactos="Como chegar",
  info=[("pin","Aldeia da Azenha · 15 min da A23"),("tel","WhatsApp e telefone"),("rel","Check-in a partir das 16h")])
modelo(id="luminosa", anima="aves-claras", tipo="Alojamentos", modelo="Casa luminosa", nome="Casa Maré", local="Algarve", kicker="Alojamento local · a 5 min da praia",
  titulo="Luz, mar e tudo à mão.", sub="Dois apartamentos claros, com varanda, a cinco minutos a pé da praia.",
  cta="Reservar", cta_curto="Reservar", cta_id="reservar", hero=hero_split, hcss=HS,
  vars=dict(bg="#FFFFFF", tx="#1F2A33", h="#14365A", sv="#5E6B76", a="#BF5529", a2="#266D92", bt="#fff", cb="#F5F8FA", ln="#E3EAF0", hbg="rgba(255,255,255,.94)", hc="#14365A",
    ft="system-ui,-apple-system,'Segoe UI',Roboto,sans-serif", fb="system-ui,-apple-system,'Segoe UI',Roboto,sans-serif", fm="700 19px system-ui,sans-serif", fw="700", ls="-.02em", r="22px", r2="99px", c1="#E7F0F6", c2="#F3F8FB"),
  menu=[("casa","Apartamentos"),("reservar","Reservar"),("perto","Praias")], t_contactos="Estamos aqui",
  info=[("pin","Rua do Mar · 5 min a pé da praia"),("tel","WhatsApp · respondemos em português, inglês e francês"),("rel","Check-in autónomo a partir das 15h")])
modelo(id="balcao", tipo="Restauração", modelo="Balcão", nome="Padaria Forno Velho", local="Centro da vila", kicker="Padaria e pastelaria · desde 1986",
  titulo="Pão quente às 7h. Bolos o dia todo.", sub="Encomende bolos de aniversário e salgados para festas, e levante à hora marcada.",
  cta="Encomendar", cta_curto="Encomendar", cta_id="encomendar", hero=hero_bloco, hcss=HB,
  vars=dict(bg="#FFF9F0", tx="#2B211A", h="#5A2E1A", sv="#7A685A", a="#E8A33D", a2="#9A5315", bt="#2B211A", cb="#fff", ln="#F0E3CF", hbg="rgba(255,249,240,.95)", hc="#5A2E1A",
    ft="Georgia,serif", fb="system-ui,-apple-system,'Segoe UI',Roboto,sans-serif", fm="700 19px Georgia,serif", fw="700", ls="-.01em", r="16px", r2="12px", c1="#F6EAD6", c2="#FBF3E6"),
  menu=[("menu","Vitrine"),("encomendar","Encomendar"),("horario","Horário")], t_contactos="Venha ao balcão",
  info=[("pin","Rua Direita, 12 · centro da vila"),("rel","Todos os dias, 7h–19h30 · domingo até às 13h"),("tel","Encomendas por WhatsApp ou aqui no site")])
modelo(id="mesa", tipo="Restauração", modelo="Mesa", nome="Taberna da Ponte", local="Junto ao rio", kicker="Restaurante · cozinha da região",
  titulo="Cozinha de tacho, à beira do rio.", sub="Almoços e jantares, petiscos ao fim de semana. Reserve a sua mesa em 30 segundos.",
  cta="Reservar mesa", cta_curto="Reservar", cta_id="reservar", hero=hero_full, hcss=HF,
  vars=dict(bg="#151515", tx="#EDE6DA", h="#F3E9D8", sv="#A89F92", a="#C9A15A", a2="#C9A15A", bt="#151515", cb="#1E1E1E", ln="#2E2B27", hbg="rgba(21,21,21,.92)", hc="#F3E9D8",
    ft="Georgia,serif", fb="system-ui,-apple-system,'Segoe UI',Roboto,sans-serif", fm="400 21px Georgia,serif", fw="400", ls=".01em", r="6px", r2="4px", c1="#24221F", c2="#1B1A18"),
  menu=[("menu","Menu"),("reservar","Reservar"),("sala","A sala")], t_contactos="Onde estamos",
  info=[("pin","Largo da Ponte, 3 · estacionamento em frente"),("rel","Ter–dom 12h–15h e 19h–22h30 · fecha à segunda"),("tel","Reservas por telefone, WhatsApp ou aqui")])
modelo(id="loja", tipo="Comércio e serviços", modelo="Loja", nome="Loja Alecrim", local="Rua do comércio", kicker="Velas, sabonetes e cosmética natural",
  titulo="Feito à mão, com calma.", sub="Escolha online, levante na loja ou receba em casa. Embrulho para oferta incluído.",
  cta="Ver produtos", cta_curto="Produtos", cta_id="produtos", hero=hero_cartao, hcss=HC,
  vars=dict(bg="#F4F1EC", tx="#2A2A28", h="#3E4A3D", sv="#65675E", a="#3E4A3D", a2="#80643B", bt="#fff", cb="#fff", ln="#E3DED5", hbg="rgba(244,241,236,.94)", hc="#3E4A3D",
    ft="Georgia,serif", fb="system-ui,-apple-system,'Segoe UI',Roboto,sans-serif", fm="italic 400 21px Georgia,serif", fw="400", ls="0", r="4px", r2="4px", c1="#E9E4DA", c2="#F1EDE6"),
  menu=[("produtos","Produtos"),("oferta","Vales de oferta"),("loja","A loja")], t_contactos="Visite a loja",
  info=[("pin","Rua do Comércio, 41"),("rel","Seg–sáb 10h–19h"),("tel","Encomendas por WhatsApp · envio para todo o país")])
modelo(id="estudio", anima="petalas", tipo="Comércio e serviços", modelo="Estúdio", nome="Estúdio Lírio", local="Bairro novo", kicker="Unhas e estética",
  titulo="O seu momento, marcado em 1 minuto.", sub="Escolha o serviço, o dia e a hora. Recebe a confirmação por WhatsApp.",
  cta="Marcar agora", cta_curto="Marcar", cta_id="marcar", hero=hero_split, hcss=HS,
  vars=dict(bg="#FBF7F6", tx="#2E2427", h="#4A2B35", sv="#75636A", a="#A94D68", a2="#A94D68", bt="#fff", cb="#fff", ln="#EFE3E4", hbg="rgba(251,247,246,.94)", hc="#4A2B35",
    ft="Georgia,serif", fb="system-ui,-apple-system,'Segoe UI',Roboto,sans-serif", fm="400 21px Georgia,serif", fw="400", ls="0", r="20px", r2="99px", c1="#F4E9EA", c2="#FAF2F2"),
  menu=[("servicos","Serviços"),("marcar","Marcar"),("estudio","O estúdio")], t_contactos="Onde estamos",
  info=[("pin","Avenida Central, 88 · loja 3"),("rel","Ter–sáb 9h30–19h30"),("tel","Marcações online, WhatsApp ou telefone")])
modelo(id="obra", tipo="Empresas", modelo="Obra", nome="Construções Pedra Firme", local="Distrito de Leiria", kicker="Construção e remodelação · desde 2004",
  titulo="Obras bem feitas, no prazo combinado.", sub="Remodelações, muros, pavimentos e moradias. Peça o orçamento com fotografias da obra.",
  cta="Pedir orçamento", cta_curto="Orçamento", cta_id="orcamento", hero=hero_full, hcss=HF,
  vars=dict(bg="#F3F3F1", tx="#1E2124", h="#1E2B38", sv="#5F666C", a="#F2B705", a2="#806000", bt="#1E2124", cb="#fff", ln="#DEDFDC", hbg="rgba(243,243,241,.95)", hc="#1E2B38",
    ft="system-ui,-apple-system,'Segoe UI',Roboto,sans-serif", fb="system-ui,-apple-system,'Segoe UI',Roboto,sans-serif", fm="800 18px system-ui,sans-serif", fw="800", ls="-.02em", r="6px", r2="6px", c1="#E6E6E3", c2="#EEEEEB"),
  menu=[("servicos","Serviços"),("obras","Obras feitas"),("orcamento","Orçamento")], t_contactos="Fale connosco",
  info=[("pin","Sede em Leiria · trabalhamos em todo o distrito"),("doc","Alvará de construção n.º (a indicar)"),("tel","Telefone e WhatsApp · resposta em 24 h úteis")])
modelo(id="tecnico", foto_topo=3, tipo="Empresas", modelo="Serviço técnico", nome="Volt Assistência", local="Grande Lisboa", kicker="Eletricidade · avarias e instalações",
  titulo="Ficou sem luz? Resolvemos hoje.", sub="Eletricista certificado para casas, lojas e condomínios. Diga-nos o problema e a zona.",
  cta="Pedir assistência", cta_curto="Pedir", cta_id="pedido", hero=hero_bloco, hcss=HB,
  vars=dict(bg="#F5F7FA", tx="#17202B", h="#0F2742", sv="#5B6878", a="#2A66DD", a2="#2460D6", ae="#86ABF8", bt="#fff", cb="#fff", ln="#DFE5EE", hbg="rgba(245,247,250,.95)", hc="#0F2742",
    ft="system-ui,-apple-system,'Segoe UI',Roboto,sans-serif", fb="system-ui,-apple-system,'Segoe UI',Roboto,sans-serif", fm="800 18px system-ui,sans-serif", fw="800", ls="-.02em", r="14px", r2="10px", c1="#E6ECF4", c2="#EEF2F8"),
  menu=[("servicos","Serviços"),("como","Como funciona"),("zonas","Zonas")], t_contactos="Contactos",
  info=[("pin","Lisboa, Amadora, Oeiras, Sintra e Loures"),("rel","Dias úteis 8h–20h · urgências ao sábado"),("doc","Técnico certificado pela DGEG (n.º a indicar)")])
modelo(id="junta", anima="aves", etiqueta="Beira Alta", tipo="Instituições", modelo="Junta", nome="Junta de Freguesia de Vale do Freixo", local="Vale do Freixo", kicker="Junta de Freguesia",
  titulo="A junta, aberta a qualquer hora.", sub="Reporte uma ocorrência, peça um atestado ou marque atendimento sem sair de casa.",
  cta="Reportar ocorrência", cta_curto="Serviços", cta_id="servicos", hero=hero_cartao, hcss=HC,
  vars=dict(bg="#F4F6F4", tx="#1F2622", h="#1F4D3A", sv="#5D6A62", a="#1F4D3A", a2="#29724F", bt="#fff", cb="#fff", ln="#DCE3DE", hbg="rgba(244,246,244,.95)", hc="#1F4D3A",
    ft="system-ui,-apple-system,'Segoe UI',Roboto,sans-serif", fb="system-ui,-apple-system,'Segoe UI',Roboto,sans-serif", fm="700 17px system-ui,sans-serif", fw="700", ls="-.01em", r="12px", r2="10px", c1="#E4EAE6", c2="#EDF2EE"),
  menu=[("servicos","Serviços online"),("avisos","Avisos"),("executivo","Executivo")], t_contactos="Atendimento",
  info=[("pin","Largo da Junta, 1 · Vale do Freixo"),("rel","Seg–sex 9h–12h30 e 14h–17h30"),("tel","Telefone, email ou atendimento marcado")])
modelo(id="associacao", etiqueta="Desde 1952", tipo="Instituições", modelo="Associação", nome="Grupo Recreativo do Outeiro", local="Outeiro", kicker="Associação cultural e recreativa",
  titulo="Música, dança e convívio, para todas as idades.", sub="Aulas, ensaios e eventos abertos à comunidade. Inscreva-se online.",
  cta="Inscrever-me", cta_curto="Inscrever", cta_id="inscricao", hero=hero_full, hcss=HF,
  vars=dict(bg="#FAF7F2", tx="#24211D", h="#5B1F2E", sv="#73695F", a="#5B1F2E", a2="#8A5C1F", bt="#fff", cb="#fff", ln="#E8E0D4", hbg="rgba(250,247,242,.95)", hc="#5B1F2E",
    ft="Georgia,serif", fb="system-ui,-apple-system,'Segoe UI',Roboto,sans-serif", fm="700 19px Georgia,serif", fw="700", ls="0", r="14px", r2="10px", c1="#EFE7DB", c2="#F6F0E7"),
  menu=[("atividades","Atividades"),("agenda","Agenda"),("socios","Ser sócio")], t_contactos="A nossa sede",
  info=[("pin","Rua da Sociedade, 7 · Outeiro"),("rel","Secretaria: ter e qui 18h–20h"),("tel","Email e WhatsApp da direção")])

# ---------- corpos ----------
def corpo(m):
    i = m["id"]
    if i == "refugio":
        return f'''<section id="casa" class="rv"><div class="k">A casa</div><h2>Três quartos, uma lareira e o jardim.</h2>{cards(m,[(1,"Sala com vista","Janelas a toda a volta, lareira e mesa para 8."),(2,"Quartos","Dois de casal e um com camas separadas, todos com aquecimento.")])}</section>
<section id="reservar" class="rv" style="background:var(--c2)"><div class="k">Reservar</div><h2>Escolha as datas.</h2><div class="duo">{calendario(m["nome"])}{X.chega("Novo pedido de reserva", "Ana Martins · 3 noites", "2 adultos · sem comissões de plataformas", "a reserva")}</div></section>
<section id="perto" class="rv"><div class="k">Por perto</div><h2>Para fazer na zona.</h2><ul class="lista"><li><span><b>Praia fluvial</b><small>Águas calmas, sombra e merendas</small></span><span class="pr">8 min</span></li><li><span><b>Percurso dos moinhos</b><small>Trilho circular de 6 km</small></span><span class="pr">a pé</span></li><li><span><b>Mercado aos sábados</b><small>Queijo, mel e enchidos da região</small></span><span class="pr">15 min</span></li></ul>
<div class="foto" style="margin-top:16px;border-radius:var(--r);background-image:url({img(m,3)})"></div></section>'''
    if i == "luminosa":
        return f'''<section id="casa" class="rv"><div class="k">Apartamentos</div><h2>Escolha o seu.</h2>{cards(m,[(1,"T1 Varanda","2 pessoas · varanda com sol da manhã"),(2,"T2 Família","4 pessoas · berço e cadeira de bebé")])}
<div class="chips" style="margin-top:16px"><span>Wi-Fi rápido</span><span>Ar condicionado</span><span>Estacionamento</span><span>Check-in autónomo</span></div></section>
<section id="reservar" class="rv"><div class="k">Reservar</div><h2>Sem comissões, direto connosco.</h2><div class="duo">{calendario(m["nome"])}{X.chega("Novo pedido de reserva", "Ana Martins · 3 noites", "2 adultos · sem comissões de plataformas", "a reserva")}</div></section>
<section id="perto" class="rv" style="padding-top:0"><div class="foto" style="border-radius:var(--r);background-image:url({img(m,3)})"></div><p class="lead" style="margin-top:12px">Três praias a menos de 10 minutos. Pergunte-nos qual escolher em cada dia de vento.</p></section>'''
    if i == "balcao":
        return f'''<section id="menu" class="rv"><div class="k">Na vitrine hoje</div><h2>Do forno para o balcão.</h2>{cards(m,[(1,"Folhados e croissants","Saem do forno às 7h e às 11h.")])}
<ul class="lista" style="margin-top:8px"><li><span><b>Pão de mistura</b><small>Fermentação lenta, 800 g</small></span><span class="pr">2,20 €</span></li><li><span><b>Pastel de nata</b><small>Ainda morno de manhã</small></span><span class="pr">1,20 €</span></li><li><span><b>Bolo de aniversário</b><small>Por encomenda, 48 h antes</small></span><span class="pr">desde 18 €</span></li></ul><p class="nota" style="margin-top:8px">Preços ilustrativos, só para o modelo.</p></section>
<section id="encomendar" class="rv" style="background:var(--c2)"><div class="k">Encomendas</div><h2>Encomende e levante à hora certa.</h2><div class="duo"><div class="form"><div class="lbl">1 · O que quer</div><div class="chips"><span class="on">Bolo de aniversário</span><span>Salgados</span><span>Pão para festa</span></div><div class="lbl">2 · Quando levanta</div><div class="chips"><span>sex 9h</span><span class="on">sáb 11h</span><span class="x">sáb 16h</span><span>dom 10h</span></div><div class="campo">Nome e telemóvel</div><a class="btn p" href="#">Enviar encomenda</a><div class="nota">Confirmamos por WhatsApp. Pagamento ao levantar.</div></div>{X.chega("Nova encomenda", "Rita Costa · {0}", "Levanta {1} · telemóvel incluído", "a encomenda", ("Bolo de aniversário", "sáb 11h"))}</div></section>
<section id="horario" class="rv"><div class="k">O café</div><h2>Mesa ao canto, café a sair.</h2><div class="foto" style="border-radius:var(--r);background-image:url({img(m,3)})"></div></section>'''
    if i == "mesa":
        return f'''<section id="menu" class="rv"><div class="k">Menu</div><h2>Da época, feito no dia.</h2><ul class="lista"><li><span><b>Polvo à lagareiro</b><small>Batata a murro, azeite da casa</small></span><span class="pr">16 €</span></li><li><span><b>Cabrito no forno</b><small>Ao domingo, por encomenda</small></span><span class="pr">18 €</span></li><li><span><b>Petiscos para partilhar</b><small>Sexta e sábado à noite</small></span><span class="pr">desde 5 €</span></li><li><span><b>Arroz doce da avó</b><small>A sobremesa da casa</small></span><span class="pr">4 €</span></li></ul><p class="nota" style="margin-top:8px">Preços ilustrativos, só para o modelo.</p>
<div class="grid" style="grid-template-columns:1fr 1fr;margin-top:18px"><div class="foto rv" style="aspect-ratio:1;border-radius:var(--r);background-image:url({img(m,1)})"></div><div class="foto rv" style="aspect-ratio:1;border-radius:var(--r);background-image:url({img(m,2)})"></div></div></section>
<section id="reservar" class="rv" style="background:var(--c2)"><div class="k">Reservar</div><h2>A sua mesa, em 30 segundos.</h2><div class="duo"><div class="form"><div class="lbl">Dia</div><div class="chips"><span>hoje</span><span class="on">sexta</span><span>sábado</span><span>domingo</span></div><div class="lbl">Hora</div><div class="chips"><span class="x">20h00</span><span class="on">20h30</span><span>21h00</span><span>21h30</span></div><div class="lbl">Pessoas</div><div class="chips"><span>2</span><span class="on">4</span><span>6</span><span>8+</span></div><a class="btn p" href="#">Confirmar reserva</a><div class="nota">Recebe a confirmação por SMS ou WhatsApp. Grupos grandes: ligue-nos.</div></div>{X.chega("Nova reserva de mesa", "João Silva · {2} pessoas", "{0} · {1}", "a reserva", ("sexta", "20h30", "4"))}</div></section>
<section id="sala" class="rv"><div class="foto" style="border-radius:var(--r);background-image:url({img(m,3)})"></div><p class="lead" style="margin-top:12px">Sala para 40 e esplanada sobre o rio. Aceitamos almoços de grupo e aniversários.</p></section>'''
    if i == "loja":
        prods = [(1, "Vela de soja · alecrim", "14 €"), (2, "Arranjo com velas", "28 €"), (3, "Conjunto de velas", "16 €"), (0, "Difusor de ambiente", "22 €")]
        g = "".join(f'<div class="card rv"><div class="foto" style="aspect-ratio:1;background-image:url({img(m,k)})"></div><div class="ct" style="padding:10px 12px"><span style="color:var(--tx);font-size:14.5px">{e(n)}</span><b style="font:600 15px system-ui;margin-top:2px">{p}</b></div></div>' for k, n, p in prods)
        return f'''<section id="produtos" class="rv"><div class="k">Produtos</div><h2>Os preferidos desta semana.</h2><div class="grid g2" style="grid-template-columns:1fr 1fr;gap:10px">{g}</div><p class="nota" style="margin-top:10px">Preços ilustrativos, só para o modelo.</p>
<div class="duo" style="margin-top:22px"><div class="form" id="encomendar"><div class="lbl">Produto</div><div class="chips"><span class="on">Vela de soja</span><span>Arranjo com velas</span><span>Difusor de ambiente</span></div><div class="lbl">Entrega</div><div class="chips"><span class="on">Levantar na loja</span><span>Receber em casa</span></div><a class="btn p" href="#">Encomendar</a></div>{X.chega("Nova encomenda", "Marta Reis · {0}", "{1}", "a encomenda", ("Vela de soja", "Levantar na loja"))}</div></section>
<section id="oferta" class="rv" style="background:var(--h);color:var(--bg)"><div class="k" style="color:#E6D3B3">Vales de oferta</div><h2 style="color:#fff">Não sabe o que oferecer?</h2><p style="opacity:.85">Vales de 20, 30 ou 50 €, enviados por email ou impressos na loja.</p><div class="ctas"><a class="btn" style="background:#fff;color:var(--h)" href="#">Oferecer um vale</a></div></section>
<section id="loja" class="rv"><div class="k">A loja</div><h2>Tudo feito aqui, em pequenas quantidades.</h2><p class="lead">Velas de soja, sabonetes de azeite e óleos de massagem, com ingredientes de produtores portugueses.</p></section>'''
    if i == "estudio":
        return f'''<section id="servicos" class="rv"><div class="k">Serviços</div><h2>O que fazemos.</h2><ul class="lista"><li><span><b>Manicure com gel</b><small>60 min</small></span><span class="pr">25 €</span></li><li><span><b>Pedicure spa</b><small>50 min</small></span><span class="pr">28 €</span></li><li><span><b>Limpeza de pele</b><small>75 min</small></span><span class="pr">45 €</span></li><li><span><b>Massagem de relaxamento</b><small>50 min</small></span><span class="pr">40 €</span></li></ul><p class="nota" style="margin-top:8px">Preços ilustrativos, só para o modelo.</p></section>
<section id="marcar" class="rv" style="background:var(--c2)"><div class="k">Marcar</div><h2>Escolha o dia e a hora.</h2><div class="duo"><div class="form"><div class="lbl">Serviço</div><div class="chips"><span class="on">Manicure com gel</span><span>Pedicure spa</span><span>Limpeza de pele</span></div><div class="lbl">Dia</div><div class="chips"><span>terça</span><span class="on">quarta</span><span>quinta</span><span>sexta</span></div><div class="lbl">Hora</div><div class="chips"><span class="x">10h00</span><span>11h30</span><span class="on">14h30</span><span class="x">16h00</span><span>17h30</span></div><a class="btn p" href="#">Pedir marcação</a><div class="nota">Lembrete por WhatsApp na véspera.</div></div>{X.chega("Nova marcação", "Sofia Lopes · {0}", "{1} · {2}", "a marcação", ("Manicure com gel", "quarta", "14h30"))}</div></section>
<section id="estudio" class="rv"><div class="grid" style="grid-template-columns:1fr 1fr"><div class="foto" style="aspect-ratio:3/4;border-radius:var(--r);background-image:url({img(m,2)})"></div><div class="foto" style="aspect-ratio:3/4;border-radius:var(--r);background-image:url({img(m,3)})"></div></div><p class="lead" style="margin-top:12px">Um espaço calmo, com uma cliente de cada vez.</p></section>'''
    if i == "obra":
        g = "".join(f'<div class="card rv"><div class="foto" style="background-image:url({img(m,k)})"></div><div class="ct"><b>{e(n)}</b><span>{e(d)}</span></div></div>' for k, n, d in [(1, "Muro em pedra", "Marinha Grande · 3 semanas"), (2, "Pavimento exterior", "Leiria · 10 dias"), (3, "Escavação para moradia", "Batalha · 2 semanas")])
        return f'''<section id="servicos" class="rv"><div class="k">Serviços</div><h2>Da fundação ao acabamento.</h2><div class="chips"><span>Remodelações</span><span>Moradias</span><span>Muros e vedações</span><span>Pavimentos</span><span>Telhados</span><span>Isolamentos</span></div></section>
<section id="obras" class="rv" style="padding-top:0"><div class="k">Obras feitas</div><h2>Trabalhos recentes.</h2><div class="grid">{g}</div></section>
<section id="orcamento" class="rv" style="background:var(--h);color:#fff"><div class="k" style="color:var(--a)">Orçamento</div><h2 style="color:#fff">Conte-nos a obra.</h2><div class="duo"><div class="form" style="background:#fff;color:var(--tx)"><div class="lbl">Tipo de obra</div><div class="chips"><span class="on">Remodelação</span><span>Construção nova</span><span>Exterior</span></div><div class="campo alto">Descreva o trabalho e a localidade</div><div class="campo" data-foto>{ico("cam")} Juntar fotografias (até 6)</div><a class="btn p" href="#">Pedir orçamento</a><div class="nota">Respondemos em 24 h úteis. Visita sem compromisso.</div></div>{X.chega("Novo pedido de orçamento", "Pedro Alves · {0}", "Leiria · 2 fotografias juntas", "o pedido", ("Remodelação",))}</div></section>'''
    if i == "tecnico":
        return f'''<section id="servicos" class="rv"><div class="k">Serviços</div><h2>Do disjuntor ao quadro novo.</h2><div class="grid g2" style="grid-template-columns:1fr 1fr">{"".join(f'<div class="form" style="padding:14px;gap:6px">{ico(c)}<b style="font-size:15.5px">{t}</b><span class="nota">{d}</span></div>' for c,t,d in [("alerta","Avarias","Falhas de luz e disjuntores"),("doc","Certificação","Inspeções e certificados"),("ok","Instalações","Quadros, tomadas, iluminação"),("pessoas","Condomínios","Manutenção das partes comuns")])}</div></section>
<section id="como" class="rv" style="background:var(--c2)"><div class="k">Como funciona</div><h2>Três passos.</h2><ul class="lista"><li><span><b>1 · Diga-nos o problema</b><small>Com uma fotografia do quadro, se puder</small></span></li><li><span><b>2 · Recebe a hora da visita</b><small>No próprio dia, sempre que possível</small></span></li><li><span><b>3 · Orçamento antes de começar</b><small>Só avançamos com o seu acordo</small></span></li></ul>
<div class="duo"><div class="form" id="pedido" style="margin-top:18px"><div class="lbl">Pedir assistência</div><div class="chips"><span class="on">Avaria</span><span>Instalação</span><span>Certificado</span></div><div class="campo">Código postal</div><div class="campo" data-foto>{ico("cam")} Fotografia (opcional)</div><a class="btn p" href="#">Enviar pedido</a></div>{X.chega("Novo pedido", "Carla Dias · {0}", "Oeiras · com fotografia", "o pedido", ("Avaria",))}</div></section>
<section id="zonas" class="rv"><div class="k">Zonas</div><h2>Onde vamos.</h2><div class="chips"><span>Lisboa</span><span>Amadora</span><span>Oeiras</span><span>Sintra</span><span>Loures</span><span>Odivelas</span></div><div class="foto" style="margin-top:16px;border-radius:var(--r);background-image:url({img(m,2)})"></div></section>'''
    if i == "junta":
        sv = [("alerta", "Reportar ocorrência", "Buracos, iluminação, lixo"), ("doc", "Pedir atestado", "Residência e agregado"), ("cal", "Marcar atendimento", "Escolha dia e hora"), ("pessoas", "Inscrições", "Atividades e transportes")]
        return f'''<section id="servicos" class="rv"><div class="k">Serviços online</div><h2>O que precisa hoje?</h2><div class="grid g2" style="grid-template-columns:1fr 1fr">{"".join(f'<a class="form" href="#ocorrencia" style="padding:14px;gap:6px;text-decoration:none">{ico(c)}<b style="font-size:15.5px;color:var(--h)">{t}</b><span class="nota">{d}</span></a>' for c,t,d in sv)}</div></section>
<section id="ocorrencia" class="rv" style="background:var(--c2)"><div class="k">Reportar ocorrência</div><h2>Em 30 segundos.</h2><div class="duo"><div class="form"><div class="chips"><span class="on">Buraco na estrada</span><span>Iluminação</span><span>Lixo</span><span>Outro</span></div><div class="campo" data-loc>{ico("pin")} Usar a minha localização</div><div class="campo" data-foto>{ico("cam")} Juntar fotografia</div><a class="btn p" href="#">Enviar à junta</a><div class="nota">Recebe um número de pedido e avisamos quando estiver resolvido.</div></div>{X.chega("Pedido n.º 127", "{0}", "Com localização e fotografia · resposta registada", "o pedido à junta", ("Buraco na estrada",))}</div></section>
<section id="avisos" class="rv"><div class="k">Avisos</div><h2>Últimas notícias.</h2><ul class="lista"><li><span><b>Corte de água na Rua da Escola</b><small>Quinta-feira, das 9h às 13h</small></span></li><li><span><b>Feira mensal</b><small>Domingo no largo, a partir das 8h</small></span></li><li><span><b>Inscrições na ginástica sénior</b><small>Até ao fim do mês, na secretaria ou online</small></span></li></ul></section>
<section id="executivo" class="rv" style="padding-top:0"><div class="foto" style="border-radius:var(--r);background-image:url({img(m,1)})"></div><p class="lead" style="margin-top:12px">Executivo, assembleia de freguesia, atas e regulamentos, sempre à mão.</p></section>'''
    if i == "associacao":
        at = [(1, "Escola de música", "Guitarra, bateria e coro · seg e qua"), (2, "Rancho e danças", "Ensaios à sexta · a partir dos 6 anos")]
        return f'''<section id="atividades" class="rv"><div class="k">Atividades</div><h2>Para todas as idades.</h2>{cards(m,at)}</section>
<section id="agenda" class="rv" style="background:var(--c2)"><div class="k">Agenda</div><h2>Próximos eventos.</h2>{X.agenda([("Ensaio aberto à comunidade", "Salão da sede · entrada livre", 6, "21:00"), ("Baile da tarde", "Com música ao vivo", 7, "15:30")])}</section>
<section id="inscricao" class="rv"><div class="k">Inscrições</div><h2>Inscreva-se online.</h2><div class="duo"><div class="form"><div class="lbl">Atividade</div><div class="chips"><span class="on">Escola de música</span><span>Rancho</span><span>Teatro</span></div><div class="campo">Nome e idade</div><div class="campo">Telemóvel ou email</div><a class="btn p" href="#">Enviar inscrição</a><div class="nota">A direção confirma por email. A lista exporta-se para Excel.</div></div>{X.chega("Nova inscrição", "Marta Reis · {0}", "Contacto por telemóvel", "a inscrição", ("Escola de música",))}</div></section>
<section id="socios" class="rv" style="background:var(--h);color:#fff"><div class="k" style="color:#E7C690">Ser sócio</div><h2 style="color:#fff">Ajude a manter a sede viva.</h2><p style="opacity:.85">Quota anual paga por transferência ou MB Way. Recebe o cartão de sócio por email.</p></section>'''

def gerar_demos():
    # ---------- gerar ----------
    os.makedirs(RAIZ, exist_ok=True)
    for m in MODELOS:
        d = os.path.join(RAIZ, m["id"]); os.makedirs(d, exist_ok=True)
        open(os.path.join(d, "index.html"), "w", encoding="utf-8").write(pagina(m, m["hero"](m) + corpo(m), m["hcss"])); X.ficheiros(m, d)

    ATUAL = {"Alojamentos": ("casa-estalagem-25", "gerar.py"), "Restauração": ("o-pikas", "gerar_local.py"), "Comércio e serviços": ("selma-cosmeticos", "gerar_local.py"),
             "Empresas": ("horebe-servicos", "gerar_local.py"), "Instituições": ("exemplo-junta", "—")}
    linhas = ""
    for t in ["Alojamentos", "Restauração", "Comércio e serviços", "Empresas", "Instituições"]:
        ms = [m for m in MODELOS if m["tipo"] == t]; a, g = ATUAL[t]
        cel = "".join(f'<a class="m" href="{m["id"]}/"><div class="th" style="background-image:url(img/{m["id"]}-0.jpg)"></div><b>{e(m["modelo"])}</b><span>{e(m["nome"])}</span></a>' for m in ms)
        linhas += f'<h2>{e(t)}</h2><div class="row"><a class="m atual" href="../{a}/"><div class="th at">Atual</div><b>Modelo atual</b><span>{e(a)}</span></a>{cel}</div>'
    idx = f'''<!DOCTYPE html><html lang="pt"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><meta name="robots" content="noindex,nofollow"><title>10 modelos de esboço · Postigo Digital</title><style>
    body{{font:16px/1.5 system-ui,sans-serif;background:#F3EEE3;color:#1E3227;margin:0;padding:24px 16px 60px}}main{{max-width:980px;margin:0 auto}}h1{{font:600 28px Georgia,serif;margin:0 0 6px}}p{{margin:0 0 18px;color:#4E5D53}}
    h2{{font:600 19px Georgia,serif;margin:26px 0 10px}}.row{{display:grid;grid-template-columns:repeat(3,1fr);gap:12px}}.m{{display:block;background:#fff;border-radius:14px;overflow:hidden;text-decoration:none;color:#1E3227;border:1px solid #e2d9c6}}
    .th{{aspect-ratio:4/3;background:#ccc center/cover}}.th.at{{display:grid;place-items:center;background:#1E3227;color:#E9B25A;font:600 15px system-ui}}.m b{{display:block;padding:10px 12px 0}}.m span{{display:block;padding:0 12px 12px;font-size:13.5px;color:#6b7a70}}
    @media(max-width:600px){{.row{{grid-template-columns:1fr 1fr}}.m.atual{{grid-column:1/-1}}.m.atual .th{{aspect-ratio:6/1}}}}</style></head><body><main>
    <h1>10 modelos de esboço</h1><p>Dois modelos por tipo, ao lado do modelo atual. Negócios fictícios e fotografias livres. Escolhe quais ficam; só depois passam para os geradores. Todos têm o menu ☰ no cabeçalho.</p>{linhas}</main></body></html>'''
    open(os.path.join(RAIZ, "index.html"), "w", encoding="utf-8").write(idx)
    print("ok", len(MODELOS), "modelos")


if __name__ == "__main__":
    gerar_demos()
