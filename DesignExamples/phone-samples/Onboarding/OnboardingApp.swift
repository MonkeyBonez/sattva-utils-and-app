import SwiftUI
import UserNotifications

/// The app's onboarding on its own, to walk through again and again.
@main
struct OnboardingApp: App {
    @Environment(\.scenePhase) private var scenePhase
    @State private var isShowing = true

    var body: some Scene {
        WindowGroup {
            Start(isShowing: $isShowing)
        }
        .onChange(of: scenePhase) {
            // A sample must not send the weekly notifications that onboarding sets up.
            UNUserNotificationCenter.current().removeAllPendingNotificationRequests()
        }
    }
}

private struct Start: View {
    @Environment(\.colorScheme) private var colorScheme
    @Binding var isShowing: Bool

    var body: some View {
        ZStack {
            (colorScheme == .light ? AppColors.parchment.linearGradient : AppColors.peacockBackground).ignoresSafeArea()
            Button("Start onboarding again") { isShowing = true }
                .font(.custom(Fonts.verseFontName, size: 24))
                .foregroundStyle(colorScheme == .light ? AppColors.lightPeacock : AppColors.parchment)
        }
        .fullScreenCover(isPresented: $isShowing) { OnboardingView() }
    }
}
