# Portfólio — William Oliveira

Site estático em HTML, CSS e JavaScript, com apresentação, conhecimentos, projetos, contato e pedido de orçamento. Não exige Node.js, instalação de pacotes ou build.

## Executar localmente

Abra `index.html` no navegador ou, dentro desta pasta, execute:

```sh
python3 -m http.server 8000 --bind 127.0.0.1
```

Acesse `http://localhost:8000`. Para encerrar o servidor, use Ctrl+C.

## Contato e orçamento

Os formulários validam os campos e preparam um texto para copiar e enviar pelo LinkedIn. Nenhuma mensagem é enviada automaticamente, armazenada pelo site ou enviada a um servidor. A cópia usa a API de clipboard quando disponível; se o navegador negar acesso, o texto fica selecionado para cópia manual.

O orçamento permanece **sob consulta**: não há tabela comercial aprovada. O pedido inclui serviços, páginas, prazo desejado, design e descrição. Pelo menos um serviço precisa ser selecionado.

Para ativar envio por e-mail será necessário definir o destinatário e escolher entre abrir o aplicativo de e-mail ou integrar um serviço/backend de envio. Credenciais privadas nunca devem entrar no JavaScript público.

## Manutenção

- Conteúdo, perfis sociais e projetos: `index.html`.
- Layout, cores e regras para telas menores: `style.css`.
- Menu, validação, preparo e cópia de mensagens: `script.js`.
- Nome, escopo e ícones: `site.webmanifest`.
- Imagens e favicons: `imagens/`.

Os cartões direcionam à lista de repositórios do autor. Substitua pelos URLs específicos quando os repositórios de ToDo list, Maratona e Casa Bela forem confirmados. As descrições foram inferidas dos nomes e tecnologias já presentes e precisam de revisão editorial do autor.

O Font Awesome é carregado de um CDN. Sem conexão, os ícones podem não aparecer; textos, formulários e navegação continuam disponíveis. As fontes do texto são locais ao sistema. O manifesto não fornece cache offline: não existe service worker.

## Verificação

```sh
python3 tests/check_site.py
```

As verificações cobrem estrutura HTML, IDs duplicados, âncoras, arquivos locais, associação de rótulos, proteção dos links externos, manifesto e referências por ID no JavaScript. Não substituem testes de comportamento no navegador.

Consulte `ANALISE.md` para o diagnóstico e a validação desta revisão.
