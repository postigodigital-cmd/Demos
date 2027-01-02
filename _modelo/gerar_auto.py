# Gerador automático de esboços com os 10 modelos (2 por tipo), a partir do mesmo JSON dos geradores atuais.
# Uso: python3 _modelo/gerar_auto.py _modelo/<slug>.json <pasta_saida> [--modelo <id>]
#
# Campos opcionais no JSON:
#   "tipo":   alojamentos | restauracao | comercio | empresas | instituicoes   (se faltar: "unidades" => alojamentos; senão comercio)
#   "modelo": id de um dos 10 modelos (refugio, luminosa, balcao, mesa, loja, estudio, obra, tecnico, junta, associacao) para forçar;
#             "empresa" (modelo_empresa.py) é o modelo das pequenas empresas, com página própria;
#             "freguesia" (modelo_freguesia.py) é o modelo das juntas e escolhe-se sozinho; "junta" é o antigo, só para esboços já feitos
# Sem "modelo", os modelos do tipo ALTERNAM (decisão do Francisco, 16/12): um prospeto novo recebe o modelo do tipo que foi
# menos usado até agora (empate: decide o nome). O registo fica em _modelo/modelos-usados.json (slug -> modelo), por isso
# gerar outra vez o mesmo slug dá sempre o mesmo modelo.
# Os esboços já enviados não se regeneram: continuam a usar gerar.py / gerar_local.py.
import json, sys, os, hashlib, html, datetime
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import gerar_modelos as G
import extras as X
from extras import chega
e = html.escape

POR_TIPO = {"alojamentos": ["refugio", "luminosa"], "restauracao": ["balcao", "mesa"], "comercio": ["loja", "estudio"],
            "empresas": ["empresa", "obra", "tecnico"], "instituicoes": ["associacao"]}  # as juntas levam sempre o modelo "freguesia" (e_junta)
# As visitas da Postigo não contam: abrir uma vez qualquer esboço com ?nos=1 marca esse navegador (?nos=0 desmarca).
BEACON = """<!-- Cloudflare Web Analytics --><script>(function(){var n;try{var q=/[?&]nos=([01])/.exec(location.search);if(q)q[1]==='1'?localStorage.setItem('pd_nos','1'):localStorage.removeItem('pd_nos');n=localStorage.getItem('pd_nos')}catch(x){}if(!n)document.write("<script type='module' src='https://static.cloudflareinsights.com/beacon.min.js' data-cf-beacon='{\\"token\\": \\"a3b89414fee64e46a75b1ccb7246c2ec\\"}'><\\/script>")})()</script><!-- End Cloudflare Web Analytics -->"""

REGISTO = os.path.join(os.path.dirname(os.path.abspath(__file__)), "modelos-usados.json")

def registo():
    try:
        return json.load(open(REGISTO, encoding="utf-8"))
    except FileNotFoundError:
        return {}

def e_junta(d):
    n = f'{d["nome"]} {d.get("marca", "")}'.lower()
    return d.get("tipo") == "instituicoes" and ("freguesia" in n or n.startswith("junta "))

def escolher_id(d, forcado=None, slug=None):
    reg = registo()
    mid = forcado or d.get("modelo") or (reg.get(slug) if slug else None)
    if not mid:
        tipo = d.get("tipo") or ("alojamentos" if "unidades" in d else "comercio")
        ids = POR_TIPO[tipo]
        usos = [sum(1 for v in reg.values() if v == x) for x in ids]
        ids = [x for x, u in zip(ids, usos) if u == min(usos)]
        mid = ids[int(hashlib.md5(d["nome"].encode("utf-8")).hexdigest(), 16) % len(ids)]
    return mid

def escolher(d, forcado=None, slug=None):
    mid = escolher_id(d, forcado, slug)
    return next(m for m in G.MODELOS if m["id"] == mid)

def _lum(c):
    r, g, b = (int(c[i:i + 2], 16) / 255 for i in (1, 3, 5))
    f = lambda x: x / 12.92 if x <= .03928 else ((x + .055) / 1.055) ** 2.4
    return .2126 * f(r) + .7152 * f(g) + .0722 * f(b)

