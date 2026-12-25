# Serafino 1.0 RC1

**Release Candidate 1** – die erste Fassung, die so aussieht wie die spätere 1.0. Wenn sich in den Familientests keine großen Fehler zeigen, wird daraus die Version 1.0.

Serafino ist ein kostenloses Linux für Kinder von 2 bis 14 Jahren, auf Basis von Debian 13. Es bringt Kinderschutz, Bildschirmzeit und Eltern-Kontrollzentrum von Anfang an mit. Maskottchen ist **Fino**, ein kleiner Pinguin mit Heiligenschein und Flügeln.

- Webseite: https://bigbear4501.github.io/Serafino/
- Quellcode: https://github.com/Bigbear4501/Serafino
- Download: https://sourceforge.net/projects/serafino/files/1.0-RC1/
- Kontakt: bigbear17@gmx.de

## Neu seit Beta 2

### Neuer Name: Serafino und Fino
- Aus Pingulinux wird **Serafino**, aus Pingu wird **Fino**. Das gilt überall: Startbild, Boot-Menü, Anmeldebildschirm, Installer, Kontrollzentrum, App Store, Hilfe, Handbuch, Profilbilder und Systemname.
- Eigener Ladebildschirm beim Anmelden mit Fino („Einen Moment, ich mache alles bereit …“).
- Das Boot-Menü (auch vom USB-Stick) zeigt Fino unten rechts unter dem Sternenhimmel.
- Der Startmenü-Knopf unten links zeigt Fino.
- Programmnamen, Ordner, Gruppen und Dienste heißen jetzt „serafino-…“.

### Updates ohne Neuinstallation
- Beta-2-Rechner ziehen mit `sudo apt update && sudo apt upgrade` automatisch um. Kinderkonten, Zeiten und Einstellungen bleiben erhalten.
- Das Paket heißt jetzt `serafino-tools`. Es kommt aus dem eigenen, signierten Paketarchiv.
- Wer will, kann Testversionen freischalten (`serafino-testversionen`). Normale Rechner bekommen sie nicht.
- Der Wechsel auf Debian 14 ist gesperrt, bis er für Serafino freigegeben ist.

### Für die Kleinsten (2 bis 6 Jahre)
- Der Startbildschirm zeigt große Kacheln. Ein Programm ist immer nur einmal offen.
- Ist ein Programm offen, sieht das Kind nur das Programm und das Haus-Symbol. Zurück geht es nur über das Haus.
- Es gibt nur zwei Knöpfe: Herunterfahren und Abmelden. Einen Weg in den Elternbereich gibt es nicht.
- Die Sonne zeigt die Restzeit. Anmelden geht auf Wunsch ohne Passwort.
- Behoben: Kästchen statt Symbolen bei „Mehr Zeit“, „Abmelden“ und beim Vorlese-Knopf.

### Firefox
- Firefox ist jetzt vollständig auf Deutsch, auch Menüs und Rechtsklick-Menüs.
- Der Ordner „Schule“ ist vorbereitet (ANTON, Antolin, Teams, Schulcloud, fragFINN).
- Erweiterungen und Designs können Kinder nicht selbst installieren.
- Der Wächter „Fino-Wächter“ zeigt bei gesperrten Seiten Fino statt einer Fehlerseite.

### Eltern und Alltag
- Beim Anmelden ist nichts mehr offen. Programme der letzten Sitzung starten nicht von selbst.
- Das Abmelden geht schneller, auch bei hängenden Programmen (etwa 10 Sekunden).
- Das System räumt nach den automatischen Updates selbst auf (alte Kernel, Zwischenspeicher). Wichtige Pakete sind dabei geschützt.
- Der Eltern-Bereich zeigt KDE-Symbole statt Emojis.
- Das Löschen eines Benutzers zeigt keine Fehlermeldung mehr.
- Alle Passwort-Fenster sagen einheitlich: „Bitte Mama oder Papa: Hier wird das Eltern-Passwort gebraucht.“
- Die Timekpr-Symbole und -Meldungen sind unsichtbar. Kinder sehen nur ihre eigene Restzeit-Anzeige.
- Das Hilfe-Menü öffnet Impressum und Datenschutz auf der Webseite.
- Das Eltern-Handbuch hat neue Themen („Auf einen Blick“, „Mittesten“) und ein neues Titelblatt.

