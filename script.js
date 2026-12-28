"use strict";

const root = document.documentElement;

/* Tema claro/escuro ------------------------------------------------------ */
const themeButton = document.querySelector(".theme-toggle");
const themeColor = { dark: "#0b0f14", light: "#f7f9fb" };

function applyTheme(theme, persist) {
    root.dataset.theme = theme;
    themeButton.setAttribute("aria-label", theme === "dark" ? "Alternar para tema claro" : "Alternar para tema escuro");
    document.querySelector('meta[name="theme-color"]').setAttribute("content", themeColor[theme]);
    if (persist) {
        try { localStorage.setItem("tema", theme); } catch { /* armazenamento indisponível */ }
    }
}
applyTheme(root.dataset.theme === "light" ? "light" : "dark", false);
themeButton.addEventListener("click", () => applyTheme(root.dataset.theme === "dark" ? "light" : "dark", true));

/* Topbar e menu mobile --------------------------------------------------- */
const topbar = document.querySelector(".topbar");
const nav = document.querySelector(".nav");
const navToggle = document.querySelector(".nav-toggle");
const navLinks = [...document.querySelectorAll(".nav-links a")];
const mobileQuery = window.matchMedia("(max-width: 760px)");

function setMenu(open) {
    nav.classList.toggle("is-open", open);
    navToggle.setAttribute("aria-expanded", String(open));
    navToggle.setAttribute("aria-label", open ? "Fechar menu" : "Abrir menu");
}
navToggle.addEventListener("click", () => setMenu(!nav.classList.contains("is-open")));
navLinks.forEach(link => link.addEventListener("click", () => setMenu(false)));
document.addEventListener("click", event => {
    if (nav.classList.contains("is-open") && !nav.contains(event.target)) setMenu(false);
});
document.addEventListener("keydown", event => {
    if (event.key === "Escape" && nav.classList.contains("is-open")) {
        setMenu(false);
        navToggle.focus();
    }
});
mobileQuery.addEventListener("change", () => setMenu(false));

const onScroll = () => topbar.classList.toggle("is-scrolled", window.scrollY > 8);
window.addEventListener("scroll", onScroll, { passive: true });
onScroll();

/* Destaque da seção atual ------------------------------------------------ */
if ("IntersectionObserver" in window) {
    const byId = new Map(navLinks.map(link => [link.hash.slice(1), link]));
    const observer = new IntersectionObserver(entries => {
        entries.forEach(entry => {
            const link = byId.get(entry.target.id);
            if (!link || !entry.isIntersecting) return;
            navLinks.forEach(other => other.removeAttribute("aria-current"));
            link.setAttribute("aria-current", "true");
        });
    }, { rootMargin: "-45% 0px -50% 0px" });
    byId.forEach((_, id) => {
        const section = document.getElementById(id);
        if (section) observer.observe(section);
    });
}

/* Modais dos estudos de caso -------------------------------------------- */
let lastTrigger = null;

document.querySelectorAll("[data-dialog]").forEach(button => {
    const dialog = document.getElementById(button.dataset.dialog);
    if (!dialog || typeof dialog.showModal !== "function") return;
    button.setAttribute("aria-haspopup", "dialog");
    button.addEventListener("click", () => {
        lastTrigger = button;
        dialog.showModal();
        document.body.classList.add("has-dialog");
    });
});

document.querySelectorAll("dialog.case").forEach(dialog => {
    dialog.querySelector("[data-close]").addEventListener("click", () => dialog.close());
    dialog.addEventListener("click", event => {
        if (event.target === dialog) dialog.close();
    });
    dialog.addEventListener("close", () => {
        document.body.classList.remove("has-dialog");
        if (lastTrigger) lastTrigger.focus();
    });
});

/* Copiar e-mail ---------------------------------------------------------- */
const copyButton = document.querySelector(".copy-email");
const copyStatus = document.querySelector("#copy-status");
const copyLabel = copyButton.querySelector(".copy-label");
let copyTimer;

function showCopyResult(message, ok) {
    copyStatus.textContent = message;
    copyStatus.classList.toggle("is-error", !ok);
    copyButton.classList.toggle("is-copied", ok);
    copyLabel.textContent = ok ? "Copiado!" : "Copiar e-mail";
    clearTimeout(copyTimer);
    copyTimer = setTimeout(() => {
        copyButton.classList.remove("is-copied");
        copyLabel.textContent = "Copiar e-mail";
        copyStatus.textContent = "";
    }, 3000);
}

copyButton.addEventListener("click", async () => {
    const email = copyButton.dataset.email.trim();
    if (!email) {
        showCopyResult("E-mail ainda não configurado. Use o LinkedIn por enquanto.", false);
        return;
    }
    try {
        await navigator.clipboard.writeText(email);
        showCopyResult(`${email} copiado para a área de transferência.`, true);
    } catch {
        const range = document.createRange();
        range.selectNodeContents(document.querySelector("#email-texto"));
        const selection = window.getSelection();
        selection.removeAllRanges();
        selection.addRange(range);
        showCopyResult("Não foi possível copiar automaticamente. O e-mail está selecionado: use Ctrl+C ou Command+C.", false);
    }
});

/* Rodapé ----------------------------------------------------------------- */
document.querySelector("#ano-atual").textContent = String(new Date().getFullYear());
