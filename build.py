# Generates the 5 pages. Edit content here, then run: python3 build.py
PHONE, PHONE_T = "+40 757 104 373", "+40757104373"
PHONE2, PHONE2_T = "+40 786 315 663", "+40786315663"
MAIL = "office@lgtrans.ro"
MAP = "https://www.google.com/maps/place/LG+Trans/@46.5880188,23.7541062,16.52z/data=!4m5!3m4!1s0x474968d9fb2b2a09:0xefb7c021ce2208b!8m2!3d46.5884956!4d23.7540144"
I = "assets/img/"

NAV = [("index.html","Acasă"),("servicii.html","Servicii"),("despre.html","Despre noi"),
       ("https://careers.lgtrans.ro/","Alătură-te echipei!"),("galerie.html","Galerie"),("contact.html","Contact")]
SUB = [("despre.html#cine-suntem","Cine Suntem"),("despre.html#echipa","Echipa Noastră"),("despre.html#certificate","Certificate")]

def page(name, title, body):
    links = ""
    for href, label in NAV:
        cur = ' class="active" aria-current="page"' if href == name else ""
        a = f'<a href="{href}"{cur}>{label}</a>'
        if href == "despre.html":
            a = f'<div class="has-sub">{a}<div class="sub">' + "".join(f'<a href="{h}">{l}</a>' for h,l in SUB) + "</div></div>"
        links += a
    html = f"""<!DOCTYPE html>
<html lang="ro">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<meta name="robots" content="noindex, nofollow">
<meta name="description" content="LG Trans – companie de transport silo din România, fondată în 2002. Transport rutier silo, curățare silo, service camioane și remorci.">
<link rel="icon" href="{I}logo.png">
<link href="https://fonts.googleapis.com/css2?family=Chakra+Petch:ital,wght@0,500;0,600;0,700;1,700&family=Manrope:wght@400;500;700&display=swap" rel="stylesheet">
<link rel="stylesheet" href="assets/style.css">
<script>document.documentElement.classList.add('js')</script>
</head>
<body>
<header class="header">
  <a class="logo" href="index.html"><img src="{I}logo.png" alt="LG Trans Silo Transport"></a>
  <button class="burger" aria-label="Meniu" aria-expanded="false"><span></span><span></span><span></span></button>
  <nav class="nav">{links}
    <span class="lang"><b>RO</b><a href="http://en.lgtrans.ro">EN</a></span>
  </nav>
</header>
<main>
{body}
</main>
<section class="cta reveal">
  <div><p class="eyebrow">Contact direct</p><h2>Vrei să afli mai multe?</h2></div>
  <a class="btn btn-light" href="tel:{PHONE_T}">Sună acum</a>
</section>
<footer class="footer">
  <div class="foot-grid">
    <div><img src="{I}logo.png" alt="LG Trans" class="foot-logo"><p>Transport silo din 2002.</p></div>
    <div><h3>Contact</h3>
      <p>Email: <a href="mailto:{MAIL}">{MAIL}</a></p>
      <p>Telefon: <a href="tel:{PHONE_T}">{PHONE}</a></p>
      <p>Telefon: <a href="tel:{PHONE2_T}">{PHONE2}</a></p>
      <p>Sediu: <a href="{MAP}" target="_blank" rel="noopener">Str. Clujului nr. 97, RO-401180, Turda, România</a></p>
      <p><a href="https://www.facebook.com/LG-Trans-171861509527927" target="_blank" rel="noopener">Facebook ↗</a></p>
    </div>
    <div><h3>Date Companie</h3>
      <p>LG TRANS SRL</p><p>CUI: 14871250</p><p>CIF: J12/1704/2002</p><p>Sediu Social: Turda, Str. Clujului, Nr. 97</p>
    </div>
  </div>
  <p class="copy">© LG Trans SRL</p>
</footer>
<div class="lightbox" role="dialog" aria-modal="true" aria-label="Imagine mărită" hidden>
  <button class="lb-close" aria-label="Închide">✕</button><button class="lb-prev" aria-label="Anterioara">‹</button>
  <img alt=""><button class="lb-next" aria-label="Următoarea">›</button><span class="lb-count"></span>
</div>
<script src="assets/main.js"></script>
</body>
</html>
"""
    open(name, "w", encoding="utf-8").write(html)

