#!/usr/bin/env python3
"""Gera o site final da Quinta do Circo (PT, EN, FR, ES) a partir de _fonte/base.html.

Uso: python3 quinta-do-circo-site/_fonte/gerar.py
A fonte é o esboço aprovado (PT). Cada língua é uma lista de substituições exatas;
o script falha se algum texto não for encontrado, para nada ficar por traduzir.
"""
import json, os, re, shutil
from traducoes import LINGUAS, PRIV

AQUI = os.path.dirname(os.path.abspath(__file__))
SITE = os.path.dirname(AQUI)
DOMINIO = 'https://quintadocirco.pt'
PASTA = {'pt': '', 'en': 'en/', 'fr': 'fr/', 'es': 'es/'}
HTML_LANG = {'pt': 'pt-PT', 'en': 'en', 'fr': 'fr', 'es': 'es'}
OG_LOCALE = {'pt': 'pt_PT', 'en': 'en_GB', 'fr': 'fr_FR', 'es': 'es_ES'}
WA = 'https://wa.me/351919990379'


def troca(s, a, b, n=None):
    c = s.count(a)
    if c == 0 or (n is not None and c != n):
        raise SystemExit(f'Texto não encontrado ({c}x): {a[:90]!r}')
    return s.replace(a, b)


def seletor(lang, prefixo, pagina=''):
    out = []
    for l in ('pt', 'en', 'fr', 'es'):
        href = prefixo + PASTA[l] + pagina if (prefixo + PASTA[l] + pagina) else './'
        atual = ' aria-current="true" class="on"' if l == lang else ''
        out.append(f'<a href="{href}" hreflang="{l}" lang="{l}"{atual}>{l.upper()}</a>')
    return ' · '.join(out)


def cabeca(lang, t, pagina, titulo, descricao):
    url = DOMINIO + '/' + PASTA[lang] + pagina
    alt = ''.join(f'<link rel="alternate" hreflang="{l}" href="{DOMINIO}/{PASTA[l]}{pagina}">\n' for l in PASTA)
    alt += f'<link rel="alternate" hreflang="x-default" href="{DOMINIO}/{pagina}">\n'
    pre = '../' if lang != 'pt' else ''
    return (f'<link rel="canonical" href="{url}">\n{alt}'
            f'<meta property="og:type" content="website">\n'
            f'<meta property="og:site_name" content="Quinta do Circo">\n'
            f'<meta property="og:locale" content="{OG_LOCALE[lang]}">\n'
            f'<meta property="og:title" content="{titulo}">\n'
            f'<meta property="og:description" content="{descricao}">\n'
            f'<meta property="og:url" content="{url}">\n'
            f'<meta property="og:image" content="{DOMINIO}/img/piscina.jpg">\n'
            f'<meta name="theme-color" content="#24434B">\n'
            f'<link rel="icon" href="{pre}img/favicon.png" type="image/png">\n'
            f'<link rel="apple-touch-icon" href="{pre}img/apple-touch-icon.png">\n')


def dados_google(lang, t):
    d = {
        '@context': 'https://schema.org', '@type': 'LodgingBusiness',
        'name': 'Quinta do Circo', 'url': DOMINIO + '/' + PASTA[lang],
        'description': t['_descricao'], 'image': [DOMINIO + '/img/piscina.jpg', DOMINIO + '/img/casa.jpg'],
        'telephone': '+351919990379', 'email': 'casadocirco@gmail.com',
        'address': {'@type': 'PostalAddress', 'streetAddress': 'Quinta do Circo, Bouça',
                    'postalCode': '6215-121', 'addressLocality': 'Cortes do Meio, Covilhã',
                    'addressRegion': 'Castelo Branco', 'addressCountry': 'PT'},
        'checkinTime': '15:00', 'checkoutTime': '11:00', 'petsAllowed': True,
        'numberOfRooms': 4, 'priceRange': '160–320 €',
        'amenityFeature': [{'@type': 'LocationFeatureSpecification', 'name': n, 'value': True}
                           for n in t['_comodidades']],
        'sameAs': ['https://www.facebook.com/quintadocirco/',
                   'https://www.booking.com/hotel/pt/casas-do-circo.html',
                   'https://www.airbnb.pt/rooms/3172246'],
        'aggregateRating': {'@type': 'AggregateRating', 'ratingValue': '9.6', 'bestRating': '10', 'ratingCount': '20'},
    }
    return '<script type="application/ld+json">' + json.dumps(d, ensure_ascii=False) + '</script>\n'


