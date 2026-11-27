// IB Impianti di Angelo Ibara
// Script comune a tutte le pagine: ogni parte si attiva solo se la pagina la contiene.
const TELEFONO_WA = "393477446410";
const EMAIL = "ib.impianti23@gmail.com";
const $ = (id) => document.getElementById(id);

// Ricaricando la pagina si riparte sempre dall'inizio: il browser non torna al punto
// in cui eri e ignora l'ultimo link interno toccato (es. "#esplora" nell'indirizzo).
// I link da un'altra pagina verso una sezione (es. "Compila il modulo") funzionano come prima.
if ("scrollRestoration" in history) history.scrollRestoration = "manual";
const navigazione = performance.getEntriesByType("navigation")[0];
if (navigazione && navigazione.type === "reload") {
  if (location.hash) history.replaceState(null, "", location.pathname + location.search);
  window.scrollTo(0, 0);
}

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

// ===== Modulo di contatto (solo home) =====
if (modulo) {
  // Arrivando da una pagina servizio (index.html?servizio=...) il servizio è già scelto
  const daPagina = new URLSearchParams(location.search).get("servizio");
  if (daPagina && [...modulo.servizio.options].some((o) => o.value === daPagina)) {
    modulo.servizio.value = daPagina;
  }

  document.querySelectorAll("[data-servizio]").forEach((btn) =>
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

// =====================================================
// Animazioni: parallax, comparsa allo scorrimento, contatori
// Si attivano solo se il visitatore non ha chiesto di ridurre il movimento.
// =====================================================
const movimentoRidotto = window.matchMedia("(prefers-reduced-motion: reduce)").matches;
{
  // Con "riduci movimento" attivo restano solo dissolvenze leggere, senza spostamenti
  document.documentElement.classList.add("anim");
  if (movimentoRidotto) document.documentElement.classList.add("anim-ridotta");

  // Barra di avanzamento
  const barra = document.createElement("div");
  barra.className = "progresso";
  document.body.appendChild(barra);

  // Elementi che compaiono scorrendo (con ritardo a cascata tra fratelli)
  const GRUPPI = [
    [".titolo-xl", "testo", false],
    [".arco", "arco", true],
    [".vetro__pannello", "zoom", false],
    [".servizio__intro", "sinistra", false],
    [".servizio__lista li", "su", true],
    [".servizio__titolo", "su", false],
    [".fasi li", "su", true],
    [".faq details", "su", true],
    [".altri__lista li", "su", true],
    [".cartellino", "destra", false],
    [".contatti__testo > p, .contatti__numero, .contatti__dati", "su", true],
    [".modulo", "destra", false],
    [".banda-cta__numero, .banda-cta__azioni", "su", true],
    [".pagina-hero__testo > p, .pagina-hero__azioni", "su", true],
    [".piede__in > *", "su", true],
    [".pila__testa p", "su", false],
    [".archi > .titolo-xl", "testo", false],
  ];
  const daOsservare = new Set();
  GRUPPI.forEach(([sel, tipo, cascata]) => {
    document.querySelectorAll(sel).forEach((el) => {
      if (el.dataset.anim) return;
      el.dataset.anim = tipo;
      if (cascata) {
        const fratelli = [...el.parentElement.children].filter((f) => f.matches(sel));
        el.style.setProperty("--d", Math.max(0, fratelli.indexOf(el)));
      }
      daOsservare.add(el);
    });
  });

  // Prezzi che contano fino al valore
  const formatta = (n) => n.toLocaleString("it-IT");
  const conta = (el) => {
    const nodo = [...el.childNodes].reverse().find((n) => n.nodeType === 3 && /\d/.test(n.textContent));
    if (!nodo) return;
    const originale = nodo.textContent;
    const fine = parseInt(originale.replace(/\D/g, ""), 10);
    const inizio = performance.now();
    const durata = 1400;
    const passo = (t) => {
      const p = Math.min(1, (t - inizio) / durata);
      const v = Math.round(fine * (1 - Math.pow(1 - p, 3)));
      nodo.textContent = originale.replace(/[\d.]+/, formatta(v));
      if (p < 1) requestAnimationFrame(passo); else nodo.textContent = originale;
    };
    requestAnimationFrame(passo);
  };
  document.querySelectorAll(".cartellino__prezzo").forEach((el) => daOsservare.add(el));

  // I titoli "svelati" sono invisibili finché non compaiono, quindi il browser
  // non li vedrebbe entrare: si osserva il loro contenitore.
  const perContenitore = new Map();
  const osservatore = new IntersectionObserver((voci) => {
    voci.forEach((v) => {
      if (!v.isIntersecting) return;
      const elementi = [v.target, ...(perContenitore.get(v.target) || [])];
      elementi.forEach((el) => {
        el.classList.add("vista");
        if (el.classList.contains("cartellino__prezzo") && !movimentoRidotto) conta(el);
      });
      osservatore.unobserve(v.target);
    });
  }, { threshold: 0.15, rootMargin: "0px 0px -8% 0px" });
  daOsservare.forEach((el) => {
    if (el.dataset.anim === "testo") {
      const c = el.parentElement;
      if (!perContenitore.has(c)) perContenitore.set(c, []);
      perContenitore.get(c).push(el);
      osservatore.observe(c);
    } else {
      osservatore.observe(el);
    }
  });

  // Parallax sulle foto grandi.
  // Se il browser sa legare le animazioni allo scorrimento lo fa il CSS (più fluido);
  // altrimenti lo calcola lo script, leggendo prima tutte le misure e poi scrivendo.
  const parallaxCSS = CSS.supports("animation-timeline: scroll()");
  const fotoParallax = movimentoRidotto ? [] : [...document.querySelectorAll(".hero__foto, .pagina-hero__foto, .vetro__foto, .contatti__foto")];
  fotoParallax.forEach((img) => img.setAttribute("data-parallax", ""));
  const fotoApertura = fotoParallax.filter((img) => img.matches(".hero__foto, .pagina-hero__foto"));
  const fotoSezioni = fotoParallax.filter((img) => !fotoApertura.includes(img));
  const heroTesto = document.querySelector(".hero__testo");

  const carte = [...document.querySelectorAll(".carta")];
  const interni = carte.map((c) => c.querySelector(".carta__in"));
  const ombre = carte.map((c) => c.querySelector(".carta__ombra"));

  let altezzaFinestra = window.innerHeight;
  let altezzaPagina = document.documentElement.scrollHeight;
  let ultimoY = window.scrollY;
  let inAttesa = false;

  const aggiorna = () => {
    inAttesa = false;
    const y = window.scrollY;
    const h = altezzaFinestra;

    if (!parallaxCSS) {
      // 1) letture
      const misure = fotoSezioni.map((img) => img.parentElement.getBoundingClientRect());
      // 2) scritture (solo proprietà che non ricalcolano la pagina)
      const totale = altezzaPagina - h;
      barra.style.scale = `${totale > 0 ? Math.min(1, y / totale) : 0} 1`;
      if (y < h * 1.2) {
        fotoApertura.forEach((img) => { img.style.translate = `0 ${(y * 0.3).toFixed(1)}px`; });
        if (heroTesto && !movimentoRidotto) {
          heroTesto.style.translate = `0 ${(y * 0.3).toFixed(1)}px`;
          heroTesto.style.opacity = Math.max(0, 1 - y / (h * 0.75)).toFixed(3);
        }
      }
      fotoSezioni.forEach((img, i) => {
        const r = misure[i];
        if (r.bottom < -100 || r.top > h + 100) return;
        const centro = r.top + r.height / 2 - h / 2;
        img.style.translate = `0 ${(-centro * 0.15).toFixed(1)}px`;
      });
    }

    // Schede dei servizi: quella coperta dalla successiva si rimpicciolisce e si scurisce
    if (carte.length && !movimentoRidotto) {
      const r = carte.map((c) => c.getBoundingClientRect());
      if (r[0].top < h && r[r.length - 1].bottom > 0) {
        carte.forEach((c, i) => {
          const succ = r[i + 1];
          const p = succ ? Math.min(1, Math.max(0, 1 - (succ.top - r[i].top) / r[i].height)) : 0;
          interni[i].style.scale = (1 - p * 0.07).toFixed(4);
          ombre[i].style.opacity = (p * 0.6).toFixed(3);
        });
      }
    }

    // Header: si nasconde scendendo, ricompare risalendo
    const menuAperto = menu.classList.contains("aperto");
    if (!menuAperto && y > 400 && y > ultimoY + 4) testata.classList.add("nascosta");
    else if (y < ultimoY - 4 || y <= 400) testata.classList.remove("nascosta");
    ultimoY = y;
  };
  window.addEventListener("scroll", () => {
    if (!inAttesa) { inAttesa = true; requestAnimationFrame(aggiorna); }
  }, { passive: true });
  window.addEventListener("resize", () => {
    altezzaFinestra = window.innerHeight;
    altezzaPagina = document.documentElement.scrollHeight;
    aggiorna();
  });
  window.addEventListener("load", () => { altezzaPagina = document.documentElement.scrollHeight; });
  aggiorna();
}
