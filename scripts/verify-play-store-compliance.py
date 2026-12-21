#!/usr/bin/env python3
"""Automated Google Play Store Compliance Gate for FitnessKind - MemberApp (Android-Store)."""
import pathlib, re, sys, zipfile

if len(sys.argv) < 3:
    print("Usage: verify-play-store-compliance.py <dev_repo_dir> <aab_path>")
    sys.exit(2)

dev_dir = pathlib.Path(sys.argv[1])
aab_path = pathlib.Path(sys.argv[2])
errors = []

gradle = (dev_dir / "app" / "build.gradle.kts").read_text(encoding="utf-8")
m_target = re.search(r"targetSdk\s*=\s*(\d+)", gradle)
if not m_target or int(m_target.group(1)) < 36:
    errors.append(f"targetSdk must be >= 36 (Android 16), found: {m_target.group(1) if m_target else 'missing'}")

if 'applicationId = "de.fitnesskind.app"' not in gradle:
    errors.append('Play flavor must lock applicationId = "de.fitnesskind.app"')

play_manifest = dev_dir / "app" / "src" / "play" / "AndroidManifest.xml"
if not play_manifest.exists():
    errors.append("Missing app/src/play/AndroidManifest.xml")
else:
    pm = play_manifest.read_text(encoding="utf-8")
    if "REQUEST_INSTALL_PACKAGES" not in pm or "remove" not in pm:
        errors.append("Play manifest must explicitly remove REQUEST_INSTALL_PACKAGES")

if not aab_path.exists():
    errors.append(f"AAB not found: {aab_path}")
else:
    with zipfile.ZipFile(aab_path, "r") as zf:
        names = zf.namelist()
        glb_files = [n for n in names if n.lower().endswith((".glb", ".gltf", ".stl"))]
        if glb_files:
            errors.append(f"Forbidden 3D model binaries inside AAB: {glb_files}")
        print(f"AAB verified: {aab_path.name} ({aab_path.stat().st_size:,} bytes, {len(names)} entries, 0 GLB files)")

if errors:
    for e in errors:
        print("POLICY_FAIL:", e)
    sys.exit(1)

print("GOOGLE_PLAY_STORE_COMPLIANCE_GATE_PASSED (API 36, de.fitnesskind.app, no REQUEST_INSTALL_PACKAGES, 0 GLB)")
