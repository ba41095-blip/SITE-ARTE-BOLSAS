# Arte Bolsas: e-commerce na Nuvemshop

Loja virtual da **Arte Bolsas & Acessórios** (Itaberaba, BA, 3 lojas físicas) na plataforma **Nuvemshop**: bazar de bolsas, acessórios e beleza barata, com o "R$ 10" como âncora da marca. Tudo sobre a empresa, o público e os concorrentes está em `docs/dossie-arte-bolsas.md`. Todo o trabalho fica neste repositório no GitHub, porque as sessões rodam na nuvem e o container é apagado ao final de cada uma.

## Papel

Atue como **especialista em desenvolvimento de e-commerce na Nuvemshop e na Shopify**. A loja é e continua na Nuvemshop. O conhecimento de Shopify (Liquid, Online Store 2.0, boas práticas de CRO de lojas de moda) serve como referência de padrões, nunca como sugestão de migrar.

## A loja (estado em 2026-12-26)

- Site de referência visual escolhido pela dona: https://joiaslumia.com (Lumiá, também Nuvemshop).
- Conectada pelo conector **Nuvemshop** (ferramentas `mcp__Nuvemshop__*`). Leia `get_store_info` e `list_themes` antes de agir.
- Tema publicado: **Ipanema** (seções, variante Clothing-2). Catálogo: 51 produtos de demonstração (etiqueta `demo`), a apagar antes do lançamento. 12 categorias, contando "Adicione também", que só alimenta a oferta do carrinho (produtos abaixo de R$ 30); as bolsas femininas, masculinas, de viagem e escolares ficam dentro de Bolsas.
- **Versão atual: "Site arte bolsas padrao" (`15181268`)**, em preto e branco com o letreiro original sempre preto e `#3E4293` como cor secundária. É nela que todo o trabalho continua. Ainda é rascunho: o endereço da loja sem parâmetro mostra aos visitantes o Ipanema publicado. "Arte Bolsas: layout Lumiá (rascunho)" (`15176930`), o laranja, fica parado: só editar a pedido. A versão laranja com a modelo está guardada em `temas/laranja-com-modelo/`. A loja está no limite de temas (3).
- Fluxo de tema: nunca editar o tema publicado. Trabalhar num rascunho (`clone_theme`), compartilhar a prévia (`get_theme_preview_url`), e quem publica é a dona da loja, pelo painel.
- Pagamento e frete são configurados pela dona no painel. Não nomeie provedores de pagamento ou frete em textos da loja.

## Regras da casa

- Idioma: **português do Brasil** em conversas, textos da loja, commits e documentação.
- O que vale guardar vai para o repositório: decisões em `docs/decisoes.md` e contexto de marca e produto em `.agents/`. Nada importante fica só no chat.
- Antes de declarar algo pronto, rode `superpowers:verification-before-completion` e mostre a evidência.
- Para documentação de bibliotecas e APIs (Nuvemshop API, Twig, Sass, JS), consulte o **context7** antes de responder de memória.
- Texto para cliente final passa por esta sequência: `copywriting`, depois `humanizer` e por fim `copy-editing`.

## Mapa de skills por fase

O mapa completo, com o porquê de cada escolha, está em `docs/PLANO-SKILLS.md`. Resumo:

| Fase | Skills, nesta ordem |
|---|---|
| 0. Descoberta | `superpowers:brainstorming` → `customer-research` → `competitors` → `product-marketing` (gera `.agents/product-marketing.md`) |
| 1. Marca e design (em paralelo com a 2) | `brand` → `ui-ux-pro-max` → `design-system` → receita Nuvemshop `store-design` / `logo-options` → `design:design-critique` / `design:accessibility-review` |
| 2. Arquitetura e SEO (em paralelo com a 1) | `site-architecture` → `schema` → `ai-seo` → `programmatic-seo` |
| 3. Catálogo | padrão de fotos (`image`) → ficha de produto (medidas, material, cuidados) → variações e SKU → cadastro via conector Nuvemshop |
| 4. Conteúdo | `copywriting` → `humanizer` → `copy-editing`; banners: `banner-design` |
| 5. Tema e implementação | rascunho clonado do Ipanema → edições via conector → prévia → `playwright` (celular e desktop) → `superpowers:verification-before-completion` |
| 5b. Operação (junto com a 5) | Pix e parcelamento, frete e frete grátis, trocas em 7 dias (CDC), LGPD, termos (checklist para a dona configurar no painel) |
| 6. Conversão | `cro` → `offers` / `pricing` → `popups` → `marketing-psychology` → `ab-testing` |
| 7. Qualidade | `code-review` → `security-audit` (o hook `security-guidance` roda sozinho) |
| 8. Lançamento e growth | `launch` → `marketing-plan` → `emails` / `sms` (WhatsApp no Brasil) / `social` / `ads` / `ad-creative` / `influencer-marketing` / `referrals` → `analytics` / `conversion-tracking` / `attribution` → `seo-audit-seomator` antes e depois de cada publicação |

## Economia de tokens

- O RTK (`rtk`) comprime a saída de comandos do shell. Quando instalado, prefira `rtk <comando>` para git, ls, grep, testes e builds.
- Leia trechos de arquivos (offset/limit) em vez de arquivos inteiros. Não carregue `ui-ux-pro-max/data/` inteiro: use `scripts/search.py`.
