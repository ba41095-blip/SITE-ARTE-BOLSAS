# Referência: Lumiá (joiaslumia.com)

Escolhida pela dona para copiar **o esqueleto, a ordem das seções e o design da página de produto**. A aparência (cores e fontes) **não** é para copiar: segue a identidade da Arte Bolsas. Capturas feitas em 24/12/2026, desktop (1366 px) e celular (390 px), salvas nesta pasta.

## Home, de cima para baixo

| # | Lumiá | Seção equivalente no Ipanema |
|---|---|---|
| 1 | Barra de avisos rotativa ("5% no Pix", "Leve 2 e ganhe 10%", garantia) | `announcement-bar` |
| 2 | Cabeçalho: logo à esquerda, busca grande no centro, ícones de Atendimento, Conta e Carrinho; menu centralizado abaixo | `header` (ajustes de posição do logo, busca e navegação) |
| 3 | Carrossel "Destaques" (4 por linha, com setas) | `product-list` |
| 4 | Faixa de confiança com 4 ícones e 2 linhas de texto | `icon-text` |
| 5 | Banner rotativo em largura total | `slideshow` |
| 6 | Carrossel "Lançamentos" | `product-list` |
| 7 | Grade 3x2 de categorias com foto e nome sobreposto | `featured-categories` ou `banners` |
| 8 | "O que dizem nossas clientes" (depoimentos em texto) | `testimonials` |
| 9 | Feed do Instagram | `instagram-feed` |
| 10 | "Oi, eu sou a Vanessa": texto curto da dona | `rich-text` |
| 11 | Rodapé em 4 colunas: marca, Ajuda e políticas, Contato, Redes; faixa de copyright | `footer` |

## Card de produto

Selo de promoção no canto da foto, nome, preço antigo riscado com o preço atual, **preço no Pix em destaque**, "3x de R$ X sem juros" e um fio embaixo. O Ipanema já tem as opções `payment_discount_price` e `product_installments`.

## Página de produto

**Desktop em 2 colunas.** À esquerda, uma foto grande. À direita, nesta ordem:

1. Trilha (Início > Categoria > Produto)
2. Nome
3. Preço antigo riscado e preço atual
4. Preço no Pix
5. Bloco de promoção ("10% OFF comprando 2 ou mais!")
6. Linhas com ícone: parcelas sem juros e desconto no Pix, mais o link "Ver mais detalhes"
7. "Atenção, última peça!"
8. Quantidade e botão COMPRAR
9. Calculadora de frete por CEP
10. 2 selos com ícone: garantia e trocas

**Abaixo das colunas:** descrição longa dividida em títulos (Descrição, Características em lista, Como usar, Compromisso de qualidade, Garantia, Cuidados), botões de compartilhar e o carrossel "Produtos similares". Botão flutuante de WhatsApp.

**No celular:** foto primeiro, depois as informações na mesma ordem.

**Blocos equivalentes no Ipanema (`main-product`):** `product-media`, `product-header`, `product-prices`, `product-discounts`, `product-payment-methods`, `product-stock-alert`, `product-form`, `product-shipping-calculator`, `purchase-info`, `description`, mais as seções `related-products` e `buy-together`.

## O que a Lumiá não tem e o dossiê pede

Vídeo do produto, botão "Tirar dúvida no WhatsApp" com o nome do produto, "Compre junto", vitrine "Tudo por R$ 10", retirada nas 3 lojas e avaliações com foto.
