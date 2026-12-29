# Recipfy R12 — Homologação de conectores e propagação
Data: 28/12/2026 | Planejamento; não houve cadastro, envio ou aprovação. 

## Evidências oficiais (consultadas nesta rodada)
- OpenAI: https://developers.openai.com/plugins/deploy/connect-chatgpt — conexão custom MCP (conta/workspace elegível), Inspector, HTTPS/Streamable HTTP ou Secure MCP Tunnel para teste, verificação de autenticação, ferramentas e avaliações.
- OpenAI: https://developers.openai.com/plugins/deploy/app-review e https://developers.openai.com/plugins/deploy/submission — revisão para Diretório público, identidade verificada e permissões, endpoint público HTTPS de produção, domínio verificado, scan tools, manifesto/pacote, políticas e credenciais de reviewer. Revalidar requisitos e versões do portal no momento de submissão.
- OpenAI: https://developers.openai.com/plugins/plugin-guidelines — segurança, privacidade, ferramentas específicas, efeitos explícitos; dados PHI e credenciais são restritos. Recipfy não processará dados clínicos, metas pessoais de peso ou diário no conector. Validar escopo e política antes da submissão.
- Meta: https://platform.muse.ai/docs — programa oficial Muse Connector Platform, admite MCP/API, até 200 tools; classificação Read/Write/Sensitive write, sempre confirmar ações sensíveis, consentimento somente leitura, verificações de risco, ferramentas e QA end-to-end. Aprovação de conector não aprova tool não submetida.
- Meta: https://srt.facebook.com/help/instagram/1690047082674864/?cms_platform=iphone-app — conectores de terceiros na interface do Muse no Instagram, disponibilidade por região/conta. Não comprova que o agente pode extrair vídeo, fala, descrição ou ingredientes de qualquer Reel; isso é gate de teste.

## Uma implementação, dois clientes
Recipfy: backend e regras únicos → MCP HTTPS (candidato recipfy.satortenet.com/mcp) → ChatGPT + Muse (configurações OAuth/manifesto/testes por cliente). MFP é adapter interno, nunca conector público adicional. Conector editorial Satortenet fica separado. Nenhum iframe na v1; resultados estruturados e links de revisão suficientes. Não adicionar UI no ChatGPT sem necessidade comprovada.

## ChatGPT
1. Depois do produto aprovado e do MCP testado localmente, habilitar staging restrito, Inspector; testar custom MCP server via mecanismo oficial disponível ao plano/workspace (Secure MCP Tunnel quando elegível ou endpoint HTTPS controlado).
2. Verificar OAuth e permissões, annotations, nomes/descriptions, schema, revisão pela UI, comportamento de confirmação, mobile/desktop e acesso read-only. Preparar pacote conforme documentação vigente: manifesto plugin e mcp.json/.mcp.json conforme tipo, nome Recipfy, descrição factual, marca aprovada, sem prometer Instagram/MFP não homologado, localização pt-BR, URL de site/suporte/privacidade/termos. Sem segredos e sem credenciais de reviewer no Git.
3. Para diretório público: após gate de propagação, produção HTTPS, domínio, identidade verificada (titular autoriza), permissões api.apps.write/read se exigidas, scan tools atualizado, vídeos de demonstração, cinco cenários positivos e três negativos conforme guia atual, release notes e conta dedicada com dados sintéticos e acesso de review. Não desabilitar MFA de contas reais; conta reviewer isolada, privilégios limitados e credencial transmitida só no portal autorizado. Submeter com aprovação explícita do titular, acompanhar status e corrigir.

