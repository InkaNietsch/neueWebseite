# Übergabe an den Webmaster: neue Startseite inkasapientelupa.de

Stand: 16.12.2026. Diese Fassung ersetzt alle früheren Dateien. Die Seite ist fertig gebaut, schnell und für Google, lokale Suche und KI-Assistenten (ChatGPT, Claude, Perplexity, Gemini) optimiert. **Bitte alles 1:1 übernehmen, auch alle Animationen und Slider.**

Online-Vorschau: https://claude.ai/artifact/8oAQ6fuWbdCbSjEQeQLfv1

## 1. Dateien
- **webseite-paket-inka.zip:** das Paket für die Live-Seite. Inhalt:
  - `index.html`: die komplette Startseite mit allen Texten, Animationen, Slidern und Skripten
  - `img/`: 34 Bilder als WebP mit sprechenden Dateinamen (zusammen nur 2,4 MB), plus Social-Vorschaubild als JPG und Logo als PNG
  - `fonts/lora-latin.woff2`: Überschriften-Schrift lokal (kein Google-Fonts-Abruf, DSGVO-sicher)
  - `favicon.ico`, `favicon-32.png`, `apple-touch-icon.png`, `icon-192.png`
  - `robots.txt` (erlaubt Google und KI-Suchdienste), `sitemap.xml` (mit Bildern), `llms.txt` (Kurzprofil für KI-Assistenten), `.htaccess` (Komprimierung und Browser-Cache)
- **webseite-inka-komplett.html:** dieselbe Seite in einer Datei mit eingebetteten Bildern, nur zum Ansehen per Doppelklick.
- **webseite-inhalte-komplett.md:** alle Texte der Seite in Reihenfolge, zum Kopieren in Elementor.
- **anleitung-webmaster.md:** diese Anleitung.

## 2. Was alles enthalten ist und erhalten bleiben muss
1. Termin-Laufband oben (läuft langsam, zeigt nur kommende Termine; Daten im Array `EV` am Ende der index.html)
2. Rauhnächte-Balken mit Live-Countdown (25.12.2026 bis 06.01.2027)
3. Startbereich mit Foto (Gesicht nie anschneiden) und zwei Buttons
4. Tageskarte: drei Karten zum Umdrehen mit Botschaft
5. Fotostreifen „Einblicke“: zwei Reihen, laufen endlos
6. Angebotskarten (6) und Begleitungs-Finder („Welche Begleitung passt zu dir?“)
7. Über Inka, Bücherregal mit 3D-Büchern (schweben, drehen bei Hover)
8. Detailbereiche Kartenlegen, Heiltrommel, Wolfsreise, Manifestation
9. „Kraft tanken, wo die Sonne scheint“ mit Polaroid-Fotos und Sonne
10. Ablauf in 3 Schritten, Zähler (zählen hoch), Kundenstimmen-Slider (automatisch, mit Pfeilen, Punkten, Wischen)
11. Galerie-Slider, nächste Termine, FAQ (aufklappbar), Kontakt mit Rückrufformular
12. Einblend-Animationen beim Scrollen. Alle Animationen schalten sich bei „Bewegung reduzieren“ automatisch ab (Barrierefreiheit).

**Empfohlener Weg in WordPress:** Seite mit Elementor-Vorlage „Elementor Canvas“ oder „Volle Breite“ anlegen, ein HTML-Widget einfügen und den Inhalt von `<body>` aus index.html hineinkopieren. Den `<style>`-Block unter Elementor > Website-Einstellungen > Eigenes CSS (oder im HTML-Widget) einfügen, die `<script>`-Blöcke ans Ende des HTML-Widgets. Den Ordner `img/` und `fonts/` per FTP nach `/img/` und `/fonts/` im Webroot hochladen (oder in die Mediathek und die Pfade anpassen). So bleibt alles exakt wie in der Vorschau.

