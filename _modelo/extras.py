# Peças comuns aos 10 modelos (27/12), trazidas do modelo "freguesia": abertura com movimento, etiqueta por baixo do nome,
# contactos num só botão, aviso em destaque que se muda pelo telemóvel, ouvir a página, juntar ao calendário,
# acompanhar o pedido e instalar no telemóvel. Quem usa o quê está em USA; a razão de cada escolha está no DESIGN.md §8.
# Nada é enviado nem guardado: tudo se passa na página de quem está a ver o esboço, e a página diz isso.
import datetime, html, json, os
e = html.escape

USA = {  # peças que só fazem sentido em alguns setores (abertura, etiqueta, ouvir e contactos são de todos)
    "destaque": {"balcao", "mesa", "loja", "estudio", "junta", "associacao"},
    "instalar": {"balcao", "loja", "estudio", "junta", "associacao"},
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
    "balcao": {"ok": "Encomenda n.º 127 recebida.", "fases": ["Recebida", "A preparar", "Pronta"], "cal": [1, 2, "Levantar encomenda"]},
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
    "cal+": '<path d="M20 11V7a2 2 0 0 0-2-2H6a2 2 0 0 0-2 2v11a2 2 0 0 0 2 2h6M4 10h16M9 3v4M15 3v4M18 15v6M15 18h6"/>',
    "tlm": '<rect x="7" y="3" width="10" height="18" rx="2.500"/><path d="M11 18h2"/>',
}

# Ouvir e parar (Francisco, 29/12): dois ícones pequenos e meio transparentes no canto da fotografia. O texto fica escondido, para leitores de ecrã, e aparece
# ao passar o rato (title). A área de toque é maior do que o círculo. Usado também por modelo_freguesia.py e modelo_empresa.py.
DISCRETO = """
.topo-btns{position:absolute;top:12px;left:var(--tb,12px);z-index:3;display:flex;gap:10px}
.tb{position:relative;display:inline-flex;align-items:center;justify-content:center;min-width:34px;height:34px;padding:0;border:0;border-radius:99px;background:rgba(20,30,28,.35);color:#fff;cursor:pointer;opacity:.75;transition:opacity .2s,background .2s}.tb[hidden]{display:none}.tb:before{content:"";position:absolute;inset:-5px}
.tb:hover,.tb:focus-visible,.tb.on{opacity:1;background:rgba(20,30,28,.6)}.tb:focus-visible{outline:2px solid #fff;outline-offset:2px;box-shadow:0 0 0 2px rgba(20,30,28,.6)}
.tb svg{width:15px;height:15px;fill:currentColor;stroke:none}.tb .p2,.tb.on .p1{display:none}.tb.on .p2{display:block}
.tb span{position:absolute;width:1px;height:1px;overflow:hidden;clip-path:inset(50%);white-space:nowrap}.tb.diz{padding:0 14px;opacity:1;background:rgba(20,30,28,.75);font:500 13.5px system-ui,sans-serif}.tb.diz svg{display:none}.tb.diz span{position:static;width:auto;height:auto;clip-path:none}
"""
# muda o ícone e o texto de um botão; on = a ler / parado
LBL = "function lbl(b,on){var t=on?b.dataset.off:b.dataset.on;b.classList.remove('diz');b.classList.toggle('on',on);b.querySelector('span').textContent=t;b.title=t}"

def botoes(ler=""):
    """Ouvir a página (escondido até se saber que o aparelho tem voz) e parar o movimento (WCAG 2.2.2)."""
    def b(c, on, off, p1, p2, x=""):
        return (f'<button class="tb {c}" type="button" title="{on}" data-on="{on}" data-off="{off}"{x}><svg viewBox="0 0 24 24" aria-hidden="true"><g class="p1">{p1}</g><g class="p2">{p2}</g></svg><span>{on}</span></button>')
    return ('<div class="topo-btns">' +
            b("ouve", "Ouvir a página", "Parar a leitura", '<path d="M4 9v6h4l5 4V5L8 9H4z"/><path d="M16 8.5a5 5 0 0 1 0 7M18.5 6a8.5 8.5 0 0 1 0 12" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round"/>', '<rect x="6" y="6" width="12" height="12" rx="1.5"/>', ler + " hidden") +
            b("par", "Parar o movimento", "Retomar o movimento", '<rect x="6" y="5" width="4" height="14" rx="1"/><rect x="14" y="5" width="4" height="14" rx="1"/>', '<path d="M8 5l11 7-11 7z"/>') + '</div>')

