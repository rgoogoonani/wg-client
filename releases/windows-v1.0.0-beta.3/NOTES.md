## Green Ping Client برای ویندوز — نسخهٔ آزمایشی ۱.۰.۰ بتا ۳

فایل `Green-Ping-Client-1.0.0-beta.3-setup.exe` را دانلود و اجرا کنید (ویندوز ۱۰ یا ۱۱، ۶۴ بیتی). روی بتا ۲ یا بتا ۱ نصب می‌شود و کانفیگ‌ها، تنظیمات و آمار مصرف سر جایشان می‌مانند.

### رفع مشکل قطع شدن اینترنت
در بتا ۲ با وایرگارد و امنزیا، و با OpenVPN در حالت انتخاب برنامه‌ها یا «سرورهای ایرانی مستقیم»، اینترنت کامپیوتر قطع می‌شد. در این نسخه:
- قانون فایروال که به خود برنامه اجازهٔ عبور می‌دهد گاهی نادیده گرفته می‌شد و DNS برنامه بسته می‌ماند؛ درست شد
- آداپتور تانل مثل وایرگارد رسمی تنظیم می‌شود (مسیرهای خود ویندوز برای آدرس تانل پاک نمی‌شوند و آدرس قبل از شروع ترافیک آماده است)
- وقتی فقط چند برنامه از VPN رد می‌شوند و VPN جواب نمی‌دهد، بقیهٔ برنامه‌ها دیگر بی‌اینترنت نمی‌شوند
- چند ثانیه بعد از هر اتصال یک گزارش تشخیصی در لاگ نوشته می‌شود (دست‌دادن با سرور، حجم ارسال و دریافت، مسیرها، DNS و تست اتصال). اگر هنوز مشکلی هست، از تنظیمات ← لاگ‌ها متن لاگ را کپی کنید و بفرستید

---

### English
Third beta. Fixes the internet dropping on WireGuard/AmneziaWG, and on OpenVPN with per-app or "Iranian servers direct": the firewall rule that lets the app itself through could be ignored (its DNS stayed blocked), the tunnel adapter is now set up the way wireguard-windows does it (Windows' own routes for the tunnel address are kept, the address is ready before traffic starts), and when only some programs use the VPN, a VPN that cannot resolve names no longer cuts off the rest. A diagnostic report (handshake, bytes sent/received, routes, DNS, test connections) is written to the log a few seconds after each connection; please send it from Settings → Logs if something still fails.

SHA-256: `cd07aab0781c974cc4f4d061b82cbab2b3a6f3809fa8d3dd176507e6558b9812` (all hashes in `SHA256SUMS.txt`)

**Licenses:** the setup includes OpenVPN 2.7.10 (GPL-2.0, unmodified binaries signed by OpenVPN Inc.; its source is attached), Wintun, amneziawg-go (MIT), gVisor (Apache-2.0), Wails (MIT), React (MIT) and Vazirmatn (OFL-1.1). See [windows/README.md](https://github.com/rgoogoonani/wg-client/blob/HEAD/windows/README.md).