def phero(title, sub, img):
    return f'''<section class="phero" style="--photo:url('img/{img}')"><p class="eyebrow">LG Trans</p><h1>{title}</h1><p>{sub}</p></section>'''

def head(eyebrow, title):
    return f'<div class="shead reveal"><p class="eyebrow">{eyebrow}</p><h2>{title}</h2></div>'

STATS = '<div class="stats reveal">' + "".join(
    f'<div><strong><span data-count="{n}">{n}</span>{s}</strong><small>{l}</small></div>'
    for n,s,l in [(106,"","ansambluri silo în flotă"),(170,"+","angajați"),(700000,"+","tone transportate anual"),(20,"+","ani de experiență")]) + "</div>"

# ---------- Acasă
slides = [("g5.jpg",),("g7.png",),("g12.jpg",),("g16.jpg",)]
hero = '<section class="hero"><div class="slides">' + "".join(
    f'<div class="slide{" on" if i==0 else ""}" style="background-image:url({I}{s[0]})"></div>' for i,s in enumerate(slides)) + f'''</div>
  <div class="hero-body">
    <p class="eyebrow">Transport silo · Național & Internațional</p>
    <h1>Dacă vrei <em>SILO</em><br><span>(Aici vei găsi)!</span></h1>
    <p>Suntem una dintre cele mai mari companii de transport silo din România, cu peste 20 de ani de experiență.</p>
    <div class="actions"><a class="btn" href="tel:{PHONE_T}">Contactează-ne acum</a><a class="btn btn-ghost" href="servicii.html">Vezi serviciile</a></div>
  </div>
  <div class="dots">''' + "".join(f'<button aria-label="Imaginea {i+1}"{" class=on" if i==0 else ""}></button>' for i in range(len(slides))) + '</div></section>'

cards = [("g6.jpg","Transport rutier Silo","Transportul silo este nucleul companiei noastre și activăm de peste 20 de ani.","transport"),
         ("silo.jpg","Curățare Silo","Fiecare încărcătură este precedată de un proces de curățare care reprezintă o etapă fundamentală pentru o livrare calitativă.","curatare"),
         ("service.jpg","Service pentru camioane și remorci","Atât pentru flota noastră cât și pentru părți terțe, împreună cu o echipă competentă asigurăm o întreținere corespunzătoare.","service")]
services = '<div class="cards">' + "".join(f'''<article class="card reveal"><div class="shot"><img src="{I}{img}" alt="{t}" loading="lazy"></div>
  <span class="num">0{n}</span><h3><a href="servicii.html#{a}">{t}</a></h3><p>{d}</p><a class="more" href="tel:{PHONE_T}">Contactează-ne acum →</a></article>''' for n,(img,t,d,a) in enumerate(cards,1)) + "</div>"

values = [("Încredere","Activând din 2002, în tot acest timp am ajuns să fim printre cei mai buni la ceea ce facem și să dezvoltăm o echipă formată din profesioniști. Serviciile noastre sunt printre cele mai rapide și mai sigure."),
          ("Profesionalism","Suntem serioși în ceea ce facem, iar certificatele de specializare a fiecăruia arată că ne place să tratăm munca cu seriozitate și implicare maximă."),
          ("Respect","Punem accent pe respect, atât în echipă cât și în exterior. Clienții noștri sunt eroii noștri, astfel că ne străduim să le oferim cea mai bună experiență de care au avut parte lucrând cu noi.")]
