# Imagem de "aperitivo" da demo: topo do site dentro de um telemóvel, cortado a meio (não mostra tudo).
# Uso: python3 teaser.py pasta-da-demo saida.jpg
import sys, io
from PIL import Image, ImageDraw, ImageFont
from playwright.sync_api import sync_playwright
slug, out = sys.argv[1], sys.argv[2]
SUB = sys.argv[3] if len(sys.argv) > 3 else "um esboço do novo site, feito com as vossas fotografias"
W, H, SB, K = 390, 844, 44, 2
CREME = (255, 255, 255)
with sync_playwright() as p:
    b = p.chromium.launch()
    pg = b.new_page(viewport={"width": W, "height": H - SB}, device_scale_factor=K, color_scheme="light")
    pg.goto(f"file:///home/claude/demos/{slug}/index.html")
    pg.add_style_tag(content=".aviso,.barra{display:none!important}")
    pg.wait_for_timeout(600)
    shot = Image.open(io.BytesIO(pg.screenshot())).convert("RGB")
    nome = pg.evaluate("document.title.split(' · ')[0]")
    b.close()
F = "/usr/share/fonts/truetype/dejavu/"
def fnt(n, s): return ImageFont.truetype(F + n, s)
# ecrã com barra de estado
tela = Image.new("RGB", (W * K, H * K), (251, 248, 242)); tela.paste(shot, (0, SB * K))
d = ImageDraw.Draw(tela); c = (20, 20, 20)
d.text((34 * K, 12 * K), "9:41", font=fnt("DejaVuSans-Bold.ttf", 16 * K), fill=c)
for i, h in enumerate([5, 8, 11, 14]): d.rectangle([(286 + i * 5) * K, (29 - h) * K, (289 + i * 5) * K, 29 * K], fill=c)
d.rounded_rectangle([336 * K, 16 * K, 362 * K, 29 * K], 3 * K, outline=c, width=2 * K); d.rectangle([339 * K, 19 * K, 355 * K, 26 * K], fill=c)
# tela final 1080x1350 (formato Instagram)
CW, CH = 1080, 1350
base = Image.new("RGB", (CW, CH), CREME); d = ImageDraw.Draw(base)
def centro(t, f, y, cor):
    while d.textlength(t, font=f) > CW - 120: f = ImageFont.truetype(f.path, f.size - 2)
    d.text(((CW - d.textlength(t, font=f)) / 2, y), t, font=f, fill=cor)
centro(nome, fnt("DejaVuSerif.ttf", 56), 70, (35, 35, 35))
centro(SUB, fnt("DejaVuSans.ttf", 30), 145, (110, 105, 95))
# telemóvel: largura 600, cortado em baixo
sw = 600; sh = int(sw * H / W); borda, raio = 20, 70
ecra = tela.resize((sw, sh), Image.LANCZOS)
x0, y0 = (CW - sw) // 2 - borda, 230
fw, fh = sw + 2 * borda, sh + 2 * borda
d.rounded_rectangle([x0 + 6, y0 + 12, x0 + fw + 6, y0 + fh + 12], raio, fill=(225, 218, 205))
d.rounded_rectangle([x0, y0, x0 + fw, y0 + fh], raio, fill=(17, 17, 17))
m = Image.new("L", (sw, sh), 0); ImageDraw.Draw(m).rounded_rectangle([0, 0, sw - 1, sh - 1], raio - borda, fill=255)
base.paste(ecra, (x0 + borda, y0 + borda), m)
# corte suave: o telemóvel desvanece para o creme (só se vê o início)
corte = 1050
fade = Image.new("L", (CW, CH), 0); fd = ImageDraw.Draw(fade)
for y in range(corte - 260, CH):
    a = min(255, int(255 * (y - (corte - 260)) / 260)); fd.line([(0, y), (CW, y)], fill=a)
base.paste(Image.new("RGB", (CW, CH), CREME), (0, 0), fade)
d = ImageDraw.Draw(base)
centro("Veja o esboço completo", fnt("DejaVuSerif-Bold.ttf", 44), corte + 40, (35, 35, 35))
centro("Esboço de demonstração · preparado pela Postigo Digital", fnt("DejaVuSans.ttf", 24), corte + 115, (120, 115, 105))
centro("não é o site oficial", fnt("DejaVuSans.ttf", 22), corte + 150, (150, 145, 135))
base.save(out, quality=82, optimize=True)
base.resize((600, 750), Image.LANCZOS).save(out.replace(".jpg", "-email.jpg"), quality=80, optimize=True)
import os; print(out, os.path.getsize(out)//1024, "KB;", os.path.getsize(out.replace(".jpg","-email.jpg"))//1024, "KB email")
