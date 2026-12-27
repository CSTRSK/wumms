#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Blog-Post WUMMS! in blog.json (+ blog.html-Nav & JSON-LD, Apps-Katalog, State)."""
import json, re, sys

BLOG = '/tmp/blog.json'
posts = json.load(open(BLOG, encoding='utf-8'))
print('vorher:', len(posts), 'Posts')
assert not any(p['slug'] == 'wumms-fussballmanager' for p in posts), 'Slug existiert schon'

BODY = r"""<h3>Was WUMMS! ist</h3>
<p>WUMMS! ist ein Fu&szlig;ballmanager f&uuml;r den Browser: ein eigener Verein, zwei Ligen, ein Pokal, dazu Kader, Training, Transfermarkt, Sponsoren und ein Vorstand mit Saisonzielen. Die Optik erinnert an Comic-Spiele der Neunziger &ndash; dicke schwarze Konturen, harte Schlagschatten, gelbe Aktionskn&ouml;pfe und Vereinsnamen wie VfB Wadenwickel, Fortuna Fehlpass oder Kickers Kniescheibe.</p>
<p>Das Spiel braucht kein Konto und keinen Server. Es besteht aus zwei Dateien: <code>index.html</code> (141 KB, Regeln, Aufbau, Gestaltung) und <code>i18n.js</code> (206 KB, &Uuml;bersetzungen). Der Spielstand liegt im localStorage des Browsers &ndash; wer das Ger&auml;t oder den Browser wechselt, f&auml;ngt neu an. Seit heute l&auml;uft es unter <a href="https://cstrsk.de/wumms/">cstrsk.de/wumms/</a>.</p>

<h3>Zwei Ligen, ein Pokal, vierzehn Spieltage</h3>
<p>Sechzehn Vereine gehen an den Start, aufgeteilt auf die 1. Liga und die 2. Liga. Jede Liga spielt eine doppelte Runde gegen sieben Gegner, also 14 Spieltage. Am Saisonende steigen die Pl&auml;tze 1 und 2 der 2. Liga auf, die Pl&auml;tze 7 und 8 der 1. Liga ab.</p>
<p>Der Pokal l&auml;uft parallel, ausgespielt an den Spieltagen 2, 5, 8 und 11: Achtelfinale, Viertelfinale, Halbfinale, Finale. Bei einem Remis entscheidet ein Elfmeterschie&szlig;en. Der neue Verein startet immer in der 2. Liga.</p>
<table>
<thead><tr><th>Wettbewerb</th><th>Teilnehmer</th><th>Umfang</th><th>Entscheidung</th></tr></thead>
<tbody>
<tr><td>2. Liga (Start)</td><td>8 Vereine</td><td>14 Spieltage</td><td>Platz 1&ndash;2 steigen auf</td></tr>
<tr><td>1. Liga</td><td>8 Vereine</td><td>14 Spieltage</td><td>Platz 7&ndash;8 steigen ab</td></tr>
<tr><td>Pokal</td><td>alle 16 Vereine</td><td>4 Runden, Spieltage 2/5/8/11</td><td>K.-o., bei Remis Elfmeterschie&szlig;en</td></tr>
</tbody>
</table>

<h3>Der Kader: 18 Spieler, acht Werte, vier Typen</h3>
<p>Jedes Team startet mit 18 Spielern: 2 Torh&uuml;ter, 6 Abwehrspieler, 6 Mittelfeldspieler, 4 St&uuml;rmer. Jeder Spieler tr&auml;gt acht Werte &ndash; Tempo, Kraft, Dribbling, Schuss, Pass, Kopfball, Abwehr und Torwart. Aus ihnen entsteht die St&auml;rke, die auf dem Transfermarkt den Preis und vor dem Anpfiff die Erwartung bestimmt.</p>
<table>
<thead><tr><th>Typ</th><th>Spezialf&auml;higkeit</th><th>Eigenart</th></tr></thead>
<tbody>
<tr><td>Brecher</td><td>Rammbock-Gr&auml;tsche</td><td>langsam, aber eine Wand &ndash; viel Kraft und Abwehr, wenig Tempo</td></tr>
<tr><td>Wiesel</td><td>Turbo-Dribbling</td><td>flink, f&auml;llt aber beim kleinsten Rempler</td></tr>
<tr><td>Turm</td><td>Kopfball-Ungeheuer, Magnet-Handschuhe</td><td>lang, schlaksig, Herr der L&uuml;fte</td></tr>
<tr><td>Allrounder</td><td>&ndash;</td><td>kein Extrem, keine Schw&auml;che</td></tr>
</tbody>
</table>
<p>Auf dem Transfermarkt wechseln Spieler gegen Abl&ouml;se den Verein; der Kader ist auf 24 Spieler begrenzt, wer mehr holt, muss erst verkaufen. Verletzungen und Sperren zwingen zu Wechseln, die Aufstellung l&auml;sst sich per Drag-and-Drop setzen oder automatisch f&uuml;llen.</p>

<h3>Sieben Eigenheiten und f&uuml;nf Trainingslager</h3>
<p>Zus&auml;tzlich zu den Werten hat jeder Spieler eine von sieben Eigenheiten, die im Spiel wirkt:</p>
<ul>
<li><strong>Pferdelunge</strong> &ndash; erm&uuml;det kaum</li>
<li><strong>Glaskinn</strong> &ndash; f&auml;llt bei jedem Rempler um</li>
<li><strong>Schwalbenk&ouml;nig</strong> &ndash; holt gern Fouls heraus</li>
<li><strong>Joker</strong> &ndash; st&auml;rker ab der 70. Minute</li>
<li><strong>Fernschuss-Kanone</strong> &ndash; schlie&szlig;t aus jeder Lage</li>
<li><strong>Kampfsau</strong> &ndash; gewinnt mehr Zweik&aumfpe</li>
<li><strong>Currywurst-Fan</strong> &ndash; nach der Pause etwas tr&auml;ge</li>
</ul>
<p>Das Wochentraining steht auf f&uuml;nf Modi: Normal, Ausdauer, Technik, Abwehr und Schonen. In der Saisonpause geht die Mannschaft ins Trainingslager &ndash; zur Auswahl stehen f&uuml;nf Programme von kostenlos bis teuer:</p>
<table>
<thead><tr><th>Trainingslager</th><th>Kosten</th><th>Wirkung</th><th>Haken</th></tr></thead>
<tbody>
<tr><td>Heimtraining auf dem Vereinsgel&auml;nde</td><td>0 &euro;</td><td>kleine Fortschritte, vor allem bei jungen Spielern</td><td>kaum Wirkung</td></tr>
<tr><td>Bergcamp &bdquo;H&uuml;ttenzauber&ldquo;</td><td>150.000 &euro;</td><td>Tempo und Kraft +1 bis +2</td><td>&ndash;</td></tr>
<tr><td>Strandcamp &bdquo;Sangria-K&uuml;ste&ldquo;</td><td>250.000 &euro;</td><td>Dribbling, Pass, Schuss +1 bis +2</td><td>Sonnenbrand droht</td></tr>
<tr><td>Drill bei Feldwebel Knurr</td><td>400.000 &euro;</td><td>Abwehr, Kraft, Kopfball +2 bis +3</td><td>alle sind platt (Fitness 82 %)</td></tr>
<tr><td>Luxus-Wellness &bdquo;Schaumbad&ldquo;</td><td>600.000 &euro;</td><td>alle Werte +1, unter 28 Jahren doppelt</td><td>teuerste Option</td></tr>
</tbody>
</table>

<h3>Der Spieltag l&auml;uft live in Vogelperspektive</h3>
<p>Ein Spiel ist keine Textzeile, sondern eine Partie in Vogelperspektive: Der Platz wird gezeichnet, die Zuschauerr&auml;nge f&uuml;llen sich, das Wetter spielt mit. Vier Lagen gibt es &ndash; Sonne, Regen (rutschig, der Ball rollt weiter), Wind (hohe B&auml;lle driften) und Schnee (alles langsamer). Dazu kommen Comic-Sprechblasen, Soundeffekte und die Zurufe des Trainers.</p>
<p>W&auml;hrend des Spiels l&auml;sst sich eingreifen: Ausrichtung (defensiv, normal, offensiv), Spielstil (Kurzpass, Lange B&auml;lle, Konter), Wechsel und Ansagen. Ein Lauf l&auml;sst sich unterbrechen &ndash; wer die Seite neu l&auml;dt, bekommt die Frage &bdquo;Spiel l&auml;uft noch!&ldquo; und macht an der Stelle weiter, an der er aufgeh&ouml;rt hat.</p>
<p>Vor dem Anpfiff steht ein Gegnerbericht: St&auml;rke im Vergleich, gef&auml;hrlichster Mann, erwartete Zuschauerzahl und Ticketeinnahmen.</p>

<h3>Sponsoren, Ticketpreis und der Vorstand</h3>
<p>Vor jeder Saison w&auml;hlt der Trainer einen Hauptsponsor aus zehn Angeboten &ndash; von der B&auml;ckerei Kr&uuml;melmonster &uuml;ber das Teppichparadies Flauschig bis zur Fahrschule Vollgas. Jeder zahlt eine feste Summe pro Spieltag plus eine Pr&auml;mie pro Sieg. Ein Beispiel: 61.000 &euro; pro Spieltag und 4.000 &euro; pro Sieg ergeben bei vier Siegen 870.000 &euro;, bei zehn Siegen 894.000 &euro;.</p>
<p>Den Ticketpreis stellt man selbst ein &ndash; billig bedeutet vollere R&auml;nge, teuer weniger Zuschauer. Der Vorstand setzt vor der Saison ein Ziel (in der 2. Liga der Aufstieg, in der 1. Liga der Klassenerhalt). Das Vertrauen startet bei 70 Prozent: Ziel erreicht gibt 250.000 &euro; Bonus und +25, knapp verpasst kostet 10, deutlich verpasst 25 Punkte. Bei null ist der Trainer gefeuert.</p>

<h3>Vierzehn Sprachen, deutsche Vereinsnamen</h3>
<p>Deutsch ist die Vorlage, daneben gibt es dreizehn weitere Fassungen: Englisch, Spanisch, Portugiesisch, Franz&ouml;sisch, Italienisch, Russisch, T&uuml;rkisch, Arabisch, Hindi, Indonesisch, Japanisch, Koreanisch und Chinesisch &ndash; 478 Textzeilen je Sprache. Bei Arabisch dreht sich die Oberfl&auml;che nach rechts, die Zeilen laufen von rechts nach links.</p>
<p>Die Sprache kommt aus der Browsereinstellung und l&auml;sst sich oben rechts umstellen; die Wahl bleibt gespeichert. Vereins-, Spieler- und Sponsornamen bleiben deutsch &ndash; sie sind der Witz und w&uuml;rden in einer &Uuml;bersetzung verlieren.</p>

<h3>Technik, Speichern und was noch fehlt</h3>
<p>Das Spiel l&auml;uft ohne Build-Schritt, ohne Framework und ohne Abh&auml;ngigkeiten. Die beiden Dateien wurden unver&auml;ndert &uuml;bernommen; ge&auml;ndert wurde nur eine Zeile: der Werbeplatz. Unter der Kopfleiste steht ein Banner (320&times;50) von A-Ads, sichtbar in B&uuml;ro, Kader, Markt, Liga und Finanzen; w&auml;hrend eines Live-Spiels wird es ausgeblendet.</p>
<p>Ehrlich gesagt fehlt noch etwas: Es gibt kein Manifest und keinen Service Worker, also keine Installation als App und kein Offline-Start nach dem Schlie&szlig;en des Browsers. Die Schriftarten Bangers und Nunito kommen von Google Fonts; ohne Netz greifen die Systemschriften. Ein Export des Spielstands ist nicht vorgesehen &ndash; er liegt nur im Browser.</p>
"""

