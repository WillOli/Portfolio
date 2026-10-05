"use strict";

const container = document.querySelector(".container");
const menuButton = document.querySelector(".hamburguer");
const sidebar = document.querySelector(".sidebar");

function setMenu(open, restoreFocus = false) {
    container.classList.toggle("show-menu", open);
    menuButton.setAttribute("aria-expanded", String(open));
    menuButton.setAttribute("aria-label", open ? "Fechar menu" : "Abrir menu");
    sidebar.inert = !open;
    if (restoreFocus) menuButton.focus();
}

menuButton.addEventListener("click", () => {
    setMenu(menuButton.getAttribute("aria-expanded") !== "true");
});
sidebar.querySelectorAll(".menu-link").forEach(link => {
    link.addEventListener("click", () => {
        setMenu(false);
        const target = document.querySelector(link.hash);
        target.setAttribute("tabindex", "-1");
        target.focus({ preventScroll: true });
    });
});
document.addEventListener("keydown", event => {
    if (menuButton.getAttribute("aria-expanded") !== "true") return;
    if (event.key === "Escape") setMenu(false, true);
    if (event.key === "Tab") {
        const focusable = [menuButton, ...sidebar.querySelectorAll("a[href]")];
        const first = focusable[0];
        const last = focusable[focusable.length - 1];
        if (event.shiftKey && document.activeElement === first) {
            event.preventDefault(); last.focus();
        } else if (!event.shiftKey && document.activeElement === last) {
            event.preventDefault(); first.focus();
        }
    }
});
document.addEventListener("click", event => {
    if (!sidebar.contains(event.target) && !menuButton.contains(event.target)) setMenu(false);
});
document.querySelector("#ano-atual").textContent = new Date().getFullYear();

function prepareMessage(text) {
    document.querySelector("#texto-mensagem").value = text;
    document.querySelector("#status-copia").textContent = "";
    const panel = document.querySelector("#mensagem-preparada");
    panel.hidden = false;
    document.querySelector("#titulo-mensagem").focus();
}

const contactForm = document.querySelector("#contato-form");
contactForm.addEventListener("submit", event => {
    event.preventDefault();
    if (!contactForm.reportValidity()) return;
    const data = new FormData(contactForm);
    prepareMessage(`Contato pelo portfólio\nNome: ${data.get("nome").trim()}\nE-mail: ${data.get("email").trim()}\n\n${data.get("mensagem").trim()}`);
});

const quoteForm = document.querySelector("#orcamento-form");
const serviceInput = quoteForm.querySelector('[name="servico"]');
function validateServices() {
    serviceInput.setCustomValidity(quoteForm.querySelector('[name="servico"]:checked') ? "" : "Selecione pelo menos um serviço.");
}
quoteForm.addEventListener("change", validateServices);
validateServices();
quoteForm.addEventListener("submit", event => {
    event.preventDefault();
    validateServices();
    if (!quoteForm.reportValidity()) return;
    const data = new FormData(quoteForm);
    const services = [...quoteForm.querySelectorAll('[name="servico"]:checked')].map(input => input.closest("label").textContent.trim());
    const design = quoteForm.querySelector('[name="design"]:checked');
    const pages = quoteForm.querySelector("#qtde-paginas");
    const deadline = quoteForm.querySelector("#prazo");
    prepareMessage(`Pedido de orçamento\nProjeto: ${data.get("nome-projeto").trim()}\nE-mail: ${data.get("email-cliente").trim()}\nServiços: ${services.join(", ")}\nPáginas: ${pages.selectedOptions[0].textContent}\nPrazo desejado: ${deadline.selectedOptions[0].textContent}\nDesign: ${design ? design.closest("label").textContent.trim() : "A definir"}\nValor: sob consulta\n\nDescrição:\n${data.get("descricao").trim()}`);
});

document.querySelector("#copiar-mensagem").addEventListener("click", async () => {
    const field = document.querySelector("#texto-mensagem");
    const status = document.querySelector("#status-copia");
    try {
        await navigator.clipboard.writeText(field.value);
        status.textContent = "Mensagem copiada. Agora envie pelo LinkedIn.";
    } catch {
        field.focus();
        field.select();
        status.textContent = "Copie o texto selecionado com Ctrl+C ou Command+C e envie pelo LinkedIn.";
    }
});
