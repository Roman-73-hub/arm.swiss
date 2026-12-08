# Baut arm.swiss als statische Seite in EN (Hauptsprache), DE und FR (FR seit 30.11.2026).
# Grundlage: Skill arm-brand, Design-System «ARM»; Texte seit 8.12.2026 aus «Positionierung ARM» v1.2 (Drive 01.04.01), Gestaltung neu (15.11.2026).
# Aufruf: python3 _quelle/build.py <zielordner>
import os, sys, html, json, shutil, urllib.parse

OUT = sys.argv[1] if len(sys.argv) > 1 else "/home/claude/arm/site"
HERE = os.path.dirname(os.path.abspath(__file__))
BASE = "https://www.arm.swiss"
CSS_V = "8"
E = html.escape

ADDR = "Arm AG · Unterer Mattenweg 11 · 3920 Zermatt"
MAIL = "rh@arm.swiss"
TEL = "+41 79 221 11 93"
TEL_HREF = "+41792211193"
LINKEDIN = "https://www.linkedin.com/company/armswiss/"

FIELDS = {
"en": [
  ("Investor &amp; Operator Readiness", "For owners, developers and project sponsors.",
   "I make an asset or project ready for a decision: market and location, options and operating model, a ten-year business plan, an investment case and a recommendation. With a project profile for investors and operators."),
  ("Capital Introduction", "For developers, owners and project sponsors.",
   "For a prepared project I approach investors, lenders and operators personally, only those the client has approved. I stay with the first talks up to a letter of intent and report every month."),
  ("Origination", "For investors, family offices and operators.",
   "On a written mandate with a retainer, I find assets against a search profile, often before they reach the market. With a market map, research on owners and decision-makers, direct approach and a monthly report."),
  ("Market Entry &amp; Expansion", "For operators, brands and service partners.",
   "I build access to the Swiss market: market entry briefing, target list, talks with owners and decision-makers, feedback from the market. Also from Switzerland into other markets."),
  ("Strategic Counsel", "For owners, boards and investors.",
   "I support decisions and negotiations with regular sessions, written second opinions and presence at the table. Month by month, or for a defined project."),
  ("Destinations &amp; Public Sector", "For municipalities and tourism organisations.",
   "I screen the accommodation base: which properties are secure, which are at risk and what the options are. With confidential talks with owners and a five-year roadmap."),
],
"de": [
  ("Investor &amp; Operator Readiness", "Für Eigentümer, Entwickler und Projektträger.",
   "Ich mache ein Objekt oder Projekt entscheidungsreif: Markt und Lage, Optionen und Betreibermodell, Businessplan über zehn Jahre, Investitionsrechnung und eine Empfehlung mit Antrag. Dazu ein Projektprofil für Investoren und Betreiber."),
  ("Capital Introduction", "Für Entwickler, Eigentümer und Projektträger.",
   "Für ein vorbereitetes Projekt spreche ich Investoren, Kreditgeber und Betreiber persönlich an, nur die vom Auftraggeber freigegebenen. Ich begleite die ersten Gespräche bis zur Absichtserklärung und berichte jeden Monat."),
  ("Origination", "Für Investoren, Family Offices und Betreiber.",
   "Auf schriftliches Mandat mit Retainer finde ich Objekte gegen ein Suchprofil, oft bevor sie am Markt sind. Mit Marktkarte, Recherche zu Eigentümern und Entscheidern, persönlicher Ansprache und einem Bericht jeden Monat."),
  ("Market Entry &amp; Expansion", "Für Betreiber, Marken und Dienstleister.",
   "Ich baue den Zugang zum Schweizer Markt auf: Briefing zum Markteintritt, Zielliste, Gespräche mit Eigentümern und Entscheidern, Rückmeldung aus dem Markt. Auch von der Schweiz aus in andere Märkte."),
  ("Strategic Counsel", "Für Eigentümer, Verwaltungsräte und Investoren.",
   "Ich begleite Entscheide und Verhandlungen mit festen Sitzungen, schriftlicher Zweitmeinung und Teilnahme an Verhandlungen. Monatlich oder für ein bestimmtes Vorhaben."),
  ("Destinationen und öffentliche Hand", "Für Gemeinden und Tourismusorganisationen.",
   "Ich erstelle ein Screening der Beherbergung: welche Betriebe gesichert sind, welche gefährdet und welche Optionen es gibt. Mit vertraulichen Gesprächen mit Eigentümern und einem Fahrplan für fünf Jahre."),
],
"fr": [
  ("Investor &amp; Operator Readiness", "Pour propriétaires, développeurs et porteurs de projet.",
   "Je rends un bien ou un projet prêt à la décision: marché et emplacement, options et modèle d'exploitation, business plan sur dix ans, calcul d'investissement et une recommandation. Avec un profil de projet pour investisseurs et exploitants."),
  ("Capital Introduction", "Pour développeurs, propriétaires et porteurs de projet.",
   "Pour un projet préparé, j'approche personnellement investisseurs, prêteurs et exploitants, uniquement ceux que le mandant a validés. J'accompagne les premiers entretiens jusqu'à la lettre d'intention et je fais rapport chaque mois."),
  ("Origination", "Pour investisseurs, family offices et exploitants.",
   "Sur mandat écrit avec retainer, je trouve des biens selon un profil de recherche, souvent avant leur arrivée sur le marché. Avec une carte du marché, une recherche sur les propriétaires et les décideurs, une approche directe et un rapport chaque mois."),
  ("Market Entry &amp; Expansion", "Pour exploitants, marques et prestataires.",
   "Je construis l'accès au marché suisse: briefing d'entrée sur le marché, liste de cibles, entretiens avec propriétaires et décideurs, retour du marché. Aussi depuis la Suisse vers d'autres marchés."),
  ("Strategic Counsel", "Pour propriétaires, conseils d'administration et investisseurs.",
   "J'accompagne décisions et négociations avec des séances régulières, un deuxième avis écrit et ma présence à la table. Au mois, ou pour un projet défini."),
  ("Destinations et secteur public", "Pour communes et organisations touristiques.",
   "J'établis un état des lieux de l'hébergement: quels établissements sont assurés, lesquels sont menacés et quelles options existent. Avec des entretiens confidentiels avec les propriétaires et une feuille de route sur cinq ans."),
],
}

