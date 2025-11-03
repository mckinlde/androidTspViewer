Flutter frontend app (DeskDisplay)

Displays status and timestamp from your scraper JSON in a simple auto-refreshing UI.


📁 Flutter project structure
deskdisplay/
└── lib/
    └── main.dart


pubspec.yaml additions
dependencies:
  http: ^1.2.0
  flutter:
    sdk: flutter


📲 How to run the display app

On your Android device (same one running Termux backend):

flutter run


or install via flutter build apk && adb install build/app/outputs/flutter-apk/app-release.apk

It will poll your Flask backend every 5 seconds and update the display.