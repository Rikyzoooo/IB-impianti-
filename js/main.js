// IB Impianti di Angelo Ibara
// Script comune a tutte le pagine: ogni parte si attiva solo se la pagina la contiene.
const TELEFONO_WA = "393477446410";
const EMAIL = "ib.impianti23@gmail.com";
const $ = (id) => document.getElementById(id);

$("anno").textContent = new Date().getFullYear();

// Header: diventa pieno quando si scorre; pulsante "torna su"
const testata = $("testata");
const su = document.querySelector(".su");
const aggiornaScroll = () => {
  testata.classList.toggle("solida", window.scrollY > 60);
  su.classList.toggle("visibile", window.scrollY > window.innerHeight);
};
window.addEventListener("scroll", aggiornaScroll, { passive: true });
aggiornaScroll();

// Menu su telefono e tablet
const menuBtn = document.querySelector(".menu-btn");
const menu = $("menu");
const chiudiMenu = () => {
  menu.classList.remove("aperto");
  menuBtn.setAttribute("aria-expanded", "false");
  menuBtn.setAttribute("aria-label", "Apri il menu");
};
menuBtn.addEventListener("click", () => {
  const aperto = menu.classList.toggle("aperto");
  menuBtn.setAttribute("aria-expanded", aperto);
  menuBtn.setAttribute("aria-label", aperto ? "Chiudi il menu" : "Apri il menu");
  if (aperto) testata.classList.add("solida");
});
menu.querySelectorAll("a").forEach((a) => a.addEventListener("click", chiudiMenu));

const modulo = $("modulo");

// ===== Esploratore dei servizi (solo home) =====
const SERVIZI = [
  { id: "elettrico", tab: "Elettrico", foto: "elettrico", pagina: "impianti-elettrici.html", x: 62, y: 42,
    titolo: "Impianti elettrici", cat: "Casa, negozi e uffici",
    testo: "Impianti nuovi e rifacimenti, quadri elettrici, punti luce e prese, adeguamento alle norme e manutenzione.",
    servizio: "Impianto elettrico" },
  { id: "idraulico", tab: "Idraulico", foto: "idraulico", pagina: "idraulica-riscaldamento.html", x: 45, y: 40,
    titolo: "Idraulica e riscaldamento", cat: "Acqua, gas e calore",
    testo: "Tubazioni per acqua e scarichi, caldaie, radiatori e riscaldamento a pavimento. Installazione e manutenzione.",
    servizio: "Impianto idraulico e riscaldamento" },
  { id: "clima", tab: "Clima", foto: "clima", pagina: "climatizzazione.html", x: 58, y: 46,
    titolo: "Climatizzazione", cat: "Fresco d'estate, caldo d'inverno",
    testo: "Climatizzatori e pompe di calore con installazione certificata F-GAS, manutenzione e assistenza dopo la vendita.",
    servizio: "Climatizzazione" },
  { id: "fotovoltaico", tab: "Fotovoltaico", foto: "fotovoltaico", pagina: "fotovoltaico.html", x: 40, y: 38,
    titolo: "Impianti fotovoltaici", cat: "Energia dal tetto",
    testo: "Pannelli solari per produrre la corrente che usi in casa e ridurre la bolletta.",
    servizio: "Fotovoltaico" },
  { id: "solare", tab: "Solare termico", foto: "solare", pagina: "solare-termico.html", x: 45, y: 72,
    titolo: "Solare termico", cat: "Acqua calda dal sole",
    testo: "Collettori solari che scaldano l'acqua sanitaria e fanno lavorare meno la caldaia.",
    servizio: "Solare termico" },
  { id: "sicurezza", tab: "Sicurezza", foto: "sicurezza", pagina: "allarme-videosorveglianza.html", x: 40, y: 50,
    titolo: "Allarme e videosorveglianza", cat: "Sicurezza",
    testo: "Sistemi antintrusione e telecamere per casa, negozio o ufficio, controllabili anche dallo smartphone.",
    servizio: "Allarme e videosorveglianza" },
  { id: "cancelli", tab: "Cancelli", foto: "cancelli", pagina: "cancelli-automatici.html", x: 30, y: 62,
    titolo: "Cancelli automatici", cat: "Accessi",
    testo: "Motorizzazione di cancelli scorrevoli e a battente, con telecomandi e sicurezze a norma.",
    servizio: "Cancello automatico" },
];

