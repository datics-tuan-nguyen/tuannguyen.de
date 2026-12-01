"""Builds index.html (EN) and de/index.html (DE) from one template. Run: python3 build.py"""

from pathlib import Path

ROOT = Path(__file__).parent
MAIL = "tuan.nguyen@datics-consulting.com"
TEDX = "https://www.youtube.com/watch?v=MziB02mFiOk"
LINKEDIN = "https://www.linkedin.com/in/minh-tuan-nguyen-469303a2/"

# (initials, name, role_en, role_de, logo or None, company text, quote_en, quote_de)
PEOPLE = [
    ("EP", "Emilie Piret", "Product Line Lead Data Platform, Elia Group", "Product Line Lead Data Platform, Elia Group",
     "elia.svg", "Elia Group",
     "“He combines strong engineering expertise with ownership, adaptability, and a collaborative mindset. […] I would recommend Tuan and his team to organizations looking for a dependable and experienced partner for complex Data and Platform Engineering initiatives.”", None),
    ("XC", "Xavier Coenen", "Data Product Owner, Elia Group", "Data Product Owner, Elia Group",
     "elia.svg", "Elia Group",
     "“What I appreciated most was Tuan’s pragmatic way of working. He has strong technical knowledge, takes responsibility for the topics he works on, and communicates well with both technical and business colleagues.”", None),
    ("OK", "Oliver Koeth", "Managing Director Technology &amp; Innovation DACH, former senior colleague at NTT DATA",
     "Managing Director Technology &amp; Innovation DACH, ehemals Senior-Kollege bei NTT DATA",
     "nttdata.svg", "NTT DATA",
     "“I’m amazed by Tuan’s ability to adapt and learn new topics in very short time and to deliver work of the highest quality, even in the event of changing requirements and hard problems.”", None),
    ("JP", "Johannes Pham", "IT Risk Officer, former colleague at NTT DATA", "IT Risk Officer, ehemals Kollege bei NTT DATA",
     "nttdata.svg", "NTT DATA",
     "“Tuan is Techie with great business understanding. […] Tuan had a passion for new technologies/methods and was always happy to share his knowledge.”", None),
    ("FK", "Frederic Krehl", "Managing Data Engineer, client project at Deutsche Börse AG",
     "Managing Data Engineer, Kundenprojekt bei der Deutschen Börse AG",
     "deutsche-boerse.svg", "Deutsche Börse",
     "“Tuan as our data engineer created the software architecture for our services from scratch and ensure the quality of our development processes.”", None),
    ("SS", "Sotaro Shibayama", "The University of Tokyo, former teacher and project partner",
     "The University of Tokyo, ehemaliger Betreuer und Projektpartner",
     "utokyo.svg", "The University of Tokyo",
     "“I really like to work with him as I always know that he will deliver good result.”", None),
]

LETTERS = [
    ("karlstorz.svg", "KARL STORZ SE &amp; Co. KG",
     "Reference letter for Datics Consulting, 2021: cloud data platform for AI use cases",
     "Referenzschreiben für Datics Consulting, 2021: Cloud Data Platform für KI-Use-Cases",
     "“All assigned tasks were completed with great care and to our fullest satisfaction.” <span class=\"small\">(translated from German)</span>",
     "„Alle übertragenen Aufgaben wurden mit großer Sorgfalt und zu unserer vollsten Zufriedenheit erledigt.“"),
    (None, "Metrax GmbH",
     "Reference letter, Head of R&amp;D, 2023: DevOps for medical device software",
     "Referenzschreiben, Head of R&amp;D, 2023: DevOps für Medizingeräte-Software",
     "“Datics Consulting, as our partner company for implementation, achieved the intended goals during this period and thus contributed significantly to the success of the project.”",
     "„Datics Consulting, as our partner company for implementation, achieved the intended goals during this period and thus contributed significantly to the success of the project.“"),
]

