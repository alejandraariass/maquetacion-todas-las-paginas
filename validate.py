import os
import re
from html.parser import HTMLParser

dir_path = r'c:\Users\Aprendiz\Documents\nany\maquetacionprototiposunidos'
errors_found = False

class MyHTMLParser(HTMLParser):
    def __init__(self, filename):
        super().__init__()
        self.filename = filename
        self.stack = []
        self.void_tags = {'area', 'base', 'br', 'col', 'embed', 'hr', 'img', 'input', 'link', 'meta', 'param', 'source', 'track', 'wbr'}

    def handle_starttag(self, tag, attrs):
        if tag not in self.void_tags:
            self.stack.append((tag, self.getpos()))

    def handle_endtag(self, tag):
        global errors_found
        if tag in self.void_tags:
            return
        if not self.stack:
            print(f"[{self.filename}] Unexpected end tag </{tag}> at line {self.getpos()[0]}")
            errors_found = True
            return
        last_tag, pos = self.stack.pop()
        if last_tag != tag:
            print(f"[{self.filename}] Mismatched tag: expected </{last_tag}> (from line {pos[0]}), found </{tag}> at line {self.getpos()[0]}")
            errors_found = True

def check_css(filename):
    global errors_found
    with open(filename, 'r', encoding='utf-8') as f:
        content = f.read()
    
    # Check for invalid lines in blocks (e.g., missing colons)
    blocks = re.findall(r'\{([^}]+)\}', content)
    for block in blocks:
        lines = block.split(';')
        for line in lines:
            line = line.strip()
            if line and ':' not in line and not line.startswith('/*'):
                print(f"[{filename}] Invalid CSS rule: '{line}'")
                errors_found = True

for i in range(1, 10):
    num = '' if i == 1 else str(i)
    html_file = os.path.join(dir_path, f'index{num}.html')
    css_file = os.path.join(dir_path, f'index{num}.css')

    if os.path.exists(html_file):
        with open(html_file, 'r', encoding='utf-8') as f:
            html = f.read()
        parser = MyHTMLParser(html_file)
        parser.feed(html)
        if parser.stack:
            print(f"[{html_file}] Unclosed tags left: {[t[0] for t in parser.stack]}")
            errors_found = True

    if os.path.exists(css_file):
        check_css(css_file)

if not errors_found:
    print("No HTML/CSS errors found.")
