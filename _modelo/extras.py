# Peças comuns aos 10 modelos (27/12), trazidas do modelo "freguesia": abertura com movimento, etiqueta por baixo do nome,
# contactos num só botão, aviso em destaque que se muda pelo telemóvel, ouvir a página, juntar ao calendário,
# acompanhar o pedido e instalar no telemóvel. Quem usa o quê está em USA; a razão de cada escolha está no DESIGN.md §8.
# Nada é enviado nem guardado: tudo se passa na página de quem está a ver o esboço, e a página diz isso.
import html, json, os
e = html.escape

USA = {  # peças que só fazem sentido em alguns setores (abertura, etiqueta e contactos são de todos)
    "destaque": {"balcao", "mesa", "loja", "estudio", "junta", "associacao"},
    "instalar": {"balcao", "loja", "estudio", "junta", "associacao"},
    "ouvir": {"junta", "associacao"},
}
DESTAQUE = {  # exemplos, sempre com a etiqueta "Exemplo de aviso"; "destaque": [título, texto] no JSON troca, false retira
    "balcao": ("Encomendas para domingo até sexta ao meio-dia", "Assim conseguimos ter tudo pronto a horas."),
    "mesa": ("Este domingo há prato especial ao almoço", "Reserve até sábado à noite."),
    "loja": ("Chegaram novidades esta semana", "Passe pela loja ou escreva-nos."),
    "estudio": ("Vaga livre amanhã às 10h00", "Fica para quem marcar primeiro."),
    "junta": ("Corte de água amanhã, das 9h00 às 13h00", "Reparação na rede. O abastecimento volta durante a tarde."),
    "associacao": ("O ensaio de sexta passa para as 21h30", "Só esta semana. Na próxima volta à hora habitual."),
}
# O que acontece depois de carregar no botão do formulário. fases = acompanhar o pedido; cal = [grupo do dia, grupo da hora, título]
FORM = {
    "refugio": {"ok": "Pedido de reserva recebido. Confirmamos por email ou WhatsApp.", "cal": ["estadia", None, "Estadia"], "sim": "Reserva confirmada."},
    "balcao": {"ok": "Encomenda n.º 127 recebida.", "fases": ["Recebida", "A preparar", "Pronta"], "cal": [1, 1, "Levantar encomenda"]},
    "mesa": {"ok": "Pedido de mesa recebido.", "cal": [0, 1, "Mesa reservada"], "sim": "Mesa confirmada."},
    "loja": {"ok": "Encomenda n.º 127 recebida.", "fases": ["Recebida", "A preparar", "Pronta"]},
    "estudio": {"ok": "Pedido de marcação recebido.", "cal": [1, 2, "Marcação"], "sim": "Marcação confirmada."},
    "obra": {"ok": "Pedido n.º 127 recebido.", "fases": ["Recebido", "Em análise", "Orçamento enviado"]},
    "tecnico": {"ok": "Pedido n.º 127 recebido.", "fases": ["Recebido", "Dia marcado", "Concluído"]},
    "junta": {"ok": "Pedido n.º 127 recebido.", "fases": ["Recebido", "Em análise", "Resolvido"]},
    "associacao": {"ok": "Inscrição recebida.", "sim": "Inscrição confirmada."},
}
FORM["luminosa"] = FORM["refugio"]

ICO = {
    "som": '<path d="M4 9.500v5h3.500L12 18.500v-13L7.500 9.500z"/><path d="M15.500 9a4.200 4.200 0 0 1 0 6M18 6.500a7.800 7.800 0 0 1 0 11"/>',
    "tlm": '<rect x="7" y="3" width="10" height="18" rx="2.500"/><path d="M11 18h2"/>',
}

