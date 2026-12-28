# R02 — Priorização e validação
28/12/2026 · Modelo heurístico de decisão, não pesquisa quantitativa ou autorização de implantação.

## Priorizar por problema, não lista de funcionalidades
Pontuação autoral 1–5 por dimensão: U = utilidade imediata e recorrente; A = potencial qualitativo de aquisição; D = diferenciação pela combinação com ecossistema; F = facilidade relativa de entregar de modo confiável (5 = mais fácil). Total = U+A+D+F, máximo 20. Nenhuma nota representa volume ou métrica de mercado. Gates de segurança, licença, dependência e qualidade prevalecem sobre pontuação. Comparação preliminar a revisar após pesquisa quantitativa e POC.

| Funcionalidade | U | A | D | F | Soma | Decisão sugerida |
|---|---:|---:|---:|---:|---:|---|
| Calculadora nutricional multi-item | 5 | 5 | 4 | 4 | 18 | P0 primeira fatia |
| Catálogo pesquisável com fonte | 5 | 5 | 4 | 3 | 17 | P0 base compartilhada a avaliar |
| Ajuste de porções | 4 | 4 | 3 | 5 | 16 | P0 junto de receita |
| Conversor de medidas por ingrediente | 4 | 4 | 3 | 4 | 15 | P0 dados confiáveis |
| Livro privado/criação de receitas | 5 | 3 | 4 | 3 | 15 | P0 retenção |
| Busca por ingredientes | 5 | 4 | 3 | 2 | 14 | P0 limitada a corpus curado |
| Importação com texto/link/MCP | 5 | 4 | 5 | 1 | 15 | POC R03, P0 se gate passar, fallback manual |
| Lista de compras | 4 | 3 | 3 | 4 | 14 | P0 versão simples |
| Integração MyFitPenPal | 4 | 2 | 5 | 2 | 13 | P0 diferencial após contrato |
| Contribuição de alimentos | 4 | 3 | 4 | 2 | 13 | P1 beta moderada; P0 uso privado se seguro |
| Comunidade “Fiz essa receita”, publicação, comentários | 4 | 3 | 4 | 1 | 12 | P1 beta moderada; projetar fronteiras desde P0 |
| Custo de receita | 3 | 4 | 3 | 4 | 14 | P1; persona comercial diferente |
| Planejamento semanal | 4 | 3 | 2 | 2 | 11 | P1/P2 |
| Desafios, seguir, coleções públicas avançadas | 3 | 2 | 3 | 2 | 10 | P2 |
| Conector oficial Muse | 4 | 3 | 5 | 1 | 13 | POC cedo; lançamento condicionado à aprovação |
Distinção entre P0 (fundação/MVP), P1 (incrementos/beta), P2 (após evidência); não excluir a comunidade da visão, mas evitar cold start e moderação prematura.

## Sequência de produto
1. POC R03: validar compartilhamento autorizado/Muse, integração MCP e OAuth, alternativas de URL/texto, conta de teste e custo; protótipo de contrato e testes sintéticos. Definir critérios go/no-go ANTES de codificar produção.
2. Fundação: fonte licenciada, normalização e pesquisa, cálculo server/client consistente, acesso gratuito, porções/medidas, páginas úteis; biblioteca e SSO quando persistência.
3. Retenção: salvar receita, lista de compras e modo preparar; captura validada com tratamento de dados faltantes, integração MyFitPenPal opt-in.
4. Comunidade beta: lançamento com pequeno conjunto curado de receitas próprias/autorizadas, perfis, feedback, contribuições revisadas e moderação antes de exposição pública. Decidir quantidade após capacidade e testes.
5. Aprimoramento: SEO com evidências Search Console, aprovação oficial do conector Muse, ampliar catálogo e recursos com métricas reais.

## Plano de validação
- Entrevistar 8–12 pessoas distribuídas entre cozinheiros domésticos, usuários de receitas sociais, usuários de acompanhamento nutricional e criadores. Amostra qualitativa, não estatística. Perguntar último comportamento real (como salva, quanto tempo gasta, quais fontes confia), observar tarefas e verificar interesse em voltar.
- Testar 5–8 pessoas por rodada de usabilidade (meta exploratória): pesquisar três alimentos, mudar quantidades, entender resultado, criar receita, importar e revisar ingrediente incompleto. Registrar conclusão, erros, tempo e feedback. Nenhuma pesquisa com usuário realizada nesta rodada.
- Métricas candidatas: taxa de conclusão da calculadora, tempo até primeiro resultado, % de buscas sem resultado, cobertura das fontes, % de importações com revisão pendente, taxa de importação bem-sucedida, custo/import, ativação ao salvar, recorrência D7/D30, reuso de receitas, taxa de sincronização idempotente, denúncias/moderação, impressões/cliques orgânicos e CTR. Definir valores-alvo após baseline; sem métricas fictícias.
- Gates: cálculo 100% correto para casos de teste determinísticos (tolerância de arredondamento definida), origem e versão rastreáveis, nenhum vazamento entre contas, não confundir receita e consumo, autorização revogável, testes de falha/retry; conector testado antes de prometer, nenhuma importação sem direitos/acesso.
- Medir custos em ambiente autorizado: processamento por importação (entrada/tokens/OCR/áudio/LLM se aplicável), armazenamento de derivadas R2, Neon, Workers, API, logs, backups e revisão humana; free tier não equivale a orçamento aprovado. Teto histórico 7VENBOX de R$150/mês compartilhado, confirmar disponibilidade. Para cenários 100/1.000/10.000 importações mensais, multiplicar por custo observado, não estimar sem medição.
- Gate de marca Recipfy antes de branding público, domínio ou submissão. Manter nome provisório e Git até decisão.
- Gate adicional de demanda: importar resultados reais Keyword Planner/Trends antes de estimar receita ou volume; ver CSV.

## Resultado
R02 qualitativa concluída com benchmark, evidências de instalação, riscos, clusters, priorização e plano quantitativo. R03 pode iniciar POC local e estudo de contrato; não confundir descoberta com validação comercial, implantação ou submissão oficial. Nenhum ambiente/serviço alterado.