const fotoBox = $("esplora-foto");
if (fotoBox) {
  const punto = $("esplora-punto");
  const lista = $("esplora-lista");
  const tabBox = $("esplora-tab");
  let corrente = 0;

  SERVIZI.forEach((s, i) => {
    const img = document.createElement("img");
    img.src = `img/foto/${s.foto}.webp`;
    img.alt = s.titolo;
    img.loading = i === 0 ? "eager" : "lazy";
    fotoBox.appendChild(img);

    const li = document.createElement("li");
    const b1 = document.createElement("button");
    b1.textContent = s.titolo;
    b1.addEventListener("click", () => mostra(i));
    li.appendChild(b1);
    lista.appendChild(li);

    const b2 = document.createElement("button");
    b2.textContent = s.tab;
    b2.setAttribute("role", "tab");
    b2.addEventListener("click", () => mostra(i));
    tabBox.appendChild(b2);
  });

  function mostra(i) {
    corrente = (i + SERVIZI.length) % SERVIZI.length;
    const s = SERVIZI[corrente];
    fotoBox.querySelectorAll("img").forEach((img, k) => img.classList.toggle("attiva", k === corrente));
    lista.querySelectorAll("button").forEach((b, k) => b.setAttribute("aria-current", k === corrente));
    tabBox.querySelectorAll("button").forEach((b, k) => {
      b.setAttribute("aria-selected", k === corrente);
      // scorre solo la barra delle schede, non la pagina
      if (k === corrente) tabBox.scrollLeft = b.offsetLeft - (tabBox.clientWidth - b.offsetWidth) / 2;
    });
    punto.style.left = s.x + "%";
    punto.style.top = s.y + "%";
    $("esplora-titolo").textContent = s.titolo;
    $("esplora-cat").textContent = s.cat;
    $("esplora-testo").textContent = s.testo;
    $("esplora-link").href = s.pagina;
    $("esplora-link").textContent = "Scopri di più su " + s.titolo.toLowerCase();
    $("esplora-cta").dataset.servizio = s.servizio;
  }
  $("esplora-prec").addEventListener("click", () => mostra(corrente - 1));
  $("esplora-succ").addEventListener("click", () => mostra(corrente + 1));
  $("esplora-cta").addEventListener("click", (e) => { modulo.servizio.value = e.currentTarget.dataset.servizio; });
  mostra(0);

  // Gli archi aprono l'esploratore sul servizio giusto
  document.querySelectorAll("[data-vai]").forEach((a) =>
    a.addEventListener("click", () => mostra(SERVIZI.findIndex((s) => s.id === a.dataset.vai)))
  );
}

// ===== Modulo di contatto (solo home) =====
if (modulo) {
  // Arrivando da una pagina servizio (index.html?servizio=...) il servizio è già scelto
  const daPagina = new URLSearchParams(location.search).get("servizio");
  if (daPagina && [...modulo.servizio.options].some((o) => o.value === daPagina)) {
    modulo.servizio.value = daPagina;
  }

  document.querySelectorAll(".offerta [data-servizio]").forEach((btn) =>
    btn.addEventListener("click", () => { modulo.servizio.value = btn.dataset.servizio; })
  );

  const errore = $("errore");
  modulo.addEventListener("submit", (e) => {
    e.preventDefault();
    const via = e.submitter ? e.submitter.dataset.via : "whatsapp";
    const nome = modulo.nome.value.trim();
    const telefono = modulo.telefono.value.trim();
    const messaggio = modulo.messaggio.value.trim();

    const mancanti = [];
    if (!nome) mancanti.push("nome e cognome");
    if (!telefono) mancanti.push("telefono");
    if (!messaggio) mancanti.push("descrizione del lavoro");
    if (mancanti.length) { errore.textContent = "Manca: " + mancanti.join(", ") + "."; return; }
    if (!modulo.privacy.checked) { errore.textContent = "Spunta il consenso all'uso dei dati per inviare la richiesta."; return; }
    errore.textContent = "";

    const testo = `Richiesta dal sito\n\nNome: ${nome}\nTelefono: ${telefono}\nServizio: ${modulo.servizio.value}\n\n${messaggio}`;
    if (via === "email") {
      const oggetto = `Richiesta preventivo: ${modulo.servizio.value}`;
      window.location.href = `mailto:${EMAIL}?subject=${encodeURIComponent(oggetto)}&body=${encodeURIComponent(testo)}`;
    } else {
      window.open(`https://wa.me/${TELEFONO_WA}?text=${encodeURIComponent(testo)}`, "_blank", "noopener");
    }
  });
}
