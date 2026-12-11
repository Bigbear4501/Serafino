# Das Eltern-Kontrollzentrum – kurz erklärt

Das Kontrollzentrum ist euer Werkzeugkasten. Ihr öffnet es über das Symbol **„Eltern-Kontrollzentrum“** auf dem Schreibtisch oder im Startmenü. Kinder sehen es nicht.

Was Administrator-Rechte braucht, fragt nach dem **Eltern-Passwort** – das Fenster sagt dann immer „Bitte Mama oder Papa: Hier wird das Eltern-Passwort gebraucht.“ Danach merkt sich Serafino das Passwort für ein paar Minuten, ihr müsst es also nicht bei jedem Klick neu eingeben.

Nach dem Anmelden startet Serafino immer frisch: Fino zeigt kurz „Einen Moment, ich mache alles bereit …“, und Programme vom letzten Mal gehen nicht von selbst wieder auf – bei Kindern und Eltern.

---

## Die Kacheln

### Bildschirmzeit

Jedes Kind hat **zwei Zeiten**:

- **Bildschirmzeit:** alles am Computer – auch Lernen, Malen, Schreiben und Musik.
- **Spielzeit:** nur **Spiele, YouTube Kids und Firefox**. Sie ist ein Teil der Bildschirmzeit und deshalb kleiner. Ist sie um, schließen sich Spiele, Videos und Firefox; Lernen und Malen gehen weiter, bis die Bildschirmzeit um ist.

Was als Spiel zählt, nimmt Serafino aus dem Startmenü (Kategorie „Spiele“, aber nicht „Lernen“); neu installierte Spiele kommen von selbst dazu.

Ab Werk gelten diese Zeiten (Minuten am Tag, Montag–Freitag / Samstag–Sonntag):

| Alter | Bildschirmzeit | davon Spielzeit |
|---|---|---|
| bis 6 | 60 / 90 | 45 / 60 |
| 7–9 | 90 / 120 | 60 / 90 |
| 10–12 | 120 / 180 | 90 / 120 |
| 13–14 | 180 / 240 | 120 / 180 |
| ab 15 | 240 / 300 | 180 / 240 |

Im Fenster seht ihr für jedes Kind, wie viel von beiden Zeiten heute schon genutzt und noch übrig ist.

- **+15 / +30 / +60 Min.:** Extrazeit nur für heute – wahlweise für Bildschirm- und Spielzeit zusammen, nur die Bildschirmzeit (z. B. für Hausaufgaben) oder nur die Spielzeit.
- **Montag bis Freitag** und **Samstag und Sonntag:** wie viele Minuten Bildschirmzeit und davon Spielzeit am Tag erlaubt sind.
- **Erlaubt von … bis … Uhr:** zu welcher Tageszeit das Kind den Computer benutzen darf.
- **Fino erinnert an Pausen:** Ab Werk an. Nach 30 Minuten am Stück (bis 6 Jahre), 40 Minuten (7 bis 9) oder 45 Minuten (ab 10) kommt Fino und erinnert ans Aufstehen und Strecken. Ist der Bildschirm 5 Minuten gesperrt, zählt das als Pause.
- Mit **„Regeln speichern“** übernehmen.

Das Kind sieht seine Restzeit in der Taskleiste als gut lesbares Feld, dahinter die Spielzeit: **„⏳ Noch 1 Std 20 Min · 🎮 25 Min“** – grün, ab 15 Minuten gelb, ab 5 Minuten rot. Ist die Spielzeit aufgebraucht, steht dort **„🎮 Spielzeit um“**. Bei **15, 5 und 1 Minute** sagt Fino Bescheid (großes Fenster, vorgelesen) – für die Spielzeit und für die Bildschirmzeit –, damit Bilder und Spiele rechtzeitig gespeichert werden. Bei den Kleinen zeigt die Sonne auf dem Startbildschirm die Bildschirmzeit. Nach „Mehr Zeit“ springt die Anzeige nach wenigen Sekunden auf den neuen Wert.

**„Mehr Zeit bitte“:** In Finos Hinweisen, beim Antippen der Restzeit in der Taskleiste und neben der Sonne gibt es den Knopf **„🙋 Mehr Zeit bitte“**. Fino erklärt dem Kind, dass Mama oder Papa das entscheiden; dann kommt das Passwort-Fenster. Mit dem Eltern-Passwort gibt es für heute 15 Minuten mehr Bildschirm- und Spielzeit, ohne Passwort passiert nichts. Das Passwort wird danach nicht gemerkt – für die nächsten 15 Minuten braucht es wieder eins.

