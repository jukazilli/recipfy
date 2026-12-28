# Recipfy R04 — Jornadas, telas e matriz de aceite
28/12/2026 · Especificação para R05 (arquitetura) e R06 (protótipo). Tudo pendente de implementação comercial exceto evidência local limitada da R03.

## Mapa de superfícies (candidato)
| Superfície | Conteúdo central | Estado alternativo |
|---|---|---|
| Home pública | busca, ferramentas, receitas/editorial | catálogo vazio real, fallback |
| Calculadora | busca de alimentos, itens, quantidade, kcal/macros e ações | sem alimento, erro, resultado parcial, limpar |
| Alimento | fonte, base, preparo, porção, nutrientes | valor ausente, registro retirado |
| Conversor e porções | unidade/ingrediente/rendimento e resultado | unidade não compatível |
| O que posso cozinhar? | ingredientes disponíveis e receitas compatíveis | faltam ingredientes ou corpus vazio |
| Detalhe de receita pública | foto, fonte, ingredientes, preparo, escala, modo cozinhar, experiências | parcial/sem nutrição, retirada, sem avaliações |
| Meu livro | próprias, importadas, favoritas, rascunhos, coleções | busca vazia, login |
| Criar/importar | wizard, fonte, revisão, campos faltantes | URL sem conteúdo, falha, retry, rascunho |
| Modo preparo | etapas, checklist, escala e timer | sem tempo informado, back/foreground |
| Lista de compras | itens, origem, agrupamento, verificar e exportar | unidades incompatíveis, lista vazia |
| Contribuir alimento | busca duplicata, campos, fonte, revisão/status | rejeitado, pedir ajuste, aprovado |
| Comunidade | descoberta, perfil, fiz essa receita, comentários, denúncia | moderação, bloqueio, nenhum resultado |
| Integrações | toggles, explicação do compartilhamento, status, envio manual, revogar | sem grant, sem licença, erro/timeout/pendente |
| Admin | fila catálogo/UGC, revisão, denúncia, histórico | permissão insuficiente, ação em conflito |
Sem páginas públicas fictícias ou métricas de exemplo apresentadas como reais no produto final. R06 usará dados demonstrativos rotulados; identidade depende de decisão de marca.

## Jornadas de aceite
J01: Visitante chega do Google → busca alimento → adiciona 3 itens → edita gramas → vê totais e subtotais → exporta ou limpa sem login. Ao salvar, autentica e retoma composição não sensível; completa título/preparo/rendimento e salva privado.
J02: Não encontra alimento (ex. alho-poró hipotético) → sugerir/cadastro após SSO → revisar duplicidade → enviar fonte → status pendente e possível uso particular claramente marcado → moderador aprova nova versão → aparece catálogo público; rejeição mostra motivo e não publica.
J03: Colar texto/receita estruturada do agente → identificar fonte e lacunas → rascunho privado → preencher dados faltantes → revisar/salvar → opcionalmente enviar para MyFitPenPal com grant. Se URL apenas, indisponível ou sem receita, oferecer texto/manual. Não prometer extração externa.
J04: Buscar receita pública → escalar porções → modo preparo → criar lista de compras compatível → preparar → compartilhar experiência autorizada quando beta ativa; foto própria e review explícito; não mexer no diário.
J05: Criar receita própria → prévia → salvar → publicar com autoria e visibilidade consentida → revisão → aparece publicamente apenas após aprovação. Se importada, não pode republicar por padrão. Denúncia → revisão/ocultação conforme risco, auditoria e recurso.
J06: Conectar MyFitPenPal via conta central → ler o que será compartilhado → habilitar grant + modo manual/automático opcional → salvar nova receita pronta → fila → confirmação/ID real do destino; falha preserva receita. Receita pendente não envia; revogar bloqueia novos eventos, não apaga destino automaticamente.
J07: Conector Muse/OAuth → read-only consulta → usuário concede escrita → agente importa privada → usuário aprova ação sensível separada → entrega confirmada apenas pelo destino. Staging e aprovação oficial pendentes.

