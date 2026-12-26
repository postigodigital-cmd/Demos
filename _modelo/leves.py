"""Fotografias leves: reduz as de */img/ que passam de 1280 px (ou pesam demais) sem mudar nomes nem o aspeto das páginas.
Uso: python3 _modelo/leves.py [pasta ...]   (sem pastas: todos os esboços). Corre também na Action "Descarregar fotografias das demos".
Pode correr as vezes que for preciso: uma fotografia já tratada não volta a ser comprimida."""
import glob, io, os, sys
from PIL import Image, ImageOps

RAIZ = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
MAX, QUAL, PESO = 1280, 74, 200 * 1024
MAX_PASTA = {"modelos": 900}  # também usadas em tamanho pequeno nas páginas exemplo-*

def tratar(f):
    lim = MAX_PASTA.get(os.path.basename(os.path.dirname(os.path.dirname(os.path.abspath(f)))), MAX)
    antes = os.path.getsize(f)
    try:
        im = Image.open(f); im.load()
    except Exception as x:
        print("ignorada", f, x); return 0
    if im.mode not in ("RGB", "L"): return 0  # PNG com transparência fica como está
    grande = max(im.size) > lim
    if im.format == "JPEG" and not grande and (antes < PESO or im.info.get("progressive")): return 0
    icc = im.info.get("icc_profile")
    im = ImageOps.exif_transpose(im)  # a rotação da câmara passa para a própria imagem
    im.thumbnail((lim, lim), Image.LANCZOS)
    b = io.BytesIO(); im.save(b, "JPEG", quality=QUAL, optimize=True, progressive=True, **({"icc_profile": icc} if icc else {}))
    if b.tell() >= antes: return 0
    open(f, "wb").write(b.getvalue())
    return antes - b.tell()

if __name__ == "__main__":
    pastas = sys.argv[1:] or [os.path.dirname(p) for p in glob.glob(os.path.join(RAIZ, "*", "img"))]
    fs = [f for p in pastas for f in sorted(glob.glob(os.path.join(p, "img", "*"))) if f.lower().endswith((".jpg", ".jpeg"))]
    g = [tratar(f) for f in fs]
    print(f"{sum(1 for x in g if x)} de {len(fs)} fotografias reduzidas, menos {sum(g) / 1048576:.1f} MB")