T = {
    "en": dict(
        lang="en", path="/", other="/de/", other_label="Deutsch", other_lang="de",
        title="Tuan Nguyen – Data &amp; AI leader, founder, TEDx speaker",
        desc="Tuan Nguyen is founder and Managing Director of Datics Consulting, a data and AI leader with 14+ years of experience and a TEDx speaker. Open to speaking requests and executive roles in data and AI.",
        nav=[("#tedx", "TEDx"), ("#open", "Open to"), ("#leadership", "Leadership"), ("#speaking", "Speaking"), ("#testimonials", "Testimonials"), ("#about", "About")],
        eyebrow="Founder · Data &amp; AI leader · TEDx speaker",
        h1="I build data and AI that companies can trust, and the teams behind it.",
        lead="I'm Tuan Nguyen, founder and Managing Director of Datics Consulting in Berlin. For 14+ years I have built data platforms, DevSecOps and AI for companies in automotive, energy, finance and healthcare, and grew my own company to a team of more than 17 people.",
        cta1="Get in touch", cta2="Watch my TEDx talk",
        facts=[("14+ years", "software, data and AI"), ("17+ people", "team built as Managing Director"), ("TEDx", "Nuremberg 2023"), ("EN · DE · VI", "languages")],
        tedx_badge="TEDxNuremberg 2023 · English", tedx_alt="Tuan Nguyen speaking at TEDxNuremberg 2023",
        tedx_text="Born in Vietnam and raised in Germany: what the discrimination and racism I experienced taught me, and how it shaped the person, engineer and founder I became.",
        tedx_link="Watch on YouTube →",
        open_h="What I'm open to",
        open_p="I currently lead Datics Consulting. I'm happy to talk about the following.",
        open=[
            ("Executive roles", "CTO, CEO or VP / Head of AI or Data in a company where data and AI are core to the business. I combine hands-on architecture with building and leading teams.", "Executive%20opportunity", "Discuss a role"),
            ("Speaking", "Keynotes, conference talks, panels and in-house sessions on applied AI, data platforms, DevSecOps, and diversity in tech, in English or German.", "Speaking%20request", "Invite me to speak"),
            ("Data &amp; AI projects", "Data platforms, DevSecOps and AI solutions delivered with the Datics team, from architecture to production.", "Project%20inquiry", "Start a project"),
        ],
        lead_h="Leadership", lead_p="What I bring to a leadership role.",
        lead_cards=[
            ("Built a company", "Founded Datics Consulting and grew it to more than 17 people delivering data, cloud and AI projects for enterprise clients such as Elia Group / 50Hertz, KARL STORZ and Metrax."),
            ("Technical depth", "14+ years hands-on: data platforms on Databricks and Kubernetes, CI/CD and security, cloud architecture on Azure and AWS, and production LLM systems."),
            ("AI in real processes", "I build AI that runs on real company mail, invoices and data, with human review, least-privilege access and measured cost, not just demos."),
            ("International", "Worked in Germany, China, Japan and New Zealand; selected for the Antler residency; Master's in Information Systems from FAU Erlangen-Nürnberg."),
        ],
        career_h="Career highlights",
        career=[
            ("Today", "Founder &amp; Managing Director, Datics Consulting (Nguyen Industries GmbH)"),
            ("Before", "Senior IT consultant and AI specialist at NTT DATA: international AI projects, AI community, clients in finance and automotive"),
            ("2012–2019", "Developer, DevOps and data roles for Audi, Deutsche Bahn, msg systems, Siemens and BMW Brilliance Automotive (Shenyang)"),
            ("2014–2016", "Research projects at The University of Tokyo and Victoria University of Wellington"),
        ],
        speak_h="Speaking", speak_p="A personal keynote and technical talks built on systems I run in production. Each can be tailored to your audience and length.",
        talks=[
            ("Keynote", "From migrant kid to tech founder: what discrimination taught me about building teams",
             "Building on my TEDx talk: how growing up as an outsider shaped the way I hire, lead and build a company, and what organisations can do so that talent does not depend on where someone comes from.",
             ["Diversity", "Leadership", "Entrepreneurship"]),
            ("Talk", "An AI assistant that reads the company inbox and never sends on its own",
             "An LLM triages every mail in five company mailboxes, flags payment demands, removes phishing and drafts replies, while a human stays in charge of everything that leaves the house.",
             ["LLMs", "Security", "Microsoft 365"]),
            ("Talk", "Vision LLMs vs. the shoebox of receipts",
             "Automating expenses and bookkeeping with vision models: what extraction with structured output gets right, where it fails, and how to benchmark models for accuracy and cost.",
             ["Vision LLMs", "Document AI", "Finance"]),
            ("Talk", "Least privilege for AI agents in Microsoft 365",
             "Scoping Graph permissions to exactly the mailboxes an AI app needs, Entra ID sign-in, secrets, and the trade-offs Microsoft does not put in the docs.",
             ["DevSecOps", "Entra ID", "Microsoft Graph"]),
            ("Talk", "Serious ops for a small team",
             "CI/CD, security scanning, observability and backups without a platform team, and why we moved our AI apps from managed cloud services to one well-run server.",
             ["DevOps", "Platform engineering", "Cost"]),
        ],
        formats_h="Formats", formats_p="Keynote 30–45 min · conference talk 20–45 min · workshop half or full day · panel · meetup or in-house session. On site in Germany, Austria and Switzerland, remote anywhere.",
        quotes_h="What people say", quotes_p="From clients, managers and colleagues: recommendations on LinkedIn and reference letters for Datics Consulting.",
        about_h="About",
        about=[
            "Tuan was born in Vietnam and grew up in Germany. He holds a Master's in Information Systems from Friedrich-Alexander-Universität Erlangen-Nürnberg and has worked on software, DevOps, data and AI since 2012, from manufacturing IT in Shenyang and research in Tokyo and Wellington to data platforms for large companies.",
            "As founder and Managing Director of Datics Consulting he built a team of more than 17 people. He was president of the charity ACO Charity e.V., which fights child poverty in Asia, from 2016 to 2018, and is a certified Scrum Master and Product Owner. He lives in Berlin.",
        ],
        kit_h="Press kit", copy="Copy", short_h="Short bio", long_h="Long bio",
        bio_short="Tuan Nguyen is founder and Managing Director of Datics Consulting and a TEDx speaker. With 14+ years in data, cloud and AI for automotive, energy, finance and healthcare, he builds AI systems that companies can trust, and the teams behind them.",
        bio_long="Tuan Nguyen is founder and Managing Director of Datics Consulting (Nguyen Industries GmbH), where he built a team of more than 17 people delivering data platforms, DevSecOps and AI. Born in Vietnam and raised in Germany, he spoke at TEDxNuremberg 2023 about how racism shaped him. Since 2012 he has worked for companies in automotive, energy, financial services, healthcare and e-commerce, with stations in Germany, China, Japan and New Zealand. He designs data platforms on Databricks and Kubernetes and builds LLM-based tools that run on real company mail and documents. Tuan holds a Master's in Information Systems from FAU Erlangen-Nürnberg and lives in Berlin.",
        photos_note="Click a photo to download it in high resolution.",
        contact_h="Let's talk", contact_p="Speaking request, executive role or project: write me a few lines about what you have in mind. I usually reply within two working days.",
        contact_btns=[("Speaking%20request", "Speaking request"), ("Executive%20opportunity", "Executive role"), ("Project%20inquiry", "Project")],
        legal="Legal notice (Impressum)", privacy="Privacy (Datenschutz)", home="/",
    ),
    "de": dict(
        lang="de", path="/de/", other="/", other_label="English", other_lang="en",
        title="Tuan Nguyen – Data- &amp; AI-Führungskraft, Gründer, TEDx-Speaker",
        desc="Tuan Nguyen ist Gründer und Geschäftsführer von Datics Consulting, Data- und AI-Führungskraft mit über 14 Jahren Erfahrung und TEDx-Speaker. Offen für Vortragsanfragen und Führungspositionen in Data und AI.",
        nav=[("#tedx", "TEDx"), ("#offen", "Offen für"), ("#fuehrung", "Führung"), ("#vortraege", "Vorträge"), ("#stimmen", "Stimmen"), ("#ueber", "Über mich")],
        eyebrow="Gründer · Data- &amp; AI-Führungskraft · TEDx-Speaker",
        h1="Ich baue Daten- und KI-Lösungen, denen Unternehmen vertrauen können, und die Teams dahinter.",
        lead="Ich bin Tuan Nguyen, Gründer und Geschäftsführer von Datics Consulting in Berlin. Seit über 14 Jahren baue ich Datenplattformen, DevSecOps und KI für Unternehmen aus Automotive, Energie, Finanzen und Healthcare und habe mein eigenes Unternehmen auf mehr als 17 Mitarbeitende aufgebaut.",
        cta1="Kontakt aufnehmen", cta2="TEDx-Talk ansehen",
        facts=[("14+ Jahre", "Software, Daten und KI"), ("17+ Mitarbeitende", "als Geschäftsführer aufgebaut"), ("TEDx", "Nuremberg 2023"), ("DE · EN · VI", "Sprachen")],
        tedx_badge="TEDxNuremberg 2023 · Englisch", tedx_alt="Tuan Nguyen bei TEDxNuremberg 2023",
        tedx_text="Geboren in Vietnam, aufgewachsen in Deutschland: was mich Diskriminierung und Rassismus gelehrt haben und wie sie den Menschen, Engineer und Gründer geprägt haben, der ich heute bin.",
        tedx_link="Auf YouTube ansehen →",
        open_h="Wofür ich offen bin",
        open_p="Ich führe derzeit Datics Consulting. Über diese Themen spreche ich gern.",
        open=[
            ("Führungspositionen", "CTO, CEO oder VP / Head of AI bzw. Data in einem Unternehmen, in dem Daten und KI zum Kern des Geschäfts gehören. Ich verbinde praktische Architekturarbeit mit dem Aufbau und der Führung von Teams.", "Anfrage%20F%C3%BChrungsposition", "Über eine Position sprechen"),
            ("Vorträge", "Keynotes, Konferenzvorträge, Panels und Inhouse-Sessions zu angewandter KI, Datenplattformen, DevSecOps und Vielfalt in der Tech-Branche, auf Deutsch oder Englisch.", "Anfrage%20Vortrag", "Als Speaker anfragen"),
            ("Data- &amp; AI-Projekte", "Datenplattformen, DevSecOps und KI-Lösungen mit dem Datics-Team, von der Architektur bis zum Betrieb.", "Projektanfrage", "Projekt anfragen"),
        ],
        lead_h="Führung", lead_p="Was ich in eine Führungsrolle mitbringe.",
        lead_cards=[
            ("Ein Unternehmen aufgebaut", "Datics Consulting gegründet und auf mehr als 17 Mitarbeitende ausgebaut, mit Daten-, Cloud- und KI-Projekten für Großkunden wie Elia Group / 50Hertz, KARL STORZ und Metrax."),
            ("Technische Tiefe", "Über 14 Jahre Praxis: Datenplattformen auf Databricks und Kubernetes, CI/CD und Security, Cloud-Architektur auf Azure und AWS sowie produktive LLM-Systeme."),
            ("KI in echten Prozessen", "Ich baue KI, die mit echten Firmen-Mails, Rechnungen und Daten arbeitet, mit menschlicher Freigabe, minimalen Berechtigungen und gemessenen Kosten, nicht nur Demos."),
            ("International", "Stationen in Deutschland, China, Japan und Neuseeland; in die Antler-Residency aufgenommen; Master in Wirtschaftsinformatik der FAU Erlangen-Nürnberg."),
        ],
        career_h="Stationen",
        career=[
            ("Heute", "Gründer &amp; Geschäftsführer, Datics Consulting (Nguyen Industries GmbH)"),
            ("Davor", "Senior IT Consultant und AI-Spezialist bei NTT DATA: internationale KI-Projekte, AI-Community, Kunden aus Finanzen und Automotive"),
            ("2012–2019", "Entwicklung, DevOps und Daten für Audi, Deutsche Bahn, msg systems, Siemens und BMW Brilliance Automotive (Shenyang)"),
            ("2014–2016", "Forschungsprojekte an der University of Tokyo und der Victoria University of Wellington"),
        ],
        speak_h="Vorträge", speak_p="Eine persönliche Keynote und Fachvorträge auf Basis von Systemen, die ich selbst produktiv betreibe. Inhalt und Länge passe ich an Ihr Publikum an.",
        talks=[
            ("Keynote", "Vom Migrantenkind zum Tech-Gründer: Was mich Diskriminierung über gute Teams gelehrt hat",
             "Aufbauend auf meinem TEDx-Talk: wie das Aufwachsen als Außenseiter prägt, wie ich einstelle, führe und ein Unternehmen aufbaue, und was Organisationen tun können, damit Talent nicht von der Herkunft abhängt.",
             ["Diversität", "Führung", "Unternehmertum"]),
            ("Vortrag", "Ein KI-Assistent, der das Firmenpostfach liest und nie selbst etwas verschickt",
             "Ein LLM bewertet jede Mail in fünf Firmenpostfächern, meldet Mahnungen, sortiert Phishing aus und schreibt Antwortentwürfe, während ein Mensch über alles entscheidet, was das Haus verlässt.",
             ["LLMs", "Security", "Microsoft 365"]),
            ("Vortrag", "Vision-LLMs gegen den Schuhkarton voller Belege",
             "Spesen und Buchhaltung mit Vision-Modellen automatisieren: was die Extraktion mit strukturierter Ausgabe gut kann, wo sie scheitert und wie man Modelle auf Genauigkeit und Kosten testet.",
             ["Vision-LLMs", "Document AI", "Finanzen"]),
            ("Vortrag", "Least Privilege für KI-Agenten in Microsoft 365",
             "Graph-Berechtigungen auf genau die Postfächer begrenzen, die eine KI-Anwendung braucht, Anmeldung mit Entra ID, Secrets und die Abwägungen, die nicht in Microsofts Doku stehen.",
             ["DevSecOps", "Entra ID", "Microsoft Graph"]),
            ("Vortrag", "Professioneller Betrieb für kleine Teams",
             "CI/CD, Security-Scans, Monitoring und Backups ohne Plattform-Team, und warum wir unsere KI-Anwendungen von Managed Cloud Services auf einen gut betriebenen Server umgezogen haben.",
             ["DevOps", "Platform Engineering", "Kosten"]),
        ],
        formats_h="Formate", formats_p="Keynote 30–45 Min. · Konferenzvortrag 20–45 Min. · Workshop halber oder ganzer Tag · Panel · Meetup oder Inhouse-Session. Vor Ort in Deutschland, Österreich und der Schweiz, remote weltweit.",
        quotes_h="Was andere sagen", quotes_p="Von Kunden, Vorgesetzten und Kollegen: Empfehlungen auf LinkedIn und Referenzschreiben für Datics Consulting. Zitate im Original.",
        about_h="Über mich",
        about=[
            "Tuan wurde in Vietnam geboren und ist in Deutschland aufgewachsen. Er hat einen Master in Wirtschaftsinformatik der Friedrich-Alexander-Universität Erlangen-Nürnberg und arbeitet seit 2012 an Software-, DevOps-, Daten- und KI-Projekten: von Fertigungs-IT in Shenyang und Forschung in Tokio und Wellington bis zu Datenplattformen für große Unternehmen.",
            "Als Gründer und Geschäftsführer von Datics Consulting hat er ein Team von mehr als 17 Mitarbeitenden aufgebaut. Von 2016 bis 2018 war er Präsident des ACO Charity e.V., der sich gegen Kinderarmut in Asien einsetzt, und er ist zertifizierter Scrum Master und Product Owner. Er lebt in Berlin.",
        ],
        kit_h="Pressematerial", copy="Kopieren", short_h="Kurzbiografie", long_h="Ausführliche Biografie",
        bio_short="Tuan Nguyen ist Gründer und Geschäftsführer von Datics Consulting und TEDx-Speaker. Mit über 14 Jahren Erfahrung in Daten, Cloud und KI für Automotive, Energie, Finanzen und Healthcare baut er KI-Systeme, denen Unternehmen vertrauen können, und die Teams dahinter.",
        bio_long="Tuan Nguyen ist Gründer und Geschäftsführer der Datics Consulting (Nguyen Industries GmbH), wo er ein Team von mehr als 17 Mitarbeitenden für Datenplattformen, DevSecOps und KI aufgebaut hat. Geboren in Vietnam und aufgewachsen in Deutschland, sprach er bei TEDxNuremberg 2023 darüber, wie Rassismus ihn geprägt hat. Seit 2012 arbeitet er für Unternehmen aus Automotive, Energie, Finanzdienstleistung, Healthcare und E-Commerce, mit Stationen in Deutschland, China, Japan und Neuseeland. Er entwirft Datenplattformen auf Databricks und Kubernetes und entwickelt LLM-basierte Werkzeuge, die mit echten Firmen-Mails und Dokumenten arbeiten. Tuan hat einen Master in Wirtschaftsinformatik der FAU Erlangen-Nürnberg und lebt in Berlin.",
        photos_note="Foto anklicken, um es in hoher Auflösung herunterzuladen.",
        contact_h="Lassen Sie uns sprechen", contact_p="Vortrag, Führungsposition oder Projekt: Schreiben Sie mir ein paar Zeilen, worum es geht. Ich antworte in der Regel innerhalb von zwei Werktagen.",
        contact_btns=[("Anfrage%20Vortrag", "Vortrag"), ("Anfrage%20F%C3%BChrungsposition", "Führungsposition"), ("Projektanfrage", "Projekt")],
        legal="Impressum", privacy="Datenschutz", home="/de/",
    ),
}