Ist die Zeit um, meldet Serafino das Kind ab. Im Hintergrund zählt dafür das Programm Timekpr; dessen eigenes Symbol und seine Meldungen sind ausgeblendet, Kinder sehen nur die Restzeit und Fino.

### Benutzerkonten

Hier legt ihr Kinderkonten an, ändert Passwörter und Profilbilder oder löscht ein Konto.

Beim Anlegen gebt ihr den **Geburtstag** an (Tag, Monat und Jahr). Damit **wächst das Alter mit**, genau am Geburtstag: Erlaubte Programme und Sperren passen sich von selbst an, wenn das Kind älter wird. Programme, für die das Kind noch zu jung ist, erscheinen in seinem Startmenü gar nicht erst.

Für die Kleinen (2 bis 6 Jahre) könnt ihr **Anmelden ohne Passwort** einschalten – gleich beim Anlegen oder später unter „Anmelden ohne Passwort“. Mehr dazu im Thema „Anmelden ohne Passwort“.

**Programme pro Kind:** Normalerweise entscheidet das Alter, welche Programme ein Kind starten darf. Hier wählt ihr ein Kind und stellt einzelne Programme davon abweichend auf **„Trotzdem erlauben“** (zum Beispiel Krita schon mit 8) oder **„Sperren“** (zum Beispiel ein Spiel nur für dieses eine Kind). Alles auf „Nach Alter“ bleibt wie bisher, auch Programme, die später aus dem App Store dazukommen. „Nur Ausnahmen zeigen“ listet, was ihr geändert habt, „Alles nach Alter“ nimmt alle Ausnahmen zurück. Ein gesperrtes Programm verschwindet aus dem Startmenü des Kindes, und wer es trotzdem öffnet, bekommt Fino zu sehen.

**Kinderkonto zurücksetzen:** Hat ein Kind seinen Schreibtisch oder seine Programme durcheinandergebracht, setzt dieser Punkt das Konto auf Anfang: Einstellungen aller Programme, Schreibtisch, Firefox-Verlauf und Lesezeichen und auch Spielstände sind danach wie neu. **Bilder, Dokumente, Musik, Videos und Downloads bleiben**, was auf dem Schreibtisch lag, landet in „Dokumente/Vom Schreibtisch …“. Passwort, Alter, Bildschirmzeit und die Kacheln der Kleinen bleiben auch. Das Kind muss dafür abgemeldet sein. Vorher wird alles gesichert (unter /var/lib/serafino/zuruecksetzen, nur die letzte Sicherung pro Kind).

**WLAN für alle:** Verbindet ihr euch in eurem Eltern-Konto mit einem WLAN, gilt es automatisch auch für alle Kinderkonten. Die Kinder müssen das WLAN-Passwort nicht kennen und können es auch nicht anzeigen oder das WLAN löschen, dafür braucht es das Eltern-Passwort. Das gilt auch für WLANs, die schon gespeichert sind (beim nächsten Anmelden der Eltern). Ausgenommen sind Firmen- oder Schul-WLANs mit eigenem Benutzernamen.

**Vor der Installation:** Der Installer hat keine WLAN-Auswahl. Ist der Rechner nicht im Netz, zeigt er nur einen Hinweis. Verbindet euch dann vorher über das Netzwerk-Symbol im Panel, und startet die Installation danach neu.

**Konto löschen:** Ist das Kind noch angemeldet, wird es dabei abgemeldet. Gelöscht werden das Konto, sein Ordner mit allen Dateien und alles, was Serafino über das Kind gespeichert hat (Alter, Bildschirmzeit, Nutzung, Ausnahmen, Kacheln). Wichtige Bilder vorher auf einen Stick sichern.

> **Tipp:** Legt für beide Eltern ein eigenes Konto mit Eltern-Rechten an. Dann kann einer das Passwort des anderen zurücksetzen, falls es vergessen wurde.

### Konten-Übersicht

Alle Kinderkonten auf einen Blick, mit Alter und Bildschirmzeit.

### Nutzung

Wie lange war ein Kind am Computer, und womit? Oben steht die Zeit von heute, gestern und im Schnitt pro Tag der letzten Woche. Darunter die Bildschirmzeit der letzten 14 Tage als Säulen und die Programme der letzten 7 Tage – wie lange sie geöffnet waren.

