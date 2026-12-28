# Recipfy R01 — Visão e escopo
28/12/2026 · Discovery inicial consolidado a partir das conversas de produto.

## Problema
Receitas são descobertas em Reels, sites, listas e mensagens, mas ficam dispersas. Na hora de cozinhar, a pessoa precisa localizar o vídeo, interpretar quantidades, anotar ingredientes e eventualmente calcular o valor nutricional. Pessoas interessadas em culinária e hábitos saudáveis também querem aprender e trocar experiências, sem a necessidade de compartilhar dados pessoais de saúde.

## Proposta
**Descubra. Cozinhe. Compartilhe.** Recipfy é um produto gratuito de culinária, organização pessoal, comunidade e ferramentas de informação nutricional. Nome anterior: RecipMe (id legado `recipme` confirmado no catálogo central). Recipfy passa a ser a marca pretendida. Domínio candidato: recipfy.satortenet.com. Repositório independente: jukazilli/recipfy. ComChef permanece independente, focado em serviços culinários.

## Personas / hipóteses a validar
- Pessoa que encontra receitas no Instagram e quer salvá-las sem atrito.
- Cozinheiro doméstico que busca inspiração com o que já tem em casa.
- Pessoa que quer consultar calorias e macronutrientes de ingredientes/refeições.
- Criador culinário interessado em publicar receitas, variações e conhecimento.
- Usuário de MyFitPenPal que quer reutilizar a composição de uma receita sem redigitar.

## Pilares
1. Descobrir: busca, filtros, categorias, feed, favoritos e coleções.
2. Capturar: compartilhar link, colar texto, importar via agente/MCP; rascunho privado com origem e revisão de campos faltantes.
3. Cozinhar: receita estruturada, porções, unidades, lista de compras, modo preparo com etapas e timers.
4. Comunidade: publicação de receitas próprias, comentários, seguir, experiências e adaptações com atribuição.
5. Informação nutricional: catálogo pesquisável, calculadora de vários alimentos, macros, contribuições revisadas e exportação.
6. Ecossistema: integração opt-in MyFitPenPal, conector Muse e API reutilizável.

## Jornada feliz pretendida
Reel no Instagram → compartilhar ao Muse / pedir para ler a receita → Muse envia dados estruturados através do MCP Recipfy autenticado → cria rascunho privado com referência ao Reel → se completo e autorizado, salva a receita → integração opt-in envia a receita ao MyFitPenPal; se incompleta, solicitar esclarecimento ou deixar pendente. Não registrar consumo automaticamente. O acesso a um Reel, suas permissões e o compartilhamento direto precisam ser testados na prática.

## Limites e acesso
| Funcionalidade | Sem login | Conta autenticada |
|---|---|---|
| Buscar e consultar receitas e alimentos públicos | Sim | Sim |
| Calculadora, ajustar porções, conversões e busca por ingredientes | Sim | Sim |
| Salvar ou sincronizar receitas e listas | Não | Sim |
| Importar receita persistente | Não | Sim |
| Publicar, comentar, seguir e contribuir | Não | Sim |
| MCP com dados da conta | Não | Sim, autorização explícita |
| Integração MyFitPenPal | Não | Sim, concessão revogável |
Ferramentas públicas sem login devem funcionar sem coletar dados pessoais desnecessários. Rascunhos locais não devem ser confundidos com registros salvos na conta.

## Estratégia editorial e tráfego
Páginas públicas úteis e originais: receitas fáceis, econômicas, marmitas, culinária brasileira, aproveitamento, técnicas, substituições, medidas, porções, ingredientes e composição nutricional com fontes verificáveis. Cada artigo deve direcionar a uma ferramenta útil. Hipóteses de busca: calorias do ovo, calorias de arroz por 100g, proteína do frango, receitas com ingredientes disponíveis, conversor xícaras/gramas e custo de receitas. Validar volume, concorrência, intenção e monetização antes de priorizar; nenhuma estimativa de tráfego foi medida. AdSense apenas em superfícies públicas elegíveis, nunca em áreas privadas ou dados de saúde; afiliados são hipótese futura. Não prometer resultados de saúde.

## Fronteiras
Recipfy é culinária e dados alimentares; MyFitPenPal é registro e planejamento nutricional pessoal; ComChef é marketplace de serviços culinários. Não misturar responsabilidades, não replicar diário alimentar no Recipfy, não criar rede social genérica. Sem mudanças no core até diagnóstico e PR aprovado.
