# Musik und Ton: Soll, Abgleich, Massnahmen (Stand 23.12.2026)
Keine Rechtsberatung. **[B]** = an der genannten Quelle gelesen, **[E]** = eigene Einschätzung, **[M]** = selbst gemessen (offline, `tools/ton/messen.mjs/.py` aus der Arbeitskopie `platz/ton`, nicht auf einem Gerät gehört).

## 0. Sofort: ein Rechtsproblem im Archiv
`v1/game.js` (Liste `LIVE`, Z. 2283 ff.) spielt auf github.io SRF Virus, Radio SRF 3 und Radio Swiss Pop direkt ab. Die SRG erlaubt Inhalte nur privat und nichtkommerziell; Verbreiten braucht schriftliche Zustimmung ([SRG](https://www.srgssr.ch/de/nutzungsbedingungen)) [B]. Ob das jeden Audiostream erfasst, sagt die Seite nicht ausdrücklich. Eine Erlaubnis ist im Projekt nicht dokumentiert, also raus [E].

## 1. So muss es sein
1. **Start nur per Berührung.** `AudioContext` im Klick erzeugen oder fortsetzen, sonst sperrt der Browser ([MDN](https://developer.mozilla.org/en-US/docs/Web/Media/Guides/Autoplay)) [B].
2. **iOS-Unterbruch.** Nach App-Wechsel kann der Kontext stehen bleiben; `resume()` in `touchend`/`click`, Sichtbarkeitswechsel allein genügt nicht ([CrazyGames](https://docs.crazygames.com/requirements/technical/)) [B].
3. **Stummschalter bewusst behandeln.** Web Audio läuft auf iOS als «ambient»: stumm bei Stummschalter ([WebKit 237322](https://bugs.webkit.org/show_bug.cgi?id=237322)), mischbar mit anderen Apps; ein `<audio>`-Element läuft als «playback» und kann fremde Musik anhalten ([W3C](https://www.w3.org/TR/audio-session/)) [B]. Für uns «ambient»: Wer Spotify hört, behält es [E].
4. **Lautheit −16 LUFS ±2** auf Handys, Konsole −24 ±2 und höchstens −1 dBTP ([IESD v03.02](https://www.audiogang.org/wp-content/uploads/2015/04/IESD-Mix-Ref-Levels-v03.02.pdf)) [B]. Das Papier ist von ca. 2015; eine Web-Vorgabe fand ich nicht. −1 dBTP auch fürs Handy: [E].
5. **Sender gleich laut:** höchstens 1 LU Unterschied; Radio 4–6 LU über dem Motor bei Dauerfahrt [E].
6. **Radio gehört zum Auto.** In GTA IV klingt es je nach Fahrzeug und offener Tür anders, auf der Strasse hört man Radios vorbeifahrender Autos ([GamesRadar](https://www.gamesradar.com/grand-theft-auto-iv-audio-qa)) [B]. Regel: ausgestiegen dumpf (Tiefpass 500–900 Hz), leiser mit Abstand, ab 25–30 m weg [E].
7. **Sender laufen weiter.** Zurückschalten trifft das Lied an späterer Stelle, nicht am Anfang [E].
8. **Motor in Schichten:** GTA V trennt Motor und Auspuff, dazu Ansaugung, Getriebe, Reifen/Wind; fremde Autos bekommen einfache Schleifen ([GDC 2014, Folienkopie](https://gta.com.ua/img/news/sound-of-gta5-gdc2014.pdf)) [B].
9. **Mischung nach Gruppen und Szenen** (gleiche Quelle) [B]: eigene Regler für Radio, Auto, Umgebung; Stimme und Aufprall senken Musik um 4–6 dB [E].
10. **Umgebung nach Ort:** GTA V hat 949 Klangzonen (gleiche Quelle) [B]. Für uns reichen 4 bis 6: Rhein, Rheinfall, Altstadt, Wald, Bahn [E].
11. **Lieder streamen, Geräusche puffern** ([MDN](https://developer.mozilla.org/en-US/docs/Web/API/Web_Audio_API/Best_practices)) [B]. 150 s Stereo entpackt sind 58 MB Speicher, als Datei mit 96 kbit/s 1,8 MB (gerechnet). Vor «Losfahren»: 0 Byte Musik [E].
12. **Musik nur mit Nachweis:** CC0, CC BY oder eigene; je Stück Adresse, Lizenz und Abrufdatum. Nie NC, nie ND [E].

## 2. Was rechtlich belegt ist
- **Keine Gebühr, wenn die Urheber in keiner Verwertungsgesellschaft sind** (Auftragsmusik online); sind sie es, wird sie fällig. Aufnahmerechte liegen beim Produzenten, nicht bei der SUISA; jede Domain zählt einzeln ([SUISA FAQ](https://www.suisa.ch/en/Kontakt-mit-FAQ-Main/FAQ-zu-Musiknutzungen-und-Lizenzen/FAQ-Online-Angebote.html)) [B]. Spiele nennt die Seite nicht.
- **CC und SUISA:** Mitglieder dürfen nur drei nichtkommerzielle CC-Lizenzen vergeben ([SUISA](https://www.suisa.ch/en/Musik-und-Recht/Urheberrecht-in-der-Musik/Lizenzfreie-Musik/Creative-Commons-Lizenzen.html)) [B]. Folge: CC BY oder CC0 von einem SUISA-Mitglied ist verdächtig, Urheber prüfen [E].
- **«Lizenzfrei» prüft die SUISA:** Für Filme verlangt sie eine Titelliste mit Komponisten ([SUISA Film](https://www.suisa.ch/en/Musik-und-Recht/Urheberrecht-in-der-Musik/Lizenzfreie-Musik/SUISA-freie-Musik-bei-der-Filmproduktion.html)) [B]. Fürs Spiel freiwillig dasselbe tun, vor den ersten Einnahmen [E].
- **CC BY 4.0:** Urheber, Lizenz und Link nennen, Änderungen angeben; ein Verweis per Link genügt je nach Medium. Auf Vergütungen verzichtet der Urheber nur «soweit möglich» ([CC BY 4.0](https://creativecommons.org/licenses/by/4.0/legalcode.en)) [B]. Unsere `quellen.html` ist dafür der richtige Ort [E].
- **Radio Munot & Co.:** Weitersenden, öffentlich hörbar machen und Aufzeichnen sind dem Sender vorbehalten ([URG Art. 37](https://www.droit-bilingue.ch/de-en/2/23/231.1-37-51.html)) [B]. Dazu kämen Musikrechte. Ohne schriftliche Erlaubnis des Senders nicht einbinden [E]. Technisch: HTTPS nötig, und ohne CORS-Freigabe des Senders kein Filter über Web Audio [E].

## 3. Geeignete Musik (nichts heruntergeladen, nicht angehört)
| Sammlung | Lizenz an der Quelle | Eignung |
|---|---|---|
| HoliznaCC0, [Winter Lofi](https://freemusicarchive.org/music/holiznacc0/winter-lofi): 2 Hour Delay, Winter Blues, First Snow, Snow Drift, Fire Place | CC0 [B] | Lindli Lounge, 14 min |
| HoliznaCC0, [Only In The Milky Way 1](https://freemusicarchive.org/music/holiznacc0/only-in-the-milky-way-part-1): Deja Vu, Boredom, Anxiety, Love, Old Age, Dreams, Agoraphobia | CC0 [B] | Lounge/Hip-Hop, 22 min |
| Shimmerskin, [CC BY 2](https://freemusicarchive.org/music/shimmerskin/cc-by-free-to-use-for-anything-2): Winterhead, Coldspace, Shadowmerge, Mellowblind, Tempersun | CC BY 4.0, kommerziell ausdrücklich erlaubt [B] | ruhige Elektronik, 19 min |
| Kevin MacLeod, [incompetech](https://incompetech.com/music/royalty-free/music.html) | CC BY 4.0 laut [FAQ](https://incompetech.com/music/royalty-free/faq.html) [B]; ohne Nennung kostenpflichtig | grosse Auswahl; Titel noch wählen, bekannt aus vielen Videos |
| OpenGameArt, [CC0 Music](https://opengameart.org/content/cc0-music-1), [cynicmusic](https://opengameart.org/content/cc0-audio-uploader-cynicmusic) | **ungeprüft** (Seite sperrt Automaten) | von Hand je Stück prüfen |
| HoliznaCC0, [Orphaned Media](https://freemusicarchive.org/music/holiznacc0/orphaned-media) | CC0 [B], aber Samples aus alten Aufnahmen | **nicht nehmen:** Herkunft der Samples unbelegt |
| Lowtone, [Road Of The Future](https://freemusicarchive.org/music/lowtone-music/road-of-the-future-synthwave-retro-80s) | CC BY-NC-ND [B] | **nicht nehmen** (gilt nur für dieses Album) |

Verwertungsgesellschaft der Urheber: bei keiner Quelle angegeben, also offen. FMA verlangt, je Stück nachzusehen. Freien Synthwave, House und Reggaeton mit geprüfter Lizenz habe ich **nicht** gefunden.

## 4. Abgleich
| Regel | Heute bei uns | Stand |
|---|---|---|
| 1 Start | `ton.js` `T.start`, aus `begin` in `main.js` | erfüllt |
| 2 iOS | live nur `T.schlaf` bei Sichtbarkeit; Weckruf per Berührung in `platz/ton` | fehlt live, in Arbeit |
| 3 Stummschalter | nur Web Audio, also «ambient» | erfüllt (nicht auf Gerät geprüft) |
| 4 Lautheit [M] | live Sender −22,0 bis −22,9 LUFS, Spitze −4,4 dBTP; `platz/ton` −18,7 bis −19,7, Spitze −1,2 | live zu leise; neu noch 1–2 LU unter Band |
| 5 Balance [M] | Sender 0,9 (neu 1,0) LU Abstand; Radio 3–4 (neu 4–5) LU über Motor | knapp erfüllt |
| 6 Aussteigen | `main.js` Z. 217 ruft `TON.tick(…, !IN.on)`; `TU.an` (zu Fuss) fehlt. Radio gleich laut, Motor läuft weiter und «gibt Gas», wenn man vorwärts geht (`inp.y`) | **fehlt, Fehler** |
| 7 Weiterlaufen | `wechsle` startet immer bei Takt 4 | fehlt |
| 8 Motor | live 2 Oszillatoren; `platz/ton`: Zündschleife, Ansaugung, Gänge | in Arbeit |
| 9 Gruppen | `haupt`, `musik`; kein Absenken | teilweise |
| 10 Umgebung | live keine; Rheinfall in `platz/ton` | in Arbeit |
| 11 Laden | alles erzeugt, 0 Byte | erfüllt |
| 12 Nachweis | `quellen.html` stimmt fürs Hauptspiel, nicht für `v1/` | teilweise |
| Moderation | keine | fehlt |

## 5. Massnahmen (Wirkung durch Aufwand)
1. **Fremde Radiostreams entfernen (S, Vorgabe lizenzfrei).** `v1/game.js`: `LIVE = []`; `sw.js`: Ausnahme `srg-ssr` löschen. Prüfen: Suche nach `srg-ssr` ohne Treffer.
2. **Aussteigen hörbar machen (S, GTA/Wow).** `main.js` Z. 217: bei `TU.an` Gas 0 und Abstand zum Auto übergeben. `ton.js`: Tiefpass hinter `musik`; draussen 700 Hz und leiser, ab 30 m still, beim Einsteigen in 0,3 s auf; Motor aus. Prüfen: neue Szene in `messen.mjs`, Pegel und Bandanteile vorher/nachher.
3. **`platz/ton` zusammenführen und anheben (S, Spielbarkeit).** Ziel −17 ±1 LUFS, Spitze ≤ −1 dBTP. Mehr Mitten statt nur mehr Pegel: Über 300 Hz liegen die Sender 9–13 dB tiefer als gesamt [M], kleine Lautsprecher geben den Bass kaum wieder. Prüfen: `messen.py`, dann Handy im Freien.
4. **Sender laufen weiter (S, GTA).** `wechsle`: Lied und Takt aus einer gemeinsamen Uhr ableiten. Prüfen: weg, 60 s warten, zurück: 60 s später im Programm.
5. **Moderation mit Ortsbezug (M, Wiedererkennung/Wow).** Je Sender 4–6 Ansagen zu 3–6 s, selbst gesprochen, mit schriftlichem Einverständnis der Sprecher, ohne echte Firmen; zusammen etwa 1 MB, erst nach dem Losfahren laden. Musik dabei −5 dB, höchstens alle 3–4 Minuten. Keine Untertitel im Bild.
6. **Ein Sender mit echten Aufnahmen als Versuch (M, Wow).** «Lindli Lounge» mit Winter Lofi (CC0): Dateien im eigenen Projekt, `<audio>` über `createMediaElementSource`, `navigator.audioSession.type='ambient'` setzen. `sw.js` muss `/musik/` durchlassen: `networkFirst` verwirft heute die Range-Kopfzeile, die Safari für Medien braucht [E]. Vorher: Titelliste an die SUISA, Eintrag in `quellen.html`. Danach im Vergleich entscheiden, ob weitere Sender folgen.
7. **Umgebung nach Ort (M, Wiedererkennung).** Rhein, Altstadt, Wald aus Rauschen und Filtern in `ton.js`; echte Glocken nur als eigene Aufnahme.
8. **Radio aus stehenden oder vorbeifahrenden Autos (M, GTA).** Höchstens 1 Quelle, nur Altstadt, aus auf Stufe Leicht.

**Verworfen:** Livestreams (Radio Munot, SRF): widerspricht «keine Livedaten» und braucht Erlaubnis. Später denkbar: fertige Ansagen von Radio Munot mit schriftlicher Zusage, als Datei. · Lieder mit NC/ND und alles aus YouTube-«No Copyright»-Listen. · Musik im Startpaket. · Tonmischpult im Menü.

## 6. Unsicher oder nicht gefunden
- Nutzungsbedingungen von Radio Munot nicht gefunden; SUISA-Tarif für Browserspiele nicht gefunden: bei der SUISA schriftlich anfragen.
- URG nur über eine Zweitquelle gelesen (Fedlex braucht JavaScript). GTA-V-Folien auf einer Fanseite, nicht im GDC Vault.
- KI-Musikdienste (Suno, Udio) nicht geprüft: vor Nutzung Bedingungen und Rechte klären.
- Messung nur mit 40 s je Sender und 12–15 s Fahrt. Seiten kamen teils aus einem Zwischenspeicher; Lizenzen am Tag der Übernahme neu prüfen. Rund 38 statt 20 Abrufe gebraucht.
