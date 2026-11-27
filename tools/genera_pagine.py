#!/usr/bin/env python3
"""Genera le pagine dei servizi e la pagina privacy di IB Impianti.

Uso (dalla cartella del sito):
    python3 tools/genera_pagine.py

Lo script crea anche: il blocco SEO della home (tra <!--SEO--> e <!--/SEO-->
in index.html), sitemap.xml, robots.txt e 404.html.

Da completare quando il cliente le conferma:
- CITTA: es. "Catania". Compare in titoli, testi, indirizzo e dati per Google.
- SITO:  l'indirizzo definitivo del sito, senza "/" finale
         (es. "https://www.ibimpianti.it" quando ci sara' un dominio).
Poi rilancia lo script.
"""
import datetime
import json
from html import escape
from pathlib import Path
from urllib.parse import quote

CITTA = ""  # da completare quando il cliente la conferma
SITO = "https://rikyzoooo.github.io/IB-impianti-"
NOME = "IB Impianti di Angelo Ibara"

RADICE = Path(__file__).resolve().parent.parent
TEL = "347 744 6410"
TEL_LINK = "tel:+393477446410"
WA = "393477446410"
EMAIL = "ib.impianti23@gmail.com"
INDIRIZZO = "Via Edmondo De Amicis, 22"


def a_citta(prefisso=" a "):
    return f"{prefisso}{CITTA}" if CITTA else ""


