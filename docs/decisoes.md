# Registro de decisões

Memória do projeto que sobrevive entre sessões na nuvem. Uma entrada por decisão, a mais recente no topo.

## 2026-12-25: Foco no segundo site (preto e branco)

- **Decisão:** o trabalho continua no rascunho "Site arte bolsas padrao" (`15181268`). O laranja (`15176930`) fica parado.
- **Página inicial:** menu e seção de departamentos, destaques, banners, faixa de vantagens, sobre as 3 lojas, perguntas frequentes e cadastro de e-mail. Rodapé preto com letreiro branco, departamentos e endereços.
- **Produto e contato:** saíram os textos de exemplo; o contato ganhou os 3 endereços.
- **Cores:** preto, branco e cinza; vermelho só em desconto.
- **Fotos dos departamentos:** bolsas, mochilas e malas são produtos reais. Carteiras, acessórios e beleza são ilustrativas, até chegarem as fotos reais.
- **Seção sobre a loja:** usa o letreiro em painel preto, no lugar da foto de loja gerada por IA do rascunho laranja. Trocar pela foto real da fachada.
- **WhatsApp:** nenhum texto promete atendimento por WhatsApp até a dona informar o número.
- O menu de departamentos é feito por CSS; apagar o trecho depois de montar o menu no painel.
- Captura em `docs/referencias/rascunho/segundo-site-completo.png`.

## 2026-12-25: Banners e textos no tema antigo

- **Pedido:** preencher os banners do rascunho antigo (`15181268`).
- **Feito:** 2 banners do topo (bolsas e malas) e 2 do meio da página (mochila e transversal), com os produtos reais em fundo cinza-claro e texto preto, para combinar com o tema. Arquivos em `assets/banners/tema-antigo/`. Os textos seguem os do rascunho atual.
- Também trocados os textos de exemplo da faixa preta e do rodapé, incluindo o "há 3 gerações", que era texto de exemplo do tema, sem confirmação no dossiê.
- **Antes de publicar:** a faixa promete 10% no Pix e retirada grátis nas 3 lojas. As duas coisas precisam estar ativas no painel.
- Captura em `docs/referencias/rascunho/tema-antigo-banners.png`.

## 2026-12-25: Letreiro original em preto no tema antigo

- **Pedido:** usar no rascunho antigo (`15181268`) a mesma tipografia do logo da Arte Bolsas.
- **Feito:** letreiro original em preto, sem o fundo laranja, para combinar com a faixa preta do tema. Arquivos: `assets/marca/logo-preto.svg` e `logo-preto.png` (fundo transparente).
- Aplicado por CSS do tema: some sozinho quando um logo for enviado no painel. O logo do painel vale para todos os temas.
- Captura em `docs/referencias/rascunho/tema-antigo-letreiro-preto.png`.

## 2026-12-25: Dois rascunhos do site

- **Pedido:** manter 2 rascunhos, o padrão antigo e o atual, e continuar no atual.
- **Atual:** "Arte Bolsas: layout Lumiá (rascunho)" (`15176930`), com os produtos reais nos banners.
- **Padrão antigo:** "Site arte bolsas padrao" (`15181268`), igual ao Ipanema original publicado (`15175819`): faixa do topo preta com texto branco e "ARTE BOLSAS" em preto. Captura em `docs/referencias/rascunho/tema-antigo-logo-preto.png`.
- **Como foi feito:** a loja está no limite de temas, então o conteúdo desse rascunho foi substituído, com autorização. A versão laranja com a modelo, que estava nele, ficou guardada em `temas/laranja-com-modelo/`.
- Produtos, categorias, preços, Pix e frete são da loja, não do tema: qualquer mudança neles aparece em todos.

## 2026-12-25: Produtos reais nos banners e anúncios

- **Troca das fotos de IA por produtos da loja** nos banners de bolsas e malas, nos 2 banners verticais e em 4 dos 6 criativos (bolsas, transversal, dia a dia, viagem).
- **Origem:** capas de posts do @artebolsasoficial, baixadas pela conta de anúncios da loja. Originais em `assets/fotos-produtos/instagram/`, recortes sem fundo em `assets/fotos-produtos/recortes/`.
- **O que foi editado:** fundo, texto e selo dos posts removidos. A parte de cima da alça da mochila caramelo estava coberta por uma faixa de texto e foi redesenhada. A mala azul está incompleta no original (um selo cobria a roda), por isso aparece sempre atrás da rosa.
- **Continuam com foto de IA:** o banner e o criativo da cliente com a sacola e o criativo de presentes. Também os 8 produtos de demonstração e as fotos de departamento.
- Malas, frasqueiras e mochilas confirmadas no mix pelos posts de novembro de 2026. Confirmar estoque antes de anunciar.
- Pix, retirada na loja e logo do painel não podem ser ativados pelo conector: ficam com a dona da loja.

## 2026-12-25: Letreiro original no logo, banners e criativos laranja

