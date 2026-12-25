#!/usr/bin/env python3
"""Baut die Installationsanleitung als PDF aus INSTALLATION.md.

Aufruf (aus ~/kids-distro):
    python3 helper/anleitung-pdf.py

Schreibt Serafino-Installationsanleitung.pdf in den Projektordner.
Braucht: python3-markdown, python3-weasyprint
    sudo apt install python3-markdown python3-weasyprint
Schriften (Fredoka, Atkinson Hyperlegible, SIL OFL) liegen in helper/fonts/.
"""
import datetime
import os
import re
import sys

import markdown
from weasyprint import HTML

HIER = os.path.dirname(os.path.abspath(__file__))
PROJ = os.path.dirname(HIER)
QUELLE = os.path.join(PROJ, "INSTALLATION.md")
ZIEL = sys.argv[1] if len(sys.argv) > 1 else os.path.join(PROJ, "Serafino-Installationsanleitung.pdf")
FINO = os.path.join(PROJ, "config/includes.chroot/usr/share/serafino/icons/fino.png")
FONTS = os.path.join(HIER, "fonts")
MONATE = ["Januar", "Februar", "März", "April", "Mai", "Juni", "Juli", "August",
          "September", "Oktober", "November", "Dezember"]
heute = datetime.date.today()
STAND = "Stand: %s %d" % (MONATE[heute.month - 1], heute.year)


def schrift(name, datei, gewicht, stil="normal"):
    pfad = os.path.join(FONTS, datei)
    if not os.path.exists(pfad):
        return ""
    return ("@font-face{font-family:'%s';src:url('file://%s');font-weight:%s;font-style:%s}\n"
            % (name, pfad, gewicht, stil))


FONT_CSS = (schrift("Fredoka", "fredoka-latin-600-normal.woff2", 600)
            + schrift("Fredoka", "fredoka-latin-700-normal.woff2", 700)
            + schrift("Atkinson Hyperlegible", "atkinson-hyperlegible-latin-400-normal.woff2", 400)
            + schrift("Atkinson Hyperlegible", "atkinson-hyperlegible-latin-700-normal.woff2", 700)
            + schrift("Atkinson Hyperlegible", "atkinson-hyperlegible-latin-400-italic.woff2", 400, "italic"))

