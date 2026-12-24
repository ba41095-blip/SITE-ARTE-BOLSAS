# Registro de decisões

Memória do projeto que sobrevive entre sessões na nuvem. Uma entrada por decisão, a mais recente no topo.

## 2026-12-24: Modelo de construção e revisão do plano

- **Decisão:** trabalhar sobre o tema Ipanema (por seções), já publicado na loja, usando rascunhos editados pelo conector Nuvemshop. Nada de tema programado do zero nem de headless.
- **Por quê:** o conector lê e edita temas por seções com prévia segura, e a dona publica pelo painel. É o caminho mais rápido e com menos risco.
- **Também:** criadas as fases Catálogo e Operação, fases 1 e 2 em paralelo, e filtro Brasil e varejo nas skills de marketing. Detalhes em `docs/PLANO-SKILLS.md`, seção 7.

## 2026-12-24: Instalação e curadoria das skills

- **Decisão:** copiar para `.claude/skills/` só as skills relevantes a um e-commerce na Nuvemshop (44 de mais de 1.700) e declarar os plugins em `.claude/settings.json`.
- **Por quê:** o container da nuvem é efêmero, e cada skill a mais gasta contexto em toda mensagem.
- **Detalhes:** `docs/PLANO-SKILLS.md`.
