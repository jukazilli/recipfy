# R05 — Contrato candidato para MCP e sincronização
Não é API publicada. Muse e integração externa não homologados. Reutilizar regras R04 e prova local R03.

## Caminho feliz
Instagram compartilhar → Muse recebe Reel conforme capacidade real do cliente → usuário pede salvar → Muse autorizado chama MCP com dados estruturados da receita → Recipfy cria rascunho privado e retorna link de revisão/status. Se Muse só fornecer link ou texto parcial, guardar referência e marcar incompleto, não prometer transcrição. Usuário revisa quantidades e correspondência dos alimentos; cálculo utiliza catálogo versionado. Ao concluir revisão, se concessão central ativa, MFP habilitado, preferência auto_new_reviewed ativa e dados completos, criar evento outbox para nova receita. Se não, manter privada e oferecer envio manual. Nunca registrar consumo automaticamente.
 
## MCP remoto
Endpoint candidato HTTPS /mcp; Streamable HTTP. Distinguir login SSO do site de autorização OAuth do recurso MCP. Core atual demonstra sessão web e concessões entre apps, não comprova servidor OAuth MCP; avaliar extensão segura coordenada do Account ou authorization server compatível ligado à identidade central, sem senha duplicada. Expor metadata protegido RFC9728/servidor de autorização conforme versão negociada; consentimento por escopo, PKCE, redirect allowlist, token audience/resource exato, issuer/signature/expiry ou introspection, deny replay/invalid origin; token curto e revogação verificada a cada escrita; não aceitar cookie web, ID token ou bearer de outro serviço. Não repassar token Muse ao MFP.
Ferramentas (nomes candidatos a mapear para os sete da POC, manter compatibilidade somente depois de comparar schemas):
| Tool | Escopo | Efeito |
|---|---|---|
| search_foods | foods:read | busca pública curada |
| calculate_nutrition | nutrition:calculate | cálculo determinístico sem persistência |
| create_recipe_draft | recipes:write_draft | salva privado; idempotência |
| get_recipe_draft | recipes:read_draft | acesso proprietário limitado |
| validate_recipe | recipes:read_draft | relatório de lacunas, sem finalizar revisão automaticamente |
| request_transfer | recipes:transfer | pedido sujeito a aprovação explícita, grant, entitlement e completude |
| get_transfer_status | recipes:transfer | próprio status, nunca token/snapshot de terceiros |
Mapeamento verificado na POC de R03: search_foods→search_foods; calculate_nutrition→calculate_nutrition; import_recipe→create_recipe_draft; get_recipe→get_recipe_draft; save_recipe→revisão na UI e validate_recipe apenas leitura (mudança incompatível intencional); send_to_myfitpenpal→request_transfer; get_sync_status→get_transfer_status. A POC permanece inalterada; decidir versionamento antes da implementação; ferramenta não publica receita, não habilita grant, não encerra revisão humana, não registra consumo. Input/output schema estrito, additionalProperties false onde possível, max lengths e enum; structuredContent com status e erros previsíveis; evitar conteúdo sensível em logs. Provar negociação 2025-11-25 e 2026-07-28 com SDK/cliente alvo; não assumir suporte do Muse. 
Contrato create_recipe_draft candidato:
```json
{"idempotency_key":"client-operation-uuid","source":{"provider":"instagram","url":"https://www.instagram.com/reel/example/"},"recipe":{"title":"Receita de exemplo","ingredients":[{"text":"alho-poró a gosto","amount":null,"unit":null,"food_version_id":null}],"steps":["Misture os ingredientes."],"servings":null},"rights":"private_reference"}
```
Exemplo sintético, URL não real. Retorno {draft_id, status:"needs_review", unresolved_count, review_url}; validar máximo 50 ingredientes, 30 passos conforme R04; URL não baixada; não confiar em nutrientes informados pelo cliente, buscar versão oficial/privada do proprio owner e recomputar. Idempotency key scoped ao sujeito/cliente/operação; hash divergente => 409 lógico, mesmo payload => mesmo efeito. 

