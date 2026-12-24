# Green Ping Client for Windows

نسخه‌ها در [GitHub Releases](https://github.com/rgoogoonani/wg-client/releases) با برچسب `windows-vX.Y.Z` منتشر می‌شوند.
Releases are published in GitHub Releases with the tag `windows-vX.Y.Z`.

## نصب / Install

فایل `Green-Ping-Client-<version>-setup.exe` را دانلود و اجرا کنید و مراحل را ادامه دهید. برنامه خودش سرویس، درایورهای شبکه و
OpenVPN را نصب می‌کند و لازم نیست چیز دیگری نصب کنید.
Download `Green-Ping-Client-<version>-setup.exe`, run it and follow the steps. It installs the service, the network drivers and
OpenVPN; nothing else is needed.

* Windows 10 or 11, 64-bit (x64). Setup asks for administrator rights once; the app itself runs as a normal user.
* Needs Microsoft Edge WebView2, which Windows 11 and most Windows 10 PCs already have; setup installs it if missing.
* Uninstall from Settings → Apps. Your configs and usage history stay in `%ProgramData%\Green Ping Client` and come back
  if you reinstall.
* Installing over the first beta (called WG Client) removes it and keeps its configs, usage history and settings.
* The setup has no code signing certificate yet, so Windows may show "Windows protected your PC": press More info, then
  Run anyway. `SHA256SUMS.txt` in each release lists the file hashes.

## قابلیت‌ها / Features

* AmneziaWG (up to 3.1), WireGuard and OpenVPN 2.7 (DCO, with TAP fallback)
* Import: drag and drop a zip of many configs or single `.conf` / `.ovpn` files, paste a config, a `vpn://` key or a
  subscription link with auto-update
* Modes: Everyday (whole PC, Iranian sites direct, kill switch, auto-reconnect and failover) and Gaming (only the selected
  programs through the VPN, best config for the chosen game server)
* Split tunneling («تفکیک ترافیک»): one list of the programs that use the VPN, picked from the running or installed ones,
  or presets: Games, Discord, Browsers, Telegram, Social. Gaming mode starts it with the known games and Discord
* Per-config usage charts (last hour, 24 hours, 7 days, 30 days, 12 months), per-app usage, live speed, data limits
* Line quality: ping, jitter, loss and fluctuation from you to your router, Iranian internet, the VPN server and the
  internet through the VPN, colored green to red, with a plain-language diagnosis
* Game server test (UDP, ICMP and TCP) for many PC and mobile games including PUBG Mobile; configs ranked by ping to the
  chosen server, with a "without VPN" baseline. OpenVPN configs are tested too, without connecting to them
* Smart connect (best config by quality), tray menu, notifications, start with Windows, Persian and English, dark and light
* Updates from inside the app: it looks for a new version every 12 hours and installs it when you press the button

## مجوزها / Licenses

The setup bundles OpenVPN 2.7 with its tap-windows6 and ovpn-dco drivers (unmodified, signed by OpenVPN Inc.; OpenVPN is
GPL-2.0 and its source archive is attached to each release), Wintun (prebuilt, signed by WireGuard LLC), amneziawg-go
(MIT), gVisor (Apache-2.0), Wails (MIT), React (MIT) and the Vazirmatn font (OFL-1.1). The full license texts are installed
in the `licenses` folder next to the app.
