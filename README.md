# WUMMS! Fußballmanager

Comic-Fußballmanager für den Browser: zwei Ligen mit Auf- und Abstieg, ein Pokal,
Kader mit 18 Spielern (8 Werte, 4 Spielertypen, 7 Eigenheiten), Wochentraining und
fünf Trainingslager, Transfermarkt, Sponsoren, Ticketpreis, Vorstand mit Saisonziel –
Spiele laufen live in Vogelperspektive mit Zuschauern, Wetter, Comic-Sprechblasen und
Trainer-Reinrufen. 14 Sprachen (inkl. Arabisch RTL), Speicherung im localStorage,
kein Konto, kein Server.

**Spielen:** https://cstrsk.de/wumms/

## Dateien

| Datei | Inhalt |
| --- | --- |
| `index.html` | Spiel (Regeln, Oberfläche, Rendering) |
| `i18n.js` | Übersetzungen (478 Textzeilen in 13 Sprachen, Deutsch ist die Vorlage) |

## Hinweise

- Gegenüber dem Original ist nur der Werbeplatz geändert: das `template id="aads-code"`
  enthält den A-Ads-Banner (300×50, `data-aa="1581259"`). Wer das Spiel ohne Werbung
  betreiben will, lässt das Template leer.
- Der Spielstand liegt im `localStorage` des Browsers (`wumms-…`-Schlüssel), es gibt
  keine Kennung und keine Übertragung an einen Server.
- Als Schriftarten werden Bangers und Nunito von Google Fonts geladen; ohne Netz
  greifen Systemschriften.