CSS = """
.marca{display:flex;flex-direction:column;justify-content:center;min-height:44px}.nm{display:block;overflow:hidden;text-overflow:ellipsis}.marca.cp .nm{white-space:normal;display:-webkit-box;-webkit-box-orient:vertical;-webkit-line-clamp:2}
.sb{display:block;font:500 12.5px/1.3 system-ui,sans-serif;letter-spacing:0;color:var(--sv);white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.mexe{position:relative;overflow:hidden;isolation:isolate}.ft{position:absolute;inset:0;background:#8a8a84 center/cover;animation:zoom 22s ease-in-out infinite alternate}@keyframes zoom{to{transform:scale(1.09)}}
.mexe .in{position:relative;z-index:2}.mov{position:absolute;inset:0;z-index:1;pointer-events:none}
.voo{position:absolute;left:0;animation:voa var(--t) linear var(--a0) infinite}.voo svg{display:block;width:calc(34px*var(--k));fill:#1C2A33;opacity:.8;animation:asa var(--b) ease-in-out infinite alternate}.aves-claras svg{fill:#fff;opacity:.95}
@keyframes voa{0%{transform:translate(-50px,30px)}30%{transform:translate(30vw,-6px)}60%{transform:translate(62vw,14px)}100%{transform:translate(104vw,-34px)}}@keyframes asa{from{transform:scaleY(1.15)}to{transform:scaleY(.3)}}
.mov i{position:absolute;top:-16px;width:calc(13px*var(--k));height:calc(11px*var(--k));border-radius:80% 0 80% 20%;background:#FBE3E8;animation:cai var(--t) linear var(--a0) infinite}.folhas i{background:#A9B65A;width:calc(14px*var(--k));height:calc(8px*var(--k))}
@keyframes cai{0%{transform:translate(0,0) rotate(0);opacity:0}8%{opacity:.95}50%{transform:translate(var(--x),38vh) rotate(170deg) rotateX(50deg)}90%{opacity:.9}100%{transform:translate(calc(var(--x)*.4),78vh) rotate(380deg);opacity:0}}
.par{position:absolute;right:8px;top:8px;z-index:3;width:44px;height:44px;border:0;background:none;padding:8px;cursor:pointer}.par svg{display:block;width:28px;height:28px;border-radius:50%;background:rgba(10,16,22,.55);fill:none;stroke:#fff;stroke-width:2;padding:5px}.par .p2,.parado .p1{display:none}.parado .p2{display:block;fill:#fff}.parado .ft,.parado .mov *{animation-play-state:paused}
.dst{padding:20px 20px 0}.dst>div{display:flex;gap:12px;padding:14px 16px;border-radius:var(--r);background:var(--cb);border:1.5px solid var(--a2)}.dst small{display:block;font:600 12.5px system-ui,sans-serif;color:var(--a2)}.dst b{display:block;line-height:1.3;margin:2px 0;color:var(--tx)}.dst p{font-size:15px;color:var(--sv)}.dst.novo>div{animation:novo 1.6s ease-out}@keyframes novo{from{box-shadow:0 0 0 7px var(--a2)}to{box-shadow:0 0 0 0 transparent}}
.bt2{display:inline-flex;align-items:center;justify-content:center;gap:8px;min-height:46px;padding:10px 16px;border:1.5px solid var(--a2);border-radius:var(--r2);background:transparent;color:var(--a2);font:600 15px system-ui,sans-serif;text-decoration:none;cursor:pointer}.bt2 .ico{margin:0}.ouve{padding:14px 20px 0}
.form .chips span,.form .chips button{display:inline-flex;align-items:center;min-height:44px}.chips button{border:1px solid var(--ln);border-radius:99px;padding:8px 13px;font:500 14px system-ui,sans-serif;background:var(--cb);color:var(--tx);cursor:pointer}.chips button.on{background:var(--a);color:var(--bt);border-color:var(--a)}.chips button:disabled{opacity:.45;text-decoration:line-through;cursor:default}
input.campo,textarea.campo{width:100%;min-height:48px;color:var(--tx);resize:vertical}.campo::placeholder{color:var(--sv);opacity:1}input.campo:focus-visible,textarea.campo:focus-visible,label.campo:focus-within{outline:3px solid var(--a2);outline-offset:1px}
label.campo,button.campo{position:relative;display:block;width:100%;min-height:48px;text-align:left;cursor:pointer}label.campo input{position:absolute;inset:0;width:100%;height:100%;opacity:0;font-size:0;cursor:pointer}
button.btn{border:0;width:100%;cursor:pointer}.chega button.btn{width:auto}.chega button.btn.o{border:1.5px solid currentColor;background:none}
.feito{display:grid;gap:12px;padding:14px;border-radius:calc(var(--r) - 2px);background:var(--c2);font-size:15px;color:var(--tx)}.feito[hidden]{display:none}.feito .bt2{justify-self:start}
.fases{list-style:none;display:grid;grid-auto-flow:column;grid-auto-columns:1fr;gap:4px;font:13px/1.3 system-ui,sans-serif;color:var(--sv)}.fases li{border-top:4px solid var(--ln);padding-top:7px}.fases li.on{border-color:var(--a2);color:var(--tx);font-weight:600}
.ev{display:grid;gap:8px;justify-items:end;flex:none}
.duo{display:grid;gap:16px}.duo>*{margin-top:0!important}
.barra .w{background:none;cursor:pointer}.barra .w .ico{stroke:currentColor;margin:0}.fala{position:absolute;left:16px;right:16px;bottom:calc(100% + 10px);display:none;padding:8px;border-radius:18px;background:var(--cb);color:var(--tx);border:1px solid var(--ln);box-shadow:0 12px 36px rgba(0,0,0,.24)}.barra.ab,.barra.on{transform:none}.barra:not(.on):not(.ab){visibility:hidden}.barra{transition:transform .25s,visibility .25s}.barra.ab .fala{display:block}
.fala p{padding:8px 12px 6px;font:600 16px system-ui,sans-serif}.fala a,.fala button{display:flex;gap:12px;align-items:center;width:100%;min-height:52px;padding:8px 12px;border:0;border-radius:12px;background:none;color:inherit;font:15px system-ui,sans-serif;text-align:left;text-decoration:none;cursor:pointer}.fala a:hover,.fala button:hover{background:var(--c2)}.fala b{display:block;font-size:16px;line-height:1.25}.fala small{display:block;font-size:13px;color:var(--sv);overflow-wrap:anywhere}
.inst{display:grid;grid-template-columns:auto 1fr;gap:16px;align-items:start}.inst img{width:72px;height:72px;border-radius:18px;border:1px solid var(--ln)}.inst h2{margin-top:0;font-size:25px}.inst .bt2{margin:14px 0 8px}
@media(min-width:760px){body{max-width:none;padding-bottom:0;box-shadow:none}section,.dst,.ouve,.mexe .in{padding-left:max(20px,calc(50% - 500px));padding-right:max(20px,calc(50% - 500px))}header{max-width:none;padding-left:max(16px,calc(50% - 500px));padding-right:max(16px,calc(50% - 500px))}section{padding-top:64px;padding-bottom:64px}
h2{font-size:36px}.lead{max-width:56ch}.ctas{grid-template-columns:repeat(2,max-content)!important}.ctas .btn{padding-left:26px;padding-right:26px}section>.grid:not([style]){grid-template-columns:repeat(auto-fit,minmax(280px,1fr))}.card{max-width:480px}.g2{grid-template-columns:repeat(4,1fr)!important}.g2:has(>:nth-child(3):last-child){grid-template-columns:repeat(3,1fr)!important}.g2:has(>:nth-child(2):last-child){grid-template-columns:repeat(2,1fr)!important}section>.foto{aspect-ratio:auto!important;height:400px}section>.lista,.dst>div{max-width:680px}.mapa{height:240px}
.duo{grid-template-columns:minmax(0,560px) minmax(0,1fr);gap:24px;align-items:start}
.barra{left:auto;right:24px;bottom:24px;width:auto;max-width:none;margin:0;padding:0;display:block;background:none;border:0;backdrop-filter:none;transform:translateY(120px)}.barra>.p{display:none}.barra .w{width:auto;background:var(--h);color:var(--bg);border:2px solid var(--bg);border-radius:99px;padding:12px 22px;box-shadow:0 6px 20px rgba(0,0,0,.25)}.fala{left:auto;right:0;width:300px}}
@media(prefers-reduced-motion:reduce){.ft,.mov *,.dst>div{animation:none!important}.par,.mov{display:none}.barra{transition:none}}
@media print{.barra,.par,.mov{display:none}}
"""