Gespeichert werden nur Bildschirmzeit, Programmname und Minuten – keine Webseiten, keine Fenstertitel, keine Inhalte. Die Daten bleiben auf diesem Computer, nur Eltern-Konten können sie sehen, und nach 30 Tagen werden sie gelöscht. Nichts geht ins Internet.

### YouTube Kids

Hier stellt ihr ein, ob Kinder YouTube Kids **selbst starten** dürfen (so ist es ab Werk) oder **nur mit dem Eltern-Passwort** – dann schaut ihr gemeinsam: Beim Öffnen gibt ein Erwachsener das Passwort ein. Die Einstellung gilt für alle Kinderkonten und bleibt auch nach Updates erhalten.

### Startbildschirm der Kleinen

Für Kinder **bis 6 Jahre** startet nach dem Anmelden ein eigener, einfacher Startbildschirm: wenige große Bild-Kacheln, Fino oben und eine **Sonne, die im Lauf der erlaubten Zeit langsam untergeht**. Jede Kachel hat oben rechts einen **Vorlese-Knopf 🗣️**: Der liest nur den Namen vor („Malen“), startet aber nichts – so können Kinder, die noch nicht lesen, in Ruhe ausprobieren. Ein Tipp auf die Kachel selbst startet das Programm (und sagt den Namen dazu).

Oben gibt es große Knöpfe **🔉 leiser** und **🔊 lauter** mit Balken dazwischen, bis 100 %.

- **Kacheln einrichten:** Nur hier im Kontrollzentrum (Kachel „Startbildschirm der Kleinen“). Angeboten werden nur Programme, die zum Alter passen. Auf dem Startbildschirm selbst gibt es keinen „Hinzufügen“-Knopf – so landen Kinder nicht aus Versehen bei der Passwort-Abfrage.
- **Nach Hause 🏠:** Solange ein Programm läuft, das vom Startbildschirm aus gestartet wurde, liegt unten links ein runder Knopf mit einem Haus über allem. Antippen beendet das Programm und bringt das Kind zurück zum Startbildschirm. Jedes Programm füllt hier den ganzen Bildschirm, ohne Rahmen und Titelleiste, und lässt sich nicht verkleinern, verschieben oder minimieren. Es ist aber kein echtes Vollbild, damit der Knopf nie verdeckt wird. Eine Taskleiste gibt es in diesem Konto nicht, Fensterwechsel (Alt+Tab), die Super-Taste und die Bildschirmränder sind abgeschaltet – zurück geht es nur über das Haus. Lautstärke- und Ein/Aus-Taste funktionieren weiter. Die Tastenkürzel sind ab dem zweiten Anmelden nach dem Update aus.
- **Gruppen:** Mehrere Programme lassen sich zu einer Kachel zusammenfassen, zum Beispiel „Spielen“. Beim Antippen öffnet sich eine zweite Seite mit einem großen „Zurück“-Knopf.
- **Umbenennen:** Doppelklick auf einen Eintrag, zum Beispiel „Malen“ statt „Tux Paint“. Dieser Name wird auch vorgelesen.
- **Ab 7 Jahren** gibt es automatisch den normalen Bildschirm. Ihr könnt das pro Kind auf „immer“ oder „nie“ umstellen.
- Unten rechts gibt es nur zwei Knöpfe: **„Herunterfahren“** und **„Abmelden“**. Einen Weg in den normalen Bereich der Eltern gibt es für die Kleinen nicht. Ihr meldet euch dafür ab und mit eurem eigenen Konto wieder an.
- Jedes Programm lässt sich nur **einmal** öffnen. Tippt das Kind noch einmal auf dieselbe Kachel, kommt kein zweites Fenster.

Gespeichert wird nur mit dem Eltern-Passwort, Kinder können also nichts hinzufügen oder löschen.

### Kinderschutz-Filter

Blockiert im ganzen Computer Seiten mit Erwachsenen- und Gewaltinhalten. Zur Wahl stehen:

- **CleanBrowsing Family** (Standard)
- **DNS4EU Kinderschutz** (europäischer Dienst)
- **Aus**

Kinder können den Filter nicht selbst umstellen. Zusätzlich sind **YouTube und soziale Netzwerke für Kinder unter 13 Jahren gesperrt**, auch im privaten Fenster. Für Kinder gibt es dafür **YouTube Kids** im eigenen Fenster, ohne Adressleiste und ohne Browser.

