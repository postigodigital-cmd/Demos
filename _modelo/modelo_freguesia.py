# Modelo "freguesia": O modelo das juntas de freguesia (Francisco, 27/12). Substituiu o modelo "junta", que só serve os esboços antigos.
# O balcão online experimenta-se de verdade (nada é enviado), a secretaria mostra se está aberta,
# os avisos filtram-se por tipo e a página ocupa a largura toda no computador.
# gerar_auto.py escolhe-o sozinho quando o nome tem "Junta de Freguesia", "Freguesia" ou "União de Freguesias".
#
# Campos próprios no JSON (além de nome, marca, local, cor, acento, hero, titulo, sub, morada, horario, creditos):
#   "placa":     nome da terra, sem "Freguesia de" (se faltar: tirado da marca). O título deve trazer este nome
#   "prep":      "Freguesia da" ou "Freguesia do" quando o nome o pede; "placa_curta": nome para o topo no telemóvel
#   "ipma":      [aviso do tempo, perigo de incêndio] de exemplo, a condizer com "urgente"; nas ilhas o segundo é null
#   "anima":     movimento sobre a fotografia de abertura: aves, aves-claras, petalas ou folhas; sem o campo, só a aproximação lenta da fotografia
#   "etiqueta":  linha pequena por baixo do nome; sem o campo, concelho · região (de "local")
#   "abertura":  sem o campo, fotografia a toda a largura com o título por cima; "arredondada" = fotografia de cantos redondos ao lado do título
#   "hero_pos":  background-position da fotografia de topo
#   "horas":     [[dias, "09:00", "12:30"], ...]  dias = "1-5" ou "3" (1 = segunda). Só com horário verificado.
#   "servicos":  [{nome, desc, ico, pedido}]  pedido = ocorrencia | documento | atendimento (abre logo esse formulário); para = secção de destino (se faltar: avisos)
#   "documentos", "ocorrencias": listas de opções do formulário
#   "vagas":     horas de atendimento de exemplo (se faltar: tiradas de "horas", a secretaria aberta nos dias úteis)
#   "dias_atende": dias da semana com atendimento (0 = domingo), por exemplo [0]; sem o campo, os dias úteis
#   "atende":    com quem se marca atendimento; "abre": formulário que aparece primeiro
#   "avisos":    [{tipo: aviso|edital|agenda, titulo, desc}]  (se faltar: exemplos, sempre marcados como exemplos)
#   "urgente":   [título, texto]  aviso urgente por baixo da fotografia, sempre com a etiqueta "Exemplo de aviso urgente"; sem lugares reais
#   "brasao":    {"de", "fonte", "licenca"?, "url"?}  usa img/brasao.png (400 px, fundo transparente) no ícone e img/brasao-p.png (132 px) no topo; a fonte vai no rodapé
#   "uteis":     [[número, para que serve], ...]  números úteis (se faltar: os do continente)
#   "lugares":   {"titulo", "texto", "itens": [{nome, desc, img?}]}  só com factos verificados
import datetime, html, json, os
from urllib.parse import quote
import gerar_modelos as G, extras as X
e = html.escape