def contraste(c, alvo=4.6):
    r, g, b = (int(c[i:i + 2], 16) for i in (1, 3, 5))
    while 1.05 / (_lum("#%02X%02X%02X" % (r, g, b)) + .05) < alvo:
        r, g, b = int(r * .94), int(g * .94), int(b * .94)
    return "#%02X%02X%02X" % (r, g, b)

def aclarar(c, fundo, alvo=4.6):
    """Aclara o acento até se ler sobre um fundo escuro (etiquetas do herói e do orçamento, modelo Mesa)."""
    r, g, b = (int(c[i:i + 2], 16) for i in (1, 3, 5)); f = _lum(fundo) + .05
    while (_lum("#%02X%02X%02X" % (r, g, b)) + .05) / f < alvo and min(r, g, b) < 250:
        r, g, b = (min(255, int(x + (255 - x) * .08) + 1) for x in (r, g, b))
    return "#%02X%02X%02X" % (r, g, b)

def proximos_dias(n=4):  # usado também por modelo_freguesia.py
    x = datetime.date.today() + datetime.timedelta(days=1); out = []
    while len(out) < n:
        if x.weekday() < 6: out.append(x)
        x += datetime.timedelta(days=1)
    return out

def chips(itens, on=0, x=(), dias=False):  # dias: a página acerta sozinha os dias quando é aberta mais tarde
    return f'<div class="chips"{" data-dias" if dias else ""}>' + "".join(f'<span class="{"on" if i == on else ("x" if i in x else "")}">{e(t)}</span>' for i, t in enumerate(itens)) + '</div>'

def cartoes(m, itens, com_foto):
    out = ""
    for k, (nome, desc, tem_img) in enumerate(itens):
        foto = f'<div class="foto" style="background-image:url({G.img(m, k + 1)})"></div>' if (com_foto and tem_img) else ""
        out += f'<div class="card rv">{foto}<div class="ct"><b>{e(nome)}</b><span>{e(desc)}</span></div></div>'
    return '<div class="grid">' + out + '</div>'

def montar(d, m0):
    m = dict(m0)
    if d.get("cor") or d.get("acento"):  # cores do cliente (DESIGN.md §3); acento escurecido até contraste >= 4.5 com branco
        v = dict(m0["vars"])
        escuro = _lum(v["bg"]) < .1  # modelo Mesa: fundo preto, por isso títulos e nome ficam claros
        if d.get("cor") and not escuro: v["h"] = v["hc"] = d["cor"]
        if d.get("acento"): v["a"] = contraste(d["acento"]); v["a2"] = contraste(d["acento"], 5.5); v["bt"] = "#fff"  # a2: etiquetas pequenas sobre creme
        if d.get("acento") and escuro: v["a2"] = aclarar(v["a"], v["bg"])
        elif d.get("acento"): v["ae"] = aclarar(v["a"], v["h"])
        m["vars"] = v
    itens_raw = d.get("unidades") or d.get("servicos") or []
    itens = [(x["nome"], x.get("desc", ""), bool(x.get("img"))) for x in itens_raw]
    imgs = [d["hero"]] + [x["img"] for x in itens_raw if x.get("img")]
    while len(imgs) < 4: imgs += imgs
    m["imgs"] = imgs
    m["nome"] = d.get("marca") or d["nome"]; m["local"] = d.get("local", "")
    m["kicker"] = d.get("kicker", m["kicker"]); m["titulo"] = d.get("titulo", m["titulo"]); m["sub"] = d.get("sub", m["sub"])
    if d.get("cta1"): m["cta"] = d["cta1"]
    if d.get("cta_curto"): m["cta_curto"] = d["cta_curto"]  # botão do cabeçalho e da barra
    ilus = " · imagens ilustrativas" if d.get("fotos_ilustrativas") else ""
    m["aviso_html"] = f'<b>Esboço de demonstração</b> preparado pela <a href="https://postigodigital.pt/" style="color:inherit">Postigo Digital</a> para {e(d["nome"])} · não é o site oficial{ilus} · <b>tudo ajustável ao vosso gosto</b>'
    m["titulo_pag"] = "Esboço"; m["rodape"] = "Esboço preparado pela Postigo Digital · postigodigital.pt"; m["beacon"] = BEACON
    if d.get("creditos"):  # fotografias CC BY / BY-SA: autor e licença no rodapé
        lk = lambda u, t: f'<a href="{e(u)}" style="color:inherit" rel="noopener">{e(t)}</a>'
        m["rodape"] += '<br><span style="overflow-wrap:anywhere">Fotografias (recortadas ou reduzidas), Wikimedia Commons: ' + "; ".join(f'{lk(c["foto"], c["autor"])} ({lk(c["url"], c["licenca"])})' for c in d["creditos"]) + '</span>'
    sel = "".join(f'<span class="selo"><em>★</em><b>{e(str(a["nota"]))}</b><span>{e(a["fonte"])}{(" · " + e(str(a["total"])) + " avaliações") if a.get("total") else ""}</span></span>' for a in d.get("avaliacoes", []))
    m["selos"] = f'<div class="selos">{sel}</div>' if sel else ""
    for k in ("anima", "etiqueta", "hero_pos", "destaque", "foto_topo", "logo"): m.pop(k, None)  # os do modelo são do negócio fictício
    for k in ("anima", "etiqueta", "hero_pos", "destaque", "logo"):
        if k in d: m[k] = d[k]
    if m["id"] == "associacao" and "destaque" not in d and (d.get("inscricao") or d.get("tipo", "instituicoes") != "instituicoes"):
        m["destaque"] = False  # o exemplo fala de ensaios: não serve a visitas, passeios ou ginásios
    info = []
    if d.get("morada") or d.get("local"): info.append(("pin", d.get("morada") or d["local"]))
    linhas = d.get("horario", []); fone = [h for h in linhas if h.startswith("Telefone")]
    info += [("rel", h) for h in linhas if h not in fone] + [("tel", h) for h in fone]
    info.append(("msg", "WhatsApp") if fone else ("tel", "WhatsApp e telefone"))
    m["info"] = info[:5]
    tel = d.get("telefone") or (fone[0].split(":", 1)[-1].strip() if fone else "")
    m["contacto"] = {"tel": tel if sum(c.isdigit() for c in tel) == 9 else "", "morada": d.get("morada", "")}
    return m, itens

