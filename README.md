# FitnessKind - MemberApp (Android-Store)

> **Letzter GitHub-Upload:** Zuletzt am **21. Dezember 2026 um 17:50 Uhr (MEZ)** auf GitHub (`origin/main`) hochgeladen – **Teilweise erledigt (Google-Play-Store-Veröffentlichungsprojekt für `de.fitnesskind.app` fertig aufgebaut & per CI `#50845543897` grün verifiziert: Play-AAB mit `targetSdk=36`, `REQUEST_INSTALL_PACKAGES` entfernt, 0 `.glb`, Richtlinien-Check Stand 21.12.2026; Play-Console-Konto, Upload-Keystore, geschlossener 14-Tage-Test & Einreichung bleiben offene Schritte für Erik) · Rückgabe-PDF: `agent-bericht-2026-12-21-1750.pdf`**. Gemeinsame Code- und Cloud-Basis mit [`FitnessKind - MemberApp (Android-Dev)`](https://github.com/erikgoersch0401-design/FitnessKind-MemberApp-Android-Dev).

## Architektur: Gemeinsamer Code, keine auseinanderlaufende Kopie
- **Single Source of Truth:** Der App-Quellcode liegt in `FitnessKind-MemberApp-Android-Dev` (`master`). Dieses Store-Projekt baut ausschließlich das **Google-Play-Store-Flavor (`playRelease`, `de.fitnesskind.app`)** als **Android App Bundle (`.aab`)** mit strikter Store-Richtlinien-Prüfung (`scripts/verify-play-store-compliance.py`).
- **Keine geheimen Schlüssel im Repo:** Signierung erfolgt ausschließlich über GitHub Secrets (für offiziellen Play-Upload mit Eriks Upload-Keystore).

## Dokumentation & Checklisten (Stand der offiziellen Play-Prüfung: 21.12.2026)
- [Google Play Richtlinien-Checkliste (21.12.2026)](docs/GOOGLE_PLAY_RICHTLINIEN_CHECKLISTE_2026-12-21.md)
- [Unterschiede Android-Dev vs. Android-Store](docs/DEV_VS_STORE_UNTERSCHIEDE.md)
- [Berechtigungen-Audit (entfernte & begründete Rechte)](docs/BERECHTIGUNGEN_AUDIT.md)
