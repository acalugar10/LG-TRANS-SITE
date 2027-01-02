# This file creates the 6 pages of the website.
# Edit the text here, then run:  python3 build.py
#
# How it is organised:
#   1. Company details     (phone numbers, email, address links)
#   2. Menu
#   3. Building blocks     (pieces of HTML used on more than one page)
#   4. The pages           (home, services, about, gallery, contact, join the team)


# ============================================================
# 1. Company details
# ============================================================

MAIN_PHONE = "+40 757 104 373"          # as shown on the page
MAIN_PHONE_LINK = "+40757104373"        # as dialled when clicked
SECOND_PHONE = "+40 786 315 663"
SECOND_PHONE_LINK = "+40786315663"
OFFICE_EMAIL = "office@lgtrans.ro"
GOOGLE_MAPS_LINK = "https://www.google.com/maps/place/LG+Trans/@46.5309819,23.7784964,17z/data=!3m1!4b1!4m6!3m5!1s0x474968d9fb2b2a09:0xefb7c021ce2208b!8m2!3d46.5309819!4d23.7810713!16s%2Fg%2F1hdzcqmk9"
MAP_PIN_POSITION = "46.5309819,23.7810713"   # latitude,longitude of the pin on the contact page
HEAD_OFFICE_ADDRESS = "407430 Moldovenești"

# Second address, shown next to the one above. TO CONFIRM: which one is correct.
# Leave SECOND_ADDRESS empty ("") to hide it everywhere.
SECOND_ADDRESS = "Str. Clujului 97, 401180 Turda"
SECOND_ADDRESS_MAPS_LINK = "https://www.google.com/maps/search/?api=1&query=Str.+Clujului+97,+401180+Turda"

# Where the quote requests go. TO CONFIRM: the right email and WhatsApp number.
QUOTE_EMAIL = "office@lgtrans.ro"
# For example "+40 700 000 000". While it is empty, every WhatsApp button is hidden.
WHATSAPP_NUMBER = ""

# Join the team page: where the applications go, and the phone of the HR office.
APPLICATION_EMAIL = "office@lgtrans.ro"
HR_PHONE = "+40 264 313 343"

# Facts we still need. While a setting is empty, that part of the site stays hidden.
# How many electric trucks the company owns, for example "2" (home page).
ELECTRIC_TRUCKS_OWNED = ""
# "Ce transportăm" on the services page, for example ["Ciment", "Făină"].
GOODS_TRANSPORTED = []
# "Flota noastră" on the services page, for example ["60 m³"] and ["Mercedes-Benz"].
SILO_SIZES = []
TRUCK_BRANDS = []
# Open jobs on the join the team page. Any detail left as "" is not shown. One job looks like this:
#   {"title": "...", "requirements": "...", "schedule": "...", "pay": "..."},
OPEN_JOBS = [
]

IMAGE_FOLDER = "assets/img/"
QUOTE_FORM_LINK = "contact.html#cere-oferta"

# The RO/EN switch stays hidden until the English pages exist.
ENGLISH_PAGES_READY = False


# Shown on the home page (names) and on the about page (scans).
# (image file, certificate name, what the standard is about)
CERTIFICATES = [
    ("cert2.jpg", "ISO 9001", "Managementul calității"),
    ("cert1.jpg", "ISO 14001:2015", "Managementul mediului"),
    ("cert3.jpg", "GMP+ B4", "Transportul furajelor"),
]


# ============================================================
# 2. Menu
# ============================================================

# (link, text shown in the menu)
MENU_ITEMS = [
    ("index.html", "Acasă"),
    ("servicii.html", "Servicii"),
    ("despre.html", "Despre noi"),
    ("AlaturateEchipei.html", "Alătură-te echipei!"),
    ("galerie.html", "Galerie"),
    ("contact.html", "Contact"),
]

# The drop-down list under "Despre noi"
ABOUT_SUBMENU_ITEMS = [
    ("despre.html#cine-suntem", "Cine Suntem"),
    ("despre.html#echipa", "Echipa Noastră"),
    ("despre.html#certificate", "Certificate"),
]


# ============================================================
# 3. Building blocks
# ============================================================

def build_menu(current_file_name):
    """Returns the menu links, highlighting the page we are on."""
    menu_html = ""
    for link, text in MENU_ITEMS:
        current_page_attributes = ""
        if link == current_file_name:
            current_page_attributes = ' class="is-current-page" aria-current="page"'

        item_html = f'<a href="{link}"{current_page_attributes}>{text}</a>'

        if link == "despre.html":
            submenu_links = ""
            for submenu_link, submenu_text in ABOUT_SUBMENU_ITEMS:
                submenu_links += f'<a href="{submenu_link}">{submenu_text}</a>'
            item_html = f'<div class="has-submenu">{item_html}<div class="submenu">{submenu_links}</div></div>'

        menu_html += item_html
    return menu_html


def get_whatsapp_link():
    """The wa.me address, or "" when there is no number. wa.me wants only digits, with the country code."""
    digits = "".join(character for character in WHATSAPP_NUMBER if character.isdigit())
    if digits.startswith("00"):
        digits = digits[2:]
    elif digits.startswith("0"):
        digits = "4" + digits   # 07xx... is a Romanian number: 407xx...
    return f"https://wa.me/{digits}" if digits else ""


