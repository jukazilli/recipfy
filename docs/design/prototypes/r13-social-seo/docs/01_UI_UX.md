# R02 — especificação UI/UX

## Posicionamento
Recipfy = rede social gastronômica com catálogo público de receitas, conteúdo editorial e ferramentas. O Hero deixa de destacar a calculadora. Conteúdo aberto; conta necessária para ações persistentes. Guia de experiência, não réplica de redes existentes.

## Identidade
- Paleta: fundo #FAF9F6, verde principal #215644, tinta #173B31, superfície suave #E5ECE1, borda #E5E6DF, terracota #D77655. Preservar logo Recipfy, títulos serifados e corpo sans-serif. Mapear para tokens oficiais existentes antes de alterar.
- Fotografias de alimentos são protagonistas. Usar proporções consistentes e object-fit, alt relevante; imagem ilustrativa não se apresenta como prova de execução.
- Cards: foto, autor, título, tempo, dificuldade, curtida, comentário, compartilhamento e salvar. Um controle para cada ação no mesmo contexto. Números reais apenas. Sem ratings fictícios.
- Feed: texto breve, autor, ação seguir, foto, receita completa por link, interações. Recomendações ao lado no desktop. Para você e Seguindo. Estado vazio útil.
- Dados e estado reais no produto; na prévia, armazenamento local apenas.

## Desktop
- Header sticky, largura de conteúdo até 1320px; Início, Explorar, Feed, Blog, Ferramentas. Busca global, Criar receita, notificações e perfil.
- Home: hero em dois blocos (texto e foto com crédito), categorias visuais, cards em grade de três, criadores, conteúdo social, blog e ferramentas discretas.
- Explorar: campo de busca, filtros, grade. Categorias com URLs públicas, links HTML rastreáveis.
- Receita: breadcrumb real, foto e resumo em duas colunas, autor, descrição, tempo, dificuldade, ações. Abaixo: ingredientes marcáveis, modo de preparo com passos, comentário, sugestões relacionadas. Coluna lateral: autor, anúncio (quando elegível), utensílios sugeridos. Não interromper preparo com anúncios.
- Blog: páginas editoriais completas, foto hero e conteúdo.
- Biblioteca/perfil: receitas salvas e publicadas, sem anúncios por padrão.

## Mobile
- Header compacto, busca, notificações e menu Mais (biblioteca, blog, ferramentas, perfil).
- Tab bar inferior fixa: Início / Explorar / Criar / Feed / Perfil. Safe-area, contraste do estado ativo, alvos de toque preferencialmente 44px.
- Home: hero empilhado, CTAs visíveis, categorias 3 colunas, fotos em destaque.
- Explorar: filtros horizontais, duas colunas a partir de 370px; uma em telas estreitas. Somente o filtro pode rolar horizontalmente.
- Receita: conteúdo em coluna única, imagem responsiva, ações, checklist, passos e comentários; não exibir sidebar publicitária mobile.
- Modo cozinha: modal ou tela dedicada, um passo por vez, navegação anterior/próximo, sem publicidade. Respeitar reduced-motion, foco, navegação teclado e retorno de foco no produto.
- Testar 320, 360, 390, 430, 768, 1024, 1366 e 1440 px, landscape, zoom 200%, Android/iOS. Revisão visual da prévia em desktop e 390px; não equivale a certificação completa de acessibilidade.

## Interações
Leitura/compartilhamento de receitas públicas sem login. Salvar, seguir, comentar, publicar exigem conta via SSO Satortenet; preservar ação desejada após autenticação. Visibilidade pública, não listada e privada respeitada por backend. Rascunho não é página indexável. Formulário de criação deve manter dados durante navegação e validar ingredientes, quantidades, passos e autoria de imagens. Perfil público só se usuário autorizar e houver conteúdo suficiente.

## Estados obrigatórios na implementação
Loading skeleton em tamanho reservado; erro e retry; vazio contextual; pendência de moderação; publicação aprovada/rejeitada com motivo; offline adequado; denúncia e bloqueio; atualização otimista com rollback; sem anúncios em estados vazios e fluxos privados. Na prévia, apenas o fluxo visual principal é simulado.
