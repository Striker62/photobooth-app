# Fotobox-Fork – kurze Bedienhilfe

Die folgenden Funktionen ergänzen die Photobooth-App 9.0.0 im Striker62-Fork. Die wichtigsten Bedienelemente findest du im **Admin Center → Übersichtsseite**.

## Vor dem Einsatz

Beim ersten Öffnen des Admin Centers nach einem Pi-Neustart erscheint **Event vorbereiten** mit den Vorbereitungsschritten. Unter **Text bearbeiten → Text speichern** kannst du den Freitext an deinen Aufbau anpassen. **Erledigt** bestätigt ihn für den laufenden Pi-Start, auch für andere Browser. Über **Event vorbereiten** oberhalb der Admin-Seite öffnest du die Hinweise jederzeit erneut. Beim Neuladen der Photobooth-Dienste bleibt die Bestätigung erhalten.

1. Pi, Buzzer und Selphy einschalten. Unter **Drucker und Buzzer** sollte der Drucker **Bereit** und der Buzzer **Verbunden** anzeigen.
2. In der Gästeansicht ein Foto mit dem Buzzer auslösen. Bei neuem Licht oder Hintergrund zuerst den Belichtungsmesser nutzen.
3. Ein Testfoto drucken und Bildausschnitt sowie Farben kontrollieren. Beim getesteten CP1500-Profil mit deaktiviertem Randlosdruck bleiben rund **3 mm Rand je Seite**. Der Ausschnitt entspricht der Livevorschau.

## Belichtung und Weißabgleich

Öffne **Admin Center → Belichtung**. Dort findest du den Belichtungsmesser, die Kameraeinstellungen, die Lichtprofile, den Graukarten-Assistenten und eine Kurzanleitung.

1. Unter **Belichtungsmesser** auf **Messung starten** klicken. Die Livevorschau und das Histogramm zeigen, wie hell das Bild ist. Ist die Vorschau schwarz, prüfe die Livevorschau sowohl in der allgemeinen Konfiguration als auch für die verwendete Kamera.
2. Mit **Licht einstellen** die Picamera2-Regler öffnen. Über **Belichtungskorrektur (EV)** kannst du das Bild aufhellen (plus) oder abdunkeln (minus).
3. Bei wechselndem Tageslicht **Auto** wählen. Wirkt das Bild gelblich, die **Blaukorrektur** leicht erhöhen. Bei konstantem Licht kannst du eine neutrale Graukarte dort halten, wo später die Gesichter sind. Lass die Kamera im Auto-Modus kurz einregeln und klicke auf **Weißabgleich aus Vorschau übernehmen**, um die gemessenen Rot- und Blauwerte als manuelle Einstellung zu übernehmen.
4. Mit **Vorübergehend testen** die Wirkung in der Vorschau prüfen. **Test beenden** stellt die gespeicherten Werte wieder her. Mit **Kameraeinstellungen speichern** übernimmt die Box die Werte dauerhaft.
5. Mit **Profil speichern** kannst du die Werte unter einem Namen wie „Holzhintergrund mit LED-Licht“ ablegen. Später unter **Lichtprofil laden** auswählen, testen und mit **Kameraeinstellungen speichern** übernehmen.

**Auto ohne Korrekturen** speichert automatischen Weißabgleich, 0 EV und 0 % Blaukorrektur direkt als Kameraeinstellungen.

### Graukarte lokal auswerten

Fotografiere eine matte 18-%-Graukarte auf Gesichtshöhe an der Standlinie mit dem Aufnahmelicht. Lade das gespeicherte Testfoto unter **Belichtungsmesser → Graukarte auswerten** und klicke auf eine gleichmäßig beleuchtete Stelle in der Mitte der Karte. Die Auswertung läuft im Browser.

