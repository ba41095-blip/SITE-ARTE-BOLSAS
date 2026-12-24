# Plano de uso das skills: Arte Bolsas

Este documento diz **o que foi instalado, onde, por quê e como as skills trabalham juntas** no projeto da loja Arte Bolsas na Nuvemshop.

## 1. Como a instalação foi feita (e por quê)

As sessões do Claude Code rodam num container na nuvem que é apagado ao fim de cada sessão. Por isso nada foi instalado só "na máquina". Tudo ficou no repositório, em três camadas:

| Camada | Onde fica | Para quê |
|---|---|---|
| **Skills copiadas** | `.claude/skills/` (versionado) | Carregam em toda sessão sem depender de rede. Versão fixa, revisada e com curadoria. |
| **Plugins** | `.claude/settings.json` (`enabledPlugins` + `extraKnownMarketplaces`) | Plugins com MCP, hooks ou agentes. As próximas sessões reinstalam a partir dos marketplaces declarados. |
| **Sincronizados da conta claude.ai** | Já vêm da sua conta | `superpowers`, `frontend-design`, `design`, `canva`, `small-business` etc. **Não foram duplicados**, porque cada skill duplicada gasta contexto e confunde a escolha. |

### Princípio da curadoria

Cada skill instalada coloca a própria descrição no contexto de **toda** mensagem. Instalar tudo (os repositórios somam mais de 1.700 skills) deixaria o Claude mais lento, mais caro e pior na hora de escolher a skill certa. A regra foi: **só entra o que serve a um e-commerce de bolsas na Nuvemshop.**

## 2. Inventário: o que foi instalado de cada repositório

### Desenvolvimento

| Repositório | Situação | Detalhe |
|---|---|---|
| obra/superpowers | ✅ já ativo (sincronizado da conta) | Disciplina de processo: brainstorming, planos, TDD, debug, verificação |
| ComposioHQ/awesome-claude-skills | ✅ `theme-factory` | Coleção com 860+ skills; só o theme-factory serve aqui. O resto é genérico ou duplica o que já existe. |
| upstash/context7 | ✅ plugin `context7` | Documentação atualizada de bibliotecas. **Precisa liberar a rede** (ver seção 6). |
| anthropics/claude-plugins-official | ✅ `playwright`, `code-review`, `security-guidance`, `claude-md-management` | Marketplace oficial registrado. `mercadopago` fica disponível para quando formos configurar pagamento. |
| thedotmack/claude-mem | ⚠️ marketplace registrado, plugin **desligado** | Guarda a memória num banco local (`~/.claude-mem`), que é apagado junto com o container da nuvem. Aqui a memória do projeto vive em `docs/decisoes.md` e `.agents/`. Para usar no seu computador, troque para `true` em `.claude/settings.json`. |

### Design

| Repositório | Situação | Detalhe |
|---|---|---|
| anthropics/claude-code | ✅ `frontend-design` (já sincronizado) e `code-review` | O repositório é o marketplace dos plugins do Claude Code. |
| nextlevelbuilder/ui-ux-pro-max-skill | ✅ `ui-ux-pro-max`, `design-system`, `brand`, `banner-design` | Banco pesquisável de estilos, paletas e tipografia. `ui-styling` (shadcn/Tailwind) e `slides` ficaram de fora porque não se aplicam a temas Nuvemshop. |
| nexu-io/open-design | ⚠️ marketplace registrado, plugin **desligado** | Funciona como servidor MCP que depende de um daemon local (`od`) e de 534 MB de código. No container da nuvem não roda de forma estável. Para usar no seu computador, ative em `.claude/settings.json`. |
| theme-factory (Composio) | ✅ `.claude/skills/theme-factory` | 10 temas prontos e geração de tema sob medida. |

### Marketing e growth

| Repositório | Situação | Detalhe |
|---|---|---|
| seo-skills/seo-audit-skill | ✅ `seo-audit-seomator` + CLI `seomator` | Renomeada porque tinha o mesmo nome (`seo-audit`) da skill do marketingskills. Assim as duas convivem. |
| coreyhaines31/marketingskills | ✅ 35 das 53 skills | Ficaram de fora as voltadas a SaaS e B2B (paywalls, revops, sales-enablement, aso, onboarding, signup, cold-email etc.). |
| anthropics/claude-cookbooks | 📚 referência, nada instalado | São notebooks de exemplo da API do Claude, não skills. Servem se um dia criarmos um atendente com IA para a loja. |
| orchestkit `github-operations` | ✅ `.claude/skills/github-operations` | **Foi removida do orchestkit em 10/12/2026.** O comando `npx skillfish add` falha, então recuperei a última versão do histórico git. Só roda quando você chama `/github-operations`. Neste ambiente de nuvem só a API REST do `gh` funciona (GraphQL é bloqueado). |

### Segurança, tokens e texto

