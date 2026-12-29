# Site final da Quinta do Circo

- Fonte: `base.html` (esboço aprovado, PT) + `traducoes.py` (EN, FR, ES e políticas de privacidade).
- Gerar: `python3 quinta-do-circo-site/_fonte/gerar.py` → `index.html`, `en/`, `fr/`, `es/`, `img/`, `sitemap.xml`, `robots.txt`.
- Para mudar um texto: muda em `base.html` e a linha correspondente em `traducoes.py`; o gerador falha se algum texto PT deixar de existir.
- Domínio: quintadocirco.pt (`CNAME.final` passa a `CNAME` quando o site for para o seu próprio repositório/alojamento).
- Pré-visualização: https://demo.postigodigital.pt/quinta-do-circo-site/ (os links de partilha e o canonical já apontam para quintadocirco.pt).

## Melhorias de 29/12 (vindas dos modelos, `_modelo/DESIGN.md` §8)
- Ouvir a página (voz do próprio aparelho) e Parar o movimento, em cima da fotografia, à esquerda.
- Botão de contacto (WhatsApp, Ligar, Email, Como chegar); no telemóvel só aparece depois dos botões da capa.
- Estimativa no pedido de reserva (noites × preço por hóspedes + limpeza + animal), com a estadia mínima; segue no email/WhatsApp.
- Velocidade: fotografia do topo pedida primeiro e recortada para telemóvel, JPEG progressivo, logótipo pequeno, 2.ª foto do topo e fundo da Bouça carregados depois. Lighthouse telemóvel 92 (antes 77), computador 99; acessibilidade 100.
- Fora, de propósito: instalar no telemóvel e notificações (não é sítio a que se volte muitas vezes), avisos e calendário de eventos.
