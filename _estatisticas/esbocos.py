# Visitas de cada esboço, por dia e por origem, e a lista curta dos mais abertos da semana.
# Só usa o que já é público (endereço do esboço e contagens): nunca juntar aqui notas nem contactos.
import os
RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SEM_JSON = {"quintal-do-forno", "filarmonica-crestuma"}  # esboços antigos, sem ficheiro em _modelo

def e_esboco(slug):
    return slug in SEM_JSON or (os.path.isfile(f"{RAIZ}/_modelo/{slug}.json") and os.path.isdir(f"{RAIZ}/{slug}"))

def e_meta(origem):
    return origem.endswith(("facebook.com", "instagram.com"))

def resumir(rows, maximo=5):
    """rows: linhas da Cloudflare. Devolve (esbocos, mais_abertos)."""
    esb = {}
    for r in rows:
        d = r["dimensions"]
        slug = d["requestPath"].strip("/").split("/")[0]
        if d["requestHost"] != "demo.postigodigital.pt" or not e_esboco(slug): continue
        o = d["refererHost"] or "direto"
        if o == d["requestHost"]: o = "interno"
        s = esb.setdefault(slug, {"total": 0, "meta": 0, "outras": 0, "por_dia": {}, "origens": {}})
        s["total"] += r["count"]
        if o != "interno": s["meta" if e_meta(o) else "outras"] += r["count"]
        s["por_dia"][d["date"]] = s["por_dia"].get(d["date"], 0) + r["count"]
        s["origens"][o] = s["origens"].get(o, 0) + r["count"]
    for s in esb.values(): s["por_dia"] = dict(sorted(s["por_dia"].items()))
    # Candidatos: 1+ visita de fora da Meta, ou 3+ da Meta (esta abre sozinha os links das mensagens).
    # O desconto de 2 por mensagem enviada faz-se na folha, que é onde se sabe o que foi enviado.
    cand = [k for k, s in esb.items() if s["outras"] >= 1 or s["meta"] >= 3]
    cand.sort(key=lambda k: (-esb[k]["outras"], -len(esb[k]["por_dia"]), -esb[k]["total"], k))
    return dict(sorted(esb.items())), cand[:maximo]
