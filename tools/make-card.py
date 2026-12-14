#!/usr/bin/env python3
"""Builds the fridge card (A6, portrait): print/fridge-card.svg and print/fridge-card.pdf.

The QR code is drawn by the lodge panel's own encoder (c5l-services/tv-welcome/wifi_qr.py in Cirque5lodge/C5L),
so no outside service ever sees the address. Run from this folder:

    python3 tools/make-card.py /path/to/C5L/c5l-services/tv-welcome/wifi_qr.py

Needs rsvg-convert (brew install librsvg) for the PDF. Change URL below if the address ever moves.
"""
import base64
import importlib.util
import subprocess
import sys
from pathlib import Path

URL = "https://guide.cirque5lodge.com"
SHOWN = "guide.cirque5lodge.com"

here = Path(__file__).resolve().parent.parent
spec = importlib.util.spec_from_file_location("wifi_qr", sys.argv[1])
qr = importlib.util.module_from_spec(spec)
spec.loader.exec_module(qr)
modules = qr.build_c5l_tv_qr_modules(URL)
n = len(modules)
quiet = 4
size = n + 2 * quiet
cells = "".join(f"M{c + quiet} {r + quiet}h1v1h-1z" for r, row in enumerate(modules) for c, dark in enumerate(row) if dark)
crest = base64.b64encode((here / "print" / "crest.png").read_bytes()).decode()

QR_MM = 58
qx = (105 - QR_MM) / 2
svg = f'''<svg xmlns="http://www.w3.org/2000/svg" width="105mm" height="148mm" viewBox="0 0 105 148">
  <title>Cirque 5 Lodge: scan for the lodge guide</title>
  <rect width="105" height="148" fill="#ffffff"/>
  <rect width="105" height="50" fill="#112836"/>
  <image href="data:image/png;base64,{crest}" x="32.5" y="6" width="40" height="40"/>
  <text x="52.5" y="68" text-anchor="middle" font-family="Gelasio, Georgia, serif" font-size="8" fill="#112836">Scan for the lodge guide</text>
  <svg x="{qx}" y="74" width="{QR_MM}" height="{QR_MM}" viewBox="0 0 {size} {size}" shape-rendering="crispEdges">
    <rect width="{size}" height="{size}" fill="#ffffff"/>
    <path fill="#112836" d="{cells}"/>
  </svg>
  <text x="52.5" y="142" text-anchor="middle" font-family="Selawik, 'Segoe UI', Helvetica, Arial, sans-serif" font-size="4.6" font-weight="600" fill="#112836">{SHOWN}</text>
</svg>
'''
(here / "print" / "fridge-card.svg").write_text(svg)
subprocess.run(["rsvg-convert", "-f", "pdf", "-o", str(here / "print" / "fridge-card.pdf"), str(here / "print" / "fridge-card.svg")], check=True)
print("wrote print/fridge-card.svg and print/fridge-card.pdf")
