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
- `hook`: `takte:[{zeilen,bg,k,e|m,tempo,halt,falsch,stempel:{s,k,c,y}}]`, volle Farbfläche je Takt (`bg` ac cr or bk), harter Schnitt beim Stichwort `k` (erster Takt ohne `k`), Schlag im Ton kommt von selbst. Mit Figur oder Emoji besser nur eine Textzeile.
- `text`: `zeilen` (Text oder `{s,k,c,weg}`), `inv:true` = farbiger Hintergrund, `max` Schriftgröße
- `zahl`: `von,bis,dez,vor,nach,unter,k,k2,c`
- `balken`: `titel,werte:[{v,l,c,k,vor,nach}],dez`, `ohne:true` = ohne Zahlen (Pflicht, wenn es keine echten Messwerte sind)
- `liste`: `titel,punkte:[{s,e|ok,r,k}]` (e Emoji, ok Haken/Kreuz, r Wert rechts), höchstens 5
- `vs`: `titel,a,b` je `{s,e,ok,k}`, `|` = Zeilenumbruch
- `uebung`: `m,titel,nr,k,tempo,wdh,tipp,k2,falsch,halt`
  m: squat goblet barsquat wallsit lunge pushup kneepushup wallpush tablepush plank climber hinge row press curl bridge bench pullup walk run stand; Kreuzheben: deadlift, Fehlerbilder deadround (Rundrücken) deadweg (Stange zu weit vorn) deadhyper (oben überstreckt); Klimmzug: pullup, Fehlerbilder pullhalf (halbe Wiederholung) pullkip (Schwung); Schulterdrücken mit Langhantel: ohp, Fehlerbilder ohphohl (Hohlkreuz) ohpvorn (Bogen nach vorn) ohphalb (nicht ganz runter) ohpschwung (Schwung aus den Beinen); Nahansichten benchtop (Bankdrücken von oben, `falsch` = Ellenbogen außen), blades (Schulterblätter), wrist (Handgelenk); squatknie (Knie weit vor); Fehlerbilder squatheel (Ferse hoch), squatround (Rundrücken); front = Kniebeuge von vorn (`falsch:true` = Knie nach innen); `zehen:true` zeichnet die Zehenlinie
- `woche`: `titel,k,tage:[7 x {s,k,c}]`
- `emoji`: `titel,teile:[{e,l,r,k}]`, 1 bis 6 Stück
- `uhr`: `titel,von,bis,einheit,anteil,k`
- `kurve`: `titel,unten,linien:[{w:[0..100],l,c,k,lx,ly}]` (nur als Schaubild, nie als Messdaten)
- `felder`: `titel,n,von,spalten,unter,k,c`
- `schluss`: `kommentar,k,ende` (letzte Szene)
Farben `c`: ac (Themenfarbe) cr or bk gr. `nr` + `titel` = nummerierte Überschrift.

## Regeln für Inhalte
- Vorgabe von Jason (30.12.2026): Der Anfang muss sofort fesseln. Jedes Video beginnt mit zwei `hook`-Szenen: Szene 1 höchstens 7 Wörter, direkt an den Zuschauer, Behauptung oder Fehler plus Stempel (FALSCH!, QUATSCH!, STOPP!); Szene 2 nennt, warum man bis zum Ende bleiben soll ("der letzte ist der gefährlichste"), und das Video löst es ein. Nie leere Bilder am Anfang. Nicht zweimal hintereinander denselben Stempel. Vorher `studio/pruef.sh <id>` und `start.jpg` ansehen.
- Vorgabe von Jason (30.12.2026): Die Serie Übungen zeigt die richtige Ausführung bekannter, schwerer Gym-Übungen (Bankdrücken, Kreuzheben, Kniebeuge mit Stange, Klimmzug, Rudern, Schulterdrücken), falsch gegen richtig, mit Nahansichten. Keine Anfänger-Übungen für zu Hause.
- Erkenntnis 29.12.: Zuschauer springen im Schnitt nach 2 bis 4 Sekunden ab. Deshalb erste Szene mit Bewegung oder Bild ab Sekunde 0 (nicht nur Text), ein Irrtum oder Fehler, den viele von sich kennen, und in Sekunde 3 bis 6 sagen, was man am Ende davon hat. Mythos-Einstieg (Proteinpulver) hielt am 29.12. am längsten: 7,1 s gegen 2,2 s bei Motivation.
- Erste Szene: höchstens 8 Wörter, überraschend, sofort verständlich. Alle 3 bis 5 Sekunden ein neues Bild, Bildtypen abwechseln.
- Jedes Video braucht eine andere Kernaussage und einen anderen Aufbau als die letzten zehn.
- Zahlen und Studien nur mit geöffneter, verlässlicher Quelle (DGE, RKI, WHO, gesund.bund.de, Fachartikel). Nichts erfinden, keine erfundenen Erfahrungen oder Zitate.
- Keine Heilversprechen, keine Crash-Diäten, kein Abnehmdruck, keine Kalorienverbote, keine leistungssteigernden Mittel. Bei Schmerzen oder Krankheit: ärztlich abklären.
- Keine echten Personen, Marken oder fremde Musik.
- Schluss: einfache Kommentarfrage und Folgen-Aufruf für die nächste Nummer. 4 bis 6 Hashtags.

## Posten: Zeitüberschreitung
Am 01.01.2027 meldete Windsor „did not finish publishing within 150 seconds“, das Video war trotzdem online und erst nach über 4 Minuten in `get_data` sichtbar. Nie sofort erneut senden: mindestens 30 Minuten warten, dann nachsehen.
