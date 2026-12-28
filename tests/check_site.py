"""Verifica a integridade do site sem dependências externas."""
from html.parser import HTMLParser
from pathlib import Path
import json
import re
import unittest

ROOT = Path(__file__).resolve().parents[1]
VOID = {'area', 'base', 'br', 'col', 'embed', 'hr', 'img', 'input', 'link', 'meta', 'param', 'source', 'track', 'wbr'}

class Document(HTMLParser):
    def __init__(self, text):
        super().__init__()
        self.elements = []
        self.stack = []
        self.errors = []
        self.feed(text)
    def handle_starttag(self, tag, attrs):
        self.elements.append((tag, dict(attrs)))
        if tag not in VOID:
            self.stack.append(tag)
    def handle_endtag(self, tag):
        if not self.stack or self.stack[-1] != tag:
            self.errors.append(f'Fechamento inesperado: {tag}')
        else:
            self.stack.pop()

class SiteTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.doc = Document((ROOT / 'index.html').read_text())
    def test_structure_and_ids(self):
        self.assertEqual(self.doc.errors, [])
        self.assertEqual(self.doc.stack, [])
        ids = [a['id'] for _, a in self.doc.elements if 'id' in a]
        self.assertEqual(len(ids), len(set(ids)))
        self.assertEqual(sum(t == 'h1' for t, _ in self.doc.elements), 1)
    def test_local_links_and_assets(self):
        ids = {a['id'] for _, a in self.doc.elements if 'id' in a}
        for _, attrs in self.doc.elements:
            for key in ('src', 'href'):
                value = attrs.get(key, '')
                if value.startswith('#'):
                    self.assertIn(value[1:], ids)
                elif value and not value.startswith(('https:', 'http:', 'mailto:')):
                    self.assertTrue((ROOT / value).is_file(), value)
        for path in re.findall(r'url\((imagens/[^)]+)\)', (ROOT / 'style.css').read_text()):
            self.assertTrue((ROOT / path).is_file(), path)
    def test_labels_and_external_links(self):
        ids = {a['id'] for _, a in self.doc.elements if 'id' in a}
        for tag, attrs in self.doc.elements:
            if tag == 'label' and 'for' in attrs:
                self.assertIn(attrs['for'], ids)
            if attrs.get('target') == '_blank':
                self.assertIn('noopener', attrs.get('rel', ''))
    def test_manifest(self):
        data = json.loads((ROOT / 'site.webmanifest').read_text())
        self.assertTrue(data['name'])
        self.assertEqual(data['start_url'], './')
        for icon in data['icons']:
            self.assertTrue((ROOT / icon['src']).is_file())
    def test_script_selectors(self):
        ids = {a['id'] for _, a in self.doc.elements if 'id' in a}
        for id_ in re.findall(r'querySelector\("#([\w-]+)"\)', (ROOT / 'script.js').read_text()):
            self.assertIn(id_, ids)

    def test_button_content_and_icons(self):
        html = (ROOT / 'index.html').read_text()
        for body in re.findall(r'<button[^>]*>(.*?)</button>', html, re.S):
            self.assertNotRegex(body, r'<(div|p|h[1-6]|ul|section)\b', 'Conteúdo de bloco dentro de <button>')
        for tag, attrs in self.doc.elements:
            if tag == 'i' and 'fa' in attrs.get('class', ''):
                self.assertEqual(attrs.get('aria-hidden'), 'true', attrs['class'])
    def test_no_blocking_css_import_and_light_images(self):
        self.assertNotIn('@import', (ROOT / 'style.css').read_text())
        for img in (ROOT / 'imagens').glob('*.*'):
            self.assertLess(img.stat().st_size, 400_000, f'{img.name} grande demais')

if __name__ == '__main__':
    unittest.main()
