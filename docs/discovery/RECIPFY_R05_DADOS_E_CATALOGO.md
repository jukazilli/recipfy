# R05 — Dados, catálogo, cálculo e mídia
Proposta lógica (não é migration executável). Chaves UUID, timestamps UTC, valores numéricos decimais, constraints, paginação por cursor. Todas as escritas validam limites R04; identidade estável do core é o owner_id, não email.

| Entidade | Campos/restrições essenciais |
|---|---|
| app_profiles | core_subject PK; nome público opcional e opt-in |
| food_sources / food_releases | id, fonte, licença, URL, versão, checksum, data, atribuição, status |
| foods / food_versions | food_id estável, version_id imutável, release_id, source_record_id, nome, estado cru/cozido, valores por 100g, metodologia; unique(source, source_record_id, release) |
| food_aliases / food_measures | versão, alias/idioma, unidade, peso em g, proveniência; medida específica do alimento, nunca conversão volumétrica global |
| private_foods / private_food_versions | owner_id, versão, nutrientes opcionais, status privado; nunca aparece em busca pública |
| food_contributions | owner_id, referência/justificativa, proposta, status pending/approved/rejected, reviewer_id; aprovação cria versão separada |
| recipes / recipe_versions | owner_id, slug público quando publicado, revision immutable, title, steps, yield servings/grams opcionais, attribution, visibility; published_revision_id distinto de draft |
| recipe_ingredients | recipe_version_id, position, food_version ou private_version FK exclusiva quando resolvida; text, amount/unit, grams nullable, provenance, resolution status |
| nutrient_snapshots | recipe_version_id, algoritmo e releases, known totals, coverage por nutriente, yield, result_status; revisão nova não altera histórica |
| collections / collection_items | owner_id, name, recipe_id, posição, unique |
| imports | owner_id, source tipo e URL minimizada, external_id quando autorizado, status, sanitized payload, expiration, dedup key |
| media_objects | owner_id, random key, mime identificado, bytes, sha256, variant, rights, state, lifecycle, associated revision |
| publications / comments / reports | owner/author, recipe_version_id, state, published_at, mod reason codes, denúncia privada |
| integration_preferences | owner, target, auto_new_reviewed false default, consent_version, updated_at (grant central é autoridade) |
| outbox / transfer_receipts | owner, recipe_version_id, target, idempotency_key UNIQUE, status, attempts, available_at, lease_until, external_reference; não conter token |
| audit_events | actor pseudonimizado, event type, object ref, time, request id; sem conteúdo/segredos |
| usage_counters | owner ou chave abuse minimizada, action, window, attempts; update atômico |
Índices: owner+updated_at, release+source_id, state+available_at, visibility+published_at, normalização de busca e trigram se benchmark justificar. Cobertura calculada por nutriente, sem igualar ausência a zero. FK com deleção explícita; restrição de referências cruzadas a outro owner; evitar cascade de versões utilizadas.

## Catálogo: primeiro público, interoperável depois
1. Importador offline reproduzível a partir de edição licenciada TACO; guardar hash, fonte original, validação de linhas e coluna, unidades, valores ausentes, estado de preparo, atribuição visível. USDA FoodData Central CC0 como segundo conjunto após revisão. TBCA e Open Food Facts não entram até confirmar permissão e obrigações da licença por modalidade. 
2. Staging de releases: validar duplicatas, escala, decimal, valores faltantes, integridade e busca brasileira com/sem acento. Aprovar diff, publicar ponteiro da release em transação; rollback do ponteiro não altera snapshots. Sem misturar dados de cru/cozido nem preencher zero indevidamente.
3. MyFitPenPal pode usar referência estável + snapshot nutricional sem depender do catálogo Recipfy no momento da leitura. Nenhuma migração destrutiva do catálogo atual de MFP. Propor serviço/read-model compartilhado somente quando segundo consumidor comprovar necessidade, com API de leitura versionada e contratos de licença. Não compartilhar dados privados, nem conceder usuário SQL global ao MFP.
4. Alimento novo pelo usuário é privado; contribuição pública pendente fica fora dos resultados oficiais. Curadoria revisa fonte/veracidade, unidades, preparo e deduplicação. Se aprovado, criar versão pública nova e atribuir quando permitido; não modificar versões existentes. 
Fontes: https://nepa.unicamp.br/publicacoes/ ; https://fdc.nal.usda.gov/ ; revisão de licença por dataset, e não apenas pela homepage.

