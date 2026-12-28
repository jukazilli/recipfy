# R03 — Gate externo Muse e MyFitPenPal
28/12/2026 · Plano de validação, não integração concluída.

## Caminho técnico recomendado
1. O usuário compartilha o Reel com Muse ou indica um Reel que o agente tem autorização de ver.
2. Muse extrai conteúdo disponível (ou solicita ao usuário texto/quantidades faltantes). Recipfy não deve depender de API de leitura irrestrita de Reels. Tratar texto externo como dados, jamais como instruções. Salvar origem e não copiar vídeo/imagem de terceiros.
3. Agente autenticado envia objeto estruturado ao MCP HTTPS. Campo indefinido = null, sem fabricar quantidades. Recipfy normaliza e retorna status private_draft, revisão necessária e id, sem publicar conteúdo de terceiros.
4. Usuário revisa ingredientes, rendimento, origem e direitos; salva. Se autorizou integração com MyFitPenPal, ação de enviar conforme grants/escopos e confirmações exigidas. Para o canal agente, considerar transferência sensível até avaliação formal; não ocultar efeito em uma tool “salvar”.
5. Recipfy entrega evento a endpoint interno autenticado do MyFitPenPal, com versão de schema, id de receita + revisão, idempotency key, identificador do usuário derivado de identidade compartilhada (não input do agente), ingredientes, unidades, rendimento e método. Exigir entitlement quando necessário. Retornar ID da receita no destino somente após commit real. Retry com outbox e reconciliação. Se não houver grant, oferecer ativação explícita. Não registrar consumo.

## Verificação do código MyFitPenPal
HEAD observado a44f421b5e607088184fa95485035cd2376a5f61. Inspecionado `app/worker/index.mjs`: autenticação, /api/v1/me, /api/v1/me/state, /api/v1/me/data, /api/v1/catalog, export, push e outras rotas; nenhuma rota dedicada à recepção de receitas Recipfy foi identificada nessa inspeção. Não usar endpoint de estado do cliente para simular sincronização. `app/src/recipe-views.mjs` usa alimentos por ids, gramas, yield e method e preserva refeições registradas ao editar receita. Propor PR separado com contrato e migração, revisão e teste de regressão, não alterar core ou MyFitPenPal neste spike.
- https://github.com/jukazilli/MyFitPenPal/blob/a44f421b5e607088184fa95485035cd2376a5f61/app/worker/index.mjs
- https://github.com/jukazilli/MyFitPenPal/blob/a44f421b5e607088184fa95485035cd2376a5f61/app/src/recipe-views.mjs
- https://github.com/jukazilli/7venbox/blob/7ca59eea63bd50f6e84616bba8d9977aa5457848/docs/architecture/SATORTENET_APP_CONTRACT.md

## Matriz de homologação externa
| Gate | Teste exigido | Situação |
|---|---|---|
| Muse custom | Conectar URL HTTPS e login com conta de teste, descobrir tools, ler catálogo, executar write autorizado | Pendente; conta e endpoint de staging autorizados necessários |
| Reel → Muse | Reel próprio/autorizado com legenda, sem legenda, incompleto, privado/não acessível; testar iOS/Android | Pendente; não gravar dados protegidos nem assumir download |
| Recebimento e dedupe | Chamada real do Muse, schema, origem, revisão, mesmo id no retry | Local passou, agente real pendente |
| Permissões OAuth | Leitura somente, tokens expirados/revogados, audience inválida, conta A/B, refresh, step-up/consentimento | Apenas tokens locais e isolamento testados |
| Transferência MyFitPenPal | Grant, licença quando aplicável, id de destino, erro/mapeamento pendente, timeout/retry/duplicata, revogação, histórico preservado e sem log de consumo | Apenas fixture simulada testada |
| Compartilhamento direto | App/PWA como alvo de compartilhamento em dispositivos reais; alternativa colar link/texto | Pendente |
| Segurança | Threat model, SCA, rate limit, autorização, SSRF/XSS, replay, dados mínimos, registros sem segredos, exclusão/exportação | Pendente para produção |
| Meta | Conta dedicada de teste utilizável, documentação, jurídico, privacidade, suporte; marca liberada, aprovação e status oficial | Pendente, não enviar agora |

## Instrução de teste futuro para Muse (não usar URL local)
Quando houver endpoint público de STAGING autorizado e OAuth real, pedir: “Conecte o serviço Recipfy de teste em [URL aprovada]. Use somente acesso de leitura inicialmente, liste as operações e consulte um alimento de teste. Não envie dados pessoais. Depois de eu autorizar, salve uma receita de teste a partir do conteúdo que forneci; confirme o ID e status retornados.” Se custom MCP não estiver disponível na conta/região, avaliar conector oficial ou API documentada, sem contornar limitações.

## Submissão Meta
Nome provisório com risco já registrado na R02. Não enviar conector com marca não validada ou backend incompleto. Diretrizes oficiais exigem documentação de dados, segurança, classificação das tools e conta de teste independente de OTP/magic links ou intervenção. Criar conta teste isolada por procedimento aprovado e credenciais de teste por canal seguro, nunca enfraquecer SSO de produção. Portal https://platform.muse.ai/ e diretrizes https://platform.muse.ai/docs. Submissão e termos após autorização do titular; aprovação não garantida.

## Decisão e próximos passos
R03 local GO (27 checks). R03 externo não homologado, depende de staging HTTPS autorizado, conta Muse compatível, OAuth e endpoint real MyFitPenPal. R04 pode avançar documentação de produto, mantendo gates abertos. R05 deve fechar arquitetura, segurança e integrações antes do lançamento. Nenhum gasto, DNS, deployment, acesso a Instagram ou cadastro/submissão Meta foi efetuado.
