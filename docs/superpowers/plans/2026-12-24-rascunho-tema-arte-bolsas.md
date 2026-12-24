# Rascunho do tema Arte Bolsas: plano de implementação

> **Para agentes:** use superpowers:executing-plans. Cada passo tem caixa (`- [ ]`) para acompanhar.

**Objetivo:** aplicar o design aprovado no rascunho do tema, sem tocar no tema publicado.

**Arquitetura:** só configurações e composição de seções do Ipanema (tema não bifurcado: só `templates/` e `config/settings_data.json` são graváveis). Toda escrita via `update_theme_files` com `json_set` ou `content`.

**Ferramentas:** conector Nuvemshop, Playwright para a conferência.

**Spec:** `docs/superpowers/specs/2026-12-24-loja-arte-bolsas-design.md`

## Restrições globais

- Rascunho: `theme_id` **15176930** ("Arte Bolsas: layout Lumiá (rascunho)"). Publicado (15175819): nunca editar.
- Prévia: `https://lojadoap8wj7pj9yn.lojavirtualnuvem.com.br/?theme_installation_id=15176930`
- Cores: fundo `#FFFFFF`; texto `#2B2B2B`; azul `#0000FF` (títulos, destaque); vermelho de clique `#E01005` (o `#FD1506` do logo com branco dá 3,97:1 e reprova no AA; `#E01005` dá 4,95:1); laranja `#FF8904` só com texto preto.
- Fontes: títulos `"Poppins", sans-serif` em negrito; texto `"Inter", sans-serif`.
- Nenhum texto `t:defaults…` visível ao final. Nenhum nome de provedor de pagamento ou frete.
- Textos desta etapa são provisórios; os definitivos passam por `copywriting` → `humanizer` → `copy-editing` na fase 4.

## Foco de revisão

1. Catálogo vazio: carrosséis de produto podem aparecer vazios ou com itens de exemplo na prévia. Esperado: nenhuma quebra de layout.
2. Celular a 390 px: busca expandida e faixa de avisos não podem estourar a largura.
3. Feed do Instagram sem conta conectada: a seção não pode mostrar erro.
4. Promessas da faixa de avisos (Pix, retirada) só valem depois de a dona ativar no painel. O relatório final tem de dizer isso.
5. Selos de promoção vermelhos sobre fotos claras devem continuar legíveis.

---

### Tarefa 1: identidade global

**Arquivo:** `config/settings_data.json` (via `json_set`)

- [x] Definir em `/settings/…`: `background_color #FFFFFF`, `text_color #2B2B2B`, `accent_color #0000FF`, `primary_button_background_color #E01005`, `primary_button_foreground_color #FFFFFF`, `primary_button_border_radius 8`, `secondary_button_foreground_color #0000FF`, `secondary_button_border_radius 8`, `primary_label_background_color #E01005`, `primary_label_foreground_color #FFFFFF`, `secondary_label_background_color #0000FF`, `secondary_label_foreground_color #FFFFFF`, `primary_label_border_radius 4`, `secondary_label_border_radius 4`, `header_background_color #FFFFFF`, `header_foreground_color #2B2B2B`, `featured_link_color #E01005`, `footer_background_color #F5F5F5`, `footer_foreground_color #2B2B2B`, `stock_foreground_color #E01005`, `headings_font`, `body_font`, `headings_size 40`, `promotion_labels_position over`, `labels_on_image_position top`, `product_sku false`.
- [x] Verificar: `get_theme_file config/settings_data.json` devolve os valores.

### Tarefa 2: cabeçalho e faixa de avisos

**Arquivo:** `templates/layout/header.json` (via `content`)

- [x] `navigation_bar`: fundo `#E01005`; 3 itens `nav-icon-text-item` (ícones `store`, `cash`, `whatsapp`) com: "Retire grátis em uma das 3 lojas", "Desconto pagando no Pix", "Atendimento pelo WhatsApp".
- [x] `header`: `logo_position_desktop left`, `nav_position_desktop below_logo`, fundo branco; utilitários `format icons_text`, `search_type expanded`, `use_different_mobile_search true`, `search_type_mobile expanded`, `icon_foreground_color #0000FF`; navegação centralizada.
- [x] Verificar: arquivo relido sem chaves `t:`.

### Tarefa 3: home na ordem da Lumiá

**Arquivo:** `templates/pages/home.json` (via `content`)

Ordem: `destaques` (product-list, slider, 4 col.) → `confianca` (icon-text, 4 itens: store/cash/returns/whatsapp) → `slideshow` (1 slide de texto, cor branca, até 40/90 caracteres) → `tudo_por_10` (product-list, título "Tudo por R$ 10") → `quem_somos` (rich-text com os 3 endereços do dossiê) → `instagram` (instagram-feed, título "@artebolsasoficial").

Fora agora, por falta de dados: grade de departamentos (catálogo sem categorias) e depoimentos (aguardando prints reais). Entram quando a dona enviar.

- [x] Gravar e reler o arquivo.

### Tarefa 4: rodapé

**Arquivo:** `templates/layout/footer.json` (via `content`)

- [x] Bloco institucional com descrição da loja e `show_contact true`; um único menu "Navegue" (`navigation`); remover menus duplicados.

### Tarefa 5: página de produto

**Arquivo:** `templates/pages/product.json` (via `json_set`)

- [x] `product_media`: `format slider`, `show_thumbnails true`, `thumbnail_position left`.
- [x] Selos (`purchase_info`): troca → "Troca na loja física" / "Troque em qualquer uma das 3 lojas em Itaberaba"; segurança → "Compra segura" / "Seus dados ficam protegidos".
- [x] Títulos: "Compre junto", "Combina com", "Produtos similares".
- [x] Fica para depois: botão "Tirar dúvida no WhatsApp" (falta o número de vendas). Entra como bloco `code` quando a dona informar o número.

### Tarefa 6: conferência

- [x] Playwright na prévia, 390 px e 1366 px, home e uma página de produto (se não houver produto, só a home).
- [x] Procurar textos de exemplo no HTML ("Seu texto aqui", "Lorem").
- [x] Salvar capturas em `docs/referencias/rascunho/` e fazer commit.

## Resultado (24/12/2026)

- Prévia 200 em 1366 px e 390 px, sem rolagem lateral (scrollWidth = largura da janela).
- Nenhum texto de exemplo do tema. "Produto de exemplo" vem da Nuvemshop porque o catálogo está vazio e some quando houver produtos.
- Corrigido na conferência: título do banner cortado no celular (agora 52 px no desktop e 28 px no celular).
- Seção do Instagram retirada da home: sem conta conectada, ela deixa só um espaço vazio. Volta quando a dona conectar o Instagram no painel.
- Logo ainda não aparece: o cabeçalho mostra o nome da loja. Enviar o logo muda a loja inteira, não só o rascunho, e por isso depende de autorização da dona.
