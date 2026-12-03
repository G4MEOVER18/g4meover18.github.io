# PROGRESS

Fortlaufendes Backlog und Lauf-Log der automatischen Weiterentwicklung.

## Backlog
- [x] CI-Vorlagen: python-lint, platformio-build, flipper-fap, rollout.sh (früher erledigt)
- [x] CI-Vorlage pages-deploy.yml
- [x] CI-Vorlage tag-basiertes Release mit Changelog (firmware.bin + manifest.json als Release-Asset, esptool merge_bin)
- [ ] Firmware-Manifeste real machen (firmware/<repo>/, FIRMWARES-Array auf „ready“)
- [ ] Katalog-Autoupdate: update-catalog.yml (nur öffentliche, nicht archivierte Repos)
- [ ] Design/Interaktivität: Detail-Modals, Tastaturnavigation, OpenGraph-Vorschaubild, Barrierefreiheit
- [x] SEO/Meta: sitemap.xml, robots.txt, JSON-LD (Person/WebSite), canonical, og:url
- [ ] JSON-LD SoftwareApplication pro Tool (nach Katalog-Autoupdate)

## Lauf-Log
- 2026-11-25: PROGRESS.md angelegt; SEO-Grundlage (sitemap, robots, JSON-LD, canonical) umgesetzt.
- 2026-12-03: pages-deploy.yml und release-esp32.yml (merge_bin, manifest.json, Changelog) ergänzt; Rollout nur als auskommentierte Einzelfreigabe-Zeilen. PNS-001 nicht erreichbar → konservativ. Release-Vorlage ungetestet (kein ESP32-Repo lokal).