| Repositório | Situação | Detalhe |
|---|---|---|
| cloudflare/security-audit-skill | ✅ `security-audit` | Auditoria de segurança focada em fronteiras de confiança: tokens da API Nuvemshop, scripts de terceiros, webhooks. |
| rtk-ai/rtk | ✅ binário `rtk` (edição OSS, Apache-2.0) | Compressor de saída de comandos que economiza tokens. Compilado do código-fonte, porque o download do release foi bloqueado. |
| blader/humanizer | ✅ `humanizer` | Tira a cara de texto de IA. **Atenção:** os padrões dele foram escritos para inglês. Em pt-BR use como filtro de estilo e depois revise com `copy-editing`. |

## 3. O fluxo de trabalho: como as skills se encadeiam

A ideia central: **skills de processo definem o COMO, skills de domínio executam o O QUÊ, e os arquivos de contexto no repositório ligam umas às outras.**

```
                  ┌──────────────── superpowers (processo) ────────────────┐
                  │ brainstorming → writing-plans → executing/subagent →   │
                  │ TDD → verification-before-completion → code-review     │
                  └────────────────────────────────────────────────────────┘
                                         │ orquestra
   ┌─────────────┬─────────────┬─────────┴───┬──────────────┬─────────────┐
 Fase 0        Fase 1        Fase 2-3       Fase 4         Fase 5-7
 Descoberta    Marca/Design  SEO/Conteúdo   Implementação  Conversão/Growth
   │             │             │              │              │
   ▼             ▼             ▼              ▼              ▼
 .agents/      .agents/      docs/seo/      tema Nuvemshop  docs/growth/
 product-      brand.md      copy/          (código)        campanhas
 marketing.md  design.md
   └───────── lidos por TODAS as skills de marketing e design ──────────┘
```

### O "elo de sincronia": arquivos de contexto compartilhados

As skills de marketing (copywriting, cro, emails, ads...) procuram automaticamente o arquivo **`.agents/product-marketing.md`**, e as de design leem **`.agents/brand.md`** e **`.agents/design.md`**. Esses arquivos são preenchidos **uma vez**, na Fase 0 e na Fase 1. A partir daí, todas as skills escrevem com a mesma voz, o mesmo público e a mesma identidade, sem precisar reexplicar nada a cada sessão. **É isso que faz as skills trabalharem em sincronia.**

### Fase 0: Descoberta (antes de qualquer tela)

1. `superpowers:brainstorming`: perguntas uma a uma sobre o negócio, o público, o diferencial do artesanal, a faixa de preço e a logística.
2. `customer-research`: quem compra bolsa artesanal online e o que essa pessoa teme (qualidade, prazo, troca).
3. `competitors`: 3 a 5 lojas de referência e onde podemos nos diferenciar.
4. `product-marketing`: consolida tudo em `.agents/product-marketing.md`.
5. Decisões registradas em `docs/decisoes.md`.

### Fase 1: Marca e design

1. `brand`: voz, personalidade e manifesto, salvos em `.agents/brand.md`.
2. `ui-ux-pro-max` (via `scripts/search.py --design-system`): paletas, tipografia e padrões de página para moda artesanal. A busca automática dá só um ponto de partida; o brief da Fase 0 refina.
3. `design-system`: tokens (cores, fontes, espaçamentos), salvos em `.agents/design.md`.
4. `theme-factory`: aplica o tema em protótipos e apresentações.
5. `frontend-design`: protótipos HTML da home, da página de produto e do carrinho.
6. `design:design-critique` e `design:accessibility-review`: crítica e acessibilidade (WCAG AA) antes de aprovar.

### Fase 2: Arquitetura e SEO

`site-architecture` (categorias: tiracolo, transversal, clutch, mochila...) → `schema` (Product, Offer, Review, BreadcrumbList) → `ai-seo` (aparecer em respostas de IA) → `programmatic-seo` (páginas por material, cor e ocasião, com moderação).

### Fase 3: Conteúdo

Descrições de produto, "Sobre nós" e políticas: `copywriting` → `humanizer` → `copy-editing`. Imagens e banners: `image` e `banner-design`. Vídeo curto para redes: `video`. Os conectores Canva e Higgsfield, já disponíveis na sua conta, ajudam nas peças visuais.

### Fase 4: Implementação na Nuvemshop

1. `context7`: documentação atual da API e dos temas da Nuvemshop (Twig, Sass, JS).
2. `superpowers:writing-plans`: plano com tarefas pequenas e verificáveis.
3. `superpowers:subagent-driven-development`: tarefas independentes em paralelo (por exemplo, CSS do header e template de produto).
4. `superpowers:test-driven-development`: para scripts, integrações e apps.
5. `playwright`: abre a loja, tira screenshots em celular e desktop e testa o fluxo até o checkout.
6. `superpowers:verification-before-completion`: nada é declarado pronto sem evidência.

### Fase 5: Conversão