- **Logo oficial: o letreiro original**, com o degradê amarelo, laranja e vermelho e as letras de sempre, em 300 x 90. Substitui a opção A. As letras foram vetorizadas a partir do arquivo original, sem trocar a fonte; as cores do degradê foram medidas nele. Arquivos: `assets/marca/logo-oficial.svg` e `.png`. O símbolo "AB" fica no ícone (`icone-oficial`). Versões descartadas em `assets/marca/tentativas/`.
- **Direção visual:** o fundo do site continua claro; o degradê da marca entra no logo, nos banners e nos anúncios. Texto branco sempre sobre a parte vermelha, por leitura.
- **Banners da home** (`assets/banners/site/`): 3 no topo, com arte separada para celular, e 2 verticais. O texto é editável no tema, não está dentro da imagem.
- **Criativos** (`assets/criativos/`): 6 temas, cada um em feed (1080x1350) e stories (1080x1920).
- **Fotos** (`assets/fotos-campanha/`): 8 fotos geradas por IA. As bolsas são ilustrativas, não são do estoque: trocar por fotos dos produtos reais antes de anunciar um produto específico.
- Descartadas as fotos em que a bolsa lembrava modelos de grife (risco de marca e de reprovação do anúncio).
- Crédito de imagem: ElevenLabs esgotado; as fotos saíram do Higgsfield, que ficou com cerca de 1 crédito.
- Rascunho 15176930.

## 2026-12-24: Logo horizontal 300x90

- A dona pediu logo não redondo, na proporção 300 x 90. Substitui o círculo nos usos do site.
- O símbolo "AB" foi redesenhado em vetor sobre o original, com a mesma forma. Saíram o círculo, o degradê, os contornos e a sombra, que somem ou borram em tamanho pequeno.
- 3 opções em `assets/marca/tentativas/logo-horizontal-simbolo/` (SVG e PNG 1200x360, transparente): A elegante, B colorida, C placa vermelha. A opção A chegou a ser escolhida e depois foi **substituída pelo letreiro original** (ver acima).
- Cores: azul #0000FF, vermelho #E01005, grafite #1E1E24, amarelo #FFD400 (só na C). Letras: Poppins (A e C) e Outfit (B), já convertidas em curvas.
- Tamanhos no site: 300x90 no computador, 200x60 no tablet, 173x52 no celular.
- Na biblioteca de mídia: `@media-lib:1fdd6fc4-390f-4e08-ba69-8c58b8d3c964` (opção A). Rascunho 15176930, revisão `535094da971ad88ad8f50319428adf57`.

## 2026-12-24: Logo, páginas internas e Pix

- Logo sem slogan, recortado em círculo (`assets/marca/arte-bolsas-logo-circulo.png`). Substituído pelo logo horizontal (ver acima).
- Pix com 10% de desconto, decidido pela dona. A ativação é feita no painel; o tema já mostra o preço com desconto quando o meio de pagamento tiver o desconto configurado.

## 2026-12-24: MVP da home para mostrar à dona

- Foco em bolsas e ticket maior. "Tudo por R$ 10" sai da vitrine da home.
- Imagens geradas por IA servem só para a demonstração e serão trocadas por fotos reais antes do lançamento.
- 8 produtos e 6 categorias de demonstração criados e publicados na loja, que ainda não foi lançada. Os produtos são apagados antes do lançamento; as categorias ficam.
- A segunda vitrine passou a mostrar só a categoria Bolsas, para não repetir "Mais vendidas".
- Os textos passaram por copywriting, humanizer e copy-editing, sem números, prazos ou provedores inventados.

## 2026-12-24: Direção visual

- **Decisão:** fundo claro, como na Lumiá. As cores do logo entram só nos destaques: vermelho-laranja (#FD1506 / #FF8904) no botão Comprar, nos selos e na faixa de avisos, e azul (#0000FF) nos títulos e no preço no Pix.
- **Logo:** sem o slogan "Vendendo sempre + barato" (`assets/marca/arte-bolsas-logo-sem-slogan.png`).
- **Da Lumiá copiamos:** o esqueleto, a ordem das seções e o design da página de produto (ver `docs/referencias/lumia/`). Cores e fontes dela ficam de fora.
- **Instagram (captura em `docs/referencias/instagram/`):** 19,8 mil seguidores, 496 posts. Bio: "Tudo o que você ama em um só lugar!". Destaques: Volta às Aulas, Black Arte, Localização, Contato, Acessórios, Maquiagens, Papelaria.

## 2026-12-24: Modelo de construção e revisão do plano

- **Decisão:** trabalhar sobre o tema Ipanema (por seções), já publicado na loja, usando rascunhos editados pelo conector Nuvemshop. Nada de tema programado do zero nem de headless.
- **Por quê:** o conector lê e edita temas por seções com prévia segura, e a dona publica pelo painel. É o caminho mais rápido e com menos risco.
- **Também:** criadas as fases Catálogo e Operação, fases 1 e 2 em paralelo, e filtro Brasil e varejo nas skills de marketing. Detalhes em `docs/PLANO-SKILLS.md`, seção 7.

## 2026-12-24: Instalação e curadoria das skills

- **Decisão:** copiar para `.claude/skills/` só as skills relevantes a um e-commerce na Nuvemshop (44 de mais de 1.700) e declarar os plugins em `.claude/settings.json`.
- **Por quê:** o container da nuvem é efêmero, e cada skill a mais gasta contexto em toda mensagem.
- **Detalhes:** `docs/PLANO-SKILLS.md`.
