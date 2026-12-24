# SEC-012 — Mobile Application Security / امنیت برنامهٔ موبایل

**Version / نسخه:** 0.9.4-draft · **Status / وضعیت:** approved, baselines approved / تأییدشده، سطوح پایه تأییدشده

## Overview / معرفی

### English

**Purpose.** Protect user data on the phone and keep every important decision on the server.

**Applies to** Android, iOS and other mobile apps, including apps built with shared web or cross-platform code. Mark a control `not_applicable`, with evidence, when the project has no such function.

**Rules for every control**

- A signed app or a normal phone is not proof that a request is honest.
- Test only on an emulator, simulator or approved test phone with synthetic accounts. Do not install tools or use a personal phone without permission.
- Check each supported platform separately. A setting that is safe on one may be missing on another.
- Session rules belong to [SEC-004](SEC-004-sessions.md), app secrets to [SEC-009](SEC-009-secrets.md) and encryption to [SEC-010](SEC-010-encryption.md).

**Exceptions.** Turning off a protection whose baseline is Critical needs the [two-person exception](../workflows/finding-approval.md).

**Reporting.** Follow [Security audit](../workflows/security-audit.md) and [Severity scoring](../guides/severity-scoring.md). Sources are in the [source map](../references/source-map.md).

### دری

**هدف.** محافظت معلومات کاربر در موبایل و نگه‌داشتن هر تصمیم مهم در سرور.

**کاربرد** برای برنامه‌های Android، iOS و موبایل دیگر، به‌شمول برنامه‌های ساخته‌شده با کد وب یا چندپلتفرمی. اگر پروژه چنین وظیفه‌ای ندارد، کنترول را با شواهد `not_applicable` ثبت کنید.

**قوانین برای همهٔ کنترول‌ها**

- برنامهٔ امضاشده یا موبایل عادی ثابت نمی‌کند که درخواست صادقانه است.
- تنها در emulator، simulator یا موبایل آزمایشی تأییدشده و با حساب ساختگی آزمایش کنید. بدون اجازه ابزار نصب نکنید و موبایل شخصی را استفاده نکنید.
- هر پلتفرم پشتیبانی‌شده را جداگانه بررسی کنید. تنظیم مصون در یکی ممکن است در دیگری نباشد.
- قوانین نشست مربوط به [SEC-004](SEC-004-sessions.md)، اسرار برنامه مربوط به [SEC-009](SEC-009-secrets.md) و رمزگذاری مربوط به [SEC-010](SEC-010-encryption.md) است.

**استثناها.** غیرفعال‌کردن محافظتی که سطح پایهٔ آن Critical است به [استثنای دو نفره](../workflows/finding-approval.md) نیاز دارد.

**گزارش.** [بررسی امنیتی](../workflows/security-audit.md) و [نمره‌دهی شدت خطر](../guides/severity-scoring.md) را رعایت کنید. منابع در [نقشهٔ منابع](../references/source-map.md) هستند.

## Controls / کنترول‌ها

### SEC-012-001 — Secure local storage / ذخیرهٔ محلی امن

**Baseline / سطح پایه:** High (approved / تأییدشده) — a lost phone, backup or other app could reveal the data. / موبایل گم‌شده، نسخهٔ پشتیبان یا برنامهٔ دیگر می‌تواند معلومات را آشکار کند.

#### English

- **Requirement:** The app must store as little private data as possible. Tokens and keys must be in the platform's secure storage, and private files must stay out of shared folders and unapproved backups.
- **Applies when:** The app keeps any token, private data or offline copy.
- **Audit:** Use a synthetic account, then inspect the app's settings, database, files, cache, shared storage and backup rules on a test device. Repeat after sign-out, account change and reinstall.
- **Project settings:** Data allowed on the device, how long, offline needs, backup rule, and whether screen lock is required.
- **Implementation:** Keep tokens in the platform's key storage with an access rule that suits the use. Encrypt sensitive offline data with a key from that storage. Leave private data out of backups unless approved. Delete it at sign-out and account change, and handle old items left after a reinstall. If secure storage is unavailable, ask the user to sign in again instead of saving openly.
- **Tests:**
  - `P1` A signed-in user continues normally after restarting the app.
  - `N1` Synthetic tokens and private values are not readable in ordinary files, settings, shared storage or backups.
  - `N2` After sign-out, the previous user's private data is gone.
  - `N3` Failure of secure storage does not cause open storage.

