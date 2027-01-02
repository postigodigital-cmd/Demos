# DESIGN.md · Esboços da Postigo Digital

Regras de desenho e de conteúdo para todos os esboços em `demo.postigodigital.pt/<slug>/`.
Quem gera um esboço (pessoa ou tarefa agendada) lê isto antes. Os esboços já enviados não mudam.

## 1. Para que serve um esboço

- Mostrar ao prospeto, no telemóvel, como ficaria o site dele, com o nome, os serviços e os contactos verdadeiros.
- Não é o site oficial: a faixa dourada do topo (#E9B25A, letra #1E3227, "Postigo Digital" com link para postigodigital.pt) diz sempre "Esboço de demonstração … não é o site oficial … tudo ajustável ao vosso gosto".
- Antes de fazer um esboço, confirmar no Google que o prospeto não tem site (páginas de marcações contam como site).

## 2. Geradores

Os esboços novos usam `gerar_auto.py` (10 modelos, 2 por tipo, com menu ☰). `gerar.py` e `gerar_local.py` ficam para regenerar os esboços já enviados sem mudar o aspeto.

| Setor | Gerador | Dados |
| --- | --- | --- |
| Alojamentos | `python3 _modelo/gerar.py _modelo/<slug>.json <slug>` | `nome, marca, local, kicker, titulo, sub, hero, k_unid, t_unid, unidades[{nome,desc,img}], preco, t_dest, destaques[], cor, acento, promo?, extra?, avaliacoes?, fotos_ilustrativas?` |
| Negócios, empresas, instituições | `python3 _modelo/gerar_local.py _modelo/<slug>.json <slug>` | `nome, marca, local, kicker, titulo, sub, hero, k_serv, t_serv, servicos[{nome,desc,img?}], marcacoes, t_marcar?, horario[], morada, linguas, cta1, t_dest, destaques[], cor, acento, promo?, extra?, avaliacoes?, fotos_ilustrativas?` |
| **Novos esboços (desde 12/12)**: qualquer tipo | `python3 _modelo/gerar_auto.py _modelo/<slug>.json <slug>` | o mesmo JSON dos geradores atuais, mais `"tipo"` (alojamentos, restauracao, comercio, empresas, instituicoes). Alterna os 2 modelos do tipo: um prospeto novo recebe o que foi menos usado (registo em `_modelo/modelos-usados.json`; o mesmo slug dá sempre o mesmo modelo). `"modelo": "<id>"` força um (refugio, luminosa, balcao, mesa, loja, estudio, empresa, obra, tecnico, freguesia, associacao) ou `--modelo <id>` na linha de comandos |
| Imagem para a mensagem | `python3 _modelo/teaser2.py <slug> <pasta>` | gera `<slug>-email.png` e `<slug>-ig.jpg` (aprovado a 3/12, não mexer) |
| Kit de parceiro | `_modelo/kit/gerar_kit.py` | — |

Fotos: `<slug>/fotos.txt` (`nome URL` por linha) e a Action "Descarregar fotografias das demos" grava em `<slug>/img/`. A Action reduz tudo a 1280 px no máximo com `_modelo/leves.py` (desde 26/12; havia esboços com 30 MB de fotografias). Se juntares fotografias à mão, corre `python3 _modelo/leves.py <slug>`. A Action salta ficheiros que já existem: apagar o antigo no git antes.

## 3. Identidade visual dos esboços

- **Fundo:** papel `#FBF8F2`, creme `#F4EEE3`, texto `#22261F`, texto suave `#6B6F62`.
- **Cor e acento por cliente (Francisco, 28/12: quase todos os esboços saíam castanhos ou laranja):** `cor` (escura: cabeçalho, títulos, botão do topo) e `acento` (botão principal, calendário, etiquetas). Escolhem-se por esta ordem: (1) a cor da marca, registada pela corrida das 9h10 na coluna AC da Prospeção (cor dominante do logótipo ou da foto de perfil); (2) sem cor de marca, a paleta do setor, variando dentro dela: alojamentos de serra, verdes e azul-pedra; de praia ou rio, azuis; de planície, oliva e ocre; restauração e pastelarias, vermelho-vinho, mostarda ou verde-garrafa; cerâmica e artesanato, terracota; beleza e bem-estar, rosa-velho ou verde-salva; organização, limpezas e serviços técnicos, azul ou verde-salva; obras e oficinas, azul-petróleo ou grafite; associações e ranchos, bordô ou azul. Castanho e laranja só quando são a cor da marca ou do material (barro, madeira). O gerador escurece a cor até o botão se ler com texto branco (≥ 4.5:1).
- **Etiqueta junto ao nome (Francisco, 28/12):** `etiqueta` no JSON, sempre preenchida: a atividade em 2 a 4 palavras, tirada da bio ou da notícia (ex.: "Cerâmica artística", "Villas com piscina no Gerês", "Organização de casas"). A localidade passa para a etiqueta do topo da fotografia (`kicker`) e para os contactos. Tem de caber numa linha a 360 px.
- **Logótipo (Francisco, 28/12):** quando a corrida das 9h10 regista na coluna AD da Prospeção o link da imagem do logótipo (foto de perfil do Instagram ou do Facebook, se for um logótipo), a 11h20 acrescenta `logo.png <link>` ao `<slug>/fotos.txt`, faz push, espera pela Action "Descarregar fotografias das demos", faz pull e gera com `"logo": "img/logo.png"`. Sem link, ou se a imagem não descarregar, ficam as iniciais. O logótipo do negócio só entra no esboço para ele.
- **Letra:** títulos em Georgia (serifa, peso normal, 38 px no topo, 29 px nas secções); interface em letra do sistema (-apple-system, Roboto). Nada de letras descarregadas nos esboços (mais rápidos).
- **Topo:** fotografia a toda a largura com gradiente escuro em baixo, etiqueta pequena em maiúsculas espaçadas, título curto (até ~8 palavras), subtítulo de uma ou duas linhas e dois botões (principal + WhatsApp).
- **Cartões:** cantos de 16 px, borda `#ebe3d4`, fotografia 16:10 por cima.
- **Barra fixa em baixo** (aparece depois do topo): ação principal + Contactar (abre WhatsApp, Ligar, Como chegar). No computador é um botão no canto. Ver §8.
- **Cabeçalho (27/12):** logótipo, nome e etiqueta; no telemóvel o botão do cabeçalho sai, porque o mesmo botão já está na fotografia e na barra de baixo.
- **Cabeçalho numa só linha** a 360 px: nome (com mais de 16 letras passa para letra menor em duas linhas, para se ler inteiro) + PT · EN + botão. Qualquer coisa nova no cabeçalho (ex.: menu ☰, pendente 41) tem de caber a 360 px.

## 4. Conteúdo: o que entra e o que não entra

- Nome, serviços, horário, morada e contactos: só os verdadeiros (site, ficha Google, Instagram).
- Fotografias: as do cliente quando dão; senão, fotos livres ilustrativas com `"fotos_ilustrativas": true` (a faixa acrescenta "imagens ilustrativas") e, na mensagem, a nota "fotografias ilustrativas, trocamos pelas vossas". Nunca apresentar fotos de banco como sendo do cliente.
- **Selos de avaliações** (`"avaliacoes": [{"fonte":"Google","nota":"4,9","total":"38"}]`): só com a nota e o número de avaliações vistos na ficha no dia do esboço. Sem número verificado, não se põe. Nunca inventar testemunhos nem notas. Desde 28/12 (Francisco, "muda tarefa"): a corrida das 9h10 regista a avaliação na coluna AE da Prospeção ("Google 4,8 (52) · 29/12"; nos alojamentos também Booking ou Airbnb), só com nota de 4,5 ou mais e 10 ou mais avaliações; a 11h20 copia esses valores para `avaliacoes`, sem arredondar. Sem AE, não há selo.
- **Etiqueta de exemplo (Francisco, 29/12):** os modelos fictícios de `modelos/` mostram "★ 4,8 avaliação de exemplo". A nota é inventada, por isso leva sempre a palavra "exemplo" e nunca o nome Google, Booking ou Airbnb. Nunca entra num esboço de prospeto. A Junta e a Associação não a têm.
- Preços: só "desde … /noite" nos alojamentos, marcado como ilustrativo. Nunca preços da Postigo nem dos módulos (painel de reservas incluído).
- Serviços online por setor: alojamentos = calendário e pedido de reserva direta; negócios = marcações ou encomendas; empresas = pedido de orçamento com fotografias; instituições = ocorrências, marcações, inscrições.
- Nada do número pessoal do Francisco. Contacto da Postigo só no rodapé ("Esboço preparado pela Postigo Digital · postigodigital.pt").
- Tom: calmo, factual, sem "garantido" nem "100%".

## 5. Técnica

- `noindex,nofollow` em todas as páginas; `robots.txt` bloqueia tudo.
- Uma só página HTML, CSS embutido, sem bibliotecas. Imagens em `img/` relativas.
- Cloudflare Web Analytics no fim da página (sabe-se quem abriu).
- Verificar a 360, 390 e 1280 px antes de enviar: cabeçalho numa linha, nada a sair do ecrã, botões com 44 px de altura no mínimo.
- Movimento: só transições curtas (≤ 250 ms) e respeitar `prefers-reduced-motion`.

## 6. Modelos por tipo (pendente 56)

O Francisco gostou de todos (12/12) e decidiu usá-los nos esboços novos para não serem sempre iguais. Desde 16/12 os 2 modelos de cada tipo alternam (`gerar_auto.py` escolhe o menos usado, registo em `_modelo/modelos-usados.json`). `"modelo"` no JSON ou `--modelo` forçam um.


Os 10 modelos (2 por tipo) estão em `modelos/` (comparação em `modelos/index.html`), gerados por `python3 _modelo/gerar_modelos.py`. Negócios fictícios, fotos CC0 (`modelos/creditos.txt`). Estão todos em uso desde 13/12.

Todos têm o menu ☰ (pendente 41): gaveta lateral com as secções, PT · EN passa para a gaveta abaixo de 420 px para o nome do negócio caber. Verificados a 360 px sem nada a sair do ecrã.

| Tipo | Modelo A | Modelo B |
| --- | --- | --- |
| Alojamentos | Refúgio (foto a toda a altura, serifa, tons de terra) | Casa luminosa (claro, letra sem serifa, botões redondos) |
| Restauração | Balcão (bloco de cor + 3 fotos, encomendas com hora de levantamento) | Mesa (escuro e elegante, menu e reserva de mesa) |
| Comércio e serviços | Loja (foto com cartão, grelha de produtos, vales de oferta) | Estúdio (claro, lista de serviços com duração, marcação dia/hora) |
| Empresas | Obra (foto de obra, galeria de trabalhos, orçamento com fotos) | Serviço técnico (azul, 3 passos, pedido de assistência, zonas). Desde 29/12 há um terceiro, Empresa (`modelo_empresa.py`, ver "Modelo das pequenas empresas") |
| Instituições | Junta (balcão online que se experimenta, avisos, agenda; código em `modelo_freguesia.py`) | Associação (atividades, agenda, inscrições, ser sócio) |

## 7. Exemplos dos serviços online (13/12)

Um exemplo fictício por módulo da secção "Serviços online" do site, no mesmo estilo do `exemplo-guia/` (cores da Postigo, faixa "Exemplo fictício", botão "Voltar ao site", rodapé com WhatsApp do negócio). Gerados por `python3 _modelo/gerar_exemplos.py`; não editar os HTML à mão.

- Índice: `exemplos/`. Páginas: `exemplo-reservas`, `exemplo-checkin`, `exemplo-avaliacao` (`?s=empresa` abre a versão empresa), `exemplo-encomendas` (padaria + salão), `exemplo-menu`, `exemplo-vales`, `exemplo-avisos` (`?s=inst` abre a versão instituição), `exemplo-orcamento`, `exemplo-obras`, `exemplo-visita`, `exemplo-ocorrencias`, `exemplo-marcacoes`, `exemplo-inscricoes`, `exemplo-documentos`.
- Todas as páginas em PT e EN (botões PT · EN; abre em EN se o telemóvel estiver em inglês).
- Nomes inventados, fotos CC0 de `modelos/img`, nenhum preço. Os formulários não enviam nada: mostram a confirmação e o que o dono recebe ("Do lado do…").
- Pedido de avaliação: vai para todos os clientes (o Google não permite filtrar quem avalia).

## Teste "Assim chega o pedido" (19/12, aprovado pelo Francisco)
- Os esboços novos de `gerar_auto.py` mostram, logo a seguir ao formulário ilustrativo, um cartão "Assim chega o pedido / a reserva / a encomenda…" com o que o dono recebe (nome, pedido, botões Aceitar/Responder).
- Nomes e dados são ilustrativos e dizem-no. Os botões do cartão não são links.
- Só para esboços novos; os já enviados não se regeneram. Avaliação junto com o teste A/B da pergunta (4/1/2027).

## Reels e stories das funcionalidades (22/12)
- `node _modelo/reels/gerar.js todos` grava os vídeos 9:16 (1080×1920, 30 fps, sem som) e as imagens claras em `ig/dez3/`. Um só: `gerar.js reel-negocios-marcacoes`; só fotogramas para rever: `--fotos 1,5,9` (saem em /tmp/reels).
- Os roteiros estão em `_modelo/reels/roteiros.js`: página de exemplo, legendas e toques, com tempos em segundos. O palco (`palco.html`) mostra a página real dentro de um telemóvel, com "Exemplo fictício" sempre à vista.
- Só páginas `exemplo-*`: sem preços e sem nomes de prospetos.

## Opções novas do gerador (26/12)
- `cta_curto`: texto do botão do cabeçalho e da barra. `icos`: ícones dos modelos Serviço técnico e Junta (nomes em `gerar_modelos.ICO`). `msg_chega`: mensagem de exemplo no modelo Loja. `inscricao`: textos do formulário no modelo Associação (por exemplo, reservas de visitas). `passos` e `pedido`: textos dos três passos e do formulário no modelo Serviço técnico, para serviços sem fotografia (contabilidade, aulas de condução).
- `creditos`: fotografias CC BY e CC BY-SA, com autor e licença no rodapé. `credito_imagem`: a mesma linha na imagem que vai na mensagem, quando a fotografia aparece nela.
- No modelo Mesa (fundo preto) o nome e os títulos ficam claros mesmo com `cor` escura.

## Cenas desenhadas (26/12)
- `node _modelo/reels/cenas/gerar.js <candeeiro|23h47|risco|posts>` grava em `ig/jan2/`. As cenas de fevereiro (`encomendas|guia|documentos`) gravam em `ig/fev/`. As de março (`marcacoes|orcamento|checkin|inscricoes|menu`) gravam em `ig/mar/`. São ilustrações e histórias curtas, para alternar com os vídeos do telemóvel (`gerar.js`) e com os cartões de texto.
- Os vídeos já levam som próprio (`som.py`, sintetizado, sem direitos de terceiros), porque a publicação automática não acrescenta música.
- Mesmas regras: só a paleta da marca, nomes fictícios, "Exemplo fictício" à vista, sem preços. Números inventados dizem "exemplo ilustrativo".
- **Bloco "Gostou do esboço?" (26/12):** o único botão que funciona no esboço. Abre o WhatsApp 923 225 607 com o nome do negócio e a referência `E-<slug>`. O gerador junta-o antes do rodapé; `gostou` no JSON troca a frase. Para esboços já gerados: `python3 _modelo/juntar_botao.py <slug> ...`.
- **Contagem sem as nossas visitas (26/12):** abrir uma vez qualquer esboço com `?nos=1` marca esse navegador e deixa de contar (`?nos=0` desmarca). Os esboços antigos sem o bloco continuam a contar tudo.
- **Vídeo do esboço (26/12):** `node _modelo/reels/esboco.js <slug> ...` grava `<slug>/<slug>-tm.mp4`, 13 segundos, 720x1280, sem som, com os créditos das fotografias no rodapé.

## Revisão dos 10 modelos (26/12)
- Fotografias em tamanho bom (até 900 px) e 13 trocadas por outras que batem certo com o texto; as antigas ficam só para as páginas `exemplo-*`. Lista em `modelos/fotos.txt`, créditos em `modelos/creditos.txt`.
- Todas as cores de texto com contraste ≥ 4,5:1, botões do cabeçalho com 44 px, menu ☰ que fecha com Esc, `<main>`, descrição da página e fotografia do topo carregada primeiro.
- Datas: nos modelos só dias da semana e meses, para não envelhecerem. O calendário passa sozinho para o mês seguinte quando o mês mostrado já acabou.
- O mapa é um desenho com a etiqueta "Mapa ilustrativo".
- Medir antes de fechar uma mudança nos modelos: Lighthouse em telemóvel, desempenho e acessibilidade ≥ 95.

## Modelo das juntas: "freguesia" (26/12; modelo oficial desde 27/12)
- É o modelo de todas as juntas (Francisco, 27/12). `gerar_auto.py` escolhe-o sozinho quando o tipo é `instituicoes` e o nome tem "Junta", "Freguesia" ou "União de Freguesias"; as outras instituições usam o modelo Associação. O modelo "junta" antigo fica só para regenerar esboços já feitos com ele. O código está em `_modelo/modelo_freguesia.py`, com a lista de campos no topo do ficheiro. O exemplo de `modelos/junta/` usa `_modelo/modelo-junta.json`.
- Um JSON simples chega (nome, local, cor, acento, hero, titulo, sub): sem brasão aparecem as iniciais, e a abertura é a fotografia a toda a largura (`"abertura": "arredondada"` dá a outra).
- Calendário (27/12): os dias e as horas do atendimento são quadros, sem fins de semana nem feriados nacionais; a confirmação do atendimento junta-se ao calendário do telemóvel; na agenda, o quadro da data leva sempre "exemplo", porque as festas são verdadeiras e a data não.
- Rende mais quando a junta tem atendimento em mais do que um sítio, requerimentos em PDF, muitas publicações ou património para mostrar.
- O balcão online experimenta-se (ocorrência, documento, atendimento) e mostra ao lado como chega à junta. Nada é enviado nem guardado, e a página diz isso.
- Ocorrência com localização atual (Francisco, 27/12): o botão pede a posição ao navegador só quando se carrega nele; aparece no resumo do pedido com ligação ao mapa. Nada é enviado nem guardado.
- Evoluções de 27/12: fotografia na ocorrência (só no aparelho), contacto para resposta, "Já fez um pedido?" (n.º 127, inventado), telefone, email e morada clicáveis e números úteis (nas ilhas, `uteis` no JSON: não usar SNS 24 nem E-REDES). Avisos por email, inglês e eventos das associações ficam de fora: são as ideias dos seguimentos.
- Instalável no telemóvel (Francisco, 27/12): `app.webmanifest`, ícone com o brasão (ou as iniciais) e secção "A junta no ecrã do telemóvel". Diz-se "instala-se e abre como uma app", nunca "app" sem mais: não está nas lojas, não funciona sem internet nem envia notificações.
- Brasão (Francisco, 27/12): no topo, ao lado do nome, e no ícone. Confirmar que é o da própria freguesia (há nomes repetidos), indicar a fonte no rodapé e manter sempre a faixa "não é o site oficial". Fica nos esboços para a própria junta: em publicações e portefólio, só com o acordo dela.
- Abertura (Francisco, 27/12: "não ficaria melhor o modelo em que a imagem ocupa tudo no início?"): `"abertura":"cheia"` por regra, com título branco sobre a fotografia. Fica a abertura arredondada quando o essencial da fotografia está em baixo, onde o texto a taparia (Correlhã, Proença-a-Velha).
- Movimento, etiqueta e contacto (Francisco, 27/12): `anima` escolhe aves, pétalas ou folhas conforme a freguesia, sempre com botão para parar e desligado para quem pede menos movimento no telemóvel. Por baixo do nome, concelho e região. O botão redondo abre Ligar, Email, Pedido online e Como chegar; no telemóvel só aparece depois de deslizar, para não tapar o aviso urgente.
- Evoluções (Francisco, 27/12: "conseguimos fazer todos os pontos?"): ouvir a página, juntar ao calendário, notificação de exemplo (`sw.js`), publicar um aviso e acompanhar o pedido funcionam só no aparelho de quem experimenta. Os valores do IPMA são inventados e assim identificados: as condições do IPMA excluem fins lucrativos, por isso um esboço nosso não usa os dados verdadeiros. No site de uma junta, citar sempre a fonte e avisar webmaster@ipma.pt.
- Aviso urgente (Francisco, 27/12): `urgente` no JSON, por baixo da fotografia. Leva sempre a etiqueta "Exemplo de aviso urgente" e nunca um lugar real, para ninguém o tomar por verdadeiro.
- Topo (Francisco, 27/12: o nome numa moldura dava um ar antigo): fotografia de cantos redondos ao lado do título, letra sem serifa e quatro cartões de serviço. O nome da terra vai no título e no cabeçalho, nunca numa placa ou moldura. Lugares, festas, horários e documentos só entram se estiverem no site da própria junta; os avisos são sempre exemplos.
- Se a junta já tem balcão virtual próprio (por exemplo, sites da GESAutarquia ou da GesGov), não é bom prospeto para este esboço.

## Modelo das pequenas empresas: "empresa" (29/12)
- Para obra, instalação, oficina e assistência: empresas pequenas em que os pedidos chegam por telefone, incompletos, e alguns ficam sem resposta. Código em `_modelo/modelo_empresa.py`, com a lista de campos no topo; exemplo em `modelos/empresa/` (`_modelo/modelo-empresa.json`). Entra na alternância com Obra e Serviço técnico; como tem menos usos, sai primeiro. `"modelo": "obra"` ou `"tecnico"` continuam a forçar os outros.
- Bloco "No vosso dia a dia" (Francisco, 02/01: "Avança"): três situações do ofício antes do pedido, cada uma com uma ligação para experimentar (pedido, lista "Do vosso lado", visita). Fala do que o site pode tratar, nunca diz que a empresa tem um problema, e só do que o esboço mostra. É só do esboço, não do site final. Campo `dia` no JSON para trocar os textos pelo ofício, ou `false` para o retirar.
- Movimento na abertura do modelo Empresa (Francisco, 02/01: "não tem qualquer movimento"): a aproximação da fotografia era de 9% em 22 s e não se notava; passou a 16% em 13 s. Com soldadura na fotografia, `faiscas` no JSON ([x %, y %, largura/altura]) põe faíscas presas a esse ponto. O botão de parar trava as duas coisas.
- Experimenta-se de verdade: três pedidos (orçamento, assistência, visita), até 4 fotografias, "Assim chega o pedido", fases do pedido e a secção "Do vosso lado", onde o pedido enviado aparece na lista e a empresa o faz avançar. O que muda de um lado muda do outro. Nada é enviado nem guardado.
- Cada ofício pede ajustes: `detalhe` (pergunta própria), `assistencia` (problemas típicos ou `false`), `abre` (separador que aparece primeiro) e `textos` (por exemplo, numa oficina a visita passa a marcação e o local passa a ser o carro). Ver `am3-quality-car-services.json` e `helder-margarido.json`.
- `zonas` e `factos` só com o que está na página ou no Google da empresa. Sem eles, as peças não aparecem. Fora da lista de zonas, a página nunca responde que não: diz para enviar o pedido.
- Botões da capa até às duas margens no telemóvel e os `factos` dentro de uma caixa que entra na fotografia, ou por baixo da caixa da zona (Francisco, 29/12). `_modelo/caixa_destaques.py` faz o mesmo a páginas já geradas.
- "Do vosso lado" é uma lista opcional, com custo próprio: não prometer que vem com o site Essencial.
- O rodapé leva o Livro de Reclamações e o lugar da política de privacidade.

## 8. Melhorias da freguesia nos 10 modelos (27/12)
Pedido do Francisco (27/12): considerar nos modelos os pontos feitos para as juntas. Código em `_modelo/extras.py`, usado por `gerar_modelos.py` e `gerar_auto.py`. Só para esboços novos: os que já existem não se regeneram.

| Peça | Modelos | Porquê |
| --- | --- | --- |
| Fotografia de abertura a toda a largura, com movimento e botão para parar | todos | quatro formas diferentes, para não serem iguais: texto sobre a foto (Refúgio, Mesa, Obra, Associação), foto que se desfaz no fundo claro (Luminosa, Estúdio), foto que entra num bloco de cor (Balcão, Serviço técnico), cartão sobre a foto (Loja); a Junta tem página própria |
| Etiqueta por baixo do nome | todos | o local, ou `etiqueta`; não aparece se repetir o nome |
| Contactos num botão | todos | na barra que já existia, para não haver dois botões por cima da página |
| Aviso em destaque e publicar pelo telemóvel | Balcão, Mesa, Loja, Estúdio, Junta, Associação | quem muda horários, vagas ou novidades; alojamentos e empresas têm pouco para avisar |
| Juntar ao calendário | Refúgio, Luminosa, Balcão, Mesa, Estúdio, Associação | só onde há data; o evento chama-se sempre "Exemplo: …" |
| Acompanhar o pedido | Balcão, Loja, Obra, Serviço técnico, Junta | só onde o pedido passa por fases; "Aceitar" no cartão do dono faz avançar o que o cliente vê |
| Instalar no telemóvel | Balcão, Loja, Estúdio, Junta, Associação | sítios a que se volta muitas vezes. Nunca "app" sem mais |
| Ouvir a página | todos | usa a voz do próprio telemóvel, sem serviços |
| Notificações | nenhum | precisam de um serviço próprio e de o cliente instalar o site; nestes setores o lembrete por WhatsApp faz o mesmo |

- Campos novos, todos opcionais: `anima` (aves, aves-claras, petalas, folhas; sem ele, só a aproximação lenta), `etiqueta`, `hero_pos`, `destaque` ([título, texto], ou `false`), `agenda` no modelo Associação ([[nome, descrição, dia 1-7, "21:00"], ...], ou `false`), `telefone`. Usar `anima` só quando a fotografia tem céu ou jardim, nunca em interiores.
- Os avisos e eventos de exemplo dizem sempre "exemplo". Se não servirem ao negócio, trocar ou retirar com `false`. No modelo Associação com `inscricao` própria (visitas, passeios) já não aparecem.
- Os formulários experimentam-se: escolhem-se opções, o cartão "Assim chega" acompanha, e nada é enviado nem guardado. Ligar e Como chegar só funcionam com o telefone e a morada verdadeiros do cliente.
- No computador a página ocupa a largura toda, com o conteúdo numa coluna de 1000 px.
- Logótipo (Francisco, 27/12: "falta o espaço para o logo"): `logo` no JSON (por exemplo `img/logo.png`, quadrado, até 400 px); sem ele ficam as iniciais na cor do cliente. Usar o logótipo do próprio negócio só no esboço para ele. Serve também para o ícone de instalar.
- Marcações (Francisco, 27/12: não se percebia que havia mais datas): quatro dias de cada vez com o botão "Mais dias" e o intervalo por cima, "livre" ou "cheio" em cada dia, e um dia inteiro de horas em duas filas, com as ocupadas riscadas. Vale para Balcão, Mesa, Estúdio e juntas. Nas juntas, as horas saem do horário verificado ("horas" no JSON), salvo se houver "vagas".
- "Ouvir a página" e "Parar o movimento" são dois ícones pequenos e meio transparentes, juntos em cima da fotografia, à esquerda, em todos os modelos (Francisco, 29/12: "gostei mais dessa opção"; antes havia uma etiqueta com texto). Círculos de 34 px com área de toque de 44 px. O nome aparece ao passar o rato e é lido pelos leitores de ecrã; o ícone muda enquanto lê ou quando está parado. Código único em `extras.py` (`DISCRETO`, `LBL`, `botoes`), usado também por `modelo_freguesia.py` e `modelo_empresa.py`. Os esboços feitos antes trocaram-se com `trocar_botoes.py`, sem os regenerar.
- Calendário (Francisco, 27/12: não gostava da apresentação anterior): nos alojamentos escolhe-se a chegada e a saída e contam-se as noites; as noites ocupadas são inventadas. Nas marcações, os dias são quadrados com dia da semana, número e mês.
- `modelos/index.html` mostra só os 10 modelos em uso. Depois de mudar as aberturas, correr `node _modelo/topos.js` para refazer as miniaturas.

## Caso real Quinta do Circo (30/12)
- `node _modelo/reels/caso.js imagens` e `caso.js reel` gravam em `ig/caso-quinta-do-circo/`, sobre `quinta-do-circo-site/`. Autorizado pelo Francisco (29/12).
- As imagens escondem o nome e os contactos do anfitrião, os preços da casa e as notas das avaliações. Os dados do formulário são inventados. Se o site mudar de aspeto, gerar outra vez.

## Telemóvel em todas as peças (Francisco, 30/12)
- Vale para tudo o que mostra um telemóvel: reels, stories, posts, carrosséis, vídeo do esboço, imagens de email, kit de parceiro e site.
- Proporção de um verdadeiro: altura cerca de 2 vezes a largura (556 × 1136 px no vídeo de 1080 × 1920). Quando a peça corta o telemóvel em baixo, a largura continua a ser essa (556 px em 1080 × 1350), como se o resto existisse. Se faltar espaço, encolhe-se a legenda, não se alarga o telemóvel.
- Leva sempre os símbolos do telemóvel: hora 9:41, câmara, rede, Wi-Fi e bateria. O desenho está num só sítio, `_modelo/moldura.js` (`MOLDURA.barra(cor)`), usado por `palco.html`, `carrosseis.html`, `imagens.html`, `caso.html`, `esboco.js` e `cenas/menu.html`. O kit usa a cópia `kit/barra.svg` e o site `img/barra-tel.svg` e `img/barra-tel-clara.svg`. `teaser2.py` já tinha a sua, aprovada a 3/12.
- Só em imagens, vídeos e publicações que mostram um telemóvel (Francisco, 30/12). As páginas dos esboços e dos sites nunca levam estes símbolos: quem as abre já tem os do próprio telemóvel.
- A barra tem a cor do topo da página (`MOLDURA.corTopo`), com símbolos claros ou escuros conforme o fundo.
- Stories do destaque “exemplos”: `node _modelo/reels/destaque.js` (ig/destaques/). Republicações com abertura e cores novas: roteiros `rep-*`, já com som (ig/rep/).
- Perfil Google: imagens 4:3 (1200 × 900), com o telemóvel inteiro, para não serem cortadas: `node _modelo/reels/google.js` (ig/google/). As páginas `exemplo-*` têm desde 2/1 a mesma escolha de datas dos `modelos/` (chegada e saída com faixa; quatro dias de cada vez com "Mais dias"): mudar uma é mudar a outra.
- Uma peça nova com telemóvel usa a mesma moldura. Antes de entregar, confirmar os dois pontos na imagem final: símbolos e proporção.
- Bloco "No vosso dia a dia" e movimento em todos os modelos (02/01): os outros modelos usam `por_dia` em extras.py (textos em `DIA`, um conjunto por modelo) e a junta usa `DIA` em modelo_freguesia.py. O campo `dia` no JSON é igual ao do modelo Empresa: [situação, resposta, ligação, destino], ou `false`. Destinos: `pedido`, `chega` e `publicar`; na junta `ocorrencia`, `documento`, `atendimento`, `estado` e `publicar`. Com formulário de textos próprios (`pedido` ou `inscricao`) entram as linhas neutras `OUTRO`. A aproximação da fotografia passou a 16% em 13 s em todos.
