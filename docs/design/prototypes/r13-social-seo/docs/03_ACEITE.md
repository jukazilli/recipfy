# Checklist de entrega R02 — Gemini

## Antes de codar
- [ ] Fazer pull e inventariar rotas, componentes, modelos, migrações, SSO, Cloudflare, Neon, R2 e requisitos do produto existente; preservar fluxos e conteúdo.
- [ ] Apresentar diferenças R01/produção/R02, plano, ADRs e riscos; confirmar com owner antes de migração/deploy.
- [ ] Definir estratégia de compatibilidade, branches, rollback e ambiente staging. Não substituir app por HTML demo.

## UX e responsividade
- [ ] Comparação visual com R02: home, explorar, categoria, feed, receita, blog, ferramentas, perfil e biblioteca.
- [ ] Validar larguras e dispositivos conforme UI_UX; sem overflow de página, alvos acessíveis, teclado/modal/foco, alt, redução de movimento.
- [ ] Validar busca de ingredientes e pessoas, filtro, URL compartilhável, voltar/avançar, refresh direto, sem login para ler receita.
- [ ] SSO autentica e volta à ação; salvar, seguir, publicar, editar, denunciar e comentar persistem no backend; privacidade e moderação testadas.
- [ ] Checklist de ingredientes e modo cozinha funcionam, sem anúncios. Validar receitas com títulos longos, fotos ausentes, poucos dados e erros.

## SEO
- [ ] Curl sem JS de cada rota pública retorna conteúdo completo e metadados exclusivos; URL com slug, canonical, og:image e JSON-LD válidos.
- [ ] Rich Results Test, sitemap somente URLs elegíveis, robots por ambiente, links rastreáveis, paginação, redirects, 404/410, noindex adequado.
- [ ] Teste de segurança: privada/não listada/pendente não aparece no sitemap, feed público ou metadados; nenhuma fuga de dados/assets.
- [ ] Fotos representativas e licenciadas em tamanhos reais, srcset, dimensões, lazy/eager corretos.
- [ ] Lighthouse mobile/desktop, WebPageTest ou equivalente, CWV monitorados. Não inventar scores; registrar resultados antes/depois.

## Monetização
- [ ] Slots centralizados, desligados por default; anúncios só após aprovação, política, consentimento e flag. Reserva de dimensões; não induzir clique.
- [ ] Nenhum ads em páginas privadas, login, criação, vazias/rascunhos, conteúdo denunciado/inelegível ou modo cozinha.
- [ ] Feed In-feed somente posterior a moderação e autorização expressa. Afiliados posteriormente e identificados.
- [ ] Validar ads.txt, políticas, privacidade, consentimento, eventos agregados, page RPM, CLS, receita/sessão.

## Status da referência
Executado no protótipo: 22 páginas HTML, links reais, metadados e JSON-LD de exemplo, checklists clicáveis, navegação desktop/mobile, blocos reservados, armazenamento do navegador. Verificados em navegador: Home desktop, detalhe, navegação e abertura direta; checklist e modo cozinha; Home/Receita/Explorar com viewport interno 390px. Não executados: Lighthouse/CrUX, Rich Results Test público (preview privada), bateria completa de dispositivos e acessibilidade, backend, autorização real, Ads, Search Console, moderador, dados reais. Em produção estes são critérios obrigatórios.