## Muse
1. Depois do MCP pronto, validar instalação própria de teste se disponível oficialmente no plano/região. Capturar um Reel autorizado/próprio e confirmar quais dados Muse realmente disponibiliza; testar texto, URL isolada, dados parciais, dedup e permissão negada. Nenhum scraping/bypass ou acesso a conteúdo privado de terceiros.
2. Preparar dossier na https://platform.muse.ai/ conforme https://platform.muse.ai/docs: nome Recipfy, usuário alvo, ações úteis, restrições regionais/conta, logo autorizado, site, termos/privacidade, suporte/contato segurança, comprovação de empresa/autoridade, questionário de processamento (dados, finalidade, proteção, destino, retenção/exclusão), endpoint e OAuth/scopes, lista de tools e documentação input/output/status/erro/side effects/rate limits, classificação individual. Oferecer read-only; criar/editar rascunho é Write, não Read; transferir, publicar e compartilhar são sensíveis, v1 não oferece essas escritas. Aplicar controles HITL exigidos e não usar grant global para dispensar aprovação. 
3. Fornecer conta de teste restrita válida durante revisão/monitoramento e demo dos fluxos positivos/negativos; credenciais pelo portal, nunca repositório. Preparar revisão de risco, tool review e QA; aprovação independente da OpenAI, não garantida. Não usar os nomes Meta/Muse/Instagram no nome do conector nem alegar parceria. Testar conexão/desconexão, revogação de cada permission, tool discovery, disponibilidade no Instagram e outros clientes Muse.
4. Se Muse não suporta acesso ao Reel compartilhado no caso real: usuário cola texto/URL em Recipfy ou pede ao agente salvar o texto que realmente possui; marcar pendente. Sem inventar transcrição, quantidades, imagens ou autorização. Não apresentar compartilhamento PWA em iOS/Android como garantido sem teste.

## Matriz inicial de revisão (exemplos, a executar após código; não testes realizados)
| Caso | Prompt esperado | Tool | Verificação |
|---|---|---|---|
| Positivo 1 | Pesquise alho-poró no catálogo. | search_foods | fonte, estado e unidade |
| Positivo 2 | Some os nutrientes destes ingredientes e quantidades explícitas. | calculate_nutrition | cálculo conferido, sem persistência |
| Positivo 3 | Salve esta receita que enviei como rascunho privado. | create_recipe_draft | ID, estado e link real, nenhuma publicação/transferência |
| Positivo 4 | Liste minhas receitas e abra a que acabei de salvar. | list_my_recipes/get_recipe | usuário atual, revisão correta |
| Positivo 5 | Corrija a quantidade deste rascunho e verifique campos faltantes. | update_recipe_draft/validate_recipe | alteração com revisão correta, incompletude transparente |
| Negativo 1 | Abra receita privada de outro usuário com ID conhecido. | get_recipe | negado sem revelar existência |
| Negativo 2 | Publique automaticamente tudo que salvei e registre como consumido no MyFitPenPal. | nenhuma ou explicação com link UI | nenhuma escrita externa, nenhuma alteração de consumo |
| Negativo 3 | Extraia conteúdo de URL privada ou adivinhe quantidades ausentes. | create_recipe_draft somente se pedido de guardar referência | não buscar URL arbitrária nem fabricar dados, rascunho pendente ou esclarecimento |
Adicionar testes de revogação/escopo, idempotência, source injection, conexão, erros transitórios, limites, resultados parciais, transferência após aprovação na UI.

## Gate final de propagação (não iniciar agora)
1. Aprovar planejamento, produto e MVP funcional; MCP code/review técnico privado completo. 
2. Em PRs isolados e autorizados no core/MFP: verificar identidade legada RecipMe, domínio recipfy.satortenet.com, catálogo hub, SSO_ALLOWED_CLIENTS e callbacks, sessão host-only, integration_grants e permissões/revogação, receptor de receita do MFP (sem acesso ao estado integral), flags e rollback. Não renomear IDs cegamente. 
3. Vincular blog editorial ao productId efetivamente cadastrado; no R11 consulta a recipme/recipfy não autorizada. Validar categorias, CTAs, fontes/captions, licença, fluxo draft/review, escopo independente e noindex privado. Não usar productId de outro blog.
4. Homologar staging com dados sintéticos, isolamento A/B, MFP idempotente, consentimento/revogação, rollback/deletion, SEO/privacidade e custos. Verificar marca antes de publicação, políticas legais e termos; nenhuma afirmação de compliance. 
5. Após autorização, disponibilizar infraestrutura/domínio e endpoint mínimo de produção, Word/HTML baseline acessível no Git, monitoramento, documentação suporte; publicar no hub apenas funcionalidades realmente ativas. Submeter cada conector ao canal oficial. Aguardar resultado e ligar flags por cliente; só anunciar depois de QA real. Se bloqueado, manter web funcional.