def ico(n, extra=None):
    import gerar_modelos as G
    return f'<svg class="ico" viewBox="0 0 24 24" aria-hidden="true">{ICO.get(n) or G.ICO[n]}</svg>'

# ---------- abertura ----------
def capa(m, url):
    """Fotografia em movimento lento e, com "anima", aves, aves-claras, petalas ou folhas; sempre com botão para parar (WCAG 2.2.2)."""
    tipo, h = m.get("anima"), ""
    if tipo in ("aves", "aves-claras"):
        h = "".join(f'<span class="voo" style="top:{y}%;--t:{t}s;--a0:-{a}s;--k:{k}"><svg viewBox="0 0 32 14" style="--b:{b}s"><path d="M0 7Q8-2 16 7Q24-2 32 7Q24 3 16 11Q8 3 0 7z"/></svg></span>'
                    for y, t, a, k, b in ((15, 34, 10, 1, .9), (20, 34, 8.6, .72, .75), (11, 34, 7.7, .6, .82), (28, 46, 30, .5, .7)))
    elif tipo in ("petalas", "folhas"):
        h = "".join(f'<i style="left:{x}%;--t:{t}s;--a0:-{a}s;--k:{k};--x:{dx}px"></i>' for x, t, a, k, dx in
                    ((6, 13, 2, 1, 70), (17, 16, 9, .7, 40), (29, 12, 5, .85, 90), (41, 17, 13, 1.1, 50), (53, 14, 7, .65, 80), (64, 15, 1, .9, 30), (75, 13, 10, .75, 60), (86, 18, 4, 1.05, -40), (94, 14, 12, .8, -70)))
    mov = f'<div class="mov {tipo}" aria-hidden="true">{h}</div>' if h else ""
    pos = f';background-position:{e(m["hero_pos"])}' if m.get("hero_pos") else ""
    return (f'<div class="ft" style="background-image:url({url}){pos}"></div>{mov}<button class="par" type="button" aria-label="Parar a animação">'
            '<svg viewBox="0 0 24 24" aria-hidden="true"><path class="p1" d="M9 6v12M15 6v12"/><path class="p2" d="M9 6l9 6-9 6z"/></svg></button>')

