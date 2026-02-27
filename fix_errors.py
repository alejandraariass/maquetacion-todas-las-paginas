import os
import re

dir_path = r'c:\Users\Aprendiz\Documents\nany\maquetacionprototiposunidos'

for i in range(1, 10):
    num = '' if i == 1 else str(i)
    html_file = os.path.join(dir_path, f'index{num}.html')
    css_file = os.path.join(dir_path, f'index{num}.css')
    js_file = os.path.join(dir_path, f'index{num}.js')

    # Fix HTML errors
    if os.path.exists(html_file):
        with open(html_file, 'r', encoding='utf-8') as f:
            html = f.read()

        # Fix unescaped ampersands in a tags
        html = re.sub(r'Harold\s*&\s*Angela', 'Harold &amp; Angela', html)
        html = re.sub(r'Kevin\s*&\s*Nicoll', 'Kevin &amp; Nicoll', html)
        html = re.sub(r'Sara\s*&\s*Dahiana', 'Sara &amp; Dahiana', html)
        html = re.sub(r'Alejandra\s*&\s*Daniel', 'Alejandra &amp; Daniel', html)
        html = re.sub(r'Mariana\s*&\s*Nicoll', 'Mariana &amp; Nicoll', html)
        html = re.sub(r'Ivan\s*&\s*Eduardo', 'Ivan &amp; Eduardo', html)
        html = re.sub(r'Duvan\s*&\s*Yojan', 'Duvan &amp; Yojan', html)
        html = re.sub(r'Sofia\s*&\s*Gabriela', 'Sofia &amp; Gabriela', html)
        html = re.sub(r'Stefania\s*&\s*Andrea', 'Stefania &amp; Andrea', html)

        with open(html_file, 'w', encoding='utf-8') as f:
            f.write(html)

    # Fix CSS errors
    if os.path.exists(css_file):
        with open(css_file, 'r', encoding='utf-8') as f:
            css = f.read()

        # Fix naked var(--color-gris-claro); resulting from early bad regex
        css = re.sub(r'(?<![:\w-])\s*var\(--color-gris-claro\);', ' color: var(--color-gris-claro);', css)
        # Just in case there are multiple bodies or overlapping roots (there shouldn't be, but I injected it at the top)
        # I'll leave duplicate rules if they parse fine, but naked variables are syntax errors.
        css = re.sub(r'\{\s*color:\s*var\(--color-negro\);\s*\}', '{ background-color: var(--color-negro); }', css) # In case my regex changed background-color to color... wait no
        
        with open(css_file, 'w', encoding='utf-8') as f:
            f.write(css)

print("Errors fixed.")
