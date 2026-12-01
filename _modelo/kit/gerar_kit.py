#!/usr/bin/env python3
"""Kit de parceiro Postigo. Uso: python3 gerar_kit.py "Nome do Parceiro" PARC-CODIGO slug
Gera ../../parceiros/<slug>/ com kit.pdf, kit.png e index.html (noindex).
Precisa: pip install qrcode pillow; google-chrome (ou chromium); pdftoppm."""
import sys, os, shutil, subprocess, urllib.parse, html, tempfile
import qrcode
nome, cod, slug = sys.argv[1], sys.argv[2], sys.argv[3]
aqui = os.path.dirname(os.path.abspath(__file__))
out = os.path.join(aqui, "..", "..", "parceiros", slug); os.makedirs(out, exist_ok=True)
tmp = tempfile.mkdtemp()
for f in os.listdir(aqui):
    if f != "gerar_kit.py": shutil.copy(os.path.join(aqui, f), tmp)
txt = f"Olá! Venho da parte de {nome} (código {cod}). Gostava de saber mais sobre um site / Instagram."
q = qrcode.QRCode(border=1, box_size=12); q.add_data("https://wa.me/351917274312?text=" + urllib.parse.quote(txt)); q.make()
q.make_image(fill_color="#1E3227", back_color="#FFFFFF").save(os.path.join(tmp, "qr.png"))
h = open(os.path.join(tmp, "kit.html"), encoding="utf-8").read().replace("@@NOME@@", html.escape(nome)).replace("@@CODIGO@@", html.escape(cod))
open(os.path.join(tmp, "kit.html"), "w", encoding="utf-8").write(h)
chrome = shutil.which("google-chrome") or shutil.which("chromium") or shutil.which("chromium-browser")
subprocess.run([chrome, "--headless=new", "--no-sandbox", "--disable-gpu", "--no-pdf-header-footer", "--print-to-pdf=" + os.path.join(out, "kit.pdf"), os.path.join(tmp, "kit.html")], check=True, capture_output=True)
subprocess.run(["pdftoppm", "-png", "-r", "150", "-singlefile", os.path.join(out, "kit.pdf"), os.path.join(out, "kit")], check=True)
e = html.escape(nome)
open(os.path.join(out, "index.html"), "w", encoding="utf-8").write(f"""<!DOCTYPE html><html lang="pt-PT"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><meta name="robots" content="noindex"><title>Kit de parceiro · {e} · Postigo Digital</title>
<style>body{{margin:0;background:#1E3227;color:#F3EBDD;font-family:system-ui,sans-serif;text-align:center}}main{{max-width:760px;margin:auto;padding:24px 16px 40px}}img{{width:100%;border-radius:10px;box-shadow:0 10px 30px rgba(0,0,0,.4)}}a.b{{display:inline-block;margin:20px 6px 0;padding:12px 22px;border-radius:99px;background:#E9B25A;color:#1E3227;font-weight:700;text-decoration:none}}a.c{{background:transparent;color:#F3EBDD;border:1px solid #F3EBDD}}p{{color:#C3C8BA}}</style></head>
<body><main><p>Kit de parceiro preparado para <b style="color:#F3EBDD">{e}</b> · código {html.escape(cod)}</p><img src="kit.png" alt="Kit de parceiro Postigo Digital para {e}">
<div><a class="b" href="kit.pdf" download>Descarregar PDF</a><a class="b c" href="kit.png" download>Imagem para WhatsApp</a></div>
<p style="margin-top:28px;font-size:14px">Postigo Digital · <a style="color:#E9B25A" href="https://postigodigital.pt">postigodigital.pt</a> · francisco@postigodigital.pt</p></main></body></html>""")
print("https://demo.postigodigital.pt/parceiros/%s/" % slug)
