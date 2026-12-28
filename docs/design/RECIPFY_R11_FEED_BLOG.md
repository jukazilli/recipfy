# Recipfy R11 — Feed e Blog

## Escopo da revisão
- Renomeia a superfície Comunidade para Feed, preservando os fluxos sociais, compositores e ações. A rota pública do protótipo é #feed; #community continua compatível.
- Adiciona Blog na navegação desktop/mobile, na home e no rodapé; página de listagem em blog/index.html e quatro páginas de artigos independentes.
- Identidade visual editorial aprovada preservada: tipografia serifada em títulos, verde escuro, verde suave, fundo creme, fotografia gastronômica, ícones da biblioteca existente.
- Busca local sem distinção de acentos, categorias Organização e Técnicas culinárias, estado vazio e artigos relacionados. Metadados individuais e noindex para protótipo privado.

## Direção editorial
Receitas e técnicas culinárias, organização de biblioteca de receitas, composição de refeições, rendimento e preparo. O Blog é editorial; publicações de usuários ficam no Feed. CTAs devem conectar artigos a funcionalidades relevantes do Recipfy. Os quatro artigos são exemplos de interface, não publicação editorial definitiva. O conector Satortenet não autorizou a consulta de diretrizes do produto recipme/recipfy; nenhuma publicação via MCP foi feita.

## Validação
- Navegação desktop home → Feed → Blog; filtro Técnicas culinárias, busca com resultado e estado vazio; abertura de artigo verificados no navegador.
- Verificação de sintaxe JavaScript e git diff --check.
- Layout responsivo previsto no CSS; validação visual em dispositivos mobile ainda pendente.

## Produção
Manter as URLs individuais e os metadados; definir canonical, sitemap e indexação somente quando o blog estiver público e autorizado. Integrar CMS/MCP com autorização específica de produto; não reutilizar as diretrizes de outros produtos. Persistência de rascunhos e estado de conta entre páginas depende da integração real; a demonstração é estática. Não confundir exemplos com dados reais.

Protótipo atualizado: docs/design/prototypes/r07/index.html; entrada blog/index.html. Site privado R11: https://recipfy-r06.juliano-zilli.chatgpt.site
