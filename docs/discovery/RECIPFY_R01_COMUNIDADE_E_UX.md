# Recipfy R01 — Comunidade, UX e ferramentas culinárias
28/12/2026 · Design conceitual; nenhuma tela HTML aprovada ou implementada.

## Comunidade focada em cozinhar
O loop proposto é descobrir → salvar → cozinhar → compartilhar resultado → inspirar. A publicação é uma receita estruturada, não um feed social genérico. Feed de descoberta, busca, perfis de cozinheiros e coleções públicas. Curtidas, favoritos, comentários, seguir e denúncias. A ação **Fiz essa receita** permite mostrar foto própria, notas e adaptação, relacionada à receita original. **Minha versão** permite manter uma adaptação pessoal e publicar criação própria com atribuição/autorizações apropriadas. Dicas, substituições, desafios culinários e coleções temáticas são candidatos a validação.
Não expor peso, diário alimentar, metas, condições de saúde ou dados privados de MyFitPenPal. Políticas de comunidade, bloqueio/denúncia, moderação e remoção; tratar alegações médicas, alergênicos e práticas inseguras com cautela. Não definir contagens fictícias, depoimentos falsos ou alegações de benefício à saúde.

## Livro de receitas
Receitas criadas, importadas, favoritas e coleções privadas por padrão. Publicação distinta de salvar. Importação de conteúdo de terceiros não concede direito de republicação. Preservar link, autor quando disponível e fonte; não baixar/copyar vídeos, imagens ou textos protegidos sem autorização. Permitir remeter ao original. A pessoa pode revisar ingredientes, rendimento, modo de preparo, notas e alterações. Se quantidade ou passo não estiver explícito, marcar pendente, não inventar.

## Estrutura de receita candidata
Nome, descrição, foto própria/autorizada, lista de ingredientes (quantidade, unidade, variante/preparo), etapas ordenadas, tempos, porções/rendimento, categoria, tags, autor, origem, direitos, status, revisões, visibilidade. Nutrição calculada com fontes e indicação de incompletude. Alergênicos não inferidos como garantia de ausência.

## Superfícies e IA
- Home pública editorial: busca, receitas e ferramentas.
- Descobrir/comunidade: feed, filtros, detalhe, comentários, perfis.
- Meu livro: coleções, privados, favoritos, importações pendentes.
- Criar/editar: passos claros, campos dinâmicos, persistência de rascunho; modo preparo interativo com escala de porções e temporizadores.
- Importar: colar link/texto ou receber por integração autorizada; origem, prévia e revisão.
- Calculadora de alimentos: busca incremental, adicionar, ajustar quantidade, total em tempo real, novo alimento.
- Catálogo: consulta pública, página individual, sugerir correção/criar alimento.
- Configurações: integração, status, permissões, revogação e falhas.

## Experiência
Baixa densidade visual, fotos realistas de comida, linguagem simples, responsividade mobile-first, Poppins como referência geral do ecossistema (identidade exata será validada depois), acessibilidade, navegação por teclado, foco, contraste, reduzido movimento, toasts transitórios de sucesso/erro sem deslocar layout. Erros de campo inline quando necessário. Confirmar resultado somente após sucesso real. Sem redesign de referência inexistente; criar protótipo navegável posteriormente.

## Ferramentas para descoberta e tráfego
P0: calculadora nutricional, pesquisa de alimentos, importação, porções, biblioteca, busca por ingredientes (“O que posso cozinhar?”), lista de compras e conversão de medidas com contexto de ingrediente. P1: planejamento culinário semanal, custo de receitas, substituição, desafios, coleções e melhora de comunidade. Prioridades são candidatas, condicionadas a pesquisa e capacidade.
Busca por ingredientes deve distinguir “tenho todos” de “faltam itens”, não prometer receita viável quando faltarem ingredientes essenciais. Lista de compras consolida unidades compatíveis e mantém itens que não podem ser somados. Ajuste de rendimento usa fator nova/antiga porção, não altera automaticamente tempo/temperatura.

## Referência competitiva inicial
Cookpad possui importação de receitas de mídias sociais e coleções pessoais; sua documentação separa importação privada de publicação. https://blog.cookpad.com/us/cookpad-recipe-import-feature-save-recipes-from-anywhere/ . Não copiar design ou ativos de concorrentes. Pesquisa de mercado completa está pendente.