CSS = X.DISCRETO + """
.capa{--tb:max(20px,calc(50% - 540px))}
:root{color-scheme:only light}
*{box-sizing:border-box;margin:0;padding:0}html{scroll-behavior:smooth;scroll-padding-top:76px}html.maior{font-size:118.75%}
body{font:1rem/1.55 system-ui,-apple-system,'Segoe UI',Roboto,sans-serif;background:#fff;color:#20252B;padding-bottom:84px;-webkit-font-smoothing:antialiased}
a{color:inherit}button,input,textarea{font:inherit;color:inherit}
:focus-visible{outline:3px solid var(--a);outline-offset:3px}
.salta{position:absolute;left:-999px;top:0;background:#fff;padding:12px;z-index:50}.salta:focus{left:8px}
.aviso{background:#E9B25A;color:#1E3227;font-size:.75rem;line-height:1.4;text-align:center;padding:7px 12px}
.w{max-width:1120px;margin:0 auto;padding:0 20px}
header{position:sticky;top:0;z-index:20;background:#fff;border-bottom:1px solid #DDE1E4}
header .w{display:flex;align-items:center;gap:10px;min-height:64px}
.marca{flex:1;min-width:0;display:flex;align-items:center;gap:10px;font-weight:700;font-size:1.0625rem;color:var(--h);text-decoration:none;white-space:nowrap;overflow:hidden;text-overflow:ellipsis;letter-spacing:-.01em}
.btn{display:inline-flex;justify-content:center;align-items:center;gap:8px;min-height:48px;padding:12px 20px;border-radius:12px;border:2px solid transparent;font-weight:600;text-decoration:none;cursor:pointer;text-align:center}
.p{background:var(--h);color:#fff}.o{border-color:var(--h);color:var(--h);background:#fff}
header .btn{min-height:44px;padding:8px 14px;font-size:.9375rem;white-space:nowrap}
.mn{flex:none;width:44px;height:44px;border:1px solid #C9CFD3;border-radius:8px;background:#fff;cursor:pointer;display:grid;place-items:center}
.mn svg{width:22px;height:22px;stroke:var(--h);stroke-width:2;fill:none;stroke-linecap:round}
.menu{display:none;border-top:1px solid #DDE1E4}.menu.on{display:block}.menu .w{display:block;padding-top:6px;padding-bottom:10px}.menu a{display:block;padding:15px 0;font-size:1.0625rem;font-weight:600;line-height:1.4;text-decoration:none;border-bottom:1px solid #ECEEF0}.menu a:last-child{border-bottom:0}
h1,h2{font-weight:700;color:#14191E;line-height:1.1;letter-spacing:-.022em;text-wrap:balance}
h1{font-size:clamp(2rem,1.35rem + 2.9vw,3.5rem)}h2{font-size:clamp(1.625rem,1.3rem + 1.3vw,2.25rem);margin-bottom:10px}
section{padding:52px 0}.lead{color:#525B63;max-width:58ch}
.hero{padding:16px 0 44px}.hero .g{display:grid;gap:22px}
.hero .fo{height:220px;border-radius:20px;background:#C9CFD3 center/cover;box-shadow:inset 0 0 0 1px rgba(20,25,30,.12)}
.hero .tx p{color:#525B63;font-size:1.0625rem;margin-top:12px;max-width:44ch}
.hero .urg{display:flex;gap:12px;margin-bottom:22px;padding:14px 16px;border:1px solid #E3AAA4;border-radius:14px;background:#FDEEEC;max-width:560px}.urg .ico{stroke:#A8201A;margin-top:2px}.urg small{display:block;font-size:.8125rem;font-weight:600;color:#A8201A}.urg b{display:block;color:#14191E;line-height:1.3;margin-top:2px}.hero .tx .urg p{margin-top:4px;font-size:.9375rem;line-height:1.45;color:#3B4249}
.est{display:flex;gap:10px;align-items:flex-start;margin-top:16px;font-size:.9375rem}.est i{flex:none;width:11px;height:11px;border-radius:50%;margin-top:6px;background:#8A929A}.est.ab i{background:#2B7D46}
.serv{list-style:none;display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:10px;margin-top:24px}
.serv a{display:flex;flex-direction:column;height:100%;min-height:136px;padding:16px;border-radius:16px;background:var(--c);text-decoration:none;transition:background .15s}
.serv a:hover{background:var(--c2)}.serv .ico{width:28px;height:28px;margin-bottom:auto}
.serv span{display:block;margin-top:16px}.serv b{display:block;line-height:1.25}.serv span span{margin-top:4px;color:#525B63;font-size:.875rem;line-height:1.4}
.ico{flex:none;width:24px;height:24px;stroke:var(--a);stroke-width:1.6;fill:none;stroke-linecap:round;stroke-linejoin:round}
#balcao{background:var(--c)}
.duas{display:grid;gap:22px;margin-top:22px}
form,.recibo{background:#fff;border:1px solid #D3D9DD;border-radius:16px;padding:20px}
form{display:grid;gap:18px}fieldset{border:0;min-width:0}legend,.lb{display:block;font-weight:600;font-size:.9375rem;margin-bottom:8px}
.abas{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));border:1px solid var(--h);border-radius:8px;overflow:hidden}
.abas label{position:relative;display:grid;place-items:center;min-height:48px;padding:6px 2px;font-weight:600;font-size:clamp(.75rem,.45rem + 1.7vw,.9375rem);color:var(--h);cursor:pointer;text-align:center}.abas label+label{border-left:1px solid var(--h)}
.abas input,.ops input{position:absolute;inset:0;opacity:0;width:100%;height:100%;margin:0;cursor:pointer}
.abas label:has(:checked){background:var(--h);color:#fff}
.ops{display:flex;flex-wrap:wrap;gap:8px}.ops label{position:relative;display:flex;align-items:center;min-height:44px;padding:8px 14px;border:1px solid #AEB6BC;border-radius:8px;font-size:.9375rem;cursor:pointer}
.ops label:has(:checked){border-color:var(--h);box-shadow:inset 0 0 0 1px var(--h);background:var(--c);font-weight:600}
.abas label:has(:focus-visible),.ops label:has(:focus-visible){outline:3px solid var(--a);outline-offset:2px}
.cp{width:100%;min-height:48px;padding:11px 13px;border:1px solid #7C868E;border-radius:8px;background:#fff}.cp::placeholder{color:#626B73}
form .btn{width:100%}
.aqui{display:flex;align-items:center;justify-content:center;gap:8px;width:100%;min-height:48px;margin:10px 0 8px;padding:10px 14px;border:1px solid var(--h);border-radius:12px;background:#fff;color:var(--h);font-weight:600;cursor:pointer}.aqui svg{flex:none;width:20px;height:20px;stroke:currentColor;stroke-width:1.8;fill:none;stroke-linecap:round}.aqui.on{background:var(--c2)}label.aqui{position:relative;overflow:hidden;margin-top:0}.aqui input{position:absolute;inset:0;width:100%;height:100%;opacity:0;font-size:0;cursor:pointer}.aqui:has(:focus-visible){outline:3px solid var(--a);outline-offset:2px}.tira{min-height:44px;border:0;background:none;color:var(--h);font-weight:600;text-decoration:underline;text-underline-offset:3px;cursor:pointer}
#r-foto img{display:block;width:100%;max-width:180px;aspect-ratio:4/3;object-fit:cover;border-radius:10px}
.col{display:grid;gap:22px;align-content:start;min-width:0}.estado{gap:14px}.estado h3{font-size:1rem;color:var(--h);margin-bottom:4px}.estado p{font-size:.9375rem}.lin{display:grid;grid-template-columns:minmax(0,1fr) auto;gap:8px}form.estado .btn{width:auto}
#instalar{background:var(--c)}.inst{display:grid;gap:18px}.inst img{border-radius:18px;border:1px solid #D3D9DD}.inst .aqui{max-width:340px;margin-top:18px}.inst p{max-width:56ch}
.info a{display:inline-flex;align-items:center;min-height:44px;margin:-10px 0;text-underline-offset:3px}.uteis{margin-top:28px;padding-top:22px;border-top:1px solid #DDE1E4}.uteis h3{font-size:1rem;color:var(--h)}.aqui[aria-busy=true]{opacity:.7}.nota{font-size:.8125rem;color:#525B63}[hidden]{display:none!important}
.recibo{align-self:start}.recibo h3{font-size:1rem;color:var(--h);margin-bottom:12px}
.recibo dl{display:grid;gap:9px}.recibo dl div{display:grid;grid-template-columns:86px 1fr;gap:10px;font-size:.9375rem}.recibo dt{color:#525B63}.recibo dd{font-weight:600;overflow-wrap:anywhere}
.fases{list-style:none;display:grid;grid-template-columns:repeat(3,1fr);margin:18px 0 12px;font-size:.8125rem;color:#525B63}.fases li{border-top:4px solid #CBD2D6;padding-top:7px}.fases li.on{border-color:#2B7D46;color:#20252B;font-weight:600}
.filt{display:flex;flex-wrap:wrap;gap:4px;margin:20px 0 8px;padding:4px;border-radius:14px;background:var(--c2);max-width:460px}.filt button{flex:1 1 auto;min-height:44px;padding:8px 6px;border:0;border-radius:10px;background:none;font-size:.9375rem;font-weight:600;cursor:pointer}.filt button[aria-pressed=true]{background:var(--h);color:#fff}
.av{list-style:none}.av li{display:grid;grid-template-columns:72px 1fr;gap:14px;padding:15px 0;border-bottom:1px solid #DDE1E4}.av em{font-style:normal;font-size:.875rem;color:var(--a);font-weight:600;padding-top:1px}.av b{display:block}.av span{color:#525B63;font-size:.9375rem}
.dia i{font-style:normal}.ex{display:block;width:54px;margin-top:3px;text-align:center;font-size:.75rem;color:#525B63}.dia{display:grid;align-content:center;justify-items:center;width:54px;min-height:60px;margin-top:8px;border:1px solid #DDE1E4;border-radius:12px;background:var(--c);color:var(--h);font-weight:600;font-size:1.3125rem;line-height:1.1}.dia small{font-size:.75rem;line-height:1.2;color:var(--a);text-transform:uppercase;letter-spacing:.03em}.av .dia{color:var(--h);font-size:1.3125rem}
.nd{display:flex;align-items:center;justify-content:space-between;gap:8px;margin-bottom:8px}.nd b{text-align:center;font-size:.96875rem}.nd button{display:grid;place-items:center;width:44px;height:44px;border:1px solid #AEB6BC;border-radius:50%;background:#fff;color:var(--h);cursor:pointer}.nd .se{display:flex;flex:none;white-space:nowrap;align-items:center;gap:4px;width:auto;padding:0 10px 0 15px;border-radius:99px;font-size:.875rem;font-weight:600}.nd .se svg{width:17px;height:17px}.nd button:disabled{opacity:.3;cursor:default}.nd svg{width:20px;height:20px;fill:none;stroke:currentColor;stroke-width:2;stroke-linecap:round;stroke-linejoin:round}.ops label:has(:disabled){color:#525B63;background:#F1F3F4;border-color:#DDE1E4}.hrs label:has(:disabled),.dts label:has(:disabled) b{text-decoration:line-through;color:#525B63}.ops label:has(:disabled) input{cursor:default}
.ops.dts,.ops.hrs{display:grid;grid-template-columns:repeat(4,minmax(0,1fr))}.dts label,.hrs label{justify-content:center;border-radius:12px;padding:8px 2px;text-align:center}.dts label{flex-direction:column;gap:1px;min-height:74px;font-size:.8125rem;line-height:1.25}.dts b{font-size:1.3125rem;font-weight:600;line-height:1.15;color:var(--h)}.ops.dts label:has(:checked),.ops.hrs label:has(:checked){background:var(--h);color:#fff}.dts label:has(:checked) b{color:#fff}
.marcado{display:flex;gap:14px;align-items:center;margin:14px 0 0;padding:12px;border:1px solid #DDE1E4;border-radius:14px}.marcado[hidden]{display:none}.marcado .dia{flex:none;margin:0}.marcado b{display:block}.marcado>span:last-child{min-width:0}
.cal{display:flex;align-items:center;gap:8px;padding:0;font-size:.9375rem}.cal .ico{width:20px;height:20px}.av .novo{background:var(--c);margin:0 -12px;padding:15px 12px;border-radius:12px}.avd{display:grid;gap:30px}.avd>div{min-width:0}.acs{display:grid;gap:10px;margin-top:20px}.acs .aqui{margin:0}.acs + .nota{margin-top:10px}.aqui[aria-pressed=true]{background:var(--c2)}
.ipma .nota{margin-bottom:-12px}.ipma ul{list-style:none;display:grid;gap:12px;margin-bottom:12px}.ipma li{display:flex;gap:12px;font-size:.9375rem}.ipma li b{display:block}.ipma i{flex:none;width:14px;height:14px;margin-top:5px;border-radius:50%;border:1px solid rgba(20,25,30,.35)}.am{background:#F6D32D}.ve{background:#3E9B57}.la{background:#E0701B}.ipma a{display:flex;width:max-content;align-items:center;min-height:44px}#publicar h3{font-size:1rem;color:var(--h)}.sim{display:flex;gap:10px;align-items:center;min-height:44px;font-size:.9375rem;cursor:pointer}.sim input{flex:none;width:22px;height:22px;accent-color:var(--h)}
.logo{flex:none;display:grid;place-items:center;width:44px;height:44px;border-radius:12px;background:var(--h);color:#fff;font-weight:700;font-size:1rem}
.lug{display:grid;gap:20px;margin-top:22px}.lug .fo{aspect-ratio:3/2;border-radius:16px;background:#C9CFD3 center/cover;margin-bottom:10px}.lug b{display:block;color:var(--h);font-size:1.0625rem}.lug span{color:#525B63}
#acesso{background:var(--h);color:#fff;padding:38px 0}#acesso h2{color:#fff}#acesso p{max-width:58ch}#acesso .btn{margin-top:16px;background:#fff;color:var(--h)}
.info{display:grid;gap:12px;margin-top:14px}.info div{display:flex;gap:12px;align-items:flex-start}
footer{padding:28px 20px 34px;text-align:center;font-size:.8125rem;color:#525B63}

.mexe{position:relative;overflow:hidden;isolation:isolate}.ft{position:absolute;inset:0;background:center/cover;animation:zoom 13s ease-in-out infinite alternate}.mov{position:absolute;inset:0;z-index:1;pointer-events:none}@keyframes zoom{to{transform:scale(1.16)}}
.voo{position:absolute;left:0;animation:voa var(--t) linear var(--a0) infinite}.voo svg{display:block;width:calc(34px*var(--k));fill:#1C2A33;opacity:.8;animation:asa var(--b) ease-in-out infinite alternate}.aves-claras svg{fill:#fff;opacity:.95}@keyframes voa{0%{transform:translate(-50px,30px)}30%{transform:translate(30vw,-6px)}60%{transform:translate(62vw,14px)}100%{transform:translate(104vw,-34px)}}@keyframes asa{from{transform:scaleY(1.15)}to{transform:scaleY(.3)}}
.mov i{position:absolute;top:-16px;width:calc(13px*var(--k));height:calc(11px*var(--k));border-radius:80% 0 80% 20%;background:#FBE3E8;animation:cai var(--t) linear var(--a0) infinite}.folhas i{background:#A9B65A;width:calc(14px*var(--k));height:calc(8px*var(--k))}@keyframes cai{0%{transform:translate(0,0) rotate(0);opacity:0}8%{opacity:.95}50%{transform:translate(var(--x),38vh) rotate(170deg) rotateX(50deg)}90%{opacity:.9}100%{transform:translate(calc(var(--x)*.4),78vh) rotate(380deg);opacity:0}}
.parado .ft,.parado .mov *{animation-play-state:paused}
.sb{display:block;font-size:.8125rem;font-weight:500;color:#525B63;letter-spacing:0;line-height:1.25;overflow:hidden;text-overflow:ellipsis}
.fala{position:fixed;right:16px;bottom:16px;z-index:15}.fala>button{display:grid;place-items:center;width:58px;height:58px;margin-left:auto;border:2px solid #fff;border-radius:50%;background:var(--h);box-shadow:0 6px 20px rgba(20,25,30,.28);cursor:pointer}.fala>button .ico{stroke:#fff;width:26px;height:26px}@media(max-width:959px){.fala{transform:translateY(90px);visibility:hidden;transition:transform .2s,visibility .2s}.fala.ver,.fala.on{transform:none;visibility:visible}}.fala .x{display:none}.fala.on .x{display:block}.fala.on .c{display:none}
.fala>div{display:none;width:min(300px,calc(100vw - 32px));margin-bottom:12px;padding:8px;border-radius:18px;background:#fff;border:1px solid #DDE1E4;box-shadow:0 12px 36px rgba(20,25,30,.22)}.fala.on>div{display:block}.fala p{padding:8px 12px 6px;font-weight:700;color:var(--h)}.fala a{display:flex;gap:12px;align-items:center;min-height:52px;padding:8px 12px;border-radius:12px;color:#14191E;text-decoration:none}.fala a:hover{background:var(--c)}.fala a .ico{stroke:var(--a)}.fala a b{display:block;font-size:1rem;line-height:1.25}.fala a small{display:block;font-size:.8125rem;color:#525B63;overflow-wrap:anywhere}@media print{.fala,.topo-btns{display:none}}
.hero.ch{padding-top:0}.capa{display:flex;align-items:flex-end;min-height:clamp(430px,72vh,640px);min-height:clamp(430px,72svh,640px);background:#33404A center/cover;position:relative}.capa:before{content:"";position:absolute;inset:0;background:linear-gradient(180deg,rgba(10,16,22,0) 30%,rgba(10,16,22,.5) 58%,rgba(10,16,22,.84))}.capa:before{z-index:1}.capa .w{position:relative;z-index:2;width:100%;padding-top:120px;padding-bottom:62px}.capa h1{color:#fff}.capa p{color:#fff;font-size:1.0625rem;margin-top:10px;max-width:44ch}.ch .ln{position:relative;margin-top:-36px}.ch .urg{margin-bottom:0;box-shadow:0 8px 24px rgba(20,25,30,.12)}.ch .urg p{margin-top:4px;font-size:.9375rem;line-height:1.45;color:#3B4249}
header .btn{gap:.28em}.marca img{flex:none;width:42px;height:44px;object-fit:contain}.nm{overflow:hidden;text-overflow:ellipsis}.marca i{display:none}@media(max-width:619px){.ol{display:none}.marca{white-space:normal;line-height:1.15}.marca span span{display:none}.marca i{display:inline;font-style:normal}}@media(max-width:379px){header .btn{padding:8px 10px;font-size:.875rem}.marca{font-size:.9375rem}header .w{gap:8px}}
@media(min-width:620px){.acs{grid-template-columns:1fr 1fr}.inst{grid-template-columns:72px 1fr;gap:28px}.menu .w{display:flex;flex-wrap:wrap;gap:0 32px}.menu a{border:0}.lug{grid-template-columns:repeat(2,minmax(0,1fr))}.hero .fo{height:300px}.serv{grid-template-columns:repeat(4,minmax(0,1fr))}}
#dia .ante{font-weight:650;color:var(--h);margin-bottom:6px}#dia .nota{margin-top:12px}.dd{list-style:none;display:grid;border-bottom:1px solid #DDE1E4}.dd li{display:flex;flex-direction:column;align-items:flex-start;padding:16px 0 8px;border-top:1px solid #DDE1E4}.dd p{color:#525B63}.dd b{margin-top:3px;font-size:1.125rem;line-height:1.35;color:#14191E}.dd a{display:inline-flex;align-items:center;gap:6px;min-height:44px;margin-top:auto;font-weight:650;color:var(--h);text-underline-offset:3px}
@media(min-width:960px){.dd{grid-template-columns:repeat(3,minmax(0,1fr));gap:0 32px;border:0}body{padding-bottom:0}section{padding:76px 0}
.capa{min-height:clamp(480px,74vh,760px)}.capa .w{padding-bottom:84px}.capa:before{background:linear-gradient(90deg,rgba(10,16,22,.5),rgba(10,16,22,0) 62%),linear-gradient(180deg,rgba(10,16,22,0) 34%,rgba(10,16,22,.68))}.capa h1{max-width:16ch}.capa p{font-size:1.25rem}.ch .ln{display:grid;grid-template-columns:minmax(0,560px) minmax(0,1fr);gap:40px;align-items:end;margin-top:-44px}.ch .est{margin:0 0 4px}
.avd{grid-template-columns:minmax(0,1.15fr) minmax(0,1fr);gap:56px;align-items:start}.avd .col{margin-top:20px}
.hero{padding:32px 0 72px}.hero.ch{padding-top:0}.hero .g{grid-template-columns:minmax(0,1fr) minmax(0,1.1fr);gap:56px;align-items:center}.hero .fo{height:420px;order:2}.hero .tx p{font-size:1.1875rem}.serv{gap:16px;margin-top:36px}.serv a{min-height:156px;padding:20px}
.duas{grid-template-columns:minmax(0,1.35fr) minmax(0,1fr);gap:28px}form{padding:28px}.lug.t3{grid-template-columns:repeat(3,minmax(0,1fr))}}
@media(prefers-reduced-motion:reduce){html{scroll-behavior:auto}*{transition:none!important;animation:none!important}.par,.mov{display:none}}
"""

