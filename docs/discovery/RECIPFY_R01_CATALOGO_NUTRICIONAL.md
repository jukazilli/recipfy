# Recipfy R01 — Catálogo e calculadora nutricional
28/12/2026 · Requisitos e proposta técnica; não há importador de dados implementado.

## Calculadora pública
Fluxo de baixo atrito: pesquisar alimento → selecionar resultado (estado e fonte visíveis) → informar quantidade/unidade → adicionar → repetir até completar → alterar quantidades ou remover → total energético em kcal, carboidratos, proteínas e gorduras em g. Exibir valor por item e total, com opção de calcular rendimento e porção de receita. Limpar, exportar/compartilhar e, se autenticado, salvar como receita ou enviar ao MyFitPenPal. Não criar meta calórica, prescrever dieta ou registrar consumo automaticamente.

Exemplo de dados de teste sintéticos de lógica: item A com 100 kcal/100 g e 150 g selecionados = 150 kcal; item B com 80 kcal/100 g e 50 g = 40 kcal; total 190 kcal. Utilizar valores oficiais em produção, não os exemplos apresentados no chat.

## Fontes e condições
| Fonte | Plano | Condição |
|---|---|---|
| TACO (NEPA/UNICAMP, 4ª edição revisada) | Principal para Brasil | Uso em aplicativos permitido mediante identificação da autoria e referência bibliográfica; preservar origem. |
| USDA FoodData Central | Complementar | CC0 1.0; atribuir fonte conforme recomendação do USDA; avaliar alimento, estado e contexto regional. |
| TBCA | Complementar candidata | Conferir condições de licença, acesso e redistribuição com responsável antes de carregar. |
| Open Food Facts | Produtos por marca/código de barras, candidato | Analisar licenças de dados, imagens, atribuição, ODbL e implicações de combinação; não importar antes da revisão. |
| Comunidade Recipfy | Contribuições | Proveniência, licença/termos de contribuição, revisão e separação de confiança. |
Referências: https://nepa.unicamp.br/publicacoes/ ; https://fdc.nal.usda.gov/ ; https://fdc.nal.usda.gov/api-guide/ ; https://www.tbca.net.br/ ; https://world.openfoodfacts.org/terms-of-use . TACO e USDA foram consultadas nas rodadas iniciais; as demais condições são pendentes.

## Modelo proposto
- alimento (id estável, nome, sinônimos, categoria, forma/preparo — cru, cozido, grelhado etc., marca/GTIN opcional);
- registro nutricional (id/versão, fonte, código original, edição, unidade/base, data, método ou referência, energia e nutrientes, status, autor/revisor quando aplicável);
- unidade/medida caseira por alimento com equivalência em gramas, fonte e incerteza; não converter volume universalmente em massa.
- contribuições/revisões (origem, valores informados, evidências, estado, histórico de correções e motivo);
- receita (ingredientes com referência à versão do alimento, quantidade com unidade e conversão validada, rendimento, preparo, valores estimados).
Separar valores ausentes de zero; não adivinhar nutrientes, densidades ou quantidades. Não fundir cru/cozido ou registros de fontes diferentes como equivalentes. Manter precisão interna, arredondar só na exibição. Somar energia informada pela fonte, não substituí-la silenciosamente pela fórmula simplificada 4/4/9. Se algum ingrediente ou quantidade não for resolvido, apresentar total parcial/incompleto e pedir revisão. Resultados estimados, não substituem medição laboratorial nem orientação clínica. Validação server-side e testes de unidades, valores negativos, overflow, duplicatas, rendimento e versões.

## Contribuição colaborativa
Pesquisa sem resultado (ex.: alho-poró, apenas exemplo hipotético) → sugerir novo alimento → login → informar nome, categoria, preparo, marca quando aplicável, base 100g/100ml, kcal/macros, fonte/rótulo e evidência → verificação de duplicidade e validação de campos → uso particular claramente identificado se permitido → moderação → publicação revisada → integração no catálogo. Não alterar registros de referência diretamente. Correções criam revisão auditável. Não apresentar contribuições não revisadas como fonte oficial ou enviar silenciosamente ao MyFitPenPal. Moderação com critérios de evidência e limitação de spam; não considerar revisão automática de IA suficiente para atestar precisão.

## Catálogo compartilhado Satortenet (proposta, não decisão de infraestrutura)
Evitar bases divergentes entre Recipfy e MyFitPenPal. Avaliar fonte autoritativa versionada com API interna, catálogo/cache de leitura e contratos estáveis; não duplicar dados pessoais. Preservar receitas existentes do MyFitPenPal e snapshots de refeições históricas, com mapeamento estável dos ids atuais. Migração futura via PR, teste de regressão, rollback e aprovação. Serviços e custos ainda não verificados.

## SEO
Páginas de alimentos apenas quando fonte, estado, medidas e contexto forem úteis e corretos; canonical, noindex para pendentes/privados, evitar páginas vazias/duplicadas. Variantes reais distinguem porções, cru/cozido e marcas, sem inventar páginas. Links para calculadora e receitas. Estratégia de conteúdo não equivale a demanda validada.