def build_form_field(name, label, label_in_message, error_text="", field_type="text", check="", is_wide=False, autocomplete="off"):
    """One field of a form. A field without an error text is optional.

    label_in_message is the name of the field in the email or WhatsApp text.
    check is an extra rule from main.js: "number", "phone", "phone-or-email" or "from-today".
    """
    is_optional = error_text == "" or check == "from-today"
    optional_html = " <span>(opțional)</span>" if is_optional else ""
    required_html = "" if is_optional else ' aria-required="true"'
    wide_class = " is-wide" if is_wide else ""
    attributes = (f'id="{name}" name="{name}" data-message-label="{label_in_message}" data-error="{error_text}" '
                  f'data-check="{check}" aria-describedby="{name}-error" autocomplete="{autocomplete}"{required_html}')

    if field_type == "textarea":
        input_html = f'<textarea {attributes} maxlength="500"></textarea>'
    else:
        keyboard = ' inputmode="decimal"' if check == "number" else ""
        input_html = f'<input type="{field_type}" {attributes} maxlength="100"{keyboard}>'

    return f'<div class="form-field{wide_class}"><label for="{name}">{label}{optional_html}</label>{input_html}<p class="field-error" id="{name}-error"></p></div>'


def build_message_form(fields_html, message_title, email_address):
    """A form that writes a message for the visitor to send by WhatsApp or email.

    The site has no server, so nothing is sent from here. main.js opens the app with the message ready.
    """
    whatsapp_link = get_whatsapp_link()
    whatsapp_button_html = ""
    whatsapp_result_html = ""
    email_button_class = "button"
    note_text = "Butonul deschide aplicația ta de email, cu mesajul gata scris."
    if whatsapp_link:
        whatsapp_button_html = '<button class="button button-whatsapp" type="submit" value="whatsapp">Trimite pe WhatsApp</button>'
        whatsapp_result_html = '<p data-result-for="whatsapp" hidden><b>Mai ai un pas:</b> apasă Trimite în WhatsApp. Până atunci, mesajul nu ajunge la noi.</p>'
        email_button_class = "button button-outline"
        note_text = "Butoanele deschid WhatsApp sau aplicația ta de email, cu mesajul gata scris."

    return f'''<form class="form-box message-form" novalidate data-message-title="{message_title}" data-email="{email_address}" data-whatsapp-link="{whatsapp_link}">
  <div class="form-fields">{fields_html}</div>
  <p class="form-note">{note_text} <b>Mesajul ajunge la noi doar după ce apeși Trimite acolo.</b></p>
  <div class="actions">{whatsapp_button_html}<button class="{email_button_class}" type="submit" value="email">Trimite pe email</button></div>
  <div role="status"><div class="form-result" hidden>
    {whatsapp_result_html}<p data-result-for="email" hidden><b>Mai ai un pas:</b> apasă Trimite în aplicația de email. Până atunci, mesajul nu ajunge la noi.</p>
    <p>Nu s-a deschis nimic? Copiază mesajul de mai jos și trimite-l la <a href="mailto:{email_address}"><b>{email_address}</b></a>.</p>
    <textarea class="form-message" aria-label="Mesajul pregătit" readonly></textarea>
    <button class="button button-outline copy-button" type="button" data-copied-text="Mesaj copiat">Copiază mesajul</button>
  </div></div>
  <noscript><p>Formularul are nevoie de JavaScript. Scrie-ne direct la {email_address}.</p></noscript>
</form>'''


def build_contact_boxes():
    """The clickable boxes with email, phones and addresses (contact and join the team pages)."""
    # (label, text shown, link)
    contact_details = [
        ("Email", OFFICE_EMAIL, f"mailto:{OFFICE_EMAIL}"),
        ("Telefon", MAIN_PHONE, f"tel:{MAIN_PHONE_LINK}"),
        ("Telefon", SECOND_PHONE, f"tel:{SECOND_PHONE_LINK}"),
        ("Adresă", HEAD_OFFICE_ADDRESS, GOOGLE_MAPS_LINK),
    ]
    if SECOND_ADDRESS:
        contact_details.append(("Adresă", SECOND_ADDRESS, SECOND_ADDRESS_MAPS_LINK))

    boxes_html = ""
    for label, shown_text, link in contact_details:
        boxes_html += f'<a class="fade-in" href="{link}"><small>{label}</small><strong>{shown_text}</strong></a>'
    return f'<div class="contact-boxes">{boxes_html}</div>'


