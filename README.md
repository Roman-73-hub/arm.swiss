# arm.swiss

Website von ARM – Private Office (Arm AG, Zermatt), statisch, EN unter `/`, DE unter `/de/`, FR unter `/fr/` (FR seit 30.11.2026). Umfrage Capital Pulse 2027 unter `/pulse/`, `/de/pulse/`, `/fr/pulse/` (noindex), Hinweis darauf im Kontaktteil der drei Startseiten bis Mitte Januar 2027. Festtagsgruss Dezember 2026 unter `/festtage/`, `/de/festtage/`, `/fr/festtage/` (noindex, Funktion `festtage` in `build.py`).

- Quelle: `_quelle/build.py` (Texte), `_quelle/style.css`, `_quelle/assets/` (Monogramm, Favicon, Vorschaubild)
- Bauen: `python3 _quelle/build.py .` im Repo-Stamm (mit `ARM_DOMAIN=0` ohne CNAME, für die Vorschau unter github.io)
- Grundlage: Skill arm-brand und Design-System «ARM», Abschnitt Website; massgebend für die Texte ist `build.py`; Inhalt seit 8.12.2026 abgeleitet aus dem Grundlagendokument «Positionierung ARM» (Drive, 01.04.01 Businessplan), Ich-Form, Abschnitt «Über mich» zwischen Haltung und Herkunft
- Sprachen: Texte je Sprache in `T`, `FIELDS` und `LEGAL` in `build.py`; Französisch romand (keine Leerstelle vor `:` `?` `!`), Geschäftsfelder englisch ausser «Destinations et secteur public»
- Hosting: GitHub Pages, Domain www.arm.swiss (CNAME)
