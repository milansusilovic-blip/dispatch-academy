import Capacitor
import UIKit

/// Instagram "Sharing to Stories" for iOS. Prepared for the update that gets a Meta App ID.
/// To activate: copy into ios/App/App, and register it in a CAPBridgeViewController subclass:
///   override open func capacitorDidLoad() { bridge?.registerPluginInstance(IgStoriesPlugin()) }
@objc(IgStoriesPlugin)
public class IgStoriesPlugin: CAPPlugin, CAPBridgedPlugin {
    public let identifier = "IgStoriesPlugin"
    public let jsName = "IgStories"
    public let pluginMethods: [CAPPluginMethod] = [CAPPluginMethod(name: "share", returnType: CAPPluginReturnPromise)]

    @objc func share(_ call: CAPPluginCall) {
        guard let appId = call.getString("appId"), !appId.isEmpty,
              let b64 = call.getString("image"), let data = Data(base64Encoded: b64) else { call.reject("MISSING_ARGS"); return }
        DispatchQueue.main.async {
            guard let url = URL(string: "instagram-stories://share?source_application=\(appId)"),
                  UIApplication.shared.canOpenURL(url) else { call.reject("NO_INSTAGRAM"); return }
            UIPasteboard.general.setItems([["com.instagram.sharedSticker.backgroundImage": data]],
                                          options: [.expirationDate: Date().addingTimeInterval(300)])
            UIApplication.shared.open(url, options: [:]) { _ in call.resolve() }
        }
    }
}