SERV = [{"nome": "Comunicar uma ocorrência", "desc": "Com o local e uma fotografia", "ico": "alerta", "pedido": "ocorrencia"},
        {"nome": "Pedir um documento", "desc": "Atestados e declarações", "ico": "doc", "pedido": "documento"},
        {"nome": "Marcar atendimento", "desc": "Escolher o dia e a hora", "ico": "cal", "pedido": "atendimento"},
        {"nome": "Avisos e editais", "desc": "Organizados por tipo", "ico": "msg"}]
AVISOS = [{"tipo": "aviso", "titulo": "Corte de água para reparação", "desc": "Terça-feira, das 9h00 às 13h00"},
          {"tipo": "edital", "titulo": "Reunião da Assembleia de Freguesia", "desc": "Edital e ordem de trabalhos"},
          {"tipo": "agenda", "titulo": "Caminhada da primavera", "desc": "Domingo, com inscrição online"},
          {"tipo": "aviso", "titulo": "Limpeza de terrenos", "desc": "Prazos e regras deste ano"}]
SOM = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M4 9.5v5h3.5L12 18.5v-13L7.5 9.5zM15.5 9a4 4 0 0 1 0 6M18 6.5a8 8 0 0 1 0 11"/></svg>'
SW = """// Só mostra o aviso de exemplo pedido na página; não guarda nem recebe nada.
self.addEventListener('notificationclick',function(x){x.notification.close();x.waitUntil(clients.matchAll({type:'window',includeUncontrolled:true}).then(function(l){for(var c of l)if(c.url.indexOf(self.registration.scope)===0)return c.focus();return clients.openWindow('./')}))});
"""
UTEIS = [("112", "Emergência"), ("808 24 24 24", "SNS 24"), ("800 506 506", "E-REDES, avarias de eletricidade")]  # continente; nas ilhas usar "uteis" no JSON
FERIADOS = ["1/1", "25/4", "1/5", "10/6", "15/8", "5/10", "1/11", "1/12", "8/12", "25/12"]
NOMES = {"aviso": "Aviso", "edital": "Edital", "agenda": "Agenda"}

