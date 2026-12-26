# Junta o bloco "Gostou do esboço?" e a contagem sem as nossas visitas a esboços já gerados, sem os regenerar.
# Uso: python3 _modelo/juntar_botao.py <slug> [<slug> ...]
import json, re, sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import gerar_auto as A
RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
for slug in sys.argv[1:]:
    d = json.load(open(f"{RAIZ}/_modelo/{slug}.json", encoding="utf-8"))
    f = f"{RAIZ}/{slug}/index.html"; h = open(f, encoding="utf-8").read()
    h = re.sub(r'<section id="gostou".*?</section>', "", h, flags=re.S)
    if h.count("<footer>") != 1: raise SystemExit(f"{slug}: rodapé inesperado")
    h = h.replace("<footer>", A.gostou(d.get("marca") or d["nome"], slug, *([d["gostou"]] if d.get("gostou") else [])) + "<footer>")
    h, n = re.subn(r"<!-- Cloudflare Web Analytics -->.*?<!-- End Cloudflare Web Analytics -->", lambda _: A.BEACON, h, flags=re.S)
    if n != 1: raise SystemExit(f"{slug}: contagem inesperada")
    open(f, "w", encoding="utf-8").write(h); print("ok", slug)
