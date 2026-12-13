# Gerador de demos Postigo Digital: python3 gerar.py dados.json pasta
import json,sys,html
d=json.load(open(sys.argv[1],encoding='utf-8')); out=sys.argv[2]
e=html.escape
c=d.get("cor","#1F3A2B"); a=d.get("acento","#B8323F")
units="".join(f'''<div class="u"><div class="foto" style="background-image:url('{u["img"]}')"></div><div class="ut"><b>{e(u["nome"])}</b><span>{e(u["desc"])}</span></div></div>''' for u in d["unidades"])
chips="".join(f"<li>{e(x)}</li>" for x in d["destaques"])
topo_promo=f'<a class="faixa" href="#reservar">{e(d["promo"])} →</a>' if d.get("promo") else ""
extra=f'<div class="cupao">{e(d["promo"])}</div>' if d.get("promo") else ""

import datetime,random,re as _re
_hoje=datetime.date.today(); _m=(_hoje.replace(day=1)+datetime.timedelta(days=32)).replace(day=1)
_MESES=["janeiro","fevereiro","março","abril","maio","junho","julho","agosto","setembro","outubro","novembro","dezembro"]
_rnd=random.Random(d["nome"]); _dias=((_m.replace(day=28)+datetime.timedelta(days=4)).replace(day=1)-_m).days
_ocup=set()
for _ in range(4):
    _i=_rnd.randint(1,_dias-3); _ocup.update(range(_i,_i+_rnd.randint(2,4)))
_ini=next(x for x in range(9,_dias-4) if not set(range(x,x+4))&_ocup)
_sel=set(range(_ini,_ini+4))
_cells="".join('<i></i>' for _ in range(_m.weekday()))
for _d in range(1,_dias+1):
    _cl="o" if _d in _ocup else ("s" if _d in _sel else "")
    if _d==_ini: _cl+=" a"
    if _d==_ini+3: _cl+=" b"
    _cells+=f'<span class="{_cl.strip()}">{_d}</span>'
_num=_re.sub(r"[^0-9]","",d.get("preco",""))
_tot=f'{int(_num)*3} €' if _num else ""
calendario=f'''<div class="cal s"><div class="calh"><b>Disponibilidade</b><span>{_MESES[_m.month-1]} {_m.year}</span></div>
<div class="sem"><i>S</i><i>T</i><i>Q</i><i>Q</i><i>S</i><i>S</i><i>D</i></div><div class="dias">{_cells}</div>
<div class="leg"><span><em class="l1"></em>livre</span><span><em class="l2"></em>ocupado</span><span><em class="l3"></em>a sua estadia</span></div>
<div class="pedido"><div><small>Chegada</small><b>{_ini} {_MESES[_m.month-1][:3]}</b></div><div><small>Saída</small><b>{_ini+3} {_MESES[_m.month-1][:3]}</b></div><div><small>Hóspedes</small><b>2</b></div></div>
{f'<div class="tot"><span>3 noites</span><b>{_tot}</b></div>' if _tot else ''}
<a class="btn p" href="#">Pedir reserva</a><div class="nota" style="margin-top:8px">Calendário sincronizado com o Booking e o Airbnb. O pedido chega ao vosso email, sem comissões. Datas e preço ilustrativos.</div></div>'''

