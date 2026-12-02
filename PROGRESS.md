# PROGRESS

Fortschritt der autonomen Weiterentwicklung (Hub-Seite + CI-Ökosystem).

## Backlog
- [x] CI-Vorlagen: python-lint, platformio-build, flipper-fap, rollout.sh (bereits vorhanden)
- [ ] CI-Vorlagen: pages-deploy.yml, tag-basiertes Release mit Changelog
- [ ] Firmware-Manifeste real machen (firmware/<repo>/, status "ready")
- [x] Katalog-Autoupdate: `.github/workflows/update-catalog.yml` + `scripts/update_catalog.py`
- [x] SEO: robots.txt, sitemap.xml
- [ ] SEO: JSON-LD (Person/SoftwareApplication), OpenGraph-Vorschaubild
- [ ] Design/Interaktivität: Detail-Modals, Tastaturnavigation, Barrierefreiheit

## Hinweise
- PNS-001 (privates Regelwerk) war am 2026-12-02 nicht erreichbar → konservativ gehandelt, keine fremden Repos angefasst.
- Katalog-Update erhält kuratierte Felder (cat, d, flag, rel); neue Repos landen in „Ökosystem“, nicht mehr vorhandene/private/archivierte werden entfernt.
- Das Commit-Autorenfeld im Workflow nutzt die GitHub-noreply-Adresse.

## Lauf-Log
- 2026-12-02: Katalog-Autoupdate (Workflow + Skript, lokal mit Testdaten geprüft), robots.txt, sitemap.xml, PROGRESS.md angelegt.
