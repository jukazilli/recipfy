# Recipfy R01 — Roadmap, questões abertas e evidências
28/12/2026 · Estado: discovery inicial registrado. Não é handoff final de engenharia.

## Roadmap proposto
| Rodada | Entrega e gate |
|---|---|
| R01 | Visão, escopo, comunidade, catálogo e integração registrados |
| R02 | Mercado/concorrência, SEO por ferramenta e persona, demanda e custos com fontes e limitações |
| R03 | Spike API/MCP/Muse, teste seguro da importação, contratos de permissão e fallback, opções de conector oficial |
| R04 | PRD, regras de negócio, confiança do catálogo e moderação da comunidade |
| R05 | Arquitetura, segurança, licenças, privacidade, integração MyFitPenPal, modelagem e orçamento |
| R06 | Identidade e protótipo HTML navegável; ferramentas e jornadas |
| R07 | Revisão e aceite de UX, acessibilidade, mobile e estados |
| R08 | Handoff de engenharia com snapshot aprovado no Git e prompt; implementação incremental posterior |
Não assumir que R03 consiga acesso ao Muse de produção; usar ambiente de teste autorizado; se bloqueado, registrar evidências e alternativa. Fazer submissão à Meta após implementação, teste e autorização.

## Critérios preliminares de aceite
- Busca de alimentos com acentos/sinônimos, estado de preparo/fonte/versão; múltiplos itens, edição de massa, remoção; cálculo correto, arredondamento e incompletude explícita. Testar zero, unidades, porções, dados faltantes, duplicidade e exportação.
- Contribuição privada/pendente separada do catálogo de referência; revisão com trilha, rollback e denúncia; sem compartilhamento de dados sensíveis.
- Importação de Reel através de fluxo autorizado e sem copiar ativos protegidos; origem preservada, edição/revisão e falhas honestas. Rascunho e publicação distintas.
- Comunidade: receita própria, comentários, reação, “fiz essa receita”, adaptação e controles de privacidade/moderação. Não publicar importação de terceiro automaticamente.
- Integração: grant explícito, teste usuário A/B, revogação, falha externa, idempotência, snapshots, entitlement e não registro automático de consumo.
- MCP: autenticação, scopes, validação e classificação de tools, testes reais e fallback; nunca alegar integração oficial até aprovação.
- SEO: páginas úteis indexáveis com fonte, canonical, sitemap, metadados, dados estruturados somente válidos, sem indexar privados e conteúdo pendente; não alegar demanda/receita sem medição.
- Design: protótipo HTML versionado e aprovado, fotos autorizadas ou originais, responsividade/acessibilidade, microinterações e feedback transitório, sem placeholders apresentados como dados reais.

## Questões abertas
- Capacidade e disponibilidade formal da marca/domínio e migração id RecipMe no core.
- Concorrentes (Cookpad, outros importadores e calculadoras), diferenciação e potencial SEO real; tamanho da comunidade inicial e aquisição.
- Compatibilidade de conector customizado do Muse na conta/região, requisitos do programa de parceiros, alternativa API e compartilhamento nativo iOS/Android/PWA.
- Licenças TBCA/Open Food Facts e estratégia de catálogo compartilhado sem incompatibilidade de licenças; números de alimentos/licenças não presumidos.
- Curadoria de fontes, unidades e porções, capacidade de moderação e tratamento de contribuições não verificadas.
- Contrato real MyFitPenPal, custo/latência de integração, arquitetura auth MCP e isolamento de conta de teste Meta.
- Regras de idade, governança de comunidade, LGPD, termos e retenção — avaliação específica necessária.
- Custos de IA, banco, mídia R2, computação, moderação, limites e viabilidade do orçamento global de 7VENBOX. Não pressupor gratuidade de todos os serviços nem provisionar antes de aprovação.

## Evidências rastreáveis
| Evidência | Fonte | Estado |
|---|---|---|
| RecipMe legado e ComChef separado | https://github.com/jukazilli/7venbox/blob/7ca59eea63bd50f6e84616bba8d9977aa5457848/packages/auth-core/src/products.ts | Inspeção do Git |
| Contrato ecossistema v1.0 | https://github.com/jukazilli/7venbox/blob/7ca59eea63bd50f6e84616bba8d9977aa5457848/docs/architecture/SATORTENET_APP_CONTRACT.md | Inspeção do Git |
| Editor MyFitPenPal | https://github.com/jukazilli/MyFitPenPal/blob/a44f421b5e607088184fa95485035cd2376a5f61/app/src/recipe-views.mjs | Inspeção do Git; API de entrada não verificada |
| TACO uso atribuído | https://nepa.unicamp.br/publicacoes/ | Fonte institucional consultada |
| USDA CC0 | https://fdc.nal.usda.gov/ | Fonte institucional consultada |
| Muse Brasil e conectores | https://about.fb.com/br/news/2026/12/muse-o-agente-pessoal-de-ia-da-meta-chega-ao-brasil/ | Anúncio oficial consultado |
| Muse Reel/receita | https://about.fb.com/news/2026/11/introducing-muse-in-the-uk-a-personal-ai-agent-you-control/ | Exemplo oficial, não prova de Recipfy |
| Programa oficial e diretrizes MCP | https://platform.muse.ai/ ; https://platform.muse.ai/docs | Consultado, aprovação pendente |
| Cookpad importação privada | https://blog.cookpad.com/us/cookpad-recipe-import-feature-save-recipes-from-anywhere/ | Benchmark inicial |
Nenhum teste executável, deploy, catálogo carregado, MCP conectado, integração ou identidade visual aprovada neste estágio. A documentação registra intenção e evidências iniciais, sem inventar conclusões.