## Consistência nutricional
Para cada nutriente conhecido, contribuição = gramas comestíveis / 100 × valor da versão por 100g. Somar usando decimal, arredondar só para apresentação. Rendimento divide total quando conhecido e maior que zero; 100g de receita somente com peso final conhecido. Campo nulo propaga incerteza; resultado parcial informa total conhecido e itens faltantes, nunca como total completo. Quantidade a gosto continua válida em culinária, mas impede transferência automática se nutritivamente irresolvida. Ajustar porções escala gramas, não assume perdas/ganhos do preparo. Não estimar exatidão clínica; não sugerir restrição alimentar individual. 
Teste exemplo exclusivamente aritmético sintético: 150g de A (100 kcal, 20g carbo, 2g gordura, 4g proteína/100g) + 50g de B (200 kcal, 10g carbo, 10g gordura, 5g proteína/100g) = 250 kcal, 35g carbo, 8g gordura, 8,5g proteína; 2 porções = 125 kcal, 17,5g/4g/4,25g. Se B tiver proteína nula, mostrar 6g conhecidos, total de proteína incompleto. Energia de fonte não deve ser substituída automaticamente pela fórmula 4/4/9. Casos limites em R04.

## R2 e mídia
Upload autenticado para área de quarentena com chave aleatória, limite inicial 10 MiB e limite de pixels/dimensões antes de decodificar, validar magic bytes, aceitar JPEG/PNG/WebP e rejeitar SVG/HTML; verificar direitos de uso. Decoder seguro com time/memory budget, recodificar, remover EXIF/metadata, gerar WebP/AVIF ou fallback, derivados fixos (thumbnail + cover, meta 250 KiB por derivado; qualidade adaptativa). Se cliente pré-comprimir, ainda validar no servidor. Guardar originais só durante processamento (meta 24h); não servir original bruto. 
R2 privado, sem acesso público ao bucket; Worker verifica dono/publicação em cada acesso privado; conteúdo público apenas derivado aprovado, rota separada, ETag, versão no caminho; cache com TTL e purge em retirada, ciente que downloads prévios não são revogáveis. Signed URL apenas se necessário, TTL curto e nunca logado. Remover órfãos, imagem despublicada e dados de usuário via job auditável. Transformações com parâmetros fixos, nunca proxy de URL arbitrário. 
Estratégia: usar Images binding se testes comprovarem custo, qualidade e segurança, persistir derivados em R2 para evitar retransformação recorrente. Benchmark e quotas antes do uso em massa. Não armazenar Reels por padrão; só referência e dados que usuário autorizou, respeitar direitos.

## DB
Driver @neondatabase/serverless: HTTP para leitura/queries parametrizadas e transações não interativas; WebSocket Pool/Client apenas no escopo do handler se precisar transação interativa; fechar sempre ou comparar Hyperdrive em teste. Role runtime sem DDL/owner/BYPASSRLS, role migrations separada. Row-level security nas tabelas privadas com contexto por transação (SET LOCAL ou set_config local), política fail closed sem owner; consultar com filtro proprietário e testar role real, inclusive jobs. Nunca confiar só em RLS ou session state de pool. Restore isolado com dados sintéticos e restore de produção restrito, não clonar PII em preview.
Fonte técnica: https://neon.com/docs/serverless/serverless-driver ; https://developers.cloudflare.com/r2/ ; https://developers.cloudflare.com/images/pricing/ .