ANCHORS = {"en": ("tedx", "open", "leadership", "speaking", "testimonials", "about", "contact"),
           "de": ("tedx", "offen", "fuehrung", "vortraege", "stimmen", "ueber", "kontakt")}


def mailto(subject):
    return f"mailto:{MAIL}?subject={subject}"


def logo(file, company):
    if file:
        return f'<span class="logo"><img src="/assets/logos/{file}" alt="{company}" loading="lazy"></span>'
    return f'<span class="logo logo-text">{company.replace(" GmbH", "")}</span>'


def page(k):
    t = T[k]
    a_tedx, a_open, a_lead, a_speak, a_quotes, a_about, a_contact = ANCHORS[k]
    nav = "\n".join(f'        <a href="{h}">{label}</a>' for h, label in t["nav"])
    facts = "\n".join(f"            <li><strong>{a}</strong>{b}</li>" for a, b in t["facts"])
    open_cards = "\n".join(
        f'''          <article class="card">
            <h3>{h}</h3>
            <p>{p}</p>
            <a href="{mailto(s)}">{cta} →</a>
          </article>''' for h, p, s, cta in t["open"])
    lead_cards = "\n".join(f'          <div class="pillar"><h3>{h}</h3><p>{p}</p></div>' for h, p in t["lead_cards"])
    career = "\n".join(f'            <li><span class="when">{w}</span><span>{what}</span></li>' for w, what in t["career"])
    talks = "\n".join(
        f'''          <article class="talk{' featured' if i == 0 else ''}">
            <p class="kind">{kind}</p>
            <h3>{h}</h3>
            <p>{p}</p>
            <ul class="tags">{''.join(f'<li>{x}</li>' for x in tags)}</ul>
          </article>''' for i, (kind, h, p, tags) in enumerate(t["talks"]))
    letters = "\n".join(
        f'''          <figure class="quote letter">
            {logo(lf, company)}
            <blockquote>{qen if k == "en" else qde}</blockquote>
            <figcaption><strong>{company}</strong>{ren if k == "en" else rde}</figcaption>
          </figure>''' for lf, company, ren, rde, qen, qde in LETTERS)
    people = "\n".join(
        f'''          <figure class="quote">
            {logo(lf, company)}
            <blockquote>{qen if k == "en" or not qde else qde}</blockquote>
            <figcaption>
              <span class="avatar" aria-hidden="true">{ini}</span>
              <span class="who"><strong>{name}</strong>{ren if k == "en" else rde}</span>
            </figcaption>
          </figure>''' for ini, name, ren, rde, lf, company, qen, qde in PEOPLE)
    contact_btns = "\n".join(
        f'          <a class="btn {"btn-primary" if i == 0 else "btn-ghost"}" href="{mailto(s)}">{label}</a>'
        for i, (s, label) in enumerate(t["contact_btns"]))
    jsonld = ""
    if k == "en":
        jsonld = f'''  <script type="application/ld+json">
  {{
    "@context": "https://schema.org",
    "@type": "Person",
    "name": "Minh Tuan Nguyen",
    "alternateName": "Tuan Nguyen",
    "url": "https://tuannguyen.de/",
    "image": "https://tuannguyen.de/assets/press/tuan-nguyen-headshot.jpg",
    "jobTitle": "Founder and Managing Director",
    "worksFor": {{ "@type": "Organization", "name": "Datics Consulting (Nguyen Industries GmbH)" }},
    "alumniOf": {{ "@type": "CollegeOrUniversity", "name": "Friedrich-Alexander-Universität Erlangen-Nürnberg" }},
    "address": {{ "@type": "PostalAddress", "addressLocality": "Berlin", "addressCountry": "DE" }},
    "knowsLanguage": ["en", "de", "vi"],
    "knowsAbout": ["Artificial intelligence", "Large language models", "Data platforms", "DevSecOps", "Cloud architecture", "Leadership"],
    "sameAs": ["{LINKEDIN}", "{TEDX}"]
  }}
  </script>
'''
    return f'''<!doctype html>
<html lang="{t["lang"]}">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>{t["title"]}</title>
  <meta name="description" content="{t["desc"]}">
  <link rel="canonical" href="https://tuannguyen.de{t["path"]}">
  <link rel="alternate" hreflang="en" href="https://tuannguyen.de/">
  <link rel="alternate" hreflang="de" href="https://tuannguyen.de/de/">
  <link rel="alternate" hreflang="x-default" href="https://tuannguyen.de/">
  <meta property="og:type" content="profile">
  <meta property="og:title" content="{t["title"]}">
  <meta property="og:description" content="{t["desc"]}">
  <meta property="og:url" content="https://tuannguyen.de{t["path"]}">
  <meta property="og:image" content="https://tuannguyen.de/assets/tedx-nuremberg-2023.jpg">
  <meta name="twitter:card" content="summary_large_image">
  <link rel="icon" href="/assets/favicon.svg" type="image/svg+xml">
  <link rel="stylesheet" href="/assets/style.css">
{jsonld}</head>
<body>
  <div class="wrap">
    <header class="top">
      <a class="brand" href="{t["path"]}">Tuan Nguyen</a>
      <nav aria-label="Main">
{nav}
        <a class="lang" href="{t["other"]}" hreflang="{t["other_lang"]}" lang="{t["other_lang"]}">{t["other_label"]}</a>
      </nav>
    </header>

    <main>
      <div class="hero" id="{a_tedx}">
        <div>
          <p class="eyebrow">{t["eyebrow"]}</p>
          <h1>{t["h1"]}</h1>
          <p class="lead">{t["lead"]}</p>
          <div class="actions">
            <a class="btn btn-primary" href="#{a_contact}">{t["cta1"]}</a>
            <a class="btn btn-ghost" href="{TEDX}" target="_blank" rel="noopener">{t["cta2"]}</a>
          </div>
          <ul class="facts">
{facts}
          </ul>
        </div>
        <div class="hero-tedx">
          <a class="video" href="{TEDX}" target="_blank" rel="noopener">
            <img src="/assets/tedx-nuremberg-2023.jpg" width="960" height="540" alt="{t["tedx_alt"]}">
            <span class="play" aria-hidden="true"></span>
          </a>
          <span class="badge">{t["tedx_badge"]}</span>
          <h2 class="tedx-title">How Racism Shaped Me</h2>
          <p>{t["tedx_text"]} <a href="{TEDX}" target="_blank" rel="noopener">{t["tedx_link"]}</a></p>
        </div>
      </div>

      <section id="{a_open}" aria-labelledby="open-h">
        <div class="section-head">
          <h2 id="open-h">{t["open_h"]}</h2>
          <p>{t["open_p"]}</p>
        </div>
        <div class="cards">
{open_cards}
        </div>
      </section>

      <section id="{a_lead}" aria-labelledby="lead-h">
        <div class="section-head">
          <h2 id="lead-h">{t["lead_h"]}</h2>
          <p>{t["lead_p"]}</p>
        </div>
        <div class="pillars">
{lead_cards}
        </div>
        <h3 class="sub">{t["career_h"]}</h3>
        <ul class="timeline">
{career}
        </ul>
      </section>

      <section id="{a_speak}" aria-labelledby="speak-h">
        <div class="section-head">
          <h2 id="speak-h">{t["speak_h"]}</h2>
          <p>{t["speak_p"]}</p>
        </div>
        <div class="talks">
{talks}
        </div>
        <p class="formats-line"><strong>{t["formats_h"]}:</strong> {t["formats_p"]}</p>
      </section>

      <section id="{a_quotes}" aria-labelledby="quotes-h">
        <div class="section-head">
          <h2 id="quotes-h">{t["quotes_h"]}</h2>
          <p>{t["quotes_p"]}</p>
        </div>
        <div class="quotes letters">
{letters}
        </div>
        <div class="quotes">
{people}
        </div>
      </section>

      <section id="{a_about}" aria-labelledby="about-h">
        <div class="about">
          <div class="about-photo"><img src="/assets/tuan-nguyen.jpg" width="720" height="900" alt="Tuan Nguyen" loading="lazy"></div>
          <div>
            <h2 id="about-h">{t["about_h"]}</h2>
            <p>{t["about"][0]}</p>
            <p>{t["about"][1]}</p>
            <h3 class="sub">{t["kit_h"]}</h3>
            <div class="bio-box">
              <h3>{t["short_h"]} <button class="copy" data-copy="bio-short" type="button">{t["copy"]}</button></h3>
              <p id="bio-short">{t["bio_short"]}</p>
            </div>
            <div class="bio-box">
              <h3>{t["long_h"]} <button class="copy" data-copy="bio-long" type="button">{t["copy"]}</button></h3>
              <p id="bio-long">{t["bio_long"]}</p>
            </div>
            <div class="photos">
              <a href="/assets/press/tuan-nguyen-headshot.jpg" download><img src="/assets/tuan-nguyen-square.jpg" width="400" height="389" alt="Headshot" loading="lazy"></a>
              <a href="/assets/press/tuan-nguyen-portrait.jpg" download><img src="/assets/tuan-nguyen.jpg" width="720" height="900" alt="Portrait" loading="lazy"></a>
              <a href="/assets/press/tuan-nguyen-stage.jpg" download><img src="/assets/tuan-nguyen-stage-thumb.jpg" width="600" height="400" alt="Landscape" loading="lazy"></a>
            </div>
            <p class="small">{t["photos_note"]}</p>
          </div>
        </div>
      </section>

      <section class="contact" id="{a_contact}" aria-labelledby="contact-h">
        <h2 id="contact-h">{t["contact_h"]}</h2>
        <p>{t["contact_p"]}</p>
        <div class="actions center">
{contact_btns}
        </div>
        <p class="small"><a href="mailto:{MAIL}">{MAIL}</a> · <a href="{LINKEDIN}">LinkedIn</a></p>
      </section>
    </main>
  </div>

  <footer>
    <div class="wrap">
      <span>© 2026 Minh Tuan Nguyen</span>
      <span><a href="{LINKEDIN}">LinkedIn</a> · <a href="/impressum.html" lang="de">{t["legal"]}</a> · <a href="/datenschutz.html" lang="de">{t["privacy"]}</a></span>
    </div>
  </footer>
  <script src="/assets/copy.js" defer></script>
  <script src="/assets/contact.js" defer></script>
</body>
</html>
'''


if __name__ == "__main__":
    (ROOT / "index.html").write_text(page("en"))
    (ROOT / "de").mkdir(exist_ok=True)
    (ROOT / "de" / "index.html").write_text(page("de"))
    print("built index.html, de/index.html")