def js_pedido(t):
    j = t['_js']
    return ("<script>\n(function(){var f=document.getElementById('pedido');if(!f)return;\n"
            "function msg(){var d=new FormData(f);return " + json.dumps(j['titulo'] + '\n\n') +
            "+" + json.dumps(j['nome'] + ': ') + "+d.get('nome')+'\\n'+" + json.dumps(j['email'] + ': ') + "+d.get('email')"
            "+'\\n'+" + json.dumps(j['chegada'] + ': ') + "+d.get('chegada')+'\\n'+" + json.dumps(j['saida'] + ': ') + "+d.get('saida')"
            "+'\\n'+" + json.dumps(j['pessoas'] + ': ') + "+d.get('pessoas')+'\\n'+" + json.dumps(j['animais'] + ': ') + "+d.get('animais')"
            "+(d.get('mensagem')?'\\n\\n'+d.get('mensagem'):'')+(document.getElementById('est')&&!document.getElementById('est').hidden?'\\n\\n'+document.getElementById('est-txt').textContent:'')}\n"
            "f.addEventListener('submit',function(e){e.preventDefault();if(!f.reportValidity())return;var t=msg();\n"
            f"document.getElementById('pedido-wa').href='{WA}?text='+encodeURIComponent(t);f.querySelector('.alt').classList.add('on');\n"
            "location.href='mailto:casadocirco@gmail.com?subject='+encodeURIComponent(" + json.dumps(j['titulo']) +
            ")+'&body='+encodeURIComponent(t)})})();\n</script>")


def pagina_inicial(base, lang, t):
    s = base
    pre = '../' if lang != 'pt' else ''
    # 1) do esboço para o site final (todas as línguas)
    s = re.sub(r'<div class="aviso">.*?</div>\n', '', s, count=1, flags=re.S)
    s = troca(s, '<meta name="robots" content="noindex,nofollow">\n', '', 1)
    s = re.sub(r'<script>\n\(function\(\)\{var f=document\.getElementById\(\'pedido\'\).*?</script>',
               lambda m: js_pedido(t), s, count=1, flags=re.S)
    s = troca(s, 'Esboço preparado pela Postigo Digital · postigodigital.pt',
              t['_credito'] + ' <a href="https://postigodigital.pt/">Postigo Digital</a>', 1)
    s = troca(s, '<a class="marca" href="#">', '<a class="marca" href="./">', 1)
    s = troca(s, '<span class="lang">PT · EN · FR · ES</span>', '<span class="lang">' + seletor(lang, pre) + '</span>', 1)
    s = troca(s, '<div class="lg">PT · EN · FR · ES</div>', '<div class="lg">' + seletor(lang, pre) + '</div>', 1)
    s = troca(s, '<html lang="pt">', f'<html lang="{HTML_LANG[lang]}">', 1)
    # 2) traduções
    if lang != 'pt':
        for a, b in sorted(t['textos'], key=lambda p: -len(p[0])):
            s = troca(s, a, b)
        s = troca(s, 'https://www.booking.com/hotel/pt/casas-do-circo.pt-pt.html', t['_booking'], 1)
        s = troca(s, 'https://www.airbnb.pt/rooms/3172246', t['_airbnb'], 1)
    s = s.replace('?text=Ol%C3%A1%2C%20gostaria%20de%20saber%20a%20disponibilidade%20da%20Quinta%20do%20Circo.',
                  '?text=' + t['_wa'])
    # 3) cabeçalho para o Google e partilhas
    titulo = t['_titulo']
    s = re.sub(r'<title>.*?</title>', f'<title>{titulo}</title>', s, count=1)
    s = re.sub(r'<meta name="description" content="[^"]*">', f'<meta name="description" content="{t["_descricao"]}">', s, count=1)
    s = troca(s, '<style>', cabeca(lang, t, '', titulo, t['_descricao']) + dados_google(lang, t) + '<style>', 1)
    # 4) caminhos nas subpastas
    if pre:
        s = s.replace('src="img/', 'src="../img/').replace('url(img/', 'url(../img/').replace('<link rel="preload" as="image" href="img/', '<link rel="preload" as="image" href="../img/')
    # estilo do seletor de línguas
    s = troca(s, '.menu-m .lg{', '.lang a,.lg a{text-decoration:none;color:inherit}.menu-m .lg a{display:inline-block;padding:4px 6px;border:0;font:600 15px var(--sans);letter-spacing:.08em;color:var(--suave)}.lang a.on,.lg a.on{color:var(--verde);text-decoration:underline;text-underline-offset:3px}\n.menu-m .lg{', 1)
    sobra = [w for w in ('Esboço', 'esboço') if w in s]
    if sobra:
        raise SystemExit(f'{lang}: ainda tem {sobra}')
    return s