T = {
"en": {
  "lang": "en", "path": "/", "other": "/de/", "other_label": "DE", "other_name": "Deutsch",
  "title": "ARM | Private Office",
  "desc": "ARM – Private Office of Roman Haller in Zermatt. I prepare hospitality and residential assets for investors and operators and find assets against a client's search profile. Focus on Switzerland and the Alps, clients from Europe, the Gulf and beyond.",
  "nav": [("#work", "Work"), ("#approach", "Approach"), ("#about", "About"), ("#origins", "Origins"), ("#contact", "Contact")],
  "ids": ["work", "approach", "about", "origins", "contact"],
  "home": "ARM – Private Office, home",
  "h1": "Private Office",
  "sub": "I prepare hospitality and residential assets for investors and operators and lead them through to a decision.",
  "lead": "I turn an asset or project into something investors and operators can decide on: concept, structure and documentation. On a written mandate with a retainer, I find assets against a client's search profile. I also invest myself, so I look at every asset the way an owner does.",
  "lead2": "Hotels and resorts, managed apartments and serviced residential, branded residences, workation, mixed-use sites and the places they belong to. My focus is Switzerland and the Alps. I work for investors and operators from Switzerland, Europe, the Gulf and beyond.",
  "h_work": "What I do",
  "lex": "Swiss hotels are generally exempt from the Lex Koller; residential parts are not. Each case is checked with a lawyer.",
  "h_way": "How I work",
  "way": [
    ("Discreet.", "Names, figures and intentions stay with the people concerned. I do not publish mandates."),
    ("From Zermatt.", "Based in Zermatt, with clients in Switzerland, Europe, the Gulf and beyond."),
    ("In writing.", "Every mandate is agreed in writing, with a fixed fee or retainer and regular reporting. No remuneration from third parties without the client’s knowledge."),
    ("For the client.", "What I find under a mandate belongs to the client. If an investment of my own touches a mandate, I disclose it."),
    ("By recommendation.", "Most mandates begin with a recommendation from someone who knows my work."),
  ],
  "h_about": "About",
  "about": [
    "I am Roman Haller and have lived in Zermatt since the early 1990s. For 13 years I was on the executive board of the Burgergemeinde Zermatt’s hospitality group, responsible for revenue, marketing and sales and for repositioning hotels and restaurants. For six years I sat on the board of Gornergrat Experience AG.",
    "Since then I have led and supported projects for municipalities, destinations and developers across Switzerland, from feasibility to concept.",
    "I also invest myself. As the owner, I converted the former Arm AG factory site in Biglen into loft apartments in 2015–2020, around 3,000 m³ and CHF 8m, and sold it. So I know a project from the side of the person whose money is in it.",
    "I trained as a carpenter. I am an IMD Business School alumnus.",
  ],
  "h_origin": "Since 1865",
  "origin": "In 1865 Friedrich Arm founded a reed-making workshop in Biglen, near Bern. Five generations built looms there. I took over Arm AG in 2013; today it is my private office in Zermatt. The name has stayed.",
  "h_contact": "Contact",
  "contact_lead": "Every conversation is confidential.",
  "pulse_hint": ("/pulse/", "Swiss Alpine Hospitality Capital Pulse 2027", ": five questions for investors and operators, open until mid-January."),
  "mail_subject": "Enquiry via arm.swiss",
  "country": "Switzerland",
  "imprint": ("Imprint", "/legal-notice/"), "privacy": ("Privacy", "/privacy-policy/"),
  "back": "Back to the home page",
  "notfound_t": "Page not found",
  "notfound": "This page does not exist, or no longer exists.",
},
"de": {
  "lang": "de-CH", "path": "/de/", "other": "/", "other_label": "EN", "other_name": "English",
  "title": "ARM | Private Office",
  "desc": "ARM – Private Office von Roman Haller in Zermatt. Ich mache Hospitality- und Wohnobjekte bereit für Investoren und Betreiber und finde im Auftrag Objekte gegen ein Suchprofil. Schwerpunkt Schweiz und Alpen, Auftraggeber aus Europa, vom Golf und darüber hinaus.",
  "nav": [("#arbeit", "Arbeit"), ("#haltung", "Haltung"), ("#ueber-mich", "Über mich"), ("#herkunft", "Herkunft"), ("#kontakt", "Kontakt")],
  "ids": ["arbeit", "haltung", "ueber-mich", "herkunft", "kontakt"],
  "home": "ARM – Private Office, Startseite",
  "h1": "Private Office",
  "sub": "Ich mache Hospitality- und Wohnobjekte bereit für Investoren und Betreiber und leite sie bis zum Entscheid.",
  "lead": "Aus einem Objekt oder Projekt mache ich eine Grundlage, auf der Investoren und Betreiber entscheiden können: Konzept, Struktur und Unterlagen. Im Auftrag finde ich Objekte gegen ein Suchprofil, auf schriftliches Mandat mit Retainer. Ich investiere auch selbst, darum rechne ich wie ein Eigentümer.",
  "lead2": "Hotels und Resorts, Managed Apartments und bewirtschaftete Wohnungen, Branded Residences, Workation, gemischt genutzte Areale und die Standorte, zu denen sie gehören. Mein Schwerpunkt sind die Schweiz und die Alpen. Ich arbeite für Investoren und Betreiber aus der Schweiz, aus Europa, vom Golf und darüber hinaus.",
  "h_work": "Was ich mache",
  "lex": "Hotels in der Schweiz sind von der Lex Koller grundsätzlich ausgenommen, Wohnanteile nicht. Jeder Fall wird mit einem Anwalt geprüft.",
  "h_way": "Wie ich arbeite",
  "way": [
    ("Diskret.", "Namen, Zahlen und Absichten bleiben bei den Beteiligten. Mandate veröffentliche ich nicht."),
    ("Von Zermatt aus.", "Sitz in Zermatt, Auftraggeber in der Schweiz, in Europa, am Golf und darüber hinaus."),
    ("Schriftlich.", "Jedes Mandat ist schriftlich vereinbart, mit festem Preis oder Retainer und regelmässigem Bericht. Keine Entschädigung von Dritten ohne Wissen des Auftraggebers."),
    ("Für den Auftraggeber.", "Was ich im Auftrag finde, gehört dem Auftraggeber. Berührt eine eigene Investition ein Mandat, lege ich das offen."),
    ("Auf Empfehlung.", "Die meisten Mandate beginnen mit einer Empfehlung von jemandem, der meine Arbeit kennt."),
  ],
  "h_about": "Über mich",
  "about": [
    "Ich bin Roman Haller und lebe seit Anfang der 1990er Jahre in Zermatt. 13 Jahre war ich in der Geschäftsleitung der Hospitality-Gruppe der Burgergemeinde Zermatt, zuständig für Revenue, Marketing und Verkauf und für die Repositionierung von Hotels und Restaurants. Sechs Jahre sass ich im Verwaltungsrat der Gornergrat Experience AG.",
    "Danach habe ich Projekte für Gemeinden, Destinationen und Bauherren in der ganzen Schweiz verantwortet und mitgetragen, von der Machbarkeit bis zum Konzept.",
    "Ich investiere auch selbst. Das ehemalige Fabrikareal der Arm AG in Biglen habe ich 2015–2020 als Eigentümer zu Atelierwohnungen umgebaut, rund 3'000 m³ und CHF 8 Mio., und verkauft. Ein Projekt kenne ich deshalb auch von der Seite dessen, der das Geld einsetzt.",
    "Gelernt habe ich Schreiner. Ich bin Alumnus der IMD Business School.",
  ],
  "h_origin": "Seit 1865",
  "origin": "1865 gründete Friedrich Arm in Biglen bei Bern eine Blattmacherei. Fünf Generationen bauten dort Webstühle. 2013 habe ich die Arm AG übernommen, heute ist sie mein Private Office in Zermatt. Der Name ist geblieben.",
  "h_contact": "Kontakt",
  "contact_lead": "Ein Gespräch ist vertraulich.",
  "pulse_hint": ("/de/pulse/", "Swiss Alpine Hospitality Capital Pulse 2027", ": fünf Fragen für Investoren und Betreiber, Teilnahme bis Mitte Januar."),
  "mail_subject": "Anfrage über arm.swiss",
  "country": "Schweiz",
  "imprint": ("Impressum", "/de/impressum/"), "privacy": ("Datenschutz", "/de/datenschutz/"),
  "back": "Zur Startseite",
  "notfound_t": "Seite nicht gefunden",
  "notfound": "Diese Seite gibt es nicht oder nicht mehr.",
},
"fr": {
  "lang": "fr-CH", "path": "/fr/",
  "title": "ARM | Private Office",
  "desc": "ARM – Private Office de Roman Haller à Zermatt. Je prépare des biens hôteliers et résidentiels pour les investisseurs et les exploitants et je trouve des biens selon un profil de recherche. Point fort Suisse et Alpes, mandants d'Europe, du Golfe et d'ailleurs.",
  "nav": [("#activites", "Activités"), ("#approche", "Approche"), ("#a-propos", "À propos"), ("#origines", "Origines"), ("#contact", "Contact")],
  "ids": ["activites", "approche", "a-propos", "origines", "contact"],
  "home": "ARM – Private Office, page d'accueil",
  "h1": "Private Office",
  "sub": "Je prépare des biens hôteliers et résidentiels pour les investisseurs et les exploitants et je les conduis jusqu'à la décision.",
  "lead": "D'un bien ou d'un projet, je fais une base sur laquelle investisseurs et exploitants peuvent décider: concept, structure et dossier. Sur mandat écrit avec retainer, je trouve des biens selon un profil de recherche. J'investis aussi moi-même, je calcule donc comme un propriétaire.",
  "lead2": "Hôtels et resorts, managed apartments et logements exploités, branded residences, workation, sites à usage mixte et les lieux auxquels ils appartiennent. Mon point fort, c'est la Suisse et les Alpes. Je travaille pour des investisseurs et des exploitants de Suisse, d'Europe, du Golfe et d'ailleurs.",
  "h_work": "Ce que je fais",
  "lex": "En Suisse, les hôtels échappent en principe à la Lex Koller, les parts résidentielles non. Chaque cas est vérifié avec un avocat.",
  "h_way": "Comment je travaille",
  "way": [
    ("Discret.", "Noms, chiffres et intentions restent chez les personnes concernées. Je ne publie pas mes mandats."),
    ("Depuis Zermatt.", "Basé à Zermatt, avec des mandants en Suisse, en Europe, dans le Golfe et ailleurs."),
    ("Par écrit.", "Chaque mandat est convenu par écrit, avec un prix fixe ou un retainer et un rapport régulier. Aucune rémunération de tiers à l'insu du mandant."),
    ("Pour le mandant.", "Ce que je trouve sous mandat appartient au mandant. Si un investissement personnel touche un mandat, je le déclare."),
    ("Sur recommandation.", "La plupart des mandats commencent par la recommandation de quelqu'un qui connaît mon travail."),
  ],
  "h_about": "À propos",
  "about": [
    "Je suis Roman Haller et je vis à Zermatt depuis le début des années 1990. Pendant 13 ans, j'ai été membre de la direction générale du groupe hôtelier de la Bourgeoisie de Zermatt, responsable du revenue, du marketing et de la vente et du repositionnement d'hôtels et de restaurants. Pendant six ans, j'ai siégé au conseil d'administration de Gornergrat Experience AG.",
    "Depuis, j'ai porté et accompagné des projets pour des communes, des destinations et des maîtres d'ouvrage dans toute la Suisse, de la faisabilité au concept.",
    "J'investis aussi moi-même. Comme propriétaire, j'ai transformé l'ancien site industriel d'Arm AG à Biglen en appartements-ateliers entre 2015 et 2020, environ 3'000 m³ et CHF 8 millions, puis je l'ai vendu. Je connais donc un projet aussi du côté de celui qui y engage son argent.",
    "J'ai fait un apprentissage de menuisier. Je suis alumnus de l'IMD Business School.",
  ],
  "h_origin": "Depuis 1865",
  "origin": "En 1865, Friedrich Arm fonde à Biglen, près de Berne, un atelier de peignes à tisser. Cinq générations y ont construit des métiers à tisser. J'ai repris Arm AG en 2013; aujourd'hui, c'est mon private office à Zermatt. Le nom est resté.",
  "h_contact": "Contact",
  "contact_lead": "Chaque entretien reste confidentiel.",
  "pulse_hint": ("/fr/pulse/", "Swiss Alpine Hospitality Capital Pulse 2027", ": cinq questions pour investisseurs et exploitants, participation jusqu'à mi-janvier."),
  "mail_subject": "Demande via arm.swiss",
  "country": "Suisse",
  "imprint": ("Mentions légales", "/fr/mentions-legales/"), "privacy": ("Protection des données", "/fr/protection-des-donnees/"),
  "back": "Retour à la page d'accueil",
  "notfound_t": "Page introuvable",
  "notfound": "Cette page n'existe pas ou plus.",
},
}

