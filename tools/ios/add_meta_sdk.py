#!/usr/bin/env python3
"""Adds the Meta (Facebook) SDK to the generated iOS project.

Run in CI after `npx cap sync ios` (sync rewrites Package.swift, so this must come last).
- adds facebook-ios-sdk (FacebookCore) to CapApp-SPM/Package.swift
- initialises the SDK in AppDelegate and asks the iOS tracking question (ATT)
- writes the localized tracking purpose text (InfoPlist.strings) for every game language
Info.plist keys (FacebookAppID, FacebookClientToken, SKAdNetworkItems...) are set by the workflow.
The SDK itself reads the ATT answer: people who say "Ask App Not to Track" are only
measured through Meta's privacy-preserving Aggregated Event Measurement, IDFA is never read.
"""
import json, os, re, sys

ROOT = sys.argv[1] if len(sys.argv) > 1 else "ios/App"

def fail(msg):
    print("::error::" + msg)
    sys.exit(1)

# 1. Swift package -----------------------------------------------------------
pkg_path = os.path.join(ROOT, "CapApp-SPM", "Package.swift")
pkg = open(pkg_path).read()
if "facebook-ios-sdk" not in pkg:
    pkg, n1 = re.subn(r"(dependencies:\s*\[)",
                      r'\1\n        .package(url: "https://github.com/facebook/facebook-ios-sdk.git", .upToNextMajor(from: "18.1.1")),',
                      pkg, count=1)
    pkg, n2 = re.subn(r'(\.product\(name:\s*"Capacitor",\s*package:\s*"capacitor-swift-pm"\),?)',
                      r'\1\n                .product(name: "FacebookCore", package: "facebook-ios-sdk"),',
                      pkg, count=1)
    if n1 != 1 or n2 != 1:
        print(pkg)
        fail("Package.swift layout not recognised")
    # a trailing comma may now be missing after the Capacitor product line
    pkg = re.sub(r'(package:\s*"capacitor-swift-pm"\))\n(\s*\.product\(name: "FacebookCore")', r'\1,\n\2', pkg)
    open(pkg_path, "w").write(pkg)
print("Package.swift OK")

# 2. AppDelegate ---------------------------------------------------------------
ad_path = os.path.join(ROOT, "App", "AppDelegate.swift")
ad = open(ad_path).read()
if "FacebookCore" not in ad:
    ad = ad.replace("import Capacitor", "import Capacitor\nimport FacebookCore\nimport AppTrackingTransparency", 1)
    ad, n1 = re.subn(r"(didFinishLaunchingWithOptions launchOptions: \[UIApplication\.LaunchOptionsKey: Any\]\?\) -> Bool \{)",
                     r"""\1
        ApplicationDelegate.shared.application(application, didFinishLaunchingWithOptions: launchOptions)
        // Ask the iOS tracking question (iOS shows it only while the answer is still "not determined").
        // Works for scene-based and classic app lifecycles.
        NotificationCenter.default.addObserver(forName: UIApplication.didBecomeActiveNotification, object: nil, queue: .main) { _ in
            if #available(iOS 14, *) {
                DispatchQueue.main.asyncAfter(deadline: .now() + 1.5) {
                    if UIApplication.shared.applicationState == .active && ATTrackingManager.trackingAuthorizationStatus == .notDetermined {
                        ATTrackingManager.requestTrackingAuthorization { _ in }
                    }
                }
            }
        }""", ad, count=1)
    n2 = 1
    if n1 != 1 or n2 != 1:
        print(ad)
        fail("AppDelegate.swift layout not recognised")
    open(ad_path, "w").write(ad)
print("AppDelegate OK")

# 3. Localized ATT purpose text --------------------------------------------------
here = os.path.dirname(os.path.abspath(__file__))
texts = json.load(open(os.path.join(here, "att_texts.json"), encoding="utf-8"))
app_dir = os.path.join(ROOT, "App")
for loc, txt in texts.items():
    d = os.path.join(app_dir, loc + ".lproj")
    os.makedirs(d, exist_ok=True)
    esc = txt.replace("\\", "\\\\").replace('"', '\\"')
    with open(os.path.join(d, "InfoPlist.strings"), "w", encoding="utf-8") as f:
        f.write('"NSUserTrackingUsageDescription" = "%s";\n' % esc)
open(os.path.join(ROOT, "att_locales.txt"), "w").write(" ".join(texts.keys()))
print("InfoPlist.strings written for", len(texts), "locales")
