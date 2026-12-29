# Troca "Ouvir a página" e "Parar o movimento" pelos ícones pequenos (Francisco, 29/12) em páginas já geradas, sem as regenerar: o resto fica igual.
# Uso, na raiz: python3 _modelo/trocar_botoes.py <slug> [<slug> ...]
import os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import extras as X

PAR = r"\.par\{position:absolute;.*?\}\.parado \.p2\{display:block;fill:#fff\}"
PARA = "lbl(pa,pa.closest('.mexe').classList.toggle('parado'))"
VOZ = ("{b.querySelector('span').textContent='Sem voz em português neste aparelho';return}", "{b.classList.add('diz');b.querySelector('span').textContent='Sem voz em português neste aparelho';return}")

def troca(s):
    def r(a, b):
        nonlocal s
        if s.count(a) != 1: raise ValueError(f"{s.count(a)}x {a[:70]}")
        s = s.replace(a, b)
    def rx(p, b):
        r(re.search(p, s, re.S).group(0), b)
    geral = '<div class="ouve"' in s; junta = "lb=qa('[data-ler]')" in s
    rx(PAR, "")
    if geral:
        rx(r"\.ouve\{position:absolute.*?\.ouve \.ico\{[^}]*\}", "")
        r("\n.cab{flex:1", X.DISCRETO + "\n.mexe{--tb:max(20px,calc(50% - 500px))}\n.cab{flex:1")
        rx(r'<button class="par".*?</button><div class="ouve".*?</button></div>', X.botoes())
        r("@media print{.barra,.par,.mov{", "@media print{.barra,.topo-btns,.mov{")
        rx(r"function\(\)\{var z=pa\.parentNode\.classList\.toggle\('parado'\);[^\n]*?'Parar a animação'\)\}", "function(){" + PARA + "}")
        r("var pa=q('.par');if(pa)", "\n" + X.LBL + "\nvar pa=q('.par');if(pa)")
        r("var ob=q('button',ov),ot=q('span',ob),vez=0;", "var vez=0,le=false;")
        r("sy.cancel();ot.textContent='Ouvir a página'}", "sy.cancel();le=false;lbl(ov,false)}")
        r("ob.onclick=function(){if(ot.textContent!=='Ouvir a página')return cala();sy.cancel();ot.textContent='Parar de ouvir';", "ov.onclick=function(){if(le)return cala();sy.cancel();le=true;lbl(ov,true);")
        return s
    # modelos Junta e Empresa
    rx(r"\.ouve\{position:absolute.*?\.ouve svg\{[^}]*\}", "")
    r("\n:root{color-scheme:only light}\n", X.DISCRETO + "\n.capa{--tb:max(20px,calc(50% - 540px))}\n:root{color-scheme:only light}\n")
    rx(r'<button class="par".*?</button><button class="ouve".*?</button>', X.botoes(' data-ler="pagina"'))
    r("{.fala,.par,.ouve{display:none}}", "{.fala,.topo-btns{display:none}}")
    rx(r"function\(\)\{var z=pa\.parentNode\.classList\.toggle\('parado'\);[^\n]*?'Parar a animação'\)\}", "function(){" + PARA + "}")
    r(*VOZ)
    if junta:
        r("var ss=window.speechSynthesis,vz=0,lb", "\n" + X.LBL + "\nvar le=null;function est(b,on){le=on?b:null;if(b.dataset.on)return lbl(b,on);b.setAttribute('aria-pressed',String(on));b.querySelector('span').textContent=on?'Parar a leitura':'Ouvir os avisos'}\nvar ss=window.speechSynthesis,vz=0,lb")
        r("b.setAttribute('aria-pressed','false');b.querySelector('span').textContent=b.dataset.ler==='avisos'?'Ouvir os avisos':'Ouvir a página'", "est(b,false)")
        r("lb.forEach(function(b){b.hidden=true});else{", "lb.forEach(function(b){b.hidden=true});else{lb.forEach(function(b){b.hidden=false});")
        r("var on=b.getAttribute('aria-pressed')==='true';cala()", "var on=b===le;cala()")
        r("b.setAttribute('aria-pressed','true');b.querySelector('span').textContent='Parar a leitura';", "est(b,true);")
    else:
        r("var ss=window.speechSynthesis,b=q('.ouve'),vz=0;", "\n" + X.LBL + "\nvar ss=window.speechSynthesis,b=q('.ouve'),vz=0,le=false;")
        r("b.setAttribute('aria-pressed','false');b.querySelector('span').textContent='Ouvir a página'", "le=false;lbl(b,false)")
        r("b.hidden=true;else{", "b.hidden=true;else{b.hidden=false;")
        r("var on=b.getAttribute('aria-pressed')==='true';cala()", "var on=le;cala()")
        r("b.setAttribute('aria-pressed','true');b.querySelector('span').textContent='Parar a leitura';", "le=true;lbl(b,true);")
    return s

if __name__ == "__main__":
    for slug in sys.argv[1:]:
        f = os.path.join(slug, "index.html"); s = open(f, encoding="utf-8").read()
        if 'class="topo-btns"' in s: print("já tinha", slug); continue
        n = troca(s); open(f, "w", encoding="utf-8").write(n); print("ok", slug)
