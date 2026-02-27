import os
import re

dir_path = r'c:\Users\Aprendiz\Documents\nany\maquetacionprototiposunidos'
font_link = '<link href="https://fonts.googleapis.com/css2?family=Montserrat:wght@300;400;500;600;700&display=swap" rel="stylesheet">'

common_css = """
/* ================= GLOBAL & ESTÉTICA ================= */
:root {
    --color-vinotinto: #800020;
    --color-blanco: #ffffff;
    --color-gris-claro: #dcdcdc;
    --color-gris: #888888;
    --color-negro: #121212;
    --color-negro-secundario: #1e1e1e;
}

* {
    font-family: 'Montserrat', sans-serif !important;
}

body {
    background-color: var(--color-negro) !important;
    color: var(--color-blanco) !important;
}

/* ================= HAMBURGUESA ================= */
.hamburguesa {
    position: fixed;
    top: 20px;
    left: 20px;
    width: 35px;
    height: 25px;
    cursor: pointer;
    z-index: 1000;
    display: flex;
    flex-direction: column;
    justify-content: space-between;
}

.hamburguesa span {
    display: block;
    width: 100%;
    height: 4px;
    background-color: var(--color-vinotinto);
    border-radius: 2px;
    transition: 0.3s;
}

.menu-desplegable {
    position: fixed;
    top: 0;
    left: -300px;
    width: 250px;
    height: 100vh;
    background-color: var(--color-vinotinto);
    padding-top: 80px;
    transition: left 0.3s ease;
    z-index: 999;
    display: flex;
    flex-direction: column;
    box-shadow: 2px 0 10px rgba(0,0,0,0.5);
}

.menu-desplegable.activo {
    left: 0;
}

.menu-desplegable a {
    color: var(--color-blanco);
    text-decoration: none;
    padding: 15px 25px;
    font-size: 16px;
    font-weight: 500;
    transition: background 0.2s;
    display: block;
}

.menu-desplegable a:hover {
    background-color: rgba(255,255,255,0.1);
}
"""

def replace_colors(css_content):
    css_content = re.sub(r'orange|goldenrod|#f5a623|#e0a12d|#c91c3d|#ff1c1c|#d91c1c|#ff5a5a', 'var(--color-vinotinto)', css_content, flags=re.IGNORECASE)
    css_content = re.sub(r'#2f2f2f|#1f1f1f|#ffffff|#fff|white|#f8f9fa|#f5f5f5', 'var(--color-negro)', css_content, flags=re.IGNORECASE)
    css_content = re.sub(r'#3a3a3a|#444444|#5f5f5f|#4a4a4a|#6a6a6a|#5a5a5a|#4f4f4f|#6f6f6f|#e0e0e0', 'var(--color-negro-secundario)', css_content, flags=re.IGNORECASE)
    css_content = re.sub(r'#bfbfbf|#dcdcdc|#7c7c7c|color:\s*black|color:\s*rgb\(0,\s*0,\s*0\)', 'var(--color-gris-claro)', css_content, flags=re.IGNORECASE)
    return css_content

for i in range(1, 10):
    num = '' if i == 1 else str(i)
    html_file = os.path.join(dir_path, f'index{num}.html')
    css_file = os.path.join(dir_path, f'index{num}.css')
    js_file = os.path.join(dir_path, f'index{num}.js')

    if os.path.exists(html_file):
        with open(html_file, 'r', encoding='utf-8') as f:
            html = f.read()

        if 'Montserrat' not in html:
            html = re.sub(r'<head>', f'<head>\n    {font_link}', html, flags=re.IGNORECASE)

        # Replacing old menu logic
        menu_regex = r'<div class="menu">\s*(<a href="index\.html">[\s\S]*?)<\/div>'
        replace_with = r'''
    <div class="hamburguesa" id="btnHamburguesa">
        <span></span>
        <span></span>
        <span></span>
    </div>
    <div class="menu-desplegable" id="menuLateral">
        \1
    </div>
'''
        if re.search(menu_regex, html):
            html = re.sub(menu_regex, replace_with, html)

        if f'src="index{num}.js"' not in html and f"src='index{num}.js'" not in html:
            html = re.sub(r'<script src="js/script\.js"></script>', '', html)
            html = re.sub(r'</body>', f'<script src="index{num}.js"></script>\n</body>', html, flags=re.IGNORECASE)

        with open(html_file, 'w', encoding='utf-8') as f:
            f.write(html)

    if os.path.exists(css_file):
        try:
            with open(css_file, 'r', encoding='utf-8') as f:
                css = f.read()
            
            # Remove old menu-desplegable styles before checking for :root
            css = re.sub(r'\.hamburguesa\s*\{[^}]+\}', '', css)
            css = re.sub(r'\.menu-desplegable\s*\{[^}]+\}', '', css)
            css = re.sub(r'\.menu-desplegable\.activo\s*\{[^}]+\}', '', css)

            if ':root' not in css:
                css = common_css + '\n' + css
            
            # Now replace colors
            css = replace_colors(css)

            with open(css_file, 'w', encoding='utf-8') as f:
                f.write(css)
        except UnicodeDecodeError:
            # handle possible weird encodings
            pass

    js = ''
    if os.path.exists(js_file):
        try:
            with open(js_file, 'r', encoding='utf-8') as f:
                js = f.read()
        except:
            pass
    
    js_menu = '''
document.addEventListener("DOMContentLoaded", () => {
    const btn = document.getElementById("btnHamburguesa");
    const menu = document.getElementById("menuLateral");
    if(btn && menu) {
        btn.addEventListener("click", () => {
            menu.classList.toggle("activo");
        });
    }
});
'''
    if 'btnHamburguesa' not in js:
        with open(js_file, 'w', encoding='utf-8') as f:
            f.write(js_menu + '\n' + js)

print("Updates applied to all files via Python snippet.")
