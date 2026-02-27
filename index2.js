
document.addEventListener("DOMContentLoaded", () => {
    const btn = document.getElementById("btnHamburguesa");
    const menu = document.getElementById("menuLateral");
    if(btn && menu) {
        btn.addEventListener("click", () => {
            menu.classList.toggle("activo");
        });
    }
});