# Selos de avaliações (opcional): "avaliacoes": [{"fonte":"Google","nota":"4,9","total":"57"}]. Só com números reais, vistos na ficha.
_sel_items="".join(f'<span class="selo"><em>★</em><b>{e(str(x["nota"]))}</b><span>{e(x["fonte"])}{(" · "+e(str(x["total"]))+" avaliações") if x.get("total") else ""}</span></span>' for x in d.get("avaliacoes",[]))
_sel_css='.selos{display:flex;flex-wrap:wrap;gap:8px;margin-top:16px}.selo{display:inline-flex;align-items:center;gap:6px;background:rgba(255,255,255,.14);border:1px solid rgba(255,255,255,.35);border-radius:99px;padding:6px 12px;font-size:13.5px;color:#fff;backdrop-filter:blur(4px)}.selo em{font-style:normal;color:#F2C14E}.selo b{font-size:15px}.selo span{opacity:.9}'
selos=f'<style>{_sel_css}</style><div class="selos s">{_sel_items}</div>' if _sel_items else ""
page=f'''<!DOCTYPE html><html lang="pt"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><meta name="robots" content="noindex,nofollow"><meta name="color-scheme" content="only light">
<title>{e(d["nome"])} · Esboço · Postigo Digital</title><style>
:root{{color-scheme:only light;--c:{c};--a:{a};--papel:#FBF8F2;--creme:#F4EEE3;--tinta:#22261F;--suave:#6B6F62}}
*{{box-sizing:border-box;margin:0;padding:0}}html{{scroll-behavior:smooth}}
body{{font-family:Georgia,serif;background:var(--papel);color:var(--tinta);line-height:1.55;padding-bottom:100px}}
.s{{font-family:-apple-system,"Segoe UI",Roboto,Helvetica,Arial,sans-serif}}
.aviso{{background:#E9B25A;color:#1E3227;font:12px/1.4 -apple-system,Roboto,sans-serif;text-align:center;padding:7px 12px}}.aviso b{{color:#1E3227}}
header{{position:sticky;top:0;z-index:5;background:rgba(251,248,242,.95);border-bottom:1px solid #e7e0d3;display:flex;align-items:center;justify-content:space-between;padding:14px 18px}}
.marca{{font-size:clamp(17px,5.2vw,23px);color:var(--c);text-decoration:none;white-space:nowrap;overflow:hidden;text-overflow:ellipsis;min-width:0;margin-right:10px}}.lang{{white-space:nowrap;font:600 14px -apple-system,Roboto,sans-serif;color:var(--c)}}.hb{{font:600 14px -apple-system,Roboto,sans-serif;color:#fff;background:var(--c);border-radius:99px;padding:9px 16px;text-decoration:none;white-space:nowrap}}.hd{{display:flex;align-items:center;gap:10px;flex-shrink:0}}
.hero{{min-height:560px;color:#fff;padding:60px 22px 40px;display:flex;flex-direction:column;justify-content:flex-end;background:linear-gradient(180deg,rgba(0,0,0,.15) 0,rgba(0,0,0,.55) 55%,rgba(0,0,0,.82) 100%),url('{d["hero"]}') center/cover,var(--c)}}
.k{{font:600 11px -apple-system,Roboto,sans-serif;letter-spacing:.18em;text-transform:uppercase;opacity:.9}}
.hero h1{{font-weight:400;font-size:38px;line-height:1.08;margin:12px 0}}.hero p{{font-size:17px;opacity:.92;max-width:34ch}}
.ctas{{display:grid;gap:10px;margin-top:24px}}
.btn{{display:flex;justify-content:center;align-items:center;text-decoration:none;font:600 16px -apple-system,Roboto,sans-serif;padding:15px;border-radius:12px}}
.p{{background:var(--a);color:#fff}}.o{{border:1.5px solid rgba(255,255,255,.6);color:#fff}}
section{{padding:42px 22px}}h2{{font-weight:400;font-size:29px;color:var(--c);margin:6px 0 16px;line-height:1.15}}
.u{{background:#fff;border:1px solid #ebe3d4;border-radius:16px;overflow:hidden;margin-bottom:14px}}
.u .foto{{aspect-ratio:16/10;background:var(--creme) center/cover}}.ut{{padding:14px 16px;font:15px -apple-system,Roboto,sans-serif}}.ut b{{display:block;font:400 20px Georgia,serif;color:var(--c)}}.ut span{{color:var(--suave)}}
.preco{{background:var(--creme);border-radius:16px;padding:18px;margin:6px 0 16px}}.preco b{{font-size:30px;font-weight:400;color:var(--c)}}
.nota{{font:12px -apple-system,Roboto,sans-serif;color:var(--suave)}}
ul.ch{{list-style:none;display:grid;grid-template-columns:1fr 1fr;gap:8px;font:14px -apple-system,Roboto,sans-serif}}ul.ch li{{background:var(--creme);border-radius:10px;padding:10px}}
.faixa{{display:block;position:sticky;top:61px;z-index:4;background:var(--a);color:#fff;text-align:center;font:600 13.5px -apple-system,Roboto,sans-serif;padding:9px 14px;text-decoration:none}}.cupao{{margin-top:14px;border:2px dashed var(--a);border-radius:12px;padding:12px;text-align:center;font:600 15px -apple-system,Roboto,sans-serif;color:var(--a)}}
.xt{{display:grid;gap:10px}}.xt div{{background:#fff;border:1px solid #ebe3d4;border-radius:14px;padding:14px 16px;font:15px -apple-system,Roboto,sans-serif}}.xt b{{display:block;font:400 19px Georgia,serif;color:var(--c)}}.min{{display:grid;grid-template-columns:repeat(2,1fr);gap:8px}}.min div{{border-radius:14px;padding:16px 12px;color:#fff;font:400 18px Georgia,serif;text-align:center}}.dir{{background:var(--c);color:#fff}}.dir h2{{color:#fff}}.dir p{{opacity:.88;margin-bottom:10px}}
.cal{{background:#fff;border:1px solid #ebe3d4;border-radius:16px;padding:16px;margin:4px 0 6px}}.calh{{display:flex;justify-content:space-between;align-items:baseline;margin-bottom:10px}}.calh b{{font:400 19px Georgia,serif;color:var(--c)}}.calh span{{font-size:14px;color:var(--suave);text-transform:capitalize}}
.sem,.dias{{display:grid;grid-template-columns:repeat(7,1fr);gap:4px;text-align:center}}.sem i{{font:600 11px -apple-system,Roboto,sans-serif;color:var(--suave);font-style:normal;padding:2px 0}}
.dias span{{font-size:14px;padding:8px 0;border-radius:8px;background:var(--creme)}}.dias span.o{{background:#e9e4da;color:#b3ad9f;text-decoration:line-through}}.dias span.s{{background:var(--a);color:#fff;font-weight:600;border-radius:0}}.dias span.s.a{{border-radius:8px 0 0 8px}}.dias span.s.b{{border-radius:0 8px 8px 0}}
.leg{{display:flex;gap:14px;flex-wrap:wrap;font-size:12px;color:var(--suave);margin:10px 0 12px}}.leg em{{display:inline-block;width:10px;height:10px;border-radius:3px;margin-right:5px;vertical-align:-1px}}.l1{{background:var(--creme)}}.l2{{background:#e9e4da}}.l3{{background:var(--a)}}
.pedido{{display:grid;grid-template-columns:1fr 1fr 1fr;gap:8px;margin-bottom:10px}}.pedido div{{border:1px solid #e3dbcc;border-radius:10px;padding:8px 10px}}.pedido small{{display:block;font-size:11px;color:var(--suave)}}.pedido b{{font-size:15px}}
.tot{{display:flex;justify-content:space-between;align-items:baseline;border-top:1px dashed #e3dbcc;padding:10px 2px;margin-bottom:6px;font-size:14px}}.tot b{{font:400 22px Georgia,serif;color:var(--c)}}
footer{{padding:28px 22px;font:13px -apple-system,Roboto,sans-serif;color:var(--suave);text-align:center}}
.barra{{position:fixed;left:0;right:0;bottom:0;display:grid;grid-template-columns:1fr 1fr;gap:10px;padding:10px 18px 24px;background:rgba(251,248,242,.98);border-top:1px solid #e3dbcc;transform:translateY(110%);transition:transform .25s}}.barra.on{{transform:none}}
.barra .btn{{padding:13px 8px;font-size:15px}}.barra .w{{border:1.5px solid var(--c);color:var(--c)}}
@media(min-width:760px){{body{{max-width:760px;margin:0 auto}}}}
</style></head><body>
<div class="aviso"><b>Esboço de demonstração</b> preparado pela <a href="https://postigodigital.pt/" style="color:inherit">Postigo Digital</a> para {e(d["nome"])} · não é o site oficial{" · imagens ilustrativas" if d.get("fotos_ilustrativas") else ""} · <b>tudo ajustável ao vosso gosto</b></div>
<header><a class="marca" href="#">{e(d.get("marca",d["nome"]))}</a><span class="hd"><span class="lang">PT · EN</span><a class="hb" href="#reservar">Reservar</a></span></header>{topo_promo}
<div class="hero"><div class="k">{e(d["kicker"])}</div><h1>{e(d["titulo"])}</h1><p>{e(d["sub"])}</p>{selos}
<div class="ctas"><a class="btn p" href="#reservar">Ver datas e reservar →</a><a class="btn o" href="#">Falar por WhatsApp</a></div></div>
<section id="reservar"><div class="k" style="color:var(--a)">{e(d["k_unid"])}</div><h2>{e(d["t_unid"])}</h2>{units}
<div class="preco"><span class="s" style="font-size:14px">desde </span><b>{e(d["preco"])}</b><span class="s" style="font-size:14px"> /noite</span><div class="nota">* Preço ilustrativo, só para o esboço.</div></div>
{calendario}{extra}</section>
{d.get("extra","")}<section style="padding-top:0"><div class="k" style="color:var(--a)">Porquê ficar aqui</div><h2>{e(d["t_dest"])}</h2><ul class="ch">{chips}</ul></section>
<section class="dir"><h2>Reserve diretamente connosco</h2><p>Melhor preço, sem intermediários e resposta direta de quem vos recebe.</p><p class="s" style="font-size:14px">WhatsApp · Email · Calendário online</p></section><section style="padding:26px 22px;text-align:center"><p class="nota" style="font-size:13px">Este esboço é só um ponto de partida: cores, textos, secções e fotografias escolhem-se convosco, ao vosso gosto.</p></section>
<footer>{e(d["nome"])} · {e(d["local"])}<br><span style="font-size:12px">Esboço preparado pela Postigo Digital · postigodigital.pt</span></footer>
<div class="barra"><a class="btn p" href="#reservar">Reservar</a><a class="btn w" href="#">WhatsApp</a></div><script>(function(){{var b=document.querySelector('.barra'),c=document.querySelector('.hero .ctas')||document.querySelector('.hero');if(!b)return;if(!c||!('IntersectionObserver' in window)){{b.classList.add('on');return}}new IntersectionObserver(function(x){{b.classList.toggle('on',!x[0].isIntersecting)}}).observe(c)}})()</script>
<!-- Cloudflare Web Analytics --><script type='module' src='https://static.cloudflareinsights.com/beacon.min.js' data-cf-beacon='{{"token": "a3b89414fee64e46a75b1ccb7246c2ec"}}'></script><!-- End Cloudflare Web Analytics --></body></html>'''
import os; os.makedirs(out,exist_ok=True); open(os.path.join(out,"index.html"),"w",encoding="utf-8").write(page); print("ok",out)