Stelle im Entwurf die Werte ein, mit denen das Testfoto aufgenommen wurde. Übernimm den EV-Vorschlag und bei manuellem Weißabgleich auch die vorgeschlagenen Rot- und Blauwerte. **Vorübergehend testen** und ein neues Testfoto aufnehmen. Gefällt dir das Ergebnis, speichere es als Kameraeinstellung oder Lichtprofil.

## Drucker und Buzzer

- **Druckwarteschlange:** Für den USB-Selphy `Selphy_CP1500_USB` auswählen. **Aktualisieren** lädt den Status und offene Aufträge. **Abbrechen** entfernt den ausgewählten Auftrag nach Bestätigung.
- **Papier oder Farbband nachlegen:** Danach auf den Status achten. Steht dort weiterhin **Angehalten**, auf **Fortsetzen** klicken. Die offenen Aufträge bleiben dabei erhalten und können sofort gedruckt werden.
- **Warteschlange neu starten:** Wenn die Warteschlange hängt, diese Schaltfläche verwenden. Sie steht bei **Bereit** oder **Angehalten** zur Verfügung. Offene Aufträge können danach sofort weiterlaufen.
- **Automatisches Fortsetzen:** Optional in der Druck-/Teilen-Konfiguration **Selphy nach Papier- oder Farbbandwechsel automatisch fortsetzen** aktivieren. Die Funktion braucht die lokale Freigabe für die Gutenprint-Statusabfrage. Falls die Warteschlange nach dem Nachfüllen angehalten bleibt, **Fortsetzen** verwenden.
- **Bluetooth-Buzzer:** Bei **Getrennt** auf **Buzzer verbinden** klicken. Bei **Kein Buzzer gekoppelt** zuerst den **photobooth-app buzzer** über das Bluetooth-Menü des Pi koppeln. Falls er sich mit Windows verbindet, dort Bluetooth vorübergehend ausschalten. In der Gästeansicht die Fototaste testen. Der Buzzer sendet `f` für Foto, `c` für Collage und `p` für Drucken. Die Aktion richtet sich nach der Tastenzuordnung der Fotobox.