def save_page(file_name, page_title, page_content):
    """Wraps the content with the header and footer, then writes the file."""
    menu_html = build_menu(file_name)

    language_switch_html = ""
    if ENGLISH_PAGES_READY:
        language_switch_html = '<span class="language-switch"><b>RO</b><a href="http://en.lgtrans.ro">EN</a></span>'

    body_class = ""
    whatsapp_corner_html = ""
    if get_whatsapp_link():
        body_class = ' class="has-whatsapp"'
        whatsapp_corner_html = f'<a class="whatsapp-corner" href="{get_whatsapp_link()}" target="_blank" rel="noopener">WhatsApp</a>'

    second_address_html = ""
    if SECOND_ADDRESS:
        second_address_html = f'<p>Adresă: <a href="{SECOND_ADDRESS_MAPS_LINK}" target="_blank" rel="noopener">{SECOND_ADDRESS}</a></p>'

    page_html = f"""<!DOCTYPE html>
<html lang="ro">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{page_title}</title>
<meta name="robots" content="noindex, nofollow">
<meta name="description" content="LG Trans – companie de transport silo din România, fondată în 2002. Transport rutier silo, curățare silo, service camioane și remorci.">
<link rel="icon" href="{IMAGE_FOLDER}logo.png">
<link href="https://fonts.googleapis.com/css2?family=Barlow:wght@400;500;600;700&display=swap" rel="stylesheet">
<link rel="stylesheet" href="assets/style.css">
<script>document.documentElement.classList.add('has-javascript')</script>
</head>
<body{body_class}>
<header class="site-header">
  <div class="top-bar"><a href="tel:{MAIN_PHONE_LINK}">{MAIN_PHONE}</a><a href="mailto:{OFFICE_EMAIL}">{OFFICE_EMAIL}</a></div>
  <div class="header-row">
  <a class="logo" href="index.html"><img src="{IMAGE_FOLDER}logo.png" alt="LG Trans"><span class="logo-text"><b>Silo</b> <span>Transport</span></span></a>
  <button class="menu-button" aria-label="Meniu" aria-expanded="false"><span></span><span></span><span></span></button>
  <nav class="main-menu">{menu_html}{language_switch_html}</nav>
  <a class="button header-button" href="{QUOTE_FORM_LINK}">Cere ofertă</a>
  </div>
</header>
<main>
{page_content}
</main>
<section class="contact-banner fade-in">
  <div><p class="section-label">Contact direct</p><h2>Vrei să afli mai multe?</h2></div>
  <a class="button" href="tel:{MAIN_PHONE_LINK}">Sună: {MAIN_PHONE}</a>
</section>
<footer class="site-footer">
  <div class="footer-columns">
    <div><img src="{IMAGE_FOLDER}logo.png" alt="LG Trans" class="footer-logo"><p>Transport silo din 2002.</p></div>
    <div><h3>Contact</h3>
      <p>Email: <a href="mailto:{OFFICE_EMAIL}">{OFFICE_EMAIL}</a></p>
      <p>Telefon: <a href="tel:{MAIN_PHONE_LINK}">{MAIN_PHONE}</a></p>
      <p>Telefon: <a href="tel:{SECOND_PHONE_LINK}">{SECOND_PHONE}</a></p>
      <p>Adresă: <a href="{GOOGLE_MAPS_LINK}" target="_blank" rel="noopener">{HEAD_OFFICE_ADDRESS}</a></p>{second_address_html}
      <p><a href="https://www.facebook.com/LG-Trans-171861509527927" target="_blank" rel="noopener">Facebook ↗</a></p>
    </div>
    <div><h3>Date Companie</h3>
      <p>LG TRANS SRL</p><p>CUI: 14871250</p><p>Nr. Reg. Com.: J12/1704/2002</p><p>Sediu Social: {HEAD_OFFICE_ADDRESS}</p>
    </div>
  </div>
  <p class="copyright">© LG Trans SRL</p>
</footer>
{whatsapp_corner_html}
<div class="photo-viewer" role="dialog" aria-modal="true" aria-label="Imagine mărită" hidden>
  <button class="photo-viewer-close" aria-label="Închide">✕</button><button class="photo-viewer-previous" aria-label="Anterioara">‹</button>
  <img alt=""><button class="photo-viewer-next" aria-label="Următoarea">›</button><span class="photo-viewer-counter"></span>
</div>
<script src="assets/main.js"></script>
</body>
</html>
"""
    with open(file_name, "w", encoding="utf-8") as page_file:
        page_file.write(page_html)


def build_page_banner(title, subtitle, photo_file):
    """The large photo with a title at the top of the inner pages."""
    return f'''<section class="page-banner" style="--banner-photo:url('img/{photo_file}')"><p class="section-label">LG Trans</p><h1>{title}</h1><p>{subtitle}</p></section>'''


def build_section_heading(small_label, title):
    """A small red label with a bigger title under it."""
    return f'<div class="section-heading fade-in"><p class="section-label">{small_label}</p><h2>{title}</h2></div>'


def build_key_figures():
    """The row of big numbers (used on the home and about pages)."""
    # (number, sign after the number, description)
    key_figures = [
        (106, "", "ansambluri silo în flotă"),
        (300, "+", "angajați"),
        (700000, "+", "tone transportate anual"),
        (20, "+", "ani de experiență"),
    ]
    figures_html = ""
    for number, sign, description in key_figures:
        figures_html += f'<div><strong><span data-count="{number}">{number}</span>{sign}</strong><small>{description}</small></div>'
    return f'<div class="stats fade-in">{figures_html}</div>'


# ============================================================
# 4a. Home page (Acasă)
# ============================================================

def build_slideshow():
    """The big changing photo at the top of the home page."""
    # (photo, which part stays visible when the photo is cut to fit: 0% = left, 100% = right)
    slide_photos = [("g5.jpg", "45%"), ("g7.jpg", "88%"), ("g12.jpg", "50%"), ("g16.jpg", "35%")]

    slides_html = ""
    dots_html = ""
    for position, (photo_file, visible_part) in enumerate(slide_photos):
        is_first = position == 0
        slide_classes = "slide is-current" if is_first else "slide"
        dot_classes = " class=is-current" if is_first else ""
        slides_html += f'<div class="{slide_classes}" style="background-image:url({IMAGE_FOLDER}{photo_file});background-position:{visible_part} 60%"></div>'
        dots_html += f'<button aria-label="Imaginea {position + 1}"{dot_classes}></button>'

    return f'''<section class="hero"><div class="slides">{slides_html}</div>
  <div class="hero-content">
    <h1>Transport silo în România și Europa</h1>
    <p class="hero-slogan">Dacă vrei SILO (Aici vei găsi)!</p>
    <p>Suntem una dintre cele mai mari companii de transport silo din România, cu peste 20 de ani de experiență.</p>
    <div class="actions"><a class="button" href="{QUOTE_FORM_LINK}">Cere ofertă</a><a class="button button-outline" href="servicii.html">Vezi serviciile</a></div>
  </div>
  <div class="slide-dots">{dots_html}</div></section>'''


