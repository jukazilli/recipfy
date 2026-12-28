# R05 — Operação, custos e gates
28/12/2026. Cenários de planejamento em USD, não orçamento observado nem autorização de contratação. O limite histórico de R$150/mês é para o ecossistema, não só Recipfy. Não consultar ou alterar faturamento nesta rodada.

## Tarifas oficiais consultadas
| Serviço | Franquia / tarifa de referência |
|---|---|
| Workers Free | 100 mil requests/dia, 10 ms CPU por chamada; verificar limites de runtime |
| Workers Paid | US$5/conta/mês, 10M requests e 30M ms CPU incluídos, US$0,30/M requests adicionais, US$0,02/M ms adicionais |
| Neon Free | 100 CU-h/projeto, 1 GB/projeto (20 GB total), 5 GB egress/projeto, restore até 6h limitado a 1 GB de mudanças |
| Neon Launch | US$0,106/CU-h, US$0,35/GB-mês armazenamento, US$0,20/GB-mês histórico de restore, 500GB egress incluídos/projeto; sem mínimo; demais itens conforme tabela |
| R2 Standard | 10 GB-mês, 1M A, 10M B incluídos; US$4,50/M A e US$0,36/M B excedentes; egress sem tarifa R2; storage US$0,0185/GB-mês para novos assinantes a partir de 01/01/2027 (US$0,015 antes; migração para existentes em 15/03/2027, ressalvas contratuais) |
| Queues Paid | 1M operações/mês incluídas, depois US$0,40/M; mensagem curta entregue normalmente = 3 operações; retries incrementam |
| Queues Free | 10 mil operações/dia, retenção 24h |
| Images externo ao serviço | Free 5 mil transformações únicas/mês, novas são bloqueadas após franquia; Paid US$0,50/1000 excedentes |
Cloudflare: consumo e franquias são da conta; compartilhamento é dependente do contrato e uso agregado. R2 arredonda para unidade faturável. Neon limites por projeto e organização conforme plano, mudanças de plano impactam outros projetos na mesma organização. Não pressupor stack gratuita perene. Fontes: https://developers.cloudflare.com/workers/platform/pricing/ ; https://neon.com/docs/introduction/plans ; https://developers.cloudflare.com/r2/pricing/ ; https://developers.cloudflare.com/queues/platform/pricing/ ; https://developers.cloudflare.com/images/pricing/ . Consultar novamente antes de implantação.

## Cenários ilustrativos (não previsão de acessos)
| Métrica mensal | Protótipo | Beta controlado | Crescimento |
|---|---:|---:|---:|
| requests dinâmicos | 100 mil, <=100 mil/dia | 1M | 5M |
| CPU média do Worker | <=10 ms por invocação Free | 5 ms (5M ms) | 5 ms (25M ms) |
| compute DB CU-h | 90 | 180 | 360 |
| storage DB GB / histórico GB | 0,5 / dentro do Free | 2 / 1 | 5 / 2 |
| R2 (GB / A / B) | 1 / 10k / 100k | 5 / 100k / 1M | 20 / 500k / 5M |
| filas (operações) | 3k, dentro do limite diário | 30k | 300k |
| transformações | <=500 | <=5k | 10k (Paid) |
| Workers | 0 | 5,00 | 5,00 |
| Neon | 0 | 19,98 | 40,31 |
| R2 | 0 | 0 | 0,185 |
| Queues | 0 | 0 | 0 |
| Images | 0 | 0 | 2,50 |
| **Subtotal USD/mês** | **0** | **24,98** | **48,00 (arred.)** |
| BRL com hipótese 5,50/USD | 0 | 137,39 | 264,00 |
Subtotal com franquias disponíveis integralmente (hipótese otimista) e sem tributos/câmbio real, IA, custos do core, suporte, moderação, domínio, serviço externo, tráfego adicional, logs, snapshots extras, branches adicionais. Exemplos Neon beta: 180×0,106+2×0,35+1×0,20=19,98. Crescimento: 360×0,106+5×0,35+2×0,20=40,31. R2 crescimento: (20−10)×0,0185=0,185. Workers base pode já estar pago pelo ecossistema; não descontar sem conhecer fatura. Com Free, CPU por invocação deve ser aferida, média não garante limite. Neon Free não tem SLA e a janela de restore é curta; não presumir suficiente para produção pública.
Conclusão: Beta ilustrativo sozinho quase consome teto do portfólio; priorizar beta fechado Free/infra existente, medir gasto incremental e aprovar share do orçamento antes de ativar planos pagos. Não abrir Images Paid ou comprar IA por padrão.

