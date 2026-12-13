# Gerador de demos para NEGÓCIOS LOCAIS (cafés, lojas, clínicas, ateliers...): python3 gerar_local.py dados.json pasta
import json,sys,html
d=json.load(open(sys.argv[1],encoding='utf-8')); out=sys.argv[2]
e=html.escape
c=d.get("cor","#1F3A2B"); a=d.get("acento","#B8323F")
units="".join((f'''<div class="u"><div class="foto" style="background-image:url('{u["img"]}')"></div>''' if u.get("img") else '<div class="u">')+f'''<div class="ut"><b>{e(u["nome"])}</b><span>{e(u["desc"])}</span></div></div>''' for u in d["servicos"])
hor="".join(f"<li>{e(x)}</li>" for x in d.get("horario",[]))
lang=e(d.get("linguas","PT · EN"))
chips="".join(f"<li>{e(x)}</li>" for x in d["destaques"])
extra=f'<div class="cupao">{e(d["promo"])}</div>' if d.get("promo") else ""

import datetime as _dt,random as _r
_rn=_r.Random(d["nome"]); _h=_dt.date.today()+_dt.timedelta(days=1)
_DS=["seg","ter","qua","qui","sex","sáb","dom"]
_dias=[]; _x=_h
while len(_dias)<5:
    if _x.weekday()<6: _dias.append(_x)
    _x+=_dt.timedelta(days=1)