#### دری

- **نیازمندی:** برنامه باید تا حد امکان معلومات خصوصی کمتر ذخیره کند. توکن و کلید باید در ذخیرهٔ امن پلتفرم باشد و فایل خصوصی باید بیرون از پوشهٔ مشترک و نسخهٔ پشتیبان تأییدنشده بماند.
- **زمان کاربرد:** زمانی که برنامه توکن، معلومات خصوصی یا کاپی آفلاین را نگه می‌دارد.
- **بررسی:** با حساب ساختگی، تنظیمات، پایگاه داده، فایل، cache، ذخیرهٔ مشترک و قانون پشتیبان را در دستگاه آزمایشی ببینید. پس از خروج، تغییر حساب و نصب دوباره تکرار کنید.
- **تنظیمات پروژه:** معلومات مجاز در دستگاه، مدت، نیاز آفلاین، قانون پشتیبان، و الزامی‌بودن قفل صفحه.
- **تطبیق:** توکن را در ذخیرهٔ کلید پلتفرم با قانون دسترسی مناسب نگه دارید. معلومات حساس آفلاین را با کلید همان ذخیره رمزگذاری کنید. معلومات خصوصی را بدون تأیید در نسخهٔ پشتیبان نگذارید. هنگام خروج و تغییر حساب آن را حذف و موارد مانده پس از نصب دوباره را مدیریت کنید. اگر ذخیرهٔ امن در دسترس نیست، ورود دوباره بخواهید و باز ذخیره نکنید.
- **آزمایش‌ها:**
  - `P1` کاربر واردشده پس از آغاز دوبارهٔ برنامه عادی ادامه می‌دهد.
  - `N1` توکن و مقدار خصوصی ساختگی در فایل عادی، تنظیمات، ذخیرهٔ مشترک یا نسخهٔ پشتیبان خوانا نیست.
  - `N2` پس از خروج، معلومات خصوصی کاربر قبلی وجود ندارد.
  - `N3` خرابی ذخیرهٔ امن سبب ذخیرهٔ باز نمی‌شود.

### SEC-012-002 — Network and certificate security / امنیت شبکه و تصدیق‌نامه

**Baseline / سطح پایه:** High (approved / تأییدشده) — phones often use networks that nobody has checked. / موبایل اغلب از شبکه‌ای استفاده می‌کند که بررسی نشده است.

#### English

- **Requirement:** All app traffic must follow SEC-010-002 and SEC-010-003. The released app must refuse open connections and untrusted certificates.
- **Applies when:** The app uses a network.
- **Audit:** Read the network settings of each platform and each outside SDK. Look for allowed open traffic, trust in user-installed certificates, code that accepts every certificate and settings meant only for debug.
- **Project settings:** Approved servers, any local-network exception, and the decision on pinning with its backup and replacement plan.
- **Implementation:** Keep the platform's secure defaults and list any exception by exact address. Put test trust only in the debug build. Use the same protected client for every request, including WebViews and file downloads. Show a clear message when a secure connection fails, with no option to continue.
- **Tests:**
  - `P1` The released build connects to the approved local test server with a trusted test configuration.
  - `N1` An open connection is refused.
  - `N2` Untrusted, expired and wrong-name certificates are refused.
  - `N3` Debug trust settings are missing from the released build.

#### دری

- **نیازمندی:** همهٔ ترافیک برنامه باید SEC-010-002 و SEC-010-003 را رعایت کند. برنامهٔ نشرشده باید اتصال باز و تصدیق‌نامهٔ غیرقابل اعتماد را رد کند.
- **زمان کاربرد:** زمانی که برنامه از شبکه استفاده می‌کند.
- **بررسی:** تنظیمات شبکهٔ هر پلتفرم و هر SDK بیرونی را بخوانید. ترافیک باز مجاز، اعتماد به تصدیق‌نامهٔ نصب‌شدهٔ کاربر، کد پذیرندهٔ هر تصدیق‌نامه و تنظیمات ویژهٔ debug را جستجو کنید.
- **تنظیمات پروژه:** سرورهای تأییدشده، استثنای شبکهٔ محلی، و تصمیم دربارهٔ pinning با پلان پشتیبان و تعویض آن.
- **تطبیق:** حالت پیش‌فرض امن پلتفرم را حفظ و هر استثنا را با آدرس دقیق فهرست کنید. اعتماد آزمایشی را تنها در build مربوط به debug بگذارید. برای هر درخواست، به‌شمول WebView و دانلود فایل، همان برنامهٔ محافظت‌شدهٔ شبکه را استفاده کنید. هنگام ناکامی اتصال امن پیام روشن بدهید و گزینهٔ ادامه نگذارید.
- **آزمایش‌ها:**
  - `P1` build نشر با تنظیمات آزمایشی قابل اعتماد به سرور محلی تأییدشده وصل می‌شود.
  - `N1` اتصال باز رد می‌شود.
  - `N2` تصدیق‌نامهٔ غیرقابل اعتماد، منقضی و با نام نادرست رد می‌شود.
  - `N3` تنظیمات اعتماد debug در build نشر نیست.