LEGAL = {
"en": {
  "imprint": ("Imprint", [
    ("Arm AG", f"Unterer Mattenweg 11<br>3920 Zermatt<br>Switzerland<br>Phone <a href=\"tel:{TEL_HREF}\">{TEL}</a><br>E-mail <a href=\"mailto:{MAIL}\">{MAIL}</a>"),
    ("Register", "Commercial register of the Canton of Valais<br>UID CHE-101.346.536<br>Responsible for content: Roman Haller"),
    ("No offer", "The content of this website is for information only. It is not an offer, not investment advice and not legal or tax advice."),
    ("Liability", "The content of this website has been prepared with care. No guarantee is given as to its accuracy, completeness or currency. Arm AG is not responsible for the content of external websites linked from this site."),
    ("Copyright", "Texts and the ARM monogram are protected. Any use beyond the limits of copyright law requires the prior written consent of Arm AG."),
  ]),
  "privacy": ("Privacy", [
    ("Controller", f"Arm AG, Unterer Mattenweg 11, 3920 Zermatt, Switzerland, <a href=\"mailto:{MAIL}\">{MAIL}</a>"),
    ("This website", "This website sets no cookies, uses no analytics or tracking tools and loads no fonts or content from third parties. On the survey pages, answers are only transmitted when you press Send, directly to the form service of HubSpot (see below)."),
    ("Hosting", "The website is hosted on GitHub Pages (GitHub Inc., USA). When a page is requested, GitHub processes technically necessary data such as the IP address, time and requested page in order to deliver and protect the site. This data may be processed in the United States."),
    ("E-mail and phone", "If you write or call, Arm AG uses your details only to handle your enquiry. E-mail is provided by Microsoft 365. Data is not passed on to third parties without your consent unless the law requires it."),
    ("Business contacts", "Arm AG keeps the professional contact details of investors, family offices, operators, owners, developers and institutions in order to bring them together for projects. The details come from earlier contact or from public professional sources such as company websites, commercial registers, trade media and LinkedIn: name, company, function, business e-mail address and phone number. The basis is Arm AG’s legitimate interest in professional exchange."),
    ("Invitations and survey", "Arm AG occasionally invites these contacts by e-mail or LinkedIn, for example to the Swiss Alpine Hospitality Capital Pulse and to closed door roundtables. Invitations are sent without open or click tracking. Answers to a survey are used only for its evaluation and for invitations to the related events. Results are shared with participants in aggregated, anonymous form only; individual answers are not passed on."),
    ("Service providers", "Contacts and survey answers are kept in HubSpot (HubSpot Ireland Ltd., data centre in the EU). E-mail invitations are sent via lemlist (lempire SAS, France). Anyone who books a call does so on a HubSpot Meetings page; the appointment then goes to Arm AG’s Microsoft 365 calendar. These providers process data on behalf of Arm AG. Some of them or their subcontractors may process data outside Switzerland and the EU, including in the United States; Arm AG chooses providers that offer adequate safeguards such as the EU standard contractual clauses."),
    ("Objection", f"You can object to further messages at any time: a short reply to the e-mail, the unsubscribe link in it or a message to <a href=\"mailto:{MAIL}\">{MAIL}</a> is enough. Your address is then blocked for further invitations."),
    ("Retention", "Data is kept as long as it is needed for these purposes or a business relationship exists, and is then deleted. On request it is deleted earlier."),
    ("Your rights", f"Under the Swiss Federal Act on Data Protection (FADP) you may request information about your data, its correction or its deletion. Persons in the EU also have the rights under the GDPR, including the right to lodge a complaint with a supervisory authority. Please write to <a href=\"mailto:{MAIL}\">{MAIL}</a>."),
    ("Version", "29 November 2026"),
  ]),
},
"de": {
  "imprint": ("Impressum", [
    ("Arm AG", f"Unterer Mattenweg 11<br>3920 Zermatt<br>Schweiz<br>Telefon <a href=\"tel:{TEL_HREF}\">{TEL}</a><br>E-Mail <a href=\"mailto:{MAIL}\">{MAIL}</a>"),
    ("Handelsregister", "Handelsregister des Kantons Wallis<br>UID CHE-101.346.536<br>Verantwortlich für den Inhalt: Roman Haller"),
    ("Kein Angebot", "Die Inhalte dieser Website dienen der Information. Sie sind kein Angebot, keine Anlageempfehlung und keine Rechts- oder Steuerauskunft."),
    ("Haftung", "Die Inhalte dieser Website sind mit Sorgfalt erstellt. Für Richtigkeit, Vollständigkeit und Aktualität besteht keine Gewähr. Für die Inhalte verlinkter Websites ist die Arm AG nicht verantwortlich."),
    ("Urheberrecht", "Texte und das ARM-Monogramm sind geschützt. Jede Verwendung über das Urheberrecht hinaus braucht die vorgängige schriftliche Zustimmung der Arm AG."),
  ]),
  "privacy": ("Datenschutz", [
    ("Verantwortlich", f"Arm AG, Unterer Mattenweg 11, 3920 Zermatt, Schweiz, <a href=\"mailto:{MAIL}\">{MAIL}</a>"),
    ("Diese Website", "Diese Website setzt keine Cookies, verwendet keine Analyse- oder Trackingwerkzeuge und lädt keine Schriften oder Inhalte von Dritten. Auf den Seiten der Umfrage gehen die Antworten erst mit «Absenden» weg, direkt an den Formulardienst von HubSpot (siehe unten)."),
    ("Hosting", "Die Website liegt bei GitHub Pages (GitHub Inc., USA). Beim Aufruf verarbeitet GitHub technisch notwendige Daten wie IP-Adresse, Zeitpunkt und aufgerufene Seite, um die Seite auszuliefern und zu schützen. Diese Daten können in den USA bearbeitet werden."),
    ("E-Mail und Telefon", "Wer schreibt oder anruft, dessen Angaben verwendet die Arm AG nur, um die Anfrage zu bearbeiten. Die E-Mails laufen über Microsoft 365. Ohne Einwilligung gehen keine Daten an Dritte, ausser das Gesetz verlangt es."),
    ("Geschäftskontakte", "Die Arm AG führt die beruflichen Kontaktdaten von Investoren, Family Offices, Betreibern, Eigentümern, Entwicklern und Institutionen, um sie für Projekte zusammenzubringen. Die Angaben stammen aus früherem Kontakt oder aus öffentlichen beruflichen Quellen wie Firmenwebsites, Handelsregister, Fachmedien und LinkedIn: Name, Firma, Funktion, geschäftliche E-Mail-Adresse und Telefonnummer. Grundlage ist das berechtigte Interesse der Arm AG am beruflichen Austausch."),
    ("Einladungen und Umfrage", "Die Arm AG lädt diese Kontakte gelegentlich per E-Mail oder LinkedIn ein, zum Beispiel zum Swiss Alpine Hospitality Capital Pulse und zu Closed Door Roundtables. Die Einladungen gehen ohne Öffnungs- und Klickmessung hinaus. Antworten auf eine Umfrage dienen nur der Auswertung und der Einladung zu den zugehörigen Anlässen. Ergebnisse erhalten die Teilnehmenden nur zusammengefasst und anonym, einzelne Antworten gehen nicht weiter."),
    ("Dienstleister", "Kontakte und Antworten liegen in HubSpot (HubSpot Ireland Ltd., Rechenzentrum in der EU). E-Mail-Einladungen gehen über lemlist (lempire SAS, Frankreich) hinaus. Wer ein Gespräch bucht, tut das auf einer Seite von HubSpot Meetings; der Termin geht danach in den Kalender der Arm AG bei Microsoft 365. Diese Dienstleister bearbeiten die Daten im Auftrag der Arm AG. Einzelne von ihnen oder ihre Unterauftragnehmer können Daten ausserhalb der Schweiz und der EU bearbeiten, auch in den USA; die Arm AG wählt Dienstleister mit angemessenen Garantien wie den Standardvertragsklauseln der EU."),
    ("Widerspruch", f"Weiteren Nachrichten können Sie jederzeit widersprechen: Es genügt eine kurze Antwort auf die E-Mail, der Abmeldelink darin oder eine Nachricht an <a href=\"mailto:{MAIL}\">{MAIL}</a>. Ihre Adresse wird dann für weitere Einladungen gesperrt."),
    ("Aufbewahrung", "Die Daten bleiben so lange gespeichert, wie es für diese Zwecke nötig ist oder eine Geschäftsbeziehung besteht, und werden danach gelöscht. Auf Wunsch früher."),
    ("Ihre Rechte", f"Nach dem Datenschutzgesetz (DSG) können Sie Auskunft über Ihre Daten, deren Berichtigung oder Löschung verlangen. Personen in der EU haben zudem die Rechte nach der DSGVO, einschliesslich einer Beschwerde bei einer Aufsichtsbehörde. Schreiben Sie an <a href=\"mailto:{MAIL}\">{MAIL}</a>."),
    ("Stand", "29. November 2026"),
  ]),
},
"fr": {
  "imprint": ("Mentions légales", [
    ("Arm AG", f"Unterer Mattenweg 11<br>3920 Zermatt<br>Suisse<br>Téléphone <a href=\"tel:{TEL_HREF}\">{TEL}</a><br>E-mail <a href=\"mailto:{MAIL}\">{MAIL}</a>"),
    ("Registre du commerce", "Registre du commerce du canton du Valais<br>IDE CHE-101.346.536<br>Responsable du contenu: Roman Haller"),
    ("Pas d'offre", "Le contenu de ce site sert à l'information. Il ne constitue ni une offre, ni une recommandation de placement, ni un renseignement juridique ou fiscal."),
    ("Responsabilité", "Le contenu de ce site a été établi avec soin. Aucune garantie n'est donnée quant à son exactitude, son exhaustivité et son actualité. Arm AG n'est pas responsable du contenu des sites liés."),
    ("Droit d'auteur", "Les textes et le monogramme ARM sont protégés. Toute utilisation au-delà des limites du droit d'auteur requiert l'accord écrit préalable d'Arm AG."),
  ]),
  "privacy": ("Protection des données", [
    ("Responsable", f"Arm AG, Unterer Mattenweg 11, 3920 Zermatt, Suisse, <a href=\"mailto:{MAIL}\">{MAIL}</a>"),
    ("Ce site", "Ce site ne dépose aucun cookie, n'utilise aucun outil d'analyse ou de suivi et ne charge ni polices ni contenus de tiers. Sur les pages de l'enquête, les réponses ne partent qu'avec «Envoyer», directement vers le service de formulaires de HubSpot (voir plus bas)."),
    ("Hébergement", "Le site est hébergé par GitHub Pages (GitHub Inc., Etats-Unis). Lors de l'appel d'une page, GitHub traite les données techniquement nécessaires comme l'adresse IP, l'heure et la page demandée, afin de livrer et de protéger le site. Ces données peuvent être traitées aux Etats-Unis."),
    ("E-mail et téléphone", "Si vous écrivez ou appelez, Arm AG utilise vos données uniquement pour traiter votre demande. Les e-mails passent par Microsoft 365. Aucune donnée n'est transmise à des tiers sans votre accord, sauf si la loi l'exige."),
    ("Contacts professionnels", "Arm AG gère les coordonnées professionnelles d'investisseurs, de family offices, d'exploitants, de propriétaires, de développeurs et d'institutions afin de les réunir autour de projets. Ces données proviennent d'un contact antérieur ou de sources professionnelles publiques comme les sites d'entreprises, le registre du commerce, la presse spécialisée et LinkedIn: nom, société, fonction, adresse e-mail et numéro de téléphone professionnels. La base est l'intérêt légitime d'Arm AG à l'échange professionnel."),
    ("Invitations et enquête", "Arm AG invite parfois ces contacts par e-mail ou LinkedIn, par exemple au Swiss Alpine Hospitality Capital Pulse et à des Closed Door Roundtables. Les invitations partent sans mesure d'ouverture ni de clics. Les réponses à une enquête servent uniquement à son évaluation et à l'invitation aux événements correspondants. Les participants reçoivent les résultats sous forme agrégée et anonyme seulement; les réponses individuelles ne sont pas transmises."),
    ("Prestataires", "Les contacts et les réponses sont conservés dans HubSpot (HubSpot Ireland Ltd., centre de données dans l'UE). Les invitations par e-mail partent via lemlist (lempire SAS, France). Qui réserve un entretien le fait sur une page HubSpot Meetings; le rendez-vous est ensuite inscrit dans l'agenda Microsoft 365 d'Arm AG. Ces prestataires traitent les données sur mandat d'Arm AG. Certains d'entre eux ou leurs sous-traitants peuvent traiter des données hors de Suisse et de l'UE, y compris aux Etats-Unis; Arm AG choisit des prestataires offrant des garanties adéquates comme les clauses contractuelles types de l'UE."),
    ("Opposition", f"Vous pouvez vous opposer à tout moment à d'autres messages: une brève réponse à l'e-mail, le lien de désinscription qu'il contient ou un message à <a href=\"mailto:{MAIL}\">{MAIL}</a> suffit. Votre adresse est alors bloquée pour toute nouvelle invitation."),
    ("Conservation", "Les données sont conservées aussi longtemps que nécessaire à ces fins ou tant qu'une relation d'affaires existe, puis supprimées. Sur demande, plus tôt."),
    ("Vos droits", f"Selon la loi fédérale sur la protection des données (LPD), vous pouvez demander des renseignements sur vos données, leur rectification ou leur suppression. Les personnes dans l'UE disposent en outre des droits prévus par le RGPD, y compris celui de déposer une plainte auprès d'une autorité de contrôle. Ecrivez à <a href=\"mailto:{MAIL}\">{MAIL}</a>."),
    ("Version", "29 novembre 2026"),
  ]),
},
}
LEGAL_PATH = {"en": {"imprint": "/legal-notice/", "privacy": "/privacy-policy/"},
              "de": {"imprint": "/de/impressum/", "privacy": "/de/datenschutz/"},
              "fr": {"imprint": "/fr/mentions-legales/", "privacy": "/fr/protection-des-donnees/"}}
