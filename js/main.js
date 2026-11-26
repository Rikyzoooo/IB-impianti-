// ===== IB Impianti - Script =====
const TELEFONO_WA = "393477446410";
const EMAIL = "ib.impianti23@gmail.com";

// Anno nel footer
document.getElementById("year").textContent = new Date().getFullYear();

// Menu mobile
const toggle = document.querySelector(".nav-toggle");
const nav = document.getElementById("nav");
toggle.addEventListener("click", () => {
  const open = nav.classList.toggle("is-open");
  toggle.setAttribute("aria-expanded", open);
});
nav.querySelectorAll("a").forEach((a) =>
  a.addEventListener("click", () => {
    nav.classList.remove("is-open");
    toggle.setAttribute("aria-expanded", "false");
  })
);

// I pulsanti delle offerte preselezionano il servizio nel modulo
const form = document.getElementById("contact-form");
document.querySelectorAll("[data-servizio]").forEach((btn) =>
  btn.addEventListener("click", () => {
    form.servizio.value = btn.dataset.servizio;
  })
);

// Invio modulo: apre WhatsApp o l'email con il messaggio già scritto
const errorBox = document.getElementById("form-error");
form.addEventListener("submit", (e) => {
  e.preventDefault();
  const via = e.submitter ? e.submitter.dataset.via : "whatsapp";
  const nome = form.nome.value.trim();
  const telefono = form.telefono.value.trim();
  const messaggio = form.messaggio.value.trim();

  if (!nome || !telefono || !messaggio) {
    errorBox.textContent = "Compila nome, telefono e messaggio.";
    return;
  }
  if (!form.privacy.checked) {
    errorBox.textContent = "Per inviare la richiesta accetta il trattamento dei dati.";
    return;
  }
  errorBox.textContent = "";

  const testo =
    `Richiesta dal sito web\n\n` +
    `Nome: ${nome}\nTelefono: ${telefono}\nServizio: ${form.servizio.value}\n\n${messaggio}`;

  if (via === "email") {
    const oggetto = `Richiesta preventivo - ${form.servizio.value}`;
    window.location.href = `mailto:${EMAIL}?subject=${encodeURIComponent(oggetto)}&body=${encodeURIComponent(testo)}`;
  } else {
    window.open(`https://wa.me/${TELEFONO_WA}?text=${encodeURIComponent(testo)}`, "_blank", "noopener");
  }
});

// Animazione di comparsa delle sezioni
const items = document.querySelectorAll(".service, .offer, .about__img, .about__text, .section__head");
if ("IntersectionObserver" in window) {
  items.forEach((el) => el.classList.add("reveal"));
  const io = new IntersectionObserver(
    (entries) =>
      entries.forEach((en) => {
        if (en.isIntersecting) {
          en.target.classList.add("is-visible");
          io.unobserve(en.target);
        }
      }),
    { threshold: 0.12 }
  );
  items.forEach((el) => io.observe(el));
}
