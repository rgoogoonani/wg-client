## Green Ping Client برای اندروید — نسخهٔ ۱.۰.۰

اولین نسخهٔ نهایی: کلاینت ساده برای AmneziaWG (تا ۳.۱)، WireGuard و OpenVPN، هم برای استفادهٔ روزمره و هم برای بازی.

**کدام فایل؟** برای بیشتر گوشی‌ها `Green-Ping-Client-1.0.0-arm64-v8a.apk`. اگر مطمئن نیستید `universal`. (اندروید ۸ به بالا)

روی نسخه‌های قبلی نصب می‌شود و کانفیگ‌ها و آمار سر جایشان می‌مانند. اگر بتا ۶ را دارید، از داخل خود برنامه آپدیت کنید.

### تغییرات نسخهٔ ۱.۰.۰
- اولین نسخهٔ نهایی برنامه؛ دورهٔ آزمایشی تمام شد.
- برنامه همان بتا ۶ است و چیزی در کارکردش عوض نشده.
- از این به بعد فقط نسخه‌های نهایی به شما پیشنهاد می‌شوند، نه نسخه‌های آزمایشی.

### امکانات
- وارد کردن کانفیگ با فایل زیپ، فایل، کد QR، کلیپ‌بورد، کلید `vpn://` و لینک اشتراک
- حالت روزمره: همهٔ برنامه‌ها از VPN، سایت‌های ایرانی مستقیم، و رفتن خودکار روی کانفیگ بعدی وقتی یکی قطع شود
- حالت گیمینگ: فقط بازی و دیسکورد از VPN، با بهترین کانفیگ برای سرور همان بازی
- تفکیک ترافیک برای هر برنامه، با دسته‌های آمادهٔ بازی، دیسکورد، مرورگر، تلگرام و شبکه‌های اجتماعی
- نمودار مصرف هر کانفیگ، سرعت لحظه‌ای و سقف مصرف ماهانه با هشدار
- پایش کیفیت خط (پینگ، جیتر، نوسان و افت بسته) با رنگ سبز تا قرمز، و تست پینگ سرور بیش از ۲۰ بازی از جمله پابجی موبایل
- آپدیت از داخل برنامه، دکمهٔ تنظیمات سریع، ویجت، پشتیبان‌گیری، فارسی و انگلیسی، تم تیره و روشن

**محدودیت:** موقع عوض کردن کانفیگ، اینترنت یک لحظه (تا حدود ۲ ثانیه روی اندروید ۸ و ۱۰، نیم ثانیه روی ۱۳ و ۱۶) از بیرون VPN رد می‌شود. گزینهٔ «مسدود کردن اتصال بدون VPN» در تنظیمات اندروید جلویش را می‌گیرد.

اگر مشکلی دیدید از بخش تنظیمات ← گزارش‌ها خروجی بگیرید و بفرستید.

---

### English
The first stable release of Green Ping Client for Android: a simple client for AmneziaWG (up to 3.1), WireGuard and OpenVPN, for everyday use and gaming. Android 8.0+. Pick `arm64-v8a` for most phones, `universal` if unsure. Installs over the betas and keeps your data; from beta 6, update inside the app.

### Changes in 1.0.0
- The first stable release; the beta phase is over.
- The app is the same as beta 6; nothing about how it works has changed.
- From now on you are offered stable versions only, no test versions.

### Features
- Import configs from a zip, files, QR codes, the clipboard, `vpn://` keys and subscription links
- Everyday mode: all apps through the VPN, Iranian sites direct, automatic switch to the next config when one fails
- Gaming mode: only the game and Discord through the VPN, on the best config for that game's server
- Split tunnel per app, with presets for games, Discord, browsers, Telegram and social apps
- Usage charts per config, live speed, monthly data caps with alerts
- Line quality (ping, jitter, fluctuation, loss) colored green to red, and a ping test for the servers of 20+ games including PUBG Mobile
- Updates inside the app, Quick Settings tile, widget, backup, Persian and English, dark and light

**Known limit:** switching to a different config leaves a short gap outside the VPN (about 2 s at most on Android 8 and 10, half a second on 13 and 16). Android's "Block connections without VPN" covers it.

**Signing certificate SHA-256:** `F0:92:F7:EF:F3:B8:C3:B5:63:4F:09:ED:28:27:2B:07:4A:94:81:72:8B:DE:70:11:70:79:C9:B0:D3:C4:63:34`
File hashes are in `SHA256SUMS.txt`.

**Licenses:** the APK bundles OpenVPN 2.7.10 and LZO 2.10 (GPL-2.0), OpenSSL 3.5.5 (Apache-2.0), LZ4 1.10.0 (BSD-2-Clause), amneziawg-go (MIT), gVisor (Apache-2.0) and Vazirmatn (OFL-1.1). The unmodified OpenVPN, LZO and LZ4 sources and `build-openvpn.sh` (the script that builds the OpenVPN binary) are attached; OpenSSL is the upstream 3.5.5 release from openssl.org.