SERVIZI = [
    {
        "file": "impianti-elettrici.html", "id": "elettrico", "colore": "rame", "foto": "elettrico",
        "alt": "Elettricista che lavora su un contatore", 
        "nome": "Impianti elettrici", "breve": "Elettrico",
        "sottotitolo": "Impianti nuovi, rifacimenti, quadri e manutenzione per case, negozi e uffici.",
        "intro": "Dal singolo punto luce al rifacimento completo: realizziamo impianti elettrici sicuri e a norma, "
                 "e li seguiamo anche dopo con manutenzione e riparazioni.",
        "cosa": [
            ("Impianti nuovi", "Per abitazioni, negozi e uffici, progettati sulle tue esigenze."),
            ("Rifacimento e adeguamento", "Mettiamo a norma gli impianti vecchi o non più sicuri."),
            ("Quadri elettrici e protezioni", "Quadri, interruttori differenziali (salvavita) e magnetotermici."),
            ("Luci e prese", "Nuovi punti luce, prese e illuminazione per interni ed esterni."),
            ("Guasti e riparazioni", "Ricerca del guasto e intervento per riportare tutto in funzione."),
            ("Manutenzione", "Controlli periodici per evitare problemi e sprechi."),
        ],
        "faq": [
            ("Il mio impianto è vecchio: va rifatto tutto?",
             "Non sempre. Dopo un sopralluogo ti diciamo cosa si può adeguare e cosa conviene rifare, con un preventivo gratuito."),
            ("Rilasciate la dichiarazione di conformità?",
             "Sì. A fine lavori rilasciamo la dichiarazione di conformità prevista dalla legge (DM 37/2008)."),
            ("Intervenite anche per guasti?",
             "Sì, ci occupiamo anche di riparazioni. Chiama o scrivi su WhatsApp descrivendo il problema."),
        ],
        "servizio": "Impianto elettrico",
    },
    {
        "file": "idraulica-riscaldamento.html", "id": "idraulico", "colore": "acqua", "foto": "idraulico",
        "alt": "Tubazioni e contatore su un muro di mattoni", 
        "nome": "Idraulica e riscaldamento", "breve": "Idraulico",
        "sottotitolo": "Impianti idrici, scarichi, caldaie, radiatori e riscaldamento a pavimento.",
        "intro": "Realizziamo e manteniamo gli impianti che portano acqua e calore in casa: dal bagno nuovo "
                 "alla sostituzione della caldaia.",
        "cosa": [
            ("Impianti idrico-sanitari", "Tubazioni per acqua calda e fredda in bagni e cucine."),
            ("Scarichi", "Realizzazione e rifacimento degli scarichi."),
            ("Caldaie", "Installazione e sostituzione di caldaie ad alta efficienza."),
            ("Radiatori", "Installazione e sostituzione di termosifoni."),
            ("Riscaldamento a pavimento", "Impianti radianti per un calore uniforme in tutta la casa."),
            ("Perdite e manutenzione", "Ricerca e riparazione delle perdite, controlli periodici."),
        ],
        "faq": [
            ("Quanto costa sostituire la caldaia?",
             "Abbiamo un'offerta con caldaia e installazione a € 1.300 + IVA al 10%. Per il tuo caso ti facciamo un preventivo gratuito."),
            ("Realizzate l'impianto per un bagno nuovo?",
             "Sì, realizziamo l'impianto idrico e gli scarichi per bagni e cucine, nuovi o da ristrutturare."),
            ("Fate anche manutenzione?",
             "Sì, ci occupiamo di manutenzione e riparazioni degli impianti idraulici e di riscaldamento."),
        ],
        "offerta": "caldaia",
        "servizio": "Impianto idraulico e riscaldamento",
    },
    {
        "file": "climatizzazione.html", "id": "clima", "colore": "acqua", "foto": "clima",
        "alt": "Termostato a parete per il controllo della temperatura", 
        "nome": "Climatizzazione", "breve": "Clima",
        "sottotitolo": "Climatizzatori e pompe di calore con installazione certificata F-GAS.",
        "intro": "Fresco d'estate e caldo d'inverno con un solo impianto. Installiamo climatizzatori con "
                 "certificazione F-GAS e restiamo il tuo riferimento per manutenzione e assistenza.",
        "cosa": [
            ("Climatizzatori mono e multisplit", "Una o più unità interne, anche in più stanze."),
            ("Pompe di calore", "Per raffrescare e riscaldare con consumi ridotti."),
            ("Installazione certificata F-GAS", "Come previsto per gli impianti con gas refrigeranti."),
            ("Manutenzione e pulizia", "Filtri puliti e impianto efficiente più a lungo."),
            ("Riparazioni", "Controllo e intervento quando il climatizzatore non funziona bene."),
            ("Assistenza dopo la vendita", "Ti seguiamo anche dopo l'installazione."),
        ],
        "faq": [
            ("Cosa vuol dire certificazione F-GAS?",
             "È la certificazione obbligatoria per chi installa e mantiene impianti che contengono gas refrigeranti, come i climatizzatori."),
            ("Il climatizzatore riscalda anche?",
             "Sì, i climatizzatori a pompa di calore raffrescano d'estate e riscaldano d'inverno."),
            ("Quanto costa?",
             "Climatizzatore e installazione partono da € 400 IVA inclusa. Il prezzo finale dipende dal modello e dal tipo di installazione."),
        ],
        "offerta": "clima",
        "servizio": "Climatizzazione",
    },
    {
        "file": "fotovoltaico.html", "id": "fotovoltaico", "colore": "arancio", "foto": "fotovoltaico",
        "alt": "Installatore che monta pannelli fotovoltaici sul tetto", 
        "nome": "Impianti fotovoltaici", "breve": "Fotovoltaico",
        "sottotitolo": "Pannelli solari per produrre la corrente che usi in casa o nella tua attività.",
        "intro": "Un impianto fotovoltaico trasforma il sole in corrente elettrica e riduce la bolletta. "
                 "Lo dimensioniamo sui tuoi consumi e sul tuo tetto.",
        "cosa": [
            ("Sopralluogo e dimensionamento", "Valutiamo tetto, orientamento e consumi."),
            ("Pannelli e inverter", "Installazione completa dell'impianto."),
            ("Batterie di accumulo", "Per usare di sera l'energia prodotta di giorno."),
            ("Collegamento all'impianto di casa", "Integrazione con il tuo impianto elettrico."),
            ("Manutenzione", "Controlli per mantenere l'impianto efficiente nel tempo."),
        ],
        "faq": [
            ("Quanti pannelli mi servono?",
             "Dipende dai consumi e dallo spazio sul tetto. Con il sopralluogo valutiamo l'impianto giusto per te."),
            ("Posso aggiungere la batteria in un secondo momento?",
             "In molti casi sì. Ne parliamo durante il sopralluogo, in base all'impianto."),
            ("Ci sono incentivi?",
             "Le agevolazioni cambiano nel tempo: chiedici le informazioni aggiornate quando richiedi il preventivo."),
        ],
        "servizio": "Fotovoltaico",
    },
    {
        "file": "solare-termico.html", "id": "solare", "colore": "arancio", "foto": "solare",
        "alt": "Pannelli solari su un tetto al tramonto", 
        "nome": "Solare termico", "breve": "Solare termico",
        "sottotitolo": "Collettori solari che scaldano l'acqua sanitaria con il sole.",
        "intro": "Il solare termico usa il sole per scaldare l'acqua di casa e fa lavorare meno la caldaia.",
        "cosa": [
            ("Collettori solari", "Installati sul tetto o in terrazza."),
            ("Bollitori di accumulo", "Per avere acqua calda quando serve."),
            ("Collegamento con la caldaia", "La caldaia interviene solo quando il sole non basta."),
            ("Manutenzione", "Controlli periodici dell'impianto."),
        ],
        "faq": [
            ("Che differenza c'è tra solare termico e fotovoltaico?",
             "Il fotovoltaico produce corrente elettrica, il solare termico scalda l'acqua. Si possono installare anche entrambi."),
            ("Funziona anche d'inverno?",
             "Rende di più nei mesi caldi. D'inverno aiuta la caldaia, che fa il resto."),
        ],
        "servizio": "Solare termico",
    },
    {
        "file": "allarme-videosorveglianza.html", "id": "sicurezza", "colore": "lamiera", "foto": "sicurezza",
        "alt": "Telecamere di videosorveglianza", 
        "nome": "Allarme e videosorveglianza", "breve": "Sicurezza",
        "sottotitolo": "Sistemi antintrusione e telecamere per casa, negozio e ufficio.",
        "intro": "Proteggi casa e attività con un allarme e telecamere installati su misura, "
                 "controllabili anche dallo smartphone.",
        "cosa": [
            ("Allarmi antintrusione", "Centrale, sirene e tastiere."),
            ("Sensori", "Per porte, finestre e ambienti interni."),
            ("Telecamere", "Interne ed esterne, giorno e notte."),
            ("Controllo dallo smartphone", "Vedi le telecamere e gestisci l'allarme anche quando sei fuori."),
            ("Manutenzione", "Verifiche periodiche del sistema."),
        ],
        "faq": [
            ("Posso vedere le telecamere dal telefono?",
             "Sì, installiamo sistemi che si consultano dallo smartphone."),
            ("Fate impianti anche per negozi e uffici?",
             "Sì, per abitazioni, negozi e uffici."),
        ],
        "servizio": "Allarme e videosorveglianza",
    },
    {
        "file": "cancelli-automatici.html", "id": "cancelli", "colore": "grafite", "foto": "cancelli",
        "alt": "Ingresso di una villa moderna", 
        "nome": "Cancelli automatici", "breve": "Cancelli",
        "sottotitolo": "Motorizzazione di cancelli scorrevoli e a battente.",
        "intro": "Apri il cancello senza scendere dall'auto. Motorizziamo cancelli nuovi ed esistenti, "
                 "con le sicurezze previste.",
        "cosa": [
            ("Cancelli scorrevoli", "Motori per cancelli a scorrimento laterale."),
            ("Cancelli a battente", "Motori per cancelli a una o due ante."),
            ("Telecomandi", "Programmazione di telecomandi nuovi o aggiuntivi."),
            ("Fotocellule e lampeggianti", "Le sicurezze per un uso tranquillo."),
            ("Manutenzione e riparazioni", "Quando il cancello si blocca o è rumoroso."),
        ],
        "faq": [
            ("Si può motorizzare il cancello che ho già?",
             "Spesso sì. Durante il sopralluogo valutiamo cancello e pilastri."),
            ("Riparate anche cancelli installati da altri?",
             "Sì, chiamaci e descrivici il problema."),
        ],
        "servizio": "Cancello automatico",
    },
]

