# Unterschiede: Android-Dev vs. Android-Store

Gemeinsamer Quellcode (`FitnessKind-MemberApp-Android-Dev@master`) und gemeinsame Cloud (`fitnessapp-c2e81`). Unterschiede bestehen ausschließlich dort, wo Google Play Store-Richtlinien, Signierung oder Verteilung es zwingend verlangen:

| Merkmal | `FitnessKind - MemberApp (Android-Dev)` | `FitnessKind - MemberApp (Android-Store)` |
|---|---|---|
| Zweck | Entwicklung, Direkt-Test auf Eriks Handy, Emulator-Walkthrough | Saubere Veröffentlichung im Google Play Store |
| Gradle-Flavor | `direct` | `play` |
| `applicationId` / Paketname | `com.example.fitnesskindv6` *(Kompatibilität bestehender Dev-Installationen)* | `de.fitnesskind.app` *(verbindliche Play-Store-ID)* |
| Artefakt-Format | Direct-APK (`FitnessKind-MemberApp-Android-Dev-release-bXX.apk`) | Android App Bundle (`FitnessKind-MemberApp-Android-Store-de.fitnesskind.app-bXX.aab`) |
| In-App-APK-Updater | Aktiv (`ALLOW_SELF_UPDATE = true`) | **Deaktiviert** (`ALLOW_SELF_UPDATE = false`, Updates nur über Google Play) |
| `REQUEST_INSTALL_PACKAGES` | Nur in `direct` für Direkt-APK-Installation | **Entfernt** (`tools:node="remove"` im `play`-Manifest, Play-Richtlinie) |
| Signierung | Fester Dev-/Release-Keystore über CI-Secrets | Play-App-Signatur (Upload-Keystore über CI-Secrets, Google verwaltet App Signing Key) |
| Cloud / Datenwelt | `fitnessapp-c2e81` (identisch) | `fitnessapp-c2e81` (identisch) |