## Adapter MyFitPenPal
Propor endpoint privado POST /api/v1/internal/imports/recipfy/recipes, via binding dedicado (ou canal autenticado equivalente se ambientes separados), não roteável pela internet. Exigirá PR no repo MFP. Payload versão 1:
```json
{"schema_version":1,"event_id":"event-uuid","source":"recipfy","recipe_id":"recipe-uuid","revision":1,"recipe":{"title":"Exemplo sintético","servings":2,"yield_g":null,"ingredients":[{"food_version_id":"food-version-uuid","source_release":"example-v1","label":"Ingrediente exemplo","grams":100}],"steps":["Misture."],"nutrition":{"status":"complete","kcal":100,"carbs_g":10,"fat_g":4,"protein_g":6,"algorithm_version":"v1"}}}
```
Não é formato atual do MFP; alinhar mapeamento e semântica após revisão. Identidade/endereço do sujeito e autorização são autenticados na camada de serviço (token de delegação curto audience MFP ou binding + validação central do ator/grant, conforme contrato novo aprovado); jamais confiar em user_id informado pelo body sem vínculo criptográfico/validação. Destino verifica entitlement próprio, grant ativo e escopo, event_id, revisão e schema, sem ler banco Recipfy. Confirmar retorno {status:"imported"|"already_imported", destination_recipe_id}; 401/403 negado, 409 conflito, 422 validação, 429/503 transitório. IDs não sensíveis apenas em logs restritos.
MyFitPenPal mantém receita e snapshots do histórico. Não sobrescrever versão já registrada; novas revisões são envio manual explícito e destino decide como disponibilizá-las sem mudar registros de consumo. Não enviar dados de saúde/diário na direção inversa. MFP indisponível não impede revisar/salvar receita.

## Outbox
Transação SQL única: concluir revisão + snapshot imutável + outbox quando elegível. Idempotência unique(owner,target,recipe_id,revision,kind). Worker publica ID mínimo na fila; cron de reconciliação recupera outbox não publicado, com lease e backoff para evitar despertar DB excessivamente. Consumer carrega evento, revalida grant/entitlement, estado/owner, preferência para automático, direito/qualidade/completude imediatamente antes do envio; destino revalida. Se desabilitar integração, cancelar pendentes; se consentimento mudar na corrida, destino nega novos envios. Uma entrega em andamento já aceita não pode ser magicamente revertida, informar. 
Estados: pending -> leased -> sent_to_queue -> processing -> delivered; retry_wait para indisponibilidade, blocked_revoked/blocked_entitlement para autorização, rejected_validation, dead_letter após orçamento. Estado independente do rascunho. Retentativas máximas candidatas 5 com jitter e janela 24h, não repetir 4xx sem ação; Retry-After limitado, ausência de confirmação permite retry idempotente; DLQ sem receita/token, manutenção auditada. No P0 sem MFP homologado, feature flag off.
Provas de aceite adicionais: duplicata 20 chamadas simultâneas, falha entre commit/publicação, timeout após escrita destino, revogação entre enqueue e send, troca de owner, entitlement vencido, edição durante envio, versão desconhecida, parcial, atualização manual, falha de fila, logs sem token. 

## Gate Muse
1. Identificar documentação, capacidade do agente de compartilhar Reel / interpretar e chamar MCP remoto personalizado e identidade do programa de conectores. Não presumir que a Meta aceita terceiros.
2. Testar com conta autorizada e conteúdo próprio/permitido em staging; OAuth e schemas reais; validar limites, políticas, processo de revisão e divulgação de privacidade.
3. Submeter somente quando houver canal oficial confirmado e autorização do titular. Sem scraping de Reels ou bypass de autenticação. Se impossível, oferecer colar texto/URL e criar rascunho manual; eventual compartilhamento PWA depende de suporte browser/SO, especialmente iOS, não promessa.
Referências: https://modelcontextprotocol.io/specification/2025-11-25/basic/authorization ; https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization ; https://developers.cloudflare.com/agents/model-context-protocol/ ; R03 e R04 do repositório.