def _pal(t): return {x for x in t.lower().replace(",", " ").replace("·", " ").replace("-", " ").split() if x not in ("de", "da", "do", "das", "dos", "e", "a", "o")}

def etiqueta(m):
    """Linha por baixo do nome: "etiqueta" no JSON ou o local. Não aparece se repetir o que o nome já diz."""
    t = m.get("etiqueta") or m.get("local") or ""
    return t if t and (m.get("etiqueta") or not _pal(t) <= _pal(m["nome"])) else ""

def kicker(m):
    """Tira do topo da fotografia o lugar que já está na etiqueta."""
    p = m["kicker"].split(" · "); f = [x for x in p if not _pal(x) <= _pal(etiqueta(m))]
    return " · ".join(f or p[:1])

# ---------- blocos ----------
def destaque(m):
    i = m["id"]; d = m.get("destaque")
    if d is False or not (d or i in USA["destaque"]): return ""
    t, x = d or DESTAQUE[i]
    return f'<div class="dst" id="destaque"><div>{ico("alerta" if i == "junta" else "msg")}<div><small>Exemplo de aviso</small><b>{e(t)}</b><p>{e(x)}</p></div></div></div>'

def ouvir(m):
    return f'<div class="ouve" hidden><button class="bt2" type="button">{ico("som")}<span>Ouvir a página</span></button></div>' if m["id"] in USA["ouvir"] else ""

def publicar(m):
    """Do lado do dono: muda o aviso em destaque. Só muda na página aberta."""
    if not destaque(m): return ""
    return f'''<section id="publicar" class="rv" style="background:var(--c2)"><div class="k">Do vosso lado</div><h2>Mude o aviso pelo telemóvel.</h2><div class="form" style="max-width:560px"><label class="lbl" for="pub">O que quer avisar</label><input class="campo" id="pub" maxlength="70" autocomplete="off" placeholder="Por exemplo: hoje fechamos às 17h00"><button class="btn p" type="button">Publicar</button><div class="feito" role="status" hidden></div><div class="nota">Experimente: o aviso aparece no topo deste esboço, só neste aparelho. Nada fica guardado.</div></div></section>'''

def instalar(m):
    if m["id"] not in USA["instalar"]: return ""
    return f'''<section id="instalar" class="rv"><div class="inst"><img src="img/app-192.png" width="72" height="72" alt="" loading="lazy"><div><h2>Sempre à mão, no ecrã do telemóvel.</h2><p class="lead">Este site instala-se e abre como uma app, sem passar por uma loja de aplicações.</p><button class="bt2" type="button">{ico("tlm")}<span>Instalar no telemóvel</span></button><p class="nota" role="status"></p></div></div></section>'''

def agenda(evs, nota="Eventos de exemplo."):
    """evs: [(nome, desc, dia da semana 1-7, "21:00")]. A data é sempre a próxima desse dia."""
    D = ["segunda", "terça", "quarta", "quinta", "sexta", "sábado", "domingo"]
    li = "".join(f'<li><span><b>{e(n)}</b><small>{e(x)}</small></span><span class="ev"><span class="pr">{D[int(dia) - 1]}, {h.lstrip("0").replace(":", "h")}</span><button class="bt2" type="button" data-ev="{dia} {h}" data-nome="{e(n)}" aria-label="Juntar ao calendário: {e(n)}">{ico("cal")}Juntar</button></span></li>' for n, x, dia, h in evs)
    return f'<ul class="lista">{li}</ul><p class="nota" style="margin-top:10px">{e(nota)} O botão junta a data ao calendário do telemóvel.</p>'