clients = ["Ciech","Lafarge Holcim","Agrana","Agrifirm","MOL","BorsodChem"]
logos = "".join(f'<li><img src="{I}client{i}.png" alt="{c}"></li>' for i,c in enumerate(clients,1))
press = [("press24.png","Tranzit / Trafic Media","https://traficmedia.ro/o-oportunitate-fructificata-cu-succes/"),
         ("press26.png","HotNews","https://economie.hotnews.ro/stiri-companii-23488709-campioni-business-clubul-antreprenorilor-care-doresc-schimbe-viitorul-5-firme-fost-premiate-cluj.htm"),
         ("press25.png","RoadStars","https://roadstars.mercedes-benz-trucks.com/ro_RO/magazine/2018/august/lg-trans-the-largest-romanian-silo-transport-company.html"),
         ("press27.png","Turda News","https://turdanews.net/care-sunt-cei-mai-mari-angajatori-din-turda-si-campia-turzii-afla-acum-topul-local/")]

page("index.html","LG Trans – Transport Silo din România", hero + STATS + f'''
<section class="section" id="ce-facem">{head("Ce facem","Serviciile noastre")}{services}</section>
<section class="section split">
  <div class="collage reveal"><img src="{I}g11.jpg" alt="Camion LG Trans acoperit de zăpadă" loading="lazy"><img src="{I}g14.jpg" alt="Flota LG Trans" loading="lazy"></div>
  <div class="reveal"><p class="eyebrow">Despre LG Trans</p><h2>Experți cu renume<span class="red-dot" aria-hidden="true"></span></h2>
    <p>LG Trans are o echipă de peste <b>170 de angajați</b> și are un număr de peste <b>100 de camioane</b> care circulă atât la nivel național, cât și internațional.</p>
    <a class="btn" href="despre.html">Vezi mai multe</a></div>
</section>
<section class="section">{head("Valorile noastre","Ce ne recomandă")}
  <div class="values">''' + "".join(f'<article class="reveal"><h3>{t}</h3><p>{d}</p></article>' for t,d in values) + f'''</div>
</section>
<section class="section">{head("Parteneri","Clienții noștri")}<ul class="logos reveal">{logos}</ul></section>
<section class="section">{head("În presă","Povestea noastră a fost spusă și de")}
  <ul class="logos press reveal">''' + "".join(f'<li><a href="{u}" target="_blank" rel="noopener"><img src="{I}{i}" alt="{n}"></a></li>' for i,n,u in press) + '''</ul>
</section>
<section class="section"><details class="notice reveal"><summary>Anunț public de mediu – SC LG TRANS SRL</summary>
<p>SC LG TRANS SRL anunță publicul interesat asupra depunerii solicitării de emitere a acordului de mediu pentru proiectul „Elaborarea documentației în vederea obținerii autorizație de construire pentru parc fotovoltaic al locului de consum și producere prosumator – Parc logistic + CEF PA = 2MWp+IS PI =2.09MW” propus a fi amplasat în comuna Moldovenești, localitatea Bădeni, FN, identificat prin CF nr. 55471, 55368, 57263, 57264 Moldovenești, județul Cluj. Informațiile privind proiectul propus pot fi consultate la sediul din Cluj-Napoca, str. Calea Dorobanților, nr. 99 și la SC LG TRANS SRL cu sediul în sat Bădeni, Com. Moldovenești, str. Canton, nr. I 51, jud. Cluj, în zilele de luni–joi între orele 09:00–14:00. Observațiile publicului se primesc zilnic la sediul DJM Cluj, din mun. Cluj-Napoca, str. Calea Dorobanților, nr. 99, jud. Cluj.</p></details></section>''')

