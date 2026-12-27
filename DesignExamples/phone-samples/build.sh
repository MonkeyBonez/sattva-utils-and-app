#!/bin/bash
# Phone samples from the app's real code: ./build.sh sim | phone <device id>. ONLY="wheel page" picks some of them.
set -euo pipefail
cd "$(dirname "$0")"
python3 generate.py && ruby project.rb 2>/dev/null
if [ "$1" = sim ]; then SDK=iphonesimulator; DEST='platform=iOS Simulator,name=iPhone 17 Pro'; else SDK=iphoneos; DEST="id=$2"; fi
for SAMPLE in "sheet:1 Sheet" "page:2 Next page" "wheel:3 Wheel opens" "onboarding:Onboarding"; do
  KIND=${SAMPLE%%:*}
  case " ${ONLY:-$KIND} " in *" $KIND "*) ;; *) continue ;; esac
  xcodebuild build -project PhoneSamples.xcodeproj -scheme PhoneSamples -destination "$DEST" -derivedDataPath build -allowProvisioningUpdates \
    COMPILER_INDEX_STORE_ENABLE=NO SAMPLE_KIND=$KIND "PRODUCT_BUNDLE_IDENTIFIER=Sne.SattvicSample.$KIND" \
    "INFOPLIST_KEY_CFBundleDisplayName=${SAMPLE#*:}" > build-$KIND.log 2>&1 || { grep -E "error:" build-$KIND.log | sort -u | head -20; exit 1; }
  APP="build/Build/Products/Debug-$SDK/PhoneSamples.app"
  if [ "$1" = sim ]; then xcrun simctl install "iPhone 17 Pro" "$APP"; else xcrun devicectl device install app --device "$2" "$APP" | grep -E "bundleID|rror"; fi
  echo "installed ${SAMPLE#*:}"
done
