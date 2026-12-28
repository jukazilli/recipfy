# Recipfy R06 — identidade e protótipo de experiência
28/12/2026 | Proposta de UX, ainda não aprovada pelo titular.

## Direção
O Recipfy é uma plataforma de gastronomia, descoberta e organização de receitas, com ferramentas nutricionais acessíveis. Evitar estética de dieta, números invasivos ou julgamentos sobre alimentos. Brand original proposta: wordmark minúscula recipfy., ponto terracota, símbolo floral em quadrado arredondado verde. Marca provisória; validação comercial/jurídica pendente. 
| Token | Valor / aplicação |
|---|---|
| Primary | #245846 verde floresta, ação principal |
| Ink | #203b32 para títulos |
| Mint | #e1eee4 superfícies suaves |
| Background | #f8f7f2 creme editorial |
| Accent | #df704e terracota |
| Line | #e6e8df |
| Font | Georgia nos títulos e Inter (fallback system-ui) para interface; sem dependência de rede |
| Radius | 12px controles, 20px cards, 28px hero |
Fotografia editorial realista gerada por IA para esta experiência (quatro imagens, WebP, recortes de 768×512, sem fotos de terceiros). Imagens são ilustrativas e não correspondem a receita verificada. Desenho responsivo com navegação inferior para mobile, ações claras, feedback temporário por toast, diálogos para conta/receita/sugestão, foco de teclado e reduced-motion.

## Superfícies disponíveis
- Início: hero editorial, atalhos às ferramentas e receitas.
- Receitas: busca por texto/ingrediente, categorias, detalhe, salvar mediante login simulado.
- Calculadora: pesquisa sem autenticação, 18 alimentos de amostra, inclusão e remoção, gramas, kcal/carbo/proteínas/gorduras totais, divisão por porções, salvar como rascunho após conta simulada. Não é um catálogo de precisão, não usar valores para saúde.
- Biblioteca: itens salvos, composições e rascunhos; revisão e exclusão.
- Importação: wizard em 3 passos, fonte/link (HTTPS), criação manual ou exemplo fictício, ingredientes e preparo, revisão humana, rascunho privado. Quantidades não em gramas marcadas como pendentes; mesmo entradas em g ainda não foram conciliadas com o catálogo, por isso bloqueio de envio. Voltar mantém dados na sessão.
- Comunidade: amostra editorial e criação privada de receita, sem postagem real.
- Integrações: opt-in separado de envio automático, default off; configuração de teste, sem consentimento OAuth real.
- Conta: login fictício, sem entrada de credenciais. Estado em memória, reiniciar página perde dados.

## Validação
JavaScript compilado com Node (syntax check). Testados em navegador desktop: adicionar arroz/frango, alterar arroz para 150g, dividir em duas porções (351 kcal e 175,5 por porção conforme fixtures); salvar composição exige login de demonstração; criar rascunho de exemplo, detectar alho-poró a gosto como não resolvido, confirmar e guardar; preferências MyFitPenPal simuladas; toast temporário. Imagens carregadas no navegador. Não houve execução de testes de acessibilidade formal, viewport mobile real, integração ou segurança de backend. CSS possui breakpoints mobile; validar em dispositivos na próxima rodada.
R06 não altera o core, não registra usuário real, não chama APIs externas, não importa conteúdo do Instagram, não envia ao MyFitPenPal, não inclui catálogo nutricional licenciado, nem analytics/ads. HTML tem noindex,nofollow para evitar indexação de referência. 
## Referência exata
Abrir [index.html](prototypes/r06/index.html) mantendo assets/ na mesma pasta. A fonte é buildless, sem dependência externa; não migrar para produção copiando lógica de simulação. Adaptar para componentes tipados, SSO e dados verificados conforme R05. Próximo: validação do titular e refinamento visual/interativo (R07), antes do handoff de implementação.