FAQ_COMUNE = ("Il preventivo è gratuito?", "Sì, il preventivo è gratuito e senza impegno.")

OFFERTE = {
    "caldaia": {
        "classe": "offerta--caldo", "titolo": "Caldaia<br>installata", "prezzo": "€ 1.300",
        "nota": "+ IVA al 10%, installazione inclusa",
        "punti": ["Alta efficienza energetica", "Acqua calda sempre disponibile", "Riscaldamento sicuro e affidabile"],
        "servizio": "Offerta caldaia",
    },
    "clima": {
        "classe": "offerta--freddo", "titolo": "Clima<br>installato", "prezzo": "<small>da</small> € 400",
        "nota": "IVA inclusa, installazione inclusa",
        "punti": ["Raffresca d'estate, riscalda d'inverno", "Installazione certificata F-GAS", "Assistenza dopo la vendita"],
        "servizio": "Offerta climatizzatore",
    },
}

WA_ICON = ('<svg viewBox="0 0 24 24" width="28" height="28" aria-hidden="true"><path fill="currentColor" d="M17.5 14.4c-.3-.1-1.8-.9-2-1-.3-.1-.5-.1-.7.1-.2.3-.8 1-.9 1.2-.2.2-.3.2-.6.1-.3-.1-1.3-.5-2.4-1.5-.9-.8-1.5-1.8-1.7-2.1-.2-.3 0-.5.1-.6l.4-.5c.1-.2.2-.3.3-.5.1-.2 0-.4 0-.5l-.9-2.2c-.2-.6-.5-.5-.7-.5h-.6c-.2 0-.5.1-.8.4-.3.3-1 1-1 2.5s1.1 2.9 1.2 3.1c.1.2 2.1 3.2 5.1 4.5.7.3 1.3.5 1.7.6.7.2 1.4.2 1.9.1.6-.1 1.8-.7 2-1.4.2-.7.2-1.3.2-1.4-.1-.1-.3-.2-.6-.3zM12 21.8c-1.8 0-3.5-.5-5-1.4l-.4-.2-3.7 1 1-3.6-.2-.4C2.7 15.6 2.2 13.8 2.2 12 2.2 6.6 6.6 2.2 12 2.2S21.8 6.6 21.8 12 17.4 21.8 12 21.8zM12 0C5.4 0 0 5.4 0 12c0 2.1.6 4.2 1.6 6L0 24l6.2-1.6c1.8 1 3.8 1.5 5.8 1.5 6.6 0 12-5.4 12-12S18.6 0 12 0z"/></svg>')


