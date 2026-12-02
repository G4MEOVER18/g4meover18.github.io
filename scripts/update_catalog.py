#!/usr/bin/env python3
"""Aktualisiert das REPOS-Array in index.html anhand von `gh repo list --json`.

- Kuratierte Felder (cat, d, flag, rel) bleiben erhalten.
- Sterne (s), Sprache (lang) und Wiki-Flag-unabhängige Daten werden aktualisiert.
- Repos, die privat, archiviert oder nicht mehr vorhanden sind, werden entfernt.
- Neue öffentliche Repos kommen mit cat "Ökosystem" ans Ende (zur manuellen Einordnung).
- Private Repos werden strikt ausgeschlossen.

Aufruf: update_catalog.py <repos.json> [index.html]
JSON-Felder: name, description, stargazerCount, isArchived, visibility, primaryLanguage{name}
"""
import json, re, sys

EXCLUDE = {"g4meover18.github.io", "G4MEOVER18"}  # Hub selbst + Profil-Repo
data_path = sys.argv[1]
html_path = sys.argv[2] if len(sys.argv) > 2 else "index.html"

repos = {r["name"]: r for r in json.load(open(data_path, encoding="utf-8"))
         if str(r.get("visibility", "")).upper() == "PUBLIC"
         and not r.get("isArchived") and r["name"] not in EXCLUDE}

html = open(html_path, encoding="utf-8").read()
m = re.search(r"(const REPOS = \[\n)(.*?)(\n\];)", html, re.S)
if not m:
    sys.exit("REPOS-Array nicht gefunden")
blocks = re.split(r"(?<=\}),\n(?=  \{n:)", m.group(2))
out, seen = [], set()
for b in blocks:
    name = re.match(r'\s*\{n:"([^"]+)"', b).group(1)
    r = repos.get(name)
    if not r:
        print("entfernt:", name); continue
    seen.add(name)
    b = re.sub(r"\bs:\d+", f"s:{r['stargazerCount']}", b, count=1)
    lang = (r.get("primaryLanguage") or {}).get("name")
    if lang:
        b = re.sub(r'lang:"[^"]*"', f'lang:{json.dumps(lang)}', b, count=1)
    out.append(b)
for name, r in sorted(repos.items()):
    if name in seen: continue
    print("neu:", name)
    lang = (r.get("primaryLanguage") or {}).get("name") or "–"
    d = (r.get("description") or "").strip() or "Noch keine Beschreibung."
    out.append(f'  {{n:{json.dumps(name)}, cat:"Ökosystem", lang:{json.dumps(lang, ensure_ascii=False)}, '
               f's:{r["stargazerCount"]}, w:false,\n   d:{json.dumps(d, ensure_ascii=False)}}}')
html = html[:m.start(2)] + ",\n".join(out) + html[m.end(2):]
open(html_path, "w", encoding="utf-8").write(html)