### SEC-012-003 — Minimum device permissions / حداقل اجازه‌های دستگاه

**Baseline / سطح پایه:** Medium (approved / تأییدشده) — extra permissions give the app and its SDKs more private data. / اجازهٔ اضافی معلومات خصوصی بیشتری به برنامه و SDKهای آن می‌دهد.

#### English

- **Requirement:** The app must ask only for device permissions that an approved function needs, at the moment of use, and must keep working where possible when the user refuses.
- **Applies when:** The app asks for location, camera, microphone, contacts, photos, notifications or another permission.
- **Audit:** Compare the final build's permission list with the functions. Look for permissions added by SDKs, background location and wider access than needed. Refuse each one in a test and check the result.
- **Project settings:** Permission, reason shown to the user, function, and behavior after refusal.

#### دری

- **نیازمندی:** برنامه باید تنها اجازهٔ لازم برای وظیفهٔ تأییدشده را در لحظهٔ استفاده بخواهد و تا حد امکان پس از رد کاربر هم کار کند.
- **زمان کاربرد:** زمانی که برنامه اجازهٔ محل، کمره، مایکروفون، تماس‌ها، عکس، اعلان یا اجازهٔ دیگر می‌خواهد.
- **بررسی:** فهرست اجازهٔ build نهایی را با وظایف مقایسه کنید. اجازهٔ افزودهٔ SDK، محل در پس‌زمینه و دسترسی وسیع‌تر از نیاز را جستجو کنید. هر کدام را در آزمایش رد و نتیجه را ببینید.
- **تنظیمات پروژه:** اجازه، دلیل قابل نمایش به کاربر، وظیفه، و رفتار پس از رد.

### SEC-012-004 — Deep links and exported components / لینک‌های عمیق و اجزای قابل دسترس

**Baseline / سطح پایه:** High (approved / تأییدشده) — another app or web link could start a private action. / برنامه یا لینک دیگر می‌تواند عمل خصوصی را آغاز کند.

#### English

- **Requirement:** Links and parts of the app that other apps can open must treat every value as untrusted and must not skip sign-in, permission or the user's confirmation.
- **Applies when:** The app opens from links, notifications, shares, widgets or other apps.
- **Audit:** List every link type and every part open to other apps in the final build. Check whether each needs to be open. Send harmless test values from another local test app and a web page.
- **Project settings:** Approved links and callers, actions a link may start, and actions that need confirmation.
- **Implementation:** Close every part that others do not need. Prefer verified web links over a custom link name, which another app can claim. Check values against a fixed list, then open the normal screen with its usual checks. Never put a session token in a link. For sign-in links, use the protected flow in SEC-002-010. Ask for confirmation before a change.
- **Tests:**
  - `P1` An approved link opens the correct screen.
  - `N1` A link to a private screen asks a signed-out user to sign in.
  - `N2` An unknown action, outside address or changed ID is refused.
  - `N3` Another test app cannot open a closed part or receive private data.
  - `N4` A link alone cannot complete a sensitive change.

#### دری