def url(percorso=""):
    return f"{SITO}/{percorso}"


def json_ld(*oggetti):
    return "\n".join(
        '  <script type="application/ld+json">\n'
        + json.dumps(o, ensure_ascii=False, indent=2).replace("</", "<\\/")
        + "\n  </script>" for o in oggetti
    )


def meta_seo(titolo, descrizione, immagine, percorso, dati=(), indicizza=True):
    """Tag per Google e per le anteprime sui social/WhatsApp."""
    return f"""  <title>{escape(titolo)}</title>
  <meta name="description" content="{escape(descrizione)}">
  <meta name="robots" content="{'index, follow' if indicizza else 'noindex'}">
  <link rel="canonical" href="{url(percorso)}">
  <meta name="theme-color" content="#24272c">
  <meta property="og:type" content="website">
  <meta property="og:locale" content="it_IT">
  <meta property="og:site_name" content="{NOME}">
  <meta property="og:title" content="{escape(titolo)}">
  <meta property="og:description" content="{escape(descrizione)}">
  <meta property="og:url" content="{url(percorso)}">
  <meta property="og:image" content="{url(immagine)}">
  <meta name="twitter:card" content="summary_large_image">
  <link rel="icon" type="image/png" sizes="32x32" href="img/favicon-32.png">
  <link rel="apple-touch-icon" href="img/apple-touch-icon.png">
{json_ld(*dati) if dati else ""}"""


def testa(titolo, descrizione, immagine, percorso, dati=(), indicizza=True, base=""):
    return f"""<!doctype html>
<html lang="it">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
{base}{meta_seo(titolo, descrizione, immagine, percorso, dati, indicizza)}
  <link rel="preload" as="font" type="font/woff2" href="fonts/archivo.woff2" crossorigin>
  <link rel="stylesheet" href="css/style.css?v=8">
</head>
<body class="sottopagina">

<a class="skip" href="#contenuto">Vai al contenuto</a>

<header class="testata" id="testata">
  <div class="testata__in">
    <a href="index.html" class="testata__logo"><img src="img/logo-small.webp" alt="IB Impianti di Angelo Ibara, torna alla home" width="466" height="166"></a>
    <nav class="menu" id="menu" aria-label="Menu principale">
      <a href="index.html#servizi">Servizi</a>
      <a href="index.html#esplora">Esplora</a>
      <a href="index.html#offerte">Offerte</a>
      <a href="index.html#come-lavoriamo">Come lavoriamo</a>
      <a href="index.html#contatti" class="menu__solo-mobile">Contatti</a>
    </nav>
    <div class="testata__dx">
      <a class="testata__tel" href="{TEL_LINK}">{TEL}</a>
      <a class="btn btn--bordo" href="index.html#contatti">Contattaci</a>
      <button class="menu-btn" aria-expanded="false" aria-controls="menu" aria-label="Apri il menu"><span></span><span></span></button>
    </div>
  </div>
</header>
"""


