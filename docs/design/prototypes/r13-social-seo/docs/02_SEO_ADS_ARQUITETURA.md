# R02 — SEO, monetização, arquitetura

## ADR-01 — superfície pública indexável e app social privado
Decisão: preservar stack e arquitetura existentes até auditar repositório. Para rotas públicas, SSR/SSG/ISR compatível com Cloudflare e stack atual; evitar app-shell/fragmentos. Dados reais no Neon e assets no R2/CDN se compatíveis. HTML de resposta deve conter H1, receita completa, links <a href>, title, descrição, canonical absoluto e JSON-LD coerente. JavaScript melhora interações, não é dependência para ler conteúdo público. Não importar framework novo sem justificativa.

| Rota | Produção indexável | Publicidade inicial |
|---|---|---|
| / | Sim | Após primeira grade, discreto |
| /receitas/ | Sim | In-feed após conteúdo suficiente |
| /receitas/:slug/ | Sim, se aprovada e pública | In-article após preparo; sidebar desktop |
| /categorias/:slug/ | Se conteúdo útil, não vazio | In-feed |
| /blog/ e /blog/:slug/ | Sim, editorial revisado | In-article |
| /colecoes/:slug/ | Somente coleções úteis curadas, fase 2 | Avaliar |
| /ingredientes/:slug/ | Somente conteúdo original útil, fase 2 | Avaliar |
| /perfil/:handle/ | Opt-in público, qualidade mínima | Não inicialmente |
| /feed/ | noindex inicialmente | Desligado inicialmente; posterior In-feed |
| /minha-biblioteca/, /perfil/, criação, configurações | Privadas, noindex + auth server-side | Não |
| Busca com parâmetros e filtros combinatórios | noindex, canonical conforme conteúdo, não no sitemap | Evitar inicialmente |
| Privada, rascunho, rejeitada, deletada, vazia | Não; 403/404/410 conforme acesso e estado | Não |

- Slug único estável, redirect 301 após renomear, 404/410 para removidas, não indexar URL falsa. Canonical coerente com URL final (apenas canonical não é garantia de exclusão); URL principal uniforme. Sem fragmentos como rotas.
- Sitemap XML por entidade, somente URLs públicas, aprovadas, HTTP 200 e canonical; lastmod real; sitemap index se necessário. robots.txt de produção declara sitemap e permite rastrear rotas públicas. Não bloquear URLs em robots se Google precisa ler noindex; auth real para privadas. Preview/staging protegidos por autenticação e noindex.
- JSON-LD Recipe: name, image, description, author, recipeIngredient, recipeInstructions (HowToStep), totalTime e campos reais adicionais (prepTime, cookTime, yield, category, cuisine). Nutrição só com dados verificados e unidades. aggregateRating só avaliações reais visíveis, nunca curtidas convertidas em estrelas. Organization quando autor institucional. ItemList em categorias/coleções, Article no blog, BreadcrumbList onde aplicável. Sem schema enganoso. Validar Rich Results Test de cada template.
- Open Graph e preview de compartilhamento com URL absoluta e foto específica. max-image-preview:large público; imagem editorial >=1200px de largura, altas resoluções, 16:9 para Discover e versões 1:1/4:3/16:9 para Recipe. Imagens geradas do protótipo são placeholders de baixa resolução (512px), não simplesmente ampliar artificialmente. Preferir fotografias de preparos reais com licença/autoria e captions claras.
- Core Web Vitals metas p75: LCP <=2,5s, INP <=200ms, CLS <=0,1; medir em produção, sem prometer. Assets WebP/AVIF, srcset, width/height, lazy fora do viewport, prioridade somente à imagem LCP, CDN cache e invalidação por publicação. Paginação com links HTML; scroll infinito apenas como melhoria sobre páginas acessíveis.
- Registrar Search Console, sitemap, inspeção URL e relatório de cobertura/receitas/Discover; medir impressões, cliques, CTR, conversão visita→cadastro e recorrência. Separar tráfego editorial, UGC e ferramentas.

## ADR-02 — monetização progressiva, sem prejudicar UX
AdSense continua principal hipótese inicial. Configurar AdPolicy central no servidor: environment production, aprovação do site, consentimento/autorização aplicável, conteúdo elegível, estado moderado e rota permitida. Feature flags por placement; jamais inserir scripts/requests antes de autorização. Reservar tamanho de slot para reduzir CLS. Identificar 'Publicidade', sem design que confunda com postagem ou botão. Não incentivar cliques, auto-refresh indevido ou cliques acidentais.

