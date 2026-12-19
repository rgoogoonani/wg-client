## Green Ping Client برای ویندوز — نسخهٔ آزمایشی ۱.۰.۰ بتا ۲

فایل `Green-Ping-Client-1.0.0-beta.2-setup.exe` را دانلود و اجرا کنید (ویندوز ۱۰ یا ۱۱، ۶۴ بیتی). اگر بتا ۱ (WG Client) نصب است، نصب‌کننده آن را برمی‌دارد و کانفیگ‌ها، تنظیمات و آمار مصرف سر جایشان می‌مانند.

### تازه‌ها
- نام جدید: **Green Ping Client** با لوگوی جدید روی آیکون برنامه، نصب‌کننده و کنار ساعت (آیکون بدون پس‌زمینه)
- رنگ‌بندی سبز هماهنگ با لوگو، در تم تیره و روشن (همان رنگ‌های نسخهٔ اندروید)
- کانفیگ‌های OpenVPN حالا بدون وصل شدن تست کیفیت و تست سرور بازی می‌گیرند (مثل اندروید)، حتی وقتی VPN دیگری وصل است
- پینگ دقیق‌تر در ویندوز (اندازه‌گیری زیر یک میلی‌ثانیه) و تست سریع‌تر پورت‌های بسته
- رفع مشکل راه‌اندازی آداپتور در حالت انتخاب برنامه‌ها (گیمینگ)
- پیام خطای قابل فهم برای کانفیگ‌هایی که تست نمی‌شوند (مثلاً رمز اشتباه)

### وضعیت این نسخه
نصب، ارتقا از بتا ۱، حذف، تونل کامل و تونل انتخاب برنامه‌ها به‌طور خودکار روی ویندوز (سرورهای GitHub) تست شده‌اند. هنوز روی کامپیوتر شخصی آزمایش نشده است.

---

### English
Second beta, renamed **Green Ping Client** with the new logo (transparent icon) and a green design that matches it. OpenVPN configs are now tested (quality and game-server ping) without connecting. More precise ping on Windows, faster refused-port tests, fixed the per-app (gaming) adapter setup, clearer errors for configs that can't be tested. Upgrading from beta 1 (WG Client) keeps configs, settings and usage. Download **Green-Ping-Client-1.0.0-beta.2-setup.exe**, run it and follow the steps.

Install, upgrade from beta 1, uninstall, full tunnel and per-app tunnel were tested automatically on Windows (GitHub runners); not yet tested on a personal PC.

SHA-256: `ffe96369e85b1aaeea6a689865cea1958479cfae44eb95db58c882d871113e28` (all hashes in `SHA256SUMS.txt`)

**Licenses:** the setup includes OpenVPN 2.7.10 (GPL-2.0, unmodified binaries signed by OpenVPN Inc.; its source is attached), Wintun, amneziawg-go (MIT), gVisor (Apache-2.0), Wails (MIT), React (MIT) and Vazirmatn (OFL-1.1). See [windows/README.md](https://github.com/rgoogoonani/wg-client/blob/HEAD/windows/README.md).