# ---------- Servicii
care = "Atât pentru flota noastră, cât și pentru părți terțe, prin intermediul unei echipe formate din oameni competenți asigurăm o mentenanță corespunzătoare. O echipă de mecanici este pusă la dispoziție 24h pentru situațiile de urgență care pot apărea. De asemenea, realizăm servicii complexe de mecanică pentru părți terțe, conform certificatelor tehnice de care dispunem, acordate de Registrul Auto Român."
rows = [("transport","g2.jpg","Transport Rutier Silo",["Transportul silo-vrac este nucleul afacerii noastre și activăm în acest domeniu de peste 20 de ani. Cu flota noastră modernă reușim să îndeplinim toate nevoile de transport ale clienților noștri respectabili din întreaga Europă.","Transportul silo-vrac este cel mai modern și eficient mod de a transporta produse uscate în cantități mari, într-un mod curat, rapid și lipsit de contaminări. Operarea unei remorci silo este un proces complex și este realizat doar de un personal calificat."]),
        ("curatare","silo.jpg","Curățare silo",["Fiecare încărcătură este precedată de un proces de curățare care reprezintă o etapă fundamentală pentru o livrare calitativă."]),
        ("service","service.jpg","Service pentru camioane și remorci",[care])]
page("servicii.html","Servicii – LG Trans", phero("Servicii","Livrăm calitate în zonele noastre de lucru, <b>naționale</b> și <b>internaționale</b>. Vezi cu ce te putem ajuta mai jos.","g13.jpg") +
  "".join(f'''<section class="section split{" flip" if n%2==0 else ""}" id="{i}">
  <div class="frame reveal"><img src="{I}{img}" alt="{t}" loading="lazy"></div>
  <div class="reveal"><p class="eyebrow">Serviciul 0{n}</p><h2>{t}</h2>{"".join(f"<p>{p}</p>" for p in ps)}<a class="btn" href="tel:{PHONE_T}">Contactează-ne acum</a></div></section>''' for n,(i,img,t,ps) in enumerate(rows,1)))

# ---------- Despre
team = [("Teodor Călugăr","Fondator și CEO","+40 744 688 238","teodor.calugar@lgtrans.ro","Engleză, Română"),
 ("Cosmin Jac","Dispecer Național Silo","+40 754 069 452",MAIL,"Română"),
 ("Similia Bandura","Resurse Umane","+40 264 313 343",MAIL,"Engleză, Română"),
 ("Andrea Cocis","Contabilitate și Salarizare","","",""),
 ("Nicu Bandura","Manager de vânzări","+40 757 104 373",MAIL,"Engleză, Maghiară"),
 ("Daniel Chetan","Manager de achiziții","+40 757 104 379","aprovizionare@lgtrans.ro","Engleză, Română"),
 ("Alexandru Nemeth","Dispecer Național Silo","+40 756 134 868",MAIL,"Maghiară, Română"),
 ("Ioana Jac","Secretariat","+40 264 313 343",MAIL,"Română"),
 ("Bria Vasile","Dispecer Internațional Silo & ISO","+40 786 806 888",MAIL,"Engleză, Maghiară"),
 ("Raluca Călugăr","CFO","+40 744 340 897","raluca.calugar@lgtrans.ro","Engleză, Română"),
 ("Claudiu Cociș","Facturare și Contabilitate","+40 264 313 343","contabilitate@lgtrans.ro","Engleză"),
 ("Ovidiu Popa","Dispecer Național & Bulgaria Silo","+40 786 315 725",MAIL,"Română, Engleză")]
PHOTOS = {"Teodor Călugăr":"team-teodor.png","Cosmin Jac":"team-cosmin.png","Nicu Bandura":"team-nicu.png",
 "Daniel Chetan":"team-daniel.jpg","Bria Vasile":"team-bria.png","Raluca Călugăr":"team-raluca.png"}
def member(n,r,p,m,l):
    ini = "".join(w[0] for w in n.split()[:2])
    info = (f'<a href="tel:{p.replace(" ","")}">{p}</a>' if p else "") + (f'<a href="mailto:{m}">{m}</a>' if m else "") + (f"<small>{l}</small>" if l else "")
    pic = f'<img class="face" src="{I}{PHOTOS[n]}" alt="{n}" loading="lazy">' if n in PHOTOS else f'<span class="face" aria-hidden="true">{ini}</span>'
    return f'<article class="member reveal">{pic}<h3>{n}</h3><p>{r}</p>{info}</article>'