def anima(tipo):
    """Camada em movimento sobre a fotografia de abertura, com botão para parar (WCAG 2.2.2). tipo: aves, aves-claras, petalas, folhas ou None (só a fotografia)."""
    h = ""
    if tipo in ("aves", "aves-claras"):
        h = "".join(f'<span class="voo" style="top:{y}%;--t:{t}s;--a0:-{a}s;--k:{k}"><svg viewBox="0 0 32 14" style="--b:{b}s"><path d="M0 7Q8-2 16 7Q24-2 32 7Q24 3 16 11Q8 3 0 7z"/></svg></span>'
                    for y, t, a, k, b in ((15, 34, 10, 1, .9), (20, 34, 8.6, .72, .75), (11, 34, 7.7, .6, .82), (28, 46, 30, .5, .7)))
    elif tipo in ("petalas", "folhas"):
        h = "".join(f'<i style="left:{x}%;--t:{t}s;--a0:-{a}s;--k:{k};--x:{dx}px"></i>' for x, t, a, k, dx in
                    ((6, 13, 2, 1, 70), (17, 16, 9, .7, 40), (29, 12, 5, .85, 90), (41, 17, 13, 1.1, 50), (53, 14, 7, .65, 80), (64, 15, 1, .9, 30), (75, 13, 10, .75, 60), (86, 18, 4, 1.05, -40), (94, 14, 12, .8, -70)))
    return f'<div class="mov {tipo or ""}" aria-hidden="true">{h}</div>' + X.botoes(' data-ler="pagina"')

