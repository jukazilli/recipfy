# Recipfy R01 — MCP, Muse e integrações
28/12/2026 · Proposta de contrato e plano de validação. Nenhuma integração construída, homologada ou submetida.

## Caminho feliz
Instagram Reel → Muse identifica receita usando acesso autorizado do usuário → chama Recipfy por API/MCP → salva receita privada após autorização → se opção de integração ativa e receita validada, Recipfy entrega MyFitPenPal → confirma resultado real. Se faltarem quantidades, fonte ou mapeamento, cria rascunho pendente de revisão. Se MyFitPenPal estiver indisponível, preserva receita e registra sincronização pendente/retry sem duplicar; informar resultados das etapas separadamente. Sem registro automático de consumo.
Alternativas independentes: colar link, fornecer texto, compartilhamento nativo após teste de plataforma, importação via outros agentes; nenhum scraping/bypass de restrições de plataforma nem transferência de mídias de terceiros sem autorização.

## Evidências Muse
- Meta anunciou Muse no Brasil, conexão a serviços e conversas em superfícies Meta: https://about.fb.com/br/news/2026/12/muse-o-agente-pessoal-de-ia-da-meta-chega-ao-brasil/
- Meta descreve transformar um Reel de receita salvo em lista de compras: https://about.fb.com/news/2026/11/introducing-muse-in-the-uk-a-personal-ai-agent-you-control/
- Plataforma oficial de conectores: https://platform.muse.ai/
- Diretrizes oficiais, inclusive API e MCP, classificação de ferramentas, revisão e credenciais de testes: https://platform.muse.ai/docs
- Relato externo de conexão MCP remoto por fluxo customizado, não garantia de compatibilidade universal: https://www.arcade.dev/blog/connect-meta-muse-mcp-gateway/
A existência do programa e conector externo está confirmada em documentação; o fluxo específico Instagram → Recipfy ainda precisa de prova de conceito. Não prometer aprovação ou disponibilidade oficial. O nome do conector será Recipfy, sem usar marcas da Meta no nome.

## Ferramentas MCP propostas
| Tool | Tipo | Escopo proposto |
|---|---|---|
| search_foods | leitura | foods:read |
| get_food_nutrition | leitura | foods:read |
| calculate_nutrition | cálculo/leitura | foods:read |
| search_recipes | leitura | recipes:public:read |
| list_my_recipes | leitura privada | recipes:read |
| import_recipe | escrita em rascunho | recipes:write |
| save_recipe | escrita privada | recipes:write |
| create_shopping_list | escrita privada | lists:write |
| submit_food | escrita pendente, moderada | foods:contribute |
| send_to_myfitpenpal | escrita externa, sensível | integrations:write |
Nomes e scopes candidatos. Não expor publicação pública automática no MVP. Distinguir ferramentas read/write/sensitive de acordo com diretrizes; consentimento para escritas relevantes e confirmação a cada escrita sensível exigida pelo Muse. A integração automática via app só pode ocorrer com concessão explícita e revogável e sem contornar confirmação requerida pelo canal do agente. Enviar receita apenas, sem diário pessoal nem dados de saúde ao Muse.

## Engenharia de API e MCP
Endpoint HTTPS remoto candidato: /mcp, transporte Streamable HTTP a validar com SDK oficial, API REST versionada e mesma camada de serviço/validação. OAuth para acesso delegado (escopos mínimos, leitura somente, token com audience/expiração, revogação, sem chaves coladas no chat); conferir compatibilidade com especificação MCP e contrato do core, sem reutilizar cookie do browser como token MCP. Permissão por owner, validação de schemas, idempotência, logs sem conteúdo pessoal desnecessário, rate limits, auditoria, sanitização de entradas e defesa contra prompt injection de conteúdo importado. URLs são dados não confiáveis, evitar fetch arbitrário e SSRF. Respostas estruturadas com ids, status, warnings, campos faltantes e erros reais. Sem duplicação de tool business logic; ferramentas não recebem segredos nem podem escolher owner arbitrariamente.

## Integração Satortenet
Contrato vigente consultado (v1.0): https://github.com/jukazilli/7venbox/blob/7ca59eea63bd50f6e84616bba8d9977aa5457848/docs/architecture/SATORTENET_APP_CONTRACT.md
Prevê repositório e Worker independente por produto, SSO OIDC/PKCE, service binding ACCOUNT_SERVICE, sessão host-only e `integration_grants` opt-in/revogável. Stack candidata: Cloudflare Workers, Neon, R2 para mídia otimizada; limites, custos, quotas, licenças, armazenamento, DNS e ambientes precisam validação e autorização. Não provisionar ou modificar core agora. Marca RecipMe → Recipfy precisa de migração coordenada de catálogo, id/SSO allowlist, urls e permissões; não criar duplicata nem quebrar id legado. MyFitPenPal é produto independente com regras de acesso próprias, não contornar entitlement.
MyFitPenPal referência: https://github.com/jukazilli/MyFitPenPal/blob/a44f421b5e607088184fa95485035cd2376a5f61/app/src/recipe-views.mjs . Inspeção de código encontrou editor, ingredientes referenciados por id em gramas, rendimento e método, uso de TACO e preservação de refeições registradas após atualização de receita. Não foi verificada API de recebimento existente. Proposta: contrato de receita versionado, id de origem+versão, ingredientes normalizados/mapa de ids, quantidade/unidade, rendimento, método, fonte e status; MyFitPenPal calcula composição conforme catálogo, sem inventar correspondências e sem lançar calorias consumidas. Concessão por conta e integração, idempotência e trilha de status, revogação impede novas transferências, desacoplamento e isolamento. Edits não alteram refeições históricas.

## Submissão Meta — checklist de execução
1. POC com dados sintéticos: conectar, listar tools, consultar alimento, importar receita privada e verificar id; demonstrar comportamento com fonte/quantidades faltantes e revogação.
2. Construir e homologar serviço, OAuth e permissões, escopos leitura/escrita, confirmação de escritas sensíveis, testes de conta A/B, erros, retry e idempotência.
3. Preparar marca, descrição, termos, política de privacidade, suporte, segurança, manutenção, questionário de tratamento/retenção/exclusão de dados, endpoint e documentação de setup, inputs/outputs, classificação/read-write, permissões, limites/efeitos/erros.
4. Preparar conta dedicada de teste com dados sintéticos e acesso aprovado para avaliadores, sem depender de SMS/email OTP ou intervenção do desenvolvedor, como exigido pela Meta. Isolar ambiente, não enfraquecer auth do ambiente comercial nem fornecer credenciais pelo Git/chat.
5. Submeter via portal oficial após autorização e verificação de negócio, aceite de termos pelo responsável quando necessário. Acompanhar risco, análise de tools, end-to-end QA e corrigir pendências.
6. Só anunciar conector oficial após aprovação confirmada e teste real no Brasil. Aprovação não garantida.
