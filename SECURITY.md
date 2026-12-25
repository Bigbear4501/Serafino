# Sicherheit

Serafino soll Kinder schützen. Deshalb nehmen wir jede Lücke ernst, besonders alles, womit ein Kind den Kinderschutz umgehen kann.

## Was ist ein Sicherheitsproblem?

Zum Beispiel:

- Ein Kinderkonto kommt an Eltern-Rechte, ins Kontrollzentrum oder an fremde Dateien.
- Die Bildschirmzeit, der Kinderschutz-Filter, die Sperren in Firefox oder der Startbildschirm der Kleinen lassen sich umgehen.
- Ein Programm oder Update aus dem Serafino-Archiv verhält sich gefährlich.

Normale Fehler, die nichts mit Sicherheit zu tun haben, meldest du bitte ganz normal als [Fehler](../../issues/new/choose).

## So meldest du ein Sicherheitsproblem

**Bitte nicht öffentlich** in den Issues oder Diskussionen. Sonst lesen Kinder vielleicht mit, wie es geht, bevor es behoben ist.

Melde es stattdessen privat über GitHub: **[Sicherheitsproblem melden](../../security/advisories/new)**. Das sehen nur die Betreuer des Projekts.

Schreib dazu bitte:

- was man tun muss, damit es passiert (Schritt für Schritt)
- in welchem Konto (Kinderkonto, welches Alter, oder Eltern-Konto)
- welche Serafino-Version und ob installiert oder im Live-Modus

Serafino ist ein Hobby-Projekt. Wir melden uns so schnell wie möglich, meist innerhalb weniger Tage. Ist die Lücke behoben, kommt die Korrektur über das Paketarchiv von selbst auf alle Rechner.

## Welche Versionen bekommen Korrekturen?

| Version | Sicherheitskorrekturen |
|---|---|
| Serafino 1 (1.0 und neuer) | ✅ ja |
| 1.0 RC1 und Beta 2 | ✅ ja – sie bekommen über die Updates denselben Stand wie 1.0 |
| Beta 1 und Alpha-Versionen | ❌ nein, bitte neu installieren |

Updates von Debian selbst (zum Beispiel für Firefox oder den Kernel) kommen direkt von Debian und werden jeden Tag von selbst installiert.

## Der Serafino-Schlüssel

Alle Pakete aus dem Serafino-Archiv und die Prüfsummen der ISO sind mit diesem Schlüssel unterschrieben:

```
Serafino Paketarchiv
ed25519, gültig bis 22.11.2031
Fingerabdruck: C207 1895 9362 B2F8 A3F1  E3D5 13C8 8339 3569 CB29
```

Wie du die ISO damit prüfst, steht in der [Installationsanleitung](INSTALLATION.md).
