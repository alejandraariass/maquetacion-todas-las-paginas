import os
import re

dir_path = r'c:\Users\Aprendiz\Documents\nany\maquetacionprototiposunidos'

# Updated common CSS with adjusted .hamburguesa top/left values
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
    top: 35px; /* Increased from 20px */
    left: 40px; /* Increased from 20px */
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

for i in range(1, 10):
    num = '' if i == 1 else str(i)
    css_file = os.path.join(dir_path, f'index{num}.css')

    if os.path.exists(css_file):
        try:
            with open(css_file, 'r', encoding='utf-8') as f:
                css = f.read()
            
            # Use regex to find and replace the block for .hamburguesa down to menu-desplegable a:hover
            # Since the block is fairly static, we can replace the specific `.hamburguesa { ... }` block
            css = re.sub(r'\.hamburguesa\s*\{[^}]+\}', r'''.hamburguesa {
    position: fixed;
    top: 35px;
    left: 40px;
    width: 35px;
    height: 25px;
    cursor: pointer;
    z-index: 1000;
    display: flex;
    flex-direction: column;
    justify-content: space-between;
}''', css)

            with open(css_file, 'w', encoding='utf-8') as f:
                f.write(css)
        except Exception as e:
            print(f"Error processing {css_file}: {e}")

print("Adjusted hamburger menu position successfully.")