- **نیازمندی:** لینک و بخش‌هایی از برنامه که برنامهٔ دیگر باز کرده می‌تواند باید هر مقدار را غیرقابل اعتماد بشمارد و از ورود، صلاحیت یا تأیید کاربر نگذرد.
- **زمان کاربرد:** زمانی که برنامه از لینک، اعلان، اشتراک، widget یا برنامهٔ دیگر باز می‌شود.
- **بررسی:** هر نوع لینک و هر بخش باز برای برنامه‌های دیگر را در build نهایی فهرست کنید. ببینید بازبودن آن لازم است یا نه. از برنامهٔ آزمایشی محلی دیگر و صفحهٔ وب مقدار بی‌ضرر بفرستید.
- **تنظیمات پروژه:** لینک و فراخوان تأییدشده، عملی که لینک آغاز کرده می‌تواند، و عملی که تأیید می‌خواهد.
- **تطبیق:** هر بخش غیرضروری برای دیگران را ببندید. لینک تأییدشدهٔ وب را بر نام لینک سفارشی که برنامهٔ دیگر هم گرفته می‌تواند ترجیح دهید. مقدار را با فهرست ثابت بررسی و سپس صفحهٔ عادی را با بررسی‌های معمول باز کنید. توکن نشست را هرگز در لینک نگذارید. برای لینک ورود از روند محافظت‌شدهٔ SEC-002-010 استفاده کنید. پیش از تغییر تأیید بخواهید.
- **آزمایش‌ها:**
  - `P1` لینک تأییدشده صفحهٔ درست را باز می‌کند.
  - `N1` لینک صفحهٔ خصوصی از کاربر واردنشده ورود می‌خواهد.
  - `N2` عمل ناشناخته، آدرس بیرونی یا شناسهٔ تغییریافته رد می‌شود.
  - `N3` برنامهٔ آزمایشی دیگر بخش بسته را باز نمی‌کند و معلومات خصوصی دریافت نمی‌کند.
  - `N4` لینک به‌تنهایی تغییر حساس را تکمیل نمی‌کند.

### SEC-012-005 — Server never trusts the app / اعتماد نکردن سرور به برنامه

**Baseline / سطح پایه:** Critical (approved / تأییدشده) — a modified app can send any request. / برنامهٔ تغییریافته می‌تواند هر درخواستی بفرستد.

#### English

- **Requirement:** The server must check identity, permission, prices, limits and every important result itself. It must never accept a decision only because the app sent it.
- **Applies when:** The app communicates with a server.
- **Audit:** List decisions made in the app, such as role, premium status, price, score, device check or completed payment. Send the same request directly to the local server with changed synthetic values.
- **Project settings:** Decisions that belong to the server, offline actions and how they are checked later, and oldest supported app version.
- **Implementation:** Follow SEC-003 and SEC-007-008 on the server for every app request. Treat app version, device details and local biometric success as hints, not proof. Check offline actions again when they arrive. Confirm purchases with the store or payment provider from the server. If a device check service is approved, use it only as an extra signal.
- **Tests:**
  - `P1` The normal app completes an approved action.
  - `N1` A direct request with a changed role, price, score or premium status has no effect.
  - `N2` The access test refuses direct requests for another user's data.
  - `N3` A false biometric or device-check result does not give access on the server.
  - `N4` An offline action that is no longer allowed is refused when it arrives.

#### دری

- **نیازمندی:** سرور باید هویت، صلاحیت، قیمت، حد و هر نتیجهٔ مهم را خودش بررسی کند. هرگز نباید تصمیمی را تنها به این دلیل بپذیرد که برنامه فرستاده است.
- **زمان کاربرد:** زمانی که برنامه با سرور ارتباط دارد.
- **بررسی:** تصمیم‌های داخل برنامه را فهرست کنید، مانند نقش، وضعیت ویژه، قیمت، امتیاز، بررسی دستگاه یا تکمیل پرداخت. همان درخواست را با مقدار ساختگی تغییریافته مستقیم به سرور محلی بفرستید.
- **تنظیمات پروژه:** تصمیم‌های مربوط سرور، عملیات آفلاین و روش بررسی بعدی آن، و قدیمی‌ترین نسخهٔ پشتیبانی‌شده.
- **تطبیق:** در سرور برای هر درخواست برنامه SEC-003 و SEC-007-008 را رعایت کنید. نسخهٔ برنامه، معلومات دستگاه و موفقیت بیومتریک محلی را نشانه بشمارید، نه ثبوت. عملیات آفلاین را هنگام رسیدن دوباره بررسی کنید. خرید را از طرف سرور با فروشگاه یا ارائه‌دهندهٔ پرداخت تأیید کنید. خدمت تأییدشدهٔ بررسی دستگاه را تنها به‌عنوان نشانهٔ اضافی استفاده کنید.
- **آزمایش‌ها:**
  - `P1` برنامهٔ عادی عمل تأییدشده را تکمیل می‌کند.
  - `N1` درخواست مستقیم با نقش، قیمت، امتیاز یا وضعیت ویژهٔ تغییریافته اثری ندارد.
  - `N2` در آزمایش دسترسی، درخواست مستقیم برای معلومات کاربر دیگر رد می‌شود.
  - `N3` نتیجهٔ جعلی بیومتریک یا بررسی دستگاه در سرور دسترسی نمی‌دهد.
  - `N4` عمل آفلاین که دیگر مجاز نیست هنگام رسیدن رد می‌شود.