## 3. SEO, lokales SEO und KI-Sichtbarkeit (GEO)
- **Titel:** Kartenlegen & schamanische Begleitung in Worms | Inka Nitsch · Inkas Casa del Lobo
- **Meta-Beschreibung:** steht im `<head>`, 155 Zeichen, mit Ort, Angebot, 7 Bücher, kostenlosem Erstgespräch.
- **Canonical, Open Graph, Twitter-Card, Geo-Tags** stehen im `<head>`. In Rank Math oder Yoast dieselben Werte eintragen, damit nichts doppelt ausgegeben wird.
- **Strukturierte Daten (JSON-LD im `<head>`):** WebSite, WebPage, Person (Inka Nitsch), LocalBusiness/ProfessionalService (Praxis mit Angebotskatalog), Event (19.12. Frankenthal), 6 Bücher mit ISBN, FAQPage mit 7 Fragen. Bitte unverändert übernehmen und in Rank Math das eigene Schema für die Startseite abschalten, damit es nicht doppelt ist. Danach mit https://search.google.com/test/rich-results prüfen.
- **Alle Inhalte stehen fertig im HTML** (Angebote, Bücher, Galerie, Fotostreifen). Das ist wichtig, weil KI-Suchdienste kein JavaScript ausführen. Die Skripte bauen dieselben Inhalte nur zusätzlich für die Animationen.
- **Zähler** zeigen die echten Zahlen (963, 17, 7, 15) schon im HTML, das Hochzählen ist nur Animation.
- **robots.txt, sitemap.xml, llms.txt** ins Webroot legen. Sitemap in der Google Search Console einreichen.
- **Google-Unternehmensprofil** anlegen bzw. pflegen: gleicher Name, gleiche Adresse, gleiche Telefonnummer wie auf der Seite (NAP-Gleichheit). Das ist der wichtigste Hebel für „Kartenlegen Worms“.
- **sameAs:** sobald die Profil-Links feststehen, im LocalBusiness-Schema `"sameAs":["https://www.instagram.com/…","https://www.facebook.com/…","https://www.youtube.com/@…","https://www.linkedin.com/in/…"]` ergänzen.

## 4. Bilder: Dateinamen und Bildbeschreibungen (Alt-Texte)
Alle Bilder haben sprechende Dateinamen mit Ort und Angebot sowie beschreibende Alt-Texte. Beim Hochladen in die WordPress-Mediathek bitte Dateiname, Alt-Text und Titel genau so übernehmen:

| Datei | Alt-Text |
|---|---|
| beratungsraum-kartenlegen-worms-wiesoppenheim.webp | Der Beratungsraum für Kartenlegen in Worms-Wiesoppenheim |
| buchcover-die-kraft-des-lebens-in-dir-inka-nitsch.webp | Buchcover Die Kraft des Lebens in dir von Inka Nitsch |
| buchcover-haeuptling-adlerfeder-und-listiger-fuchs-inka-nitsch.webp | Buchcover Die Abenteuer von Häuptling Adlerfeder und Listiger Fuchs von Inka Nitsch |
| gemeinsames-trommeln-im-gruenen.webp | Gemeinsames Trommeln im Grünen |
| heiltrommel-sitzung-djembe-inka-nitsch-worms.webp | Heiltrommel-Sitzung: Inka Nitsch mit ihrer Djembe in der Praxis in Worms |
| inka-nitsch-autorin-buch-krebs-eine-chance-zum-leben.webp | Autorin Inka Nitsch mit ihrem Buch „Krebs, eine Chance zum Leben“ |
| inka-nitsch-baerlauchwald-natur-kraft-tanken.webp | Inka Nitsch lächelnd im blühenden Bärlauchwald, Kraft tanken in der Natur |
| inka-nitsch-der-adler-in-dir-ist-die-freiheit.webp | Inka Nitsch mit Holzschild: Der Adler in dir ist die Freiheit |
| inka-nitsch-kartenlegen.webp | Inka Nitsch beim Kartenlegen |
| inka-nitsch-kartentisch-kartenlegen-worms.webp | Inka Nitsch lächelnd am Kartentisch mit violetter Decke, Kerze und Karten |
| inka-nitsch-kontakt-erstgespraech-kostenlos.webp | Inka Nitsch lächelnd in ihrer Praxis, hinter ihr eine Trommel und Bilder mit Lichterkette |
| inka-nitsch-portraet-schamanische-wegbegleiterin.webp | Inka Nitsch, schamanische Wegbegleiterin, im Porträt |
| inka-nitsch-schamanische-wegbegleiterin-worms.webp | Inka Nitsch, schamanische Wegbegleiterin und Kartenlegerin in Worms, lächelnd in ihrer Praxis |
| inka-nitsch-sommer-natur.webp | Inka lachend im Sonnenschein vor grünen Sträuchern |
| inka-nitsch-trommeln-messe.webp | Inka Nitsch beim Trommeln auf der Messe |
| inka-nitsch-wolfsbild-praxis.webp | Inka Nitsch vor dem Wolfsbild in ihrer Praxis |
| karten-fuer-kartenlegen.webp | Die Karten für das Kartenlegen |
| kartenlegen-mediale-lebensberatung-worms-inka-nitsch.webp | Inka Nitsch beim Kartenlegen und in der medialen Lebensberatung in ihrer Praxis in Worms |
| logo-inkas-casa-del-lobo.png | Logo Inkas Casa del Lobo, schamanische Wegbegleiterin Inka Nitsch in Worms |
| manifestationsrituale-inka-nitsch-vollmond.webp | Inka Nitsch mit ihren Hunden |
| praxis-inkas-casa-del-lobo-worms-wiesoppenheim.webp | Inkas Casa del Lobo: die schamanische Praxis in Worms-Wiesoppenheim |
| ritual-mit-pferden-tipi-worms.webp | Ritual mit Pferden auf der Weide |
| schamanische-energiearbeit-trommelritual-feuer.webp | Schamanische Energiearbeit: Trommelritual am Feuer mit Inka Nitsch |
| schamanisches-ritual-gruppe-bewusstseinstraining.webp | Bewusstseinstraining in Bewegung: Gruppe beim gemeinsamen schamanischen Ritual |
| schamanisches-ritual-tipi.webp | Schamanisches Ritual am Tipi |
| schamanisches-trommeln-grotte.webp | Schamanisches Trommeln in der Grotte |
| schamanisches-trommelritual.webp | Schamanisches Trommelritual |
| trommelkreis-garten-worms.webp | Trommelkreis im Garten in Worms |
| trommelkreis-unter-freiem-himmel-worms.webp | Trommelkreis im Garten unter freiem Himmel bei Worms |
| trommeln-am-feuer.webp | Trommeln am Feuer |
| trommelritual-westhofen-bei-worms.webp | Trommelritual in Westhofen bei Worms |
| vorbereitung-schamanischer-trommelabend.webp | Vorbereitung eines schamanischen Trommelabends |
| wolfsreise-schamanisches-trommel-coaching-wolfstrommel.webp | Die bemalte Wolfstrommel von Inka Nitsch |

