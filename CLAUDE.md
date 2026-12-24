# Arte Bolsas: e-commerce na Nuvemshop

Loja virtual de bolsas artesanais na plataforma **Nuvemshop**. Todo o trabalho fica neste repositório no GitHub, porque as sessões rodam na nuvem e o container é apagado ao final de cada uma.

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
| 1. Marca e design | `brand` → `ui-ux-pro-max` → `design-system` → `theme-factory` → `frontend-design` → `design:design-critique` / `design:accessibility-review` |
| 2. Arquitetura e SEO | `site-architecture` → `schema` → `ai-seo` → `programmatic-seo` |
| 3. Conteúdo | `copywriting` → `humanizer` → `copy-editing`; imagens: `image`, `banner-design` |
| 4. Implementação | `superpowers:writing-plans` → `superpowers:subagent-driven-development` ou `executing-plans` → `superpowers:test-driven-development` → `playwright` (verificação visual) |
| 5. Conversão | `cro` → `offers` / `pricing` → `popups` → `marketing-psychology` → `ab-testing` |
| 6. Qualidade | `code-review` → `security-audit` (o hook `security-guidance` roda sozinho) |
| 7. Lançamento e growth | `launch` → `marketing-plan` → `emails` / `sms` / `social` / `ads` / `ad-creative` / `influencer-marketing` / `referrals` → `analytics` / `conversion-tracking` / `attribution` → `seo-audit-seomator` antes e depois de cada publicação |

## Economia de tokens

- O RTK (`rtk`) comprime a saída de comandos do shell. Quando instalado, prefira `rtk <comando>` para git, ls, grep, testes e builds.
- Leia trechos de arquivos (offset/limit) em vez de arquivos inteiros. Não carregue `ui-ux-pro-max/data/` inteiro: use `scripts/search.py`.
