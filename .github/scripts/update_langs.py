"""Rewrite the language badges in README.md from profile/top-langs.svg."""
import re
from pathlib import Path
from urllib.parse import quote

STYLE = {
    "Jupyter Notebook": ("Jupyter", "F37626", "jupyter", "white"),
    "HTML": ("HTML5", "E34F26", "html5", "white"),
    "TypeScript": ("TypeScript", "3178C6", "typescript", "white"),
    "PLpgSQL": ("PostgreSQL", "4169E1", "postgresql", "white"),
    "Python": ("Python", "3776AB", "python", "white"),
    "Go": ("Go", "00ADD8", "go", "white"),
    "JavaScript": ("JavaScript", "F7DF1E", "javascript", "black"),
    "R": ("R", "276DC3", "r", "white"),
    "Shell": ("Shell", "4EAA25", "gnubash", "white"),
}
START, END = "<!-- LANGS:START -->", "<!-- LANGS:END -->"

svg = Path("profile/top-langs.svg").read_text(encoding="utf-8")
items = re.findall(r'data-testid="lang-name"[^>]*>\s*(.+?)\s+([\d.]+)%\s*<', svg)
if not items:
    raise SystemExit("no languages found in top-langs.svg")

badges = []
for name, pct in items:
    label, color, logo, logo_color = STYLE.get(name, (name, "555555", "", "white"))
    msg = quote(f"{float(pct):.2f}%", safe="")
    url = (f"https://img.shields.io/badge/{quote(label, safe='')}-{msg}-{color}"
           f"?style=for-the-badge&logo={logo}&logoColor={logo_color}")
    badges.append(f'<img src="{url}" alt="{label} {pct}%" />')

block = f"{START}\n" + "\n".join(badges) + f"\n{END}"
readme = Path("README.md")
text = readme.read_text(encoding="utf-8")
new = re.sub(re.escape(START) + r".*?" + re.escape(END), lambda _: block, text, flags=re.S)
readme.write_text(new, encoding="utf-8")
