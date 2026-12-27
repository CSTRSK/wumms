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

- Gegenüber dem Original sind nur Konfigurationseinträge geändert: das `template id="aads-code"`
  enthält den A-Ads-Banner (300×50, `data-aa="1581259"`), und `const SITE={…}` verweist auf
  https://cstrsk.de/Impressum.html und https://cstrsk.de/Privacy%20Policy.html.
  Wer das Spiel ohne Werbung betreibt, lässt das Template leer.
- Der Spielstand liegt im `localStorage` des Browsers, es gibt keine Kennung und keine
  Übertragung an einen Server.
- Nach einem Update `const C='wumms-vN'` in `sw.js` hochzählen, sonst zeigen installierte
  PWAs noch die alte Version.