CSS = DISCRETO + """
.mexe{--tb:max(20px,calc(50% - 500px))}
.cab{flex:1;min-width:0;display:flex;align-items:center;gap:10px;color:var(--hc);text-decoration:none}.cab .marca{flex:1}.logo{flex:none;display:grid;place-items:center;width:44px;height:44px;border-radius:min(var(--r2),12px);overflow:hidden;background:var(--h);color:var(--bg);font:700 16px/1 system-ui,sans-serif;letter-spacing:.02em}.logo.im{background:none}.logo img{width:100%;height:100%;object-fit:contain}
@media(max-width:420px){header .hb{display:none}}
.marca{display:flex;flex-direction:column;justify-content:center;min-height:44px}.nm{display:block;overflow:hidden;text-overflow:ellipsis}.marca.cp .nm{white-space:normal;display:-webkit-box;-webkit-box-orient:vertical;-webkit-line-clamp:2}
.sb{display:block;font:500 12.5px/1.3 system-ui,sans-serif;letter-spacing:0;color:var(--sv);white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.mexe{position:relative;overflow:hidden;isolation:isolate}.ft{position:absolute;inset:0;background:#8a8a84 center/cover;animation:zoom 13s ease-in-out infinite alternate}@keyframes zoom{to{transform:scale(1.16)}}
.mexe .in{position:relative;z-index:2}.mov{position:absolute;inset:0;z-index:1;pointer-events:none}
.voo{position:absolute;left:0;animation:voa var(--t) linear var(--a0) infinite}.voo svg{display:block;width:calc(34px*var(--k));fill:#1C2A33;opacity:.8;animation:asa var(--b) ease-in-out infinite alternate}.aves-claras svg{fill:#fff;opacity:.95}
@keyframes voa{0%{transform:translate(-50px,30px)}30%{transform:translate(30vw,-6px)}60%{transform:translate(62vw,14px)}100%{transform:translate(104vw,-34px)}}@keyframes asa{from{transform:scaleY(1.15)}to{transform:scaleY(.3)}}
.mov i{position:absolute;top:-16px;width:calc(13px*var(--k));height:calc(11px*var(--k));border-radius:80% 0 80% 20%;background:#FBE3E8;animation:cai var(--t) linear var(--a0) infinite}.folhas i{background:#A9B65A;width:calc(14px*var(--k));height:calc(8px*var(--k))}
@keyframes cai{0%{transform:translate(0,0) rotate(0);opacity:0}8%{opacity:.95}50%{transform:translate(var(--x),38vh) rotate(170deg) rotateX(50deg)}90%{opacity:.9}100%{transform:translate(calc(var(--x)*.4),78vh) rotate(380deg);opacity:0}}
.parado .ft,.parado .mov *{animation-play-state:paused}
.dd{list-style:none;display:grid;border-bottom:1px solid var(--ln)}.dd li{display:flex;flex-direction:column;align-items:flex-start;padding:16px 0 8px;border-top:1px solid var(--ln)}.dd p{font-size:16px;color:var(--sv)}.dd b{margin-top:3px;font-size:18px;line-height:1.35;color:var(--tx)}.dd a{display:inline-flex;align-items:center;gap:6px;min-height:44px;margin-top:auto;font:600 16px system-ui,sans-serif;color:var(--a2);text-underline-offset:3px}#dia .nota{margin-top:12px}@media(min-width:860px){.dd{grid-template-columns:repeat(3,minmax(0,1fr));gap:0 28px;border:0}}
.dst{padding:20px 20px 0}.dst>div{display:flex;gap:12px;padding:14px 16px;border-radius:var(--r);background:var(--cb);border:1.5px solid var(--a2)}.dst small{display:block;font:600 12.5px system-ui,sans-serif;color:var(--a2)}.dst b{display:block;line-height:1.3;margin:2px 0;color:var(--tx)}.dst p{font-size:15px;color:var(--sv)}.dst.novo>div{animation:novo 1.6s ease-out}@keyframes novo{from{box-shadow:0 0 0 7px var(--a2)}to{box-shadow:0 0 0 0 transparent}}
.bt2{display:inline-flex;align-items:center;justify-content:center;gap:8px;min-height:46px;padding:10px 16px;border:1.5px solid var(--a2);border-radius:var(--r2);background:transparent;color:var(--a2);font:600 15px system-ui,sans-serif;text-decoration:none;cursor:pointer}.bt2 .ico{margin:0}
.form .chips span,.form .chips button{display:inline-flex;align-items:center;min-height:44px}.chips button{border:1px solid var(--ln);border-radius:99px;padding:8px 13px;font:500 14px system-ui,sans-serif;background:var(--cb);color:var(--tx);cursor:pointer}.chips button.on{background:var(--a);color:var(--bt);border-color:var(--a)}.chips button:disabled{opacity:.45;text-decoration:line-through;cursor:default}
input.campo,textarea.campo{width:100%;min-height:48px;color:var(--tx);resize:vertical}.campo::placeholder{color:var(--sv);opacity:1}input.campo:focus-visible,textarea.campo:focus-visible,label.campo:focus-within{outline:3px solid var(--a2);outline-offset:1px}
label.campo,button.campo{position:relative;display:block;width:100%;min-height:48px;text-align:left;cursor:pointer}label.campo input{position:absolute;inset:0;width:100%;height:100%;opacity:0;font-size:0;cursor:pointer}
button.btn{border:0;width:100%;cursor:pointer}button.btn:disabled{opacity:.55;cursor:default}.chega button.btn{width:auto}.chega button.btn.o{border:1.5px solid currentColor;background:none}
.feito{display:grid;gap:12px;padding:14px;border-radius:calc(var(--r) - 2px);background:var(--c2);font-size:15px;color:var(--tx)}.feito[hidden]{display:none}.feito .bt2{justify-self:start}
.fases{list-style:none;display:grid;grid-auto-flow:column;grid-auto-columns:1fr;gap:4px;font:13px/1.3 system-ui,sans-serif;color:var(--sv)}.fases li{border-top:4px solid var(--ln);padding-top:7px}.fases li.on{border-color:var(--a2);color:var(--tx);font-weight:600}
.dia{flex:none;display:grid;align-content:center;justify-items:center;width:54px;min-height:58px;border-radius:12px;background:var(--c2);border:1px solid var(--ln);color:var(--h);font:600 21px/1.1 system-ui,sans-serif}.dia small{font:600 11.5px/1.2 system-ui,sans-serif;color:var(--a2);text-transform:uppercase;letter-spacing:.04em}
.evs{list-style:none;display:grid;gap:10px;max-width:680px}.evs li,.evc{display:flex;align-items:center;gap:14px;padding:12px;border:1px solid var(--ln);border-radius:var(--r);background:var(--cb)}.evs li>span:nth-child(2),.evc>span:nth-child(2){flex:1;min-width:0}.evs b,.evc b{display:block;line-height:1.3}.evs small,.evc small{font-size:14px;color:var(--sv)}.evs .dia small,.evc .dia small{font-size:11.5px;color:var(--a2)}.mais{flex:none;display:grid;place-items:center;width:46px;height:46px;border:1.5px solid var(--a2);border-radius:50%;background:none;cursor:pointer}.mais .ico{margin:0}.evc{flex-wrap:wrap}.evc .bt2{width:100%}
.form .chips[data-dias],.form .chips.hrs{display:grid;grid-template-columns:repeat(4,minmax(0,1fr))}.chips[data-dias] button{flex-direction:column;justify-content:center;gap:1px;padding:8px 2px;border-radius:min(var(--r),14px);font-size:12.5px;line-height:1.25}.chips[data-dias] button b{font-size:20px;font-weight:600;line-height:1.15}.chips.hrs button{justify-content:center;padding:8px 2px;border-radius:min(var(--r),12px)}
.mes.nd{margin-bottom:-4px}.mes.nd button+b+button{display:flex;flex:none;white-space:nowrap;align-items:center;gap:4px;width:auto;padding:0 10px 0 15px;border-radius:99px;font:600 14px system-ui,sans-serif}.mes.nd button+b+button svg{width:17px;height:17px}.mes.nd b{text-align:center;font:600 15px/1.3 system-ui,sans-serif;color:var(--tx)}.chips[data-dias] button small{font-size:12px;opacity:.85}.chips[data-dias] button:disabled{text-decoration:none}.chips[data-dias] button:disabled b{text-decoration:line-through}
.cal{gap:16px}.vai{display:grid;grid-template-columns:1fr 1fr;border:1px solid var(--ln);border-radius:min(var(--r),14px);background:var(--bg);overflow:hidden}.vai span{padding:10px 14px;font:600 16px/1.35 system-ui,sans-serif;color:var(--tx)}.vai span+span{border-left:1px solid var(--ln)}.vai .falta{color:var(--sv);font-weight:500}.vai small{display:block;font:600 12.5px/1.4 system-ui,sans-serif;color:var(--a2)}
.mes{display:flex;align-items:center;justify-content:space-between;gap:8px}.mes b{font:var(--fw) 20px/1.2 var(--ft);color:var(--h)}.mes b:first-letter{text-transform:uppercase}.mes button{display:grid;place-items:center;width:44px;height:44px;border:1px solid var(--ln);border-radius:50%;background:none;color:var(--h);cursor:pointer}.mes button:disabled{opacity:.3;cursor:default}.mes svg{width:20px;height:20px;fill:none;stroke:currentColor;stroke-width:2;stroke-linecap:round;stroke-linejoin:round}
.cal .sem{gap:0;margin-bottom:-8px}.cal .sem i{font-size:12.5px;font-weight:500}.cal .dias{gap:4px 0}.cal .dias button{position:relative;height:44px;border:0;background:none;color:var(--tx);font:500 16px system-ui,sans-serif;cursor:pointer;isolation:isolate}.cal .dias button:disabled{color:var(--sv);opacity:.5;text-decoration:line-through;cursor:default}.cal .dias button:before,.cal .dias button:after{content:"";position:absolute;z-index:-1;inset:0}.cal .dias .m:before,.cal .dias .i.f2:before,.cal .dias .f:before{background:var(--a);opacity:.16}.cal .dias .i.f2:before{left:50%}.cal .dias .f:before{right:50%}.cal .dias .i,.cal .dias .f{color:var(--bt);font-weight:700}.cal .dias .i:after,.cal .dias .f:after{left:50%;width:44px;margin-left:-22px;border-radius:50%;background:var(--a)}
.cal .leg{display:flex;flex-wrap:wrap;gap:4px 18px}
.duo{display:grid;gap:16px}.duo>*{margin-top:0!important}
.barra .w{background:none;cursor:pointer}.barra .w .ico{stroke:currentColor;margin:0}.fala{position:absolute;left:16px;right:16px;bottom:calc(100% + 10px);display:none;padding:8px;border-radius:18px;background:var(--cb);color:var(--tx);border:1px solid var(--ln);box-shadow:0 12px 36px rgba(0,0,0,.24)}.barra.ab,.barra.on{transform:none}.barra:not(.on):not(.ab){visibility:hidden}.barra{transition:transform .25s,visibility .25s}.barra.ab .fala{display:block}
.fala p{padding:8px 12px 6px;font:600 16px system-ui,sans-serif}.fala a,.fala button{display:flex;gap:12px;align-items:center;width:100%;min-height:52px;padding:8px 12px;border:0;border-radius:12px;background:none;color:inherit;font:15px system-ui,sans-serif;text-align:left;text-decoration:none;cursor:pointer}.fala a:hover,.fala button:hover{background:var(--c2)}.fala b{display:block;font-size:16px;line-height:1.25}.fala small{display:block;font-size:13px;color:var(--sv);overflow-wrap:anywhere}
.inst{display:grid;grid-template-columns:auto 1fr;gap:16px;align-items:start}.inst img{width:72px;height:72px;border-radius:18px;border:1px solid var(--ln)}.inst h2{margin-top:0;font-size:25px}.inst .bt2{margin:14px 0 8px}
@media(min-width:760px){body{max-width:none;padding-bottom:0;box-shadow:none}section,.dst,.mexe .in{padding-left:max(20px,calc(50% - 500px));padding-right:max(20px,calc(50% - 500px))}header{max-width:none;padding-left:max(16px,calc(50% - 500px));padding-right:max(16px,calc(50% - 500px))}section{padding-top:64px;padding-bottom:64px}
h2{font-size:36px}.lead{max-width:56ch}.ctas{grid-template-columns:repeat(2,max-content)!important}.ctas .btn{padding-left:26px;padding-right:26px}section>.grid:not([style]){grid-template-columns:repeat(auto-fit,minmax(280px,1fr))}.card{max-width:480px}.g2{grid-template-columns:repeat(4,1fr)!important}.g2:has(>:nth-child(3):last-child){grid-template-columns:repeat(3,1fr)!important}.g2:has(>:nth-child(2):last-child){grid-template-columns:repeat(2,1fr)!important}section>.foto{aspect-ratio:auto!important;height:400px}section>.lista,.dst>div{max-width:680px}.mapa{height:240px}
.duo{grid-template-columns:minmax(0,560px) minmax(0,1fr);gap:24px;align-items:start}
.barra{left:auto;right:24px;bottom:24px;width:auto;max-width:none;margin:0;padding:0;display:block;background:none;border:0;backdrop-filter:none;transform:translateY(120px)}.barra>.p{display:none}.barra .w{width:auto;background:var(--h);color:var(--bg);border:2px solid var(--bg);border-radius:99px;padding:12px 22px;box-shadow:0 6px 20px rgba(0,0,0,.25)}.fala{left:auto;right:0;width:300px}}
@media(prefers-reduced-motion:reduce){.ft,.mov *,.dst>div{animation:none!important}.par,.mov{display:none}.barra{transition:none}}
@media print{.barra,.topo-btns,.mov{display:none}}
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
    return (f'<div class="ft" style="background-image:url({url}){pos}"></div>{mov}' + botoes())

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

# Bloco "No vosso dia a dia" (Francisco, 02/01: "Avança"): [situação, resposta, ligação, destino]. Fala com o dono, só do que o esboço deixa experimentar.
# Destinos: "pedido" (a secção do formulário), "chega" (Assim chega) e "publicar" (mudar o aviso; sem aviso no esboço, a linha sai e entra ACEITE).
ACEITE = ["“Já viram a minha mensagem?”", "O cliente fica a saber quando o pedido é aceite", "Enviar e aceitar um pedido", "pedido"]
DIA = {
    "refugio": [["“Têm vaga para o fim de semana?”", "O hóspede vê as noites livres e escolhe as datas", "Experimentar o calendário", "pedido"],
                ["“Que dias são? Para quantas pessoas?”", "O pedido já chega com datas, noites e pessoas", "Ver como chega", "chega"]],
    "balcao": [["O telefone toca com gente ao balcão", "A encomenda faz-se no site, com dia e hora", "Experimentar uma encomenda", "pedido"],
               ["Encomendas em papelinhos e mensagens", "Cada uma chega com produto, dia e contacto", "Ver como chega", "chega"],
               ["“Hoje estão abertos?”", "O aviso do topo muda-se pelo telemóvel", "Mudar o aviso", "publicar"]],
    "mesa": [["O telefone toca em plena hora de almoço", "O cliente reserva a mesa no site", "Experimentar uma reserva", "pedido"],
             ["Reservas apontadas à pressa", "Cada uma chega com dia, hora e pessoas", "Ver como chega", "chega"],
             ["“Hoje há prato do dia?”", "O aviso do topo muda-se pelo telemóvel", "Mudar o aviso", "publicar"]],
    "loja": [["“Têm isto? Como faço para pedir?”", "O cliente escolhe o que procura e envia o pedido", "Experimentar um pedido", "pedido"],
             ["Mensagens em várias aplicações", "Cada pedido chega já com o que a pessoa procura", "Ver como chega", "chega"],
             ["Novidades que passam despercebidas", "O aviso do topo muda-se pelo telemóvel", "Mudar o aviso", "publicar"]],
    "estudio": [["O telefone toca a meio de um serviço", "O cliente marca no site, com dia e hora", "Experimentar uma marcação", "pedido"],
                ["Marcações em papel e mensagens", "Cada uma chega com serviço, dia e hora", "Ver como chega", "chega"],
                ["Uma vaga que fica livre à última hora", "O aviso do topo muda-se pelo telemóvel", "Mudar o aviso", "publicar"]],
    "obra": [["Pedidos sem localidade nem fotografias", "O cliente explica o trabalho e junta fotografias", "Experimentar o pedido", "pedido"],
             ["“Quanto leva?”, a meio de um trabalho", "O pedido fica escrito, para responder com calma", "Ver como chega", "chega"]],
    "tecnico": [["Pedidos que chegam incompletos", "O cliente escolhe o assunto e diz onde é", "Experimentar o pedido", "pedido"],
                ["O telefone toca a meio de um trabalho", "O pedido fica escrito, para responder com calma", "Ver como chega", "chega"]],
    "associacao": [["Inscrições em folhas e por telefone", "A inscrição faz-se no site, a qualquer hora", "Experimentar a inscrição", "pedido"],
                   ["Nomes e contactos juntos à mão", "Cada inscrição chega com atividade e contacto", "Ver como chega", "chega"],
                   ["Datas que mudam à última hora", "O aviso do topo muda-se pelo telemóvel", "Mudar o aviso", "publicar"]],
}
DIA["luminosa"] = DIA["refugio"]
OUTRO = [["Pedidos por telefone e mensagens", "O pedido faz-se no site, a qualquer hora", "Experimentar o pedido", "pedido"],  # formulário com textos próprios ("pedido" ou "inscricao" no JSON)
         ["Responder às mesmas perguntas", "Cada pedido chega com o assunto e o contacto", "Ver como chega", "chega"], DIA["balcao"][2]]
ONDE = {"balcao": "encomendar", "loja": "encomendar", "estudio": "marcar", "obra": "orcamento", "tecnico": "pedido", "associacao": "inscricao"}

def dia_html(linhas, titulo="O que este site pode tratar por vocês"):
    li = "".join(f'<li><p>{e(a)}</p><b>{e(b)}</b><a href="#{z}"{x}>{e(c)} <span aria-hidden="true">→</span></a></li>' for a, b, c, z, x in linhas)
    return f'<h2>{e(titulo)}</h2><ul class="dd">{li}</ul><p class="nota">Estas linhas são só do esboço, para experimentarem. Não aparecem no site final.</p>'

def por_dia(m, corpo, d=None):
    """Põe o bloco antes da secção do formulário (na loja, onde o formulário está junto aos produtos, a seguir a eles). "dia" no JSON troca as linhas; false retira."""
    d = d or {}; l = d.get("dia", OUTRO if d.get("pedido") or d.get("inscricao") else DIA.get(m["id"]))
    if not l or m["id"] == "junta": return corpo
    if not destaque(m): l = [x for x in l if x[3] != "publicar"]
    if len(l) == 2 and "dia" not in d: l = l + [ACEITE]
    i = ONDE.get(m["id"], "reservar")
    alvo = {"loja": '<section id="oferta"', "tecnico": '<section id="como"'}.get(m["id"], f'<section id="{i}"')
    assert corpo.count(alvo) == 1, (m["id"], alvo)
    s = f'<section id="dia" class="rv"><div class="k">No vosso dia a dia</div>{dia_html([(a, b, c, i if z == "pedido" else z, "") for a, b, c, z in l])}</section>\n'
    return corpo.replace(alvo, s + alvo)

def publicar(m):
    """Do lado do dono: muda o aviso em destaque. Só muda na página aberta."""
    if not destaque(m): return ""
    return f'''<section id="publicar" class="rv" style="background:var(--c2)"><div class="k">Do vosso lado</div><h2>Mude o aviso pelo telemóvel.</h2><div class="form" style="max-width:560px"><label class="lbl" for="pub">O que quer avisar</label><input class="campo" id="pub" maxlength="70" autocomplete="off" placeholder="Por exemplo: hoje fechamos às 17h00"><button class="btn p" type="button">Publicar</button><div class="feito" role="status" hidden></div><div class="nota">Experimente: o aviso aparece no topo deste esboço, só neste aparelho. Nada fica guardado.</div></div></section>'''

def instalar(m):
    if m["id"] not in USA["instalar"]: return ""
    return f'''<section id="instalar" class="rv"><div class="inst"><img src="img/app-192.png" width="72" height="72" alt="" loading="lazy"><div><h2>Sempre à mão, no ecrã do telemóvel.</h2><p class="lead">Este site instala-se e abre como uma app, sem passar por uma loja de aplicações.</p><button class="bt2" type="button">{ico("tlm")}<span>Instalar no telemóvel</span></button><p class="nota" role="status"></p></div></div></section>'''

def agenda(evs, nota="Eventos de exemplo."):
    """evs: [(nome, desc, dia da semana 1-7, "21:00")]. A data é sempre a próxima desse dia."""
    li = "".join(f'<li>{quadro(prox(int(dia)))}<span><b>{e(n)}</b><small>{h.lstrip("0").replace(":", "h")} · {e(x)}</small></span><button class="mais" type="button" data-ev="{dia} {h}" data-nome="{e(n)}" aria-label="Juntar ao calendário: {e(n)}" title="Juntar ao calendário">{ico("cal+")}</button></li>' for n, x, dia, h in evs)
    return f'<ul class="evs">{li}</ul><p class="nota" style="margin-top:10px">{e(nota)} O botão junta a data ao calendário do telemóvel.</p>'

SEM = ["seg", "ter", "qua", "qui", "sex", "sáb", "dom"]
MES = ["jan", "fev", "mar", "abr", "mai", "jun", "jul", "ago", "set", "out", "nov", "dez"]

def prox(w):
    """Próximo dia da semana w (1 = segunda), a partir de amanhã."""
    x = datetime.date.today() + datetime.timedelta(days=1)
    while x.isoweekday() != w: x += datetime.timedelta(days=1)
    return x

def quadro(x): return f'<span class="dia"><small>{SEM[x.weekday()]}</small>{x.day}<small>{MES[x.month - 1]}</small></span>'

def dias(n=4):
    """Textos dos próximos dias, sem domingos ("qua 30 dez"). A página volta a acertá-los quando é aberta."""
    x = datetime.date.today() + datetime.timedelta(days=1); out = []
    while len(out) < n:
        if x.weekday() < 6: out.append(f"{SEM[x.weekday()]} {x.day} {MES[x.month - 1]}")
        x += datetime.timedelta(days=1)
    return out

def calendario(nome):
    """Calendário de reservas que se experimenta: chegada, saída e noites. As noites ocupadas são inventadas (iguais aqui e na página)."""
    L = ["janeiro", "fevereiro", "março", "abril", "maio", "junho", "julho", "agosto", "setembro", "outubro", "novembro", "dezembro"]
    sm = sum(map(ord, nome)) % 13; m = (datetime.date.today().replace(day=1) + datetime.timedelta(days=32)).replace(day=1)
    n = ((m + datetime.timedelta(days=32)).replace(day=1) - m).days; oc = lambda d: (d + sm + m.month * 5) % 13 < 3
    i = next(d for d in range(8, 24) if not any(oc(d + k) for k in range(3)))
    cel = "<i></i>" * m.weekday() + "".join(f'<button type="button" class="{"i f2" if d == i else "f" if d == i + 3 else "m" if i < d < i + 3 else ""}"{" disabled" if oc(d) and d != i + 3 else ""}>{d}</button>' for d in range(1, n + 1))
    t = lambda d: f"{SEM[(m + datetime.timedelta(days=d - 1)).weekday()]}, {d} {MES[m.month - 1]}"
    seta = lambda c, p, r: f'<button type="button" class="{c}" aria-label="{r}"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="{p}"/></svg></button>'
    return (f'<div class="form cal" data-mes="{m.year}-{m.month}" data-ini="{i}" data-sm="{sm}"><div class="vai" role="status"><span><small>Chegada</small><span class="c1" style="padding:0">{t(i)}</span></span><span><small>Saída</small><span class="c2" style="padding:0">{t(i + 3)}</span></span></div>'
            f'<div class="mes">{seta("an", "M15 5l-7 7 7 7", "Mês anterior")}<b>{L[m.month - 1]} {m.year}</b>{seta("se", "M9 5l7 7-7 7", "Mês seguinte")}</div>'
            f'<div class="sem" aria-hidden="true"><i>seg</i><i>ter</i><i>qua</i><i>qui</i><i>sex</i><i>sáb</i><i>dom</i></div><div class="dias">{cel}</div>'
            f'<div class="nota leg"><span>Toque na chegada e depois na saída</span><s>noite ocupada</s></div>'
            f'<a class="btn p" href="#">Pedir reserva · 3 noites</a><div class="nota">Calendário ligado ao Booking e ao Airbnb. O pedido chega por email e WhatsApp, sem comissões. Datas ilustrativas.</div></div>'), ("3 noites", f"{i} a {i + 3} {MES[m.month - 1]}")

def chega(titulo, linha1, linha2, dono="o pedido", grupos=()):
    """Teste 19/12: mostra como chega ao dono o pedido feito no formulário. {0}, {1}… são as escolhas do formulário, por ordem, e acompanham o que se escolhe."""
    def p(t):
        r = t
        for k, g in enumerate(grupos): r = r.replace("{%d}" % k, g)
        return e(r)
    return (f'<div class="form chega" id="chega" style="margin-top:16px;--tx:#23261F;--h:#23261F;--sv:#5F5F58;--a2:var(--a);background:#fff;color:var(--tx);border-left:4px solid var(--a);gap:6px">'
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

def logo(m):
    """Espaço do logótipo, ao lado do nome: "logo" no JSON (por exemplo img/logo.png) ou, sem ele, as iniciais na cor do cliente."""
    if m.get("logo"): return f'<span class="logo im"><img src="{e(m["logo"])}" alt="" width="44" height="44"></span>'
    return f'<span class="logo" aria-hidden="true">{e(iniciais(m["nome"]))}</span>'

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
    if m.get("logo"):  # logótipo inteiro sobre branco, dentro da zona que o Android não corta
        im = Image.new("RGB", (1024, 1024), "#FFFFFF"); b = Image.open(os.path.join(saida, m["logo"])).convert("RGBA")
        k = 660 / max(b.size); b = b.resize((round(b.width * k), round(b.height * k)), Image.LANCZOS)
        im.paste(b, ((1024 - b.width) // 2, (1024 - b.height) // 2), b)
        for n in tam: im.resize((n, n), Image.LANCZOS).save(os.path.join(saida, f"img/app-{n}.png"))
        return
    try: f = ImageFont.truetype("/usr/share/fonts/opentype/inter/Inter-Bold.otf", px)
    except OSError: f = ImageFont.load_default(px)
    ImageDraw.Draw(im).text((512, 500), t, font=f, fill="#FFFFFF", anchor="mm")
    for n in tam: im.resize((n, n), Image.LANCZOS).save(os.path.join(saida, f"img/app-{n}.png"))

JS = r"""(function(){var d=document,F=__F__,q=function(s,x){return (x||d).querySelector(s)},qa=function(s,x){return [].slice.call((x||d).querySelectorAll(s))};
function el(t,c,h){var x=d.createElement(t);if(c)x.className=c;if(h!=null)x.textContent=h;return x}
""" + LBL + r"""
var pa=q('.par');if(pa)pa.onclick=function(){lbl(pa,pa.closest('.mexe').classList.toggle('parado'))};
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
function quadro(x){var c=el('span','dia');c.append(el('small','',W[x.getDay()]),String(x.getDate()),el('small','',M[x.getMonth()]));return c}
qa('[data-ev]').forEach(function(b){var p=b.dataset.ev.split(' '),h=p[1].split(':'),a=prox(+p[0]%7);a.setHours(+h[0],+h[1]);q('.dia',b.parentNode).replaceWith(quadro(a));
b.onclick=function(){var l=el('a');noCal(l,b.dataset.nome,a,new Date(+a+72e5));l.click()}});
// calendário de reservas
var ca=q('.cal'),cv=null;if(ca){(function(){var sm=+ca.dataset.sm,h0=mais(0),z=ca.dataset.mes.split('-'),i=+ca.dataset.ini,mes=new Date(+z[0],z[1]-1,1),mv=false,L=['janeiro','fevereiro','março','abril','maio','junho','julho','agosto','setembro','outubro','novembro','dezembro'];
function oc(x){return (x.getDate()+sm+(x.getMonth()+1)*5)%13<3}function som(x,n){return new Date(x.getFullYear(),x.getMonth(),x.getDate()+n)}
function livre(a,b){for(var x=a;x<b;x=som(x,1))if(oc(x))return false;return true}
if(mes<=h0){mes=new Date(h0.getFullYear(),h0.getMonth()+1,1);for(i=8;!livre(new Date(mes.getFullYear(),mes.getMonth(),i),new Date(mes.getFullYear(),mes.getMonth(),i+3));)i++}
var a=new Date(mes.getFullYear(),mes.getMonth(),i),b=som(a,3);function t(x){return W[x.getDay()]+', '+x.getDate()+' '+M[x.getMonth()]}
function des(){var g=q('.dias',ca),y=mes.getFullYear(),m=mes.getMonth(),n=new Date(y,m+1,0).getDate(),foco=d.activeElement&&g.contains(d.activeElement)?d.activeElement.textContent:'';g.replaceChildren();for(var k=(mes.getDay()+6)%7;k--;)g.append(el('i'));
for(k=1;k<=n;k++){(function(x){var c=+x===+a?(b?'i f2':'i'):b&&+x===+b?'f':b&&x>a&&x<b?'m':'',s=!b&&a&&x>a&&livre(a,x),u=el('button',c,x.getDate());u.type='button';u.disabled=x<h0||(oc(x)&&!s&&!(b&&+x===+b));u.setAttribute('aria-label',t(x)+(u.disabled?', ocupado':''));u.setAttribute('aria-pressed',String(!!c));
u.onclick=function(){if(s)b=x;else if(!oc(x)){a=x;b=null}mv=true;des();if(cv.muda)cv.muda()};g.append(u);if(foco===String(x.getDate()))u.focus({preventScroll:true})})(new Date(y,m,k))}
q('.mes b',ca).textContent=L[m]+' '+y;q('.an',ca).disabled=mes<=h0;q('.c1',ca).textContent=t(a);var c2=q('.c2',ca);c2.textContent=b?t(b):'escolha o dia';c2.className=b?'c2':'c2 falta';
var o=q('.btn.p',ca),nn=b?Math.round((b-a)/864e5):0;o.textContent=b?'Pedir reserva · '+nn+(nn===1?' noite':' noites'):'Escolha a saída';if('disabled' in o)o.disabled=!b;cv={a:a,b:b,muda:cv&&cv.muda,v:b?[nn+(nn===1?' noite':' noites'),a.getDate()+(a.getMonth()===b.getMonth()?'':' '+M[a.getMonth()])+' a '+b.getDate()+' '+M[b.getMonth()]]:['','a escolher datas']}}
q('.an',ca).onclick=function(){mes=new Date(mes.getFullYear(),mes.getMonth()-1,1);des()};q('.se',ca).onclick=function(){mes=new Date(mes.getFullYear(),mes.getMonth()+1,1);des()};des()})()}
// formulário
var ch=q('.chega'),fo=ch?ch.previousElementSibling:null;if(fo&&fo.classList.contains('form')&&F){
var gr=qa('.chips',fo);gr.forEach(function(c){c.setAttribute('role','group');var l=c.previousElementSibling;if(l&&l.classList.contains('lbl'))c.setAttribute('aria-label',l.textContent);
if(qa('span',c).every(function(s){return /^\d+h\d*$/.test(s.textContent)}))c.classList.add('hrs');
if(c.dataset.dias!=null)return;
qa('span',c).forEach(function(s){var b=el('button',s.className,s.textContent);b.type='button';b.disabled=s.classList.contains('x');b.setAttribute('aria-pressed',String(s.classList.contains('on')));
b.onclick=function(){qa('button',c).forEach(function(y){var o=y===b;y.classList.toggle('on',o);y.setAttribute('aria-pressed',String(o))});volta();pinta()};s.replaceWith(b)})});
// dias e horas de marcação: quatro dias de cada vez, com setas para mais; dias cheios e horas ocupadas são inventados
var dsel=null;gr.forEach(function(c,gi){if(c.dataset.dias==null)return;var hs=gr[gi+1]&&gr[gi+1].classList.contains('hrs')?gr[gi+1]:null,pg=0,nv=el('div','mes nd'),tt=el('b'),an=el('button'),se=el('button');
an.innerHTML='<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M15 5l-7 7 7 7"/></svg>';se.innerHTML='Mais dias<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M9 5l7 7-7 7"/></svg>';an.type=se.type='button';an.setAttribute('aria-label','Dias anteriores');tt.setAttribute('role','status');nv.append(an,tt,se);c.before(nv);
function cheio(x){return x.getDate()%9===5}function dm(x){return x.getDate()+' '+M[x.getMonth()]}
function quatro(){for(var o=[],n=1;o.length<pg*4+4;n++)if(mais(n).getDay())o.push(mais(n));return o.slice(pg*4)}
function horas(){if(!hs)return;var l=qa('button',hs);l.forEach(function(b,k){b.disabled=(dsel.getDate()*3+k*5)%7<2});var o=l.filter(function(b){return b.classList.contains('on')&&!b.disabled})[0]||l.filter(function(b){return !b.disabled})[0];
l.forEach(function(b){b.classList.toggle('on',b===o);b.setAttribute('aria-pressed',String(b===o))})}
function des(){var l=quatro();if(!dsel)dsel=cheio(l[1])?l[2]:l[1];tt.textContent=(l[0].getMonth()===l[3].getMonth()?l[0].getDate():dm(l[0]))+' a '+dm(l[3]);an.disabled=!pg;se.disabled=pg>7;c.replaceChildren();
l.forEach(function(x){var b=el('button',+x===+dsel?'on':'');b.type='button';b.disabled=cheio(x);b.append(W[x.getDay()]+' ',el('b','',x.getDate()),el('small','',b.disabled?'cheio':'livre'));b.dataset.v=W[x.getDay()]+' '+dm(x);b.setAttribute('aria-label',W[x.getDay()]+' '+dm(x)+', '+(b.disabled?'cheio':'livre'));b.setAttribute('aria-pressed',String(+x===+dsel));
b.onclick=function(){dsel=x;qa('button',c).forEach(function(y){y.classList.toggle('on',y===b);y.setAttribute('aria-pressed',String(y===b))});horas();volta();pinta()};c.append(b)})}
an.onclick=function(){pg--;des()};se.onclick=function(){pg++;des()};if(hs)hs.after(el('div','nota','As horas riscadas já estão ocupadas.'));des();horas()});
qa('.campo',fo).forEach(function(c){var t=c.textContent.trim(),i=q('svg',c);if(!i){var n=el(c.classList.contains('alto')?'textarea':'input',c.className);n.placeholder=t;n.setAttribute('aria-label',t);n.autocomplete='off';c.replaceWith(n);return}
if(c.dataset.loc!=null){var b=el('button','campo');b.type='button';b.append(i,' '+t);c.replaceWith(b);b.onclick=function(){b.lastChild.nodeValue=' A obter a localização…';var x=function(){b.lastChild.nodeValue=' Sem localização. Pode escrevê-la na mensagem.'};
if(!navigator.geolocation)return x();navigator.geolocation.getCurrentPosition(function(z){b.lastChild.nodeValue=' Localização junta, com cerca de '+Math.max(1,Math.round(z.coords.accuracy))+' m de margem'},x,{enableHighAccuracy:true,timeout:12000})};return}
if(c.dataset.foto==null)return;var l=el('label','campo'),f=el('input');f.type='file';f.accept='image/*';f.multiple=true;l.append(i,' '+t,f);c.replaceWith(l);
f.onchange=function(){var n=f.files.length;l.childNodes[1].nodeValue=n?(n===1?' 1 fotografia junta':' '+n+' fotografias juntas'):' '+t}});
var ok=q('.btn.p',fo),fe=el('div','feito'),ac=q('[data-aceita]',ch),no=q('[role=status]',ch),n0=no.textContent,fase=0,b2=el('button',ok.className,ok.textContent);b2.type='button';fe.hidden=true;fe.setAttribute('role','status');ok.replaceWith(b2);b2.after(fe);
function v(k){if(cv&&fo===ca)return cv.v[k];if(dsel&&gr[k]&&gr[k].dataset.dias!=null)return W[dsel.getDay()]+' '+dsel.getDate()+' '+M[dsel.getMonth()];var b=gr[k]&&q('.on',gr[k]);return b?b.textContent:''}
function pinta(){qa('[data-m]',ch).forEach(function(x){x.textContent=x.dataset.m.replace(/\{(\d)\}/g,function(_,k){return v(+k)})})}
function volta(){fe.hidden=true;fase=0;ac.textContent='Aceitar';ac.disabled=false;no.textContent=n0}
function cal(){var c=F.cal,a,z,h=null,b=el('a','bt2','Juntar ao calendário'),o=el('div','evc'),x=el('span');if(c[0]==='estadia'){a=cv.a;z=cv.b;noCal(b,c[2]+' em '+F.nome,a,z,true)}
else{a=dsel?new Date(+dsel):doTexto(v(c[0]));if(!a)return '';h=/(\d+)h(\d*)/.exec(v(c[1]));if(h){a.setHours(+h[1],+h[2]||0);noCal(b,c[2]+', '+F.nome,a,new Date(+a+36e5))}else noCal(b,c[2]+', '+F.nome,a,new Date(a.getFullYear(),a.getMonth(),a.getDate()+1),true)}
x.append(el('b','',c[2]),el('small','',h?'às '+h[0]:cv&&fo===ca?cv.v[0]+', até '+cv.b.getDate()+' '+M[cv.b.getMonth()]:F.nome));o.append(quadro(a),x,b);return o}
function mostra(){fe.replaceChildren();fe.append(el('b','',fase&&F.sim?F.sim:F.ok));
if(F.fases){var o=el('ol','fases');F.fases.forEach(function(t,k){var l=el('li',k<=fase?'on':'',t);if(k===fase)l.setAttribute('aria-current','step');o.append(l)});fe.append(o)}
if(F.cal)fe.append(cal());fe.append(el('span','nota','É assim que o cliente vê. Neste esboço, nada foi enviado.'));fe.hidden=false}
b2.onclick=function(){volta();mostra()};
ac.onclick=function(){var u=F.fases?F.fases.length-1:1;if(fase<u)fase++;mostra();no.textContent=F.fases?'O cliente vê agora: '+F.fases[fase]+'.':'O cliente recebe a confirmação.';ac.disabled=fase>=u;ac.textContent=ac.disabled?(F.fases?F.fases[u]:'Aceite'):'Passar a: '+F.fases[fase+1]};
q('[data-responde]',ch).onclick=function(){no.textContent='No site, abre a conversa com o cliente.'};pinta();if(cv&&fo===ca){b2.disabled=false;cv.muda=function(){volta();pinta()}}}
// aviso em destaque, do lado do dono
var pu=q('#publicar');if(pu){var pi=q('input',pu),pf=q('.feito',pu),ds=q('#destaque');function pub(){var t=pi.value.trim();if(!t){pi.focus();return}q('b',ds).textContent=t;q('p',ds).textContent='Publicado agora mesmo.';ds.classList.remove('novo');pf.replaceChildren(el('b','','O aviso já está no topo da página.'));
var l=el('a','bt2','Ver o aviso');l.href='#destaque';l.onclick=function(){ds.classList.add('novo')};pf.append(l);pf.hidden=false}q('button',pu).onclick=pub;pi.onkeydown=function(x){if(x.key==='Enter')pub()}}
// ouvir a página
var ov=q('.ouve'),sy=window.speechSynthesis;if(ov&&sy&&window.SpeechSynthesisUtterance){ov.hidden=false;var vez=0,le=false;function cala(){vez++;sy.cancel();le=false;lbl(ov,false)}
ov.onclick=function(){if(le)return cala();sy.cancel();le=true;lbl(ov,true);var eu=++vez,vo=sy.getVoices(),z=vo.filter(function(x){return /^pt[-_]PT/i.test(x.lang)})[0]||vo.filter(function(x){return /^pt/i.test(x.lang)})[0];
var ts=qa('main h1,main .hero p,main .dst b,main .dst p,main h2,main .card .ct,main a.form,main .lista li>span:first-child,main .evs li>span:nth-child(2),main .lead,main .info span').filter(function(x){return !x.closest('#publicar,#instalar,#dia,.chega')}).map(function(x){return [].map.call(x.children.length?x.children:[x],function(y){return y.textContent.trim()}).filter(Boolean).join('. ')});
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
