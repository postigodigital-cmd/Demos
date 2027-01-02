# Recolhe as visitas da última semana (Cloudflare Web Analytics) para todos os sites da conta.
import os, json, urllib.request, datetime
from esbocos import resumir
T=os.environ["CF_API_TOKEN"]
def req(url, data=None):
    r=urllib.request.Request(url, data=json.dumps(data).encode() if data else None,
        headers={"Authorization":f"Bearer {T}","Content-Type":"application/json"})
    return json.load(urllib.request.urlopen(r, timeout=60))
acc=os.environ.get("CF_ACCOUNT_ID")
if not acc:
    for u in ("https://api.cloudflare.com/client/v4/accounts","https://api.cloudflare.com/client/v4/zones"):
        try:
            r=req(u)["result"]
            if r: acc=r[0]["id"] if "accounts" in u else r[0]["account"]["id"]; break
        except Exception as e: print("falhou",u,e)
if not acc: raise SystemExit("Sem ID de conta: criar o segredo CF_ACCOUNT_ID")
fim=datetime.date.today()-datetime.timedelta(days=1); ini=fim-datetime.timedelta(days=6)
q="""query($a:String!,$i:Date!,$f:Date!){viewer{accounts(filter:{accountTag:$a}){
 rumPageloadEventsAdaptiveGroups(limit:5000,filter:{date_geq:$i,date_leq:$f,bot:0}){
  count sum{visits} dimensions{requestHost requestPath refererHost date}}}}}"""
d=req("https://api.cloudflare.com/client/v4/graphql",{"query":q,"variables":{"a":acc,"i":str(ini),"f":str(fim)}})
if d.get("errors"): raise SystemExit(json.dumps(d["errors"]))
rows=d["data"]["viewer"]["accounts"][0]["rumPageloadEventsAdaptiveGroups"]
# Sites de clientes: este ficheiro é público, por isso os números deles ficam só no painel da Cloudflare.
CLIENTES={"quintadocirco.com","www.quintadocirco.com"}
rows=[r for r in rows if r["dimensions"]["requestHost"] not in CLIENTES]
out={"de":str(ini),"ate":str(fim),"sites":{}}
for r in rows:
    dm=r["dimensions"]; h=dm["requestHost"]; s=out["sites"].setdefault(h,{"visitas":0,"paginas":0,"por_pagina":{},"origens":{},"por_dia":{}})
    s["visitas"]+=r["sum"]["visits"]; s["paginas"]+=r["count"]
    s["por_pagina"][dm["requestPath"]]=s["por_pagina"].get(dm["requestPath"],0)+r["count"]
    o=dm["refererHost"] or "direto"; s["origens"][o]=s["origens"].get(o,0)+r["sum"]["visits"]
    s["por_dia"][dm["date"]]=s["por_dia"].get(dm["date"],0)+r["sum"]["visits"]
out["esbocos"],out["mais_abertos"]=resumir(rows)
os.makedirs("_estatisticas",exist_ok=True)
json.dump(out,open("_estatisticas/ultima-semana.json","w"),ensure_ascii=False,indent=1)
json.dump(out,open(f"_estatisticas/semana-{fim}.json","w"),ensure_ascii=False,indent=1)
print({h:(v["visitas"],v["paginas"]) for h,v in out["sites"].items()})
