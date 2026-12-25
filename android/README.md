# Green Ping Client for Android

نسخه‌ها در [GitHub Releases](https://github.com/rgoogoonani/wg-client/releases) با برچسب `android-vX.Y.Z` منتشر می‌شوند.
Releases are published in GitHub Releases with the tag `android-vX.Y.Z`.

## کدام فایل را نصب کنم؟ / Which APK?

| فایل / File | برای / For |
| --- | --- |
| `Green-Ping-Client-<version>-arm64-v8a.apk` | بیشتر گوشی‌های امروزی / most phones from the last ~8 years |
| `Green-Ping-Client-<version>-armeabi-v7a.apk` | گوشی‌های قدیمی ۳۲ بیتی / older 32-bit phones |
| `Green-Ping-Client-<version>-universal.apk` | اگر مطمئن نیستید (حجم بیشتر) / if unsure (bigger download) |
| `Green-Ping-Client-<version>-x86_64.apk`, `-x86.apk` | شبیه‌ساز و Chromebook / emulators and Chromebooks |

Android 8.0 (API 26) or newer. Betas 1 and 2 were published as `WG-Client-…` (the app's first name); they update in place to the new name.

## امضای برنامه / Signing certificate

همهٔ نسخه‌ها با یک کلید امضا می‌شوند. اثر انگشت SHA-256 گواهی:
Every release is signed with the same key. Certificate SHA-256:

```
F0:92:F7:EF:F3:B8:C3:B5:63:4F:09:ED:28:27:2B:07:4A:94:81:72:8B:DE:70:11:70:79:C9:B0:D3:C4:63:34
```

Check with `apksigner verify --print-certs Green-Ping-Client-*.apk`. `SHA256SUMS.txt` in each release lists the file hashes.

## قابلیت‌ها / Features

* AmneziaWG (up to 3.1), WireGuard and OpenVPN 2.7
* Import: zip of many configs, files, QR code (camera or image), clipboard, `vpn://` keys, subscription links with auto-update
* Modes: Everyday (all apps, Iranian sites direct, kill switch, auto-failover) and Gaming (only the game and Discord, best config for the chosen game server)
* Per-app split tunnel with presets: Games, Discord, Browsers, Telegram, Social
* Per-config usage charts (24 hours, 30 days, 12 months in the Solar Hijri calendar), live speed, monthly data caps with alerts
* Line quality: ping, jitter, loss and fluctuation from you to your router, Iranian internet, the VPN server and the internet through the VPN, colored green to red, with a plain-language diagnosis
* Game server test (UDP, ICMP and TCP) for 20+ games including PUBG Mobile; configs ranked by ping to the chosen server
* Updates from inside the app: it looks for a new version twice a day and installs it when you press the button
* Quick Settings tile, home-screen widget, backup and restore, QR export, logs, Persian and English, dark and light

## مجوزها / Licenses

The app bundles OpenVPN 2.7 and LZO (GPL-2.0), OpenSSL 3.5 (Apache-2.0), LZ4 (BSD-2-Clause), amneziawg-go (MIT),
gVisor (Apache-2.0) and the Vazirmatn font (OFL-1.1). Each release attaches the unmodified OpenVPN, LZO and LZ4 source
archives and the script that builds the OpenVPN binary; OpenSSL 3.5.5 is the upstream release from openssl.org.