def build_service_cards():
    """The three service boxes on the home page."""
    # (photo, title, description, section name on the services page)
    services = [
        ("g6.jpg", "Transport rutier Silo",
         "Transportul silo este nucleul companiei noastre și activăm de peste 20 de ani.",
         "transport"),
        ("silo.jpg", "Curățare Silo",
         "Fiecare încărcătură este precedată de un proces de curățare care reprezintă o etapă fundamentală pentru o livrare calitativă.",
         "curatare"),
        ("service.jpg", "Service pentru camioane și remorci",
         "Atât pentru flota noastră cât și pentru părți terțe, împreună cu o echipă competentă asigurăm o întreținere corespunzătoare.",
         "service"),
    ]
    cards_html = ""
    for photo_file, title, description, section_name in services:
        cards_html += f'''<article class="service-card fade-in"><div class="card-photo"><img src="{IMAGE_FOLDER}{photo_file}" alt="{title}" loading="lazy"></div>
  <h3><a href="servicii.html#{section_name}">{title}</a></h3><p>{description}</p><a class="card-link" href="{QUOTE_FORM_LINK}">Cere ofertă →</a></article>'''
    return f'<div class="service-cards">{cards_html}</div>'


def build_electric_trucks_section():
    """The dark section about the electric truck test."""
    article_link = "https://turdanews.net/lg-trans-turda-este-prima-companie-din-romania-care-testeaza-in-conditii-reale-un-camion-electric-produs-de-mercedes-benz-trucks/"

    trucks_owned_html = ""
    if ELECTRIC_TRUCKS_OWNED:
        trucks_owned_html = f"<p><b>Camioane electrice în flota noastră: {ELECTRIC_TRUCKS_OWNED}</b></p>"

    return f'''<section class="section electric-trucks" id="camioane-electrice"><div class="two-columns">
  <div class="fade-in"><p class="section-label">Camioane electrice</p><h2>Camionul electric eActros&nbsp;600, testat de LG Trans</h2>
    <p>În decembrie 2024, LG Trans a fost anunțată drept prima companie din România care testează camionul electric Mercedes-Benz eActros 600 în condiții reale de transport.</p>{trucks_owned_html}
    <a class="button button-outline" href="{article_link}" target="_blank" rel="noopener">Citește în Turda News ↗</a></div>
  <dl class="electric-facts fade-in">
    <div><dt>Camion testat</dt><dd>Mercedes-Benz eActros 600</dd></div>
    <div><dt>Anunțat în</dt><dd>Decembrie 2024</dd></div>
    <div><dt>Test</dt><dd>În condiții reale de transport</dd></div>
  </dl></div></section>'''


def build_certificate_links():
    """The certificate names on the home page. They lead to the scans on the about page."""
    links_html = ""
    for image_file, certificate_name, subject in CERTIFICATES:
        links_html += f'<a class="fade-in" href="despre.html#certificate"><strong>{certificate_name}</strong><span>{subject}</span><span class="card-link">Vezi certificatul →</span></a>'
    return f'<div class="certificate-links">{links_html}</div>'


def build_company_values():
    """The three boxes: trust, professionalism, respect."""
    company_values = [
        ("Încredere", "Activând din 2002, în tot acest timp am ajuns să fim printre cei mai buni la ceea ce facem și să dezvoltăm o echipă formată din profesioniști. Serviciile noastre sunt printre cele mai rapide și mai sigure."),
        ("Profesionalism", "Suntem serioși în ceea ce facem, iar certificatele de specializare a fiecăruia arată că ne place să tratăm munca cu seriozitate și implicare maximă."),
        ("Respect", "Punem accent pe respect, atât în echipă cât și în exterior. Clienții noștri sunt eroii noștri, astfel că ne străduim să le oferim cea mai bună experiență de care au avut parte lucrând cu noi."),
    ]
    values_html = ""
    for title, description in company_values:
        values_html += f'<article class="fade-in"><h3>{title}</h3><p>{description}</p></article>'
    return f'<div class="values">{values_html}</div>'


def build_client_logos():
    # The logo files are client1.png, client2.png, ... in this same order.
    client_names = ["Ciech", "Lafarge Holcim", "Agrana", "Agrifirm", "MOL", "BorsodChem"]
    logos_html = ""
    for logo_number, client_name in enumerate(client_names, start=1):
        logos_html += f'<li><img src="{IMAGE_FOLDER}client{logo_number}.png" alt="{client_name}"></li>'
    return f'<ul class="logo-grid fade-in">{logos_html}</ul>'


def build_press_logos():
    # (logo file, publication name, link to the article)
    press_articles = [
        ("press24.png", "Tranzit / Trafic Media", "https://traficmedia.ro/o-oportunitate-fructificata-cu-succes/"),
        ("press26.png", "HotNews", "https://economie.hotnews.ro/stiri-companii-23488709-campioni-business-clubul-antreprenorilor-care-doresc-schimbe-viitorul-5-firme-fost-premiate-cluj.htm"),
        ("press25.png", "RoadStars", "https://roadstars.mercedes-benz-trucks.com/ro_RO/magazine/2018/august/lg-trans-the-largest-romanian-silo-transport-company.html"),
        ("press27.png", "Turda News", "https://turdanews.net/care-sunt-cei-mai-mari-angajatori-din-turda-si-campia-turzii-afla-acum-topul-local/"),
    ]
    logos_html = ""
    for logo_file, publication_name, article_link in press_articles:
        logos_html += f'<li><a href="{article_link}" target="_blank" rel="noopener"><img src="{IMAGE_FOLDER}{logo_file}" alt="{publication_name}"></a></li>'
    return f'<ul class="logo-grid press-logos fade-in">{logos_html}</ul>'


def build_home_page():
    page_content = build_slideshow() + build_key_figures() + f'''
<section class="section" id="ce-facem">{build_section_heading("Cu ce ne ocupăm", "Serviciile noastre")}{build_service_cards()}</section>
{build_electric_trucks_section()}
<section class="section two-columns">
  <div class="photo-collage fade-in"><img src="{IMAGE_FOLDER}g11.jpg" alt="Camion LG Trans acoperit de zăpadă" loading="lazy"><img src="{IMAGE_FOLDER}g14.jpg" alt="Flota LG Trans" loading="lazy"></div>
  <div class="fade-in"><p class="section-label">Despre LG Trans</p><h2>Experți cu renume</h2>
    <p>LG Trans are o echipă de peste <b>300 de angajați</b> și are un număr de peste <b>100 de camioane</b> care circulă atât la nivel național, cât și internațional.</p>
    <a class="button" href="despre.html">Vezi mai multe</a></div>
</section>
<section class="section">{build_section_heading("Calitate", "Certificatele noastre")}{build_certificate_links()}</section>
<section class="section">{build_section_heading("Parteneri", "Clienții noștri")}{build_client_logos()}</section>
<section class="section">{build_section_heading("Valorile noastre", "Ce ne recomandă")}
  {build_company_values()}
</section>
<section class="section">{build_section_heading("În presă", "Povestea noastră a fost spusă și de")}
  {build_press_logos()}
</section>
<section class="section"><details class="public-notice fade-in"><summary>Anunț public de mediu – SC LG TRANS SRL</summary>
<p>SC LG TRANS SRL anunță publicul interesat asupra depunerii solicitării de emitere a acordului de mediu pentru proiectul „Elaborarea documentației în vederea obținerii autorizație de construire pentru parc fotovoltaic al locului de consum și producere prosumator – Parc logistic + CEF PA = 2MWp+IS PI =2.09MW” propus a fi amplasat în comuna Moldovenești, localitatea Bădeni, FN, identificat prin CF nr. 55471, 55368, 57263, 57264 Moldovenești, județul Cluj. Informațiile privind proiectul propus pot fi consultate la sediul din Cluj-Napoca, str. Calea Dorobanților, nr. 99 și la SC LG TRANS SRL cu sediul în sat Bădeni, Com. Moldovenești, str. Canton, nr. I 51, jud. Cluj, în zilele de luni–joi între orele 09:00–14:00. Observațiile publicului se primesc zilnic la sediul DJM Cluj, din mun. Cluj-Napoca, str. Calea Dorobanților, nr. 99, jud. Cluj.</p></details></section>'''
    save_page("index.html", "LG Trans – Transport silo în România și Europa", page_content)


# ============================================================
# 4b. Services page (Servicii)
# ============================================================

def build_fact_list(title, facts):
    """A small title with a list under it, or nothing when the list is empty."""
    if not facts:
        return ""
    items_html = "".join(f"<li>{fact}</li>" for fact in facts)
    return f'<div class="fact-list fade-in">{title}<ul>{items_html}</ul></div>'


def build_goods_section():
    """"Ce transportăm". Hidden while GOODS_TRANSPORTED is empty."""
    if not GOODS_TRANSPORTED:
        return ""
    return f'<section class="section" id="marfuri">{build_section_heading("Mărfuri", "Ce transportăm")}{build_fact_list("", GOODS_TRANSPORTED)}</section>'


def build_fleet_section():
    """"Flota noastră". Hidden while both SILO_SIZES and TRUCK_BRANDS are empty."""
    if not SILO_SIZES and not TRUCK_BRANDS:
        return ""
    lists_html = build_fact_list("<h3>Capacitate silo</h3>", SILO_SIZES) + build_fact_list("<h3>Mărci de camioane</h3>", TRUCK_BRANDS)
    return f'<section class="section" id="flota">{build_section_heading("Camioane și silozuri", "Flota noastră")}<div class="fact-columns">{lists_html}</div></section>'


def build_how_we_work_section():
    """"Cum lucrăm": four short steps."""
    steps = [
        ("Ne trimiți cererea", "Completezi formularul sau ne suni."),
        ("Îți răspundem cu o ofertă", "O pregătim pe baza detaliilor din cererea ta."),
        ("Planificăm transportul", "Stabilim împreună încărcarea și descărcarea."),
        ("Livrăm marfa", "O ducem la destinația stabilită."),
    ]
    steps_html = ""
    for title, description in steps:
        steps_html += f'<li class="fade-in"><h3>{title}</h3><p>{description}</p></li>'
    return f'''<section class="section" id="cum-lucram">{build_section_heading("De la cerere la livrare", "Cum lucrăm")}
  <ol class="steps">{steps_html}</ol><a class="button" href="{QUOTE_FORM_LINK}">Cere ofertă</a></section>'''


def build_services_page():
    truck_service_text = "Atât pentru flota noastră, cât și pentru părți terțe, prin intermediul unei echipe formate din oameni competenți asigurăm o mentenanță corespunzătoare. O echipă de mecanici este pusă la dispoziție 24h pentru situațiile de urgență care pot apărea. De asemenea, realizăm servicii complexe de mecanică pentru părți terțe, conform certificatelor tehnice de care dispunem, acordate de Registrul Auto Român."

    # (section name, photo, title, list of paragraphs)
    services = [
        ("transport", "g2.jpg", "Transport Rutier Silo", [
            "Transportul silo-vrac este nucleul afacerii noastre și activăm în acest domeniu de peste 20 de ani. Cu flota noastră modernă reușim să îndeplinim toate nevoile de transport ale clienților noștri respectabili din întreaga Europă.",
            "Transportul silo-vrac este cel mai modern și eficient mod de a transporta produse uscate în cantități mari, într-un mod curat, rapid și lipsit de contaminări. Operarea unei remorci silo este un proces complex și este realizat doar de un personal calificat.",
        ]),
        ("curatare", "silo.jpg", "Curățare silo", [
            "Fiecare încărcătură este precedată de un proces de curățare care reprezintă o etapă fundamentală pentru o livrare calitativă.",
        ]),
        ("service", "service.jpg", "Service pentru camioane și remorci", [
            truck_service_text,
        ]),
    ]

    page_content = build_page_banner(
        "Servicii",
        "Livrăm calitate în zonele noastre de lucru, <b>naționale</b> și <b>internaționale</b>. Vezi cu ce te putem ajuta mai jos.",
        "g13.jpg",
    )

    for service_number, (section_name, photo_file, title, paragraphs) in enumerate(services, start=1):
        # Every second service has the photo on the right instead of the left.
        section_classes = "section two-columns"
        if service_number % 2 == 0:
            section_classes += " reversed"

        paragraphs_html = ""
        for paragraph in paragraphs:
            paragraphs_html += f"<p>{paragraph}</p>"

        # The quote form is about transport. For cleaning and truck service, visitors call.
        if section_name == "transport":
            button_html = f'<a class="button" href="{QUOTE_FORM_LINK}">Cere ofertă</a>'
        else:
            button_html = f'<a class="button" href="tel:{MAIN_PHONE_LINK}">Sună: {MAIN_PHONE}</a>'

        page_content += f'''<section class="{section_classes}" id="{section_name}">
  <div class="photo-frame fade-in"><img src="{IMAGE_FOLDER}{photo_file}" alt="{title}" loading="lazy"></div>
  <div class="fade-in"><p class="section-label">Serviciul {service_number}</p><h2>{title}</h2>{paragraphs_html}{button_html}</div></section>'''

    page_content += build_goods_section() + build_fleet_section() + build_how_we_work_section()
    save_page("servicii.html", "Servicii – LG Trans", page_content)


# ============================================================
# 4c. About page (Despre noi)
# ============================================================

# One entry for each person. Leave "" where there is no information.
TEAM_MEMBERS = [
    {"name": "Teodor Călugăr", "role": "Fondator și CEO", "phone": "+40 744 688 238",
     "email": "teodor.calugar@lgtrans.ro", "languages": "Engleză, Română", "photo": "team-teodor.jpg"},
    {"name": "Cosmin Jac", "role": "Dispecer Național Silo", "phone": "+40 754 069 452",
     "email": OFFICE_EMAIL, "languages": "Română", "photo": "team-cosmin.jpg"},
    {"name": "Similia Bandura", "role": "Resurse Umane", "phone": HR_PHONE,
     "email": OFFICE_EMAIL, "languages": "Engleză, Română", "photo": ""},
    {"name": "Andrea Cocis", "role": "Contabilitate și Salarizare", "phone": "",
     "email": "", "languages": "", "photo": ""},
    {"name": "Nicu Bandura", "role": "Manager de vânzări", "phone": "+40 757 104 373",
     "email": OFFICE_EMAIL, "languages": "Engleză, Maghiară", "photo": "team-nicu.jpg"},
    {"name": "Daniel Chetan", "role": "Manager de achiziții", "phone": "+40 757 104 379",
     "email": "aprovizionare@lgtrans.ro", "languages": "Engleză, Română", "photo": "team-daniel.jpg"},
    {"name": "Alexandru Nemeth", "role": "Dispecer Național Silo", "phone": "+40 756 134 868",
     "email": OFFICE_EMAIL, "languages": "Maghiară, Română", "photo": ""},
    {"name": "Ioana Jac", "role": "Secretariat", "phone": "+40 264 313 343",
     "email": OFFICE_EMAIL, "languages": "Română", "photo": ""},
    {"name": "Bria Vasile", "role": "Dispecer Internațional Silo & ISO", "phone": "+40 786 806 888",
     "email": OFFICE_EMAIL, "languages": "Engleză, Maghiară", "photo": "team-bria.jpg"},
    {"name": "Raluca Călugăr", "role": "CFO", "phone": "+40 744 340 897",
     "email": "raluca.calugar@lgtrans.ro", "languages": "Engleză, Română", "photo": "team-raluca.jpg"},
    {"name": "Claudiu Cociș", "role": "Facturare și Contabilitate", "phone": "+40 264 313 343",
     "email": "contabilitate@lgtrans.ro", "languages": "Engleză", "photo": ""},
    {"name": "Ovidiu Popa", "role": "Dispecer Național & Bulgaria Silo", "phone": "+40 786 315 725",
     "email": OFFICE_EMAIL, "languages": "Română, Engleză", "photo": ""},
]


def build_team_member(person):
    """One person's card."""
    name = person["name"]

    if person["photo"]:
        photo_html = f'<img class="member-photo" src="{IMAGE_FOLDER}{person["photo"]}" alt="{name}" loading="lazy">'
    else:
        # No photo: show the initials instead.
        initials = ""
        for word in name.split()[:2]:
            initials += word[0]
        photo_html = f'<span class="member-photo" aria-hidden="true">{initials}</span>'

    details_html = ""
    if person["phone"]:
        phone_link = person["phone"].replace(" ", "")
        details_html += f'<a href="tel:{phone_link}">{person["phone"]}</a>'
    if person["email"]:
        details_html += f'<a href="mailto:{person["email"]}">{person["email"]}</a>'
    if person["languages"]:
        details_html += f'<small>{person["languages"]}</small>'

    return f'<article class="team-member fade-in">{photo_html}<h3>{name}</h3><p>{person["role"]}</p>{details_html}</article>'


def build_certificates():
    certificates_html = ""
    for image_file, certificate_name, subject in CERTIFICATES:
        # "data-photo-viewer" makes the image open full screen when clicked.
        certificates_html += f'<a class="fade-in" href="{IMAGE_FOLDER}{image_file}" data-photo-viewer><img src="{IMAGE_FOLDER}{image_file}" alt="Certificat {certificate_name}" loading="lazy"><span>{certificate_name}</span></a>'
    return f'<div class="certificates">{certificates_html}</div>'


def build_about_page():
    team_html = ""
    for person in TEAM_MEMBERS:
        team_html += build_team_member(person)

    banner_html = build_page_banner(
        "Despre noi",
        "Din 2002, de la un singur camion la una dintre cele mai mari flote silo din România.",
        "g14.jpg",
    )

    page_content = banner_html + f'''
<section class="section two-columns" id="cine-suntem">
  <div class="fade-in"><p class="section-label">Povestea noastră</p><h2>Cine Suntem</h2>
  <p>LG Trans SRL este una dintre cele mai mari companii de transport silo din România. Aceasta a fost fondată în anul 2002 de către Teodor Călugăr, proprietarul firmei, dispunând la început doar de un camion, dar printr-o investiție constantă, actuala flotă a reușit să fie formată din 106 ansambluri complet echipate pentru transportul de silo.</p>
  <p>O echipă formată din personal competent de șoferi și dispeceri reușesc, anual, să transporte peste 700.000 tone de mărfuri.</p>
  <p>De-a lungul anilor am acumulat suficientă experiență pentru a asigura un nivel calitativ de servicii pe piața europeană.</p></div>
  <div class="photo-frame fade-in"><img src="{IMAGE_FOLDER}g16.jpg" alt="Flota și echipa LG Trans" loading="lazy"></div>
</section>{build_key_figures()}
<section class="section" id="echipa">{build_section_heading("Oamenii", "Echipa noastră")}<div class="team-grid">{team_html}</div></section>
<section class="section" id="certificate">{build_section_heading("Calitate", "Certificate")}
  <p class="intro-text fade-in">De-a lungul timpului, LG Trans a obținut mai multe certificate. Suntem mândri să vă spunem că am implementat și menținem un sistem de management al calității și că suntem certificați în domeniul transportului silo. Toate acestea oferă un grad mai mare de credibilitate și vă asigură că echipa LG Trans este una profesionistă!</p>
  {build_certificates()}</section>'''
    save_page("despre.html", "Despre noi – LG Trans", page_content)


# ============================================================
# 4d. Gallery page (Galerie)
# ============================================================

# To add a photo, put it in assets/img/ and add its file name here.
GALLERY_PHOTOS = [
    "g1.jpg", "g2.jpg", "g3.jpeg", "g4.jpg", "g5.jpg", "g6.jpg",
    "g7.jpg", "g8.jpg", "g9.jpeg", "g10.jpg", "g11.jpg", "g12.jpg",
    "g13.jpg", "g14.jpg", "g15.jpg", "g16.jpg", "g17.jpg", "g18.jpg",
]


def build_gallery_page():
    photos_html = ""
    for photo_number, photo_file in enumerate(GALLERY_PHOTOS, start=1):
        photos_html += f'<a class="fade-in" href="{IMAGE_FOLDER}{photo_file}" data-photo-viewer><img src="{IMAGE_FOLDER}{photo_file}" alt="Flota LG Trans, fotografia {photo_number}" loading="lazy"></a>'

    banner_html = build_page_banner("Galerie", "Flota noastră, pe drumurile din România și Europa.", "g7.jpg")
    page_content = banner_html + f'<section class="section"><div class="gallery">{photos_html}</div></section>'
    save_page("galerie.html", "Galerie – LG Trans", page_content)


# ============================================================
# 4e. Contact page
# ============================================================

def build_quote_form():
    """The "Cere ofertă" form."""
    fields_html = "".join([
        build_form_field("de-unde", "De unde pleacă marfa", "De la", "Scrie localitatea și țara de plecare."),
        build_form_field("unde", "Unde ajunge marfa", "Până la", "Scrie localitatea și țara de sosire."),
        build_form_field("marfa", "Tipul mărfii", "Marfă", "Scrie ce marfă vrei să transporți."),
        build_form_field("tone", "Cantitatea, în tone", "Cantitate (tone)", "Scrie cantitatea în cifre, de exemplu 24.", check="number"),
        build_form_field("data", "Data dorită", "Data dorită", "Alege ziua de azi sau una viitoare.", field_type="date", check="from-today"),
        build_form_field("firma", "Firma", "Firmă", autocomplete="organization"),
        build_form_field("nume", "Numele tău", "Nume", "Scrie numele tău.", autocomplete="name"),
        build_form_field("contact", "Telefon sau email", "Telefon sau email", "Scrie un număr de telefon sau un email corect.", check="phone-or-email"),
        build_form_field("mesaj", "Mesaj", "Mesaj", field_type="textarea", is_wide=True),
    ])
    return build_message_form(fields_html, "Cerere de ofertă – transport silo", QUOTE_EMAIL)


def build_contact_page():
    banner_html = build_page_banner("Contact", "Scrie-ne sau sună-ne. Îți răspundem cu drag.", "g9.jpeg")
    page_content = banner_html + f'''<section class="section" id="cere-oferta">{build_section_heading("Transport silo", "Cere ofertă")}
  <p class="intro-text">Spune-ne ce ai de transportat. Pentru curățare silo sau service, sună-ne la <a class="text-link" href="tel:{MAIN_PHONE_LINK}">{MAIN_PHONE}</a>.</p>
  {build_quote_form()}</section>
<section class="section">{build_section_heading("LG Trans", "Date de contact")}{build_contact_boxes()}
  <div class="map fade-in"><iframe title="Harta sediului LG Trans" loading="lazy" src="https://www.google.com/maps?q={MAP_PIN_POSITION}&z=16&output=embed"></iframe></div>
  <p class="centered"><a class="button button-outline" href="{GOOGLE_MAPS_LINK}" target="_blank" rel="noopener">Deschide în Google Maps</a></p></section>'''
    save_page("contact.html", "Contact – LG Trans", page_content)


# ============================================================
# 4f. Join the team page (Alătură-te echipei)
# ============================================================

def build_open_jobs_section():
    """The open jobs. Hidden while OPEN_JOBS is empty."""
    if not OPEN_JOBS:
        return ""
    jobs_html = ""
    for job in OPEN_JOBS:
        details_html = ""
        for label, key in [("Cerințe", "requirements"), ("Program", "schedule"), ("Salariu", "pay")]:
            if job.get(key):
                details_html += f"<div><dt>{label}</dt><dd>{job[key]}</dd></div>"
        jobs_html += f'<article class="job fade-in"><h3>{job["title"]}</h3><dl>{details_html}</dl><a class="text-link" href="#aplica">Completează formularul</a></article>'
    return f'<section class="section" id="posturi">{build_section_heading("Locuri de muncă", "Posturi deschise")}<div class="jobs">{jobs_html}</div></section>'


def build_application_form():
    """The application form. It works like the quote form."""
    fields_html = "".join([
        build_form_field("nume", "Numele tău", "Nume", "Scrie numele tău.", autocomplete="name"),
        build_form_field("telefon", "Telefon", "Telefon", "Scrie un număr de telefon corect.", field_type="tel", check="phone", autocomplete="tel"),
        build_form_field("rol", "Rolul care te interesează", "Rol", "Scrie ce rol te interesează, de exemplu șofer."),
        build_form_field("permis", "Categoriile permisului auto", "Permis auto, categorii"),
        build_form_field("experienta", "Experiența ta", "Experiență", "Scrie pe scurt ce experiență ai. Dacă nu ai, scrie „fără experiență”.", field_type="textarea", is_wide=True),
        build_form_field("mesaj", "Mesaj", "Mesaj", field_type="textarea", is_wide=True),
    ])
    return build_message_form(fields_html, "Candidatură – LG Trans", APPLICATION_EMAIL)


def build_careers_page():
    banner_html = build_page_banner(
        "Alătură-te echipei!",
        "Peste 300 de oameni lucrează la LG Trans.",
        "g9.jpeg",
    )
    hr_phone_link = HR_PHONE.replace(" ", "")
    page_content = banner_html + f'''<section class="section two-columns">
  <div class="fade-in"><p class="section-label">Echipa LG Trans</p><h2>Oamenii din spatele transporturilor</h2>
    <p>Am pornit în 2002 cu un singur camion. Astăzi, șoferii, dispecerii, mecanicii și colegii din birou au grijă ca marfa să ajungă la destinație, în România și în Europa.</p>
    <div class="actions"><a class="button" href="#aplica">Completează formularul</a><a class="button button-outline" href="despre.html#echipa">Vezi echipa</a></div></div>
  <div class="photo-frame fade-in"><img src="{IMAGE_FOLDER}g16.jpg" alt="Flota și echipa LG Trans" loading="lazy"></div>
</section>
{build_open_jobs_section()}<section class="section" id="aplica">{build_section_heading("Formular", "Spune-ne despre tine")}
  <p class="intro-text">Scrie-ne ce rol te interesează și ce experiență ai. Dacă ai întrebări, sună la Resurse Umane: <a class="text-link" href="tel:{hr_phone_link}">{HR_PHONE}</a>.</p>
  {build_application_form()}</section>
<section class="section">{build_section_heading("LG Trans", "Date de contact")}{build_contact_boxes()}</section>'''
    save_page("AlaturateEchipei.html", "Alătură-te echipei – LG Trans", page_content)


# Create all the pages
build_home_page()
build_services_page()
build_about_page()
build_gallery_page()
build_contact_page()
build_careers_page()