### SEC-012-006 — WebViews and native bridges / WebView و پل‌های بومی

**Baseline / سطح پایه:** High (approved / تأییدشده) — a web page inside the app could reach the phone's functions. / صفحهٔ وب داخل برنامه می‌تواند به قابلیت‌های موبایل برسد.

#### English

- **Requirement:** A web view must open only approved pages. Functions that connect a page to the phone must be few, checked and available only to those pages.
- **Applies when:** The app shows web content or uses a bridge between web and native code.
- **Audit:** List web views, their addresses, settings and bridge functions. Look for file access, debugging, outside pages and values passed directly to native functions.
- **Project settings:** Approved addresses, bridge functions and who may call them, and how outside links open.
- **Implementation:** Open outside pages in the system browser. Compare the full address with an exact list on every navigation and redirect. Turn off scripts, file access and debugging where they are not needed. Give each bridge function one small purpose, check the calling page and values, and ask the user before a sensitive action. Do not place tokens in the page address. Clear web data at sign-out.
- **Tests:**
  - `P1` An approved page uses its approved bridge function.
  - `N1` An unlisted page or redirect does not open inside the app.
  - `N2` An unapproved page or embedded frame cannot call a bridge function.
  - `N3` A changed value cannot open a local file or an unapproved native function.

#### دری

- **نیازمندی:** WebView باید تنها صفحهٔ تأییدشده را باز کند. قابلیت‌هایی که صفحه را به موبایل وصل می‌کنند باید کم، بررسی‌شده و تنها برای همان صفحات باشند.
- **زمان کاربرد:** زمانی که برنامه محتوای وب نشان می‌دهد یا پل میان کد وب و بومی دارد.
- **بررسی:** WebViewها، آدرس، تنظیمات و تابع‌های پل را فهرست کنید. دسترسی فایل، debug، صفحهٔ بیرونی و مقدار فرستاده‌شدهٔ مستقیم به تابع بومی را جستجو کنید.
- **تنظیمات پروژه:** آدرس تأییدشده، تابع پل و فراخوان مجاز آن، و روش بازکردن لینک بیرونی.
- **تطبیق:** صفحهٔ بیرونی را در مرورگر سیستم باز کنید. آدرس کامل را در هر حرکت و تغییر مسیر با فهرست دقیق مقایسه کنید. اسکریپت، دسترسی فایل و debug غیرضروری را خاموش کنید. به هر تابع پل یک هدف کوچک بدهید، صفحهٔ فراخوان و مقدار را بررسی و پیش از عمل حساس از کاربر بپرسید. توکن را در آدرس صفحه نگذارید. هنگام خروج معلومات وب را پاک کنید.
- **آزمایش‌ها:**
  - `P1` صفحهٔ تأییدشده از تابع پل تأییدشدهٔ خود استفاده می‌کند.
  - `N1` صفحه یا تغییر مسیر فهرست‌نشده در داخل برنامه باز نمی‌شود.
  - `N2` صفحهٔ تأییدنشده یا frame داخل صفحه تابع پل را فرا خوانده نمی‌تواند.
  - `N3` مقدار تغییریافته فایل محلی یا تابع بومی تأییدنشده را باز نمی‌کند.

### SEC-012-007 — Sensitive screens, clipboard, cache and logs / صفحات حساس، clipboard، cache و لاگ

**Baseline / سطح پایه:** Medium (approved / تأییدشده) — private data can remain where other people or apps see it. / معلومات خصوصی می‌تواند در محل قابل دید شخص یا برنامهٔ دیگر بماند.

