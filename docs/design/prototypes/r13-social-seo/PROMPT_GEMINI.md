# Prompt para Gemini — implementar Recipfy R02

Você é o engenheiro responsável pela continuação da Recipfy no ecossistema Satortenet. O pacote R02 é a referência visual e técnica aprovada para avaliação, não uma substituição do aplicativo atual. Leia README, docs/01_UI_UX.md, docs/02_SEO_ADS_ARQUITETURA.md e docs/03_ACEITE.md; rode localmente o protótipo.

Objetivo: evoluir Recipfy para rede social gastronômica com catálogo público indexável, experiência responsiva, conteúdo editorial original e monetização AdSense progressiva. Preserve identidade, SSO Satortenet, funcionalidades existentes e a infraestrutura real (Cloudflare, Neon e demais componentes que encontrar). Não invente stack, banco ou contrato de API.

1. Faça pull do repositório Recipfy real, descubra arquitetura, rotas, modelo de dados e componentes existentes. Compare as superfícies com o R02. Avalie rotas públicas SSR/SSG/ISR, dependências, caching, privacidade, dados e política de anúncios. Elabore ADRs e plano de implementação incremental com riscos, migrações aditivas e rollback. **Apresente o plano e aguarde meu aceite antes de alterações irreversíveis ou deploy.**
2. Em branch própria, implemente tokens e componentes responsivos, Home, Explorar, Feed, receita detalhada com URL real, checklist e modo cozinha, blog e ferramentas. Use a direção visual aprovada e preserve os atalhos de biblioteca/perfil. Reutilize componentes existentes, não copie o JS demonstrativo.
3. Implementar serviços e persistência com SSO, CRUD, visibilidade, interações, moderação e autorização. Testes de acesso, SQL/migrações seguras, R2 conforme stack. Não usar localStorage como fonte de verdade.
4. Entregar SEO técnico conforme ADR: HTML público completo sem JS, canonical, metadados, JSON-LD, sitemap, robots por ambiente, redirects e performance. O preview mantém noindex; produção precisa liberar somente conteúdo elegível. Fotos reais de alta resolução, sem avaliações ou dados fake.
5. Implementar apenas o inventário publicitário e feature flags + consentimento e política. Não ativar AdSense, afiliados ou pagamento sem autorização e credenciais/configuração oficiais. Anúncios jamais interrompem modo cozinha ou aparecem em fluxo privado e conteúdo inelegível.
6. Executar checklist de aceite e registrar screenshots desktop/mobile, testes unitários, integração, acessibilidade, SEO e métricas. Não declarar testes que não rodou. Corrigir divergências. Apresentar diff e aguardarmos aceite antes de publicar.
7. MCP é a última etapa, apenas após engenharia, produto, moderação e UX validados; documentar suas ferramentas e autorizações, começando por rascunho e revisão. Depois propagar integração correta no ecossistema Satortenet.

Ao concluir, entregue relatório sucinto de mudanças, rotas, migrações, comandos, testes, riscos residuais, rollback e próximos passos. Não publicar automaticamente o protótipo, não tocar dados existentes sem confirmação e não inserir dados demonstrativos em produção.
