# Recipfy R03 — MCP: prova de conceito local
28/12/2026 · Resultado: GO para viabilidade do protocolo e fluxo local; NO-GO para anúncio de integração oficial, produção ou submissão à Meta.

## Objetivo
Testar se um agente pode receber ferramentas MCP, enviar uma receita estruturada, calcular nutrientes, salvar rascunho privado e iniciar uma transferência autorizada sem duplicatas. Validar quais passos ainda dependem de acesso e engenharia real.

## Implementação e resultados
Código isolado em `poc/r03_mcp/`. Python 3.12.16, MCP Python SDK 1.29.0 (instalado no ambiente), FastMCP, Streamable HTTP real em loopback, SQLite temporário; dados nutricionais e contas totalmente sintéticos. Teste independente com cliente do SDK, não chamada direta das funções. 27 verificações passaram, comando `python test_protocol.py`; saída real em TEST_RESULTS.txt. `python -m py_compile server.py test_protocol.py` também passou. Versão negociada 2025-11-25, não a especificação atual 2026-07-28. Não escolher Python/SQLite como stack final: é uma prova isolada.

| Grupo | Estado demonstrado |
|---|---|
| Transporte MCP | HTTP 401 sem token/inválido, initialize de 3 clientes, tools/list de 7 tools com anotações, tools/call |
| Nutrição | consulta sintética, soma determinística 190 kcal / 2 porções = 95 kcal, 36g carboidratos, 7g proteína, 2g gordura no total; ingrediente faltante sinalizado; negativo rejeitado |
| Privacidade | token somente leitura impedido de importar; conta B impedida de ler/salvar/enviar receita e consultar envio da A |
| Persistência | cria draft, repetição de mesma chave retorna mesmo id, mudança de payload com mesma chave retorna conflito, salva completo, bloqueia incompleto; registros SQLite conferidos |
| Transferência | grant ativo + aprovação única de fixture confiável, nega ambos ausentes, vincula aprovação à receita e conta, repete mesma chave sem duplicar, revogação bloqueia transferência; apenas registro **simulated_delivery**, não envio externo |
| Muse e Instagram | não executados; não há acesso ao Reel, OCR, extração de áudio, scraping ou conta Muse |
| MyFitPenPal | não chamado; sem modificação de arquivos, estado, integração ou diário real |

## Contrato de ferramentas do spike
| Tool | Classe | Scope | Inputs principais | Retorno/efeito |
|---|---|---|---|---|
| search_foods | Read | foods:read | query | lista de fixtures |
| calculate_nutrition | Read | foods:read | ingredients[], portions? | total/per_portion; complete/missing; source synthetic |
| import_recipe | Write | recipes:write | name, source_url, ingredients[], portions, request_key, method | draft privado; id/replayed; não lê URL |
| get_recipe | Read | recipes:read | recipe_id | composição privada do owner e cálculo |
| save_recipe | Write | recipes:write | recipe_id | saved ou REVIEW_REQUIRED, sem publicar |
| send_to_myfitpenpal | Sensitive write (candidato) | integrations:write | recipe_id, request_key, approval_id | simulated_delivery, external_write=false e consumption_logged=false |
| get_sync_status | Read | recipes:read | delivery_id | status local do owner |
O scope de leitura do agente permite consulta, mas não alteração. Schema de entrada com máximo de 50 ingredientes, massas >0 e limitadas, rendimento inteiro positivo, limites de texto, sem owner na entrada. Fonte aceita apenas HTTPS Instagram e example.test, sem query/fragment/credenciais e sem requisição à URL. Isso não é um validador universal para produção. Aprovação não é criada pelo agente; teste insere registro local via fixture. Erros de negócio ok=false e código; erro de autorização por tool error e de autenticação por HTTP 401. SDK produz structuredContent conforme teste. Schema de saída genérico no spike; definir outputs tipados e versões na engenharia.

## O que falta para implantação segura
- OAuth real com Resource Metadata, servidor autorizado, PKCE, audience, issuer, expiração/revogação, scopes por ferramenta, TLS e onboarding seguro; não usar o emissor fictício, tokens estáticos do spike, cookie de sessão do browser como bearer ou solicitar segredos em chat.
- Avaliar SDK TypeScript/Workers com versão mantida, pin/lockfile, security review, compatibilidade de protocolo com o Muse. A revisão de julho/2026 altera lifecycle, elimina handshake na versão nova e prevê MRTR. Teste local usou versão anterior; não comprova a atual nem a da Meta.
- UI confiável e autorização também para transferências automáticas antes de iniciar ações sensíveis; não permitir que um booleano do agente substitua a aprovação. Grant revogável e fase de consentimento separada.
- Neon transacional, tabela de versões, idempotência por owner/revisão, outbox persistente e retries com backoff e reconciliação. Falha remota não pode apagar receita nem registrar sucesso. Revogação impede novos envios; definir política de dados já compartilhados. Teste de queda, timeout, concorrência, rollback, segurança, dependências, alertas, rate limit e métricas.
- Catálogo licenciado e proveniência real, matching por estado do alimento/unidade e revisão humana quando ambíguo, sem inventar nutrientes/quantidades. Editar draft e preservar revisões e snapshots.
- Limites, custos e retenção. Não há estimativa de custo de IA ou licença validada nesta rodada.
- PWA share target experimental e com compatibilidade limitada; verificar Android/iOS reais e oferecer copiar link/texto como fallback. Não prometer integração nativa iOS antes de validação.
- Revisar direitos/autorização de conteúdo, fontes e privacidade. Não copiar mídia protegida, não fazer scraping ou fetch arbitrário.

## Evidências oficiais consultadas
https://platform.muse.ai/docs — classificação Read/Write/Sensitive, OAuth read-only quando possível, mínimo de dados, teste dedicado, processo de aprovação.
https://platform.muse.ai/ — submissão e distribuição oficial condicionadas à aprovação.
https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization — resource server OAuth 2.1 e metadados.
https://blog.modelcontextprotocol.io/posts/2026-07-28/ — mudanças do protocolo atual.
https://github.com/modelcontextprotocol/python-sdk/blob/main/docs/run/authorization.md — referência SDK; versão main pode diferir do instalado.
https://developer.mozilla.org/en-US/docs/Web/Progressive_web_apps/Manifest/Reference/share_target — disponibilidade limitada e necessidade de instalação.