## 5. Ladezeit (Messung mit Google Lighthouse am Paket)
Leistung 94, Barrierefreiheit 96, Best Practices 100, SEO 100. Erste Anzeige nach 1,1 s, kein Verspringen des Layouts (CLS 0).
Dafür sorgen: WebP-Bilder in passender Größe, Breite und Höhe an jedem Bild, Lazy Loading unterhalb des sichtbaren Bereichs, Startbild mit Vorrang geladen, Schrift lokal und vorgeladen, Caching über .htaccess. Bitte in WordPress zusätzlich ein Cache-Plugin (z. B. WP Rocket oder LiteSpeed Cache) nutzen und keine Bilder neu komprimieren lassen.

## 6. Gestaltungsregeln
- Farben: Weiß #FFFDF9, Creme #F7F1E8, Sand #EFE3D2, Braun #8B5E3C, Gold #C9A24A / #F6E3B4, Text #4A3222, Buttons Terrakotta #C7794F. Durchgehend hell, keine dunklen Flächen. Die Seite bleibt auch im Dunkelmodus des Handys hell.
- Schriften: Überschriften Lora, Fließtext Verdana.
- Ansprache überall „du“. Kein Satz beginnt mit „Ich“.
- Gesichter auf Fotos nie anschneiden, kein Text über Gesichtern.
- „Schamanische Wegbegleiterin“, nicht „Heilerin“. Keine Heilversprechen (Heilmittelwerbegesetz). Der Hinweis „ersetzt keine Diagnose oder Behandlung“ bleibt stehen.

## 7. Vor dem Livegang noch eintragen
- Telefonnummer (Button „Jetzt anrufen“, WhatsApp-Link und im JSON-LD/llms.txt statt „TELEFONNUMMER“)
- Preise: bewusst weggelassen (Wolfsreise zeigt nur „90 Min.“)
- Echte Kundenstimmen mit Einverständnis statt der Beispieltexte, danach die Hinweise „Beispieltext“ und die Leiste „Entwurf zur Vorschau“ entfernen
- Rückrufformular an ein Formular-Plugin anbinden (z. B. Elementor Form), Datenschutz-Checkbox bleibt
- Links im Fußbereich (Impressum, Datenschutz, Blog, Bezahlung) auf die echten Seiten setzen
- Originalcover der Bücher, sobald vorhanden, und Titel des 7. Buchs