_svs=[x["nome"] for x in d.get("servicos",[])][:3]
_svh="".join(f'<span class="{"on" if i==0 else ""}">{e(n)}</span>' for i,n in enumerate(_svs))
_dh="".join(f'<span class="{"on" if i==1 else ""}"><small>{_DS[x.weekday()]}</small>{x.day}</span>' for i,x in enumerate(_dias))
_hs=["09:30","10:30","11:30","14:30","15:30","16:30","17:30","18:30"]; _oc=set(_rn.sample(range(8),3)); _esc=next(i for i in range(8) if i not in _oc and i>1)
_hh="".join(f'<span class="{"o" if i in _oc else ("on" if i==_esc else "")}">{h}</span>' for i,h in enumerate(_hs))
marcar=(f'''<section style="padding-top:0" id="marcar"><div class="k" style="color:var(--a)">Online</div><h2>{e(d.get("t_marcar","Marque online"))}</h2><div class="mc s">
<div class="mcl">1 · O que procura</div><div class="chs">{_svh}</div>
<div class="mcl">2 · Dia</div><div class="chs dd">{_dh}</div>
<div class="mcl">3 · Hora</div><div class="chs hh">{_hh}</div>
<a class="btn p" href="#">Pedir marcação</a><div class="nota" style="margin-top:8px">Recebe a confirmação por email ou WhatsApp. Horários ilustrativos, só para o esboço.</div></div></section>''' if _svs and d.get("marcacoes",True) else "")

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
.cupao{{margin-top:14px;border:2px dashed var(--a);border-radius:12px;padding:12px;text-align:center;font:600 15px -apple-system,Roboto,sans-serif;color:var(--a)}}
.xt{{display:grid;gap:10px}}.xt div{{background:#fff;border:1px solid #ebe3d4;border-radius:14px;padding:14px 16px;font:15px -apple-system,Roboto,sans-serif}}.xt b{{display:block;font:400 19px Georgia,serif;color:var(--c)}}.min{{display:grid;grid-template-columns:repeat(2,1fr);gap:8px}}.min div{{border-radius:14px;padding:16px 12px;color:#fff;font:400 18px Georgia,serif;text-align:center}}.dir{{background:var(--c);color:#fff}}.dir h2{{color:#fff}}.dir p{{opacity:.88;margin-bottom:10px}}
.mc{{background:#fff;border:1px solid #ebe3d4;border-radius:16px;padding:16px}}.mcl{{font-size:12.5px;font-weight:600;color:var(--suave);margin:4px 0 8px}}.chs{{display:flex;flex-wrap:wrap;gap:8px;margin-bottom:14px}}.chs span{{border:1px solid #e3dbcc;border-radius:10px;padding:9px 12px;font-size:14px;background:var(--papel)}}.chs span.on{{background:var(--a);border-color:var(--a);color:#fff;font-weight:600}}.chs span.o{{color:#b3ad9f;text-decoration:line-through;background:#f1ede5}}.dd span{{text-align:center;min-width:54px}}.dd small{{display:block;font-size:11px;opacity:.8}}.hh span{{min-width:64px;text-align:center}}
footer{{padding:28px 22px;font:13px -apple-system,Roboto,sans-serif;color:var(--suave);text-align:center}}
.barra{{position:fixed;left:0;right:0;bottom:0;display:grid;grid-template-columns:1fr 1fr;gap:10px;padding:10px 18px 24px;background:rgba(251,248,242,.98);border-top:1px solid #e3dbcc;transform:translateY(110%);transition:transform .25s}}.barra.on{{transform:none}}
.barra .btn{{padding:13px 8px;font-size:15px}}.barra .w{{border:1.5px solid var(--c);color:var(--c)}}
@media(min-width:760px){{body{{max-width:760px;margin:0 auto}}}}
</style></head><body>
<div class="aviso"><b>Esboço de demonstração</b> preparado pela <a href="https://postigodigital.pt/" style="color:inherit">Postigo Digital</a> para {e(d["nome"])} · não é o site oficial{" · imagens ilustrativas" if d.get("fotos_ilustrativas") else ""} · <b>tudo ajustável ao vosso gosto</b></div>
<header><a class="marca" href="#">{e(d.get("marca",d["nome"]))}</a><span class="hd"><span class="lang">PT · EN</span><a class="hb" href="#">Contactar</a></span></header>
<div class="hero"><div class="k">{e(d["kicker"])}</div><h1>{e(d["titulo"])}</h1><p>{e(d["sub"])}</p>{selos}
<div class="ctas"><a class="btn p" href="#servicos">{e(d.get("cta1","Ver o que fazemos"))} →</a><a class="btn o" href="#">Falar por WhatsApp</a></div></div>
<section id="servicos"><div class="k" style="color:var(--a)">{e(d["k_serv"])}</div><h2>{e(d["t_serv"])}</h2>{units}{extra}</section>
{marcar}{d.get("extra","")}<section style="padding-top:0"><div class="k" style="color:var(--a)">Porquê nós</div><h2>{e(d["t_dest"])}</h2><ul class="ch">{chips}</ul></section>
<section style="padding-top:0"><div class="k" style="color:var(--a)">Onde estamos</div><h2>Horário e morada</h2><div class="xt"><div><b>Horário</b><ul style="list-style:none">{hor}</ul></div><div><b>Morada</b>{e(d.get("morada",""))}<br><a href="#" style="color:var(--a);font-weight:600;text-decoration:none">Abrir no mapa →</a></div></div><p class="nota" style="margin-top:8px">* Horário ilustrativo, só para o esboço.</p></section>
<section class="dir"><h2>Fale connosco</h2><p>Encomendas, marcações ou dúvidas: respondemos depressa, por WhatsApp ou telefone.</p><p class="s" style="font-size:14px">WhatsApp · Telefone · Email · Instagram</p></section><section style="padding:26px 22px;text-align:center"><p class="nota" style="font-size:13px">Este esboço é só um ponto de partida: cores, textos, secções e fotografias escolhem-se convosco, ao vosso gosto.</p></section>
<footer>{e(d["nome"])} · {e(d["local"])}<br><span style="font-size:12px">Esboço preparado pela Postigo Digital · postigodigital.pt</span></footer>
<div class="barra"><a class="btn p" href="#">Ligar</a><a class="btn w" href="#">WhatsApp</a></div><script>(function(){{var b=document.querySelector('.barra'),c=document.querySelector('.hero .ctas')||document.querySelector('.hero');if(!b)return;if(!c||!('IntersectionObserver' in window)){{b.classList.add('on');return}}new IntersectionObserver(function(x){{b.classList.toggle('on',!x[0].isIntersecting)}}).observe(c)}})()</script>
<!-- Cloudflare Web Analytics --><script type='module' src='https://static.cloudflareinsights.com/beacon.min.js' data-cf-beacon='{{"token": "a3b89414fee64e46a75b1ccb7246c2ec"}}'></script><!-- End Cloudflare Web Analytics --></body></html>'''
import os; os.makedirs(out,exist_ok=True); open(os.path.join(out,"index.html"),"w",encoding="utf-8").write(page); print("ok",out)
