"""Comprobaciones basicas del sitio estatico.

- Todas las rutas locales (href/src) existen.
- El sitemap solo lista paginas que existen.
- No hay emojis (solo se permiten iconos reales).
- Cada imagen declara texto alternativo.
"""

import re
import sys
import xml.etree.ElementTree as ET
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
PAGES = ["index.html", "cv.html", "caso-devsecops.html"]
# Emojis reales. Los simbolos tipograficos del diseno (check, cruz, corchetes) no cuentan.
EMOJI = re.compile("[\U0001F300-\U0001FAFF\u2600-\u26FF\u2705\u274C\u2728\u2B50]")
ATTR = re.compile(r'(?:href|src)="([^"]+)"')
IMG = re.compile(r"<img\b[^>]*>")
errors: list[str] = []


def is_external(ref: str) -> bool:
    return ref.startswith(("http://", "https://", "mailto:", "tel:", "data:", "#"))


for name in PAGES:
    text = (ROOT / name).read_text(encoding="utf-8")
    for ref in ATTR.findall(text):
        if is_external(ref):
            continue
        target = ROOT / ref.split("#")[0].split("?")[0]
        if not target.exists():
            errors.append(f"{name}: ruta local inexistente: {ref}")
    for tag in IMG.findall(text):
        if " alt=" not in tag:
            errors.append(f"{name}: imagen sin alt: {tag[:70]}")
    for number, line in enumerate(text.splitlines(), 1):
        if EMOJI.search(line):
            errors.append(f"{name}:{number}: emoji encontrado")

ns = {"s": "http://www.sitemaps.org/schemas/sitemap/0.9"}
for loc in ET.parse(ROOT / "sitemap.xml").getroot().findall(".//s:loc", ns):
    path = loc.text.replace("https://kikegonram.github.io/", "") or "index.html"
    if not (ROOT / path).exists():
        errors.append(f"sitemap.xml: la pagina no existe: {loc.text}")

if errors:
    print("\n".join(errors))
    sys.exit(1)
print("Sitio correcto.")
