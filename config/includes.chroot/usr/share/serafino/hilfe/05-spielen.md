# Spielen 🎮

Serafino kann Spiele für Kinder und Jugendliche bereitstellen. Die Programme kommen aus dem App Store, die Altersgrenzen legst du als Eltern fest.

## Die Gaming-Liste

Im App Store gibt es die **Gaming-Liste**. Ein Klick installiert die Grundausstattung zum Spielen:

- Steam, mit den Gamepad-Regeln für USB- und Bluetooth-Controller
- Lutris
- Heroic Games Launcher
- Minecraft
- GameMode
- ProtonPlus (für Proton-CachyOS, damit Steam neuere Spielversionen nutzen kann)

Jedes Programm gibt es auch einzeln im App Store. Was schon installiert ist, wird übersprungen.

## Altersgrenzen

| Programm | ab Alter |
|---|---|
| Steam, Steam-Gamepads, Lutris, Heroic, GameMode, ProtonPlus | 14 |
| Minecraft | 10 |
| Emulatoren (RetroArch, PCSX2, PPSSPP, Dolphin, melonDS, DOSBox Staging) | 10 |

Ein Kind sieht nur Programme, deren Altersgrenze erreicht ist. Im Eltern-Kontrollzentrum unter **Benutzerkonten → Programme pro Kind** kannst du einzelnen Programmen eine Ausnahme erlauben oder sie sperren.

## Bildschirmzeit zählt mit

Spiele und Emulatoren zählen zur **Spielzeit** des Kindes. Steam, Minecraft, Lutris, Heroic und die Emulatoren sind in der Spielliste, deshalb läuft die Zeit mit, sobald sie gestartet werden. Die Restzeit siehst du in der Taskleiste.

## Spiele-Konten

Steam-Konten und andere Spiele-Konten legt die Familie selbst an. Serafino regelt nur, ab welchem Alter ein Programm startet. Das Mikrofon ist für Kinder unter 10 Jahren gesperrt, das gilt für alle Programme.

## Emulatoren

Die Emulatoren laufen nur mit **eigenen Spielen**. Serafino liefert keine Spiele mit und bietet keine Downloads an. Die Spieldateien und die BIOS-Dateien einer Konsole musst du selbst von deiner eigenen Konsole oder deinen eigenen Medien holen.

## Das Gaming-Paket in „Hardware & Treiber“

Für Spiele, die mit dem Standard-System nicht laufen, gibt es in **Hardware & Treiber** den Bereich **Gaming**. Er ist aus, bis du ihn einschaltest. Das ist eine Notlösung, keine normale Einstellung:

- Vor der Installation erklärt Serafino, was sich ändert, und fragt nach dem Eltern-Passwort.
- Danach wird eine Sicherung des Systems angelegt (Timeshift). Schlägt sie fehl, wird nichts installiert.
- Serafino holt Mesa und einen neueren Kernel aus den Backports. Danach ist der Rückweg zu Debian 13 gesperrt.
- Die Sicherungen aus diesem Vorgang werden nach 14 Tagen automatisch gelöscht.
- Die Programme selbst (Steam, Lutris, Minecraft, Emulatoren) kannst du im App Store ganz normal wieder entfernen.

> **Wichtig:** Mit Secure Boot erscheint nach der Installation eines Nvidia-Treibers beim nächsten Start einmal ein blauer Bildschirm. Dort bestätigst du den angezeigten Code, dann lädt der Treiber.

## Nvidia und zwei Grafikchips

Bei Nvidia-Karten ab der Turing-Generation (GTX 16xx, RTX 20xx und neuer) holt der Gaming-Knopf den Treiber direkt aus Nvidias Paketquelle. Ältere Karten bleiben beim Debian-Treiber unter **Grafik**.

Hat der Rechner zwei Grafikchips und der Nvidia-Treiber ist installiert, starten Steam, Lutris und Heroic automatisch auf der Nvidia-Karte. Andere Spiele startest du per Rechtsklick → **Mit dedizierter Grafikkarte starten**.
## Fortnite (nur Beta, ab 14)

Fortnite läuft unter Linux seit dem 2. Dezember in einer Beta. Es ist die Windows-Version, die über Proton läuft. Die Altersgrenze ist 14.

**Das braucht dein Computer:** Secure Boot muss an sein, mit einem Schlüssel, den der Anti-Cheat erkennt. Außerdem braucht er einen TPM-2.0-Chip und eine aktivierte IOMMU. Ohne diese Voraussetzungen startet Fortnite nicht. Steam Deck und Steam Machine werden nicht unterstützt.

**So bekommst du den Launcher:**

1. Den Epic Games Launcher lädst du über die Hilfeseite von Epic herunter: https://www.epicgames.com/help/fortnite-battle-royale-c-34254770/a22610900
2. Alternativ geht es über Heroic Games Launcher. Den findest du im App Store (Gaming-Liste). Eine Anleitung steht auf https://heroicgameslauncher.com/fortnite-linux
3. Fortnite installierst du im Launcher. Ein Epic-Konto brauchst du dafür.

> **Hinweis für Eltern:** Heroic blockiert Fortnite standardmäßig. Die Einstellung „Installation von Spielen mit defektem oder gesperrtem Anti-Cheat erlauben“ schaltest du nur selbst ein, nicht das Kind.