def chega(titulo, linha1, linha2, dono="o pedido", grupos=()):
    """Teste 19/12: mostra como chega ao dono o pedido feito no formulário. {0}, {1}… são as escolhas do formulário, por ordem, e acompanham o que se escolhe."""
    def p(t):
        r = t
        for k, g in enumerate(grupos): r = r.replace("{%d}" % k, g)
        return e(r)
    return (f'<div class="form chega" style="margin-top:16px;--tx:#23261F;--h:#23261F;--sv:#5F5F58;--a2:var(--a);background:#fff;color:var(--tx);border-left:4px solid var(--a);gap:6px">'
            f'<div class="lbl">Assim chega {e(dono)}</div>'
            f'<small class="nota">{e(titulo)} · agora</small><b style="font-size:15.5px" data-m="{e(linha1)}">{p(linha1)}</b><span style="font-size:14.5px" data-m="{e(linha2)}">{p(linha2)}</span>'
            f'<div style="display:flex;flex-wrap:wrap;gap:8px;margin-top:4px"><button type="button" class="btn p" data-aceita style="padding:8px 14px;font-size:14px;min-height:44px">Aceitar</button><button type="button" class="btn o" data-responde style="padding:8px 14px;font-size:14px;min-height:44px;color:var(--h)">Responder</button></div>'
            f'<div class="nota" role="status">Chega por email e WhatsApp, com tudo para responder. Nomes e dados ilustrativos.</div></div>')

def contactos(m):
    """Barra de baixo no telemóvel, botão redondo no computador. Só ligam a sério os contactos verdadeiros do cliente (telefone e morada no JSON)."""
    from urllib.parse import quote
    c = m.get("contacto") or {}
    l = [f'<a href="#{m["cta_id"]}">{ico("ok")}<span><b>{e(m["cta"])}</b><small>Aqui no site, a qualquer hora</small></span></a>',
         f'<button type="button" data-ilu>{ico("msg")}<span><b>WhatsApp</b><small>Abre a conversa</small></span></button>']
    if c.get("tel"): l.append(f'<a href="tel:+351{"".join(x for x in c["tel"] if x.isdigit())}">{ico("tel")}<span><b>Ligar</b><small>{e(c["tel"])}</small></span></a>')
    elif not c: l.append(f'<button type="button" data-ilu>{ico("tel")}<span><b>Ligar</b><small>Telefone do negócio</small></span></button>')
    if c.get("morada"): l.append(f'<a href="https://www.google.com/maps/search/?api=1&amp;query={quote(c["morada"])}" target="_blank" rel="noopener">{ico("pin")}<span><b>Como chegar</b><small>{e(c["morada"])}</small></span></a>')
    elif not c: l.append(f'<button type="button" data-ilu>{ico("pin")}<span><b>Como chegar</b><small>Abre o mapa</small></span></button>')
    return (f'<div class="barra"><a class="btn p" href="#{m["cta_id"]}">{e(m["cta_curto"])}</a><button class="btn w" type="button" aria-expanded="false" aria-controls="fala">{ico("msg")}Contactar</button>'
            f'<div class="fala" id="fala"><p>Como prefere falar?</p>{"".join(l)}<small role="status" style="padding:0 12px"></small></div></div>')

def cabeca(m):
    if m["id"] not in USA["instalar"]: return ""
    return '<link rel="manifest" href="app.webmanifest"><link rel="apple-touch-icon" href="img/app-180.png">'

def iniciais(nome):
    p = [x[0] for x in nome.replace("-", " ").split() if x[0].isupper() or x[0].isdigit()]
    return "".join(p[:2]).upper() or nome[:1].upper()