HOME_PATHS = {"de": "/de/", "en": "/", "fr": "/fr/"}
LANG_NAMES = {"de": "Deutsch", "en": "English", "fr": "Français"}

def svg(name):
    return open(os.path.join(HERE, "assets", name)).read().strip()

def head(t, title, desc, path, alt_paths):
    alts = "".join(f'<link rel="alternate" hreflang="{h}" href="{BASE}{p}">' for h, p in alt_paths)
    return f"""<!doctype html>
<html lang="{t['lang']}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{E(title)}</title>
<meta name="description" content="{E(desc)}">
<link rel="canonical" href="{BASE}{path}">
{alts}
<link rel="icon" href="/favicon.svg" type="image/svg+xml">
<link rel="icon" href="/favicon-32.png" sizes="32x32" type="image/png">
<link rel="apple-touch-icon" href="/apple-touch-icon.png">
<meta name="theme-color" content="#FFFFFF">
<meta property="og:type" content="website">
<meta property="og:site_name" content="ARM – Private Office">
<meta property="og:title" content="{E(title)}">
<meta property="og:description" content="{E(desc)}">
<meta property="og:url" content="{BASE}{path}">
<meta property="og:image" content="{BASE}/img/og.png">
<meta property="og:image:width" content="1200"><meta property="og:image:height" content="630">
<meta property="og:image:alt" content="ARM monogram">
<meta name="twitter:card" content="summary_large_image">
<link rel="stylesheet" href="/style.css?v={CSS_V}">
</head>
<body>
<a class="skip" href="#main">{ {'en':'Skip to content','de-CH':'Zum Inhalt'}.get(t['lang'],'Aller au contenu') }</a>
"""