**Firefox:** In der Lesezeichen-Leiste liegt für alle Konten der Ordner **„Schule“** mit ANTON, Antolin, Microsoft Teams, der Schulcloud und fragFINN. Eigene Lesezeichen, zum Beispiel für die Moodle-Seite eurer Schule, legt ihr wie gewohnt mit dem Stern in der Adressleiste an. **Erweiterungen und Designs** lassen sich nicht installieren – auch nicht von Eltern –, denn eine Erweiterung (etwa ein VPN) könnte den Kinderschutz umgehen. Fest dabei sind nur der Werbefilter uBlock Origin und der Fino-Wächter. Aus demselben Grund sind die Entwicklerwerkzeuge (F12) und `about:config` gesperrt.

Landet ein Kind auf einer gesperrten Seite, zeigt Firefox statt einer technischen Fehlermeldung **Fino**: „Diese Seite ist gesperrt – frag Mama oder Papa.“ Unter „Für Erwachsene“ steht auf dieser Seite, welche Adresse es war und warum sie nicht geht. Genauso freundlich reagiert Serafino, wenn ein Kind ein Programm öffnen will, für das es noch zu jung ist, oder das Terminal (Strg+Alt+T).

### Firewall

Die Firewall ist ab Werk eingeschaltet und schützt den Computer vor Zugriffen aus dem Netz. Normalerweise müsst ihr hier nichts ändern. Drucker im Heimnetz werden trotzdem gefunden.

### App Store

Ausgesuchte, kindgeeignete Programme zum Installieren und wieder Entfernen. Jedes Programm hat eine **Altersangabe**: Ein Kind sieht nur, was zu seinem Alter passt.

Einige größere Programme sind nicht vorinstalliert, sondern liegen hier bereit, zum Beispiel **SuperTuxKart**, **Stellarium**, **Krita**, **Kalzium** und **Thunderbird**.

### Sicherung

Serafino sichert das **System jeden Tag von selbst** auf der Festplatte. Hier könnt ihr außerdem:

- **System jetzt sichern**, zum Beispiel vor einer großen Änderung.
- **Auf USB-Stick sichern:** eigene Dateien (Fotos, Dokumente) aller Konten und, wenn ihr wollt, das System.
- **Eigene Dateien vom Stick zurückholen.**
- **Sicherungen ansehen und System wiederherstellen.**

**Der Sicherungs-Stick sichert von selbst:** Habt ihr einmal die eigenen Dateien von Hand auf einen Stick gesichert, merkt sich Serafino diesen Stick. Ab dann werden die eigenen Dateien **bei jedem Einstecken** gesichert (wenn die letzte Sicherung länger als eine Stunde her ist) und **alle 4 Stunden**, solange er steckt. Eltern sehen dabei eine kurze Meldung. Das System sichert ihr weiterhin von Hand. Ausschalten pro Stick: hier unter „Automatische Stick-Sicherung“.

Bei der System-Sicherung auf den Stick zeigt das Fenster den Fortschritt in Prozent und wie lange es ungefähr noch dauert.

Oben im Kontrollzentrum steht immer, wann die letzte tägliche Sicherung lief. Läuft nach einem Update etwas nicht mehr, hilft der Knopf **„Gestern wiederherstellen …“**. Eigene Dateien bleiben beim Wiederherstellen unverändert.

### Fino durchs Jahr

Der Schreibtisch-Hintergrund wechselt mit der Jahreszeit: **Winter** (Dezember bis Februar), **Ostern** (März bis Mai), **Sommer** (Juni bis August) und **Herbst** (September bis November) – jeweils mit Fino. Wer selbst ein anderes Bild als Hintergrund wählt, behält es.

### Update-Assistent

Installiert Sicherheits-Updates und neue Programmversionen. Gibt es eine neue Debian-Version, hilft er auch beim Wechsel und legt vorher eine Sicherung an. Bitte das Gerät dabei am Strom lassen.

Eine neue Debian-Version bietet er erst an, wenn Serafino darauf getestet und **freigegeben** ist. Erscheint zum Beispiel Debian 14, sagt er bis dahin nur „Serafino wird gerade dafür vorbereitet“ – Sicherheits-Updates kommen in der Zeit ganz normal weiter. Die Freigabe kommt mit einem gewöhnlichen Update, ihr müsst nichts tun.

### Systembereinigung

Entfernt nicht mehr benötigte Pakete, heruntergeladene Installationsdateien und ungenutzte Flatpak-Teile und schafft so Platz auf der Festplatte.

