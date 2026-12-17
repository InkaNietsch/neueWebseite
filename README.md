# Neue Webseite Inka Nitsch · Inkas Casa del Lobo

Statische Startseite für www.inkasapientelupa.de (Stand des Pakets: 16.12.2026).

## Aufbau
- `index.html`: komplette Startseite (Texte, CSS, Skripte, JSON-LD)
- `img/`: Bilder (WebP, Logo als PNG, Social-Vorschau als JPG)
- `fonts/lora-latin.woff2`: Überschriften-Schrift, lokal eingebunden
- `favicon.ico`, `favicon-32.png`, `apple-touch-icon.png`, `icon-192.png`
- `robots.txt`, `sitemap.xml`, `llms.txt`, `.htaccess`: gehören ins Webroot
- `docs/anleitung-webmaster.md`: Übergabe-Anleitung, Gestaltungsregeln, offene Punkte vor dem Livegang
- `docs/webseite-inhalte-komplett.md`: alle Texte der Seite in Reihenfolge

## Lokal ansehen
```bash
python3 -m http.server 8000
```
Dann http://localhost:8000 im Browser öffnen.
