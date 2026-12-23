## Green Ping Client برای اندروید — نسخهٔ آزمایشی ۱.۰.۰ بتا ۶

**کدام فایل؟** برای بیشتر گوشی‌ها `Green-Ping-Client-1.0.0-beta.6-arm64-v8a.apk`. اگر مطمئن نیستید `universal`. (اندروید ۸ به بالا)

روی نسخه‌های قبلی نصب می‌شود و کانفیگ‌ها و آمار سر جایشان می‌مانند. این نسخه را باید یک بار دستی نصب کنید؛ نسخه‌های بعدی از داخل خود برنامه نصب می‌شوند.

### تغییرات بتا ۶
**آپدیت از داخل برنامه**
- برنامه روزی دو بار و موقع باز شدن دنبال نسخهٔ جدید می‌گردد و در صفحهٔ اصلی و با اعلان خبر می‌دهد. کلید روشن و خاموشش در تنظیمات است.
- با یک دکمه نسخهٔ جدید دانلود و بررسی می‌شود و نصب‌کنندهٔ اندروید باز می‌شود. اگر اینترنت قطع شود، دانلود از همان جا ادامه پیدا می‌کند.
- اگر VPN وصل باشد، بعد از آپدیت خودش دوباره وصل می‌شود.

**رفع باگ**
- گاهی کانفیگی که دیر جواب می‌داد، بعد از وصل شدن کانفیگ بعدی اینترنت را قطع می‌کرد؛ درست شد.
- بعضی کدهای QR که برنامه می‌ساخت از روی عکس خوانده نمی‌شدند؛ درست شد. عکس کدهای برنامه‌های دیگر هم بهتر خوانده می‌شود.

### وضعیت این نسخه
کد این نسخه با تست‌های خودکار روی شبیه‌ساز اندروید ۱۳ و ۱۶ و با سرورهای واقعی WireGuard، AmneziaWG و OpenVPN آزمایش شده است؛ اندروید ۸ و ۱۰ پیش از آخرین اصلاح‌ها (کد QR) آزمایش شدند. فایل نصبی منتشرشده (x86_64) هم روی اندروید ۱۰ از بتا ۵ آپدیت شد و با هر سه پروتکل وصل شد. روی گوشی واقعی، با اینترنت داخل ایران و اسکن QR با دوربین هنوز آزمایش نشده است. اگر مشکلی دیدید از بخش تنظیمات ← گزارش‌ها خروجی بگیرید و بفرستید.

**محدودیت:** موقع عوض کردن کانفیگ، اینترنت یک لحظه (تا حدود ۲ ثانیه روی اندروید ۸ و ۱۰، نیم ثانیه روی ۱۳ و ۱۶) از بیرون VPN رد می‌شود. گزینهٔ «مسدود کردن اتصال بدون VPN» در تنظیمات اندروید جلویش را می‌گیرد.

---

### English
Beta 6 of Green Ping Client for Android. Installs over the earlier betas and keeps your data. Android 8.0+. Pick `arm64-v8a` for most phones. Install this one by hand; later versions can be installed from inside the app.

### Changes in beta 6
**Updates inside the app**
- The app looks for a newer version twice a day and when it is opened, and tells you on the home page and with a notification. The switch is in the settings.
- One button downloads and verifies the new version and opens Android's installer. A download that breaks off goes on where it stopped.
- A connected VPN comes back by itself after the update.

**Fixed**
- A config that was slow to answer could cut the internet after the next config had already connected.
- Some QR codes made by the app could not be read from a picture. Pictures of codes from other apps are read better too.

### About this version
The code passes the automated tests on emulators with Android 13 and 16, against real WireGuard, AmneziaWG and OpenVPN servers; Android 8 and 10 were tested before the last fixes (QR codes). The published x86_64 APK was also installed over beta 5 on Android 10 and connected with all three protocols. Not tested: physical phones, networks inside Iran, scanning a QR code with a camera.

**Known limit:** switching to a different config leaves a short gap outside the VPN (about 2 s at most on Android 8 and 10, half a second on 13 and 16). Android's "Block connections without VPN" covers it.

**Signing certificate SHA-256:** `F0:92:F7:EF:F3:B8:C3:B5:63:4F:09:ED:28:27:2B:07:4A:94:81:72:8B:DE:70:11:70:79:C9:B0:D3:C4:63:34`
File hashes are in `SHA256SUMS.txt`.

**Licenses:** the APK bundles OpenVPN 2.7.10 and LZO 2.10 (GPL-2.0), OpenSSL 3.5.5 (Apache-2.0), LZ4 1.10.0 (BSD-2-Clause), amneziawg-go (MIT), gVisor (Apache-2.0) and Vazirmatn (OFL-1.1). The unmodified OpenVPN, LZO and LZ4 sources and `build-openvpn.sh` (the script that builds the OpenVPN binary) are attached; OpenSSL is the upstream 3.5.5 release from openssl.org.