def azienda():
    """Scheda dell'azienda per Google (schema.org LocalBusiness)."""
    indirizzo = {"@type": "PostalAddress", "streetAddress": INDIRIZZO, "addressCountry": "IT"}
    if CITTA:
        indirizzo["addressLocality"] = CITTA
    dati = {
        "@context": "https://schema.org",
        "@type": ["Electrician", "Plumber", "HVACBusiness"],
        "@id": url("#azienda"),
        "name": NOME,
        "url": url(),
        "logo": url("img/logo.png"),
        "image": url("img/foto/casa-sera.webp"),
        "description": "Installazione e manutenzione di impianti elettrici, idraulici, riscaldamento, "
                       "climatizzazione, fotovoltaico, solare termico, allarmi, videosorveglianza e cancelli automatici.",
        "telephone": "+39 347 744 6410",
        "email": EMAIL,
        "address": indirizzo,
        "vatID": "IT06087770878",
        "founder": {"@type": "Person", "name": "Angelo Ibara"},
        "paymentAccepted": "Carte di credito e debito, Bancomat, PayPal, pagamento rateale",
        "currenciesAccepted": "EUR",
        "hasOfferCatalog": {
            "@type": "OfferCatalog",
            "name": "Servizi",
            "itemListElement": [
                {"@type": "Offer", "itemOffered": {"@type": "Service", "name": s["nome"], "url": url(s["file"])}}
                for s in SERVIZI
            ],
        },
        "makesOffer": [
            {"@type": "Offer", "name": "Caldaia con installazione inclusa", "url": url("idraulica-riscaldamento.html"),
             "priceSpecification": {"@type": "PriceSpecification", "price": "1300", "priceCurrency": "EUR",
                                    "valueAddedTaxIncluded": False}},
            {"@type": "Offer", "name": "Climatizzatore con installazione inclusa", "url": url("climatizzazione.html"),
             "priceSpecification": {"@type": "PriceSpecification", "minPrice": "400", "priceCurrency": "EUR",
                                    "valueAddedTaxIncluded": True}},
        ],
    }
    if CITTA:
        dati["areaServed"] = CITTA
    return dati


def briciole_dati(*voci):
    return {
        "@context": "https://schema.org",
        "@type": "BreadcrumbList",
        "itemListElement": [
            {"@type": "ListItem", "position": i + 1, "name": n, "item": url(p)} for i, (n, p) in enumerate(voci)
        ],
    }


def piede():
    voci = "\n".join(f'        <li><a href="{s["file"]}">{escape(s["nome"])}</a></li>' for s in SERVIZI)
    return f"""
<footer class="piede">
  <div class="piede__in">
    <div class="piede__marchio">
      <img src="img/logo-small.webp" alt="IB Impianti di Angelo Ibara" width="233" height="83" loading="lazy">
      <p>Installazione e manutenzione di impianti per casa, negozi e uffici.</p>
    </div>
    <div>
      <h4>Servizi</h4>
      <ul>
{voci}
      </ul>
    </div>
    <div>
      <h4>Contatti</h4>
      <ul>
        <li><a href="{TEL_LINK}">{TEL}</a></li>
        <li><a href="mailto:{EMAIL}">{EMAIL}</a></li>
        <li>{INDIRIZZO}{a_citta(", ")}</li>
      </ul>
    </div>
    <div>
      <h4>Pagamenti</h4>
      <ul>
        <li>Carte e bancomat (SumUp)</li>
        <li>PayPal</li>
        <li>Pagamento in 3 rate</li>
      </ul>
    </div>
  </div>
  <div class="piede__fondo">
    <p>© <span id="anno"></span> IB Impianti di Angelo Ibara. P.IVA 06087770878, codice univoco KRRH6B9.</p>
    <p><a href="privacy.html">Privacy</a></p>
    <p>Foto: Unsplash</p>
  </div>
</footer>

<a class="su" href="#top" aria-label="Torna su">
  <svg viewBox="0 0 24 24" width="20" height="20" aria-hidden="true"><path d="M12 19V5M5 12l7-7 7 7" fill="none" stroke="currentColor" stroke-width="2"/></svg>
</a>
<a class="wa-fisso" href="https://wa.me/{WA}?text=Ciao%20Angelo%2C%20vorrei%20un%20preventivo." target="_blank" rel="noopener" aria-label="Scrivi su WhatsApp">
  {WA_ICON}
</a>

<script src="js/main.js?v=9"></script>
</body>
</html>
"""