CSS = FONT_CSS + """
@page { size: A4; margin: 20mm 19mm 20mm 19mm;
  @bottom-left { content: "Serafino · Installationsanleitung"; font: 8.5pt 'Atkinson Hyperlegible', sans-serif; color: #56636f; }
  @bottom-right { content: "Seite " counter(page) " von " counter(pages); font: 8.5pt 'Atkinson Hyperlegible', sans-serif; color: #56636f; } }
@page titel { margin: 0; @bottom-left { content: none } @bottom-right { content: none } }
body { font-family: 'Atkinson Hyperlegible', 'DejaVu Sans', sans-serif; font-size: 10.5pt; line-height: 1.5; color: #1d2329; }
.titel { page: titel; width: 210mm; height: 297mm; position: relative; overflow: hidden; color: #fff; text-align: center;
  background: radial-gradient(ellipse at 50% 45%, #33548f 0%, #1c2d5a 45%, #111c3d 100%); }
.titel .mond { position: absolute; top: 26mm; right: 30mm; width: 22mm; height: 22mm; border-radius: 50%;
  box-shadow: -6mm 3mm 0 0 #f6d36b; }
.titel .stern { position: absolute; width: 1.2mm; height: 1.2mm; border-radius: 50%; background: #fff; opacity: .8; }
.titel img { width: 62mm; margin-top: 92mm; }
.titel h1 { font-family: 'Fredoka', sans-serif; font-weight: 700; font-size: 34pt; margin: 8mm 0 3mm; border: 0; color: #fff; }
.titel .unter { font-size: 12pt; opacity: .9; }
.titel .huegel { position: absolute; left: -20mm; right: -20mm; bottom: -60mm; height: 110mm; border-radius: 50%;
  background: #1a2a52; }
.titel .stand { position: absolute; left: 0; right: 0; bottom: 14mm; font-size: 9pt; opacity: .75; }
.kopf { background: #2d8655; color: #fff; border-radius: 4mm; padding: 6mm 52mm 6mm 8mm; position: relative; margin-bottom: 6mm; min-height: 22mm; }
.kopf h1 { font-family: 'Fredoka', sans-serif; font-weight: 700; font-size: 21pt; line-height: 1.15; margin: 0; color: #fff; }
.kopf img { position: absolute; right: 6mm; top: -4mm; width: 34mm; }
h2 { font-family: 'Fredoka', sans-serif; font-weight: 700; font-size: 16pt; color: #1d2b4f; border-left: 2mm solid #2d8655;
  padding-left: 3.5mm; margin: 9mm 0 4mm; page-break-after: avoid; }
h3 { font-family: 'Fredoka', sans-serif; font-weight: 600; font-size: 12.5pt; color: #2d8655; margin: 6mm 0 2mm; page-break-after: avoid; }
p, li { orphans: 3; widows: 3; }
ul, ol { padding-left: 6mm; } li { margin: 1mm 0; }
ol > li::marker { font-weight: 700; color: #2d8655; } ul > li::marker { color: #2d8655; }
code { font-family: 'DejaVu Sans Mono', monospace; font-size: 8.8pt; background: #eef3f7; border-radius: 1.2mm; padding: .3mm 1.2mm; color: #33424f; }
pre { background: #eef3f7; border-radius: 2mm; padding: 3mm 4mm; white-space: pre-wrap; } pre code { padding: 0; background: none; }
a { color: #1f5f8b; text-decoration: underline; }
blockquote { margin: 5mm 0; padding: 4mm 5mm 4mm 15mm; background: #fff4e5; border-radius: 3mm; position: relative; page-break-inside: avoid; }
blockquote::before { content: "!"; position: absolute; left: 4mm; top: 4mm; width: 7mm; height: 7mm; border-radius: 50%;
  background: #f0932b; color: #fff; font-weight: 700; text-align: center; line-height: 7mm; }
blockquote p { margin: 0; }
hr { border: 0; border-top: 1px dotted #c9d3db; margin: 7mm 0; }
table { border-collapse: collapse; width: 100%; margin: 3mm 0; font-size: 9.5pt; }
th, td { border: 1px solid #d9e3ea; padding: 1.8mm 2.5mm; text-align: left; vertical-align: top; } th { background: #eef5f1; }
"""


def main():
    md = open(QUELLE, encoding="utf-8").read()
    # erste Überschrift wird zum grünen Kopf
    m = re.match(r"#\s+(.+)\n", md)
    titel = m.group(1).strip() if m else "Serafino installieren"
    rumpf = md[m.end():] if m else md
    # Links auf andere Projektdateien zeigen im PDF auf GitHub
    rumpf = re.sub(r"\]\((?!https?:|#|mailto:)([^)]+)\)", r"](https://github.com/Bigbear4501/Serafino/blob/main/\1)", rumpf)
    inhalt = markdown.markdown(rumpf, extensions=["tables", "fenced_code", "sane_lists"])
    sterne = "".join('<i class="stern" style="left:%dmm;top:%dmm"></i>' % (x, y) for x, y in
                     [(22, 30), (48, 62), (80, 18), (130, 44), (160, 80), (35, 110), (185, 120), (100, 70), (60, 150), (175, 165)])
    html = f"""<!DOCTYPE html><html lang="de"><head><meta charset="utf-8"><title>Serafino – Installationsanleitung</title>
<style>{CSS}</style></head><body>
<section class="titel">{sterne}<i class="mond"></i>
  <img src="file://{FINO}" alt="Fino">
  <h1>Installationsanleitung</h1>
  <div class="unter">Serafino herunterladen, auf einen USB-Stick bringen und installieren</div>
  <i class="huegel"></i><div class="stand">{STAND}</div>
</section>
<div class="kopf"><h1>{titel}</h1><img src="file://{FINO}" alt=""></div>
{inhalt}
</body></html>"""
    HTML(string=html, base_url=PROJ).write_pdf(ZIEL)
    print("Geschrieben:", ZIEL)


if __name__ == "__main__":
    main()