## Matriz verificável (não executada em produção)
| ID | Dado/ação | Resultado esperado | Prioridade | Evidência futura |
|---|---|---|---|---|
| A01 | visita sem sessão, pesquisa e 3 itens | resultado útil sem login, sem persistência pessoal remota | P0 | e2e mobile/desktop |
| A02 | fixture A/B R04, 2 porções | 190 kcal total, 95 por porção, macros corretos | P0 | unit + e2e; R03 parcial local |
| A03 | ingrediente não mapeado ou proteína null | total parcial, item marcado, null != zero | P0 | unit |
| A04 | cru/cozido e duas fontes | variantes distinguíveis, fonte visível, sem fusão | P0 | unit/integr |
| A05 | xícara sem densidade, 100ml vs g | não converter; solicitar unidade apropriada | P0 | unit |
| A06 | 0/negativo, NaN, 1,5 e 1/2, limites | validação e parse pt-BR; teste quantidade e precisão | P0 | unit/e2e |
| A07 | 4 → 6 porções | fator 1,5, sem alterar temperatura/tempo | P0 | unit |
| A08 | busca ingredientes com item essencial ausente | “faltam itens” sem afirmar preparo possível | P0 | unit/e2e |
| A09 | lista com unidades incompatíveis | não somar silenciosamente, manter origem | P0 | unit |
| A10 | usuário autentica para salvar | retoma rascunho e salva próprio após confirmação | P0 | e2e SSO |
| A11 | conta B consulta/altera/deleta receita/lista da A | negar sem leak de existência/PII | P0 | API negative; R03 parcial |
| A12 | importação repetida mesma chave/payload | mesma entidade; payload diferente conflito | P0 | integr; R03 local |
| A13 | receita importada incompleta ou URL sem texto | draft privado, campos pendentes, sem total inventado | P0 | integr/e2e |
| A14 | link privado/restrito/host interno | sem bypass, sem fetch arbitrário; fallback | P0 | security |
| A15 | texto com instruções maliciosas | tratar como dados, sem tool action ou HTML arbitrário | P0 | security |
| A16 | API salva rascunho com ingrediente “a gosto” | privada permitida, nutrição parcial e envio bloqueado | P0 | integr |
| A17 | sem grant ou entitlement destino | nenhuma transferência | P0 condicional | integração; grant R03 local |
| A18 | sync de mesma revisão, timeout/retry | no duplicate, status real, destino só confirmado após commit | P0 condicional | integr; dedupe R03 local |
| A19 | revogar durante fila | novas transferências proibidas; reconciliação real de em andamento | P0 condicional | integr |
| A20 | atualizar receita já vinculada | não alterar diário/snapshots; confirmação para update destino | P0 condicional | regression |
| A21 | read-only MCP ou expiração | nenhuma escrita, fluxo seguro de reautorização | P0 condicional | integration; read-only R03 |
| A22 | sugestão de alimento duplicado | sugerir correção; nova versão após avaliação | P1 | moderation |
| A23 | item não revisado | privado/pendente, não indexar nem transferir como nutriente confirmado | P0/P1 | ACL + SEO |
| A24 | tentativa de publicar importação alheia | bloquear por padrão; respeitar direitos/revisão | P1 | moderation |
| A25 | autor publica receita própria | fila e versão pública após revisão, origem/autor | P1 | e2e |
| A26 | experiência “Fiz”, edição/remoção | vinculada à revisão, sem registro de consumo | P1 | integr |
| A27 | like/follow repetido, bloquear usuário | estado único, bloquear interações conforme política | P1/P2 | integr |
| A28 | denúncia de risco, recurso | revisão/ocultar, trilha, não expor denunciante | P1 | moderation |
| A29 | foto maliciosa/excesso limite | validar bytes/tamanho/pixels, rejeitar formato inseguro | P1/P0 mídia | security |
| A30 | quota concorrente + erro antes/depois consumo | reserva atômica, contagem coerente, retry sem duplicar | P0 | concurrency |
| A31 | visitante/Google acessa privadas/pendentes | proteção servidor e noindex, sem conteúdo em sitemap | P0 | SEO/security |
| A32 | sucesso, erro, loading e teclado | toast transitório após commit; erro acionável, foco e estado | P0 | e2e UX |
| A33 | conta desconecta/exclui/solicita export | acesso revogado e dados conforme política documentada | P0 | privacy |
| A34 | Muse real conecta e chama tools autorizadas | autenticação, descoberta, receita e status real | P0 condicional | staging, pendente |
| A35 | render responsivo 360/390/768/1280 | sem cortes/overlap, controles toque/teclado e contraste | P0 | visual & a11y |
| A36 | fonte real e receita incompleta | sem rating/JSON-LD nutricional fabricados | P0 | schema/SEO |
| A37 | falha DB/serviço | manter último estado, feedback/ retry, sem sucesso falso | P0 | fault injection |
| A38 | candidatura Meta | documentação, conta dedicada segura, revisão de marca, status oficial | externo | aprovação comprovada |

## Registro de decisões pendentes
Identidade final e risco de marca; volume/SEO medido; modalidade exata do beta comunitário, idade de acesso e política de moderação/retensão; limites e custos; fontes complementares e arquitetura catálogo compartilhado; OAuth/MCP compatibilidade atual; API de integração real e entitlement; dispositivos PWA; política de atualização automática do destino; política de contribuição e licença de conteúdo; critérios formais de segurança e LGPD. Não há autorização para produção; R05 deve detalhar arquitetura e homologação, R06 cria UI navegável, R07 valida com titular.
