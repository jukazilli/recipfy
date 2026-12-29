# Recipfy — Social Gastronomy R02

Referência navegável e responsiva de UI/UX, SEO e inventário publicitário para o ecossistema Satortenet. **Não é a aplicação de produção.** Não copiar a arquitetura demonstrativa como backend.

## Rodar localmente
Requisitos: Node.js 18+ para regenerar as páginas; Python 3 para servidor simples.
```sh
node build.mjs
python3 -m http.server 8080 --directory dist
```
Abra http://localhost:8080/. O build gera 22 páginas HTML reais. Não abrir por file://, pois assets e rotas são absolutos.

- `dist/`: protótipo executável, imagens WebP, páginas pré-renderizadas, CSS e JS.
- `src/template.html`: template HTML com metadados.
- `build.mjs`: geração estática de rotas e JSON-LD demonstrativo.
- `docs/01_UI_UX.md`: padrões responsivos e comportamento.
- `docs/02_SEO_ADS_ARQUITETURA.md`: decisões de engenharia e monetização.
- `docs/03_ACEITE.md`: checklist de implementação e validação.
- `PROMPT_GEMINI.md`: instrução de continuidade.

A prévia privada está propositadamente protegida de indexação: robots.txt bloqueia tudo e as páginas têm noindex,nofollow. Não transportar essas regras para páginas públicas de produção sem ajuste de ambiente. As fotos são ilustrativas geradas por IA (512×512 no protótipo; produção requer fotografias reais/representativas e versões maiores). Os nomes, receitas, comentários, login, notificações e biblioteca são demonstrações. Interações locais via localStorage, sem banco, Ads, rastreamento ou serviços externos. O conteúdo culinário é ilustrativo, não validado editorialmente. Não publicar esses dados como comunidade real.

## Relação com a baseline histórica
Este é o protótipo chamado R02 na revisão social isolada, registrado como **adendo R13** no repositório oficial para não colidir com R02/R11/R12 históricos. Não substitui requisitos R11/R12 nem constitui aprovação de produção. Ver ../../../handoff/PROMPT_GEMINI_RECIPFY_R13.md e o adendo R13. O domínio example.invalid é proposital e não deve ser publicado.