## Custo de importação / controle
Se Muse fornecer dados estruturados, Recipfy não precisa inferência paga para receber e validar. Se futuro provider de extração for necessário, selecionar após benchmark autorizado: custo médio = tokens entrada×tarifa + tokens saída×tarifa + processamento de mídia + retries. Cenários hipotéticos com 1000 importações a US$0,005/0,02/0,10 por import dão US$5/20/100 adicionais. Não são tarifas de provedor ou previsão. A versão sem IA do Recipfy deve continuar disponível.
Quotas iniciais propostas (R04): 50 itens/calculadora, busca 120 caracteres, 50 ingredientes/30 passos, 100 itens/lista, 20 coleções, 200 receitas; 5 tentativas custosas/7 dias por conta, concorrência 1; contribuições 5/dia, publicações 3/dia, comentários 20/dia; upload 10 MiB, derivado alvo <=250 KiB. Limites ajustáveis após teste de UX/custo; falha legível com retry; não limitar leitura pública normal sem razão. Quotas por conta atômicas, proteção de abuso por IP minimizado, budget global e rate limit; alerts a 50/80/100% da alocação aprovada, desligar importação custosa/novas transformações primeiro. Não ativar hard limit account-wide sem autorização pois ameaça outros produtos.

## Metas operacionais propostas
- p95 API pública cacheada <400 ms e busca fria <1,5 s em rede de referência BR; LCP p75 <=2,5s, INP <=200ms, CLS <=0,1 em dados de campo quando disponíveis. Medir, não prometer.
- Rascunho aceito retorna ID/status; integrações assíncronas com estado consultável e sem bloqueio do app. Meta p95 entrega <5 min quando serviços disponíveis, excluir pendências por consentimento; observar oldest_outbox_age, DLQ, dup/revoke.
- Monitorar requests, erros/latência, CU-h/egress, storage, custo unitário, quota, taxa de matching/incompletude, jobs, moderação. IDs de correlação sem receitas/PII; alarmear anomalias. 
- RPO/RTO candidatos beta 24h/8h, produção 1h/4h mediante orçamento e prática. Free 6h de histórico não basta por si só: estratégia de backup criptografado separado e restore testado. Verificar backup PostgreSQL e mídia, credenciais isoladas, TTL, reconciliar tombstones e grants; sem alegar SLA. Deploy em janela controlada, flags desligáveis, restore em ambiente restrito e smoke test.

## Gates R06+
| Gate | Evidência esperada |
|---|---|
| G1 produto/design | protótipo HTML navegável desktop/mobile, ferramenta sem login, fluxo de captura/revisão com dados incompletos, comunidade P1, integração opt-in, feedback toast, contraste e teclado; tester aprova |
| G2 dados | licença e atribuição por fonte, ingestão/release reproduzível, teste de precisão e medidas específicos, revisão de alimento comunitário |
| G3 segurança | matriz R05 testada, SSO real em staging, isolamento DB, cache privado, upload e política de dados aprovados |
| G4 integração | POC Worker SDK+OAuth, receptor MFP separado com PR e testes, Muse capacidade oficial, autorização de submissão; sem promessa de disponibilidade |
| G5 operação | custos incrementais medidos, limites reais da conta verificados, revisão de orçamento, backups/restore, rollback, observabilidade |
| G6 lançamento | nome/domínio validados, alterações coordenadas de catálogo e SSO no core, política editorial/ads/LGPD, beta aprovado |
R06 começa por protótipo visual e UX, sem produção. Propor duas superfícies conectadas: portal público de receitas/ferramentas e workspace pessoal com biblioteca/revisão; identidade visual original e marca provisória. Priorizar jornada calc anônima -> resultado -> salvar ao login opcional, criação de receita e captura -> revisão -> envio opt-in; comunidade moderada em fase posterior. R07 poderá detalhar backlog e handoff Gemini. Todas as decisões nesta rodada são propostas, não implementação.
