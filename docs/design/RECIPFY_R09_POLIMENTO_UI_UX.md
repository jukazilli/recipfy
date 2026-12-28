# Recipfy R09 — Polimento UI/UX

Referência navegável: https://recipfy-r06.juliano-zilli.chatgpt.site

O protótipo evolui no diretório existente `docs/design/prototypes/r07/` para conservar assets e referências anteriores. A identidade editorial, tipografia, paleta e ícones MDI foram preservados.

## Mudanças
- Shell de diálogo compartilhado: cabeçalho separado, região central rolável e rodapé externo associado ao formulário. Página bloqueada enquanto o diálogo está aberto. Formulários complexos em tela inteira no mobile.
- Pesquisa contextual via popover nativo com navegação por teclado e fechamento por Escape, foco externo ou rolagem. Lista de itens compactada, quantidades e unidades lado a lado. Estados vazios reduzidos, resumo nutricional somente quando há itens; dados parciais explicitamente sinalizados.
- Confirmação de descarte em formulários de receita/refeição, preservação entre modos de edição, opção de desfazer remoção de ingrediente ou alimento. Estado apenas em memória nesta versão.
- Tokens de espaçamento, controles e raios, menos bordas e sombras no feed, navegação desktop consolidada, opções de moderação agrupadas, contador de caracteres próximo do limite. Calculadora: pesquisa contextual, ações desabilitadas sem itens, resumo progressivo.

## Validação
Desktop Chromium: composição inicial, busca de receita e alimento, anexação, descarte cancelado, remoção e desfazer, troca catálogo/manual preservando itens, anexação de receita, cálculo por alimento. Região de conteúdo rolável verificada separada do rodapé (sem sobreposição). Sintaxe JS e diff verificados. Publicação privada concluída.

## Limites / próximos passos
QA visual mobile e cross-browser, regressão completa da biblioteca e demais fluxos sociais, limpeza global de CSS legado, persistência durável de rascunhos e integração real (incluindo base TACO, SSO e MyFitnessPal) ainda pendentes. Não habilitar integrações ou transformar amostras em dados verificados sem validação.