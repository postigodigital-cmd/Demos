# Modelo Empresa (Francisco, 29/12): botões da capa até às duas margens no telemóvel e uma caixa à volta dos destaques (`factos`).
# Altera páginas já geradas sem as regenerar. Uso, na raiz: python3 _modelo/caixa_destaques.py <ficheiro.html> [...]
import sys

TROCAS = [
    (".capa .cts{display:flex;flex-wrap:wrap;gap:10px;margin-top:22px}",
     ".capa .cts{display:flex;flex-wrap:wrap;gap:10px;margin-top:22px}@media(max-width:619px){.capa .cts .btn{flex:1 1 auto;padding-left:12px;padding-right:12px}}"),
    (".fct{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:22px 18px;list-style:none;padding:34px 0 6px}",
     ".fct{position:relative;z-index:3;display:grid;margin-top:-34px;padding:4px 18px;list-style:none;border-radius:18px;background:#fff;border:1px solid #D3D9DD;box-shadow:0 10px 30px rgba(20,25,30,.12)}.zona+.fct{margin-top:16px;box-shadow:none}.fct li{padding:14px 0}.fct li+li{border-top:1px solid #E3E7EA}"),
    (".fct{grid-template-columns:repeat(auto-fit,minmax(150px,1fr))}",
     ".fct{grid-template-columns:repeat(auto-fit,minmax(150px,1fr));padding:22px 8px}.fct li{padding:0 18px}.fct li+li{border-top:0;border-left:1px solid #E3E7EA}"),
]

if __name__ == "__main__":
    for f in sys.argv[1:]:
        s = open(f, encoding="utf-8").read()
        if ".capa .cts .btn{flex:1" in s: print("já tinha", f); continue
        for a, b in TROCAS:
            if s.count(a) != 1: raise SystemExit(f"{f}: {s.count(a)}x {a[:60]}")
            s = s.replace(a, b)
        open(f, "w", encoding="utf-8").write(s); print("ok", f)
