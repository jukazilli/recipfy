# Recipfy — Discovery, protótipo aprovado R11 e handoff R12
**Data:** 28/12/2026 · **Status:** protótipo R11 aprovado; handoff R12 planejado, sem aplicação de produção implementada.

Recipfy é um produto gratuito e independente do ecossistema Satortenet (7VENBOX), anteriormente chamado RecipMe. Sua missão é conectar descoberta, captura, organização e preparo de receitas, comunidade culinária e ferramentas de composição nutricional. O diferencial é o caminho Instagram → Muse → Recipfy → MyFitPenPal, mediante autorização.

## Começar aqui — Gemini / handoff R12
- [Prompt de continuidade](docs/handoff/PROMPT_GEMINI_RECIPFY_R12.md)
- [Plano de engenharia e gates](docs/handoff/RECIPFY_R12_PLANO_DE_ENGENHARIA.md)
- [Contrato candidato MCP / toolset](docs/handoff/RECIPFY_R12_MCP_CONTRATO.md)
- [Conectores ChatGPT/Muse e homologação Satortenet](docs/handoff/RECIPFY_R12_CONECTORES_E_HOMOLOGACAO.md)
- [Protótipo R11 aprovado (HTML)](docs/design/prototypes/r07/index.html) · [Blog](docs/design/prototypes/r07/blog/index.html) · [Notas R11](docs/design/RECIPFY_R11_FEED_BLOG.md) · [Preview privado](https://recipfy-r06.juliano-zilli.chatgpt.site)
  
Ordem mandatória: planejamento e aprovação → fundação → código de produto → hardening e integração de domínio → MCP por último → propagação Satortenet e submissões autorizadas. Baseline R11 no commit d8d4e146facc664804b9ace160527377371263cd. Nenhum conector real nem API de produção implantados.

## Documentação
- [Visão e escopo de produto](docs/discovery/RECIPFY_R01_VISAO_E_ESCOPO.md)
- [Calculadora e catálogo nutricional](docs/discovery/RECIPFY_R01_CATALOGO_NUTRICIONAL.md)
- [Comunidade, UX e regras de negócio](docs/discovery/RECIPFY_R01_COMUNIDADE_E_UX.md)
- [MCP, Muse e integração com MyFitPenPal](docs/discovery/RECIPFY_R01_MCP_E_INTEGRACOES.md)
- [Roadmap, pesquisa e critérios de aceite](docs/discovery/RECIPFY_R01_ROADMAP_E_EVIDENCIAS.md)

## R02 — Mercado e estratégia
- [Benchmark e evidências de mercado](docs/discovery/RECIPFY_R02_MERCADO_E_CONCORRENCIA.md)
- [SEO, conteúdo e monetização](docs/discovery/RECIPFY_R02_SEO_E_MONETIZACAO.md)
- [Priorização e validação do MVP](docs/discovery/RECIPFY_R02_PRIORIZACAO_E_VALIDACAO.md)
- [40 hipóteses de palavras-chave (CSV)](docs/discovery/RECIPFY_R02_KEYWORDS.csv)

**Atenção:** encontrados projetos de receitas com o nome Recipfy. Marca provisória até verificação formal; nenhuma mudança de nome executada. Volumes de busca ainda não medidos.

## R03 — Prova de conceito MCP
- [Relatório e resultados](docs/discovery/RECIPFY_R03_MCP_PROVA_DE_CONCEITO.md)
- [Gates externos Muse e MyFitPenPal](docs/discovery/RECIPFY_R03_MUSE_E_MYFITPENPAL_GATE.md)
- [Código e instruções locais](poc/r03_mcp/README.md) · [27 verificações executadas](poc/r03_mcp/TEST_RESULTS.txt)

**R03:** prova de conceito local com SDK e HTTP reais, dados sintéticos e entrega simulada. Muse, OAuth real e MyFitPenPal ainda não homologados.

## R04 — PRD e regras de negócio
- [PRD, escopo e critérios de lançamento](docs/discovery/RECIPFY_R04_PRD.md)
- [Regras nutricionais e catálogo](docs/discovery/RECIPFY_R04_REGRAS_NUTRICIONAIS.md)
- [Receitas, comunidade e moderação](docs/discovery/RECIPFY_R04_RECEITAS_E_COMUNIDADE.md)
- [Acesso, integrações e limites](docs/discovery/RECIPFY_R04_ACESSO_E_LIMITES.md)
- [Jornadas e matriz de aceite](docs/discovery/RECIPFY_R04_JORNADAS_E_ACEITE.md)

**R04:** requisitos consolidados para projeto; prioridades, quotas e política moderada são propostas a validar na R05/R06. Nenhum código de produção ou serviço novo.

## R05 — Arquitetura, segurança e operação
- [Arquitetura e decisões técnicas](docs/discovery/RECIPFY_R05_ARQUITETURA.md)
- [Dados, catálogo e mídia](docs/discovery/RECIPFY_R05_DADOS_E_CATALOGO.md)
- [Segurança e privacidade](docs/discovery/RECIPFY_R05_SEGURANCA_PRIVACIDADE.md)
- [Contrato MCP e sincronização](docs/discovery/RECIPFY_R05_MCP_E_SYNC.md)
- [Operação, custos e gates R06+](docs/discovery/RECIPFY_R05_OPERACAO_E_CUSTOS.md)

**R05:** proposta fundamentada no contrato central e tarifas verificadas em 28/12/2026; nenhuma infraestrutura provisionada, integração externa implementada ou alteração nos demais repositórios. Próximo: R06 — protótipo visual e UX, sem backend de produção.

## R06 — Identidade visual e protótipo navegável
- [HTML exato da experiência R06](docs/design/prototypes/r06/index.html) (baixar pasta com assets e abrir no navegador)
- [Brief, fluxos e validação do protótipo](docs/design/RECIPFY_R06_DESIGN_E_PROTOTIPO.md)

**R06:** protótipo UI responsivo e local em memória, sem backend, SSO real, MCP real, publicação comunitária ou dados nutricionais validados. Marca e aparência provisórias para aprovação. 

## R07 — Comunidade e refinamento
- [Protótipo R07 (HTML, CSS, JS, ícones e fotografias)](docs/design/prototypes/r07)
- [UX, CRUDs e matriz de happy/sad paths](docs/design/RECIPFY_R07_COMUNIDADE_CRUDS.md)
- [Engenharia do feed, mídia, bibliotecas e custos](docs/design/RECIPFY_R07_FEED_E_MIDIA.md)

**R07:** nova comunidade centrada em imagens, inscrições, interações, criação de versão de receita e MDI 7.4.47. Demonstração em memória; implementação real sujeita aos gates R05. Preservada a versão R06 para comparação.

## Referências
- Core: https://github.com/jukazilli/7venbox
- Contrato de integração v1.0: https://github.com/jukazilli/7venbox/blob/7ca59eea63bd50f6e84616bba8d9977aa5457848/docs/architecture/SATORTENET_APP_CONTRACT.md
- MyFitPenPal: https://github.com/jukazilli/MyFitPenPal
- Domínio candidato: recipfy.satortenet.com

O repositório contém documentação de discovery e uma prova MCP exclusivamente local. Nenhuma infraestrutura remota, integração externa, envio à Meta, API comercial, alteração no core foi realizada. A identidade visual do protótipo R11 foi aprovada pelo titular; a disponibilidade legal da marca é pendente. Decisões técnicas propostas ainda precisam ser validadas. Não guardar credenciais, dados pessoais ou dados de saúde no Git. O nome de marca é definido pelo titular; disponibilidade jurídica e de domínio ainda devem ser verificadas.
