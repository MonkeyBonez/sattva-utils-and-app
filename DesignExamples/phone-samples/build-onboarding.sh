#!/bin/bash
# The app's current onboarding as its own app: ./build-onboarding.sh sim | phone <device id>
set -euo pipefail
cd "$(dirname "$0")"
ONBOARDING=1 ruby project.rb 2>/dev/null
if [ "$1" = sim ]; then SDK=iphonesimulator; DEST='platform=iOS Simulator,name=iPhone 17 Pro'; else SDK=iphoneos; DEST="id=$2"; fi
xcodebuild build -project Onboarding.xcodeproj -scheme PhoneSamples -destination "$DEST" -derivedDataPath build -allowProvisioningUpdates \
  COMPILER_INDEX_STORE_ENABLE=NO SAMPLE_KIND=onboarding PRODUCT_BUNDLE_IDENTIFIER=Sne.SattvicSample.onboarding \
  INFOPLIST_KEY_CFBundleDisplayName=Onboarding > build-onboarding.log 2>&1 || { grep -E "error:" build-onboarding.log | sort -u | head -20; exit 1; }
APP="build/Build/Products/Debug-$SDK/PhoneSamples.app"
if [ "$1" = sim ]; then xcrun simctl install "iPhone 17 Pro" "$APP"; else xcrun devicectl device install app --device "$2" "$APP" | grep -E "bundleID|rror"; fi
echo "installed Onboarding"