def blocco_offerta(chiave):
    o = OFFERTE[chiave]
    punti = "\n".join(f"        <li>{escape(p)}</li>" for p in o["punti"])
    return f"""
<section class="offerte offerte--singola">
  <article class="offerta {o['classe']}">
    <h2 class="titolo-xl">{o['titolo']}</h2>
    <div class="cartellino">
      <p class="cartellino__prezzo">{o['prezzo']}</p>
      <p class="cartellino__nota">{escape(o['nota'])}</p>
      <ul>
{punti}
      </ul>
      <a class="btn btn--bordo" href="index.html?servizio={o['servizio'].replace(' ', '+')}#contatti">Chiedi questa offerta</a>
    </div>
  </article>
</section>
"""


def pagina_servizio(s):
    titolo = f"{s['nome']}{a_citta()} | {NOME}"
    descr = f"{s['sottotitolo']} IB Impianti di Angelo Ibara{a_citta()}. Preventivo gratuito: {TEL}."
    wa_testo = f"Ciao Angelo, vorrei un preventivo per: {s['nome'].lower()}."
    wa = f"https://wa.me/{WA}?text={quote(wa_testo)}"
    modulo = f"index.html?servizio={s['servizio'].replace(' ', '+')}#contatti"

    cosa = "\n".join(
        f"      <li><h3>{escape(t)}</h3><p>{escape(d)}</p></li>" for t, d in s["cosa"]
    )
    faq = "\n".join(
        f"""      <details>
        <summary>{escape(q)}</summary>
        <p>{escape(r)}</p>
      </details>""" for q, r in s["faq"] + [FAQ_COMUNE]
    )
    altri = "\n".join(
        f'      <li><a href="{o["file"]}" data-imp="{o["id"]}"><img src="img/foto/{o["foto"]}-800.webp" alt="" loading="lazy" width="800" height="600"><span>{escape(o["nome"])}</span></a></li>'
        for o in SERVIZI if o is not s
    )
    offerta = blocco_offerta(s["offerta"]) if s.get("offerta") else ""

    dati = [
        {
            "@context": "https://schema.org",
            "@type": "Service",
            "name": s["nome"],
            "serviceType": s["nome"],
            "description": s["intro"],
            "url": url(s["file"]),
            "provider": {"@id": url("#azienda"), "@type": "LocalBusiness", "name": NOME, "telephone": "+39 347 744 6410"},
            **({"areaServed": CITTA} if CITTA else {}),
        },
        {
            "@context": "https://schema.org",
            "@type": "FAQPage",
            "mainEntity": [
                {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": r}}
                for q, r in s["faq"] + [FAQ_COMUNE]
            ],
        },
        briciole_dati(("Home", ""), (s["nome"], s["file"])),
    ]
    return testa(titolo, descr, f"img/foto/{s['foto']}.webp", s["file"], dati) + f"""
<main id="contenuto">

<section class="pagina-hero" id="top" data-colore="{s['colore']}">
  <img class="pagina-hero__foto" src="img/foto/{s['foto']}.webp" srcset="img/foto/{s['foto']}-800.webp 800w, img/foto/{s['foto']}.webp 1800w" sizes="100vw" alt="{escape(s['alt'])}" width="1800" height="1200" fetchpriority="high">
  <div class="pagina-hero__testo">
    <nav class="briciole" aria-label="Sei qui"><a href="index.html">Home</a> / <a href="index.html#servizi">Servizi</a> / <span aria-current="page">{escape(s['nome'])}</span></nav>
    <h1 class="titolo-xl">{escape(s['nome'])}{escape(a_citta())}</h1>
    <p>{escape(s['sottotitolo'])}</p>
    <div class="pagina-hero__azioni">
      <a class="btn btn--bordo btn--grande" href="{TEL_LINK}">Chiama {TEL}</a>
      <a class="btn btn--wa btn--grande" href="{wa}" target="_blank" rel="noopener">Scrivi su WhatsApp</a>
    </div>
  </div>
</section>

<section class="servizio" data-colore="{s['colore']}">
  <div class="servizio__in">
    <p class="servizio__intro">{escape(s['intro'])}</p>
    <div>
      <h2 class="servizio__titolo">Cosa facciamo</h2>
      <ul class="servizio__lista">
{cosa}
      </ul>
    </div>
  </div>
</section>
{offerta}
<section class="faq">
  <div class="faq__in">
    <h2 class="titolo-xl">Domande frequenti</h2>
    <div class="faq__lista">
{faq}
    </div>
  </div>
</section>

<section class="banda-cta" data-colore="{s['colore']}">
  <div class="banda-cta__in">
    <h2 class="titolo-xl">Chiedi un preventivo gratuito</h2>
    <a class="banda-cta__numero" href="{TEL_LINK}">{TEL}</a>
    <div class="banda-cta__azioni">
      <a class="btn btn--wa btn--grande" href="{wa}" target="_blank" rel="noopener">Scrivi su WhatsApp</a>
      <a class="btn btn--bordo btn--grande" href="{modulo}">Compila il modulo</a>
    </div>
  </div>
</section>

<section class="altri">
  <h2 class="titolo-xl">Altri servizi</h2>
  <ul class="altri__lista">
{altri}
  </ul>
</section>

</main>
""" + piede()


def pagina_privacy():
    return testa(f"Privacy | {NOME}",
                 f"Informativa sul trattamento dei dati personali del sito di {NOME}.",
                 "img/logo.png", "privacy.html",
                 [briciole_dati(("Home", ""), ("Privacy", "privacy.html"))]) + f"""
<main id="contenuto" class="legale">
  <div class="legale__in" id="top">
    <nav class="briciole briciole--scuro" aria-label="Sei qui"><a href="index.html">Home</a> / <span aria-current="page">Privacy</span></nav>
    <h1 class="titolo-xl">Informativa privacy</h1>
    <p class="legale__agg">Ultimo aggiornamento: novembre 2026</p>

    <h2>Chi tratta i tuoi dati</h2>
    <p>Il titolare del trattamento è IB Impianti di Angelo Ibara, {INDIRIZZO}{a_citta(", ")}, P.IVA 06087770878.
    Per qualsiasi domanda sui tuoi dati puoi scrivere a <a href="mailto:{EMAIL}">{EMAIL}</a> o chiamare il <a href="{TEL_LINK}">{TEL}</a>.</p>

    <h2>Quali dati raccogliamo</h2>
    <p>Il sito non salva dati personali. Il modulo di contatto non invia nulla ai nostri server: quando premi
    «Invia su WhatsApp» o «Invia per email» si apre la tua app con il messaggio già scritto, e sei tu a decidere se inviarlo.
    Se lo invii, riceviamo i dati che scegli di scriverci: di solito nome, numero di telefono e descrizione del lavoro.
    Lo stesso vale se ci chiami o ci scrivi direttamente.</p>

    <h2>Perché li usiamo</h2>
    <p>Usiamo i tuoi dati solo per risponderti, preparare il preventivo e, se ci affidi il lavoro, per svolgerlo e
    per gli adempimenti fiscali. La base giuridica è la richiesta che ci fai e l'eventuale contratto
    (art. 6, par. 1, lett. b del Regolamento UE 2016/679), oltre agli obblighi di legge (lett. c).</p>

    <h2>Per quanto tempo li conserviamo</h2>
    <p>Conserviamo i messaggi per il tempo necessario a rispondere e a gestire il lavoro. I documenti fiscali vengono
    conservati per il periodo previsto dalla legge.</p>

    <h2>Con chi li condividiamo</h2>
    <p>Non vendiamo né cediamo i tuoi dati. Possono essere trattati dai servizi che usi per contattarci (WhatsApp, il tuo
    fornitore di posta) secondo le loro condizioni, e dal nostro commercialista per gli adempimenti fiscali.</p>

    <h2>Cookie e servizi esterni</h2>
    <p>Il sito non usa cookie di profilazione né strumenti di statistica. Caratteri e immagini sono ospitati sul sito stesso.
    Il link all'indirizzo apre Google Maps, che ha una sua informativa.</p>

    <h2>I tuoi diritti</h2>
    <p>Puoi chiederci in qualsiasi momento di vedere, correggere o cancellare i tuoi dati, di limitarne l'uso o di
    opporti al trattamento (artt. 15-22 del Regolamento UE 2016/679). Se ritieni che i tuoi dati siano trattati in modo
    non corretto puoi presentare reclamo al Garante per la protezione dei dati personali (garanteprivacy.it).</p>
  </div>
</main>
""" + piede()


def blocco_seo_home():
    titolo = f"Elettricista, idraulico e clima{a_citta()} | IB Impianti"
    descr = (f"Impianti elettrici, idraulici, clima, fotovoltaico, allarmi e cancelli automatici{a_citta()}: "
             f"installazione e manutenzione. Preventivo gratuito: {TEL}.")
    sito = {"@context": "https://schema.org", "@type": "WebSite", "name": NOME, "url": url(), "inLanguage": "it-IT"}
    return meta_seo(titolo, descr, "img/foto/casa-sera.webp", "", [azienda(), sito])


def schede_home():
    """Le schede dei servizi che si impilano nella home."""
    righe = []
    for i, s in enumerate(SERVIZI):
        voci = "".join(f"<li>{escape(t)}</li>" for t, _ in s["cosa"][:3])
        righe.append(f"""    <li class="carta" id="servizio-{s['id']}" data-imp="{s['id']}" style="--i:{i}">
      <article class="carta__in">
        <img class="carta__foto" src="img/foto/{s['foto']}-800.webp" srcset="img/foto/{s['foto']}-800.webp 800w, img/foto/{s['foto']}.webp 1800w" sizes="(max-width: 680px) 100vw, 60vw" alt="{escape(s['alt'])}" loading="lazy" width="800" height="600">
        <div class="carta__testo">
          <p class="carta__num">{i + 1} di {len(SERVIZI)}</p>
          <h3>{escape(s['nome'])}</h3>
          <p class="carta__descr">{escape(s['sottotitolo'])}</p>
          <ul class="carta__voci">{voci}</ul>
          <div class="carta__azioni">
            <a class="btn btn--chiaro" href="{s['file']}">Scopri di più</a>
            <a class="carta__link" href="#contatti" data-servizio="{escape(s['servizio'])}">Chiedi un preventivo</a>
          </div>
        </div>
        <span class="carta__ombra" aria-hidden="true"></span>
      </article>
    </li>""")
    return "\n".join(righe)


def sostituisci(html, nome, contenuto):
    a = html.index(f"<!--{nome}-->") + len(f"<!--{nome}-->")
    b = html.index(f"<!--/{nome}-->")
    return html[:a] + "\n" + contenuto + "\n" + html[b:]


def aggiorna_home():
    p = RADICE / "index.html"
    html = p.read_text(encoding="utf-8")
    html = sostituisci(html, "SEO", blocco_seo_home() + "\n ")
    html = sostituisci(html, "PILA", schede_home())
    p.write_text(html, encoding="utf-8")
    print("aggiornata index.html (blocco SEO)")


def pagina_404():
    return testa(f"Pagina non trovata | {NOME}", "La pagina che cerchi non esiste.", "img/logo.png", "404.html",
                 indicizza=False, base=f'  <base href="{SITO}/">\n') + f"""
<main id="contenuto" class="legale">
  <div class="legale__in" id="top">
    <h1 class="titolo-xl">Pagina non trovata</h1>
    <p class="legale__agg">L'indirizzo che hai aperto non esiste o è stato spostato.</p>
    <p>Torna alla <a href="index.html">pagina iniziale</a>, scegli un servizio qui sotto oppure chiama il <a href="{TEL_LINK}">{TEL}</a>.</p>
    <ul>
""" + "\n".join(f'      <li><a href="{s["file"]}">{escape(s["nome"])}</a></li>' for s in SERVIZI) + """
    </ul>
  </div>
</main>
""" + piede()


def sitemap():
    oggi = datetime.date.today().isoformat()
    pagine = [("", "1.0")] + [(s["file"], "0.8") for s in SERVIZI] + [("privacy.html", "0.2")]
    righe = "\n".join(
        f"  <url><loc>{url(p)}</loc><lastmod>{oggi}</lastmod><priority>{pr}</priority></url>" for p, pr in pagine
    )
    return f"""<?xml version="1.0" encoding="UTF-8"?>
<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">
{righe}
</urlset>
"""


def main():
    aggiorna_home()
    (RADICE / "404.html").write_text(pagina_404(), encoding="utf-8")
    (RADICE / "sitemap.xml").write_text(sitemap(), encoding="utf-8")
    (RADICE / "robots.txt").write_text(f"User-agent: *\nAllow: /\nDisallow: /tools/\n\nSitemap: {url('sitemap.xml')}\n", encoding="utf-8")
    print("creati 404.html, sitemap.xml, robots.txt")
    for s in SERVIZI:
        (RADICE / s["file"]).write_text(pagina_servizio(s), encoding="utf-8")
        print("creata", s["file"])
    (RADICE / "privacy.html").write_text(pagina_privacy(), encoding="utf-8")
    print("creata privacy.html")


if __name__ == "__main__":
    main()