# Tippfehler-Kontrolle (versehentliches &aumfpe)
BODY = BODY.replace('&aumfpe', '&auml;mpfe')
print('Body:', len(BODY), 'Zeichen | H3:', BODY.count('<h3>'), '| Tabellen:', BODY.count('<table>'))

TITEL = 'WUMMS! – Comic-Fußballmanager mit zwei Ligen, Pokal und 14 Sprachen'
print('Titel:', len(TITEL))
basen = ["WUMMS! ist ein Comic-Fußballmanager im Browser: zwei Ligen, ein Pokal, Training, Sponsoren und ein Vorstand mit Saisonzielen – 14 Sprachen, kein Konto.",
         "WUMMS! ist ein Comic-Fußballmanager im Browser: zwei Ligen, ein Pokal, Training, Sponsoren, Vorstand mit Saisonzielen. 14 Sprachen, kostenlos.",
         "Ein Fußballmanager im Comic-Stil der Neunziger: zwei Ligen, ein Pokal, Training, Sponsoren und Vorstand. Läuft im Browser, 14 Sprachen, kein Konto.",
         "Comic-Fußballmanager für den Browser: zwei Ligen, ein Pokal, 18 Spieler im Kader, sieben Eigenheiten und ein Vorstand mit Saisonziel – 14 Sprachen.",
         "Fußballmanager im Comic-Stil der Neunziger: zwei Ligen, ein Pokal, Training, Sponsoren, Vorstand. Läuft im Browser, 14 Sprachen, kein Konto nötig."]
zus = ['']
kand = [b + z for b in basen for z in zus]
treffer = [k for k in kand if 150 <= len(k) <= 160]
if not treffer:
    print([len(k) for k in kand]); sys.exit(1)
EXCERPT = treffer[0]
print('Excerpt:', len(EXCERPT), '|', EXCERPT)

eintrag = {
    'slug': 'wumms-fussballmanager',
    'date': '25. Dezember 2026',
    'title': TITEL,
    'excerpt': EXCERPT,
    'tags': ['Spiel', 'Fußball', 'Manager', 'Browser', 'Mehrsprachig', 'Retro'],
    'cat': 'Game',
    'body': BODY,
}
posts.insert(0, eintrag)
json.dump(posts, open(BLOG, 'w', encoding='utf-8'), ensure_ascii=False, indent=2)
print('neu:', len(posts), 'Posts; Position 0 =', posts[0]['slug'])
