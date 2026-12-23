## Green Ping Client برای اندروید — نسخهٔ آزمایشی ۱.۰.۰ بتا ۵

**کدام فایل؟** برای بیشتر گوشی‌ها `Green-Ping-Client-1.0.0-beta.5-arm64-v8a.apk`. اگر مطمئن نیستید `universal`. (اندروید ۸ به بالا)

روی نسخه‌های قبلی نصب می‌شود و کانفیگ‌ها و آمار سر جایشان می‌مانند.

### تغییرات بتا ۵
**اتصال**
- OpenVPN روی اندروید ۸ و ۱۰ اصلاً وصل نمی‌شد؛ درست شد.
- با روشن بودن «سایت‌های ایرانی مستقیم»، اندروید ۸ و ۱۰ بعد از اتصال تا چند ثانیه اینترنت را از بیرون VPN رد می‌کردند؛ درست شد.
- وقتی اتصال قطع می‌شود، برنامه تا وصل شدن دوباره تلاش می‌کند و در این مدت چیزی از بیرون VPN رد نمی‌شود.
- جابه‌جایی بین وای‌فای و دیتای موبایل تشخیص داده می‌شود و اتصال ادامه پیدا می‌کند.
- قطع شدن سرور WireGuard و AmneziaWG درست تشخیص داده می‌شود.
- اگر اندروید برنامه را ببندد یا برنامه به‌روزرسانی شود، اتصال خودش برمی‌گردد.
- سرورهای قدیمی OpenVPN (مثل AES-256-CBC) پشتیبانی می‌شوند و رمز اشتباه درست گزارش می‌شود.

**امنیت**
- کانفیگ OpenVPN ناشناس نمی‌تواند به فایل‌های برنامه دسترسی بگیرد.
- لینک‌های `vpn://` و `wgclient://` قبل از افزودن کانفیگ از شما اجازه می‌گیرند.

**بقیه**
- آمار مصرف روی اندروید ۸ تا ۱۰ ذخیره نمی‌شد؛ درست شد.
- لینک‌های اشتراک http و لینک‌هایی که به آدرس دیگری می‌روند هم کار می‌کنند.
- زبان اعلان‌ها با زبان برنامه یکی شد و نوار وضعیت در تم تیره خوانا شد.

### وضعیت این نسخه
کد این نسخه با ۴۶ تست خودکار روی شبیه‌ساز اندروید ۸، ۱۰، ۱۳ و ۱۶ و با سرورهای واقعی WireGuard، AmneziaWG و OpenVPN آزمایش شده است. فایل نصبی منتشرشده (x86_64) هم روی اندروید ۱۰ از بتا ۴ آپدیت شد و با هر سه پروتکل وصل شد. روی گوشی واقعی، با اینترنت داخل ایران و اسکن QR با دوربین هنوز آزمایش نشده است. اگر مشکلی دیدید از بخش تنظیمات ← گزارش‌ها خروجی بگیرید و بفرستید.

**محدودیت:** موقع عوض کردن کانفیگ، اینترنت یک لحظه (تا حدود ۲ ثانیه روی اندروید ۸ و ۱۰، نیم ثانیه روی ۱۳ و ۱۶) از بیرون VPN رد می‌شود. گزینهٔ «مسدود کردن اتصال بدون VPN» در تنظیمات اندروید جلویش را می‌گیرد.

---

### English
Beta 5 of Green Ping Client for Android. Installs over the earlier betas and keeps your data. Android 8.0+. Pick `arm64-v8a` for most phones.

Fixed: OpenVPN did not start on Android 8 and 10; with "Iranian sites direct" on, those versions sent traffic around the VPN for several seconds after connecting; reconnecting now keeps trying and nothing leaves the VPN meanwhile; changes between Wi-Fi and mobile data are noticed; dead WireGuard/AmneziaWG servers are recognised; the VPN comes back after an app update or when Android kills the app; OpenVPN servers with an old cipher only work and a wrong password is reported as one; options in OpenVPN configs go through an allow-list; `vpn://` and `wgclient://` links ask first; usage was not saved on Android 8 to 10; subscriptions over http and with redirects work.

The code of this version passes 46 automated tests on emulators with Android 8, 10, 13 and 16, against real WireGuard, AmneziaWG and OpenVPN servers. The published x86_64 APK was also installed over beta 4 on Android 10 and connected with all three protocols. Not tested: physical phones, networks inside Iran, scanning a QR code with a camera.

**Known limit:** switching to a different config leaves a short gap outside the VPN (about 2 s at most on Android 8 and 10, half a second on 13 and 16). Android's "Block connections without VPN" covers it.

**Signing certificate SHA-256:** `F0:92:F7:EF:F3:B8:C3:B5:63:4F:09:ED:28:27:2B:07:4A:94:81:72:8B:DE:70:11:70:79:C9:B0:D3:C4:63:34`
File hashes are in `SHA256SUMS.txt`.

**Licenses:** the APK bundles OpenVPN 2.7.10 and LZO 2.10 (GPL-2.0), OpenSSL 3.5.5 (Apache-2.0), LZ4 1.10.0 (BSD-2-Clause), amneziawg-go (MIT), gVisor (Apache-2.0) and Vazirmatn (OFL-1.1). The unmodified OpenVPN, LZO and LZ4 sources and `build-openvpn.sh` (the script that builds the OpenVPN binary) are attached; OpenSSL is the upstream 3.5.5 release from openssl.org.
