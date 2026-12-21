# Google Play Richtlinien-Checkliste — FitnessKind - MemberApp (Android-Store)

**Prüfdatum:** 21. Dezember 2026 (Europe/Berlin)  
**Paketname:** `de.fitnesskind.app` (Play-Flavor) · **Ziel-SDK:** Android 16 (API Level 36) · **Format:** Android App Bundle (`.aab`)

## Offizielle geprüfte Quellen (Stand 21.12.2026)
1. **Target API Level Requirement** (`https://developer.android.com/google/play/requirements/target-sdk`, aktualisiert 16.12.2026): Seit 31.08.2026 müssen alle neuen Apps und Updates mindestens **Android 16 (API 36)** als `targetSdk` verwenden.
2. **16-KB Memory Page Size Compatibility** (`https://developer.android.com/guide/practices/page-sizes`, aktualisiert 09.12.2026): Pflicht für Apps mit Ziel Android 15+ (harte Durchsetzung ab 01.02.2027).
3. **Account Deletion & Data Safety** (`https://support.google.com/googleplay/android-developer/answer/13327111` & `.../answer/10787469`): Pflicht für In-App-Kontolöschung **und** öffentlich erreichbaren Web-Löschlink im Data-Safety-Formular.
4. **Google Play Policy Updates & UGC / Social Safety** (`https://support.google.com/googleplay/android-developer/announcements/13412212`, 09.12.2026): Melden/Blockieren, Moderation für Community & Iron Soul, ehrliche Altersfreigabe.

## Richtlinien-Checkliste Punkt für Punkt

| # | Anforderung | Status | Beleg / Grund |
|---|---|---|---|
| 1 | Ziel-SDK >= Android 16 (API 36) | `[x]` Erledigt | `compileSdk = 36`, `targetSdk = 36` in `app/build.gradle.kts` geprüft |
| 2 | Paket-ID `de.fitnesskind.app` & Format `.aab` | `[x]` Erledigt | Play-Flavor baut `app-play-release.aab` mit `applicationId = "de.fitnesskind.app"` |
| 3 | 16-KB-Seitengröße (ELF Alignment) | `[x]` Erledigt | Automatische Prüfung im CI-Build (`verify-play-store-compliance.py` + `build-android-apk.yml`), 0 `.glb` in der App |
| 4 | Kein Selbst-Updater / kein `REQUEST_INSTALL_PACKAGES` | `[x]` Erledigt | Im `play`-Flavor via `tools:node="remove"` aus dem Manifest entfernt & `ALLOW_SELF_UPDATE = false` |
| 5 | Nur nötige Berechtigungen mit verständlicher Begründung | `[x]` Erledigt | Dokumentiert in `docs/BERECHTIGUNGEN_AUDIT.md` |
| 6 | In-App-Kontolöschung vorhanden | `[x]` Erledigt | Direkt in `Menü -> System & Daten -> Konto löschen` implementiert |
| 7 | Öffentlich erreichbarer Web-Link zur Kontolöschung | `[ ]` Offen (Erik) | Erst wenn die öffentliche FitnessKind-Webseite/Domain live ist, diese URL im Play-Console Data-Safety-Formular hinterlegen |
| 8 | Data Safety ehrlich aus echten Datenflüssen abgeleitet | `[x]` Vorbereitet | E-Mail, Name, Profilbild/Community-Beiträge, optionaler grober Standort (C.Map), verschlüsselt via HTTPS/Firebase, kein Weiterverkauf |
| 9 | UGC-Moderation & Altersfreigabe für Community + Iron Soul | `[x]` Im Code | Melden- & Blockieren-Funktionen vorhanden; IARC-Fragebogen in Play Console für 16+/18+ (Iron Soul) von Erik auszufüllen |
| 10 | Signierung & Release getrennt von Debug, 0 Schlüssel im Repo | `[x]` Erledigt | `.gitignore` schützt `*.jks`/`*.keystore`/`*.p12`; Signierung nur über CI-Secrets |
| 11 | Google Play Console Account, Zahlung, Identitätsprüfung & Store-Eintrag | `[ ]` Offen (Erik) | Nur durch Erik mit eigenem Google-Play-Developer-Konto möglich |
| 12 | Geschlossener Test (Closed Testing: 12 Tester, 14 Tage) & Prüfer-Testzugang | `[ ]` Offen (Erik) | Wie von Erik festgelegt für Januar/Februar vorgesehen; Testzugang (synthetisches Prüfer-Konto ohne 2FA) vor Einreichung in Play Console hinterlegen |

## Nächste Schritte für Erik bis zur Einreichung
1. Google Play Developer Konto verifizieren & neue App `FitnessKind` (`de.fitnesskind.app`) anlegen.
2. Öffentliche Datenschutz-URL und Web-Kontolöschungs-URL hinterlegen.
3. Das signierte `.aab` aus dem GitHub Release laden und im Track **Geschlossener Test** hochladen (Januar/Februar: mind. 12 Tester für 14 Tage).
4. Data Safety, IARC-Altersfreigabe (inkl. Community & Iron Soul) und ein nicht-persönliches Prüfer-Testkonto in der Play Console eintragen.
5. Nach 14 Tagen Geschlossenem Test den Produktions-Rollout beantragen.
