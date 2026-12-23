## Green Ping Client برای ویندوز — نسخهٔ آزمایشی ۱.۰.۰ بتا ۴

فایل `Green-Ping-Client-1.0.0-beta.4-setup.exe` را دانلود و اجرا کنید (ویندوز ۱۰ یا ۱۱، ۶۴ بیتی). روی نسخه‌های قبلی نصب می‌شود و کانفیگ‌ها، تنظیمات و آمار مصرف سر جایشان می‌مانند.

### اتصال
- OpenVPN دیگر روی «در حال اتصال» گیر نمی‌کند
- وایرگارد و امنزیا بعد از قطعی کوتاه سرور دوباره وصل می‌شوند، و وقتی کاری با اینترنت ندارید بی‌دلیل «در حال اتصال مجدد» نشان نمی‌دهند
- کیل‌سوییچ بین دو اتصال یا بعد از اتصال ناموفق، اینترنت را باز نمی‌کند
- اتصال هوشمند بعد از زدن «قطع» دیگر خودش وصل نمی‌شود
- OpenVPN با سرورهای قدیمی، کلیدهای رمزدار و سرورهای چندآدرسی کار می‌کند
- «سایت‌های ایرانی مستقیم» و انتخاب برنامه‌ها با OpenVPN درست کار می‌کنند

### برنامه
- ذخیرهٔ کانفیگ‌ها و پشتیبان‌گیری درست شد
- متن یا اشتراکی که چند کانفیگ دارد کامل وارد می‌شود
- پنجرهٔ برنامه روی لپ‌تاپ‌های کوچک جا می‌شود
- نام‌هایی مثل ⁨7-Zip⁩ درست نشان داده می‌شوند
- نسخه‌های آزمایشی جدید در تنظیمات ← به‌روزرسانی خبر داده می‌شوند

اگر هنوز اینترنت با VPN قطع می‌شود، چند ثانیه بعد از اتصال از تنظیمات ← لاگ‌ها متن لاگ را کپی کنید و بفرستید.

---

### English
Fourth beta, after a full review.

- OpenVPN no longer hangs at "connecting".
- WireGuard and AmneziaWG recover after a short server outage, and an idle tunnel no longer shows "reconnecting".
- The kill switch stays closed between two connections and after a failed one.
- Smart connect no longer connects after you press disconnect.
- OpenVPN works with old servers, encrypted private keys and servers with several addresses, and with per-app mode and "Iranian sites direct" together.
- Saving and backing up configs, importing texts and subscriptions with several configs, and the window size on small laptops are fixed.
- New test versions are announced in Settings → Updates.

SHA-256: `5f012ffe43cd97f46fa182f7ab714a2fafe4f5c5e10f1290d18c27f9bb4bac2a` (all hashes in `SHA256SUMS.txt`)

**Licenses:** the setup includes OpenVPN 2.7.10 (GPL-2.0, unmodified binaries signed by OpenVPN Inc.; its source is attached), Wintun, amneziawg-go (MIT), gVisor (Apache-2.0), Wails (MIT), React (MIT) and Vazirmatn (OFL-1.1). See [windows/README.md](https://github.com/rgoogoonani/wg-client/blob/HEAD/windows/README.md).
