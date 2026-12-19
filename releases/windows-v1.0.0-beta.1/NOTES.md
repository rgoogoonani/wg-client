## WG Client برای ویندوز — نسخهٔ آزمایشی ۱.۰.۰ بتا ۱

فایل `WGClient-1.0.0-beta.1-setup.exe` را دانلود و اجرا کنید و مراحل را ادامه دهید (ویندوز ۱۰ یا ۱۱، ۶۴ بیتی). نصب‌کننده سرویس، درایورهای شبکه و OpenVPN را خودش نصب می‌کند.

### قابلیت‌ها
- AmneziaWG (تا ۳.۱)، WireGuard و OpenVPN ۲.۷
- افزودن چند کانفیگ با یک فایل زیپ، فایل `.conf` و `.ovpn`، کلید `vpn://` و لینک اشتراک با به‌روزرسانی خودکار
- دو حالت: **روزمره** (کل سیستم، سایت‌های ایرانی مستقیم، قطع اینترنت هنگام قطع VPN، جابه‌جایی خودکار) و **گیمینگ** (فقط بازی و دیسکورد از VPN، بهترین کانفیگ برای سرور بازی)
- انتخاب برنامه‌ها برای VPN از لیست برنامه‌های نصب‌شده یا در حال اجرا، با دسته‌های آماده
- نمودار مصرف هر کانفیگ و هر برنامه، سرعت زنده، سقف مصرف
- پایش کیفیت خط تا مودم، اینترنت ایران، سرور VPN و اینترنت از راه VPN، با رنگ سبز تا قرمز و توضیح ساده
- تست سرور بازی‌ها و مرتب‌سازی کانفیگ‌ها بر اساس پینگ، اتصال هوشمند، منوی کنار ساعت، فارسی و انگلیسی، تم تیره و روشن

### وضعیت این نسخه
این نسخه با آزمون‌های خودکار بررسی شده ولی هنوز روی ویندوز واقعی آزمایش نشده است.

---

### English
First beta of WG Client for Windows (64-bit Windows 10 or 11): AmneziaWG (up to 3.1), WireGuard and OpenVPN 2.7; zip/file/`vpn://`/subscription import; Everyday and Gaming modes; per-app split tunnel; usage charts and data limits; line-quality monitor; game-server ping test; smart connect. Download **WGClient-1.0.0-beta.1-setup.exe**, run it and follow the steps.

Tested with automated tests; not yet tested on a real Windows PC.

SHA-256: `30c472600241a53f0cea62251c974197abef643e586887c88f442341719fcc04` (all hashes in `SHA256SUMS.txt`)

**Licenses:** the setup includes OpenVPN 2.7.10 (GPL-2.0, unmodified binaries signed by OpenVPN Inc.; its source is attached), Wintun, amneziawg-go (MIT), gVisor (Apache-2.0), Wails (MIT), React (MIT) and Vazirmatn (OFL-1.1). See [windows/README.md](https://github.com/rgoogoonani/wg-client/blob/HEAD/windows/README.md) once published.
