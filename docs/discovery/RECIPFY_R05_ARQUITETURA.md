# R05 — Arquitetura de referência
28/12/2026 | Proposta de engenharia; não implantada.

## Decisão
Monólito modular TypeScript em um Worker independente, assets estáticos + páginas públicas renderizadas no servidor para SEO; API REST e MCP compartilham casos de uso, não regras duplicadas. Cloudflare Workers, Neon (PostgreSQL), R2 privado, Queues somente quando houver trabalho assíncrono. Sem microserviços prematuros, sem Redis, sem banco vetorial, sem autenticação própria, sem dependência de IA para calculadora. Escolha de framework frontend na R06; proposta Vite + React para áreas interativas e renderização HTML pública compatível com Worker. Validar bundle, runtime, toolchain e compatibilidade MCP antes de fixar versões. 
```mermaid
flowchart LR
  B[Navegador] --> W[Recipfy Worker]
  M[Muse / cliente MCP autorizado] --> W
  W --> A[Satortenet Account: SSO e concessões]
  W --> P[(Neon: projeto Recipfy)]
  W --> R[(R2: mídia privada)]
  W --> Q[Outbox / fila]
  Q --> W
  W --> F[Adapter MyFitPenPal]
  F --> D[MyFitPenPal: receptor dedicado]
```
A interface com Account usa binding; o transporte com MyFitPenPal é candidato a binding com autenticação de serviço e concessão de usuário. Nenhum banco é acessado diretamente por outro app. O cliente MCP nunca recebe credenciais internas.

## Compatibilidade comprovada no código existente
- 7venbox commit 7ca59eea63bd50f6e84616bba8d9977aa5457848: [contrato 1.0](https://github.com/jukazilli/7venbox/blob/7ca59eea63bd50f6e84616bba8d9977aa5457848/docs/architecture/SATORTENET_APP_CONTRACT.md). App independente, ACCOUNT_SERVICE, callback /api/v1/auth/sso/callback, sessão host-only, exchange/verify/revoke internos, opt-in em integration_grants, lista de clientes e catálogo no hub. O nome RecipMe previsto no contrato deve ser migrado de forma coordenada, sem presumir que o client_id novo esteja habilitado.
- MyFitPenPal commit a44f421b5e607088184fa95485035cd2376a5f61: [Worker](https://github.com/jukazilli/MyFitPenPal/blob/a44f421b5e607088184fa95485035cd2376a5f61/app/worker/index.mjs), [receitas](https://github.com/jukazilli/MyFitPenPal/blob/a44f421b5e607088184fa95485035cd2376a5f61/app/src/recipe-views.mjs). Há endpoints de estado/dados e catálogo; não foi identificado receptor dedicado a Recipfy. Não usar endpoints de estado integral como integração; PR próprio para receptor, testes de direitos e idempotência. 
- R03: MCP Python local negociou 2025-11-25 e passou 27 testes com dados sintéticos. Não implica OAuth real ou compatibilidade com Muse; versão 2026-07-28 tem diferenças. Prova adicional de SDK TypeScript/Worker com cliente real em staging, antes de escolher versão.

## Limites de responsabilidade
| Módulo | Responsabilidade |
|---|---|
| web/public | catálogo público curado, ferramenta anônima, páginas editoriais, SEO |
| identity | sessão do core e autorização de ações; não gerencia senhas |
| nutrition | buscas, fontes, conversão específica, cálculo determinístico, cobertura |
| recipe | rascunhos, edições, versões, biblioteca privada |
| community | publicação explícita, comentários e denúncias, fila de moderação (P1) |
| imports | payload externo -> rascunho, validação e revisão |
| integrations | grants, envio, outbox e histórico de tentativas |
| media | upload, validação, derivados, ACL, limpeza |
| operations | métricas, flags, quotas, auditoria minimizada |
Interfaces de domínio não importam SDK Cloudflare/Neon; adapters implementam ports; dependências para dentro. API e MCP chamam mesmos serviços com Context {actor, scopes, requestId}, nunca actor fornecido pelo usuário. Tipos gerados do contrato e validação runtime. Migrações SQL numeradas; versões de API /api/v1; testes de contrato.

## Fronteiras de implantação
Local: fake account, fake MFP, Postgres com dados sintéticos, armazenamento local. Preview/staging: recursos e credenciais independentes; sem clones contendo dados de produção; acesso restrito/noindex. Produção: domínio candidato recipfy.satortenet.com, Worker e DB exclusivos, bindings explicitamente declarados, política de egress. CI com lockfile, lint/typecheck, unit/integration/contract/e2e, scanner de deps/segredos, migrations dry-run e aprovação humana antes de publicar. Rollback de código não desfaz DB: expand/contract; compatibilidade com versão anterior; verificar restore antes da etapa pública. Não executar DNS, provisionamento ou deploy nesta rodada.

## ADRs propostos
- 001: Worker único + módulos extraíveis. Extração só com evidência (picos, equipe, isolamento regulatório ou SLA).
- 002: Postgres isolado por app; fonte alimentar versionada via contrato, não tabela compartilhada com dados privados.
- 003: R2 armazenamento privado; acesso por Worker; transformação controlada. Sem vídeo reproduzido/baixado por padrão.
- 004: comunicação autorizada via SSO central + OAuth MCP separado + grants; não compartilhar cookie entre subdomínios.
- 005: outbox transacional e entrega pelo menos uma vez, receptor idempotente; nenhuma promessa de exatamente uma vez em rede.
- 006: ferramentas anônimas sem identidade nem persistência server-side; salvar/publicar/integrar requer conta.
- 007: sem serviço IA obrigatório; extração por Muse quando disponível, entrada manual e texto como fallback transparente.
Fontes: https://developers.cloudflare.com/workers/ ; https://developers.cloudflare.com/agents/model-context-protocol/ ; https://neon.com/docs/connect/choose-connection ; https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization (consultadas em 28/12/2026).