def ficheiros(m, saida):
    """Manifesto e ícone (iniciais na cor do cliente) para instalar no telemóvel. O ícone só se desenha se faltar: para o refazer, apagar img/app-*.png."""
    if m["id"] not in USA["instalar"]: return
    os.makedirs(os.path.join(saida, "img"), exist_ok=True); cor = m["vars"]["h"]; tam = (180, 192, 512)
    json.dump({"id": f"/{os.path.basename(os.path.normpath(saida))}/", "name": f'{m["nome"]} (esboço)', "short_name": m["nome"], "lang": "pt-PT", "start_url": "./", "scope": "./", "display": "standalone",
               "background_color": m["vars"]["bg"], "theme_color": m["vars"]["bg"],
               "icons": [{"src": f"img/app-{n}.png", "sizes": f"{n}x{n}", "type": "image/png", "purpose": p} for n in tam[1:] for p in ("any", "maskable")]},
              open(os.path.join(saida, "app.webmanifest"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    if all(os.path.exists(os.path.join(saida, f"img/app-{n}.png")) for n in tam): return
    from PIL import Image, ImageDraw, ImageFont
    im = Image.new("RGB", (1024, 1024), cor); t = iniciais(m["nome"]); px = 480 if len(t) == 1 else 400
    try: f = ImageFont.truetype("/usr/share/fonts/opentype/inter/Inter-Bold.otf", px)
    except OSError: f = ImageFont.load_default(px)
    ImageDraw.Draw(im).text((512, 500), t, font=f, fill="#FFFFFF", anchor="mm")
    for n in tam: im.resize((n, n), Image.LANCZOS).save(os.path.join(saida, f"img/app-{n}.png"))

JS = r"""(function(){var d=document,F=__F__,q=function(s,x){return (x||d).querySelector(s)},qa=function(s,x){return [].slice.call((x||d).querySelectorAll(s))};
function el(t,c,h){var x=d.createElement(t);if(c)x.className=c;if(h!=null)x.textContent=h;return x}
var pa=q('.par');if(pa)pa.onclick=function(){var z=pa.parentNode.classList.toggle('parado');pa.setAttribute('aria-label',z?'Retomar a animação':'Parar a animação')};
// contactos
var br=q('.barra'),bw=q('.w',br),bs=q('.fala>small',br);function fala(v){br.classList.toggle('ab',v);bw.setAttribute('aria-expanded',String(v));bs.textContent=''}
bw.onclick=function(){fala(!br.classList.contains('ab'))};
d.addEventListener('keydown',function(x){if(x.key==='Escape'&&br.classList.contains('ab')){fala(false);bw.focus()}});
d.addEventListener('click',function(x){var a=x.target.closest('a');if(x.target.closest('[data-ilu]')){bs.textContent='Neste esboço ainda não está ligado. No site abre logo.';return}
if(a&&a.getAttribute('href')==='#'&&!a.classList.contains('marca')){x.preventDefault();fala(true);q('.fala a',br).focus({preventScroll:true});return}
if(br.classList.contains('ab')&&(!br.contains(x.target)||(a&&a.closest('.fala'))))fala(false)});
// datas
var W=['dom','seg','ter','qua','qui','sex','sáb'],M=['jan','fev','mar','abr','mai','jun','jul','ago','set','out','nov','dez'];
function mais(n){var h=new Date();return new Date(h.getFullYear(),h.getMonth(),h.getDate()+n)}
function prox(w){for(var n=1;n<8;n++)if(mais(n).getDay()===w)return mais(n)}
function doTexto(t){if(/^hoje/.test(t))return mais(0);var i=W.indexOf(t.slice(0,3).toLowerCase());return i<0?null:prox(i)}
function f2(n){return (n<10?'0':'')+n}function dt(x){return ''+x.getFullYear()+f2(x.getMonth()+1)+f2(x.getDate())}
function noCal(b,nome,a,z,dia){var i=dia?dt(a):dt(a)+'T'+f2(a.getHours())+f2(a.getMinutes())+'00',f=dia?dt(z):dt(z)+'T'+f2(z.getHours())+f2(z.getMinutes())+'00',s='Exemplo: '+nome;
if(/Android/.test(navigator.userAgent)){b.href='https://calendar.google.com/calendar/render?action=TEMPLATE&text='+encodeURIComponent(s)+'&dates='+i+'/'+f+(dia?'':'&ctz=Europe/Lisbon');b.target='_blank';b.rel='noopener noreferrer';return}
var v=dia?';VALUE=DATE:':':',t=['BEGIN:VCALENDAR','VERSION:2.0','PRODID:-//Postigo Digital//Esboco//PT','BEGIN:VEVENT','UID:'+i+'-esboco@postigodigital.pt','DTSTAMP:'+new Date().toISOString().replace(/[-:]|\.\d+/g,''),'DTSTART'+v+i,'DTEND'+v+f,'SUMMARY:'+s.replace(/([,;\\])/g,'\\$1'),'END:VEVENT','END:VCALENDAR',''].join('\r\n');
b.href=URL.createObjectURL(new Blob([t],{type:'text/calendar'}));b.download='esboco.ics'}
qa('[data-ev]').forEach(function(b){var p=b.dataset.ev.split(' '),h=p[1].split(':'),a=prox(+p[0]%7);a.setHours(+h[0],+h[1]);b.previousElementSibling.textContent=W[a.getDay()]+' '+a.getDate()+' '+M[a.getMonth()]+', '+p[1].replace(/^0/,'').replace(':','h');
b.onclick=function(){var l=el('a');noCal(l,b.dataset.nome,a,new Date(+a+72e5));l.click()}});
// dias do formulário: sempre os próximos
qa('.chips[data-dias]').forEach(function(c){var n=1;qa('span',c).forEach(function(s){while(mais(n).getDay()===0)n++;s.textContent=W[mais(n).getDay()]+' '+mais(n).getDate();n++})});
// formulário
var ch=q('.chega'),fo=ch?ch.previousElementSibling:null;if(fo&&fo.classList.contains('form')&&F){
var gr=qa('.chips',fo);gr.forEach(function(c){c.setAttribute('role','group');var l=c.previousElementSibling;if(l&&l.classList.contains('lbl'))c.setAttribute('aria-label',l.textContent);
qa('span',c).forEach(function(s){var b=el('button',s.className,s.textContent);b.type='button';b.disabled=s.classList.contains('x');b.setAttribute('aria-pressed',String(s.classList.contains('on')));
b.onclick=function(){qa('button',c).forEach(function(y){var o=y===b;y.classList.toggle('on',o);y.setAttribute('aria-pressed',String(o))});volta();pinta()};s.replaceWith(b)})});
qa('.campo',fo).forEach(function(c){var t=c.textContent.trim(),i=q('svg',c);if(!i){var n=el(c.classList.contains('alto')?'textarea':'input',c.className);n.placeholder=t;n.setAttribute('aria-label',t);n.autocomplete='off';c.replaceWith(n);return}
if(c.dataset.loc!=null){var b=el('button','campo');b.type='button';b.append(i,' '+t);c.replaceWith(b);b.onclick=function(){b.lastChild.nodeValue=' A obter a localização…';var x=function(){b.lastChild.nodeValue=' Sem localização. Pode escrevê-la na mensagem.'};
if(!navigator.geolocation)return x();navigator.geolocation.getCurrentPosition(function(z){b.lastChild.nodeValue=' Localização junta, com cerca de '+Math.max(1,Math.round(z.coords.accuracy))+' m de margem'},x,{enableHighAccuracy:true,timeout:12000})};return}
if(c.dataset.foto==null)return;var l=el('label','campo'),f=el('input');f.type='file';f.accept='image/*';f.multiple=true;l.append(i,' '+t,f);c.replaceWith(l);
f.onchange=function(){var n=f.files.length;l.childNodes[1].nodeValue=n?(n===1?' 1 fotografia junta':' '+n+' fotografias juntas'):' '+t}});
var ok=q('.btn.p',fo),fe=el('div','feito'),ac=q('[data-aceita]',ch),no=q('[role=status]',ch),n0=no.textContent,fase=0,b2=el('button',ok.className,ok.textContent);b2.type='button';fe.hidden=true;fe.setAttribute('role','status');ok.replaceWith(b2);b2.after(fe);
function v(k){var b=gr[k]&&q('.on',gr[k]);return b?b.textContent:''}
function pinta(){qa('[data-m]',ch).forEach(function(x){x.textContent=x.dataset.m.replace(/\{(\d)\}/g,function(_,k){return v(+k)})})}
function volta(){fe.hidden=true;fase=0;ac.textContent='Aceitar';ac.disabled=false;no.textContent=n0}
function cal(){var c=F.cal,a,z,b=el('a','bt2','Juntar ao calendário');if(c[0]==='estadia'){var m=fo.dataset.mes.split('-'),i=+fo.dataset.ini;a=new Date(+m[0],m[1]-1,i);z=new Date(+m[0],m[1]-1,i+3);noCal(b,c[2]+' em '+F.nome,a,z,true);return b}
a=doTexto(v(c[0]));if(!a)return '';var h=/(\d+)h(\d*)/.exec(v(c[1]));if(!h){noCal(b,c[2]+', '+F.nome,a,new Date(a.getFullYear(),a.getMonth(),a.getDate()+1),true);return b}a.setHours(+h[1],+h[2]||0);noCal(b,c[2]+', '+F.nome,a,new Date(+a+36e5));return b}
function mostra(){fe.replaceChildren();fe.append(el('b','',fase&&F.sim?F.sim:F.ok));
if(F.fases){var o=el('ol','fases');F.fases.forEach(function(t,k){var l=el('li',k<=fase?'on':'',t);if(k===fase)l.setAttribute('aria-current','step');o.append(l)});fe.append(o)}
if(F.cal)fe.append(cal());fe.append(el('span','nota','É assim que o cliente vê. Neste esboço, nada foi enviado.'));fe.hidden=false}
b2.onclick=function(){volta();mostra()};
ac.onclick=function(){var u=F.fases?F.fases.length-1:1;if(fase<u)fase++;mostra();no.textContent=F.fases?'O cliente vê agora: '+F.fases[fase]+'.':'O cliente recebe a confirmação.';ac.disabled=fase>=u;ac.textContent=ac.disabled?(F.fases?F.fases[u]:'Aceite'):'Passar a: '+F.fases[fase+1]};
q('[data-responde]',ch).onclick=function(){no.textContent='No site, abre a conversa com o cliente.'};pinta()}
// aviso em destaque, do lado do dono
var pu=q('#publicar');if(pu){var pi=q('input',pu),pf=q('.feito',pu),ds=q('#destaque');function pub(){var t=pi.value.trim();if(!t){pi.focus();return}q('b',ds).textContent=t;q('p',ds).textContent='Publicado agora mesmo.';ds.classList.remove('novo');pf.replaceChildren(el('b','','O aviso já está no topo da página.'));
var l=el('a','bt2','Ver o aviso');l.href='#destaque';l.onclick=function(){ds.classList.add('novo')};pf.append(l);pf.hidden=false}q('button',pu).onclick=pub;pi.onkeydown=function(x){if(x.key==='Enter')pub()}}
// ouvir a página
var ov=q('.ouve'),sy=window.speechSynthesis;if(ov&&sy&&window.SpeechSynthesisUtterance){ov.hidden=false;var ob=q('button',ov),ot=q('span',ob),vez=0;function cala(){vez++;sy.cancel();ot.textContent='Ouvir a página'}
ob.onclick=function(){if(ot.textContent!=='Ouvir a página')return cala();sy.cancel();ot.textContent='Parar de ouvir';var eu=++vez,vo=sy.getVoices(),z=vo.filter(function(x){return /^pt[-_]PT/i.test(x.lang)})[0]||vo.filter(function(x){return /^pt/i.test(x.lang)})[0];
var ts=qa('main h1,main .hero p,main .dst b,main .dst p,main h2,main .card .ct,main a.form,main .lista li>span:first-child,main .lead,main .info span').filter(function(x){return !x.closest('#publicar,#instalar,.chega')}).map(function(x){return [].map.call(x.children.length?x.children:[x],function(y){return y.textContent.trim()}).filter(Boolean).join('. ')});
ts.forEach(function(t,k){var u=new SpeechSynthesisUtterance(t);u.lang='pt-PT';if(z)u.voice=z;u.onend=function(){if(eu===vez&&k===ts.length-1)cala()};sy.speak(u)})};addEventListener('pagehide',function(){sy.cancel()})}
// instalar
var it=q('#instalar');if(it){var ib=q('.bt2',it),ir=q('[role=status]',it),ip=null;function ja(){ib.hidden=true;ib.style.display='none';ir.textContent='Já está instalado neste aparelho.'}if(matchMedia('(display-mode: standalone)').matches||navigator.standalone===true)ja();
addEventListener('beforeinstallprompt',function(x){x.preventDefault();ip=x});addEventListener('appinstalled',ja);
ib.onclick=function(){if(ip){var y=ip;ip=null;y.prompt();return}var ua=navigator.userAgent,ios=/iPhone|iPad|iPod/.test(ua)||(/Mac/.test(ua)&&navigator.maxTouchPoints>1);
ir.textContent=ios?'No iPhone ou iPad: toque em “Partilhar” e depois em “Adicionar ao ecrã principal”.':/Android/.test(ua)?'No Android: abra esta página no Chrome, toque no menu ⋮ e escolha “Adicionar ao ecrã principal” ou “Instalar”.':'Abra esta página no telemóvel e carregue neste botão.'}}
})()"""

def js(m):
    f = dict(FORM.get(m["id"], {}), nome=m["nome"])
    return "<script>" + JS.replace("__F__", json.dumps(f, ensure_ascii=False).replace("</", "<\\/")) + "</script>"
