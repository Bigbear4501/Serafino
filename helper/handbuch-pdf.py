#!/usr/bin/env python3
"""Baut das Eltern-Handbuch als PDF aus den Kapiteln in usr/share/serafino/hilfe/.

Aufruf (aus ~/kids-distro):
    python3 helper/handbuch-pdf.py config/includes.chroot/usr/share/serafino/hilfe/Eltern-Handbuch.pdf

Braucht: python3-markdown, python3-weasyprint
    sudo apt install python3-markdown python3-weasyprint
"""
import glob
import os
import sys

import markdown
from weasyprint import HTML

if len(sys.argv) != 2:
    sys.exit("Aufruf: python3 helper/handbuch-pdf.py ZIEL.pdf")

ziel = sys.argv[1]
hilfe = os.path.join(os.path.dirname(ziel) or ".", "")
kapitel = sorted(glob.glob(os.path.join(hilfe, "[0-9][0-9]-*.md")))
if not kapitel:
    sys.exit("Keine Kapitel gefunden in " + hilfe)

CSS = """
@page { size: A4; margin: 22mm 20mm 22mm 20mm;
        @bottom-center { content: counter(page); font-size: 9pt; color: #56636f; } }
body { font-family: "Atkinson Hyperlegible", "DejaVu Sans", sans-serif; font-size: 11pt; line-height: 1.45; color: #1d2329; }
h1 { font-family: "Fredoka", "DejaVu Sans", sans-serif; color: #1f5f8b; font-size: 22pt;
     border-bottom: 2px solid #d9e6ee; padding-bottom: 4pt; page-break-before: always; margin-top: 0; }
h2 { color: #1f5f8b; font-size: 14pt; margin-top: 16pt; }
h3 { font-size: 12pt; margin-top: 12pt; }
table { border-collapse: collapse; width: 100%; margin: 8pt 0; }
th, td { border: 1px solid #d9e6ee; padding: 4pt 6pt; text-align: left; }
th { background: #eef5f9; }
code, pre { font-family: "DejaVu Sans Mono", monospace; font-size: 9.5pt; }
pre { background: #f3f8fb; border: 1px solid #d9e6ee; padding: 6pt; white-space: pre-wrap; }
blockquote { margin: 8pt 0; padding: 6pt 10pt; border-left: 4px solid #f2a51f; background: #fff8e8; }
.titel { text-align: center; margin-top: 60mm; }
.titel h1 { border: none; font-size: 30pt; page-break-before: avoid; }
"""

teile = []
teile.append('<div class="titel"><h1>Serafino – Eltern-Handbuch</h1>'
             '<p>Kinderschutz für den Computer und die Familie</p></div>')
for pfad in kapitel:
    with open(pfad, encoding="utf-8") as f:
        teile.append(markdown.markdown(f.read(), extensions=["tables", "fenced_code"]))

html = ('<!doctype html><html lang="de"><head><meta charset="utf-8">'
        '<title>Serafino – Eltern-Handbuch</title>'
        f'<style>{CSS}</style></head><body>' + "\n".join(teile) + '</body></html>')

HTML(string=html, base_url=hilfe).write_pdf(ziel)
print("Geschrieben:", ziel, "aus", len(kapitel), "Kapiteln")
