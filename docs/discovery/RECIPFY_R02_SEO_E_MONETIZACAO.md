# R02 — SEO, conteúdo e monetização
28/12/2026. Hipóteses qualitativas, não previsão de tráfego.

## Estratégia de aquisição
O Recipfy deve crescer em duas frentes: ferramentas públicas que entregam resultado útil em segundos e receitas editoriais/originais de cozinha cotidiana que se conectam a essas ferramentas. A jornada proposta é pesquisa orgânica → ferramenta/alimento/receita → resultado útil → convite opcional para salvar, criar receita ou importar → volta recorrente. Não exigir login para consulta ou cálculo.

## Clusters principais e arquitetura de informação (URLs candidatas)
| Cluster | Intenção | Destino canônico | CTA contextual | Evidência |
|---|---|---|---|---|
| Calorias e macros | obter total de vários ingredientes | /ferramentas/calculadora-calorias | salvar composição | TACO Online já oferece cálculo; FatSecret tem catálogo público |
| Informação alimentar | consultar kcal, macros, preparo/quantidade | /alimentos/{slug-validado} | adicionar à calculadora | FatSecret, TACO Online |
| Medidas e porções | converter ingrediente/ajustar rendimento | /ferramentas/conversor-medidas e /ferramentas/calculadora-porcoes | ajustar a receita | FOOGG, Bistrô 28, Quantas Xícaras |
| Despensa | encontrar pratos possíveis | /ferramentas/o-que-cozinhar | salvar receita/lista | SuperCook, Cookpad |
| Importação | guardar receita encontrada em redes | /ferramentas/importar-receitas | criar acervo privado | ReciMe, Cookpad, Samsung Food |
| Custo | calcular custo de ingredientes/porção | /ferramentas/custo-receita | guardar ficha | Radar do Restaurante, Infobakery |
| Receitas | cozinhar prato específico | /receitas/{slug} | cozinhar, salvar, ajustar | TudoGostoso, Panelinha, Cookpad |
| Editorial | aprender técnica ou organizar cozinha | /blog/{slug} | ferramenta relacionada | Panelinha e páginas educacionais de utilitários |
Ver CSV para 40 hipóteses. Um URL por intenção, variações de termos no mesmo conteúdo. Não gerar milhões de combinações de ingrediente/quantidade, filtros ou páginas sem dados. Rotas privadas e importações, rascunhos, contribuições pendentes e facetas frágeis não indexadas.

## Editorial proposto — 12 pautas iniciais
1. Como calcular calorias e macros de uma receita inteira e por porção — calculadora.
2. O que muda entre alimento cru e cozido na tabela nutricional — catálogo.
3. Como ler uma tabela nutricional e comparar porções — catálogo.
4. Como montar uma lista de compras a partir de receitas — lista.
5. Como ajustar uma receita para mais pessoas — porções.
6. Como converter xícaras e colheres em gramas — conversor.
7. Como organizar as receitas salvas no Instagram — importador.
8. Como aproveitar os ingredientes que já tenho em casa — despensa.
9. Como planejar marmitas da semana sem duplicar compras — lista/coleções.
10. Substituições comuns de ingredientes na cozinha — guia e ferramentas.
11. Como calcular o custo dos ingredientes de uma receita — custo.
12. Como criar e compartilhar seu próprio livro de receitas — comunidade.
Produzir conteúdo próprio, com receitas realmente testadas ou claramente provenientes de autores autorizados, fotos próprias/licenciadas, metodologia, dados rastreáveis e autoria real. Não rotular como testada uma receita não testada. Não publicar recomendações médicas, metas de emagrecimento extremo ou promessas de saúde. Informação nutricional com fontes e status; avaliação de profissional quando conteúdo extrapolar composição factual.

## SEO técnico
- Renderizar HTML inicial útil; titles/descriptions/canonical específicos, sitemap somente conteúdo indexável, robots e noindex coerentes, breadcrumbs, URLs acessíveis, redirects de slug estável, metadados sociais e performance.
- Google admite Recipe/ItemList para conteúdo genuinamente culinário e dados consistentes com conteúdo visível. Recipe inclui imagem/nome e propriedades relevantes (ingredientes, passos, tempo, rendimento, nutrição quando válida); não fabricar rating, reviews ou dados faltantes, nem aplicar Recipe a páginas de alimentos/calculadora. Rich results não garantidos. Validar Rich Results Test e Search Console após deploy.
- Evitar conteúdo em escala sem valor, cópia de receitas, facetas redundantes e páginas automatizadas finas. Dados oficiais precisam de contexto de unidade e preparo; não criar páginas para registros pendentes.
- UGC: publicação original e moderada, denúncia/remoção, noindex inicial até critérios de qualidade, atribuição, rel=ugc quando aplicável; jamais transformar importação privada em página SEO. Política de privacidade, termos, autoria e contato visíveis.

## Monetização — proposta alinhada ao Satortenet
AdSense somente em páginas públicas com conteúdo suficiente, elegíveis e revisadas; não colocar anúncios em importador privado, gestão, conta, dados de saúde, respostas MCP ou áreas UGC não moderadas. Google responsabiliza publisher por todo conteúdo na página, inclusive comentários. AdSense depende de verificação e aprovação; sem campanha nem integração comercial autorizada.
Não comprometer cálculo, acessibilidade ou navegação com anúncios. Avaliar afiliados culinários identificados futuramente, sem afetar ranking das receitas ou recomendar suplementos. Precificação/limites de IA após medir custo e uso. Não estimar RPM ou receita como fato sem dados. Fórmula de cenário futuro: receita bruta = pageviews monetizáveis / 1000 × RPM observado; custos variáveis = imports × custo por import + storage/egress/DB/compute/moderação. Receita não garantida.

## Pesquisa quantitativa — ainda pendente
Nenhum volume mensal, CPC, dificuldade SEO, tendência ou receita medida na R02. A presença de páginas concorrentes e faixas de downloads são sinais, não volume de busca. Coleta futura com Keyword Planner: Brasil, português, Google Search, 12 meses completos (dez/2025–nov/2026), export média mensal/faixa, variações, histórico, lances (se disponíveis). Concorrência do Planner refere-se a anunciantes, não dificuldade orgânica. Google Trends: BR, 12 meses e 5 anos, comparação por lotes com termo âncora, índice 0–100 relativo, sem converter para volume. SERP: amostra com data/dispositivo/local, tipos de resultado, domínios e gaps, não usar contagens totais de resultados como demanda. Registrar evidência e revisar prioridades. Nenhum gasto, login ou campanha executado.

## Fontes
https://developers.google.com/search/docs/appearance/structured-data/recipe?hl=pt-BR
https://developers.google.com/search/docs/fundamentals/creating-helpful-content
https://developers.google.com/search/docs/essentials/spam-policies
https://support.google.com/adsense/answer/1355699?hl=pt-BR
https://support.google.com/adsense/answer/10008391?hl=pt-BR
https://support.google.com/trends/answer/4365533?hl=pt-BR
https://support.google.com/google-ads/answer/3022575?hl=pt-BR
