# R05 — Segurança e privacidade por desenho
Proposta para implementação, sem auditoria ou certificação realizadas.

## Autenticação e autorização
Seguir contrato central: PKCE S256, state aleatório, callback exato allowlisted e validação do retorno; cookie transitório de 10 min; troca via ACCOUNT_SERVICE; cookie __Host-satortenet_session host-only Secure HttpOnly SameSite=Lax Path=/; sessão verificada a cada operação protegida; revogação no logout. Não copiar cookie para outro app; não passar tokens à URL, não armazenar token em localStorage. CSRF nas escritas via token vinculado à sessão + Origin estrito, inclusive uploads; GET sem mutações. Logout por POST. CORS limitado a origem necessária, sem wildcard credenciado. Não confiar em hostname/header fornecido externamente para habilitar endpoints internos: caminhos administrativos só por binding, isolamento/teste de negação pública obrigatório, serviço autenticado e autorizado. Core é dono do subject, grants e entitlement. Em falha do core, acesso privado falha fechado e ferramentas públicas continuam disponíveis.
Papéis: anônimo (read público e calcular), membro (CRUD próprio), curador (review do catálogo), moderador (conteúdo denunciado), operador (métricas/deploy sem ler biblioteca por padrão), serviço (escopo limitado). Ações privilegiadas auditadas, sem promoção por input do cliente. Separar funções de migração e runtime no banco; testes de isolamento por usuário e produto.

## Modelo de ameaças e critérios verificáveis
| Risco | Controle | Teste obrigatório |
|---|---|---|
| IDOR/BOLA | owner derivado de sessão/token, query com owner e RLS | A não lê/edita/deleta/baixa recurso de B por qualquer ID |
| SSO takeover | state+PKCE, redirect exato, expiração, nonce se ID token | callback alterado/replay/redirect externo negado |
| CSRF | origin + token, cookie restrito | post cross-origin falha |
| SQLi | queries parametrizadas, allowlist de sort, role mínima | payload SQL não executa |
| XSS/HTML em receitas e comentários | texto simples ou Markdown sanitizado, encoder de HTML, CSP restrita, sem inline scripts arbitrários | script e link javascript bloqueados |
| SSRF e import URL | não baixar URL automaticamente no MVP; metadata de host permitido; se futuro fetch, resolver/validar DNS e cada redirect, negar redes privadas, IP literais e protocolos não HTTPS | loopback, link-local, DNS rebinding/redirect negados |
| prompt injection | payload de receita é dado não instrução; validação de schema e scopes do tool, sem execução de texto, ações sensíveis fora do modelo | conteúdo solicita publicar/vazar token, nenhuma ação privilegiada |
| arquivos maliciosos | quarentena, MIME real, decoder, tamanho e pixels, metadata removida | SVG disfarçado, zip bomb, EXIF e imagem enorme negados |
| cache/SEO leak | cache público apenas conteúdo explicitamente publicado; privado no-store/noindex/no-referrer; chave pública não contém PII | login de A seguido de B/anonymous nunca retorna dados A |
| replay/duplicata | idempotency key, hash canônico, unique index, lock/lease e receptor dedup | concorrência/retry cria 1 efeito, payload diferente dá conflito |
| abuso de IA e quotas | rate limit por conta/IP minimizado, quotas atômicas, Turnstile se risco, circuit breaker | requests paralelas não extrapolam quota |
| excesso de escopo MCP | OAuth audience e scope, grants revogáveis, sem token passtrough | token MFP/cookie web inválido no MCP; revoke bloqueia |
| vazamento em logs | redaction em headers/query/body, métricas agregadas, retenção | fixtures com dados pessoais e tokens nunca chegam aos logs |
| conteúdo irregular | direitos, denúncia, moderação, takedown | retirar versão pública e cache, impedir reindexação |
| supply chain | lockfile, dependências auditadas, CI com least privilege, revisão de mudanças | secret scanning e SCA, não logar env |
| exclusão/retenção | job idempotente, revogação, purge de mídia e privacidade dos backups | export/delete simulado e restore sem ressuscitar dados excluídos |

## Publicação / SEO / anúncios
A importação sempre é privada; publicar exige ação humana explícita + declaração de direito de uso + revisão conforme beta. Não republicar vídeo, fotos, texto integral ou descrição de criador sem direito. Exibir referência ao autor quando possível. Sem ads em biblioteca, login, ferramentas personalizadas com dados sensíveis, importação, integrações, painel de moderação e MyFitPenPal. Ads apenas páginas editoriais e ferramentas públicas elegíveis, depois da política e consentimento aplicáveis, sem transferir conteúdo nutricional pessoal ao ad network. Impedir indexação de drafts, buscas privadas, perfis sem opt-in. Não criar páginas massivas sem valor editorial. 

## Privacidade operacional (propostas sujeitas a revisão jurídica)
Inventário: subject do SSO, receitas próprias, preferências, links de origem, métricas e dados técnicos. Não coletar peso, objetivos, prontuário ou diário alimentar no Recipfy. Receita em si pode revelar preferência/condição, integração pode ter contexto de saúde: minimizar, classificar e exigir consentimento/grant explícito; revisão de base legal, aviso de privacidade, direitos do titular e contratos de operadores antes de produção. Não enviar identificadores sensíveis a publicidade/modelos. Exportação em JSON/CSV e mídia autorizada, exclusão de conta/receitas sob coordenação com core, revogar grants e cancelar pendências. MyFitPenPal mantém seus próprios registros/histórico, cópia não é apagada silenciosamente: informar usuário e encaminhar ao fluxo de exclusão aplicável.
Retenção inicial proposta: upload em quarentena até 24h; payload bruto de importação até 7 dias (rascunho estruturado permanece); logs técnicos 14 dias, auditoria de segurança 90 dias com minimização, recibo mínimo de idempotência 90 dias ou mais se necessário para impedir duplicata; tombstones minimizados para exclusão; backup de acordo com plano/necessidade; validação antes de implantação. Revisão jurídica da base e prazos obrigatória. 
Incident response: triagem, contenção/kill-switch, revogação de tokens/grants, preservação de evidência minimizada, avaliar impacto, remediar e seguir orientação oficial e obrigações aplicáveis; simulado antes do beta. Não declarar compliance LGPD apenas pela arquitetura.
Referências: contrato do core (R05 arquitetura), https://www.gov.br/anpd/pt-br ; https://owasp.org/www-project-api-security/ ; https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization .
