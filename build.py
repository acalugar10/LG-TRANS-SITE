# This file creates the 6 pages of the website, in Romanian and in English (the en/ folder).
# Edit the text here, then run:  python3 build.py
#
# Every text is written in both languages, next to each other:
#   say("Servicii", "Services")
# When you change one, change the other too. The layout is shared.
#
# How it is organised:
#   1. Company details     (phone numbers, email, address links)
#   2. Menu
#   3. Building blocks     (pieces of HTML used on more than one page)
#   4. The pages           (home, services, about, gallery, contact, join the team)
#   5. Create the pages    (once for each language)

import os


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
# "Ce transportăm" on the services page, each in both languages, for example [("Ciment", "Cement"), ("Făină", "Flour")].
GOODS_TRANSPORTED = []
# "Flota noastră" on the services page, for example ["60 m³"] and ["Mercedes-Benz"].
SILO_SIZES = []
TRUCK_BRANDS = []
# Open jobs on the join the team page. Any detail left as "" is not shown. One job looks like this,
# with each text in both languages, Romanian first:
#   {"title": ("...", "..."), "requirements": ("...", "..."), "schedule": ("...", "..."), "pay": ("...", "...")},
OPEN_JOBS = [
]

QUOTE_FORM_LINK = "contact.html#cere-oferta"

# Shown on the home page (names) and on the about page (scans).
# (image file, certificate name, what the standard is about in Romanian and English)
CERTIFICATES = [
    ("cert2.jpg", "ISO 9001", ("Managementul calității", "Quality management")),
    ("cert1.jpg", "ISO 14001:2015", ("Managementul mediului", "Environmental management")),
    ("cert3.jpg", "GMP+ B4", ("Transportul furajelor", "Feed transport")),
]


# ============================================================
# 2. Menu
# ============================================================

# (link, text shown in the menu in Romanian and English)
MENU_ITEMS = [
    ("index.html", ("Acasă", "Home")),
    ("servicii.html", ("Servicii", "Services")),
    ("despre.html", ("Despre noi", "About us")),
    ("AlaturateEchipei.html", ("Alătură-te echipei!", "Join the team")),
    ("galerie.html", ("Galerie", "Gallery")),
    ("contact.html", ("Contact", "Contact")),
]

# The drop-down list under "Despre noi"
ABOUT_SUBMENU_ITEMS = [
    ("despre.html#cine-suntem", ("Cine Suntem", "Who we are")),
    ("despre.html#echipa", ("Echipa Noastră", "Our team")),
    ("despre.html#certificate", ("Certificate", "Certificates")),
]


# ============================================================
# 3. Building blocks
# ============================================================

def say(romanian, english):
    """Returns the text in the language of the page being created (see part 5)."""
    return english if language == "en" else romanian


def say_setting(text):
    """Like say(), for a setting: a (Romanian, English) pair, or one text that is the same in both."""
    return text if isinstance(text, str) else say(*text)


def build_menu(current_file_name):
    """Returns the menu links, highlighting the page we are on."""
    menu_html = ""
    for link, text in MENU_ITEMS:
        current_page_attributes = ""
        if link == current_file_name:
            current_page_attributes = ' class="is-current-page" aria-current="page"'

        item_html = f'<a href="{link}"{current_page_attributes}>{say(*text)}</a>'

        if link == "despre.html":
            submenu_links = ""
            for submenu_link, submenu_text in ABOUT_SUBMENU_ITEMS:
                submenu_links += f'<a href="{submenu_link}">{say(*submenu_text)}</a>'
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
    optional_html = f' <span>({say("opțional", "optional")})</span>' if is_optional else ""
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
    note_text = say("Butonul deschide aplicația ta de email, cu mesajul gata scris.", "The button opens your email app with the message already written.")
    if whatsapp_link:
        whatsapp_button_html = f'<button class="button button-whatsapp" type="submit" value="whatsapp">{say("Trimite pe WhatsApp", "Send on WhatsApp")}</button>'
        whatsapp_result_html = f'<p data-result-for="whatsapp" hidden><b>{say("Mai ai un pas:", "One more step:")}</b> {say("apasă Trimite în WhatsApp. Până atunci, mesajul nu ajunge la noi.", "press Send in WhatsApp. Until then, the message does not reach us.")}</p>'
        email_button_class = "button button-outline"
        note_text = say("Butoanele deschid WhatsApp sau aplicația ta de email, cu mesajul gata scris.", "The buttons open WhatsApp or your email app with the message already written.")

    return f'''<form class="form-box message-form" novalidate data-message-title="{message_title}" data-email="{email_address}" data-whatsapp-link="{whatsapp_link}">
  <div class="form-fields">{fields_html}</div>
  <p class="form-note">{note_text} <b>{say("Mesajul ajunge la noi doar după ce apeși Trimite acolo.", "The message only reaches us after you press Send there.")}</b></p>
  <div class="actions">{whatsapp_button_html}<button class="{email_button_class}" type="submit" value="email">{say("Trimite pe email", "Send by email")}</button></div>
  <div role="status"><div class="form-result" hidden>
    {whatsapp_result_html}<p data-result-for="email" hidden><b>{say("Mai ai un pas:", "One more step:")}</b> {say("apasă Trimite în aplicația de email. Până atunci, mesajul nu ajunge la noi.", "press Send in your email app. Until then, the message does not reach us.")}</p>
    <p>{say("Nu s-a deschis nimic? Copiază mesajul de mai jos și trimite-l la", "Nothing opened? Copy the message below and send it to")} <a href="mailto:{email_address}"><b>{email_address}</b></a>.</p>
    <textarea class="form-message" aria-label="{say("Mesajul pregătit", "The prepared message")}" readonly></textarea>
    <button class="button button-outline copy-button" type="button" data-copied-text="{say("Mesaj copiat", "Message copied")}">{say("Copiază mesajul", "Copy the message")}</button>
  </div></div>
  <noscript><p>{say("Formularul are nevoie de JavaScript. Scrie-ne direct la", "The form needs JavaScript. Write to us directly at")} {email_address}.</p></noscript>
</form>'''


def build_contact_boxes():
    """The clickable boxes with email, phones and addresses (contact and join the team pages)."""
    # (label, text shown, link)
    contact_details = [
        ("Email", OFFICE_EMAIL, f"mailto:{OFFICE_EMAIL}"),
        (say("Telefon", "Phone"), MAIN_PHONE, f"tel:{MAIN_PHONE_LINK}"),
        (say("Telefon", "Phone"), SECOND_PHONE, f"tel:{SECOND_PHONE_LINK}"),
        (say("Adresă", "Address"), HEAD_OFFICE_ADDRESS, GOOGLE_MAPS_LINK),
    ]
    if SECOND_ADDRESS:
        contact_details.append((say("Adresă", "Address"), SECOND_ADDRESS, SECOND_ADDRESS_MAPS_LINK))

    boxes_html = ""
    for label, shown_text, link in contact_details:
        boxes_html += f'<a class="fade-in" href="{link}"><small>{label}</small><strong>{shown_text}</strong></a>'
    return f'<div class="contact-boxes">{boxes_html}</div>'


def save_page(file_name, page_title, page_content):
    """Wraps the content with the header and footer, then writes the file."""
    menu_html = build_menu(file_name)

    # The RO/EN switch opens the same page in the other language.
    if language == "en":
        language_links = f'<a href="../{file_name}" lang="ro" hreflang="ro" aria-label="Română">RO</a><b>EN</b>'
    else:
        language_links = f'<b>RO</b><a href="en/{file_name}" lang="en" hreflang="en" aria-label="English">EN</a>'
    language_switch_html = f'<span class="language-switch">{language_links}</span>'

    body_class = ""
    whatsapp_corner_html = ""
    if get_whatsapp_link():
        body_class = ' class="has-whatsapp"'
        whatsapp_corner_html = f'<a class="whatsapp-corner" href="{get_whatsapp_link()}" target="_blank" rel="noopener">WhatsApp</a>'

    second_address_html = ""
    if SECOND_ADDRESS:
        second_address_html = f'<p>{say("Adresă:", "Address:")} <a href="{SECOND_ADDRESS_MAPS_LINK}" target="_blank" rel="noopener">{SECOND_ADDRESS}</a></p>'

    page_html = f"""<!DOCTYPE html>
<html lang="{language}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{page_title}</title>
<meta name="robots" content="noindex, nofollow">
<meta name="description" content="{say("LG Trans – companie de transport silo din România, fondată în 2002. Transport rutier silo, curățare silo, service camioane și remorci.", "LG Trans – silo transport company from Romania, founded in 2002. Silo road transport, silo cleaning, truck and trailer service.")}">
<link rel="icon" href="{image_folder}logo.png">
<link href="https://fonts.googleapis.com/css2?family=Barlow:wght@400;500;600;700&display=swap" rel="stylesheet">
<link rel="stylesheet" href="{assets_folder}style.css">
<script>document.documentElement.classList.add('has-javascript')</script>
</head>
<body{body_class}>
<header class="site-header">
  <div class="top-bar"><a href="tel:{MAIN_PHONE_LINK}">{MAIN_PHONE}</a><a href="mailto:{OFFICE_EMAIL}">{OFFICE_EMAIL}</a></div>
  <div class="header-row">
  <a class="logo" href="index.html"><img src="{image_folder}logo.png" alt="LG Trans"><span class="logo-text"><b>Silo</b> <span>Transport</span></span></a>
  <button class="menu-button" aria-label="{say("Meniu", "Menu")}" aria-expanded="false"><span></span><span></span><span></span></button>
  <nav class="main-menu">{menu_html}{language_switch_html}</nav>
  <a class="button header-button" href="{QUOTE_FORM_LINK}">{say("Cere ofertă", "Get a quote")}</a>
  </div>
</header>
<main>
{page_content}
</main>
<section class="contact-banner fade-in">
  <div><p class="section-label">{say("Contact direct", "Direct contact")}</p><h2>{say("Vrei să afli mai multe?", "Want to know more?")}</h2></div>
  <a class="button" href="tel:{MAIN_PHONE_LINK}">{say("Sună:", "Call:")} {MAIN_PHONE}</a>
</section>
<footer class="site-footer">
  <div class="footer-columns">
    <div><img src="{image_folder}logo.png" alt="LG Trans" class="footer-logo"><p>{say("Transport silo din 2002.", "Silo transport since 2002.")}</p></div>
    <div><h3>Contact</h3>
      <p>Email: <a href="mailto:{OFFICE_EMAIL}">{OFFICE_EMAIL}</a></p>
      <p>{say("Telefon:", "Phone:")} <a href="tel:{MAIN_PHONE_LINK}">{MAIN_PHONE}</a></p>
      <p>{say("Telefon:", "Phone:")} <a href="tel:{SECOND_PHONE_LINK}">{SECOND_PHONE}</a></p>
      <p>{say("Adresă:", "Address:")} <a href="{GOOGLE_MAPS_LINK}" target="_blank" rel="noopener">{HEAD_OFFICE_ADDRESS}</a></p>{second_address_html}
      <p><a href="https://www.facebook.com/LG-Trans-171861509527927" target="_blank" rel="noopener">Facebook ↗</a></p>
    </div>
    <div><h3>{say("Date Companie", "Company details")}</h3>
      <p>LG TRANS SRL</p><p>{say("CUI:", "Tax ID (CUI):")} 14871250</p><p>{say("Nr. Reg. Com.:", "Trade Register No.:")} J12/1704/2002</p><p>{say("Sediu Social:", "Registered office:")} {HEAD_OFFICE_ADDRESS}</p>
    </div>
  </div>
  <p class="copyright">© LG Trans SRL</p>
</footer>
{whatsapp_corner_html}
<div class="photo-viewer" role="dialog" aria-modal="true" aria-label="{say("Imagine mărită", "Enlarged photo")}" hidden>
  <button class="photo-viewer-close" aria-label="{say("Închide", "Close")}">✕</button><button class="photo-viewer-previous" aria-label="{say("Anterioara", "Previous")}">‹</button>
  <img alt=""><button class="photo-viewer-next" aria-label="{say("Următoarea", "Next")}">›</button><span class="photo-viewer-counter"></span>
</div>
<script src="{assets_folder}main.js"></script>
</body>
</html>
"""
    with open(pages_folder + file_name, "w", encoding="utf-8") as page_file:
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
        (106, "", say("ansambluri silo în flotă", "silo units in our fleet")),
        (300, "+", say("angajați", "employees")),
        (700000, "+", say("tone transportate anual", "tonnes transported each year")),
        (20, "+", say("ani de experiență", "years of experience")),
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
        slides_html += f'<div class="{slide_classes}" style="background-image:url({image_folder}{photo_file});background-position:{visible_part} 60%"></div>'
        dots_html += f'<button aria-label="{say("Imaginea", "Photo")} {position + 1}"{dot_classes}></button>'

    return f'''<section class="hero"><div class="slides">{slides_html}</div>
  <div class="hero-content">
    <h1>{say("Transport silo în România și Europa", "Silo transport in Romania and Europe")}</h1>
    <p class="hero-slogan">{say("Dacă vrei SILO (Aici vei găsi)!", "If you want SILO, you’ll find it here!")}</p>
    <p>{say("Suntem una dintre cele mai mari companii de transport silo din România, cu peste 20 de ani de experiență.", "We are one of the largest silo transport companies in Romania, with over 20 years of experience.")}</p>
    <div class="actions"><a class="button" href="{QUOTE_FORM_LINK}">{say("Cere ofertă", "Get a quote")}</a><a class="button button-outline" href="servicii.html">{say("Vezi serviciile", "See our services")}</a></div>
  </div>
  <div class="slide-dots">{dots_html}</div></section>'''


def build_service_cards():
    """The three service boxes on the home page."""
    # (photo, title, description, section name on the services page)
    services = [
        ("g6.jpg", say("Transport rutier Silo", "Silo road transport"),
         say("Transportul silo este nucleul companiei noastre și activăm de peste 20 de ani.", "Silo transport is the core of our company, and we have been doing it for over 20 years."),
         "transport"),
        ("silo.jpg", say("Curățare Silo", "Silo cleaning"),
         say("Fiecare încărcătură este precedată de un proces de curățare care reprezintă o etapă fundamentală pentru o livrare calitativă.", "Before every load, the silo goes through a cleaning process, an essential step for a quality delivery."),
         "curatare"),
        ("service.jpg", say("Service pentru camioane și remorci", "Truck and trailer service"),
         say("Atât pentru flota noastră cât și pentru părți terțe, împreună cu o echipă competentă asigurăm o întreținere corespunzătoare.", "With a skilled team, we provide proper maintenance both for our own fleet and for third parties."),
         "service"),
    ]
    cards_html = ""
    for photo_file, title, description, section_name in services:
        cards_html += f'''<article class="service-card fade-in"><div class="card-photo"><img src="{image_folder}{photo_file}" alt="{title}" loading="lazy"></div>
  <h3><a href="servicii.html#{section_name}">{title}</a></h3><p>{description}</p><a class="card-link" href="{QUOTE_FORM_LINK}">{say("Cere ofertă →", "Get a quote →")}</a></article>'''
    return f'<div class="service-cards">{cards_html}</div>'


def build_electric_trucks_section():
    """The dark section about the electric truck test."""
    article_link = "https://turdanews.net/lg-trans-turda-este-prima-companie-din-romania-care-testeaza-in-conditii-reale-un-camion-electric-produs-de-mercedes-benz-trucks/"

    trucks_owned_html = ""
    if ELECTRIC_TRUCKS_OWNED:
        trucks_owned_html = f'<p><b>{say("Camioane electrice în flota noastră", "Electric trucks in our fleet")}: {ELECTRIC_TRUCKS_OWNED}</b></p>'

    return f'''<section class="section electric-trucks" id="camioane-electrice"><div class="two-columns">
  <div class="fade-in"><p class="section-label">{say("Camioane electrice", "Electric trucks")}</p><h2>{say("Camionul electric eActros&nbsp;600, testat de LG Trans", "The electric eActros&nbsp;600, tested by LG Trans")}</h2>
    <p>{say("În decembrie 2024, LG Trans a fost anunțată drept prima companie din România care testează camionul electric Mercedes-Benz eActros 600 în condiții reale de transport.", "In December 2024, LG Trans was announced as the first company in Romania to test the Mercedes-Benz eActros 600 electric truck in real transport conditions.")}</p>{trucks_owned_html}
    <a class="button button-outline" href="{article_link}" target="_blank" rel="noopener">{say("Citește în Turda News ↗", "Read on Turda News (in Romanian) ↗")}</a></div>
  <dl class="electric-facts fade-in">
    <div><dt>{say("Camion testat", "Truck tested")}</dt><dd>Mercedes-Benz eActros 600</dd></div>
    <div><dt>{say("Anunțat în", "Announced in")}</dt><dd>{say("Decembrie 2024", "December 2024")}</dd></div>
    <div><dt>Test</dt><dd>{say("În condiții reale de transport", "In real transport conditions")}</dd></div>
  </dl></div></section>'''


def build_certificate_links():
    """The certificate names on the home page. They lead to the scans on the about page."""
    links_html = ""
    for image_file, certificate_name, subject in CERTIFICATES:
        links_html += f'<a class="fade-in" href="despre.html#certificate"><strong>{certificate_name}</strong><span>{say(*subject)}</span><span class="card-link">{say("Vezi certificatul →", "See the certificate →")}</span></a>'
    return f'<div class="certificate-links">{links_html}</div>'


def build_company_values():
    """The three boxes: trust, professionalism, respect."""
    company_values = [
        (say("Încredere", "Trust"), say("Activând din 2002, în tot acest timp am ajuns să fim printre cei mai buni la ceea ce facem și să dezvoltăm o echipă formată din profesioniști. Serviciile noastre sunt printre cele mai rapide și mai sigure.", "Since 2002, we have become one of the best at what we do and built a team of professionals. Our services are among the fastest and safest.")),
        (say("Profesionalism", "Professionalism"), say("Suntem serioși în ceea ce facem, iar certificatele de specializare a fiecăruia arată că ne place să tratăm munca cu seriozitate și implicare maximă.", "We are serious about what we do, and our people’s professional certificates show that we treat our work with care and full commitment.")),
        (say("Respect", "Respect"), say("Punem accent pe respect, atât în echipă cât și în exterior. Clienții noștri sunt eroii noștri, astfel că ne străduim să le oferim cea mai bună experiență de care au avut parte lucrând cu noi.", "We value respect, both within our team and outside it. Our clients are our heroes, so we strive to give them the best possible experience when working with us.")),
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
        logos_html += f'<li><img src="{image_folder}client{logo_number}.png" alt="{client_name}"></li>'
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
        logos_html += f'<li><a href="{article_link}" target="_blank" rel="noopener"><img src="{image_folder}{logo_file}" alt="{publication_name}"></a></li>'
    return f'<ul class="logo-grid press-logos fade-in">{logos_html}</ul>'


def build_home_page():
    page_content = build_slideshow() + build_key_figures() + f'''
<section class="section" id="ce-facem">{build_section_heading(say("Cu ce ne ocupăm", "What we do"), say("Serviciile noastre", "Our services"))}{build_service_cards()}</section>
{build_electric_trucks_section()}
<section class="section two-columns">
  <div class="photo-collage fade-in"><img src="{image_folder}g11.jpg" alt="{say("Camion LG Trans acoperit de zăpadă", "LG Trans truck covered in snow")}" loading="lazy"><img src="{image_folder}g14.jpg" alt="{say("Flota LG Trans", "The LG Trans fleet")}" loading="lazy"></div>
  <div class="fade-in"><p class="section-label">{say("Despre LG Trans", "About LG Trans")}</p><h2>{say("Experți cu renume", "Experts with a reputation")}</h2>
    <p>{say("LG Trans are o echipă de peste <b>300 de angajați</b> și are un număr de peste <b>100 de camioane</b> care circulă atât la nivel național, cât și internațional.", "LG Trans has a team of over <b>300 employees</b> and more than <b>100 trucks</b> on the road, both in Romania and abroad.")}</p>
    <a class="button" href="despre.html">{say("Vezi mai multe", "Read more")}</a></div>
</section>
<section class="section">{build_section_heading(say("Calitate", "Quality"), say("Certificatele noastre", "Our certificates"))}{build_certificate_links()}</section>
<section class="section">{build_section_heading(say("Parteneri", "Partners"), say("Clienții noștri", "Our clients"))}{build_client_logos()}</section>
<section class="section">{build_section_heading(say("Valorile noastre", "Our values"), say("Ce ne recomandă", "Why work with us"))}
  {build_company_values()}
</section>
<section class="section">{build_section_heading(say("În presă", "In the press"), say("Povestea noastră a fost spusă și de", "Our story has also been told by"))}
  {build_press_logos()}
</section>
<section class="section"><details class="public-notice fade-in"><summary>{say("Anunț public de mediu – SC LG TRANS SRL", "Public environmental notice – SC LG TRANS SRL")}</summary>
<p>{say("SC LG TRANS SRL anunță publicul interesat asupra depunerii solicitării de emitere a acordului de mediu pentru proiectul „Elaborarea documentației în vederea obținerii autorizație de construire pentru parc fotovoltaic al locului de consum și producere prosumator – Parc logistic + CEF PA = 2MWp+IS PI =2.09MW” propus a fi amplasat în comuna Moldovenești, localitatea Bădeni, FN, identificat prin CF nr. 55471, 55368, 57263, 57264 Moldovenești, județul Cluj. Informațiile privind proiectul propus pot fi consultate la sediul din Cluj-Napoca, str. Calea Dorobanților, nr. 99 și la SC LG TRANS SRL cu sediul în sat Bădeni, Com. Moldovenești, str. Canton, nr. I 51, jud. Cluj, în zilele de luni–joi între orele 09:00–14:00. Observațiile publicului se primesc zilnic la sediul DJM Cluj, din mun. Cluj-Napoca, str. Calea Dorobanților, nr. 99, jud. Cluj.", "SC LG TRANS SRL informs the interested public that it has applied for an environmental agreement for the project “Preparing the documentation to obtain a building permit for a photovoltaic park at the place of consumption and prosumer production – Logistics park + CEF PA = 2MWp+IS PI =2.09MW”, proposed in the commune of Moldovenești, village of Bădeni, FN (no street number), identified by land register numbers (CF) 55471, 55368, 57263, 57264 Moldovenești, Cluj county. Information about the proposed project can be consulted at the office in Cluj-Napoca, str. Calea Dorobanților, nr. 99, and at SC LG TRANS SRL, with its registered office in the village of Bădeni, Com. Moldovenești, str. Canton, nr. I 51, Cluj county, Monday to Thursday between 09:00 and 14:00. Comments from the public are received daily at the office of DJM Cluj, Cluj-Napoca, str. Calea Dorobanților, nr. 99, Cluj county.")}</p></details></section>'''
    save_page("index.html", say("LG Trans – Transport silo în România și Europa", "LG Trans – Silo transport in Romania and Europe"), page_content)


# ============================================================
# 4b. Services page (Servicii)
# ============================================================

def build_fact_list(title, facts):
    """A small title with a list under it, or nothing when the list is empty."""
    if not facts:
        return ""
    items_html = "".join(f"<li>{say_setting(fact)}</li>" for fact in facts)
    return f'<div class="fact-list fade-in">{title}<ul>{items_html}</ul></div>'


def build_goods_section():
    """"Ce transportăm". Hidden while GOODS_TRANSPORTED is empty."""
    if not GOODS_TRANSPORTED:
        return ""
    return f'<section class="section" id="marfuri">{build_section_heading(say("Mărfuri", "Goods"), say("Ce transportăm", "What we transport"))}{build_fact_list("", GOODS_TRANSPORTED)}</section>'


def build_fleet_section():
    """"Flota noastră". Hidden while both SILO_SIZES and TRUCK_BRANDS are empty."""
    if not SILO_SIZES and not TRUCK_BRANDS:
        return ""
    lists_html = build_fact_list(f'<h3>{say("Capacitate silo", "Silo capacity")}</h3>', SILO_SIZES) + build_fact_list(f'<h3>{say("Mărci de camioane", "Truck brands")}</h3>', TRUCK_BRANDS)
    return f'<section class="section" id="flota">{build_section_heading(say("Camioane și silozuri", "Trucks and silos"), say("Flota noastră", "Our fleet"))}<div class="fact-columns">{lists_html}</div></section>'


def build_how_we_work_section():
    """"Cum lucrăm": four short steps."""
    steps = [
        (say("Ne trimiți cererea", "You send us your request"), say("Completezi formularul sau ne suni.", "Fill in the form or call us.")),
        (say("Îți răspundem cu o ofertă", "We reply with an offer"), say("O pregătim pe baza detaliilor din cererea ta.", "We prepare it based on the details in your request.")),
        (say("Planificăm transportul", "We plan the transport"), say("Stabilim împreună încărcarea și descărcarea.", "Together we arrange the loading and unloading.")),
        (say("Livrăm marfa", "We deliver the goods"), say("O ducem la destinația stabilită.", "We take them to the agreed destination.")),
    ]
    steps_html = ""
    for title, description in steps:
        steps_html += f'<li class="fade-in"><h3>{title}</h3><p>{description}</p></li>'
    return f'''<section class="section" id="cum-lucram">{build_section_heading(say("De la cerere la livrare", "From request to delivery"), say("Cum lucrăm", "How we work"))}
  <ol class="steps">{steps_html}</ol><a class="button" href="{QUOTE_FORM_LINK}">{say("Cere ofertă", "Get a quote")}</a></section>'''


def build_services_page():
    truck_service_text = say("Atât pentru flota noastră, cât și pentru părți terțe, prin intermediul unei echipe formate din oameni competenți asigurăm o mentenanță corespunzătoare. O echipă de mecanici este pusă la dispoziție 24h pentru situațiile de urgență care pot apărea. De asemenea, realizăm servicii complexe de mecanică pentru părți terțe, conform certificatelor tehnice de care dispunem, acordate de Registrul Auto Român.", "We provide proper maintenance both for our own fleet and for third parties, through a team of skilled people. A team of mechanics is available 24 hours a day for emergencies. We also carry out complex mechanical work for third parties, in line with our technical certificates, issued by the Romanian Automotive Register (RAR).")

    # (section name, photo, title, list of paragraphs)
    services = [
        ("transport", "g2.jpg", say("Transport Rutier Silo", "Silo road transport"), [
            say("Transportul silo-vrac este nucleul afacerii noastre și activăm în acest domeniu de peste 20 de ani. Cu flota noastră modernă reușim să îndeplinim toate nevoile de transport ale clienților noștri respectabili din întreaga Europă.", "Bulk silo transport is the core of our business, and we have worked in this field for over 20 years. With our modern fleet, we meet all the transport needs of our valued clients across Europe."),
            say("Transportul silo-vrac este cel mai modern și eficient mod de a transporta produse uscate în cantități mari, într-un mod curat, rapid și lipsit de contaminări. Operarea unei remorci silo este un proces complex și este realizat doar de un personal calificat.", "Bulk silo transport is the most modern and efficient way to move dry products in large quantities: clean, fast and free of contamination. Operating a silo trailer is a complex process, carried out only by qualified staff."),
        ]),
        ("curatare", "silo.jpg", say("Curățare silo", "Silo cleaning"), [
            say("Fiecare încărcătură este precedată de un proces de curățare care reprezintă o etapă fundamentală pentru o livrare calitativă.", "Before every load, the silo goes through a cleaning process, an essential step for a quality delivery."),
        ]),
        ("service", "service.jpg", say("Service pentru camioane și remorci", "Truck and trailer service"), [
            truck_service_text,
        ]),
    ]

    page_content = build_page_banner(
        say("Servicii", "Services"),
        say("Livrăm calitate în zonele noastre de lucru, <b>naționale</b> și <b>internaționale</b>. Vezi cu ce te putem ajuta mai jos.", "We deliver quality in the areas where we work, both <b>national</b> and <b>international</b>. See below how we can help."),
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
            button_html = f'<a class="button" href="{QUOTE_FORM_LINK}">{say("Cere ofertă", "Get a quote")}</a>'
        else:
            button_html = f'<a class="button" href="tel:{MAIN_PHONE_LINK}">{say("Sună:", "Call:")} {MAIN_PHONE}</a>'

        page_content += f'''<section class="{section_classes}" id="{section_name}">
  <div class="photo-frame fade-in"><img src="{image_folder}{photo_file}" alt="{title}" loading="lazy"></div>
  <div class="fade-in"><p class="section-label">{say("Serviciul", "Service")} {service_number}</p><h2>{title}</h2>{paragraphs_html}{button_html}</div></section>'''

    page_content += build_goods_section() + build_fleet_section() + build_how_we_work_section()
    save_page("servicii.html", say("Servicii – LG Trans", "Services – LG Trans"), page_content)


# ============================================================
# 4c. About page (Despre noi)
# ============================================================

# One entry for each person. Role and languages are (Romanian, English). Leave "" where there is no information.
TEAM_MEMBERS = [
    {"name": "Teodor Călugăr", "role": ("Fondator și CEO", "Founder and CEO"), "phone": "+40 744 688 238",
     "email": "teodor.calugar@lgtrans.ro", "languages": ("Engleză, Română", "English, Romanian"), "photo": "team-teodor.jpg"},
    {"name": "Cosmin Jac", "role": ("Dispecer Național Silo", "National Silo Dispatcher"), "phone": "+40 754 069 452",
     "email": OFFICE_EMAIL, "languages": ("Română", "Romanian"), "photo": "team-cosmin.jpg"},
    {"name": "Similia Bandura", "role": ("Resurse Umane", "Human Resources"), "phone": HR_PHONE,
     "email": OFFICE_EMAIL, "languages": ("Engleză, Română", "English, Romanian"), "photo": ""},
    {"name": "Andrea Cocis", "role": ("Contabilitate și Salarizare", "Accounting and Payroll"), "phone": "",
     "email": "", "languages": "", "photo": ""},
    {"name": "Nicu Bandura", "role": ("Manager de vânzări", "Sales Manager"), "phone": "+40 757 104 373",
     "email": OFFICE_EMAIL, "languages": ("Engleză, Maghiară", "English, Hungarian"), "photo": "team-nicu.jpg"},
    {"name": "Daniel Chetan", "role": ("Manager de achiziții", "Purchasing Manager"), "phone": "+40 757 104 379",
     "email": "aprovizionare@lgtrans.ro", "languages": ("Engleză, Română", "English, Romanian"), "photo": "team-daniel.jpg"},
    {"name": "Alexandru Nemeth", "role": ("Dispecer Național Silo", "National Silo Dispatcher"), "phone": "+40 756 134 868",
     "email": OFFICE_EMAIL, "languages": ("Maghiară, Română", "Hungarian, Romanian"), "photo": ""},
    {"name": "Ioana Jac", "role": ("Secretariat", "Secretary’s Office"), "phone": "+40 264 313 343",
     "email": OFFICE_EMAIL, "languages": ("Română", "Romanian"), "photo": ""},
    {"name": "Bria Vasile", "role": ("Dispecer Internațional Silo & ISO", "International Silo & ISO Dispatcher"), "phone": "+40 786 806 888",
     "email": OFFICE_EMAIL, "languages": ("Engleză, Maghiară", "English, Hungarian"), "photo": "team-bria.jpg"},
    {"name": "Raluca Călugăr", "role": "CFO", "phone": "+40 744 340 897",
     "email": "raluca.calugar@lgtrans.ro", "languages": ("Engleză, Română", "English, Romanian"), "photo": "team-raluca.jpg"},
    {"name": "Claudiu Cociș", "role": ("Facturare și Contabilitate", "Invoicing and Accounting"), "phone": "+40 264 313 343",
     "email": "contabilitate@lgtrans.ro", "languages": ("Engleză", "English"), "photo": ""},
    {"name": "Ovidiu Popa", "role": ("Dispecer Național & Bulgaria Silo", "National & Bulgaria Silo Dispatcher"), "phone": "+40 786 315 725",
     "email": OFFICE_EMAIL, "languages": ("Română, Engleză", "Romanian, English"), "photo": ""},
]


def build_team_member(person):
    """One person's card."""
    name = person["name"]

    if person["photo"]:
        photo_html = f'<img class="member-photo" src="{image_folder}{person["photo"]}" alt="{name}" loading="lazy">'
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
        details_html += f'<small>{say_setting(person["languages"])}</small>'

    return f'<article class="team-member fade-in">{photo_html}<h3>{name}</h3><p>{say_setting(person["role"])}</p>{details_html}</article>'


def build_certificates():
    certificates_html = ""
    for image_file, certificate_name, subject in CERTIFICATES:
        # "data-photo-viewer" makes the image open full screen when clicked.
        certificates_html += f'<a class="fade-in" href="{image_folder}{image_file}" data-photo-viewer><img src="{image_folder}{image_file}" alt="{say("Certificat", "Certificate")} {certificate_name}" loading="lazy"><span>{certificate_name}</span></a>'
    return f'<div class="certificates">{certificates_html}</div>'


def build_about_page():
    team_html = ""
    for person in TEAM_MEMBERS:
        team_html += build_team_member(person)

    banner_html = build_page_banner(
        say("Despre noi", "About us"),
        say("Din 2002, de la un singur camion la una dintre cele mai mari flote silo din România.", "Since 2002, from a single truck to one of the largest silo fleets in Romania."),
        "g14.jpg",
    )

    page_content = banner_html + f'''
<section class="section two-columns" id="cine-suntem">
  <div class="fade-in"><p class="section-label">{say("Povestea noastră", "Our story")}</p><h2>{say("Cine Suntem", "Who we are")}</h2>
  <p>{say("LG Trans SRL este una dintre cele mai mari companii de transport silo din România. Aceasta a fost fondată în anul 2002 de către Teodor Călugăr, proprietarul firmei, dispunând la început doar de un camion, dar printr-o investiție constantă, actuala flotă a reușit să fie formată din 106 ansambluri complet echipate pentru transportul de silo.", "LG Trans SRL is one of the largest silo transport companies in Romania. It was founded in 2002 by Teodor Călugăr, the company’s owner, with just one truck. Through constant investment, the fleet has grown to 106 units fully equipped for silo transport.")}</p>
  <p>{say("O echipă formată din personal competent de șoferi și dispeceri reușesc, anual, să transporte peste 700.000 tone de mărfuri.", "Every year, a team of skilled drivers and dispatchers transports over 700,000 tonnes of goods.")}</p>
  <p>{say("De-a lungul anilor am acumulat suficientă experiență pentru a asigura un nivel calitativ de servicii pe piața europeană.", "Over the years, we have gained the experience needed to provide quality services on the European market.")}</p></div>
  <div class="photo-frame fade-in"><img src="{image_folder}g16.jpg" alt="{say("Flota și echipa LG Trans", "The LG Trans fleet and team")}" loading="lazy"></div>
</section>{build_key_figures()}
<section class="section" id="echipa">{build_section_heading(say("Oamenii", "The people"), say("Echipa noastră", "Our team"))}<div class="team-grid">{team_html}</div></section>
<section class="section" id="certificate">{build_section_heading(say("Calitate", "Quality"), say("Certificate", "Certificates"))}
  <p class="intro-text fade-in">{say("De-a lungul timpului, LG Trans a obținut mai multe certificate. Suntem mândri să vă spunem că am implementat și menținem un sistem de management al calității și că suntem certificați în domeniul transportului silo. Toate acestea oferă un grad mai mare de credibilitate și vă asigură că echipa LG Trans este una profesionistă!", "Over time, LG Trans has obtained several certificates. We are proud to say that we have put in place and maintain a quality management system, and that we are certified in silo transport. All of this adds credibility and assures you that the LG Trans team is a professional one!")}</p>
  {build_certificates()}</section>'''
    save_page("despre.html", say("Despre noi – LG Trans", "About us – LG Trans"), page_content)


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
        photos_html += f'<a class="fade-in" href="{image_folder}{photo_file}" data-photo-viewer><img src="{image_folder}{photo_file}" alt="{say("Flota LG Trans, fotografia", "The LG Trans fleet, photo")} {photo_number}" loading="lazy"></a>'

    banner_html = build_page_banner(say("Galerie", "Gallery"), say("Flota noastră, pe drumurile din România și Europa.", "Our fleet on the roads of Romania and Europe."), "g7.jpg")
    page_content = banner_html + f'<section class="section"><div class="gallery">{photos_html}</div></section>'
    save_page("galerie.html", say("Galerie – LG Trans", "Gallery – LG Trans"), page_content)


# ============================================================
# 4e. Contact page
# ============================================================

def build_quote_form():
    """The "Cere ofertă" form."""
    fields_html = "".join([
        build_form_field("de-unde", say("De unde pleacă marfa", "Where the goods leave from"), say("De la", "From"), say("Scrie localitatea și țara de plecare.", "Enter the town and country of departure.")),
        build_form_field("unde", say("Unde ajunge marfa", "Where the goods are going"), say("Până la", "To"), say("Scrie localitatea și țara de sosire.", "Enter the town and country of arrival.")),
        build_form_field("marfa", say("Tipul mărfii", "Type of goods"), say("Marfă", "Goods"), say("Scrie ce marfă vrei să transporți.", "Enter the goods you want to transport.")),
        build_form_field("tone", say("Cantitatea, în tone", "Quantity, in tonnes"), say("Cantitate (tone)", "Quantity (tonnes)"), say("Scrie cantitatea în cifre, de exemplu 24.", "Enter the quantity in figures, for example 24."), check="number"),
        build_form_field("data", say("Data dorită", "Preferred date"), say("Data dorită", "Preferred date"), say("Alege ziua de azi sau una viitoare.", "Choose today or a later date."), field_type="date", check="from-today"),
        build_form_field("firma", say("Firma", "Company"), say("Firmă", "Company"), autocomplete="organization"),
        build_form_field("nume", say("Numele tău", "Your name"), say("Nume", "Name"), say("Scrie numele tău.", "Enter your name."), autocomplete="name"),
        build_form_field("contact", say("Telefon sau email", "Phone or email"), say("Telefon sau email", "Phone or email"), say("Scrie un număr de telefon sau un email corect.", "Enter a valid phone number or email."), check="phone-or-email"),
        build_form_field("mesaj", say("Mesaj", "Message"), say("Mesaj", "Message"), field_type="textarea", is_wide=True),
    ])
    return build_message_form(fields_html, say("Cerere de ofertă – transport silo", "Quote request – silo transport"), QUOTE_EMAIL)


def build_contact_page():
    banner_html = build_page_banner("Contact", say("Scrie-ne sau sună-ne. Îți răspundem cu drag.", "Write to us or call us. We are happy to help."), "g9.jpeg")
    page_content = banner_html + f'''<section class="section" id="cere-oferta">{build_section_heading(say("Transport silo", "Silo transport"), say("Cere ofertă", "Get a quote"))}
  <p class="intro-text">{say("Spune-ne ce ai de transportat. Pentru curățare silo sau service, sună-ne la", "Tell us what you need transported. For silo cleaning or truck service, call us on")} <a class="text-link" href="tel:{MAIN_PHONE_LINK}">{MAIN_PHONE}</a>.</p>
  {build_quote_form()}</section>
<section class="section">{build_section_heading("LG Trans", say("Date de contact", "Contact details"))}{build_contact_boxes()}
  <div class="map fade-in"><iframe title="{say("Harta sediului LG Trans", "Map of the LG Trans office")}" loading="lazy" src="https://www.google.com/maps?q={MAP_PIN_POSITION}&z=16&output=embed"></iframe></div>
  <p class="centered"><a class="button button-outline" href="{GOOGLE_MAPS_LINK}" target="_blank" rel="noopener">{say("Deschide în Google Maps", "Open in Google Maps")}</a></p></section>'''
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
        for label, key in [(say("Cerințe", "Requirements"), "requirements"), (say("Program", "Schedule"), "schedule"), (say("Salariu", "Pay"), "pay")]:
            if job.get(key):
                details_html += f"<div><dt>{label}</dt><dd>{say_setting(job[key])}</dd></div>"
        jobs_html += f'<article class="job fade-in"><h3>{say_setting(job["title"])}</h3><dl>{details_html}</dl><a class="text-link" href="#aplica">{say("Completează formularul", "Fill in the form")}</a></article>'
    return f'<section class="section" id="posturi">{build_section_heading(say("Locuri de muncă", "Jobs"), say("Posturi deschise", "Open positions"))}<div class="jobs">{jobs_html}</div></section>'


def build_application_form():
    """The application form. It works like the quote form."""
    fields_html = "".join([
        build_form_field("nume", say("Numele tău", "Your name"), say("Nume", "Name"), say("Scrie numele tău.", "Enter your name."), autocomplete="name"),
        build_form_field("telefon", say("Telefon", "Phone"), say("Telefon", "Phone"), say("Scrie un număr de telefon corect.", "Enter a valid phone number."), field_type="tel", check="phone", autocomplete="tel"),
        build_form_field("rol", say("Rolul care te interesează", "The role you are interested in"), say("Rol", "Role"), say("Scrie ce rol te interesează, de exemplu șofer.", "Enter the role you are interested in, for example driver.")),
        build_form_field("permis", say("Categoriile permisului auto", "Driving licence categories"), say("Permis auto, categorii", "Driving licence, categories")),
        build_form_field("experienta", say("Experiența ta", "Your experience"), say("Experiență", "Experience"), say("Scrie pe scurt ce experiență ai. Dacă nu ai, scrie „fără experiență”.", "Briefly describe your experience. If you have none, write “no experience”."), field_type="textarea", is_wide=True),
        build_form_field("mesaj", say("Mesaj", "Message"), say("Mesaj", "Message"), field_type="textarea", is_wide=True),
    ])
    return build_message_form(fields_html, say("Candidatură – LG Trans", "Application – LG Trans"), APPLICATION_EMAIL)


def build_careers_page():
    banner_html = build_page_banner(
        say("Alătură-te echipei!", "Join the team"),
        say("Peste 300 de oameni lucrează la LG Trans.", "Over 300 people work at LG Trans."),
        "g9.jpeg",
    )
    hr_phone_link = HR_PHONE.replace(" ", "")
    page_content = banner_html + f'''<section class="section two-columns">
  <div class="fade-in"><p class="section-label">{say("Echipa LG Trans", "The LG Trans team")}</p><h2>{say("Oamenii din spatele transporturilor", "The people behind the transport")}</h2>
    <p>{say("Am pornit în 2002 cu un singur camion. Astăzi, șoferii, dispecerii, mecanicii și colegii din birou au grijă ca marfa să ajungă la destinație, în România și în Europa.", "We started in 2002 with a single truck. Today, our drivers, dispatchers, mechanics and office colleagues make sure the goods reach their destination, in Romania and across Europe.")}</p>
    <div class="actions"><a class="button" href="#aplica">{say("Completează formularul", "Fill in the form")}</a><a class="button button-outline" href="despre.html#echipa">{say("Vezi echipa", "Meet the team")}</a></div></div>
  <div class="photo-frame fade-in"><img src="{image_folder}g16.jpg" alt="{say("Flota și echipa LG Trans", "The LG Trans fleet and team")}" loading="lazy"></div>
</section>
{build_open_jobs_section()}<section class="section" id="aplica">{build_section_heading(say("Formular", "Form"), say("Spune-ne despre tine", "Tell us about yourself"))}
  <p class="intro-text">{say("Scrie-ne ce rol te interesează și ce experiență ai. Dacă ai întrebări, sună la Resurse Umane:", "Tell us which role interests you and what experience you have. If you have questions, call Human Resources:")} <a class="text-link" href="tel:{hr_phone_link}">{HR_PHONE}</a>.</p>
  {build_application_form()}</section>
<section class="section">{build_section_heading("LG Trans", say("Date de contact", "Contact details"))}{build_contact_boxes()}</section>'''
    save_page("AlaturateEchipei.html", say("Alătură-te echipei – LG Trans", "Join the team – LG Trans"), page_content)


# ============================================================
# 5. Create the pages, once for each language
# ============================================================

os.makedirs("en", exist_ok=True)

# The pages in en/ are one folder deeper, so they reach the assets through "../".
# (language, folder of the pages, folder of the assets)
for language, pages_folder, assets_folder in [("ro", "", "assets/"), ("en", "en/", "../assets/")]:
    image_folder = assets_folder + "img/"
    build_home_page()
    build_services_page()
    build_about_page()
    build_gallery_page()
    build_contact_page()
    build_careers_page()