**Buzzer verbindet kurz und trennt sich wieder:** Wenn der Pi per LAN erreichbar ist und sein WLAN aktiv ist, schalte WLAN testweise mit `nmcli radio wifi off` aus. Versuche dann erneut, den Buzzer zu verbinden oder bei der Ersteinrichtung zu koppeln. Schalte WLAN anschließend mit `nmcli radio wifi on` wieder ein. Klappt die Verbindung bei ausgeschaltetem WLAN, ist das ein Hinweis auf eine mögliche Störung zwischen WLAN und Bluetooth. [Bericht zum Bluetooth-Fehler 0x3e](https://github.com/RPi-Distro/bluez-firmware/issues/12)

Eine neue SD-Karte oder einen neuen USB-Drucker richtest du mit der [Selphy-Installationsanleitung](deployment/selphy/README.md) ein.

## WLED bei Druckstörungen

In WLED ein rotes Preset anlegen (bei dieser Box **ID 30**). In der WLED-Plugin-Konfiguration der Fotobox dieselbe Nummer unter **WLED-Preset bei Druckfehler** eintragen. Bei erkanntem Druckfehler signalisiert WLED im Standby die Störung mit Rot. Gäste können weiter fotografieren. Sobald die App den Drucker wieder als bereit erkennt, kehrt WLED zum regulären Standby zurück.

## Audiogästebuch

Hörer abheben. Die Begrüßung beginnt nach zwei Sekunden. **1** kann während oder nach der Ansage gewählt werden. Sobald die **1** erkannt wird, stoppt eine laufende Ansage und der Signalton ertönt. Wenn nach der Begrüßung zehn Sekunden lang keine Ziffer gewählt wird, wiederholt sich die Ansage einmal. Nach dem Signalton sprechen und zum Speichern auflegen. Eine Nachricht kann bis zu fünf Minuten lang sein.

Im eigenen Tab **Admin Center → Mediengästebuch** siehst du den Dienststatus. Mit **Ansage anhören** kannst du die hinterlegte Begrüßung im Browser abspielen. Mit **Aktualisieren** holst du neue Aufnahmen in die Liste. Wähle **Anhören**, **Download** oder **Löschen**. Löschen ist endgültig.

Wenn du die Box ohne Telefon nutzt, wähle **Telefon deaktivieren** und bestätige. Das stoppt den Dienst und schaltet seinen Autostart aus. Gespeicherte Aufnahmen kannst du weiterhin verwalten. **Telefon aktivieren** startet den Dienst wieder und schaltet den Autostart ein. Für die erstmalige Einrichtung auf dem Pi und den Import alter Aufnahmen siehe [Audiogästebuch einrichten](deployment/guestbook/README.md).

## Videogästebuch

In der Gästeansicht erkennst du die Schaltfläche am Kamerasymbol und der Beschriftung **Video**.

Der Videobutton erscheint auf dem vorhandenen Livebild, wenn das Mikrofon eingerichtet und das Videogästebuch aktiv ist. Einmal den Button drücken oder am Buzzer **c** drücken. Nach dem Countdown startet die Aufnahme mit Bild und Ton. Die Dauer übernimmt das Videogästebuch von der ersten Fotoaktion. Noch einmal drücken, um zu stoppen und direkt zu speichern. Nach Ablauf der eingestellten Höchstdauer speichert die Box automatisch. Der Countdown erscheint wie beim Foto mittig im Livebild. Restzeit und Speicherstatus stehen am unteren Bildschirmrand. Während Countdown und Aufnahme ist die Kamera für weitere Fotoaktionen belegt.

Mit aktiviertem Sprachauslöser funktioniert dieselbe Bedienung mit **„Kamera Video“**. Das Wort **Video** ist in der Plugin-Konfiguration einstellbar. Unter **Mediengästebuch → Video** kannst du die Videotaste (Standard **c**) und den freien BCM-Pin einstellen. Leere Felder deaktivieren den jeweiligen Auslöser. Verwende keinen bereits belegten Pin, insbesondere nicht BCM 17 oder 18 bei angeschlossenem Gästebuchtelefon. Für GPIO die globale GPIO-Eingabe einschalten und nach dem Speichern die Dienste neu laden.

Gespeicherte Grüße findest du unter **Admin Center → Mediengästebuch → Video**. Dort kannst du sie ansehen, herunterladen und löschen. Auf dem Pi liegen sie unter `~/VideoGuestbook/recordings/`.

Während der Aufnahme nutzt WLED das gleiche weiße Preset wie beim Foto. Beim Stoppen wechselt WLED zurück zum Standby-Preset. Wenn `c` nichts auslöst, zuerst den Videobutton auf der Gäste-Startseite testen. Prüfe danach in einem Texteditor auf dem Pi, ob die entsprechende Buzzertaste tatsächlich ein `c` sendet.

Zum Einrichten auf dem Pi mit `arecord -l` den ALSA-Kartennamen des separaten Mikrofons ermitteln. Den Gerätenamen, beispielsweise `plughw:CARD=USB,DEV=0`, als einzige Zeile in `~/VideoGuestbook/microphone` speichern. Der Ordner muss dem Photobooth-Benutzer gehören. Unter **Admin Center → Mediengästebuch → Video** kannst du neue Videogrüße unabhängig vom Sprachauslöser deaktivieren. Dort kannst du auch das Videosymbol ausblenden und die maximale Aufnahmedauer zwischen 1 und 300 Sekunden festlegen (Standard 15 Sekunden). Klicke danach auf **Einstellungen speichern**. Bei ausgeblendetem Symbol funktionieren Buzzer, GPIO und Sprache weiter. Für Video nutzt die Box `arecord` aus `alsa-utils` und `ffmpeg`.

Neue Audio- und Videoaufnahmen heißen zum Beispiel `PB2026-11-14-17-05-09.wav` und `PB2026-11-14-17-05-09.mp4`. Der Name enthält die lokale Startzeit der Aufnahme. Bei einer Namenskollision kommen sechs Stellen für die Mikrosekunden hinzu. Ältere Aufnahmen behalten ihre Dateinamen und bleiben im Admin Center verfügbar.

## Mediengästebuch auf einem zweiten Gerät öffnen

Öffne auf einem Gerät im gleichen Netz die Adresse der Box mit dem Zusatz `/#/standalone/guestbook`. Wähle **Audio** oder **Video** und öffne die gewünschte Aufnahme. **Aktualisieren** lädt neue Grüße. Alle gespeicherten Grüße sind dort ohne Anmeldung abspielbar. Einstellungen und Löschen erfolgen im Admin Center.

Unter **Übersichtsseite → Mediendatenbank → Medien löschen** werden nach einer gemeinsamen Bestätigung alle Galeriemedien sowie alle gespeicherten Audio- und Videogrüße gelöscht. Die Telefonansage bleibt erhalten.

## Handyfotos hochladen und drucken

Nach dem Upload führen **Foto öffnen** und **Galerie öffnen** zur eigenen Gästegalerie unter `/#/standalone/guests`. Sie zeigt die gleichen Fotos wie die Fotobox-Galerie. Unter **Admin Center → Übersichtsseite → Gästegalerie** schaltest du mit **Drucken in der Gästegalerie erlauben** die Druckknöpfe für Gäste ein oder aus. Standardmäßig sind sie ausgeblendet. Die normale Box-Galerie verwendet ihre bisherigen Einstellungen. Die Gästegalerie bietet keine Lösch- oder Filterknöpfe. Der Schalter steuert die Oberfläche, bestehende Druck-API-Endpunkte bleiben verfügbar.

Beim Drucken importierter Handyfotos über **Selphy_CP1500_USB** passt die Box das Foto proportional auf eine 3:2-Druckfläche ein. Freie Flächen werden weiß. Hochkantfotos werden dafür um 90 Grad gedreht, damit sie möglichst groß auf das Papier passen.

JPEG-Dateien mit eingebetteten Zusatzbildern (MPO) werden ebenfalls erkannt. Importiert wird das erste Hauptbild als JPEG.

Verbinde das Handy mit dem gleichen lokalen Netz wie die Fotobox. Öffne die Box-Adresse mit `/#/standalone/upload`, zum Beispiel `http://raspi-ddphotobooth-mini:8000/#/standalone/upload`. Die Upload-Seite ist ohne Anmeldung erreichbar.

Mit **Fotos auswählen → Hochladen** importierst du JPEG, PNG und HEIC/HEIF in die Galerie. Maximal 30 MB und 50 Megapixel pro Foto. Die Bilder werden ins JPEG-Format umgewandelt und anhand der gespeicherten Ausrichtung gedreht. Unter **Foto öffnen** oder **Galerie öffnen** kannst du sie ansehen. Bei freigegebenem Gästedruck erscheint dort auch der Druckknopf. Der Upload startet keinen automatischen Druck. Fehlgeschlagene Dateien bleiben für einen erneuten Versuch ausgewählt.

## Sprachauslöser

Unter **Admin Center → Mediengästebuch → Sprachtest** kannst du mit **Wörter erkennen** fünf Sekunden frei sprechen. Danach zeigt die Box den von Vosk erkannten Text. Wiederhole das Wort aus normalem Abstand und übernimm einen zuverlässig erkannten Text als Aktivierungswort, Foto- oder Videobefehl. **Gespeicherte Befehle testen** zeigt die Aktion an, die der erkannte Befehl auslösen würde. Der Test löst keine Aufnahme aus. Lade nach dem Speichern die Dienste neu, damit die Gästeansicht die neuen Wörter verwendet.

Der Sprachauslöser nutzt dasselbe Mikrofon wie das Videogästebuch. Während eines Videogrußes erkennt er den Stoppbefehl direkt aus dem aufgenommenen Ton. Das Mikrofon des Telefonhörers bleibt separat.

1. Das vorhandene deutsche Vosk-Modell aus dem Backup (`voicetrigger/model`) nach `~/VoiceTrigger/model` auf den Pi kopieren. Direkt darin müssen unter anderem die Unterordner `am` und `conf` liegen.
2. Als Benutzer `pi` mit `pipx inject photobooth-app vosk` die Spracherkennung in die App-Umgebung installieren. Das USB-Mikrofon wie im Abschnitt Videogästebuch einrichten.
3. Unter **Mediengästebuch → Sprachtest** den **Sprachauslöser** aktivieren, speichern und die Photobooth-Dienste neu laden.
4. In der Gästeansicht **„Kamera Foto“** sagen. Alternativ **„Kamera“** sagen und innerhalb von vier Sekunden **„Foto“**. Das löst die erste Fotoaktion aus. Beide Wörter sind in der Plugin-Konfiguration einstellbar.

Die Erkennung läuft lokal. Die frühere frei konfigurierbare Zuordnung zu Druck- und anderen Aktionen ist in dieser Version nicht enthalten.

## Update prüfen

### Datum und Uhrzeit ohne Internet

Nach jedem Pi-Neustart zeigt die Uhrzeitkarte einen Hinweis, bis eine Online-Zeitsynchronisation erkannt oder die Zeit über die Admin-Oberfläche gesetzt wurde. Ein Neustart der Photobooth-App behält eine manuelle Bestätigung für den laufenden Pi-Start bei. Der Status bestätigt den Abgleich, die eingegebenen Werte prüfst du selbst.

Unter **Übersichtsseite → Datum und Uhrzeit** kannst du Datum und Uhrzeit eingeben oder die Zeit des Browsers übernehmen. **Uhrzeit der Box setzen** bestätigen. Die automatische Zeitsynchronisation wird dabei deaktiviert. Zum späteren Einschalten auf dem Pi `sudo timedatectl set-ntp true` ausführen.

Einmalig auf dem Pi mit `sudo visudo -f /etc/sudoers.d/photobooth-clock` folgende Freigabe für Benutzer `pi` eintragen:

```sudoers
pi ALL=(root) NOPASSWD: /usr/bin/timedatectl set-ntp false, /usr/bin/timedatectl set-time *
```

Die manuelle Eingabe verwendet die Zeitzone des Browsers. Nach größeren Zeitsprüngen kann eine erneute Admin-Anmeldung erforderlich sein.

Der Installationszweig des Forks ist `main`. Wenn dein bereits installiertes Update-Fenster noch auf `@test/v9.0.0-light-meter` zeigt, ersetze beim nächsten Update im angezeigten Befehl einmalig diese Angabe durch `@main`. Prüfe anschließend die Commit-Kennung im Admin Center.

Falls du den Telefondienst über den bisherigen Quellordner pflegst, stelle auch diesen einmalig auf `main` um. Als Benutzer `pi` ausführen:

```bash
cd ~/photobooth-guestbook-source &&
git remote set-branches --add origin main &&
git fetch origin &&
git switch --track origin/main
```

Danach holt `git pull --ff-only` die nächsten Änderungen des Telefondienstes aus `main`.

Unter **Systeminformationen → App-Version** auf den grünen Update-Pfeil klicken. Den angezeigten Befehl als Benutzer `pi` im Terminal auf dem Raspberry Pi ausführen. Anschließend das Admin Center mit **Strg + F5** neu laden.

Unter der App-Version steht **Striker62-Fork · Commit** mit der kurzen Kennung der installierten Git-Version. Vergleiche sie mit dem erwarteten Stand auf dem [GitHub-Hauptzweig](https://github.com/Striker62/photobooth-app/tree/main). Die App-Version kann weiterhin `9.0.0` lauten, auch wenn der Fork aktualisiert wurde.