def header(t, nav=True, langs=None, dark=False):
    links = "".join(f'<a href="{t["path"]}{h}">{E(l)}</a>' for h, l in t["nav"]) if nav else ""
    cur = t["lang"][:2]
    langs = langs or HOME_PATHS
    lang_links = "".join(f'<a class="lang" href="{langs[l]}" hreflang="{l}" lang="{l}" title="{LANG_NAMES[l]}">{l.upper()}</a>'
                         for l in ("de", "en", "fr") if l != cur and l in langs)
    mark = svg('monogramm-weiss.svg') if dark else svg('monogramm.svg')
    cls = "top top-dark" if dark else "top"
    return f"""<header class="{cls}"><div class="wrap top-in">
<a class="mark" href="{t['path']}" aria-label="{E(t['home'])}">{mark}</a>
<nav class="nav" aria-label="{ {'en':'Main','de':'Hauptnavigation'}.get(cur,'Navigation principale') }">{links}<span class="nav-l">{lang_links}</span></nav>
</div></header>
"""

def footer(t, lang):
    im, pr = t["imprint"], t["privacy"]
    return f"""<footer class="foot"><div class="wrap foot-in">
<p>{ADDR} · {t['country']}</p>
<p class="foot-links"><a href="{im[1]}">{im[0]}</a><a href="{pr[1]}">{pr[0]}</a><a href="{LINKEDIN}" rel="noopener">LinkedIn</a></p>
</div></footer>
</body>
</html>
"""

def jsonld():
    d = {"@context": "https://schema.org", "@type": "Organization", "name": "ARM – Private Office",
         "legalName": "Arm AG", "url": BASE + "/", "logo": BASE + "/img/arm-monogramm-512.png",
         "foundingDate": "1865", "email": MAIL, "telephone": TEL,
         "address": {"@type": "PostalAddress", "streetAddress": "Unterer Mattenweg 11", "postalCode": "3920",
                     "addressLocality": "Zermatt", "addressRegion": "VS", "addressCountry": "CH"},
         "sameAs": [LINKEDIN]}
    return f'<script type="application/ld+json">{json.dumps(d, ensure_ascii=False)}</script>\n'

def home(lang):
    t = T[lang]; f = FIELDS[lang]; ids = t["ids"]
    cards = "".join(
        f'<li class="field"><h3>{n}</h3><p class="who">{E(w)}</p><p>{E(x)}</p></li>'
        for n, w, x in f)
    way = "".join(f'<li><h3>{E(k)}</h3><p>{E(v)}</p></li>' for k, v in t["way"])
    about = "".join(f'<p>{E(x)}</p>' for x in t["about"])
    mailto = f"mailto:{MAIL}?subject={urllib.parse.quote(t['mail_subject'])}"
    alts = [("en", "/"), ("de", "/de/"), ("fr", "/fr/"), ("x-default", "/")]
    return (head(t, t["title"], t["desc"], t["path"], alts) + f"""<div class="hero">
""" + header(t, dark=True) + f"""<div class="wrap hero-in">
<h1>{t['h1']}</h1>
<p class="sub">{E(t['sub'])}</p>
</div>
</div>
<main id="main">
<section class="intro"><div class="wrap grid">
<p class="statement">{E(t['lead'])}</p>
<p class="statement-2">{E(t['lead2'])}</p>
</div></section>

<section class="sec" id="{ids[0]}"><div class="wrap">
<h2 class="h2">{E(t['h_work'])}</h2>
<ul class="fields">{cards}</ul>
<p class="note">{E(t['lex'])}</p>
</div></section>

<section class="sec sec-grey" id="{ids[1]}"><div class="wrap grid">
<h2 class="h2 col-a">{E(t['h_way'])}</h2>
<ul class="way col-b">{way}</ul>
</div></section>

<section class="sec about" id="{ids[2]}"><div class="wrap grid">
<h2 class="h2 col-a">{E(t['h_about'])}</h2>
<div class="about-t col-b">{about}</div>
</div></section>

<section class="origin" id="{ids[3]}"><div class="wrap grid">
<h2 class="origin-h col-a">{E(t['h_origin'])}</h2>
<p class="origin-t col-b">{E(t['origin'])}</p>
</div></section>

<section class="sec contact" id="{ids[4]}"><div class="wrap grid">
<h2 class="h2 col-a">{E(t['h_contact'])}</h2>
<div class="col-b">
<p class="contact-lead">{E(t['contact_lead'])}</p>
<p class="mail"><a href="{mailto}">{MAIL}</a></p>
<p class="phone"><a href="tel:{TEL_HREF}">{TEL}</a></p>
<p class="who-c">Roman Haller</p>
{f'<p class="pulse-hint"><a href="{t["pulse_hint"][0]}">{E(t["pulse_hint"][1])}</a>{E(t["pulse_hint"][2])}</p>' if t.get("pulse_hint") else ""}
</div>
</div></section>
</main>
""" + jsonld() + footer(t, lang))

