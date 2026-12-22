# FitnessKind - MemberApp (Android-Store)

> **Letzter GitHub-Upload:** Zuletzt am **22. Dezember 2026 um 19:40 Uhr (MEZ)** auf GitHub (`origin/main`) hochgeladen – **Eriks Drive-Regel & GitHub-Actions-Speicherschutz umgesetzt:** `actions/upload-artifact` in `.github/workflows/build-android-store-release.yml` per `if: false` abgeschaltet (kein Befüllen des 500-MB-GitHub-Actions-Speichers mehr; große Dateien/PDFs nur Google Drive, 0 neue PDFs in Git) · **Rote Rückgabe-PDF (nur Google Drive): `agent-bericht-2026-12-22-1940.pdf`** *(Google Drive `Agent-Berichte` ID `1Chms8QDUBqEy97P2SACRAK5NvugyqjYS` & `PDF-Historie` ID `1E94vIGXNd2VuZZ7MQVjG0sHKWDIjidfg`)*. *(Vorheriger Stand 21.12.2026 17:50 MEZ: Google-Play-Store-Projekt `de.fitnesskind.app` Play-AAB CI `#50845543897` grün unverändert erhalten; Play-Console-Konto, Upload-Keystore & Einreichung bleiben offene Schritte für Erik.)* Gemeinsame Code- und Cloud-Basis mit [`FitnessKind - MemberApp (Android-Dev)`](https://github.com/erikgoersch0401-design/FitnessKind-MemberApp-Android-Dev).

## Architektur: Gemeinsamer Code, keine auseinanderlaufende Kopie
- **Single Source of Truth:** Der App-Quellcode liegt in `FitnessKind-MemberApp-Android-Dev` (`master`). Dieses Store-Projekt baut ausschließlich das **Google-Play-Store-Flavor (`playRelease`, `de.fitnesskind.app`)** als **Android App Bundle (`.aab`)** mit strikter Store-Richtlinien-Prüfung (`scripts/verify-play-store-compliance.py`).
- **Keine geheimen Schlüssel im Repo:** Signierung erfolgt ausschließlich über GitHub Secrets (für offiziellen Play-Upload mit Eriks Upload-Keystore).

## Dokumentation & Checklisten (Stand der offiziellen Play-Prüfung: 21.12.2026)
- [Google Play Richtlinien-Checkliste (21.12.2026)](docs/GOOGLE_PLAY_RICHTLINIEN_CHECKLISTE_2026-12-21.md)
- [Unterschiede Android-Dev vs. Android-Store](docs/DEV_VS_STORE_UNTERSCHIEDE.md)
- [Berechtigungen-Audit (entfernte & begründete Rechte)](docs/BERECHTIGUNGEN_AUDIT.md)