def gostou(marca, slug, frase="Adaptamos às vossas fotografias, sem custo. Só avança se gostar."):
    """26/12: único botão do esboço que funciona. Abre o WhatsApp da Postigo com o nome do negócio e a referência E-<slug>.
    Tem as cores da Postigo, para não se confundir com os botões ilustrativos do negócio."""
    from urllib.parse import quote
    txt = quote(f"Olá! Vi o esboço de site “{marca}” e gostava de saber mais. (ref. E-{slug})")
    return (f'<section id="gostou" style="background:#22392D;color:#FBF8F0;text-align:center;padding:34px 22px">'
            f'<div style="font:600 24px/1.25 Georgia,serif;color:#FBF8F0">Gostou do esboço?</div>'
            f'<p style="font:16px/1.5 system-ui,sans-serif;color:#E4E6DB;margin:8px auto 18px;max-width:30em">{e(frase)}</p>'
            f'<a href="https://wa.me/351923225607?text={txt}" target="_blank" rel="noopener" style="display:inline-block;background:#E9B15B;color:#22261F;font:600 16px system-ui,sans-serif;text-decoration:none;padding:14px 22px;border-radius:12px">Falar com a Postigo Digital</a></section>')

def corpo(m, d, itens):
    i = m["id"]; nomes = [n for n, _, _ in itens]
    dest = f'<div class="chips" style="margin-top:14px">' + "".join(f"<span>{e(x)}</span>" for x in d.get("destaques", [])) + "</div>" if d.get("destaques") else ""
    promo = f'<section class="rv" style="padding-top:0"><div class="form" style="text-align:center;border:2px dashed var(--a);font-weight:600;color:var(--a2)">{e(d["promo"])}</div></section>' if d.get("promo") else ""
    t_serv = d.get("t_serv") or d.get("t_unid") or "O que fazemos"
    k_serv = d.get("k_serv") or d.get("k_unid") or "Serviços"
    ilu = '<div class="nota" style="margin-top:8px">Formulário ilustrativo, só para o esboço.</div>'
    dchips = X.dias()
    loc = d.get("local") or m.get("local") or ""; n0 = nomes[0] if nomes else ""
    if i in ("refugio", "luminosa"):
        cal, est = X.calendario(d["nome"])
        preco = f'<div class="card" style="padding:14px 16px;margin-bottom:14px"><span class="nota">desde </span><b style="font:var(--fw) 26px var(--ft);color:var(--h)">{e(d["preco"])}</b><span class="nota"> /noite · preço ilustrativo</span></div>' if d.get("preco") else ""
        return f'''<section id="casa" class="rv"><div class="k">{e(k_serv)}</div><h2>{e(t_serv)}</h2>{cartoes(m, itens, True)}{dest}</section>
<section id="reservar" class="rv" style="background:var(--c2)"><div class="k">Reservar</div><h2>Escolha as datas.</h2>{preco}<div class="duo">{cal}{chega("Novo pedido de reserva", "Ana Martins · {0}", "{1} · 2 adultos · sem comissões de plataformas", "a reserva", est)}</div></section>{promo}
<section id="perto" class="rv" style="padding-top:0"><div class="foto" style="border-radius:var(--r);background-image:url({G.img(m, 0)})"></div><p class="lead" style="margin-top:12px">{e(d.get("t_dest", "Reserve diretamente connosco, sem comissões."))}</p></section>'''
    if i == "balcao":
        return f'''<section id="menu" class="rv"><div class="k">{e(k_serv)}</div><h2>{e(t_serv)}</h2>{cartoes(m, itens, True)}{dest}</section>{promo}
<section id="encomendar" class="rv" style="background:var(--c2)"><div class="k">Encomendas</div><h2>{e(d.get("t_dest", "Encomende e levante à hora certa."))}</h2><div class="duo"><div class="form"><div class="lbl">1 · O que quer</div>{chips(nomes[:4])}<div class="lbl">2 · Quando levanta</div>{chips(dchips, 1, dias=True)}<div class="lbl">3 · A que horas</div>{chips(["9h00", "10h00", "11h00", "12h00", "15h00", "16h00", "17h00", "18h00"], 2)}<div class="campo">Nome e telemóvel</div><a class="btn p" href="#">Enviar encomenda</a><div class="nota">Confirmamos por WhatsApp. Formulário ilustrativo, só para o esboço.</div></div>{chega("Nova encomenda", "Rita Costa · {0}", "Levanta {1} às {2} · telemóvel incluído", "a encomenda", (n0, dchips[1], "11h00"))}</div></section>'''
    if i == "mesa":
        lista = "".join(f'<li><span><b>{e(n)}</b><small>{e(ds)}</small></span></li>' for n, ds, _ in itens)
        return f'''<section id="menu" class="rv"><div class="k">{e(k_serv)}</div><h2>{e(t_serv)}</h2><ul class="lista">{lista}</ul>{dest}</section>{promo}
<section id="reservar" class="rv" style="background:var(--c2)"><div class="k">Reservar</div><h2>A sua mesa, em 30 segundos.</h2><div class="duo"><div class="form"><div class="lbl">Dia</div>{chips(dchips, 1, dias=True)}<div class="lbl">Hora</div>{chips(["12h30", "13h00", "13h30", "14h00", "19h30", "20h00", "20h30", "21h00"], 6)}<div class="lbl">Pessoas</div>{chips(["2", "4", "6", "8+"], 1)}<a class="btn p" href="#">Confirmar reserva</a>{ilu}</div>{chega("Nova reserva de mesa", "João Silva · {2} pessoas", "{0} · {1}", "a reserva", (dchips[1], "20h30", "4"))}</div></section>
<section id="sala" class="rv"><div class="foto" style="border-radius:var(--r);background-image:url({G.img(m, 1)})"></div></section>'''
    if i == "loja":
        g = "".join(f'<div class="card rv">' + (f'<div class="foto" style="aspect-ratio:1;background-image:url({G.img(m, k + 1)})"></div>' if tem else "") + f'<div class="ct" style="padding:10px 12px"><b style="font:600 15px system-ui">{e(n)}</b><span style="font-size:14px">{e(ds)}</span></div></div>' for k, (n, ds, tem) in enumerate(itens))
        return f'''<section id="produtos" class="rv"><div class="k">{e(k_serv)}</div><h2>{e(t_serv)}</h2><div class="grid g2" style="grid-template-columns:1fr 1fr;gap:10px">{g}</div>{dest}
<div class="duo" style="margin-top:22px"><div class="form" id="encomendar"><div class="lbl">O que procura</div>{chips(nomes[:4])}<div class="lbl">Entrega</div>{chips(["Levantar na loja", "Combinar a entrega"])}<a class="btn p" href="#">Encomendar</a>{ilu}</div>{chega("Nova mensagem pelo site", "Marta Reis · {0}", d.get("msg_chega") or "{1}", "a encomenda", (n0, "Levantar na loja"))}</div></section>{promo}
<section id="oferta" class="rv" style="background:var(--h);color:var(--bg)"><div class="k" style="color:#E6D3B3">Encomendas</div><h2 style="color:#fff">{e(d.get("t_dest", "Escolha por WhatsApp."))}</h2><div class="ctas"><a class="btn" style="background:#fff;color:var(--h)" href="#">Falar por WhatsApp</a></div></section>'''
    if i == "estudio":
        lista = "".join(f'<li><span><b>{e(n)}</b><small>{e(ds)}</small></span></li>' for n, ds, _ in itens)
        return f'''<section id="servicos" class="rv"><div class="k">{e(k_serv)}</div><h2>{e(t_serv)}</h2><ul class="lista">{lista}</ul>{dest}</section>{promo}
<section id="marcar" class="rv" style="background:var(--c2)"><div class="k">Marcar</div><h2>Escolha o dia e a hora.</h2><div class="duo"><div class="form"><div class="lbl">Serviço</div>{chips(nomes[:4])}<div class="lbl">Dia</div>{chips(dchips, 1, dias=True)}<div class="lbl">Hora</div>{chips(["10h00", "11h00", "12h00", "14h30", "15h30", "16h30", "17h30", "18h30"], 3)}<a class="btn p" href="#">Pedir marcação</a>{ilu}</div>{chega("Nova marcação", "Sofia Lopes · {0}", "{1} · {2}", "a marcação", (n0, dchips[1], "14h30"))}</div></section>
<section id="estudio" class="rv"><div class="foto" style="border-radius:var(--r);background-image:url({G.img(m, 1)})"></div></section>'''
    if i == "obra":
        return f'''<section id="servicos" class="rv"><div class="k">{e(k_serv)}</div><h2>{e(t_serv)}</h2>{chips(nomes, -1)}</section>
<section id="obras" class="rv" style="padding-top:0"><div class="k">Trabalhos</div><h2>O que fazemos.</h2>{cartoes(m, itens, True)}{dest}</section>{promo}
<section id="orcamento" class="rv" style="background:var(--h);color:#fff"><div class="k" style="color:var(--ae,var(--a))">Orçamento</div><h2 style="color:#fff">Conte-nos o trabalho.</h2><div class="duo"><div class="form" style="background:#fff;color:var(--tx)"><div class="lbl">Tipo de trabalho</div>{chips(nomes[:3])}<div class="campo alto">Descreva o trabalho e a localidade</div><div class="campo" data-foto>{G.ico("cam")} Juntar fotografias</div><a class="btn p" href="#">Pedir orçamento</a>{ilu}</div>{chega("Novo pedido de orçamento", "Pedro Alves · {0}", (loc + " · " if loc else "") + "2 fotografias juntas", "o pedido", (n0,))}</div></section>'''
    if i == "tecnico":
        icos = d.get("icos") or ["alerta", "doc", "ok", "pessoas"]  # "icos" no JSON: nomes de gerar_modelos.ICO
        # "passos" e "pedido" no JSON (opcionais) adaptam os textos a serviços sem fotografia, por exemplo contabilidade ou aulas
        passos = "".join(f'<li><span><b>{k + 1} · {e(t)}</b><small>{e(x)}</small></span></li>' for k, (t, x) in enumerate(d.get("passos") or [
            ("Diga-nos o que precisa", "Com uma fotografia, se puder"), ("Combinamos o dia e a hora", "Por WhatsApp ou telefone"),
            ("Orçamento antes de começar", "Só avançamos com o seu acordo")]))
        q = {"lbl": "Fazer um pedido", "campo": "Localidade", "ico": "cam", "anexo": "Fotografia (opcional)", "b": "Enviar pedido",
             "chega": "Novo pedido", "linha2": "", "dono": "o pedido", **d.get("pedido", {})}
        gr = "".join(f'<div class="form" style="padding:14px;gap:6px">{G.ico(icos[k % 4])}<b style="font-size:15.5px">{e(n)}</b><span class="nota">{e(ds)}</span></div>' for k, (n, ds, _) in enumerate(itens))
        return f'''<section id="servicos" class="rv"><div class="k">{e(k_serv)}</div><h2>{e(t_serv)}</h2><div class="grid g2" style="grid-template-columns:1fr 1fr">{gr}</div>{dest}</section>{promo}
<section id="como" class="rv" style="background:var(--c2)"><div class="k">Como funciona</div><h2>Três passos.</h2><ul class="lista">{passos}</ul>
<div class="duo"><div class="form" id="pedido" style="margin-top:18px"><div class="lbl">{e(q["lbl"])}</div>{chips(nomes[:3])}<div class="campo">{e(q["campo"])}</div><div class="campo"{" data-foto" if q["ico"] == "cam" else ""}>{G.ico(q["ico"])} {e(q["anexo"])}</div><a class="btn p" href="#">{e(q["b"])}</a>{ilu}</div>{chega(q["chega"], "Carla Dias · {0}", q["linha2"] or (loc + " · " if loc else "") + "com fotografia", q["dono"], (n0,))}</div></section>'''
    if i == "junta":
        icos = d.get("icos") or ["alerta", "doc", "cal", "pessoas"]
        gr = "".join(f'<a class="form" href="#pedido" style="padding:14px;gap:6px;text-decoration:none">{G.ico(icos[k % 4])}<b style="font-size:15.5px;color:var(--h)">{e(n)}</b><span class="nota">{e(ds)}</span></a>' for k, (n, ds, _) in enumerate(itens))
        return f'''<section id="servicos" class="rv"><div class="k">{e(k_serv)}</div><h2>{e(t_serv)}</h2><div class="grid g2" style="grid-template-columns:1fr 1fr">{gr}</div>{dest}</section>{promo}
<section id="pedido" class="rv" style="background:var(--c2)"><div class="k">Pedido online</div><h2>Em 30 segundos.</h2><div class="duo"><div class="form">{chips(nomes[:4])}<div class="campo" data-loc>{G.ico("pin")} Usar a minha localização</div><div class="campo" data-foto>{G.ico("cam")} Juntar fotografia</div><a class="btn p" href="#">Enviar</a><div class="nota">Recebe um número de pedido e avisamos quando estiver resolvido. Formulário ilustrativo, só para o esboço.</div></div>{chega("Pedido n.º 127", "{0}", "Com localização e fotografia · resposta registada", "o pedido à junta", (n0,))}</div></section>'''
    if i == "associacao":
        # "inscricao" no JSON (opcional) troca os textos do formulário, por exemplo para reservas de visitas
        f = {"k": "Inscrições", "t": "Inscreva-se online.", "lbl": "Atividade", "campo": "Telemóvel ou email", "b": "Enviar inscrição",
             "chega": "Nova inscrição", "linha2": "Contacto por telemóvel", "dono": "a inscrição", **d.get("inscricao", {})}
        # "agenda" no JSON: [[nome, descrição, dia da semana 1-7, "21:00"], ...]; false retira. Sem o campo, exemplos marcados como tal
        evs = d.get("agenda", [] if m.get("destaque") is False else [["Ensaio aberto à comunidade", "Entrada livre", 6, "21:00"], ["Convívio de domingo", "Para sócios e famílias", 7, "15:30"]])
        agenda = f'<section id="agenda" class="rv" style="padding-top:0"><div class="k">Agenda</div><h2>Próximos eventos.</h2>{X.agenda(evs, "" if d.get("agenda") else "Eventos de exemplo.")}</section>' if evs else ""
        return f'''<section id="atividades" class="rv"><div class="k">{e(k_serv)}</div><h2>{e(t_serv)}</h2>{cartoes(m, itens, True)}{dest}</section>{promo}{agenda}
<section id="inscricao" class="rv" style="background:var(--c2)"><div class="k">{e(f["k"])}</div><h2>{e(f["t"])}</h2><div class="duo"><div class="form"><div class="lbl">{e(f["lbl"])}</div>{chips(nomes[:3])}<div class="campo">Nome</div><div class="campo">{e(f["campo"])}</div><a class="btn p" href="#">{e(f["b"])}</a>{ilu}</div>{chega(f["chega"], "Marta Reis · {0}", f["linha2"], f["dono"], (n0,))}</div></section>'''
    raise SystemExit("modelo desconhecido: " + i)