def legal(lang, kind):
    t = T[lang]; title, blocks = LEGAL[lang][kind]
    path = LEGAL_PATH[lang][kind]
    langs = {l: LEGAL_PATH[l][kind] for l in ("de", "en", "fr")}
    alts = [(l, LEGAL_PATH[l][kind]) for l in ("en", "de", "fr")]
    body = "".join(f'<div class="grid row"><h2 class="row-h col-a">{E(h)}</h2><p class="col-b">{b}</p></div>' for h, b in blocks)
    return (head(t, f"{title} | ARM", f"{title}, Arm AG, Zermatt", path, alts).replace(
        '<meta property="og:type"', '<meta name="robots" content="noindex,follow">\n<meta property="og:type"', 1)
        + header(t, nav=False, langs=langs) + f"""<main id="main">
<section class="page-head"><div class="wrap"><h1>{E(title)}</h1></div></section>
<section class="legal"><div class="wrap">{body}
<div class="grid row"><p class="col-b"><a href="{t['path']}">{E(t['back'])}</a></p></div>
</div></section>
</main>
""" + footer(t, lang))

def notfound():
    t = T["en"]; d = T["de"]
    return (head(t, "Page not found | ARM", t["notfound"], "/404.html", []).replace(
        '<meta property="og:type"', '<meta name="robots" content="noindex">\n<meta property="og:type"', 1)
        + header(t, nav=False) + f"""<main id="main">
<section class="page-head"><div class="wrap">
<h1>{t['notfound_t']}</h1>
<p class="sub-l">{t['notfound']}</p>
<p class="sub-l" lang="de">{d['notfound']}</p>
<p class="back"><a href="/">{t['back']}</a></p>
</div></section>
</main>
""" + footer(t, "en"))


# Umfrage «Swiss Alpine Hospitality Capital Pulse 2027» (29.11.2026).
# Die Seite sendet direkt an die bestehenden HubSpot-Formulare (Portal 147054666),
# Feldnamen und Werte = HubSpot-Eigenschaften. Keine Cookies, kein Tracking-Skript.
HS_PORTAL = "147054666"
PULSE_FORMS = {"de": "deda8cc1-273c-4494-a484-f13e70b56f23",
               "en": "75f5e69f-876f-402f-ad54-bef160a70949",
               "fr": "196fc6a8-e2d4-4a8f-8482-32f1090d220e"}
