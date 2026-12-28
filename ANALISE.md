# Análise técnica — 5 de outubro de 2026

## Diagnóstico

Projeto estático, sem backend, gerenciador de dependências ou processo de build. O histórico mais recente alterou o formulário de orçamento sem atualizar o JavaScript correspondente. A árvore de trabalho estava limpa antes da revisão.

| Problema encontrado | Correção |
| --- | --- |
| Eventos em `#qtde`, `#js`, `#layout-sim` e outros elementos inexistentes causavam erro de execução | JavaScript refeito para os formulários atuais; verificação das referências por ID |
| Cálculo antigo incompatível com opções de prazo atuais | Removido; valores sob consulta, sem inventar preços |
| Formulários sem destino, validação suficiente ou comportamento de envio | Validação nativa e preparo explícito de mensagem para envio pelo LinkedIn |
| Botões sem ação e conteúdo Lorem ipsum | Âncora de conhecimentos, links para repositórios e descrições provisórias |
| Menu sem teclado, estado acessível ou fechamento por navegação | Botão semântico, aria-expanded, inert, Escape, ciclo de foco e fechamento ao clicar fora ou navegar |
| Sidebar com altura automática no celular e grid com posicionamento fixo | Layout fluido com grids de uma, duas ou três colunas conforme a largura |
| Regras de contato e orçamento conflitantes | Estilos unificados, labels fixos, campos dimensionados com border-box |
| Cartões dependiam de hover para mostrar conteúdo | Conteúdo e links permanentemente visíveis |
| Seletores e propriedades CSS incorretos e declarações duplicadas | Folha de estilo reestruturada |
| Assets com caminhos absolutos quebravam hospedagem em subpastas | Caminhos relativos |
| Links sociais sem nome acessível e abertura externa desprotegida | aria-label e rel=noopener noreferrer |
| Título genérico, ausência de descrição e manifesto sem nome | Metadados preenchidos e manifesto com escopo relativo |
| Ano fixo em 2022 | Atualização pelo JavaScript |
| Fontes remotas e ausência de respeito à redução de movimento | Fontes do sistema e prefers-reduced-motion |
| README sem instruções úteis | Execução, manutenção, verificações e limitações documentadas |

## Validação realizada

- Cinco verificações automatizadas de integridade passaram com Python, sem instalar dependências.
- Página local aberta no Brave; capa inspecionada visualmente.
- Menu abriu e fechou ao navegar para Contato.
- E-mail inválido foi rejeitado pelo navegador.
- Contato com dados fictícios gerou nome, e-mail e mensagem corretamente.
- Orçamento sem serviço selecionado foi bloqueado; ao selecionar Backend, gerou o resumo completo, incluindo os valores dos selects e do design.
- Nenhuma mensagem foi enviada e nenhum perfil externo foi alterado.

## Limitações e pendências

- O destino de e-mail ainda precisa ser informado. O fluxo atual permite copiar e enviar pelo LinkedIn; não representa envio automático.
- Links individuais e descrições dos projetos precisam ser confirmados pelo autor. Os links atuais levam à lista de repositórios.
- Os dados de experiência, formação e serviços foram preservados; não houve verificação externa da sua atualidade.
- As regras para celular foram corrigidas no código, mas ainda falta inspeção em dispositivos reais e diferentes navegadores.
- A API de cópia possui alternativa manual; o sucesso da cópia não foi testado para evitar alterar a área de transferência do usuário.
- Font Awesome ainda depende de CDN. Não há suporte offline completo ou service worker.
- Commit e envio ao repositório remoto foram solicitados pelo autor após a revisão. A publicação depende da configuração de deploy do repositório e não foi verificada nesta análise.

# Revisão do commit 878707f — 28 de dezembro de 2026

| Problema encontrado no commit | Correção |
| --- | --- |
| `<div>` dentro de `<button class="hamburguer">` (HTML inválido) | Linhas do ícone convertidas em `<span>` com `display:block` |
| Font Awesome carregado por `@import` no CSS, encadeando requisições e bloqueando a renderização | `<link>` no `<head>` com `preconnect`; `@import` removido |
| Imagens de até 6000 px e 4,3 MB exibidas em cards de 220 px (~11 MB no total) | Redimensionadas para o uso real (~1,2 MB no total); `bg.jpg`, sem uso, removido |
| Sidebar fechada permanecia visível para o layout fora da tela | `visibility:hidden` quando fechada, com transição preservada |
| Títulos dos cards em `h2` dentro de seção `h2`, e a stack como `h3` | Título em `h3`, stack em parágrafo `.card-stack`; "Serviços Disponíveis" em `h3` |
| Três links com o mesmo texto "Ver repositórios" | `aria-label` com o nome de cada projeto |
| Ícones decorativos lidos por leitores de tela | `aria-hidden="true"` em todos os ícones |
| Contorno de foco aparecendo na seção após navegar pelo menu | Sem contorno em elementos `tabindex="-1"` focados por script |
| Sem canonical/Open Graph para compartilhamento | `canonical`, `og:*` e `twitter:card` com a URL da Vercel |
| `text.txt` sem uso e arquivos de IDE/macOS fora do `.gitignore` | `text.txt` removido; `.gitignore` criado |

Novos testes: conteúdo de bloco dentro de botões, ícones com `aria-hidden`, ausência de `@import` e limite de 400 KB por imagem.
