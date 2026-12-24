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

## Resultado da Revisão 1: MVP para a dona (24/12/2026)

Rascunho 15176930, revisão `fedd4a4aaf1c74c5efff53680c2d6f55`. Capturas: `docs/referencias/rascunho/home-desk-mvp.jpg` e `home-mob-mvp.jpg`.

**Home, na ordem:** banner principal (3 slides: bolsas, malas, presentes) → "Compre por departamento" (6 quadros: Bolsas, Mochilas, Malas de viagem, Carteiras, Acessórios, Beleza) → Mais vendidas → banner duplo (dia a dia / viajar) → Bolsas em destaque (só a categoria Bolsas) → faixa de confiança → Sobre (foto + 3 endereços) → Perguntas frequentes (5). Saíram "Tudo por R$ 10" e "preço de bazar".

**Imagens:** 13 geradas por IA (ElevenLabs, gpt-image-2.5, ~1.800 créditos; uma a mais que as 12 aprovadas: o 7º quadro de departamento) e enviadas à biblioteca de mídia da loja. Só para demonstração: trocar por fotos reais antes do lançamento.

| Uso | Referência |
|---|---|
| Slide bolsas | @media-lib:944f1cee-4837-456f-9e32-b281114e8656 |
| Slide malas | @media-lib:5a371a66-2392-4bb8-b6b1-3dc1d8f4225c |
| Slide presentes | @media-lib:bbc4ed89-160f-4db9-89ab-a331b9569593 |
| Dep. Bolsas | @media-lib:99336d7c-aeac-4899-8405-2db5fe6ef5ee |
| Bolsa preta (só produto) | @media-lib:26dcfa4c-ef9b-40cb-93aa-a3038c8e3904 |
| Dep. Mochilas | @media-lib:92270bac-61d2-4797-ab74-abac54d78eef |
| Dep. Malas | @media-lib:d277ac01-38bd-43eb-9366-c7106f58a01d |
| Dep. Carteiras | @media-lib:cf8f2428-bb01-409a-a2ad-6ce5213f9de3 |
| Dep. Acessórios | @media-lib:459d6d85-45e0-4634-ae78-d0de00a61e63 |
| Dep. Beleza | @media-lib:feec1b81-da9c-421e-816e-c430e7e37fff |
| Duplo dia a dia | @media-lib:d2d6dbd1-3f50-4236-a640-514c018c5558 |
| Duplo viajar | @media-lib:d53a1162-03d4-463c-8c3d-d874d6febeb3 |
| Sobre | @media-lib:316c0e28-ee58-4ff7-a97f-18211735f868 |

**Catálogo de demonstração (publicado na loja, ainda não lançada):** 8 produtos, todos com "[DEMONSTRAÇÃO ...]" no início da descrição. Apagar antes do lançamento. A etiqueta "demo" não foi gravada pela API, então use o texto da descrição para achá-los. IDs: 390223809, 390223816, 390223820, 390223825, 390223827, 390223833, 390223837, 390223843. Categorias criadas: Bolsas (42753805), Mochilas (42753808), Malas de viagem (42753809), Carteiras (42753821), Beleza (42753822), Acessórios (42753823).

**Conferência:** prévia 200 em 1366 e 390 px, scrollWidth igual à janela; as 6 páginas de departamento e uma página de produto respondem 200. No meu ambiente, as imagens só aparecem forçando o carregamento, porque o script do tema vem de um servidor bloqueado aqui. Os arquivos de imagem respondem 200 no CDN da loja.

**Pendências da dona:** ativar o Pix com desconto (a home e o FAQ já falam dele) e a retirada nas 3 lojas; montar o menu principal com os departamentos; criar as páginas institucionais; autorizar o envio do logo.

## Páginas internas e logo (24/12/2026)

Rascunho 15176930, revisão `e88716be2b63177f2f0c8d76ce837b37`.

- Departamento (`category.json`): faixa de confiança no fim da lista.
- Carrinho (`cart.json`): faixa de confiança e vitrine "Leve junto".
- Contato (`contact.json`): bloco "Nossas lojas em Itaberaba (BA)" com os 3 endereços, antes do formulário.
- Página 404: título da vitrine "Veja o que separamos para você".
- Rodapé: saiu o bloco vazio "Métodos de envio".
- Produtos de demonstração com estoque 20, para não aparecer "Restam apenas 5 em estoque!".
- Perfil da loja (tipo e descrição) gravado.
- Logo: `assets/marca/arte-bolsas-logo-circulo.png` (sem slogan, círculo com fundo transparente, 600 px) enviado à biblioteca de mídia como `@media-lib:a0ce0805-f36e-4e8d-ae23-b861d3885752`. O conector não tem ferramenta para definir o logo da loja: a dona escolhe essa imagem no painel. Altura no cabeçalho já ajustada (72 px no computador, 48 px no celular).
- Pix com 10%: o conector não configura meios de pagamento. Fica no painel, em Pagamentos.

## Logo, nome e acabamento (24/12/2026)

Rascunho 15176930, revisão `24dc994b75347fb593499eb242f17d85`.

O conector não define o logo oficial, não troca o nome da loja e não edita menus. Os três foram resolvidos **só no visual do rascunho**, em `config/settings_data.json` → `css_code`, em blocos numerados:

1. Logo e nome no cabeçalho e no rodapé. Some sozinho quando o logo oficial for enviado no painel (depende de `#no-logo`).
2. Nome no copyright. Apagar depois de trocar o nome da loja no painel (o ano 2026 é fixo).
3. Departamentos no cabeçalho do computador, no lugar do menu Início/Produtos/Contato. Apagar depois de montar o menu no painel.

O nome provisório "Loja do(a) P8wj7pj9yn" continua no título da aba, no Google, nos dados estruturados, no checkout e nos e-mails até a troca no painel.

Também mudou: "10% de desconto no Pix" na barra, na faixa de confiança, na página de produto e no FAQ; selos "10% de desconto no Pix" e "Retire na loja" no produto; títulos menores e "Você também pode gostar"; rodapé com departamentos e endereços; captura de e-mail antes do rodapé.

**Não publicar o rascunho antes de ativar no painel** o Pix com 10% e a retirada nas 3 lojas: os textos já prometem os dois.

Conferido em 1366 e 390 px: home, departamento, contato, carrinho, produto e 404, sem rolagem lateral. Não conferido: comportamento que depende dos scripts do tema (carrosséis, menu lateral), bloqueados no ambiente de teste.