JS = r"""(function(){var d=document,q=function(s){return d.querySelector(s)},qa=function(s){return [].slice.call(d.querySelectorAll(s))};
var mn=q('.mn'),me=q('.menu');function fecha(){me.classList.remove('on');mn.setAttribute('aria-expanded','false')}
mn.onclick=function(){mn.setAttribute('aria-expanded',String(me.classList.toggle('on')))};me.onclick=function(x){if(x.target.closest('a'))fecha()};
d.addEventListener('keydown',function(x){if(x.key==='Escape'&&me.classList.contains('on')){fecha();mn.focus()}});
var f=q('#pedido'),T={ocorrencia:'Ocorrência',documento:'Documento',atendimento:'Atendimento'};
var pos=null,img=null,aq=q('#aqui'),an=q('#aqui-nota'),a0=an.textContent;
function diz(b,n){aq.querySelector('span').textContent=b;an.textContent=n;aq.classList.toggle('on',!!pos);aq.setAttribute('aria-busy','false');limpa();pinta()}
aq.onclick=function(){if(aq.getAttribute('aria-busy')==='true')return;if(pos){pos=null;return diz('Usar a minha localização',a0)}
var falha=function(z){diz('Usar a minha localização',z&&z.code===1?'Sem autorização para usar a localização. Escreva a rua ou o lugar.':'Não foi possível obter a localização. Escreva a rua ou o lugar.')};
if(!navigator.geolocation)return falha();aq.setAttribute('aria-busy','true');aq.querySelector('span').textContent='A obter a localização…';
navigator.geolocation.getCurrentPosition(function(z){pos=[z.coords.latitude.toFixed(5),z.coords.longitude.toFixed(5)];
diz('Retirar a localização','Localização junta ao pedido, com uma margem de cerca de '+Math.max(1,Math.round(z.coords.accuracy))+' m.')},falha,{enableHighAccuracy:true,timeout:12000,maximumAge:30000})};
function v(n){var x=f.querySelector('[name='+n+']:checked');return x?x.value:''}
function pinta(){var t=v('tipo');qa('[data-de]').forEach(function(x){x.hidden=x.dataset.de.split(' ').indexOf(t)<0});
q('#r-pedido').textContent=T[t];q('#r-assunto').textContent=t==='ocorrencia'?v('oc'):t==='documento'?v('dc'):dv(dsel)+', '+v('hora');
q('#r-extra-t').textContent=t==='ocorrencia'?'Local':t==='documento'?'Entrega':'Com';
var ex=q('#r-extra');ex.textContent=t==='ocorrencia'?(f.local.value||(pos?'Localização atual':'Rua da Escola')):t==='documento'?v('en'):v('com');
if(t==='ocorrencia'&&pos){var u=d.createElement('a');u.href='https://www.google.com/maps/search/?api=1&query='+pos.join(',');u.target='_blank';u.rel='noopener noreferrer';u.textContent='Ver no mapa';ex.append(d.createElement('br'),pos.map(function(z){return z.replace('.',',')}).join(' / '),d.createElement('br'),u)}
q('#r-nome').textContent=f.nome.value||'Maria Santos';q('#r-resp').textContent=f.resp.value||'maria@exemplo.pt';q('#r-foto').hidden=t!=='ocorrencia'||!img}
var fi=q('#foto'),fb=q('#foto-b span'),fn=q('#foto-nota'),fx=q('#foto-x'),f0=fn.textContent;
function semFoto(n){if(img)URL.revokeObjectURL(img.src);img=null;fi.value='';q('#r-foto dd').textContent='';fb.textContent='Juntar uma fotografia';fn.textContent=n||f0;fx.hidden=true;q('#foto-b').classList.remove('on');limpa();pinta()}
fi.onchange=function(){var a=fi.files[0];if(!a)return;var i=new Image();i.alt='Fotografia junta ao pedido';
i.onload=function(){if(img)URL.revokeObjectURL(img.src);img=i;q('#r-foto dd').replaceChildren(i);fb.textContent='Trocar a fotografia';fn.textContent='Fotografia junta ao pedido. '+f0;fx.hidden=false;q('#foto-b').classList.add('on');limpa();pinta()};
i.onerror=function(){URL.revokeObjectURL(i.src);semFoto('Não foi possível abrir esta imagem. Escolha outra.')};i.src=URL.createObjectURL(a)};
fx.onclick=function(){semFoto();fi.focus()};
var ped=null;q('#estado').onsubmit=function(x){x.preventDefault();var o=q('#est-r'),n=q('#num').value.replace(/[^0-9]/g,''),k=n==='128'&&ped?ped:n==='127'?{e:2,t:'Iluminação pública, Rua da Escola',n:'É um exemplo inventado.'}:null;o.textContent='';
var pp=d.createElement('p');if(!k){pp.textContent='Neste esboço existe o pedido n.º 127'+(ped?' e o seu, o n.º 128.':'. Envie um pedido no formulário para ver o seu.');o.append(pp);return}
var ol=d.createElement('ol');ol.className='fases';['Recebido','Em análise','Resolvido'].forEach(function(z,j){var l=d.createElement('li');l.textContent=z;if(j<k.e)l.className='on';ol.append(l)});
var bb=d.createElement('b');bb.textContent='Pedido n.º '+n+', '+(k.e>1?'em análise':'recebido')+'.';pp.append(bb,' '+k.t+'. '+k.n);o.append(ol,pp)};
var SM=['dom','seg','ter','qua','qui','sex','sáb'],MS=['jan','fev','mar','abr','mai','jun','jul','ago','set','out','nov','dez'],hj=new Date(),dsd=[];
function quadro(o,x){o.querySelectorAll('small')[0].textContent=SM[x.getDay()];o.querySelector('b,i').textContent=x.getDate();o.querySelectorAll('small')[1].textContent=MS[x.getMonth()]}
for(var n=1;dsd.length<32;n++){var x=new Date(hj.getFullYear(),hj.getMonth(),hj.getDate()+n);if(__DIAS__.indexOf(x.getDay())>=0&&__FER__.indexOf(x.getDate()+'/'+(x.getMonth()+1))<0)dsd.push(x)}
// quatro dias de cada vez, com setas para mais; dias cheios e horas ocupadas são inventados
var pg=0,dsel=null,rd=qa('[name=dia]'),rh=qa('[name=hora]'),na=q('.nd .an'),ns=q('.nd .se');
function dm(x){return x.getDate()+' '+MS[x.getMonth()]}function dv(x){return SM[x.getDay()]+', '+dm(x)}function cheio(x){return x.getDate()%9===5}
function dias(){var l=dsd.slice(pg*4,pg*4+4);if(!dsel)dsel=cheio(l[0])?l[1]:l[0];q('.nd b').textContent=(l[0].getMonth()===l[3].getMonth()?l[0].getDate():dm(l[0]))+' a '+dm(l[3]);na.disabled=!pg;ns.disabled=pg>6;
rd.forEach(function(r,k){var x=l[k];r.value=dv(x);r.disabled=cheio(x);r.checked=+x===+dsel;quadro(r.parentNode,x);var s=r.parentNode.querySelectorAll('small')[1];s.textContent=r.disabled?'cheio':'livre';r.setAttribute('aria-label',dv(x)+', '+s.textContent)})}
function horas(){rh.forEach(function(r,k){r.disabled=(dsel.getDate()*3+k*5)%7<2});if(!rh.some(function(r){return r.checked&&!r.disabled}))rh.filter(function(r){return !r.disabled})[0].checked=true}
rd.forEach(function(r,k){r.addEventListener('input',function(){dsel=dsd[pg*4+k];horas()})});na.onclick=function(){pg--;dias()};ns.onclick=function(){pg++;dias()};dias();horas();
qa('.av .dia').forEach(function(x){quadro(x,domingo())});
function limpa(){q('#feito').hidden=true;q('#feito').textContent='';q('#fases').hidden=q('#marcado').hidden=true}
f.addEventListener('input',function(){limpa();pinta()});
f.addEventListener('submit',function(x){x.preventDefault();pinta();q('#fases').hidden=false;var o=q('#feito');o.hidden=false;
o.textContent='É assim que a pessoa vê a confirmação: “Pedido n.º 128 recebido. Avisamos quando houver novidades.” Neste esboço, nada foi enviado.';
if(v('tipo')==='atendimento'){var mc=q('#marcado');mc.hidden=false;quadro(mc,dsel);mc.querySelector('.mt').textContent='Atendimento às '+v('hora')}
var hh=new Date();ped={e:1,t:q('#r-assunto').textContent+(v('tipo')==='ocorrencia'?', '+(f.local.value||'Rua da Escola'):''),n:'Registado às '+hh.getHours()+'h'+('0'+hh.getMinutes()).slice(-2)+', só neste aparelho.'};q('#num').value='128';q('#est-r').textContent=''});
d.addEventListener('click',function(x){var a=x.target.closest('[data-abre]');if(!a)return;f.querySelector('[name=tipo][value='+a.dataset.abre+']').checked=true;limpa();pinta()});pinta();
function domingo(){var x=new Date();x.setDate(x.getDate()+(7-x.getDay()||7));return x}
function cal(t,x,h){var dd=x.getFullYear()+('0'+(x.getMonth()+1)).slice(-2)+('0'+x.getDate()).slice(-2),p2=function(k){return ('0'+(k||0)).slice(-2)},g=h?h.split('h'):null,a=dd+'T'+(g?p2(+g[0])+p2(+g[1]):'1000')+'00',z=dd+'T'+(g?p2(+g[0]+(+g[1]>=30?1:0))+p2((+g[1]+30)%60):'1200')+'00',n='Exemplo: '+t,de='Data e hora de exemplo, de um esboço da Postigo Digital.';
if(/Android/.test(navigator.userAgent)){open('https://calendar.google.com/calendar/render?action=TEMPLATE&text='+encodeURIComponent(n)+'&dates='+a+'/'+z+'&ctz='+encodeURIComponent('Europe/Lisbon')+'&details='+encodeURIComponent(de),'_blank','noopener');return}
var c=function(y){return y.replace(/([\\,;])/g,'\\$1')},l=d.createElement('a');l.href=URL.createObjectURL(new Blob([['BEGIN:VCALENDAR','VERSION:2.0','PRODID:-//Postigo Digital//Esboco//PT','BEGIN:VEVENT','UID:'+Date.now()+'@demo.postigodigital.pt','DTSTAMP:'+new Date().toISOString().replace(/[-:]|\.\d+/g,''),'DTSTART:'+a,'DTEND:'+z,'SUMMARY:'+c(n),'DESCRIPTION:'+c(de),'END:VEVENT','END:VCALENDAR',''].join('\r\n')],{type:'text/calendar'}));l.download='exemplo.ics';d.body.append(l);l.click();l.remove();setTimeout(function(){URL.revokeObjectURL(l.href)},9e3)}
q('.av').addEventListener('click',function(x){var b=x.target.closest('.cal');if(b)cal(b.closest('li').querySelector('b').textContent,domingo())});
q('#marcado .cal').onclick=function(){cal('Atendimento na junta',dsel,v('hora'))};
""" + X.LBL + r"""
var le=null;function est(b,on){le=on?b:null;if(b.dataset.on)return lbl(b,on);b.setAttribute('aria-pressed',String(on));b.querySelector('span').textContent=on?'Parar a leitura':'Ouvir os avisos'}
var ss=window.speechSynthesis,vz=0,lb=qa('[data-ler]');function cala(){vz++;if(ss)ss.cancel();lb.forEach(function(b){est(b,false)})}
function tx(e){return e?e.textContent.replace(/\s+/g,' ').trim():''}
if(!ss||!window.SpeechSynthesisUtterance)lb.forEach(function(b){b.hidden=true});else{lb.forEach(function(b){b.hidden=false});ss.getVoices();addEventListener('pagehide',cala)}
lb.forEach(function(b){b.onclick=function(){var on=b===le;cala();if(on)return;var k=vz,L=[],u=q('.urg');if(u)L.push('Exemplo de aviso urgente. '+tx(u.querySelector('b')),tx(u.querySelector('p')));
if(b.dataset.ler!=='avisos'){L.unshift(tx(q('h1')),tx(q('.hero h1 + p')))}
qa('.av li').forEach(function(l){if(!l.hidden)L.push(tx(l.querySelector('em'))+'. '+tx(l.querySelector('b'))+'. '+tx(l.querySelector('b + span')))});
if(b.dataset.ler!=='avisos')L.push('Contactos.'),qa('#contactos .w > .info span').forEach(function(z){L.push(tx(z))});
var V=ss.getVoices(),w=V.filter(function(z){return/^pt[-_]PT/i.test(z.lang)})[0]||V.filter(function(z){return/^pt/i.test(z.lang)})[0];
if(V.length&&!w){b.classList.add('diz');b.querySelector('span').textContent='Sem voz em português neste aparelho';return}
est(b,true);
L.forEach(function(t,j){var y=new SpeechSynthesisUtterance(t);y.lang='pt-PT';if(w)y.voice=w;y.rate=.95;var fim=function(){if(k===vz&&j===L.length-1)cala()};y.onend=fim;y.onerror=fim;ss.speak(y)})}});
var nb=q('#notif'),nr=q('#notif-r');nb.onclick=function(){var ios=/iPhone|iPad|iPod/.test(navigator.userAgent)||(/Mac/.test(navigator.userAgent)&&navigator.maxTouchPoints>1);
if(!('Notification' in window)||!('serviceWorker' in navigator)){nr.textContent=ios?'No iPhone ou iPad, instale primeiro o site no ecrã principal e abra-o por aí.':'Este navegador não mostra avisos. Experimente no Chrome do telemóvel.';return}
nr.textContent='À espera da sua autorização…';Notification.requestPermission().then(function(p){if(p!=='granted'){nr.textContent='Sem autorização, não chegam avisos. Pode mudar isso nas definições do navegador.';return}
return navigator.serviceWorker.register('sw.js',{scope:'./'}).then(function(){return navigator.serviceWorker.ready}).then(function(g){var u=q('.urg');
return g.showNotification('Exemplo: '+tx(u?u.querySelector('b'):q('.av b')),{body:tx(u?u.querySelector('p'):q('.av b + span')),icon:'img/app-192.png',lang:'pt-PT',tag:'exemplo'})}).then(function(){nr.textContent='Aviso de exemplo mostrado. Veja nas notificações do aparelho.'})}).catch(function(){nr.textContent='Não foi possível mostrar o aviso neste aparelho.'})};
var pu=q('#publicar');pu.onsubmit=function(x){x.preventDefault();var t=pu.titulo.value.trim(),o=q('#pub-r');if(!t){o.textContent='Escreva o título do aviso.';pu.titulo.focus();return}
var k=pu.querySelector('[name=pt]:checked').value,g=pu.urgente.checked,l=d.createElement('li'),em=d.createElement('em'),dv=d.createElement('div'),b=d.createElement('b'),y=d.createElement('span');l.dataset.t=k.toLowerCase();l.className='novo';em.textContent=k;b.textContent=t;y.textContent=pu.texto.value.trim()||'Publicado agora, neste esboço';dv.append(b,y);var e1=d.createElement('div');e1.append(em);l.append(e1,dv);q('.av').prepend(l);q('.filt button').click();
if(g){var u=q('.urg');if(u){u.querySelector('b').textContent=t;u.querySelector('p').textContent=y.textContent}}
o.textContent='Publicado'+(g?' na lista e no topo da página':' na lista')+'. Só aparece neste aparelho e desaparece quando fechar a página.';pu.reset()};
qa('.filt button').forEach(function(b){b.onclick=function(){qa('.filt button').forEach(function(y){y.setAttribute('aria-pressed',String(y===b))});
qa('.av li').forEach(function(l){l.hidden=b.value!=='todos'&&l.dataset.t!==b.value})}});
q('#letra').onclick=function(){var m=d.documentElement.classList.toggle('maior');this.setAttribute('aria-pressed',String(m));this.textContent=m?'Voltar à letra normal':'Aumentar a letra'};
var ip=null,ib=q('#inst'),ir=q('#inst-r'),so=function(){return matchMedia('(display-mode: standalone)').matches||navigator.standalone===true};
function feito(){ib.hidden=true;ir.textContent='Já está instalado neste aparelho.'}if(so())feito();
addEventListener('beforeinstallprompt',function(x){x.preventDefault();ip=x});addEventListener('appinstalled',feito);
ib.onclick=function(){if(ip){var y=ip;ip=null;y.prompt();return}var ua=navigator.userAgent,ios=/iPhone|iPad|iPod/.test(ua)||(/Mac/.test(ua)&&navigator.maxTouchPoints>1);
ir.textContent=ios?'No iPhone ou iPad: toque em “Partilhar” e depois em “Adicionar ao ecrã principal”.':/Android/.test(ua)?'No Android: abra esta página no Chrome, toque no menu ⋮ e escolha “Adicionar ao ecrã principal” ou “Instalar”.':'Abra esta página no telemóvel e carregue neste botão.'};
var H=HORAS,es=q('.est');if(H.length&&es){try{var p={};new Intl.DateTimeFormat('en-GB',{timeZone:'Europe/Lisbon',weekday:'short',hour:'2-digit',minute:'2-digit',hour12:false}).formatToParts(new Date(Date.now()+DESVIO*36e5)).forEach(function(z){p[z.type]=z.value});
var w=['Mon','Tue','Wed','Thu','Fri','Sat','Sun'].indexOf(p.weekday)+1,h=p.hour+':'+p.minute,ab=H.filter(function(z){var g=z[0].split('-');return w>=+g[0]&&w<=+(g[1]||g[0])&&h>=z[1]&&h<z[2]})[0];
es.classList.toggle('ab',!!ab);es.querySelector('b').textContent=ab?'Pelo horário, a secretaria está aberta até às '+ab[2].replace(/^0/,'').replace(':','h')+'.':'Fora do horário da secretaria.';
es.querySelector('span span').textContent=ab?'':' Os pedidos online ficam registados.'}catch(z){}}
var pa=q('.par');pa.onclick=function(){lbl(pa,pa.closest('.mexe').classList.toggle('parado'))};
var fa=q('.fala'),fo=fa.querySelector('button');function fal(v){fa.classList.toggle('on',v);fo.setAttribute('aria-expanded',String(v));fo.setAttribute('aria-label',v?'Fechar contactos':'Contactar a junta')}
function ver(){fa.classList.toggle('ver',scrollY>120)}addEventListener('scroll',ver,{passive:true});ver();
fo.onclick=function(){fal(!fa.classList.contains('on'))};d.addEventListener('click',function(x){if(!fa.contains(x.target)||x.target.closest('.fala a'))fal(false)});
d.addEventListener('keydown',function(x){if(x.key==='Escape'&&fa.classList.contains('on')){fal(false);fo.focus()}})})()"""