PULSE_MEETING = "https://meetings-eu1.hubspot.com/roman-haller/pulse-2027-20-minuten"
PULSE_PATHS = {"en": "/pulse/", "de": "/de/pulse/", "fr": "/fr/pulse/"}
PULSE_VALUES = {
  "pulse_2027_asset_types": ["operating_hotel", "hotel_project", "aparthotel_serviced_apartments", "branded_residences"],
  "pulse_2027_regions": ["valais", "graubunden", "bernese_oberland", "central_switzerland", "lake_geneva_romandie", "ticino", "swiss_cities", "alps_abroad"],
  "pulse_2027_equity_ticket": ["under_5m", "p_5_to_15m", "p_15_to_40m", "p_40_to_100m", "over_100m"],
  "pulse_2027_structure": ["asset_deal", "share_deal", "lease_operation", "co_investment", "financing"],
  "pulse_2027_barriers": ["prices", "no_operator", "lex_koller", "second_homes_act", "returns", "no_access", "other"],
}
PULSE = {
"de": {
  "path": "/de/pulse/", "title": "Swiss Alpine Hospitality Capital Pulse 2027",
  "lead": "Fünf kurze Fragen, rund zwei Minuten. Die Auswertung erhalten nur die Teilnehmenden, einzelne Antworten bleiben vertraulich und werden nicht weitergegeben.",
  "lead2": "Anfang 2027 lade ich wieder zu Closed Door Roundtables für Family Offices und Investoren ein, in Genf und Zürich, je rund zehn Personen. Wer dabei sein möchte, kann das unten ankreuzen.",
  "about": "Zu Ihnen", "req": "Pflichtfeld", "multi": "Mehrere Antworten möglich",
  "f": {"firstname": "Vorname", "lastname": "Nachname", "email": "E-Mail", "company": "Firma"},
  "q": [
    ("pulse_2027_asset_types", "checkbox", "Welche Objektarten interessieren Sie in den nächsten 24 Monaten?",
     ["Bestehendes Hotel in Betrieb", "Hotelprojekt", "Aparthotel, Serviced Apartments, bewirtschaftete Ferienwohnungen", "Branded Residences"]),
    ("pulse_2027_regions", "checkbox", "In welchen Regionen?",
     ["Wallis", "Graubünden", "Berner Oberland", "Zentralschweiz", "Genferseeregion / Romandie", "Tessin", "Schweizer Städte", "Alpen im Ausland"]),
    ("pulse_2027_equity_ticket", "radio", "Anlagevolumen pro Objekt?",
     ["Unter CHF 5 Mio.", "CHF 5 bis 15 Mio.", "CHF 15 bis 40 Mio.", "CHF 40 bis 100 Mio.", "Über CHF 100 Mio."]),
    ("pulse_2027_structure", "checkbox", "Bevorzugte Struktur?",
     ["Asset Deal", "Share Deal", "Pacht oder Betrieb", "Co-Investment", "Finanzierung"]),
    ("pulse_2027_barriers", "checkbox", "Was hält Sie heute am meisten ab?",
     ["Preise", "Kein passender Betreiber", "Lex Koller", "Zweitwohnungsgesetz", "Rendite", "Kein Zugang zu Objekten", "Anderes"]),
  ],
  "other": "Anderes oder Ergänzung (optional)",
  "call": "Gerne ein kurzes Gespräch mit Roman Haller",
  "note": "Ihre Angaben verwende ich nur für den Pulse und die Einladung zu den Roundtables. Ausgewertet wird anonym, nichts geht an Dritte. Möchten Sie nichts mehr von mir erhalten, genügt eine kurze Antwort auf meine Mail.",
  "privacy_l": "Datenschutz",
  "send": "Absenden", "sending": "Senden läuft",
  "thanks_h": "Danke.",
  "thanks": "Ihre Antworten sind angekommen. Die Auswertung schicke ich Ihnen Anfang 2027.",
  "rt": "Ich möchte zu einem Closed Door Roundtable eingeladen werden",
  "rt_done": "Die Einladung zum Closed Door Roundtable folgt separat.",
  "err_mail": "Bitte eine gültige E-Mail-Adresse angeben.",
  "err": "Das hat nicht geklappt. Bitte nochmals versuchen oder direkt an rh@arm.swiss schreiben.",
  "nojs": "Für das Absenden braucht diese Seite JavaScript. Sie können mir Ihre Antworten auch an rh@arm.swiss schreiben.",
  "book": "Sie möchten ein kurzes Gespräch. Wählen Sie direkt einen Termin, 20 Minuten per Teams.",
  "book_b": "Termin wählen",
  "lang_name": "Deutsch",
},
"en": {
  "path": "/pulse/", "title": "Swiss Alpine Hospitality Capital Pulse 2027",
  "lead": "Five short questions, about two minutes. Only participants receive the results, and individual answers remain confidential and are not passed on.",
  "lead2": "In early 2027 I am again hosting Closed Door Roundtables for family offices and investors in Geneva and Zurich, each with around ten people. If you would like to join, tick the box below.",
  "about": "About you", "req": "required", "multi": "More than one answer possible",
  "f": {"firstname": "First name", "lastname": "Last name", "email": "E-mail", "company": "Company"},
  "q": [
    ("pulse_2027_asset_types", "checkbox", "Which asset types interest you over the next 24 months?",
     ["Operating hotel", "Hotel project", "Aparthotel, serviced apartments, managed holiday apartments", "Branded residences"]),
    ("pulse_2027_regions", "checkbox", "Which regions?",
     ["Valais", "Graubünden", "Bernese Oberland", "Central Switzerland", "Lake Geneva / Romandie", "Ticino", "Swiss cities", "Alps abroad"]),
    ("pulse_2027_equity_ticket", "radio", "Investment volume per asset?",
     ["Under CHF 5m", "CHF 5m to 15m", "CHF 15m to 40m", "CHF 40m to 100m", "Over CHF 100m"]),
    ("pulse_2027_structure", "checkbox", "Preferred structure?",
     ["Asset deal", "Share deal", "Lease or operation", "Co-investment", "Financing"]),
    ("pulse_2027_barriers", "checkbox", "What holds you back most today?",
     ["Prices", "No suitable operator", "Lex Koller", "Second Homes Act", "Returns", "No access to assets", "Other"]),
  ],
  "other": "Other or comment (optional)",
  "call": "I would welcome a short call with Roman Haller",
  "note": "I use your details only for the Pulse and the invitation to the roundtables. Answers are evaluated anonymously and nothing goes to third parties. If you would rather not hear from me again, a short reply to my e-mail is enough.",
  "privacy_l": "Privacy policy",
  "send": "Send", "sending": "Sending",
  "thanks_h": "Thank you.",
  "thanks": "Your answers have arrived. I will send you the results in early 2027.",
  "rt": "I would like to be invited to a Closed Door Roundtable",
  "rt_done": "The invitation to the Closed Door Roundtable will follow separately.",
  "err_mail": "Please enter a valid e-mail address.",
  "err": "That did not work. Please try again or write to rh@arm.swiss.",
  "nojs": "This page needs JavaScript to send your answers. You can also write them to me at rh@arm.swiss.",
  "book": "You would like a short call. Choose a time directly, 20 minutes on Teams.",
  "book_b": "Choose a time",
  "lang_name": "English",
},
"fr": {
  "path": "/fr/pulse/", "title": "Swiss Alpine Hospitality Capital Pulse 2027",
  "lead": "Cinq questions courtes, environ deux minutes. Seuls les participants reçoivent les résultats, et les réponses individuelles restent confidentielles et ne sont pas transmises.",
  "lead2": "Début 2027, j'organise à nouveau des Closed Door Roundtables pour family offices et investisseurs à Genève et à Zurich, avec une dizaine de personnes chacun. Si vous souhaitez y participer, cochez la case ci-dessous.",
  "about": "Vous", "req": "obligatoire", "multi": "Plusieurs réponses possibles",
  "f": {"firstname": "Prénom", "lastname": "Nom", "email": "E-mail", "company": "Société"},
  "q": [
    ("pulse_2027_asset_types", "checkbox", "Quels types d'objets vous intéressent ces 24 prochains mois?",
     ["Hôtel en exploitation", "Projet hôtelier", "Aparthotel, appartements avec services, appartements de vacances gérés", "Branded residences"]),
    ("pulse_2027_regions", "checkbox", "Dans quelles régions?",
     ["Valais", "Grisons", "Oberland bernois", "Suisse centrale", "Région lémanique / Romandie", "Tessin", "Villes suisses", "Alpes à l'étranger"]),
    ("pulse_2027_equity_ticket", "radio", "Volume d'investissement par objet?",
     ["Moins de CHF 5 mio", "CHF 5 à 15 mio", "CHF 15 à 40 mio", "CHF 40 à 100 mio", "Plus de CHF 100 mio"]),
    ("pulse_2027_structure", "checkbox", "Structure préférée?",
     ["Asset deal", "Share deal", "Bail ou exploitation", "Co-investissement", "Financement"]),
    ("pulse_2027_barriers", "checkbox", "Qu'est-ce qui vous retient le plus aujourd'hui?",
     ["Prix", "Pas d'exploitant adéquat", "Lex Koller", "Loi sur les résidences secondaires", "Rendement", "Pas d'accès aux objets", "Autre"]),
  ],
  "other": "Autre ou commentaire (facultatif)",
  "call": "Je souhaite un bref entretien avec Roman Haller",
  "note": "J'utilise vos données uniquement pour le Pulse et l'invitation aux roundtables. L'évaluation est anonyme, rien n'est transmis à des tiers. Si vous ne souhaitez plus recevoir de messages de ma part, une brève réponse à mon e-mail suffit.",
  "privacy_l": "Protection des données",
  "send": "Envoyer", "sending": "Envoi en cours",
  "thanks_h": "Merci.",
  "thanks": "Vos réponses sont bien arrivées. Je vous envoie les résultats début 2027.",
  "rt": "Je souhaite être invité à un Closed Door Roundtable",
  "rt_done": "L'invitation au Closed Door Roundtable suivra séparément.",
  "err_mail": "Merci d'indiquer une adresse e-mail valide.",
  "err": "L'envoi n'a pas abouti. Merci de réessayer ou de m'écrire à rh@arm.swiss.",
  "nojs": "Cette page a besoin de JavaScript pour l'envoi. Vous pouvez aussi m'écrire vos réponses à rh@arm.swiss.",
  "book": "Vous souhaitez un bref entretien. Choisissez directement un créneau, 20 minutes sur Teams.",
  "book_b": "Choisir un créneau",
  "lang_name": "Français",
},
}

PULSE_JS = """<script>
(function(){
var f=document.getElementById('pulse');if(!f)return;
var st=document.getElementById('pulse-status'),btn=f.querySelector('button[type=submit]'),done=document.getElementById('pulse-done');
f.addEventListener('submit',function(e){
 e.preventDefault();st.textContent='';
 var m=f.elements.email;
 if(!m.value||!m.checkValidity()){st.textContent=f.dataset.errMail;m.focus();return;}
 var fields=[],seen={};
 Array.prototype.forEach.call(f.elements,function(el){
  if(!el.name||el.type==='submit'||seen[el.name])return;
  if(el.type==='checkbox'&&el.dataset.single){if(el.checked)fields.push({objectTypeId:'0-1',name:el.name,value:'true'});seen[el.name]=1;return;}
  if(el.type==='checkbox'||el.type==='radio'){
   seen[el.name]=1;
   var v=Array.prototype.filter.call(f.querySelectorAll('input[name="'+el.name+'"]'),function(x){return x.checked;}).map(function(x){return x.value;});
   if(v.length)fields.push({objectTypeId:'0-1',name:el.name,value:v.join(';')});return;}
  seen[el.name]=1;var t=el.value.trim();if(t)fields.push({objectTypeId:'0-1',name:el.name,value:t});
 });
 btn.disabled=true;var lbl=btn.textContent;btn.textContent=f.dataset.sending;
 fetch(f.action,{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify({fields:fields,context:{pageUri:location.href.split('?')[0],pageName:document.title}})})
 .then(function(r){return r.json().catch(function(){return {};}).then(function(j){return {ok:r.ok,j:j};});})
 .then(function(x){
  if(x.ok){var c=f.elements.pulse_2027_call_requested;if(c&&c.checked){document.getElementById('pulse-book').hidden=false;}var t=f.elements.pulse_2027_roundtable_interest;if(t&&t.checked){document.getElementById('pulse-rt').hidden=false;}f.hidden=true;done.hidden=false;done.focus();window.scrollTo(0,0);return;}
  var bad=x.j&&x.j.errors&&x.j.errors.some(function(er){return /EMAIL/.test(er.errorType||'');});
  st.textContent=bad?f.dataset.errMail:f.dataset.err;btn.disabled=false;btn.textContent=lbl;
 })
 .catch(function(){st.textContent=f.dataset.err;btn.disabled=false;btn.textContent=lbl;});
});
})();
</script>
"""

