# NOVARO: so entsteht ein Video

1. `studio/setup.sh` (nur in einem frischen Container, ca. 1 Minute)
2. Skript `studio/skripte/<id>.json` schreiben, `<id>` = `<thema>-<nr>-<kurzname>` ohne Umlaute
3. `studio/bau.sh <id> probe`: Ton, Längenprüfung (61 bis 90 s), Standbilder in `.work/<id>/bogen.jpg`, Hörprobe. Bogen ansehen: Überlappungen, Tippfehler, falsche Zahlen. Die Hörprobe verhört sich oft leicht; nur grobe Aussetzer zählen.
4. `studio/bau.sh <id> video`: fertiges `videos/<id>.mp4`

## Skript
`thema` ist Motivation, Disziplin, Ernährung, Übungen oder Gym (bestimmt Farbe, Hintergrund, Musik). `nr` zählt je Thema hoch.
`text` ist die TikTok-Bildunterschrift, `quelle` erscheint in Szenen mit `"quelle":true`. `tempo` größer = langsamer.
Jede Szene hat `sag` (gesprochen, jeder Satz endet mit . ? ! oder :) und `bild`.
`{Anzeige|Aussprache}` trennt Untertitel und Stimme: Zahlen immer so schreiben, z. B. `{66|sechsundsechzig}`, ebenso `{Gym|Dschimm}`.
`k` ist das Stichwort, bei dem etwas erscheint: ein Wort aus `sag` in der Anzeige-Form (Wortanfang genügt), `wort/2` = zweites Vorkommen.

## Bildtypen (`typ`)
- `text`: `zeilen` (Text oder `{s,k,c,weg}`), `inv:true` = farbiger Hintergrund, `max` Schriftgröße
- `zahl`: `von,bis,dez,vor,nach,unter,k,k2,c`
- `balken`: `titel,werte:[{v,l,c,k,vor,nach}],dez`, `ohne:true` = ohne Zahlen (Pflicht, wenn es keine echten Messwerte sind)
- `liste`: `titel,punkte:[{s,e|ok,r,k}]` (e Emoji, ok Haken/Kreuz, r Wert rechts), höchstens 5
- `vs`: `titel,a,b` je `{s,e,ok,k}`, `|` = Zeilenumbruch
- `uebung`: `m,titel,nr,k,tempo,wdh,tipp,k2,falsch,halt`
  m: squat goblet barsquat wallsit lunge pushup kneepushup plank climber hinge row press curl bridge bench pullup walk run stand
- `woche`: `titel,k,tage:[7 x {s,k,c}]`
- `emoji`: `titel,teile:[{e,l,r,k}]`, 1 bis 6 Stück
- `uhr`: `titel,von,bis,einheit,anteil,k`
- `kurve`: `titel,unten,linien:[{w:[0..100],l,c,k,lx,ly}]` (nur als Schaubild, nie als Messdaten)
- `felder`: `titel,n,von,spalten,unter,k,c`
- `schluss`: `kommentar,k,ende` (letzte Szene)
Farben `c`: ac (Themenfarbe) cr or bk gr. `nr` + `titel` = nummerierte Überschrift.

## Regeln für Inhalte
- Erste Szene: höchstens 8 Wörter, überraschend, sofort verständlich. Alle 3 bis 5 Sekunden ein neues Bild, Bildtypen abwechseln.
- Jedes Video braucht eine andere Kernaussage und einen anderen Aufbau als die letzten zehn.
- Zahlen und Studien nur mit geöffneter, verlässlicher Quelle (DGE, RKI, WHO, gesund.bund.de, Fachartikel). Nichts erfinden, keine erfundenen Erfahrungen oder Zitate.
- Keine Heilversprechen, keine Crash-Diäten, kein Abnehmdruck, keine Kalorienverbote, keine leistungssteigernden Mittel. Bei Schmerzen oder Krankheit: ärztlich abklären.
- Keine echten Personen, Marken oder fremde Musik.
- Schluss: einfache Kommentarfrage und Folgen-Aufruf für die nächste Nummer. 4 bis 6 Hashtags.
