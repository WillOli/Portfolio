"""Verifica a integridade do site sem dependências externas.

Uso: python3 tests/check_site.py
Ao final, lista os marcadores [PREENCHER: ...] e os arquivos pendentes.
"""
from html.parser import HTMLParser
from pathlib import Path
import json
import re
import unittest

ROOT = Path(__file__).resolve().parents[1]
HTML = (ROOT / 'index.html').read_text(encoding='utf-8')
CSS = (ROOT / 'style.css').read_text(encoding='utf-8')
JS = (ROOT / 'script.js').read_text(encoding='utf-8')
VOID = {'area', 'base', 'br', 'col', 'embed', 'hr', 'img', 'input', 'link', 'meta', 'param', 'source', 'track', 'wbr', 'use', 'path', 'rect', 'circle'}


class Document(HTMLParser):
    def __init__(self, text):
        super().__init__()
        self.elements, self.stack, self.errors = [], [], []
        self.feed(text)

    def handle_starttag(self, tag, attrs):
        self.elements.append((tag, dict(attrs)))
        if tag not in VOID:
            self.stack.append(tag)

    def handle_startendtag(self, tag, attrs):
        self.elements.append((tag, dict(attrs)))

    def handle_endtag(self, tag):
        if tag in VOID:
            return
        if not self.stack or self.stack[-1] != tag:
            self.errors.append(f'Fechamento inesperado: {tag}')
        else:
            self.stack.pop()


DOC = Document(HTML)
IDS = [a['id'] for _, a in DOC.elements if 'id' in a]


class SiteTests(unittest.TestCase):
    longMessage = False
    maxDiff = 300
    def test_estrutura_e_ids(self):
        self.assertEqual(DOC.errors, [])
        self.assertEqual(DOC.stack, [])
        self.assertEqual(len(IDS), len(set(IDS)), 'IDs duplicados')
        self.assertEqual(sum(t == 'h1' for t, _ in DOC.elements), 1)

    def test_secoes_obrigatorias(self):
        for id_ in ('inicio', 'sobre', 'projetos', 'stack', 'experiencia', 'contato'):
            self.assertIn(id_, IDS)
        self.assertNotIn('orcamento', IDS)

    def test_links_e_arquivos_locais(self):
        ids = set(IDS)
        for _, attrs in DOC.elements:
            for key in ('src', 'href'):
                value = attrs.get(key, '')
                if value.startswith('#'):
                    self.assertIn(value[1:], ids, value)
                elif value and not value.startswith(('https:', 'http:', 'mailto:')) and 'data-pending' not in attrs:
                    self.assertTrue((ROOT / value).is_file(), value)

    def test_links_externos_protegidos(self):
        for _, attrs in DOC.elements:
            if attrs.get('target') == '_blank':
                self.assertIn('noopener', attrs.get('rel', ''))

    def test_botoes_e_icones(self):
        for body in re.findall(r'<button[^>]*>(.*?)</button>', HTML, re.S):
            self.assertNotRegex(body, r'<(div|p|h[1-6]|ul|section)\b', 'Conteúdo de bloco dentro de <button>')
        for tag, attrs in DOC.elements:
            if tag == 'svg' and 'sprite' not in attrs.get('class', ''):
                self.assertEqual(attrs.get('aria-hidden'), 'true', 'SVG decorativo sem aria-hidden')
            if tag in ('button', 'a') and 'icon-btn' in attrs.get('class', ''):
                self.assertTrue(attrs.get('aria-label'), 'Botão só de ícone sem aria-label')
        symbols = set(re.findall(r'<symbol id="([\w-]+)"', HTML))
        for ref in re.findall(r'<use href="#([\w-]+)"', HTML):
            self.assertIn(ref, symbols, f'Ícone inexistente: {ref}')

    def test_modais(self):
        dialogs = {a['id'] for t, a in DOC.elements if t == 'dialog'}
        triggers = {a['data-dialog'] for _, a in DOC.elements if 'data-dialog' in a}
        self.assertEqual(dialogs, triggers)
        self.assertEqual(HTML.count('data-close'), len(dialogs))

    def test_seo(self):
        for needle in ('name="description"', 'rel="canonical"', 'property="og:title"', 'property="og:image"', 'application/ld+json'):
            self.assertIn(needle, HTML)
        ld = re.search(r'<script type="application/ld\+json">(.*?)</script>', HTML, re.S).group(1)
        json.loads(ld)

    def test_manifest(self):
        data = json.loads((ROOT / 'site.webmanifest').read_text())
        self.assertTrue(data['name'])
        self.assertEqual(data['start_url'], './')
        for icon in data['icons']:
            self.assertTrue((ROOT / icon['src']).is_file())

    def test_script_referencia_ids_existentes(self):
        for id_ in re.findall(r'querySelector\("#([\w-]+)"\)', JS):
            self.assertIn(id_, IDS)

    def test_leve(self):
        self.assertNotIn('@import', CSS)
        externos = [a['href'] for t, a in DOC.elements if t == 'link' and a.get('rel') in ('stylesheet', 'preconnect') and a.get('href', '').startswith('http')]
        self.assertEqual(externos, [], 'Dependência externa de CSS/fonte')
        for img in (ROOT / 'assets').rglob('*.*'):
            if img.suffix.lower() in {'.jpg', '.jpeg', '.png', '.webp'}:
                self.assertLess(img.stat().st_size, 400_000, f'{img.name} grande demais')


def pendencias():
    itens = sorted(set(re.findall(r'\[PREENCHER: ([^\]]+)\]', HTML)))
    for _, attrs in DOC.elements:
        if 'data-pending' in attrs and not (ROOT / attrs['href']).is_file():
            itens.append(f"arquivo ausente: {attrs['href']} ({attrs['data-pending']})")
    return itens


if __name__ == '__main__':
    import sys
    resultado = unittest.main(exit=False).result
    pend = pendencias()
    print(f'\nPendências [PREENCHER] ({len(pend)}):')
    for item in pend:
        print(f'  - {item}')
    sys.exit(not resultado.wasSuccessful())