**Von selbst einmal pro Woche:** Nach den automatischen Updates räumt Serafino auf – alte Kernel (der laufende und der vorherige bleiben immer), Pakete, die nichts mehr braucht, den Download-Zwischenspeicher und Flatpak-Reste. Vorher läuft die Sicherung. Eine **Sicherheitsbremse** sorgt dafür, dass nie etwas Wichtiges verschwindet: Stünde ein wichtiges Paket oder der laufende Kernel auf der Liste, oder wären es mehr als 30 Pakete auf einmal, wird an diesem Tag nichts entfernt. Was passiert ist, steht in `/var/log/serafino/aufraeumen.log`. Ausschalten: `sudo touch /etc/serafino/kein-aufraeumen`.

### Drucker und Scanner

Öffnet die KDE-Druckereinstellungen. Die meisten Drucker im Heimnetz werden von selbst gefunden.

### Hardware & Treiber

Serafino bringt freie Treiber für fast alles schon mit. Diese Kachel zeigt, welche Grafikkarte, welches WLAN und welcher Kernel im Computer stecken, und bietet Zusätze nur dort an, wo sie etwas bringen:

- **Nvidia-Grafik:** Der Nvidia-Treiber ist schneller bei 3D-Spielen. Serafino sucht die passende Version selbst aus. Sehr alte Nvidia-Karten (etwa vor 2014) unterstützt Debian 13 nicht mehr – sie laufen weiter mit dem freien Treiber.
- **Broadcom-WLAN:** Manche Broadcom-Chips funken nur mit dem Treiber „wl“. Zum Installieren braucht der Computer kurz Internet, zum Beispiel per Netzwerkkabel oder Handy über USB.

> **Nvidia nur für Spiele:** Der Nvidia-Treiber ist auf echter Hardware getestet (auch mit Secure Boot und zurück zum freien Treiber). Er kommt aus Debian und ist dort veraltet: Er hat bekannte Sicherheitslücken, die Debian derzeit nicht schließt. Installiert ihn deshalb nur, wenn ihr ihn wirklich braucht, zum Beispiel für Spiele.
>
> **Experimentell:** Der Broadcom-Treiber „wl“ ist noch nicht auf echter Hardware getestet, weil uns ein passendes Gerät fehlt. Er sollte funktionieren – vorher wird aber immer eine Sicherung angelegt. Über eine Rückmeldung, ob es bei euch klappt, freuen wir uns.
- **Neuer Kernel:** Für sehr neue Geräte (WLAN, Ton, Touch, Akku) gibt es einen neueren Kernel mit neuer Firmware aus Backports. Zurück zum Kernel von Debian 13 geht genauso. Serafino startet dann einmal mit dem alten Kernel und räumt den neuen danach selbst weg.

Auswählen, **„Änderungen anwenden“**, Eltern-Passwort eingeben. Vorher legt Serafino eine Sicherung an. Danach ist ein Neustart nötig.

**Secure Boot:** Ist Secure Boot an, müssen Zusatz-Treiber einmal bestätigt werden. Serafino zeigt einen Code mit acht Ziffern. Beim nächsten Start erscheint ein blauer Bildschirm: „Enroll MOK“ → „Continue“ → „Yes“ → Code eingeben → „Reboot“. Verpasst? In der Kachel gibt es unter „Secure Boot“ einen neuen Code.

Läuft danach etwas nicht mehr: Kontrollzentrum → Sicherung → „Gestern wiederherstellen“.

### Fehlerdiagnose

Prüft, ob alles läuft, und legt einen Bericht **Serafino-Diagnose.txt** in euren Ordner. Den könnt ihr mitschicken, wenn ihr einen Fehler meldet.

### Hilfe

Dieses Handbuch, die Fragen von Eltern, „Anmelden ohne Passwort“, die „Überraschungen von Fino“ und Links zur Serafino-Webseite. Unter **„Fragen und Ideen (Forum für Eltern)“** öffnet sich der Fragen-Bereich auf GitHub: Dort könnt ihr Fragen stellen, Wünsche äußern und sehen, was andere Eltern gefragt haben. Unter „Eltern-Handbuch als PDF“ gibt es alles auch zum Ausdrucken.

**Einrichtungs-Assistent:** Kommt beim ersten Anmelden nach der Installation von selbst und führt in drei Schritten durch Kinderkonten, Kinderschutz-Filter und Bildschirmzeit. Alles ist sinnvoll voreingestellt – wer nichts ändert, klickt nur „Weiter“. Geändert wird erst ganz am Ende mit „Einrichten“ (einmal Eltern-Passwort). Mit „Später“ kommt er nicht wieder von selbst; hier unter „Hilfe“ lässt er sich jederzeit erneut starten, etwa für ein weiteres Kind.