### Installation
- Ist der Rechner vor der Installation nicht im Internet, erscheint ein Hinweis mit dem Weg ins WLAN.
- Ist Windows mit BitLocker verschlüsselt, erscheint vor dem Installer ein Hinweis mit dem Weg zum Wiederherstellungsschlüssel (aka.ms/myrecoverykey). Er blockiert die Installation nicht.
- Der Installer legt eine richtige Swap-Partition an. Der Rechner startet danach ohne Wartezeit.
- Der Einrichtungs-Assistent fragt pro Kind nach Vorname und Profilbild. Namen beginnen mit Großbuchstaben, auch im Kontrollzentrum.
- Die toten Knöpfe im Willkommensfenster des Installers (Support, Bekannte Probleme, Veröffentlichungshinweise) sind weg.
- Die ISO ist schlanker geworden.

### Startmenü und Texte
- Das Startmenü ist aufgeräumt: keine doppelten Einträge, keine Emoji-Auswahl, kein Etcher. Die Eltern-Werkzeuge stehen nur noch im Eltern-Kontrollzentrum.
- Beschreibungen von LibreOffice, Crow Translate und dem Systemmonitor sind jetzt auf Deutsch.
- Firewall, Drucker und Energieverwaltung sind auf Deutsch (124 fehlende Übersetzungen ergänzt), dazu der Titel im Passwort-Fenster der Firewall.
- Geburtstags-Fenster und Startbildschirm der Kleinen zeigen keine Kästchen mehr, nichts ist mehr abgeschnitten.

### Webseite und Presse
- Die Webseite zeigt Screenshots („Einblicke“) und einen Abschnitt für die Kleinsten.
- Es gibt eine Pressemappe zum Herunterladen (Logo, Fino, Screenshots, Texte). Alles darf frei verwendet werden, auch bearbeitet.

## Update von Beta 2
Wer Beta 2 installiert hat, braucht **keine** neue ISO. Im Terminal:

```
sudo apt update
sudo apt upgrade
```

Danach einmal neu starten. Die Kinderkonten und alle Einstellungen bleiben erhalten.

## Experimentell und bekannte Einschränkungen
- **Lizenz:** Serafino selbst steht unter GPL-3. Enthalten sind Firmware-Pakete für WLAN und Grafik, die nicht frei im Sinne der Debian-Richtlinien sind (siehe README und Webseite).
- **Nvidia- und Broadcom-Treiber** (Kachel „Hardware & Treiber“) sind noch **experimentell**. Sie sind nicht auf jedem Gerät getestet.
- **Flatpak-Programme** aus dem App Store gehen nur im installierten System, nicht im Live-Modus.
- **USB-Stick-Start:** Wer den Rechner von einem USB-Stick startet, umgeht jedes Betriebssystem. Dagegen hilft ein BIOS-Passwort. Das Eltern-Handbuch zeigt, wie.
- **Windows im Dual-Boot:** Der Installer kann es, wir testen es aber nicht selbst. Vorher alles sichern. Was Kinder unter Windows tun, kann Serafino nicht beeinflussen.
- **WLAN im Installer:** Der Installer verbindet kein WLAN selbst, er zeigt nur den Hinweis mit dem Weg.
- **Nur Deutsch:** Serafino gibt es nur auf Deutsch.
- **Einzelne englische Texte:** Debian liefert bei manchen KDE-Programmen unvollständige Übersetzungen. Firewall, Drucker und Energieverwaltung sind ergänzt.
- **Erster Start nach der Installation** dauert länger (die erste Systemsicherung läuft). Danach startet der Rechner in wenigen Sekunden.
- Der Tablet-Modus wurde auf dem Surface Go 2 getestet, nicht auf allen Geräten.
- Fehler bitte melden: https://github.com/Bigbear4501/Serafino/issues oder per E-Mail.

## Download und Prüfung

| | |
|---|---|
| Datei | `serafino-1.0-rc1-amd64.hybrid.iso` |
| Größe | ca. 2,7 GB |
| SHA256 | `73c8b7ed3d47cd9518a309b3ce462bbdc5b5420131711790ec6cd54a86a3b769` |

Die Prüfsumme prüfst du mit:

```
sha256sum serafino-1.0-rc1-amd64.hybrid.iso
```

Die signierte Prüfsummen-Datei (`SHA256SUMS.asc`) liegt neben der ISO.

## Danke
Danke an alle Testerinnen und Tester. Fino basiert auf dem Pinguin Tux von Larry Ewing, erstellt mit The GIMP. Serafino ist ein nicht-kommerzielles Hobbyprojekt auf Basis von Debian. Es gibt keine Werbung und keinen Verkauf.
