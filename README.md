# WUMMS! Fußballmanager

Comic-Fußballmanager für den Browser als PWA: zwei Ligen mit Auf- und Abstieg, ein Pokal,
Kader mit 18 Spielern (8 Werte, 4 Spielertypen, 7 Eigenheiten), Wochentraining und fünf
Trainingslager, Transfermarkt, Sponsoren, Ticketpreis, Stadionausbau, Jugendakademie,
Vorstand mit Saisonziel, drei Schwierigkeitsgrade – Spiele laufen live in Vogelperspektive
mit Zuschauern, Wetter, Comic-Sprechblasen und Trainer-Reinrufen. 14 Sprachen (inkl. Arabisch
RTL), Speicherung im localStorage, kein Konto, kein Server.

**Spielen:** https://cstrsk.de/wumms/

## Dateien

| Datei | Inhalt |
| --- | --- |
| `index.html` | Spiel (Regeln, Oberfläche, Rendering) |
| `i18n.js` | Übersetzungen (14 Sprachen, Deutsch ist die Vorlage) |
| `fonts/` | Bangers und Nunito, selbst gehostet (keine Verbindung zu Google) |
| `manifest.webmanifest`, `sw.js`, `icon-192.png`, `icon-512.png` | PWA: Installation + Offline-Modus |
| `LIESMICH.txt` | Server-Konfiguration (Impressum/Datenschutz, A-Ads, Cache-Version) |

## Hinweise

- Dieser Stand ist unverändert aus dem Paket übernommen: das `template id="aads-code"` ist leer
  und `const SITE={impressum:'',datenschutz:''}` enthält keine Linkziele. Für Werbung dort den
  A-Ads-Banner (300×50) einsetzen, für Rechtstexte die beiden URLs eintragen.
- Der Spielstand liegt im `localStorage` des Browsers, es gibt keine Kennung und keine
  Übertragung an einen Server.
- Nach einem Update `const C='wumms-vN'` in `sw.js` hochzählen, sonst zeigen installierte
  PWAs noch die alte Version.