certs = [("cert1.png","ISO 14001:2015"),("cert2.png","ISO 9001"),("cert3.png","GMP+ B4")]
page("despre.html","Despre noi – LG Trans", phero("Despre noi","Din 2002, de la un singur camion la una dintre cele mai mari flote silo din România.","g14.jpg") + f'''
<section class="section split" id="cine-suntem">
  <div class="reveal"><p class="eyebrow">Povestea noastră</p><h2>Cine Suntem</h2>
  <p>LG Trans SRL este una dintre cele mai mari companii de transport silo din România. Aceasta a fost fondată în anul 2002 de către Teodor Călugăr, proprietarul firmei, dispunând la început doar de un camion, dar printr-o investiție constantă, actuala flotă a reușit să fie formată din 106 ansambluri complet echipate pentru transportul de silo.</p>
  <p>O echipă formată din personal competent de șoferi și dispeceri reușesc, anual, să transporte peste 700.000 tone de mărfuri.</p>
  <p>De-a lungul anilor am acumulat suficientă experiență pentru a asigura un nivel calitativ de servicii pe piața europeană.</p></div>
  <div class="frame reveal"><img src="{I}g16.jpg" alt="Flota și echipa LG Trans" loading="lazy"></div>
</section>{STATS}
<section class="section" id="echipa">{head("Oamenii","Echipa noastră")}<div class="team">{"".join(member(*t) for t in team)}</div></section>
<section class="section" id="certificate">{head("Calitate","Certificate")}
  <p class="lead reveal">De-a lungul timpului, LG Trans a obținut mai multe certificate. Suntem mândri să vă spunem că am implementat și menținem un sistem de management al calității și că suntem certificați în domeniul transportului silo. Toate acestea oferă un grad mai mare de credibilitate și vă asigură că echipa LG Trans este una profesionistă!</p>
  <div class="certs">''' + "".join(f'<a class="reveal" href="{I}{f}" data-lightbox><img src="{I}{f}" alt="Certificat {n}" loading="lazy"><span>{n}</span></a>' for f,n in certs) + '</div></section>')

# ---------- Galerie
page("galerie.html","Galerie – LG Trans", phero("Galerie","Flota noastră, pe drumurile din România și Europa.","g7.png") +
  '<section class="section"><div class="gallery">' + "".join(
  f'<a class="reveal" href="{I}g{i}.{e}" data-lightbox><img src="{I}g{i}.{e}" alt="Flota LG Trans, fotografia {i}" loading="lazy"></a>'
  for i,e in enumerate("png jpg jpeg jpg jpg jpg png png jpeg jpg jpg jpg jpg jpg jpg jpg jpg jpg".split(),1)) + "</div></section>")

# ---------- Contact
tiles = [("Email",MAIL,f"mailto:{MAIL}"),("Telefon",PHONE,f"tel:{PHONE_T}"),("Telefon",PHONE2,f"tel:{PHONE2_T}"),("Sediu","Str. Clujului nr. 97, Turda",MAP)]
page("contact.html","Contact – LG Trans", phero("Contact","Scrie-ne sau sună-ne. Îți răspundem cu drag.","g9.jpeg") +
  '<section class="section"><div class="tiles">' + "".join(f'<a class="reveal" href="{u}"><small>{k}</small><strong>{v}</strong></a>' for k,v,u in tiles) + f'''</div>
  <div class="map reveal"><iframe title="Harta sediului LG Trans" loading="lazy" src="https://www.google.com/maps?q=46.5884956,23.7540144&z=16&output=embed"></iframe></div>
  <p class="center"><a class="btn btn-ghost" href="{MAP}" target="_blank" rel="noopener">Deschide în Google Maps</a></p></section>''')