def pulse(lang):
    t = T[lang]; P = PULSE[lang]
    path = P["path"]
    alts = [(l, PULSE_PATHS[l]) for l in ("en", "de", "fr")]
    langs = "".join(
        f'<a class="lang{" on" if l == lang else ""}" href="{PULSE_PATHS[l]}" hreflang="{l}" lang="{l}" title="{PULSE[l]["lang_name"]}"'
        + (' aria-current="page"' if l == lang else '') + f'>{l.upper()}</a>'
        for l in ("de", "en", "fr"))
    hdr = f"""<header class="top"><div class="wrap top-in">
<a class="mark" href="{t['path']}" aria-label="{E(t['home'])}">{svg('monogramm.svg')}</a>
<nav class="nav nav-langs" aria-label="Language">{langs}</nav>
</div></header>
"""
    def inp(name, typ="text", req=False, ac=""):
        lab = P["f"][name] + (f' <span class="req">({P["req"]})</span>' if req else "")
        return (f'<label class="fld"><span class="fld-l">{lab}</span>'
                f'<input type="{typ}" name="{name}"' + (' required' if req else '') + (f' autocomplete="{ac}"' if ac else '') + '></label>')
    rows = [f"""<div class="grid q" role="group" aria-labelledby="q0"><h2 id="q0" class="q-h col-a">{E(P['about'])}</h2>
<div class="col-b fields-2">{inp('firstname', ac='given-name')}{inp('lastname', ac='family-name')}{inp('email', 'email', True, 'email')}{inp('company', ac='organization')}</div></div>"""]
    for i, (name, kind, q, labels) in enumerate(P["q"], 1):
        vals = PULSE_VALUES[name]
        opts = "".join(f'<label class="opt"><input type="{kind}" name="{name}" value="{v}"><span>{E(l)}</span></label>' for v, l in zip(vals, labels))
        hint = f'<span class="q-hint">{E(P["multi"])}</span>' if kind == "checkbox" else ""
        extra = ""
        if name == "pulse_2027_barriers":
            extra = f'<label class="fld fld-wide"><span class="fld-l">{E(P["other"])}</span><textarea name="pulse_2027_barriers_other" rows="3"></textarea></label>'
        rows.append(f'<div class="grid q" role="group" aria-labelledby="q{i}"><h2 id="q{i}" class="q-h col-a"><span class="q-n">{i}</span>{E(q)}{hint}</h2>'
                    f'<div class="col-b opts">{opts}{extra}</div></div>')
    rows.append(f'<div class="grid q"><div class="col-b"><label class="opt opt-call"><input type="checkbox" name="pulse_2027_call_requested" value="true" data-single="1"><span>{E(P["call"])}</span></label><label class="opt opt-call"><input type="checkbox" name="pulse_2027_roundtable_interest" value="true" data-single="1"><span>{E(P["rt"])}</span></label></div></div>')
    action = f"https://api.hsforms.com/submissions/v3/integration/submit/{HS_PORTAL}/{PULSE_FORMS[lang]}"
    priv = LEGAL_PATH[lang]["privacy"]
    form = (f'<form id="pulse" class="pulse" action="{action}" method="post" novalidate '
            f'data-err="{E(P["err"])}" data-err-mail="{E(P["err_mail"])}" data-sending="{E(P["sending"])}">'
            + "".join(rows) +
            f"""<div class="grid q q-last"><div class="col-b">
<p class="p-note">{E(P['note'])} <a href="{priv}">{E(P['privacy_l'])}</a></p>
<button type="submit" class="btn">{E(P['send'])}</button>
<p id="pulse-status" class="p-status" role="alert" aria-live="assertive"></p>
<noscript><p class="p-status">{E(P['nojs'])}</p></noscript>
</div></div></form>""")
    done = f"""<div id="pulse-done" class="pulse-done" hidden tabindex="-1"><div class="grid"><div class="col-b">
<h2 class="h2">{E(P['thanks_h'])}</h2><p class="done-t">{E(P['thanks'])}</p>
<p id="pulse-rt" class="done-t" hidden>{E(P['rt_done'])}</p>
<div id="pulse-book" class="pulse-book" hidden><p class="done-t">{E(P['book'])}</p><p><a class="btn btn-link" href="{PULSE_MEETING}" target="_blank" rel="noopener">{E(P['book_b'])}</a></p></div>
<p class="done-s">Roman Haller<br>ARM – Private Office</p>
</div></div></div>"""
    h = head(t, f"{P['title']} | ARM", P["lead"] + " " + P["lead2"], path, alts).replace(
        '<meta property="og:type"', '<meta name="robots" content="noindex,nofollow">\n<meta property="og:type"', 1)
    return (h + hdr + f"""<main id="main">
<section class="page-head"><div class="wrap">
<h1 class="pulse-h1">{E(P['title'])}</h1>
<p class="sub-l">{E(P['lead'])}</p>
<p class="sub-l sub-l2">{E(P['lead2'])}</p>
</div></section>
<section class="pulse-s"><div class="wrap">{form}{done}</div></section>
</main>
""" + PULSE_JS + footer(t, lang))


def write(rel, s, relative=True):
    # Root-relative Pfade in relative umschreiben, damit die Seite auch unter
    # roman-73-hub.github.io/arm.swiss/ (Vorschau) und unter www.arm.swiss läuft.
    if relative:
        depth = rel.strip("/").count("/") + (1 if rel.strip("/") and rel.endswith("/") else 0)
        pre = "../" * depth or "./"
        s = s.replace(' href="/', ' href="' + pre).replace(' src="/', ' src="' + pre)
    p = os.path.join(OUT, rel.lstrip("/"))
    if p.endswith("/"): p += "index.html"
    os.makedirs(os.path.dirname(p), exist_ok=True)
    open(p, "w").write(s)

def main():
    os.makedirs(OUT, exist_ok=True)
    write("/", home("en")); write("/de/", home("de")); write("/fr/", home("fr"))
    for lang in ("en", "de", "fr"):
        for kind in ("imprint", "privacy"):
            write(LEGAL_PATH[lang][kind], legal(lang, kind))
    for lang in ("en", "de", "fr"):
        write(PULSE[lang]["path"], pulse(lang))
    write("/404.html", notfound(), relative=False)
    shutil.copy(os.path.join(HERE, "style.css"), os.path.join(OUT, "style.css"))
    shutil.copy(os.path.join(HERE, "assets", "favicon.svg"), os.path.join(OUT, "favicon.svg"))
    img = os.path.join(OUT, "img"); os.makedirs(img, exist_ok=True)
    for f in os.listdir(os.path.join(HERE, "assets")):
        if f.endswith(".png"):
            dst = img if f.startswith(("og", "arm-")) else OUT
            shutil.copy(os.path.join(HERE, "assets", f), os.path.join(dst, f))
    if os.environ.get("ARM_DOMAIN", "1") == "1":
        open(os.path.join(OUT, "CNAME"), "w").write("www.arm.swiss\n")
    elif os.path.exists(os.path.join(OUT, "CNAME")):
        os.remove(os.path.join(OUT, "CNAME"))
    open(os.path.join(OUT, "robots.txt"), "w").write(f"User-agent: *\nAllow: /\nSitemap: {BASE}/sitemap.xml\n")
    urls = ["/", "/de/", "/fr/"]
    sm = "".join(f"<url><loc>{BASE}{u}</loc></url>" for u in urls)
    open(os.path.join(OUT, "sitemap.xml"), "w").write(
        f'<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">{sm}</urlset>\n')
    open(os.path.join(OUT, ".nojekyll"), "w").write("")
    print("ok", OUT)

if __name__ == "__main__":
    main()