def gerar(d, saida, forcado=None):
    slug = os.path.basename(os.path.normpath(saida))
    if (forcado or d.get("modelo") or registo().get(slug) or ("freguesia" if e_junta(d) else "")) == "freguesia":  # modelo das juntas, com página própria (27/12)
        import modelo_freguesia
        os.makedirs(saida, exist_ok=True)
        open(os.path.join(saida, "index.html"), "w", encoding="utf-8").write(modelo_freguesia.pagina(d, slug, sys.modules[__name__]))
        modelo_freguesia.instalavel(d, saida)
        reg = registo(); reg[slug] = "freguesia"
        json.dump(dict(sorted(reg.items())), open(REGISTO, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
        return "freguesia"
    if escolher_id(d, forcado, slug) == "empresa":  # pequenas empresas, com página própria (29/12)
        import modelo_empresa, modelo_freguesia
        os.makedirs(saida, exist_ok=True)
        open(os.path.join(saida, "index.html"), "w", encoding="utf-8").write(modelo_empresa.pagina(d, slug, sys.modules[__name__]))
        modelo_freguesia.instalavel({**d, "placa": d.get("sigla") or d.get("marca") or d["nome"], "cor": contraste(d.get("cor", "#1F3F5B"), 7)}, saida)
        if d.get("demo"): return "empresa"  # o exemplo de modelos/empresa não conta na alternância
        reg = registo(); reg[slug] = "empresa"
        json.dump(dict(sorted(reg.items())), open(REGISTO, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
        return "empresa"
    m0 = escolher(d, forcado, slug)
    m, itens = montar(d, m0)
    corpo_html = X.por_dia(m, corpo(m, d, itens), d)
    # Menu ☰ (corrigido a 22/12, pendente 115): o nome de cada entrada vem da etiqueta da própria secção do esboço
    # (não do negócio fictício do modelo); secções sem etiqueta (só fotografia) saem do menu. "menu" no JSON força [[id, nome], ...].
    import re
    def etiqueta(a):
        k = re.search(r'<section id="' + a + r'"[^>]*>\s*<div class="k"[^>]*>([^<]+)</div>', corpo_html)
        return html.unescape(k.group(1)).strip() if k else None
    if d.get("menu"):
        m["menu"] = [(a, t) for a, t in d["menu"] if f'id="{a}"' in corpo_html]
    else:
        menu, usados = [], set()
        for a, t in m["menu"]:
            k = etiqueta(a) if f'id="{a}"' in corpo_html else None
            if not k: continue
            if k in usados: k = t  # etiqueta repetida: fica o nome do modelo
            usados.add(k); menu.append((a, k))
        m["menu"] = menu
    pag = G.pagina(m, m0["hero"](m) + corpo_html, m0["hcss"])
    pag = pag.replace("<footer>", gostou(m["nome"], slug, *([d["gostou"]] if d.get("gostou") else [])) + "<footer>", 1)
    os.makedirs(saida, exist_ok=True)
    open(os.path.join(saida, "index.html"), "w", encoding="utf-8").write(pag)
    X.ficheiros(m, saida)
    reg = registo(); reg[slug] = m0["id"]
    json.dump(dict(sorted(reg.items())), open(REGISTO, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    return m0["id"]

if __name__ == "__main__":
    a = sys.argv[1:]; forc = None
    if "--modelo" in a:
        k = a.index("--modelo"); forc = a[k + 1]; del a[k:k + 2]
    d = json.load(open(a[0], encoding="utf-8"))
    print("ok", a[1], "modelo:", gerar(d, a[1], forc))