#### English

- **Requirement:** The app must keep secrets and sensitive data out of logs, crash reports, app-switcher pictures, notifications, keyboard learning, and the clipboard, unless an approved function needs it.
- **Applies when:** The app shows passwords, codes, money, health, messages or other sensitive data.
- **Audit:** Use synthetic data, then check logs, the app switcher, lock-screen notifications, clipboard, cache and crash output. Check that password managers and accessibility tools still work.
- **Project settings:** Sensitive screens, notification text, clipboard time, and the screenshot decision for each platform.

#### دری

- **نیازمندی:** برنامه باید راز و معلومات حساس را در لاگ، گزارش خرابی، تصویر تعویض برنامه، اعلان، یادگیری کیبورد و clipboard نگذارد، مگر اینکه وظیفهٔ تأییدشده نیاز داشته باشد.
- **زمان کاربرد:** زمانی که برنامه رمز، کد، پول، صحت، پیام یا معلومات حساس دیگر را نشان می‌دهد.
- **بررسی:** با معلومات ساختگی، لاگ، تعویض برنامه، اعلان صفحهٔ قفل، clipboard، cache و خروجی خرابی را ببینید. تأیید کنید که مدیر رمز و ابزار دسترس‌پذیری کار می‌کنند.
- **تنظیمات پروژه:** صفحات حساس، متن اعلان، مدت clipboard، و تصمیم screenshot برای هر پلتفرم.

### SEC-012-008 — Third-party SDK review / مرور SDKهای بیرونی

**Baseline / سطح پایه:** Medium (approved / تأییدشده) — an SDK runs with all of the app's permissions. / SDK با همهٔ اجازه‌های برنامه اجرا می‌شود.

#### English

- **Requirement:** Every outside SDK must have an approved purpose, version and list of data it collects, and must not start collecting before any required user consent.
- **Applies when:** The app includes an SDK for ads, analytics, payment, maps, sign-in, crash reports or another service.
- **Audit:** Compare SDKs in the final build with the approved list. Check permissions, network destinations, startup behavior and settings with synthetic data. Vulnerabilities and sources follow SEC-014.
- **Project settings:** Approved SDKs, owner, data shared, consent, and removal plan. Privacy rules are in [SEC-019](SEC-019-privacy.md).

#### دری

- **نیازمندی:** هر SDK بیرونی باید هدف، نسخه و فهرست تأییدشدهٔ معلومات قابل جمع‌آوری داشته باشد و پیش از رضایت لازم کاربر جمع‌آوری را آغاز نکند.
- **زمان کاربرد:** زمانی که برنامه SDK تبلیغ، تحلیل، پرداخت، نقشه، ورود، گزارش خرابی یا خدمت دیگر دارد.
- **بررسی:** SDKهای build نهایی را با فهرست تأییدشده مقایسه کنید. اجازه، مقصد شبکه، رفتار آغاز و تنظیمات را با معلومات ساختگی ببینید. آسیب‌پذیری و منبع SEC-014 را رعایت می‌کند.
- **تنظیمات پروژه:** SDK تأییدشده، مالک، معلومات شریک‌شده، رضایت، و پلان حذف. قوانین حریم خصوصی در [SEC-019](SEC-019-privacy.md) است.

### SEC-012-009 — Build signing and release integrity / امضای build و درستی نشر

**Baseline / سطح پایه:** High (approved / تأییدشده) — a stolen signing key lets someone publish a false update. / کلید امضای دزدیده‌شده نشر به‌روزرسانی جعلی را ممکن می‌کند.

#### English

- **Requirement:** Released apps must come from an approved build, be signed with a protected key and contain no test settings. Signing and store access must be limited to named people or automation.
- **Applies when:** The project releases a mobile app.
- **Audit:** Check who can sign and publish, where the key is kept and how it is recovered. Inspect a locally built release for debug mode, test servers, secrets and unexpected files. Do not open or print the key.
- **Project settings:** Signing key owner and recovery, store roles, release approval, version rule, and approved channels. Include the oldest supported phone system version and how users are required to install an urgent security update.
- **Implementation:** Keep the key in an approved signing service or secret store, away from code. Use separate debug and release keys. Require MFA and separate accounts for the store. Build from the approved commit and record the file's hash. Check the final package before sending it. If the app downloads code or content updates, sign them and follow the store's rules. A person or approved automation publishes, not the agent.
- **Tests:**
  - `P1` The release package has the expected signature, version and commit record.
  - `N1` A package signed with the debug or wrong test key fails the release check.
  - `N2` A package with debug mode, a test server or a made-up secret fails the check.
  - `N3` An unsigned or changed content update is refused.

