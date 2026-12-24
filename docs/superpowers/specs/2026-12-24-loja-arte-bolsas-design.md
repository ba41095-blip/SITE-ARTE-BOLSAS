# Loja virtual Arte Bolsas: design da home e da página de produto

Data: 24/12/2026. Situação: aguardando aprovação da dona.

## Objetivo

Montar a loja na Nuvemshop com o **esqueleto e a ordem de seções da Lumiá** (joiaslumia.com) e a **página de produto no mesmo desenho**, com a identidade da Arte Bolsas: bazar popular de Itaberaba, "R$ 10" como âncora, tom "de amiga para amiga".

## Como vamos construir

- Tema **Ipanema** (o publicado), trabalhando num **rascunho clonado**. O tema publicado não é editado.
- Só seções e blocos que o Ipanema já tem (mapa em `docs/referencias/lumia/README.md`). Sem código novo nesta etapa.
- A prévia vai para a dona, e quem publica é ela, pelo painel.

## Identidade visual

- **Fundo claro** (branco ou quase branco), como na Lumiá.
- **Vermelho-laranja** (#FD1506 → #FF8904, do logo) só no que pede clique: botão Comprar, selos de promoção, faixa de avisos.
- **Azul** (#0000FF, do logo) nos títulos de seção e no preço no Pix.
- Texto em cinza-escuro, nunca azul puro em parágrafos.
- **Logo:** `assets/marca/arte-bolsas-logo-sem-slogan.png`, sem a frase "Vendendo sempre + barato".
- Fontes: escolher entre as opções do Ipanema uma sans-serif encorpada para títulos e uma neutra para o texto. A decisão final sai do `get_store_design`.
- Fotos: o estilo do Instagram (produto na mão, na loja, com luz) funciona nos banners. Nos cards de produto, foto de fundo limpo.

## Home, de cima para baixo

| # | Seção | Conteúdo da Arte Bolsas | Seção do Ipanema |
|---|---|---|---|
| 1 | Faixa de avisos rotativa | Retirada grátis nas 3 lojas · desconto no Pix · troca na loja | `announcement-bar` |
| 2 | Cabeçalho | Logo, busca grande, Atendimento (WhatsApp), Conta, Sacola | `header` |
| 3 | Menu | Tudo por R$ 10 · Bolsas · Maquiagem e beleza · Acessórios · Mochilas e malas · Papelaria · Presentes | menu criado pela dona no painel |
| 4 | Destaques | Carrossel de produtos | `product-list` |
| 5 | Faixa de confiança | 4 ícones: 3 lojas em Itaberaba · desconto no Pix · troca na loja física · atendimento no WhatsApp | `icon-text` |
| 6 | Banner da campanha | Largura total, até 3 slides (ex.: Volta às Aulas, Natal) | `slideshow` |
| 7 | **Tudo por R$ 10** | Carrossel. Ocupa o lugar dos "Lançamentos" da Lumiá | `product-list` |
| 8 | Departamentos | Grade 3x2 com foto e nome sobreposto | `featured-categories` |
| 9 | O que dizem nossas clientes | Depoimentos reais (pedir prints à dona) | `testimonials` |
| 10 | Instagram | @artebolsasoficial | `instagram-feed` |
| 11 | Quem somos | Texto curto: 3 lojas no Centro de Itaberaba, endereços | `rich-text` |
| 12 | Rodapé | Marca · Ajuda e políticas · Contato e endereços · Redes | `footer` |

## Card de produto

Selo de promoção no canto da foto · nome · preço antigo riscado e preço atual · **preço no Pix em destaque** · parcelas sem juros. Configurações já existentes no Ipanema: `payment_discount_price`, `product_installments`.

## Página de produto

Desktop em 2 colunas. **À esquerda:** foto grande e miniaturas, com vídeo quando houver (`product-media`). **À direita, nesta ordem:**

1. Trilha (Início > Departamento > Produto)
2. Nome
3. Preço antigo e atual, e o preço no Pix
4. Promoção da vez (ex.: "Leve 2, ganhe X%"), se houver
5. Parcelas sem juros e desconto no Pix
6. Cores com foto (variações)
7. "Atenção, última peça!" (aviso de estoque)
8. Quantidade e botão **COMPRAR**
9. **Tirar dúvida no WhatsApp**, com o nome do produto já na mensagem
10. Frete pelo CEP e retirada na loja
11. 2 selos: troca na loja física e compra segura

**Abaixo:** descrição com títulos fixos (Características: medidas, o que cabe, material · Como usar · Cuidados) · **Compre junto** (`buy-together`) · Produtos similares (`related-products`).

**No celular:** foto primeiro, depois a mesma ordem.

O `templates/pages/product.json` do Ipanema já traz quase tudo nessa ordem. Faltam ajustes: galeria em carrossel no lugar da grade, botão de WhatsApp, selos com texto real e títulos de seção em português.

## O que depende da dona

- **No painel:** ativar o Pix com desconto, a retirada nas 3 lojas e o menu com os departamentos.
- **Material:** fotos dos produtos e preços (catálogo hoje vazio), depoimentos de clientes, número de WhatsApp de vendas e banners da campanha.

## Fora desta etapa

Avaliações com foto (precisam de app), pixel da Meta e GA4, SEO e textos finais. Os textos passam por `copywriting` → `humanizer` → `copy-editing`.

## Critério de pronto

Prévia do rascunho conferida no celular (390 px) e no desktop (1366 px) com Playwright: todas as seções da tabela aparecem na ordem, sem nenhum texto de exemplo do tema.

---

## Revisão 1 (24/12/2026): MVP para mostrar à dona

**Pedido:** o foco é **bolsas e produtos de ticket maior**. A loja não pode parecer amadora: tem que estar acima da média, à altura de uma marca com muitos anos de mercado. Todos os banners e imagens são recriados. Por enquanto é um **MVP para a dona ver como ficaria**.

**O que muda em relação à versão anterior:**
- "Tudo por R$ 10" deixa a vitrine principal e vira só mais um departamento no menu. Sai também o "preço de bazar" dos textos.
- Visual mais sóbrio: fundo branco e bege-claro, fotos editoriais e muito respiro. O vermelho fica só no botão Comprar e nos selos. O azul fica nos detalhes.
- Imagens geradas por IA servem **só para a demonstração**. Antes do lançamento, entram fotos reais dos produtos da loja.

**Home do MVP, de cima para baixo:**

1. Faixa de avisos
2. Cabeçalho com menu de departamentos: Bolsas · Mochilas · Malas de viagem · Carteiras · Acessórios · Beleza
3. **Banner principal** com 3 slides: Coleção de bolsas, Malas de viagem e Presentes
4. **Departamentos**: grade de 6 imagens com o nome de cada um
5. **Mais vendidas** (carrossel de produtos)
6. **Banner duplo**: "Para o dia a dia" e "Para viajar"
7. **Lançamentos** (carrossel)
8. Faixa de confiança (4 ícones)
9. **Sobre a Arte Bolsas**: foto e texto da história, com as 3 lojas
10. **Perguntas frequentes**: entrega, retirada, troca, pagamento e prazo
11. Rodapé com as páginas institucionais: Sobre nós, Trocas e devoluções, Perguntas frequentes, Política de privacidade e Contato

**Limites do MVP:**
- As páginas institucionais são criadas pela dona no painel. Este conector não cria páginas.
- Com o catálogo vazio, os carrosséis mostram "Produto de exemplo, R$ 1.000". Para a demonstração convencer, precisam de produtos de vitrine.