def privacidade(base, lang):
    s = base
    p = PRIV[lang]
    pre = '../' if lang != 'pt' else ''
    s = troca(s, '<meta name="robots" content="noindex,nofollow">\n', '', 1)
    s = troca(s, '<html lang="pt">', f'<html lang="{HTML_LANG[lang]}">', 1)
    corpo_ini = s.index('<div class="wrap">')
    corpo_fim = s.index('</body>')
    s = s[:corpo_ini] + '<div class="wrap">\n' + p['corpo'] + '\n</div>\n' + s[corpo_fim:]
    s = re.sub(r'<title>.*?</title>', f'<title>{p["titulo"]} · Quinta do Circo</title>', s, count=1)
    s = troca(s, '<style>', cabeca(lang, LINGUAS[lang], 'privacidade.html', p['titulo'] + ' · Quinta do Circo',
                                   LINGUAS[lang]['_descricao']).replace(f'href="{pre}img/', f'href="{pre}img/') + '<style>', 1)
    return s


def main():
    base = open(os.path.join(AQUI, 'base.html'), encoding='utf-8').read()
    basep = open(os.path.join(AQUI, 'privacidade.html'), encoding='utf-8').read()
    for lang, t in LINGUAS.items():
        d = os.path.join(SITE, PASTA[lang])
        os.makedirs(d, exist_ok=True)
        open(os.path.join(d, 'index.html'), 'w', encoding='utf-8').write(pagina_inicial(base, lang, t))
        open(os.path.join(d, 'privacidade.html'), 'w', encoding='utf-8').write(privacidade(basep, lang))
    # imagens, ícones, sitemap e robots
    img = os.path.join(SITE, 'img')
    os.makedirs(img, exist_ok=True)
    usadas = set(re.findall(r'img/([a-z0-9-]+\.(?:jpg|png))', base)) - {'logo-168.png', 'piscina-m.jpg'} | {'logo.png'}
    for f in usadas:
        shutil.copy2(os.path.join(SITE, '..', 'quinta-do-circo', 'img', f), os.path.join(img, f))
    from PIL import Image
    # fotografias mais leves (só na cópia do site): JPEG progressivo, qualidade 76
    for f in usadas:
        if f.endswith('.jpg'):
            im = Image.open(os.path.join(SITE, '..', 'quinta-do-circo', 'img', f))
            im.convert('RGB').save(os.path.join(img, f), 'JPEG', quality=76, optimize=True, progressive=True)
    logo = Image.open(os.path.join(img, 'logo.png')).convert('RGBA')
    logo.resize((48, 48), Image.LANCZOS).save(os.path.join(img, 'favicon.png'))
    # fotografia do topo para telemóvel: recorte vertical da mesma foto, sem perder resolução
    fp = Image.open(os.path.join(SITE, '..', 'quinta-do-circo', 'img', 'piscina.jpg')).convert('RGB')
    w, h = fp.size; cw = int(h * 0.75); x0 = int((w - cw) * 0.38)
    fp.crop((x0, 0, x0 + cw, h)).save(os.path.join(img, 'piscina-m.jpg'), 'JPEG', quality=74, optimize=True, progressive=True)
    logo.resize((168, 168), Image.LANCZOS).save(os.path.join(img, 'logo-168.png'), optimize=True)
    fundo = Image.new('RGBA', (180, 180), (250, 246, 238, 255))
    fundo.alpha_composite(logo.resize((180, 180), Image.LANCZOS))
    fundo.convert('RGB').save(os.path.join(img, 'apple-touch-icon.png'))
    urls = []
    for pagina in ('', 'privacidade.html'):
        alts = ''.join(f'<xhtml:link rel="alternate" hreflang="{l}" href="{DOMINIO}/{PASTA[l]}{pagina}"/>' for l in PASTA)
        for l in PASTA:
            urls.append(f'<url><loc>{DOMINIO}/{PASTA[l]}{pagina}</loc>{alts}</url>')
    open(os.path.join(SITE, 'sitemap.xml'), 'w', encoding='utf-8').write(
        '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" '
        'xmlns:xhtml="http://www.w3.org/1999/xhtml">\n' + '\n'.join(urls) + '\n</urlset>\n')
    open(os.path.join(SITE, 'robots.txt'), 'w').write(f'User-agent: *\nAllow: /\nSitemap: {DOMINIO}/sitemap.xml\n')
    open(os.path.join(SITE, 'CNAME.final'), 'w').write('quintadocirco.pt\n')
    print('ok:', ', '.join(LINGUAS))


if __name__ == '__main__':
    main()