| Slot ID sugerido | Onde | Desktop | Mobile |
|---|---|---|---|
| home_after_recipes | Após primeira seleção de receitas | horizontal | responsivo, baixo |
| explore_infeed | Depois de 3+ cards e só com suficiente conteúdo posterior | largura da grade | largura completa |
| recipe_after_steps | Depois do preparo, antes da discussão | in-article | in-article |
| recipe_sidebar | Depois do autor | display lateral, não sticky intrusivo | ausente |
| blog_inarticle | Após seções de conteúdo suficiente | responsivo | responsivo |
| feed_infeed | Depois de 3+ posts como hipótese de teste, não regra do Google | in-feed | in-feed |

Inicial: receita e blog moderados primeiro; expansão por métricas e política; feed DESLIGADO até moderação robusta. Evitar anúncio na primeira dobra, criação, login, navegação, modo cozinha, perfil/biblioteca privada, estados vazios e páginas de baixo valor. Remover slots quando não elegíveis, preservar UX e não fingir preenchimento. Frequência inicial é hipótese, testar com tráfego real e aprovação. Implementar ads.txt e configuração AdSense com IDs reais fornecidos pelo owner, CMP aplicável, política de privacidade, termos, consentimento e revisão de LGPD. Não coletar informações desnecessárias. Não ativar sem autorização.

Afiliados fase 2: recomendações contextuais (utensílio associado à receita), produto com URL aprovada, disclosure explícito de comissão, rel=sponsored, sem preço inventado ou links disfarçados. Não ativar automaticamente. Receitas patrocinadas devem ser identificadas. Recipfy Plus opcional futuro, não substituir acesso grátis.

Métricas: RPM de página, receita por sessão, viewability, fill, CLS, bounce/engajamento, tempo de sessão, retorno, salvamento; comparar exposição vs controle e evitar decisões apenas por CTR.

## ADR-03 — UGC e workflow de publicação
Reutilizar IDs de usuários SSO, entidades existentes. Auditoria antes de migração. Modelo sugerido: recipes, recipe_ingredients, recipe_steps, recipe_media, recipe_categories, follows, reactions, comments, saves, moderation_cases, slug_redirects, editorial_articles. Campos separados visibility (public/unlisted/private), editorial_status (draft/pending/approved/rejected/archived), index_eligible, ads_eligible, timestamps e ownerId. Elegibilidade calculada/validada por serviço, não definida livremente pelo usuário. Aprovação baseada em conteúdo completo, original, permissões, segurança e revisão.
- Backend valida autorização por entidade; proteção CSRF, XSS, rate limit, uploads MIME/tamanho, processamento seguro, URLs assinadas privadas; auditoria de ações; denúncia, bloqueio, remoção e recurso.
- Conteúdo não listado não entra sitemap; privado não pode vazar HTML público nem assets. Revogação invalida cache, remove do sitemap e anúncios.
- Conteúdo de usuários é responsabilidade do publisher também para AdSense. Não publicar receitas/copiar imagens em massa, nem gerar conteúdo IA sem valor original e revisão. Direitos autorais e termos claros. Não misturar conta de demonstração, imagens ilustrativas e avaliações fictícias com produção.
- IA/MCP somente depois das fases de produto/backend/moderação, com tools de consultar diretrizes, criar/editar rascunho, enviar para revisão, consultar status e aprovar/publicar apenas com permissões específicas. Não habilitar publicação em lote irrestrita. Integrar ecossistema Satortenet após validação.

## Referências oficiais (revisadas no discovery anterior)
- https://developers.google.com/search/docs/appearance/structured-data/recipe
- https://developers.google.com/search/docs/crawling-indexing/javascript/javascript-seo-basics
- https://developers.google.com/search/docs/appearance/google-discover
- https://developers.google.com/search/docs/essentials/spam-policies
- https://support.google.com/adsense/answer/9189557
- https://support.google.com/adsense/answer/1355699
- https://support.google.com/publisherpolicies/answer/11112688
- https://support.google.com/publisherpolicies/answer/11169917
