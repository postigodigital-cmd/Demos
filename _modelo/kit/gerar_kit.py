#!/usr/bin/env python3
"""Kit de parceiro Postigo. Uso: python3 gerar_kit.py "Nome do Parceiro" PARC-CODIGO slug [associados]
Com "associados" (entidades e associações, decidido a 6/12): o kit anuncia 10% de desconto para associados.
Gera ../../parceiros/<slug>/ com kit.pdf, kit.png e index.html (noindex).
Precisa: pip install qrcode pillow; google-chrome (ou chromium); pdftoppm."""
import sys, os, shutil, subprocess, urllib.parse, html, tempfile
import qrcode
nome, cod, slug = sys.argv[1], sys.argv[2], sys.argv[3]
assoc = len(sys.argv) > 4 and sys.argv[4] == "associados"
aqui = os.path.dirname(os.path.abspath(__file__))
out = os.path.join(aqui, "..", "..", "parceiros", slug); os.makedirs(out, exist_ok=True)
tmp = tempfile.mkdtemp()
for f in os.listdir(aqui):
    if f != "gerar_kit.py": shutil.copy(os.path.join(aqui, f), tmp)
txt = (f"Olá! Sou associado de {nome} (código {cod}, 10% de desconto). Gostava de saber mais sobre um site / Instagram." if assoc
       else f"Olá! Venho da parte de {nome} (código {cod}). Gostava de saber mais sobre um site / Instagram.")
q = qrcode.QRCode(border=1, box_size=12); q.add_data("https://wa.me/351923225607?text=" + urllib.parse.quote(txt)); q.make()
q.make_image(fill_color="#1E3227", back_color="#FFFFFF").save(os.path.join(tmp, "qr.png"))
h = open(os.path.join(tmp, "kit.html"), encoding="utf-8").read().replace("@@NOME@@", html.escape(nome)).replace("@@BARRA@@", open(os.path.join(aqui, "barra.svg"), encoding="utf-8").read()).replace("@@CODIGO@@", html.escape(cod))
if assoc:
    h = (h.replace("Recomendado por <b>", "Parceria com <b>")
          .replace("<h2>Peça um esboço grátis do seu site</h2>", "<h2>10% de desconto para associados</h2>")
          .replace("Aponte a câmara ao código: abre o WhatsApp com a mensagem já escrita.", "Peça um esboço grátis do seu site: aponte a câmara ao código e o WhatsApp abre com a mensagem já escrita.")
          .replace("Código de recomendação <span>", "Código de associado <span>"))
    assert "10% de desconto" in h and "Código de associado" in h
open(os.path.join(tmp, "kit.html"), "w", encoding="utf-8").write(h)
chrome = shutil.which("google-chrome") or shutil.which("chromium") or shutil.which("chromium-browser")
subprocess.run([chrome, "--headless=new", "--no-sandbox", "--disable-gpu", "--no-pdf-header-footer", "--print-to-pdf=" + os.path.join(out, "kit.pdf"), os.path.join(tmp, "kit.html")], check=True, capture_output=True)
subprocess.run(["pdftoppm", "-png", "-r", "150", "-singlefile", os.path.join(out, "kit.pdf"), os.path.join(out, "kit")], check=True)
e = html.escape(nome)
from PIL import Image
im = Image.open(os.path.join(out, "kit.png")).convert("RGB"); im.thumbnail((900, 1400)); im.save(os.path.join(out, "kit-pre.jpg"), quality=82, optimize=True, progressive=True)
pw, ph = im.size
shutil.copy(os.path.join(aqui, "logo.svg"), out)
open(os.path.join(out, "index.html"), "w", encoding="utf-8").write(f"""<!DOCTYPE html><html lang="pt-PT"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><meta name="robots" content="noindex"><meta name="color-scheme" content="light only"><title>Kit de parceiro · {e} · Postigo Digital</title>
<style>:root{{color-scheme:light only}}body{{margin:0;background:#fff;color:#1E3227;font-family:system-ui,-apple-system,sans-serif;text-align:center}}main{{max-width:620px;margin:auto;padding:22px 16px 36px}}h1{{font-size:21px;line-height:1.3;margin:4px 0 6px}}.cod{{display:inline-block;background:#F1EEE6;border-radius:99px;padding:5px 14px;font-weight:700;font-size:14px;letter-spacing:.5px}}p{{color:#4A5A50;font-size:16px;line-height:1.45;margin:14px 0}}.kit{{display:block;width:100%;height:auto;aspect-ratio:{pw}/{ph};background:#F1EEE6;border-radius:12px;box-shadow:0 6px 24px rgba(30,50,39,.18);margin:18px 0 6px}}a.b{{display:inline-block;margin:14px 5px 0;padding:13px 22px;border-radius:99px;background:#1E3227;color:#fff;font-weight:700;text-decoration:none}}a.c{{background:#fff;color:#1E3227;border:2px solid #1E3227}}.pe{{margin-top:26px;font-size:14px;color:#6B776F}}.pe a{{color:#1E3227}}</style></head>
<body><main><img src="logo.svg" alt="Postigo Digital" style="height:34px" onerror="this.remove()"><h1>Kit de parceiro preparado para {e}</h1><span class="cod">Código {html.escape(cod)}</span>
<p>{"Partilhe-o com os vossos associados: têm 10% de desconto com este código, e o código QR leva-os diretamente ao nosso WhatsApp, já com o vosso nome e código." if assoc else "Partilhe-o com os seus clientes: o código QR leva-os diretamente ao nosso WhatsApp, já com o vosso nome e código."}</p>
<img class="kit" src="kit-pre.jpg" width="{pw}" height="{ph}" alt="Kit de parceiro Postigo Digital para {e}">
<div><a class="b" href="kit.pdf" download>Descarregar PDF</a><a class="b c" href="kit.png" download>Imagem para WhatsApp</a></div>
<p class="pe">Postigo Digital · <a href="https://postigodigital.pt">postigodigital.pt</a> · francisco@postigodigital.pt</p></main></body></html>""")
print("https://demo.postigodigital.pt/parceiros/%s/" % slug)