def iniciais(nome):
    """São Teotónio -> ST; Correlhã -> C (sem "de", "da", "do", "a")."""
    return "".join(p[0] for p in nome.replace("-", " ").split() if p[0].isupper())[:2].upper()

def instalavel(d, saida):
    """Ficheiros que deixam instalar o esboço no telemóvel (27/12): manifesto e ícone com o brasão ("brasao" no JSON) ou, sem ele, as iniciais na cor da junta.
    O ícone só se desenha se faltar (precisa de Pillow e do tipo Inter); para o refazer, apagar img/app-*.png."""
    marca = d.get("marca") or d["nome"]; nome = d.get("placa_curta") or d.get("placa") or marca.split(" de ", 1)[-1]; cor = d["cor"]
    json.dump({"id": f"/{os.path.basename(os.path.normpath(saida))}/",  # caminho próprio, senão os esboços contavam todos como a mesma app
                "name": f"{marca} (esboço)", "short_name": nome, "lang": "pt-PT", "start_url": "./", "scope": "./", "display": "standalone",
               "background_color": "#FFFFFF", "theme_color": "#FFFFFF",
               "icons": [{"src": f"img/app-{n}.png", "sizes": f"{n}x{n}", "type": "image/png", "purpose": p} for n in (192, 512) for p in ("any", "maskable")]},
              open(os.path.join(saida, "app.webmanifest"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    open(os.path.join(saida, "sw.js"), "w", encoding="utf-8").write(SW)
    os.makedirs(os.path.join(saida, "img"), exist_ok=True)
    if all(os.path.exists(os.path.join(saida, f"img/app-{n}.png")) for n in (180, 192, 512)): return
    from PIL import Image, ImageDraw, ImageFont
    if d.get("brasao"):  # brasão inteiro sobre branco, dentro da zona que o Android não corta
        im = Image.new("RGB", (1024, 1024), "#FFFFFF"); b = Image.open(os.path.join(saida, "img/brasao.png")).convert("RGBA")
        k = 660 / max(b.size); b = b.resize((round(b.width * k), round(b.height * k)), Image.LANCZOS)
        im.paste(b, ((1024 - b.width) // 2, (1024 - b.height) // 2), b)
        for n in (180, 192, 512): im.resize((n, n), Image.LANCZOS).save(os.path.join(saida, f"img/app-{n}.png"))
        return
    im = Image.new("RGB", (1024, 1024), cor); de = ImageDraw.Draw(im); t = iniciais(nome)
    de.text((512, 500), t, font=ImageFont.truetype("/usr/share/fonts/opentype/inter/Inter-Bold.otf", 480 if len(t) == 1 else 400), fill="#FFFFFF", anchor="mm")
    for n in (180, 192, 512): im.resize((n, n), Image.LANCZOS).save(os.path.join(saida, f"img/app-{n}.png"))

def radios(nome, ops, on=0):
    return '<div class="ops">' + "".join(f'<label><input type="radio" name="{nome}" value="{e(o)}"{" checked" if k == on else ""}>{e(o)}</label>' for k, o in enumerate(ops)) + "</div>"

def vagas(d):
    """Horas de atendimento: de meia em meia hora se couberem em duas filas de quatro, senão de hora a hora."""
    if d.get("vagas"): return d["vagas"]
    m = lambda t: int(t[:2]) * 60 + int(t[3:])
    ab = [(m(a), m(z)) for dd, a, z in d.get("horas", []) if dd == "1-5"] or [(570, 750)]
    for p in (30, 60):
        h = [t for a, z in ab for t in range(a, z - 29, p)]
        if len(h) <= 8: break
    return [f"{t // 60}h{t % 60:02d}" for t in h[:8]]

DIA = [["“A lâmpada da minha rua está fundida”", "O aviso chega com o local e a fotografia", "Comunicar um problema", "ocorrencia"],
       ["“Em que ponto está o meu pedido?”", "Cada pessoa vê o estado com o número do pedido", "Consultar um pedido", "estado"],
       ["Avisos que só estão na porta da junta", "Publicam-se pelo telemóvel, logo no sítio certo", "Publicar um aviso", "publicar"]]

def dia(d):
    """Situações do dia a dia da junta (só do esboço). "dia" no JSON troca as linhas ([situação, resposta, ligação, destino]); false retira. Destinos: ocorrencia, documento, atendimento, estado, publicar."""
    l = d.get("dia", DIA)
    if not l: return ""
    b = X.dia_html([(a, r, c, z, "") if z in ("estado", "publicar") else (a, r, c, "pedido", f' data-abre="{z}"') for a, r, c, z in l], "O que este site pode tratar pela junta")
    return f'<section id="dia"><div class="w"><p class="ante">No vosso dia a dia</p>{b}</div></section>\n'

def pagina(d, slug, A):
    """A = módulo gerar_auto (contraste, contagem, botão "Gostou do esboço?", próximos dias úteis)."""
    cor, ac = A.contraste(d.get("cor", "#1F3F5B"), 7), A.contraste(d.get("acento", "#A3482B"), 5)
    r, g, b = (int(cor[i:i + 2], 16) for i in (1, 3, 5)); tom = lambda k: "#%02X%02X%02X" % tuple(int(x + (255 - x) * k) for x in (r, g, b))
    marca = d.get("marca") or d["nome"]; placa = d.get("placa") or marca.split(" de ", 1)[-1]; prep = e(d.get("prep") or "Freguesia de")
    topo = f'<span>{prep} </span>{e(placa)}' if not d.get("placa_curta") else f'<span>{e(marca)}</span><i>{e(d["placa_curta"])}</i>'
    foto = lambda u: f"background-image:url({u})"
    serv = "".join(f'<li><a href="#{"balcao" if s.get("pedido") else s.get("para", "avisos")}"' + (f' data-abre="{s["pedido"]}"' if s.get("pedido") else "") +
                   f'>{G.ico(s.get("ico", "doc"))}<span><b>{e(s["nome"])}</b><span>{e(s["desc"])}</span></span></a></li>' for s in d.get("servicos") or SERV)
    dsem = d.get("dias_atende") or [1, 2, 3, 4, 5]
    # quatro próximos dias úteis, sem feriados nacionais. O script refaz a lista quando a página abre.
    dias = [x for x in [datetime.date.today() + datetime.timedelta(days=k) for k in range(1, 50)] if (x.weekday() + 1) % 7 in dsem and f"{x.day}/{x.month}" not in FERIADOS][:4]
    dn = "".join(f'<label><input type="radio" name="dia" value="{X.SEM[x.weekday()]}, {x.day} {X.MES[x.month - 1]}"{"" if k else " checked"}><small>{X.SEM[x.weekday()]}</small><b>{x.day}</b><small>{X.MES[x.month - 1]}</small></label>' for k, x in enumerate(dias))
    quadro = lambda x: f'<span class="dia"><small>{X.SEM[x.weekday()]}</small><i>{x.day}</i><small>{X.MES[x.month - 1]}</small></span>'
    tempo, fg = d.get("ipma") or ["Chuva", "reduzido"]
    inc = f'<li><i class="{"ve" if fg == "reduzido" else "la"}"></i><span><b>Perigo de incêndio {e(fg)}</b>Hoje, neste concelho</span></li>' if fg else ""
    avs = d.get("avisos") or AVISOS
    cal = f'<button class="tira cal" type="button">{G.ico("cal")}Juntar ao calendário</button>'
    av = "".join(f'<li data-t="{a["tipo"]}"><div><em>{NOMES[a["tipo"]]}</em>{quadro(X.prox(7)) + "<small class=ex>exemplo</small>" if a["tipo"] == "agenda" else ""}</div><div><b>{e(a["titulo"])}</b><span>{e(a["desc"])}</span>' + (cal if a["tipo"] == "agenda" else "") + '</div></li>' for a in avs)
    filt = '<button type="button" value="todos" aria-pressed="true">Todos</button>' + "".join(f'<button type="button" value="{k}" aria-pressed="false">{n}</button>' for k, n in (("aviso", "Avisos"), ("edital", "Editais"), ("agenda", "Agenda")) if any(a["tipo"] == k for a in avs))
    lug = ""
    if d.get("lugares"):
        L = d["lugares"]
        its = "".join("<div>" + (f'<div class="fo" style="{foto(i["img"])}"></div>' if i.get("img") else "") + f'<b>{e(i["nome"])}</b><span>{e(i["desc"])}</span></div>' for i in L["itens"])
        lug = f'<section id="freguesia"><div class="w"><h2>{e(L["titulo"])}</h2>' + (f'<p class="lead">{e(L["texto"])}</p>' if L.get("texto") else "") + f'<div class="lug{" t3" if len(L["itens"]) == 3 else ""}">{its}</div></div></section>'
    abre = d.get("abre", "ocorrencia")
    abas = "".join(f'<label><input type="radio" name="tipo" value="{k}"{" checked" if k == abre else ""}>{n}</label>' for k, n in (("ocorrencia", "Ocorrência"), ("documento", "Documento"), ("atendimento", "Atendimento")))
    est = ""
    if d.get("horario"):
        est = f'<div class="est"><i></i><span><b>Secretaria</b><span></span><br>{e(d["horario"][0])}</span></div>'
    info = [("pin", d.get("morada") or d["local"])] + [("rel", h) for h in d.get("horario", [])]
    if d.get("telefone"): info.append(("tel", d["telefone"]))
    if d.get("email"): info.append(("msg", d["email"]))
    liga = {"pin": lambda t: "https://www.google.com/maps/search/?api=1&query=" + quote(t), "tel": lambda t: "tel:+351" + t.replace(" ", ""), "msg": lambda t: "mailto:" + t}
    inf = "".join(f"<div>{G.ico(i)}<span>" + (f'<a href="{e(liga[i](t))}"' + (' target="_blank" rel="noopener noreferrer"' if i == "pin" else "") + f">{e(t)}</a>" if i in liga else e(t)) + "</span></div>" for i, t in info)
    uteis = "".join(f'<div>{G.ico("tel")}<span><a href="tel:{n if len(n) == 3 else "+351" + n.replace(" ", "")}">{e(n)}</a> · {e(t)}</span></div>' for n, t in d.get("uteis") or UTEIS)
    op = []
    if d.get("telefone"): op.append((liga["tel"](d["telefone"]), "tel", "Ligar para a junta", d["telefone"] + " · rede fixa nacional", ""))
    if d.get("email"): op.append((liga["msg"](d["email"]), "msg", "Enviar email", d["email"], ""))
    op += [("#balcao", "doc", "Fazer um pedido online", "A qualquer hora", ""), (liga["pin"](d.get("morada") or d["local"]), "pin", "Como chegar", "Abre o mapa", ' target="_blank" rel="noopener noreferrer"')]
    fala = '<div class="fala"><div id="fala"><p>Falar com a junta</p>' + "".join(f'<a href="{e(u)}"{x}>{G.ico(i)}<span><b>{t}</b><small>{e(n)}</small></span></a>' for u, i, t, n, x in op) + f'</div><button type="button" aria-label="Contactar a junta" aria-expanded="false" aria-controls="fala">{G.ico("msg").replace("ico", "ico c", 1)}<svg class="ico x" viewBox="0 0 24 24" aria-hidden="true"><path d="M6 6l12 12M18 6L6 18"/></svg></button></div>'
    lo = d["local"].split(" · "); topo += f'<small class="sb">{e(d.get("etiqueta") or (lo[0] + " · " + lo[-1] if len(lo) > 1 else lo[0]))}</small>'
    cred = ""
    if d.get("creditos"):
        cred = '<br><span style="overflow-wrap:anywhere">Fotografias (recortadas ou reduzidas), Wikimedia Commons: ' + "; ".join(f'<a href="{e(c["foto"])}" rel="noopener">{e(c["autor"])}</a> (<a href="{e(c["url"])}" rel="noopener">{e(c["licenca"])}</a>)' for c in d["creditos"]) + "</span>"
    bra = f'<span class="logo" aria-hidden="true">{iniciais(d.get("placa_curta") or placa)}</span>'
    if d.get("brasao"):
        z = d["brasao"]; bra = '<img src="img/brasao-p.png" width="42" height="44" alt="">'
        cred += f'<br><span>Brasão da freguesia: <a href="{e(z["fonte"])}" rel="noopener">{e(z["de"])}</a>' + (f' (<a href="{e(z["url"])}" rel="noopener">{e(z["licenca"])}</a>)' if z.get("licenca") else "") + "</span>"
    urg = ""
    if d.get("urgente"):
        t, x = d["urgente"]; urg = f'<div class="urg" role="note">{G.ico("alerta")}<div><small>Exemplo de aviso urgente</small><b>{e(t)}</b><p>{e(x)}</p></div></div>'
    ilus = " · fotografias ilustrativas" if d.get("fotos_ilustrativas") else ""
    menu = [("balcao", "Balcão online"), ("avisos", "Avisos e editais")] + ([("freguesia", d["lugares"].get("menu", "A freguesia"))] if lug else []) + [("acesso", "Acessibilidade"), ("contactos", "Contactos")]
    faixa = d.get("aviso_html") or f'<b>Esboço de demonstração</b> preparado pela <a href="https://postigodigital.pt/">Postigo Digital</a> para a {e(d["nome"])} · não é o site oficial{ilus} · <b>tudo ajustável ao vosso gosto</b>'
    js = JS.replace("HORAS", json.dumps(d.get("horas", []))).replace("DESVIO", str(d.get("fuso", 0))).replace("__FER__", json.dumps(FERIADOS)).replace("__DIAS__", json.dumps(dsem))
    mov = anima(d.get("anima")); fundo = f'{foto(d["hero"])};background-position:{e(d.get("hero_pos") or "center")}'
    tit = f'<h1>{e(d["titulo"])}</h1><p>{e(d["sub"])}</p>'
    if d.get("abertura") != "arredondada":
        topo_p = f'<div class="hero ch"><div class="capa mexe"><div class="ft" style="{fundo}"></div>{mov}<div class="w">{tit}</div></div><div class="w"><div class="ln">{urg}{est}</div><ul class="serv">{serv}</ul></div></div>'
    else:
        topo_p = f'<div class="hero"><div class="w"><div class="g"><div class="fo mexe"><div class="ft" style="{fundo}"></div>{mov}</div><div class="tx">{urg}{tit}{est}</div></div><ul class="serv">{serv}</ul></div></div>'
    return f'''<!DOCTYPE html><html lang="pt-PT"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><meta name="robots" content="noindex,nofollow"><meta name="color-scheme" content="only light">
<title>{e(marca)} · Esboço · Postigo Digital</title><link rel="manifest" href="app.webmanifest"><link rel="apple-touch-icon" href="img/app-180.png"><meta name="apple-mobile-web-app-title" content="{e(d.get("placa_curta") or placa)}"><meta name="theme-color" content="#FFFFFF"><style>:root{{--h:{cor};--a:{ac};--c:{tom(.93)};--c2:{tom(.86)}}}{CSS}</style></head><body>
<a class="salta" href="#balcao">Saltar para o balcão online</a>
<div class="aviso">{faixa}</div>
<header><div class="w"><a class="marca" href="#topo">{bra}<span class="nm">{topo}</span></a><a class="btn p" href="#balcao" aria-label="Balcão online">Balcão<span class="ol">online</span></a><button class="mn" type="button" aria-label="Menu" aria-expanded="false" aria-controls="menu"><svg viewBox="0 0 22 22" aria-hidden="true"><path d="M3 6h16M3 11h16M3 16h16"/></svg></button></div>
<nav class="menu" id="menu" aria-label="Secções"><div class="w">{"".join(f'<a href="#{i}">{e(t)}</a>' for i, t in menu)}</div></nav></header>
<main id="topo">
{topo_p}
{dia(d)}<section id="balcao"><div class="w"><h2>Balcão online</h2><p class="lead">Experimente: escolha um pedido e veja como chega à junta.</p><div class="duas">
<form id="pedido" autocomplete="off"><fieldset><legend>O que quer tratar?</legend><div class="abas">{abas}</div></fieldset>
<fieldset data-de="ocorrencia"><legend>O que aconteceu?</legend>{radios("oc", d.get("ocorrencias") or ["Iluminação pública", "Buraco na via", "Lixo ou monos", "Outra"])}</fieldset>
<div data-de="ocorrencia"><label class="lb" for="local">Onde?</label><input class="cp" id="local" name="local" placeholder="Rua, largo ou lugar"><button class="aqui" id="aqui" type="button"><svg viewBox="0 0 24 24" aria-hidden="true"><circle cx="12" cy="12" r="6"/><circle cx="12" cy="12" r="1.6"/><path d="M12 2v4M12 18v4M2 12h4M18 12h4"/></svg><span>Usar a minha localização</span></button><p class="nota" id="aqui-nota" role="status">Só é pedida se carregar no botão. Neste esboço não é enviada nem guardada.</p></div>
<div data-de="ocorrencia"><span class="lb">Fotografia (opcional)</span><label class="aqui" id="foto-b"><input type="file" id="foto" accept="image/*" aria-describedby="foto-nota"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M4 8h3.5L9 5.5h6L16.5 8H20v11H4z"/><circle cx="12" cy="13" r="3.4"/></svg><span>Juntar uma fotografia</span></label><p class="nota" id="foto-nota" role="status">Neste esboço a imagem não sai do seu telemóvel ou computador.</p><button class="tira" id="foto-x" type="button" hidden>Retirar a fotografia</button></div>
<fieldset data-de="documento" hidden><legend>Que documento precisa?</legend>{radios("dc", d.get("documentos") or ["Atestado de residência", "Agregado familiar", "Prova de vida", "Outro"])}</fieldset>
<fieldset data-de="documento" hidden><legend>Como o quer receber?</legend>{radios("en", ["Levantar na secretaria", "Por email"])}</fieldset>
<fieldset data-de="atendimento" hidden><legend>Com quem?</legend>{radios("com", d.get("atende") or ["Secretaria", "Executivo"])}</fieldset>
<fieldset data-de="atendimento" hidden><legend>Que dia prefere?</legend><div class="nd"><button class="an" type="button" aria-label="Dias anteriores"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M15 5l-7 7 7 7"/></svg></button><b role="status"></b><button class="se" type="button">Mais dias<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M9 5l7 7-7 7"/></svg></button></div><div class="ops dts">{dn}</div></fieldset>
<fieldset data-de="atendimento" hidden><legend>A que horas?</legend>{radios("hora", vagas(d)).replace("ops", "ops hrs", 1)}<p class="nota" style="margin-top:8px">As horas riscadas já estão ocupadas.</p></fieldset>
<div><label class="lb" for="nome">Nome</label><input class="cp" id="nome" name="nome" placeholder="Nome de quem pede"></div>
<div><label class="lb" for="resp">Email ou telefone para a resposta</label><input class="cp" id="resp" name="resp" placeholder="Para saber do seu pedido"></div>
<button class="btn p" type="submit">Enviar pedido</button><p class="nota">Formulário de demonstração: nada é enviado nem guardado. Dias, horas e documentos são exemplos.</p></form>
<div class="col"><div class="recibo chega"><h3>Assim chega o pedido à junta</h3><dl><div><dt>Pedido</dt><dd id="r-pedido">Ocorrência</dd></div><div><dt>Assunto</dt><dd id="r-assunto">Iluminação pública</dd></div><div><dt id="r-extra-t">Local</dt><dd id="r-extra">Rua da Escola</dd></div><div><dt>Nome</dt><dd id="r-nome">Maria Santos</dd></div><div><dt>Contacto</dt><dd id="r-resp">maria@exemplo.pt</dd></div><div id="r-foto" hidden><dt>Fotografia</dt><dd></dd></div></dl>
<ol class="fases" id="fases" hidden><li class="on">Recebido</li><li>Em análise</li><li>Resolvido</li></ol><p id="feito" role="status" hidden></p><div class="marcado" id="marcado" hidden>{quadro(dias[0])}<span><b class="mt"></b>{cal}</span></div><p class="nota" style="margin-top:14px">Chega por email, já organizado para responder. O nome e o contacto são inventados.</p></div>
<form class="estado" id="estado" autocomplete="off"><div><h3>Já fez um pedido?</h3><p>Com o número, vê em que ponto está, sem telefonar para a junta. Experimente: envie um pedido e procure-o aqui.</p></div><div><label class="lb" for="num">Número do pedido</label><div class="lin"><input class="cp" id="num" inputmode="numeric" value="127"><button class="btn p" type="submit">Ver estado</button></div></div><div id="est-r" role="status"></div></form></div>
</div></div></section>
<section id="avisos"><div class="w"><h2>Avisos, editais e agenda</h2><p class="lead">Cada publicação fica no seu sítio e continua fácil de encontrar meses depois.</p><div class="avd"><div><div class="filt" role="group" aria-label="Filtrar publicações">{filt}</div><ul class="av">{av}</ul><p class="nota" style="margin-top:12px">{d.get("nota_avisos") or "Publicações de exemplo, só para o esboço."}{" A data da agenda é inventada." if any(a["tipo"] == "agenda" for a in avs) else ""}</p>
<div class="acs"><button class="aqui" type="button" data-ler="avisos" aria-pressed="false">{SOM}<span>Ouvir os avisos</span></button><button class="aqui" id="notif" type="button"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M6 16.5V11a6 6 0 0 1 12 0v5.5l1.5 1.5h-15zM10 20.5h4"/></svg><span>Receber avisos</span></button></div><p class="nota" id="notif-r" role="status">Ao carregar, o telemóvel pede autorização e mostra um aviso de exemplo. Não fica nenhuma inscrição.</p></div>
<div class="col"><div class="recibo ipma"><h3>{"Tempo e perigo de incêndio" if inc else "Avisos do tempo"}</h3><ul><li><i class="am"></i><span><b>Aviso amarelo</b>{e(tempo)}, até às 18h00</span></li>{inc}</ul><p class="nota">Valores inventados. No site final, a informação pode chegar sozinha dos dados do IPMA, com a fonte e a hora. <a href="https://www.ipma.pt/" target="_blank" rel="noopener noreferrer">Ver a informação oficial</a></p></div>
<form id="publicar" autocomplete="off"><div><h3>Do lado da junta: publicar um aviso</h3><p class="nota">Escreve-se no telemóvel e fica logo online. Experimente.</p></div><fieldset><legend>Tipo</legend>{radios("pt", ["Aviso", "Edital", "Agenda"])}</fieldset><div><label class="lb" for="titulo">Título</label><input class="cp" id="titulo" name="titulo" maxlength="80" placeholder="Rua cortada para obras"></div><div><label class="lb" for="texto">Texto curto</label><input class="cp" id="texto" name="texto" maxlength="140" placeholder="Amanhã, das 9h00 às 13h00"></div><label class="sim"><input type="checkbox" name="urgente"><span>É urgente: mostrar também no topo</span></label><button class="btn p" type="submit">Publicar</button><p id="pub-r" class="nota" role="status">Neste esboço, nada é enviado nem guardado.</p></form></div></div></div></section>
{lug}
<section id="acesso"><div class="w"><h2>Para todos lerem e usarem</h2><p>Letra legível, bom contraste e navegação pelo teclado. A página também se ouve, no botão em cima da fotografia. No site final, a declaração de acessibilidade fica aqui, sempre à vista.</p><button class="btn" id="letra" type="button" aria-pressed="false">Aumentar a letra</button></div></section>
<section id="instalar"><div class="w inst"><img src="img/app-192.png" width="72" height="72" alt="" loading="lazy"><div><h2>A junta no ecrã do telemóvel</h2><p>O site instala-se em segundos e abre como uma app, com o ícone da freguesia. Sem passar por uma loja.</p><button class="aqui" id="inst" type="button"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M12 4v11M7.5 10.5L12 15l4.5-4.5M5 19.5h14"/></svg><span>Instalar no telemóvel</span></button><p id="inst-r" role="status"></p></div></div></section>
<section id="contactos"><div class="w"><h2>Contactos</h2><div class="info">{inf}</div><div class="uteis"><h3>Números úteis</h3><div class="info">{uteis}</div></div></div></section>
{"" if d.get("demo") else A.gostou(marca, slug, *([d["gostou"]] if d.get("gostou") else []))}</main>
<footer>{e(d["nome"])} · {e(d["local"])}<br>Esboço preparado pela Postigo Digital · postigodigital.pt{cred}</footer>{"" if d.get("demo") else A.BEACON}
{fala}
<script>{js}</script></body></html>'''
