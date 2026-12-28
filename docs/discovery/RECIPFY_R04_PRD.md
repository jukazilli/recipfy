# Recipfy R04 — PRD e escopo de produto
**28/12/2026 · Estado:** proposta consolidada para revisão e engenharia. R01–R03 são histórico e evidências; R04 detalha regras de produto. Em conflito, registrar ADR antes de alterar regra anterior; R03 permanece prova local e não integração externa. Nome provisório Recipfy (risco de marca R02).

## 1. Problema e objetivo
A pessoa descobre receitas em vídeos, pesquisa ingredientes e valores nutricionais em lugares diferentes, perde informações salvas e precisa redigitar receitas para cozinhar ou reutilizar em acompanhamento alimentar. Recipfy deve ser um espaço culinário gratuito, público quando útil, pessoal por padrão quando persistente e social por escolha. A proposta liga descobrir → calcular/organizar → cozinhar → compartilhar. O produto não é ferramenta de prescrição de dieta ou diário de consumo (MyFitPenPal é separado), nem marketplace de chefs (ComChef é separado).

## 2. Personas e jobs
- Explorador: “vi uma receita e quero voltar nela, entender ingredientes e preparar”.
- Cozinheiro doméstico: “quero saber o que posso cozinhar com o que tenho, ajustar porções e comprar o que falta”.
- Consulta rápida: “quero somar kcal, carboidratos, proteínas e gorduras de vários alimentos sem criar conta”.
- Autor/participante: “quero compartilhar uma receita que fiz, receber dicas, mostrar meu resultado e aprender”.
- Usuário MyFitPenPal: “quero enviar a composição de uma receita sem registrar que comi”.
- Colaborador do catálogo: “não encontrei o alimento correto; quero sugerir uma inclusão confiável”.

## 3. Escopo por incremento
| Requisito | P0 fundação/MVP | P1 beta controlada | P2 expansão |
|---|---|---|---|
| Catálogo de referência e pesquisa | sim | ampliar fontes revisadas | códigos de barras/marcas em escala conforme licença |
| Calculadora de composição multi-item | sim | exportações avançadas | refinamentos |
| Porções, conversor de medidas, despensa, listas | básico | custo e substituições | planejamento semanal |
| Conta SSO, perfil privado, livro de receitas | sim | coleções compartilháveis públicas | colaboração em coleção |
| Criar/editar receita, modo preparo | sim | variações e notas sociais | autoria colaborativa |
| Importar texto/link | sim, revisão manual; não prometer extração automática | IA se autorizada e testada | captura multimodal mais ampla |
| MCP e MyFitPenPal | contrato + implementação após gates R03/R05 | homologar externo quando autorizado | integrações adicionais |
| Comunidade | projetar dados, conteúdo editorial e perfil; sem feed vazio | publicação, “Fiz essa receita”, comentários, denúncias, favoritos; beta com moderação | seguir avançado, desafios e coleções coletivas |
| Contribuir alimento | uso particular somente se fonte/valor identificado e seguro; sugestão entra pendente | revisão e catálogo colaborativo | ampliação de curadoria |
| Monetização | estrutura pública e editorial eligible; sem anúncio até aprovação | AdSense em páginas moderadas elegíveis | afiliados identificados, se autorizado |
P0 não significa que todos os recursos serão lançados simultaneamente. O produto não deve depender de volume de comunidade para funcionar; beta comunitária é parte central da visão e deve entrar após fundação e capacidade de moderação. A classificação “grátis” é premissa de produto; quotas de operações caras são propostas, não direito comercial definitivo. Não cobrar sem nova decisão. A integração externa não bloqueia ferramentas públicas.

## 4. Jornada e superfícies
Home pública com busca e ferramentas individuais indexáveis, páginas de receitas/alimentos, blog com link para ferramenta relevante. Workspace autenticado: Meu livro (salvas, próprias, importações pendentes, coleções), criar, importar, modo cozinhar, listas, configuração de integração e histórico de envios. Comunidade: descobrir, receita, autor, fiz essa receita, comentários, denúncias. Administração interna: fila alimentar, fila de conteúdo, denúncias, auditoria e suporte. Navegação mobile candidata: Descobrir, Ferramentas, Criar, Meu livro, Perfil; sessão sem conta não apresenta funcionalidade privada como pronta. Feed pode integrar Descobrir, sem replicar rede genérica.

## 5. Regras UX
Baixo atrito, busca instantânea/debounced com teclado, sugestões por nome/sinônimo, estado de alimento e fonte. Quando selecionar, preencher quantidade padrão explicitamente (100 g somente se base/estado em massa e marcada como inicial; ajustar antes de confirmar), editar/remover inline. Resultado recalcula, preserva estado ao navegar. Visual de receitas com fotos reais próprias/licenciadas; Poppins e estilo moderno são direções, não identidade aprovada. Fluxo multistep focado para criar/importar receita, com voltar e rascunho; calculadora em uma tela sem wizard obrigatório. Feedback transitório por toast para sucesso após commit, erro contextual persistente quando precisa de ação e opção de retry/undo quando reversível. Sem botão inerte, dados fictícios apresentados como reais ou cópia proprietária.

## 6. Indicadores
Taxa de conclusão e tempo até primeiro resultado da calculadora; busca sem resultado; receita salva após uso; importação completa versus pendente; taxa de entrega confirmada e dedupe; retorno D7/D30; ações reais de cozinhar/compartilhar; denúncias e tempo de moderação; custo/100 importações; impressões e cliques orgânicos. Nenhuma métrica medida ainda. Eventos mínimos/agregados; não coletar diário, composição pessoal, textos privados ou identidade de saúde para marketing.

## 7. Critérios de lançamento
- P0: catálogo licenciado e versionado; cálculo de casos determinísticos correto, fonte/estado/medidas inequívocos, nulidade não confundida com zero; UX mobile/desktop acessível; segurança por owner; rascunho privado/sem vazamento.
- P1 social: políticas claras, fila de revisão, denúncia, bloqueio, auditoria e capacidade humana de moderação; conteúdo original/autorizado e medidas contra spam, abuso e desinformação; não apresentar métricas falsas.
- Integrações: OAuth real, consentimento e revogação, escopos, serviço MyFitPenPal receptor, idempotência, status confirmado, teste contas A/B, sem registro de consumo; Muse só anunciado oficialmente quando aprovado.
- SEO: metadados e indexação somente páginas úteis elegíveis, nenhum dado privado ou contribuição pendente indexado. AdSense depende das políticas e autorização.
- Marca: verificação de nome antes de branding público, domínio, publicação e submissão; risco R02 não resolvido.
- Custos e demanda quantitativa ainda pendentes; orçamento histórico compartilhado não é aprovação de gasto.
- Não fazer deploy, campanha, alteração de DNS/core ou contratação sem autorização. Dados de teste sintéticos, sem segredos em Git. R05 especifica arquitetura, modelagem, segurança, operação e limites via evidência.
