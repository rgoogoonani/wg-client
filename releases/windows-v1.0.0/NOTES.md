## Green Ping Client برای ویندوز، نسخهٔ ۱.۰.۰

فایل `Green-Ping-Client-1.0.0-setup.exe` را دانلود و اجرا کنید (ویندوز ۱۰ یا ۱۱، ۶۴ بیتی). روی نسخه‌های آزمایشی نصب می‌شود و کانفیگ‌ها، تنظیمات و آمار مصرف سر جایشان می‌مانند. اگر ویندوز پیام «Windows protected your PC» داد، روی More info و بعد Run anyway بزنید؛ نصب‌کننده هنوز امضای دیجیتال ندارد.

این اولین نسخهٔ پایدار برنامه است.

### تازه‌ها نسبت به بتا ۵
- برنامه‌هایی که با VPN کار می‌کنند فقط در یک جا انتخاب می‌شوند: صفحهٔ «تفکیک ترافیک» (قبلاً «برنامه‌ها»)
- در حالت گیمینگ، دکمهٔ «انتخاب بازی» در صفحهٔ خانه همین صفحه را باز می‌کند
- حالت گیمینگ همان برنامه‌های انتخاب‌شده را با VPN می‌فرستد. بار اول بازی‌های شناخته‌شده و دیسکورد خودکار اضافه می‌شوند و بعد فهرست دست خودتان است
- عوض کردن بازی در «سرور تست پینگ» دیگر برنامه‌های انتخاب‌شده را پاک نمی‌کند
- انتخاب‌های قبلی شما بعد از آپدیت می‌مانند
- برطرف شد: گاهی موقع قطع اتصال یا تست کانفیگ‌ها، سرویس برنامه ناگهان بسته می‌شد

### امکانات برنامه
- اتصال با AmneziaWG (تا ۳.۱)، WireGuard و OpenVPN
- افزودن همهٔ کانفیگ‌ها با یک فایل زیپ، یا با فایل، متن و لینک اشتراک
- حالت روزمره برای کل کامپیوتر، با سایت‌های ایرانی مستقیم و کیل‌سوییچ
- حالت گیمینگ برای بازی‌ها، با تست پینگ تا سرور بازی و پیدا کردن بهترین کانفیگ
- نمودار مصرف هر کانفیگ و هر برنامه
- پایش کیفیت اینترنت شما تا سرور VPN
- آپدیت از داخل خود برنامه

---

### English
The first stable version. Download **Green-Ping-Client-1.0.0-setup.exe** and run it on 64-bit Windows 10 or 11. It installs over the test versions and keeps your configs, settings and usage history. If you see "Windows protected your PC", press More info, then Run anyway: the setup has no code signing certificate yet.

### What's new since beta 5
- Programs that use the VPN are picked in one place only: the "Split tunneling" page (was "Apps").
- In gaming mode, "Choose games" on the home page opens that page.
- Gaming mode sends exactly the selected programs through the VPN. The first time, it adds the known games and Discord; after that the list is yours.
- Changing the ping test game no longer clears the programs you picked.
- What you picked before stays after the update.
- Fixed: the app's service could stop suddenly while a connection was closing or configs were being tested.

### What the app does
- Connects with AmneziaWG (up to 3.1), WireGuard and OpenVPN.
- Adds all your configs from one zip file, or from files, text and subscription links.
- Everyday mode for the whole PC, with Iranian sites direct and a kill switch.
- Gaming mode, with a ping test to the game's servers and a search for the best config.
- Usage charts per config and per program.
- Shows the quality of your own line up to the VPN server.
- Updates from inside the app.

SHA-256: `8050bb57bbb1fca34f5b61edb0d3041b0136a8e4bb49f2136503bb60722cca3f` (all hashes in `SHA256SUMS.txt`)

**Licenses:** the setup includes OpenVPN 2.7.10 (GPL-2.0, unmodified binaries signed by OpenVPN Inc.; its source is attached), Wintun, amneziawg-go (MIT), gVisor (Apache-2.0), Wails (MIT), React (MIT) and Vazirmatn (OFL-1.1). See [windows/README.md](https://github.com/rgoogoonani/wg-client/blob/HEAD/windows/README.md).
