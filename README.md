# Serafino 🐧

Ein kinderfreundliches Linux-System für Kinder von 2 bis 14 Jahren, basierend auf **Debian 13 („trixie“)** und **KDE Plasma**.
Maskottchen ist **Fino**, ein kleiner Pinguin mit Heiligenschein und Flügeln.

🌐 **Webseite:** [serafino-os.github.io](https://serafino-os.github.io)

> ✅ **Status: Serafino 1.0** – die erste fertige Version für den Alltag in der Familie.

## Was ist drin?

- **Oberfläche:** KDE Plasma im Serafino-Look (Fino im Startmenü, Eigener Ordner und Papierkorb auf dem Schreibtisch). Eignet sich auch für Tablets und Touch.
- **Anmeldebildschirm** (SDDM) mit Fino-Hintergrund und Profilbildern. Auf Touch-Geräten geht die Bildschirmtastatur beim Antippen des Passwortfelds von selbst auf, mit Maus und Tastatur bleibt sie zu.
- **Installer:** Calamares, auf Deutsch.
- **Eltern-Kontrollzentrum** mit großen Kacheln: Bildschirmzeit, Benutzerkonten, Konten-Übersicht, Nutzung, YouTube Kids, Startbildschirm der Kleinen, Kinderschutz-Filter, Firewall, App Store, Sicherung, Update-Assistent, Systembereinigung, Drucker und Scanner, Hardware & Treiber, Fehlerdiagnose und Hilfe. Kinder sehen es nicht. Alles, was Administrator-Rechte braucht, fragt nach dem Passwort eines Erwachsenen.
- **Eltern-Handbuch** direkt im System (Kontrollzentrum → Hilfe), auch ohne Internet: jede Kachel erklärt, dazu Fragen von Eltern (Passwort vergessen, Sicherung, Notfall).
- **Bildschirmzeit** in einem eigenen Fenster: heute genutzt und übrig, Extrazeit („+15 Min. heute“), Minuten pro Tag für Montag–Freitag und das Wochenende, erlaubte Uhrzeiten. Unterbau ist Timekpr-nExT.
- **Alter wächst mit:** Beim Anlegen eines Kinderkontos gibst du den Geburtstag an. Erlaubte Programme und Sperren passen sich an, wenn das Kind älter wird. Programme über der Altersgrenze erscheinen im Menü nicht.
- **Sperren pro Konto:** YouTube und soziale Netzwerke sind für Kinder unter 13 Jahren gesperrt, auch im privaten Fenster.
- **Kinderschutz-Filter (DNS):** CleanBrowsing Family (Standard) oder DNS4EU Kinderschutz. Kinder können ihn nicht umstellen.
- **Firewall** ab Werk eingeschaltet.
- **Browser:** Firefox mit kinderfreundlicher Startseite (fragFINN) und Kindersuchmaschine, Werbefilter (uBlock Origin) und dem **Fino-Wächter**: Gesperrte Seiten zeigen Fino statt einer Fehlermeldung. In der Lesezeichen-Leiste liegt der Ordner **„Schule“** (ANTON, Antolin, Microsoft Teams, Schulcloud, fragFINN). Eigene Erweiterungen lassen sich nicht installieren, `about:config` ist gesperrt.
- **YouTube Kids** im eigenen, abgeschotteten Fenster: kein Browser, keine Adressleiste, nur YouTube Kids. Die Bildschirmzeit begrenzt es wie jedes andere Programm.
- **Eigener, geprüfter App Store** mit Altersangabe pro Programm. Debian-Pakete haben Vorrang, Flatpak nur, wenn es kein Debian-Paket gibt. Programme lassen sich auch wieder entfernen.
- **Sicherung:**
  - das System **täglich von selbst** (Timeshift), dazu „System jetzt sichern“
  - **auf einen USB-Stick:** eigene Dateien aller Konten und auf Wunsch das System
  - **„Gestern wiederherstellen“**, falls nach einem Update etwas nicht mehr läuft
  - **Notfall:** Startet gar nichts mehr, lässt sich das System vom Serafino-Stick aus zurückholen
- **Updates:** Debian-Sicherheitsupdates und Programme aus dem App Store werden täglich von selbst installiert, vorher läuft die Sicherung. Der Update-Assistent hilft beim Wechsel auf eine neue Debian-Version.
- **Räumt selbst auf:** Einmal pro Woche verschwinden alte Kernel, nicht mehr gebrauchte Pakete und Download-Reste – mit Sicherheitsbremse, damit nie etwas Wichtiges entfernt wird.
- **Eltern-Passwort vergessen?** Ein zweites Eltern-Konto setzt es zurück, oder das Werkzeug „Eltern-Passwort zurücksetzen“ auf dem Serafino-Stick.
- **Lernen und Spielen:** GCompris, Tux Paint, Tux Typing, Tux Math, KTuberling, KLettres, KBruch, KGeography, Marble und mehr. Im App Store zusätzlich SuperTuxKart, Stellarium, Krita, Kalzium und weitere.
- **Büro und Alltag:** LibreOffice (im KDE-Stil), Marknote (Notizen), Crow Translate, Skanpage (Scannen), Kamoso (Kamera), Okular, Gwenview. Thunderbird gibt es im App Store.
- **Tablets:** Bildschirmdrehung, Touch und Bildschirmtastatur (nur Deutsch, ohne Autokorrektur).
- **Firmware** für gängige WLAN- und Grafikchips ist dabei, auch für ältere MacBooks (Broadcom).

## Neu in 1.0

Alle Neuerungen stehen in den [Release Notes zu 1.0](release-notes/1.0.md). Das Wichtigste:

- **Bildschirmzeit und Spielzeit:** zwei Zeiten pro Kind – Bildschirmzeit für alles, die kleinere Spielzeit für Spiele, YouTube Kids und Firefox
- **Startbildschirm der Kleinen:** der Schreibtisch dahinter ist gesperrt, verschwindet der Startbildschirm, kommt er von selbst zurück
- **App Store:** 55 neue Spiele und mehr Büro-Programme, jedes mit Altersgrenze
- **Update-Verlauf** im Kontrollzentrum und Fino auf dem Sperrbildschirm
- **Schneller:** Anmeldebildschirm nach dem Abmelden in Sekunden zurück, Anmelden am Surface in etwa 6 statt 30 Sekunden
- **Neue Webseite:** [serafino-os.github.io](https://serafino-os.github.io)

Was in früheren Versionen neu war, steht im [Changelog](CHANGELOG.md).

## Download

> Die ISO ist ca. 2,6 GB groß und liegt deshalb auf **SourceForge**, nicht in diesem Repository.

- **ISO-Download (1.0):** [serafino-1.0.iso](https://sourceforge.net/projects/serafino/files/1.0/serafino-1.0.iso/download) (SourceForge)
- **Oder per Torrent:** [serafino-1.0.iso.torrent](https://github.com/Bigbear4501/Serafino/releases/download/v1.0/serafino-1.0.iso.torrent) – lädt dieselbe ISO und holt sich die Teile notfalls direkt von SourceForge
- **SHA256-Prüfsumme:**

```
3bce6d9457421ba28bdda11a57f34c01cbcea8e31b6afc00cc08aad8fb3de117
```

Prüfsumme nach dem Download prüfen (im Ordner mit der ISO):

```bash
sha256sum serafino-1.0.iso
```

Die angezeigte Zahl muss mit der Prüfsumme oben übereinstimmen. Unter Windows: `certutil -hashfile serafino-1.0.iso SHA256`. Neben der ISO liegen auch die unterschriebene Prüfsummen-Datei und der Schlüssel – wie du damit prüfst, steht in der [Installationsanleitung](INSTALLATION.md).

Ältere Versionen findest du auf [SourceForge](https://sourceforge.net/projects/serafino/files/).

## Ausprobieren

**Läuft es auf meinem Gerät?** Siehe [getestete Geräte](HARDWARE.md).

**Neu bei Linux?** Die **[Schritt-für-Schritt-Anleitung](INSTALLATION.md)** erklärt alles: ISO herunterladen, USB-Stick erstellen, vom Stick starten, Live-Modus und Installation. Es gibt sie auch [als PDF zum Ausdrucken](Serafino-Installationsanleitung.pdf). Läuft auf dem Computer Windows mit BitLocker? Dann steht in Abschnitt 1 der Anleitung, was zu tun ist.

Kurzfassung:

1. ISO herunterladen und Prüfsumme prüfen.
2. In einer virtuellen Maschine starten (z. B. GNOME Boxes, VirtualBox) oder mit einem Programm wie Balena Etcher auf einen USB-Stick schreiben.
3. Im **Live-Modus** ausprobieren. Dort braucht das Eltern-Kontrollzentrum kein Passwort. Das Passwort des Live-Kontos „Fino“ ist `live`. Flatpak-Programme lassen sich erst im installierten System installieren.
4. Zum Installieren das Symbol **„Serafino installieren“** benutzen. Das erste Konto ist das Eltern-Konto. Kinderkonten legst du danach im Kontrollzentrum unter „Benutzerkonten“ an.

**Windows mit BitLocker?** Viele neuere Laptops verschlüsseln die Festplatte von Haus aus, der Installer weist darauf hin. Wer Windows behalten will, schreibt vorher den Wiederherstellungsschlüssel auf: im Browser **aka.ms/myrecoverykey** öffnen und mit dem Microsoft-Konto anmelden. In Windows zeigt `manage-bde -status` in einer Eingabeaufforderung (als Administrator), ob BitLocker an ist. Die ganze Anleitung steht in der [Installationsanleitung](INSTALLATION.md).

**Getestet auf:** virtuellen Maschinen (GNOME Boxes), Microsoft Surface Go 2 (Touch, Secure Boot), MacBook Air 2011, einem Gaming-Laptop HP Victus mit Nvidia-Grafik (Secure Boot) und einem Stand-PC mit AMD-Grafik. Die ganze Liste: [getestete Geräte](HARDWARE.md).

## Datenschutz: Serafino sammelt keine Daten

Serafino schickt **nichts an uns**. Es gibt kein Konto, keine Werbung, keine Nutzungsstatistik und keine Absturzberichte an das Projekt. Alles, was Serafino über die Kinder weiß (Alter, Bildschirmzeit, die Übersicht „Nutzung“ im Kontrollzentrum), bleibt **auf dem Computer**. Eltern können es lesen, Kinder nicht. Die Nutzungs-Übersicht löscht Einträge, die älter als 30 Tage sind, von selbst.

Ganz ohne Internet geht es trotzdem nicht. Damit du genau weißt, wohin der Computer sich verbindet, steht hier jede Verbindung:

| Wohin | Wofür | Wann | Abschalten |
|---|---|---|---|
| Debian (`deb.debian.org`, `security.debian.org`) | Updates und Programme | täglich, und wenn im App Store etwas installiert wird | Updates abschalten ist nicht empfohlen |
| Serafino-Archiv auf GitHub Pages (`bigbear4501.github.io`) | Updates für die Serafino-Programme | täglich, zusammen mit den Debian-Updates | – |
| Flathub (`flathub.org`) | einige Programme aus dem App Store und deren Updates | nur wenn solche Programme installiert sind | Flathub-Programme wieder entfernen |
| Kinderschutz-Filter: CleanBrowsing oder DNS4EU | übersetzt Webadressen und blockiert ungeeignete Seiten. Der Dienst sieht dabei, **welche Seiten** aufgerufen werden, aber nicht, was darauf passiert. | bei jedem Seitenaufruf | Kontrollzentrum → Kinderschutz-Filter → Aus |
| Zeitserver (`debian.pool.ntp.org`) | richtige Uhrzeit (wichtig für die Bildschirmzeit) | beim Start und ab und zu | – |
| Firefox | Mozilla: Sperrlisten gegen gefährliche Seiten und Erweiterungs-Updates. uBlock Origin: Werbefilter-Listen. Die **Telemetrie ist abgeschaltet**. | wenn Firefox läuft | – |
| YouTube Kids (Google) | Videos | nur wenn YouTube Kids geöffnet ist. Es gelten die Regeln von Google. | Kontrollzentrum → YouTube Kids |
| fragFINN, Kindersuchmaschine | Startseite und Suche in Firefox | wenn Firefox geöffnet ist bzw. gesucht wird | in Firefox eine andere Startseite wählen |

Nur wenn Eltern es selbst starten oder installieren:

- **Fehlerdiagnose:** prüft mit einem einzelnen Ping an `1.1.1.1` (Cloudflare), ob Internet da ist. Der Bericht bleibt auf dem Computer.
- **Update-Assistent:** fragt bei Debian nach, ob es eine neue Debian-Version gibt.
- **Virenscanner (ClamUI), falls installiert:** lädt Virendaten von ClamAV.
- **Absturzmeldungen von KDE:** werden nur verschickt, wenn du sie selbst abschickst.

Die Tabelle beschreibt, was Serafino einstellt und womit es sich verbindet.

Wer eine Verbindung findet, die hier fehlt: bitte als [Issue](../../issues) melden.

## Bekannte Einschränkungen

- **Kinderschutz-Filter (DNS):** Nutzt einen externen DNS-Dienst (CleanBrowsing oder DNS4EU). Dabei werden DNS-Anfragen an diesen Dienst gesendet. Wer das nicht möchte, kann den Filter im Kontrollzentrum ausschalten.
- **`about:config`** ist in Firefox für alle Konten gesperrt, auch für Eltern. Normale Einstellungen gehen weiter über die Firefox-Einstellungen.
- **Firefox-Erweiterungen und Entwicklerwerkzeuge (F12)** sind für alle Konten gesperrt, auch für Eltern – sonst könnten Kinder den Kinderschutz mit einer Erweiterung umgehen. Erlaubt sind nur uBlock Origin und der Fino-Wächter.
- **Flatpaks** lassen sich nur im installierten System installieren, nicht im Live-Modus.
- **WLAN im Installer:** Der Installer verbindet kein WLAN selbst. Ist beim Start kein Internet da, zeigt er einen Hinweis mit dem Weg, das WLAN zu verbinden.
- **Nvidia-Treiber** (Kachel „Hardware & Treiber“): getestet auf einem HP Victus, auch mit Secure Boot. Auf anderen Nvidia-Geräten ist er noch nicht ausprobiert.
- **Broadcom-Treiber** (ebenfalls „Hardware & Treiber“) sind noch **experimentell** und nicht auf echter Hardware getestet. Die Firmware für gängige WLAN- und Grafikchips ist dabei.
- **Nur Deutsch:** Serafino gibt es nur auf Deutsch – Installer, Handbuch, Oberfläche und Bildschirmtastatur (ohne Autokorrektur).
- **Einzelne englische Texte:** Debian liefert bei manchen KDE-Programmen unvollständige deutsche Übersetzungen mit. Firewall, Drucker und Energieverwaltung haben wir ergänzt. Falls dir irgendwo noch Englisch auffällt, melde es gern als [Issue](../../issues).
- **Windows daneben (Dual Boot):** Der Installer kann es, wir testen es aber nicht selbst. Vorher alles sichern. Die Kinderschutz-Sperren gelten nur in Serafino, nicht in Windows.
- **Wechsel auf Debian 14:** Der Update-Assistent bietet ihn noch nicht an. Das ist Absicht, bis wir Debian 14 getestet haben.
- **Erster Start nach der Installation:** Er dauert länger (rund eine halbe Minute), weil die erste Systemsicherung läuft. Danach startet der Rechner in wenigen Sekunden.

## Fragen und Ideen

Du hast eine Frage zu Serafino, eine Idee oder möchtest zeigen, wie ihr es nutzt? Dafür gibt es die **[Diskussionen](../../discussions)** – ein Fragen-Bereich für Eltern. Bitte dort keine Namen oder Fotos von Kindern posten.

## Fehler melden

Bitte öffne ein [Issue](../../issues) (bei Unsicherheit gern erst in den [Diskussionen](../../discussions) fragen) und nenne dabei:

- Was hast du gemacht, und was ist passiert?
- Auf welchem Gerät (Modell, virtuelle Maschine oder echtes Gerät)?
- Live-Modus oder installiert?
- Den Bericht der **Fehlerdiagnose** aus dem Eltern-Kontrollzentrum (`Serafino-Diagnose.txt` im Eigenen Ordner), falls möglich.

## Aus den Quellen bauen

Serafino wird mit [live-build](https://wiki.debian.org/DebianLive) unter Debian 13 gebaut. Dieses Repository enthält die Konfiguration (`config/`) und das Bau-Skript (`rebuild.sh`).

**Du brauchst:** Debian 13 (auch in einer virtuellen Maschine), **mindestens 30 GB freien Speicherplatz** – der Bau legt zwischendurch Pakete, das ganze System und die ISO gleichzeitig ab – und Internet für rund 3 GB Download. Dein Benutzer muss `sudo` benutzen dürfen.

```bash
sudo apt install git live-build
git clone https://github.com/Bigbear4501/Serafino.git ~/kids-distro
cd ~/kids-distro
sudo lb clean
./rebuild.sh
```

`rebuild.sh` startest du ohne `sudo`, es fragt selbst nach dem Passwort. Der Bau dauert je nach Rechner und Internet 30 bis 90 Minuten. Die fertige ISO heißt `live-image-amd64.hybrid.iso` und liegt danach im Ordner `~/kids-distro`. Bricht ein Bau ab, vor dem nächsten Versuch wieder `sudo lb clean` ausführen. Bei jedem Push prüft GitHub die Skripte automatisch auf Fehler (`.github/workflows/pruefung.yml`).

## Roadmap

Was bisher geschah, steht im [Changelog](CHANGELOG.md).

### ✅ 1.0
- ✅ Rechtliches: Impressum, Datenschutz, Lizenzen
- ✅ [Webseite](https://serafino-os.github.io) mit Screenshots und Pressemappe
- ✅ Schlankere ISO
- ✅ Bildschirmzeit und eigene Spielzeit
- ✅ Startbildschirm für die Kleinen, aus dem sie nicht herausfallen
- ✅ Release mit Prüfsummen und Signatur

### Nach 1.0
- **Bald:** Download zusätzlich per Torrent
- **1.1:** Altersangabe im App Store gut sichtbar, mehr Spiele und Office-Programme
- **Debian 14 „Forky“:** testen, sobald es erscheint, danach **Serafino 2.0** mit Wechsel-Hilfe von 1.x
- Eigene Domain

## Lizenz

Siehe die Datei `LICENSE`. Enthaltene Programme stehen unter ihren jeweiligen Lizenzen. Serafino nutzt alle vier Debian-Bereiche: `main`, `contrib`, `non-free` und `non-free-firmware`. Die Firmware-Pakete (`non-free-firmware`) und Programme aus `non-free` (z. B. Nvidia- und Broadcom-Treiber oder einzelne Spiele im App Store) sind nicht frei im Sinne der Debian-Richtlinien; vorinstalliert ist aus `non-free` nichts, sie kommen nur auf Wunsch der Eltern dazu. Die mitgelieferte deutsche Übersetzung von Timekpr-nExT stammt aus dem Timekpr-nExT-Projekt (GPL-3).
