# Berechtigungen-Audit — FitnessKind - MemberApp (Android-Store)

| Berechtigung | Status im Store-AAB (`play`) | Verständliche Begründung |
|---|---|---|
| `android.permission.INTERNET` & `ACCESS_NETWORK_STATE` | Beibehalten | Verbindung zur Firebase-Cloud (`fitnessapp-c2e81`) und ehrliche Offline-Erkennung |
| `android.permission.CAMERA` | Beibehalten (Runtime-Abfrage) | Nur bei aktivem QR-Studio-Check-in, Profilbild oder Beitrag/Story |
| `android.permission.READ_MEDIA_IMAGES` / Photo Picker | Beibehalten (System-Picker bevorzugt) | Auswahl von Profilbildern, Beiträgen oder Trainingsbildern nur auf Nutzeraktion |
| `android.permission.ACCESS_COARSE_LOCATION` / `ACCESS_FINE_LOCATION` | Beibehalten (freiwillig, Standard aus) | Nur bei aktiver Nutzung von Studios in der Nähe oder freiwilliger Community Map (C.Map) |
| `android.permission.POST_NOTIFICATIONS` | Beibehalten (Runtime ab Android 13+) | Erinnerungen zu Nachrichten, Kursen und Studio-Hinweisen |
| `android.permission.REQUEST_INSTALL_PACKAGES` | **ENTFERNT im Store-Build** | Google Play verbietet Selbst-Updater; per `src/play/AndroidManifest.xml` (`tools:node="remove"`) zuverlässig entfernt und im CI geprüft |
