import os
import re

dir_path = r'c:\Users\Aprendiz\Documents\nany\maquetacionprototiposunidos'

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
    # White colors or bright colors usually meant for backgrounds -> Negro
    css_content = re.sub(r'#2f2f2f|#1f1f1f|#ffffff|#fff|white|#f8f9fa|#f5f5f5', 'var(--color-negro)', css_content, flags=re.IGNORECASE)
    # Intermediate grays intended for headers / sidebars -> Negro Secundario
    css_content = re.sub(r'#3a3a3a|#444444|#5f5f5f|#4a4a4a|#6a6a6a|#5a5a5a|#4f4f4f|#6f6f6f|#e0e0e0', 'var(--color-negro-secundario)', css_content, flags=re.IGNORECASE)
    # Light grays or pure blacks meant for text/accents -> Gris Claro
    css_content = re.sub(r'#bfbfbf|#dcdcdc|#7c7c7c', 'var(--color-gris-claro)', css_content, flags=re.IGNORECASE)
    # Explicit color property rules for black -> Light gray text
    css_content = re.sub(r'color:\s*black|color:\s*rgb\(0,\s*0,\s*0\)', 'color: var(--color-gris-claro)', css_content, flags=re.IGNORECASE)
    return css_content

for i in range(1, 10):
    num = '' if i == 1 else str(i)
    css_file = os.path.join(dir_path, f'index{num}.css')

    if os.path.exists(css_file):
        try:
            with open(css_file, 'r', encoding='utf-8') as f:
                css = f.read()
            
            # Remove old menu-desplegable styles
            css = re.sub(r'\.hamburguesa\s*\{[^}]+\}', '', css)
            css = re.sub(r'\.menu-desplegable\s*\{[^}]+\}', '', css)
            css = re.sub(r'\.menu-desplegable\.activo\s*\{[^}]+\}', '', css)

            # Prepend common variables
            if '--color-vinotinto' not in css:
                css = common_css + '\n' + css
            
            # Now replace colors
            css = replace_colors(css)

            with open(css_file, 'w', encoding='utf-8') as f:
                f.write(css)
        except Exception as e:
            print(f"Error processing {css_file}: {e}")

print("Safe CSS Updates applied successfully.")