#### دری

- **نیازمندی:** برنامهٔ نشرشده باید از build تأییدشده بیاید، با کلید محافظت‌شده امضا شود و تنظیمات آزمایشی نداشته باشد. دسترسی امضا و فروشگاه باید به اشخاص یا سیستم خودکار مشخص محدود باشد.
- **زمان کاربرد:** زمانی که پروژه برنامهٔ موبایل نشر می‌کند.
- **بررسی:** ببینید چه کسی امضا و نشر کرده می‌تواند، کلید در کجا است و چگونه بازیابی می‌شود. build نشر محلی را برای debug، سرور آزمایشی، راز و فایل غیرمنتظره ببینید. کلید را باز یا چاپ نکنید.
- **تنظیمات پروژه:** مالک و بازیابی کلید امضا، نقش‌های فروشگاه، تأیید نشر، قانون نسخه، و کانال‌های تأییدشده. قدیمی‌ترین نسخهٔ پشتیبانی‌شدهٔ سیستم موبایل و روش الزامی‌ساختن به‌روزرسانی عاجل امنیتی را هم تعیین کنید.
- **تطبیق:** کلید را در خدمت امضا یا محل اسرار تأییدشده و دور از کد نگه دارید. کلید debug و نشر را جدا کنید. برای فروشگاه MFA و حساب جداگانه بخواهید. از commit تأییدشده build و هش فایل را ثبت کنید. بستهٔ نهایی را پیش از فرستادن بررسی کنید. اگر برنامه کد یا محتوای جدید دانلود می‌کند، آن را امضا و قوانین فروشگاه را رعایت کنید. شخص یا سیستم خودکار تأییدشده نشر می‌کند، نه ایجنت.
- **آزمایش‌ها:**
  - `P1` بستهٔ نشر امضا، نسخه و ثبت commit مورد انتظار را دارد.
  - `N1` بستهٔ امضاشده با کلید debug یا کلید آزمایشی نادرست در بررسی نشر ناکام می‌شود.
  - `N2` بستهٔ دارای debug، سرور آزمایشی یا راز ساختگی در بررسی ناکام می‌شود.
  - `N3` به‌روزرسانی محتوای بدون امضا یا تغییریافته رد می‌شود.

### SEC-012-010 — Tampering and rooted-device measures / تدابیر دستکاری و دستگاه root شده

**Baseline / سطح پایه:** Low (approved / تأییدشده) — these measures slow an attacker but can be avoided. / این تدابیر مهاجم را کند می‌کنند، اما قابل دورزدن هستند.

#### English

- **Requirement:** The project must record whether it needs protection against changed apps or phones with security limits removed. Such protection must never replace SEC-012-005.
- **Applies when:** The app handles high-value content, payments, games or another risk named in an approved threat review.
- **Audit:** Ask for the decision and its reason. If a measure exists, check false alarms, accessibility, privacy, behavior offline and whether the server depends on it alone.
- **Project settings:** Threats covered, chosen measure, action when a sign is found, and help for wrongly blocked users.

#### دری

- **نیازمندی:** پروژه باید ثبت کند که به محافظت در برابر برنامهٔ تغییریافته یا موبایل با محدودیت امنیتی حذف‌شده نیاز دارد یا نه. این محافظت هرگز جای SEC-012-005 را نمی‌گیرد.
- **زمان کاربرد:** زمانی که برنامه محتوای پرارزش، پرداخت، بازی یا خطر دیگر مشخص‌شده در مرور تهدید تأییدشده دارد.
- **بررسی:** تصمیم و دلیل آن را بخواهید. اگر تدبیر وجود دارد، هشدار نادرست، دسترس‌پذیری، حریم خصوصی، رفتار آفلاین و وابستگی تنهای سرور به آن را ببینید.
- **تنظیمات پروژه:** تهدیدهای تحت پوشش، تدبیر انتخاب‌شده، اقدام هنگام دیدن نشانه، و کمک به کاربر اشتباهاً مسدودشده.
