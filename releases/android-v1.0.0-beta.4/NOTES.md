## Green Ping Client برای اندروید — نسخهٔ آزمایشی ۱.۰.۰ بتا ۴

**کدام فایل؟** برای بیشتر گوشی‌ها `Green-Ping-Client-1.0.0-beta.4-arm64-v8a.apk`. اگر مطمئن نیستید `universal`. (اندروید ۸ به بالا)

### تغییرات بتا ۴
- نام جدید: **Green Ping Client** با آیکون جدید بدون پس‌زمینه
- طرح سبز برای تم تیره و روشن
- روی نسخه‌های قبلی (WG Client) نصب می‌شود و کانفیگ‌ها و آمار سر جایشان می‌مانند

### تغییرات بتا ۲
- انتخاب بازی در حالت گیمینگ از بین برنامه‌ها و بازی‌های نصب‌شده
- زبان یکدست: فارسی پیش‌فرض؛ نام بازی‌ها و سرورها هم‌زبان با برنامه
- رفع لگ در لیست‌های بلند (کانفیگ‌ها، مصرف، تست بازی)
- متن کوتاه‌تر و طبیعی‌تر دکمه‌ها؛ رفع رفتن متن زیر نوار وضعیت

### قابلیت‌ها
- AmneziaWG (تا ۳.۱)، WireGuard و OpenVPN ۲.۷
- افزودن همهٔ کانفیگ‌ها با یک فایل زیپ، فایل، QR، کلیپ‌بورد، کلید `vpn://` و لینک اشتراک با به‌روزرسانی خودکار
- دو حالت: **روزمره** (همهٔ برنامه‌ها، سایت‌های ایرانی مستقیم، قطع اینترنت هنگام قطع VPN، جابه‌جایی خودکار) و **گیمینگ** (فقط بازی و دیسکورد، بهترین کانفیگ برای سرور بازی)
- انتخاب برنامه‌ها برای VPN با دسته‌های آماده: بازی‌ها، دیسکورد، مرورگرها، تلگرام، شبکه‌های اجتماعی
- نمودار مصرف هر کانفیگ (۲۴ ساعت، ۳۰ روز، ۱۲ ماه شمسی)، سرعت زنده، سقف ماهانه با هشدار
- پایش کیفیت خط: پینگ، جیتر، افت و نوسان از شما تا مودم، اینترنت ایران، سرور VPN و اینترنت از راه VPN، با رنگ سبز تا قرمز و توضیح ساده
- تست سرور ۲۵ بازی (UDP، ICMP و TCP) از جمله پابجی موبایل و مرتب‌سازی کانفیگ‌ها بر اساس پینگ
- کاشی تنظیمات سریع، ویجت، پشتیبان‌گیری، خروجی QR، فارسی و انگلیسی، تم تیره و روشن

### وضعیت این نسخه
این نسخه با آزمون‌های خودکار و موتور واقعی AmneziaWG بررسی شده، ولی هنوز روی گوشی واقعی آزمایش نشده است. اگر مشکلی دیدید از بخش تنظیمات ← گزارش‌ها خروجی بگیرید و بفرستید.

---

### English
Beta 4 of Green Ping Client for Android (new name, background-free icon and green design; installs over the WG Client betas and keeps your data). Beta 2 added: pick the games to tunnel from installed apps, one app language with Persian by default, smoother long lists, shorter labels. Features: AmneziaWG (up to 3.1), WireGuard and OpenVPN 2.7; zip/file/QR/clipboard/`vpn://`/subscription import; Everyday and Gaming modes; per-app split tunnel; per-config usage charts and data caps; line-quality monitor; game-server ping test for 25 games including PUBG Mobile. Android 8.0+. Pick `arm64-v8a` for most phones.

Tested with unit, screenshot and engine integration tests (real AmneziaWG engine through JNI); not yet tested on a physical device.

**Signing certificate SHA-256:** `F0:92:F7:EF:F3:B8:C3:B5:63:4F:09:ED:28:27:2B:07:4A:94:81:72:8B:DE:70:11:70:79:C9:B0:D3:C4:63:34`
File hashes are in `SHA256SUMS.txt`.

**Licenses:** the APK bundles OpenVPN 2.7.10 and LZO 2.10 (GPL-2.0), OpenSSL 3.5.5 (Apache-2.0), LZ4 1.10.0 (BSD-2-Clause), amneziawg-go (MIT), gVisor (Apache-2.0) and Vazirmatn (OFL-1.1). The unmodified OpenVPN, LZO and LZ4 sources and `build-openvpn.sh` (the script that builds the OpenVPN binary) are attached; OpenSSL is the upstream 3.5.5 release from openssl.org.
