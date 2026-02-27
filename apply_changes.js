const fs = require('fs');
const path = require('path');

const dir = 'c:/Users/Aprendiz/Documents/nany/maquetacionprototiposunidos';

const fontLink = '<link href="https://fonts.googleapis.com/css2?family=Montserrat:wght@300;400;500;600;700&display=swap" rel="stylesheet">';

const commonCSS = `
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
    background-color: var(--color-blanco);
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
`;

function replaceColors(cssContent) {
    // Oranges / Reds / Accents -> Vinotinto or White
    cssContent = cssContent.replace(/orange|goldenrod|#f5a623|#e0a12d|#c91c3d|#ff1c1c|#d91c1c|#ff5a5a/gi, 'var(--color-vinotinto)');
    // Backgrounds -> Black
    cssContent = cssContent.replace(/#2f2f2f|#1f1f1f/gi, 'var(--color-negro)');
    // Headers / Sidebars -> Dark Gray
    cssContent = cssContent.replace(/#3a3a3a|#444444|#5f5f5f|#4a4a4a|#6a6a6a|#5a5a5a|#4f4f4f|#6f6f6f/gi, 'var(--color-negro-secundario)');
    // Texts / Lines -> Light Gray
    cssContent = cssContent.replace(/#bfbfbf|#dcdcdc|#7c7c7c/gi, 'var(--color-gris)');
    return cssContent;
}

for (let i = 1; i <= 9; i++) {
    const num = i === 1 ? '' : i;
    const htmlFile = path.join(dir, \`index\${num}.html\`);
    const cssFile = path.join(dir, \`index\${num}.css\`);
    const jsFile = path.join(dir, \`index\${num}.js\`);

    if (fs.existsSync(htmlFile)) {
        let html = fs.readFileSync(htmlFile, 'utf8');

        // Add Google Fonts
        if (!html.includes('Montserrat')) {
            html = html.replace(/<head>/i, \`<head>\\n    \${fontLink}\`);
        }

        // Replace <div class="menu"> with links to menu-desplegable
        const menuRegex = /<div class="menu">\s*(<a href="index\.html">[\s\S]*?)<\/div>/;
        const replaceWith = \`
    <div class="hamburguesa" id="btnHamburguesa">
        <span></span>
        <span></span>
        <span></span>
    </div>
    <div class="menu-desplegable" id="menuLateral">
        $1
    </div>
\`;
        if (menuRegex.test(html)) {
            html = html.replace(menuRegex, replaceWith);
        }

        // Link JS file correctly right before </body> if not present
        if (!html.includes(\`src="index\${num}.js"\`) && !html.includes(\`src='index\${num}.js'\`)) {
            // Also index2 has src="js/script.js", replace that if needed, or just append ours
            html = html.replace(/<script src="js\\/script\\.js"><\\/script>/g, '');
            html = html.replace(/<\/body>/, \`<script src="index\${num}.js"></script>\\n</body>\`);
        }
        
        fs.writeFileSync(htmlFile, html);
    }

    if (fs.existsSync(cssFile)) {
        let css = fs.readFileSync(cssFile, 'utf8');
        css = replaceColors(css);

        // Remove old menu-desplegable styles from index2.css etc.
        css = css.replace(/\\.hamburguesa\\s*\\{[^}]+\\}/g, '');
        css = css.replace(/\\.menu-desplegable\\s*\\{[^}]+\\}/g, '');
        css = css.replace(/\\.menu-desplegable\\.activo\\s*\\{[^}]+\\}/g, '');

        if (!css.includes('var(--color-vinotinto)')) {
            // If the above already added it fine, but let's avoid duplicating commonCSS
        }
        if(!css.includes('--color-vinotinto')) {
            css = commonCSS + '\\n' + css;
        }
        
        fs.writeFileSync(cssFile, css);
    }

    // Always create or update JS file
    let js = '';
    if (fs.existsSync(jsFile)) {
        js = fs.readFileSync(jsFile, 'utf8');
    }
    const jsMenu = \`
document.addEventListener("DOMContentLoaded", () => {
    const btn = document.getElementById("btnHamburguesa");
    const menu = document.getElementById("menuLateral");
    if(btn && menu) {
        btn.addEventListener("click", () => {
            menu.classList.toggle("activo");
        });
    }
});
\`;
    if(!js.includes("btnHamburguesa")) {
        fs.writeFileSync(jsFile, jsMenu + '\\n' + js);
    }
}
console.log("Done updating 9 prototypes!");