`cro` (home, produto, carrinho) → `offers` e `pricing` (frete grátis, kits, parcelamento) → `popups` (captura de e-mail com cupom) → `marketing-psychology` (prova social, escassez real do feito à mão) → `ab-testing`.

### Fase 6: Qualidade e segurança

O hook `security-guidance` alerta automaticamente a cada edição. `code-review` revisa antes de cada merge. `security-audit` audita o que tocar tokens da API, webhooks e scripts de terceiros (pixels, chat).

### Fase 7: Lançamento e growth

`launch` → `marketing-plan` → canais: `emails`, `sms`, `social`, `ads`, `ad-creative`, `influencer-marketing`, `referrals`, `lead-magnets`, `link-building` → medição: `analytics`, `conversion-tracking`, `attribution` → retenção: `churn-prevention` → saúde do site: `seo-audit-seomator`, rodado antes e depois de cada publicação para comparar as duas auditorias.

## 4. Economia de tokens

1. **Curadoria**: menos skills significa menos descrições no contexto de cada mensagem.
2. **RTK**: use `rtk git status`, `rtk ls`, `rtk grep` e similares. Corta muito da saída de comandos.
3. **Busca em vez de leitura**: `ui-ux-pro-max/scripts/search.py` consulta o banco de 3 MB sem carregar o arquivo no contexto.
4. **Contexto compartilhado em arquivo** (`.agents/*.md`): escreve uma vez e economiza a reexplicação em cada sessão.
5. **Subagentes** para buscas amplas: o resultado volta resumido.
6. **`claude-md-management`**: mantém o `CLAUDE.md` enxuto, já que ele carrega em toda sessão.

## 5. Como acionar

- Fale naturalmente ("vamos definir a identidade visual") e o Claude escolhe a skill pela descrição.
- Ou chame direto: `/copywriting`, `/cro`, `/github-operations`, `/seo-audit-seomator`.

## 6. Pendências de ambiente

- **Rede**: o ambiente da nuvem bloqueia `mcp.context7.com`, `context7.com` e a documentação da Nuvemshop (`tiendanube.github.io`). Sem essa liberação o context7 não funciona.
- **Persistência dos binários**: `rtk` e `seomator` foram instalados neste container. Para que existam em toda sessão nova, falta um *setup script* no ambiente.

## 7. Revisão 1 (2026-12-24): ajustes após a revisão crítica

Estes ajustes valem por cima das seções 3 e 4. O resumo atualizado das fases está no `CLAUDE.md`.

1. **Modelo de construção definido.** A loja já existe na Nuvemshop, com o tema **Ipanema** publicado. É um tema por seções, e o conector Nuvemshop consegue lê-lo e editá-lo. Por isso não vamos programar um tema do zero. O trabalho é feito num **rascunho clonado do Ipanema**, editado pelo conector e mostrado em prévia. Quem publica é a dona da loja, pelo painel. O rascunho Acapulco também existe e serve como alternativa de comparação.
2. **Nova fase 3: Catálogo.** Padrão de fotos (fundo, ângulos, bolsa em uso, referência de tamanho), ficha técnica (medidas, material, alças, forro, cuidados), variações de cor e SKU. O cadastro é feito pelo conector (`create_product` ou importação por CSV).
3. **Nova fase 5b: Operação.** Checklist para a dona configurar no painel: Pix e parcelamento, frete e frete grátis, embalagem, política de trocas de 7 dias (CDC), LGPD e termos. As receitas do conector proíbem citar provedores de pagamento ou frete nos textos da loja. Por isso o plugin `mercadopago` **não** será instalado.
4. **Fases 1 e 2 em paralelo.** A pesquisa de concorrentes da Fase 0 alimenta tanto a marca quanto a estrutura de categorias.
5. **Filtro Brasil e varejo nas skills de marketing:**
   - `sms` vira o canal **WhatsApp**. As regras TCPA e A2P da skill são americanas e não se aplicam.
   - `offers` e `marketing-ideas` foram escritas para cursos e SaaS. Aproveitar só o que serve a varejo: kits, brindes, frete grátis acima de um valor, edição limitada real.
   - `humanizer` é calibrado para inglês. Usar como filtro de estilo e fechar sempre com `copy-editing`.
6. **Receitas do conector Nuvemshop** entram no fluxo: `store-setup` (dados da marca), `store-design` (cores, fontes, cabeçalho, rodapé, home) e `logo-options` (logo).
7. **Papel do Claude:** especialista em e-commerce Nuvemshop e Shopify. A Shopify serve só como referência de padrões. A loja fica na Nuvemshop.
8. **Correção de premissa (dossiê recebido).** As seções 3 e 4 partiam de uma suposição: "bolsas artesanais". Ela estava errada. A Arte Bolsas é um **bazar popular** de bolsas, acessórios e beleza a R$ 10, com 3 lojas físicas em Itaberaba (BA). Onde este plano fala em "artesanal", vale o que está em `docs/dossie-arte-bolsas.md`.
