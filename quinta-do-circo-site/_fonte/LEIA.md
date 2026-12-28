# Site final da Quinta do Circo

- Fonte: `base.html` (esboço aprovado, PT) + `traducoes.py` (EN, FR, ES e políticas de privacidade).
- Gerar: `python3 quinta-do-circo-site/_fonte/gerar.py` → `index.html`, `en/`, `fr/`, `es/`, `img/`, `sitemap.xml`, `robots.txt`.
- Para mudar um texto: muda em `base.html` e a linha correspondente em `traducoes.py`; o gerador falha se algum texto PT deixar de existir.
- Domínio: quintadocirco.pt (`CNAME.final` passa a `CNAME` quando o site for para o seu próprio repositório/alojamento).
- Pré-visualização: https://demo.postigodigital.pt/quinta-do-circo-site/ (os links de partilha e o canonical já apontam para quintadocirco.pt).
