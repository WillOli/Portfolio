# Portfólio — William Oliveira

Desenvolvedor Backend Java e Infraestrutura de TI · Belo Horizonte, MG.

Site estático em HTML, CSS e JavaScript puro: sem framework, sem build e sem dependências externas (ícones em SVG inline, fontes do sistema). Publicado na Vercel a partir da branch `main`; cada push em outra branch gera uma prévia.

## Executar localmente

```sh
python3 -m http.server 8000 --bind 127.0.0.1
```

Acesse `http://localhost:8000`. Para encerrar, use Ctrl+C.

## Estrutura

| Arquivo | Conteúdo |
| --- | --- |
| `index.html` | Todo o conteúdo: hero, sobre, projetos, modais dos estudos de caso, stack, trajetória e contato |
| `style.css` | Tokens de tema (escuro padrão e claro), layout e regras responsivas |
| `script.js` | Tema, menu mobile, destaque da seção atual, modais e cópia do e-mail |
| `assets/img/` | Favicons e prints dos projetos (`assets/img/projetos/`) |
| `assets/cv/` | PDF do currículo |
| `tests/check_site.py` | Verificações automáticas e lista de pendências |

### Como editar

- **Projeto novo:** copie um `<article class="project">` e um `<dialog class="case">`; o botão aponta para o diálogo por `data-dialog="id-do-dialog"`.
- **E-mail:** preencha `data-email` no botão `.copy-email` e o texto de `#email-texto`.
- **Tema:** as cores ficam em `[data-theme="dark"]` e `[data-theme="light"]` no início do `style.css`.
- **Tradução futura:** os textos estão todos no HTML, separados por seção, prontos para uma versão `en/index.html`.

## Verificação

```sh
python3 tests/check_site.py
```

Confere estrutura HTML, IDs, âncoras, arquivos locais, ícones, modais, SEO, manifesto, peso das imagens e ausência de dependências externas. No final, lista todos os marcadores `[PREENCHER: ...]` que ainda faltam.
