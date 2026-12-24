# SEC-010 — Encryption & Data Protection / رمزگذاری و محافظت معلومات

**Version / نسخه:** 0.9.3-draft · **Status / وضعیت:** approved, baselines approved / تأییدشده، سطوح پایه تأییدشده

## Overview / معرفی

### English

**Purpose.** Protect sensitive data while it moves and while it is stored, with well-reviewed methods and carefully held keys.

**Applies to** any project that sends, stores or signs data that others must not read or change. Mark a control `not_applicable`, with evidence, when the project has no such function.

**Rules for every control**

- Never design a new encryption method or write one by hand. Use the platform or a maintained library.
- Encryption does not replace permission checks. [SEC-003](SEC-003-authorization.md) still applies to everyone who can ask the system to decrypt.
- Passwords are hashed, not encrypted. See [SEC-002](SEC-002-authentication.md).
- Exact versions and algorithms change over time. Check current official guidance when choosing them, and record the source and date.
- Use test keys and synthetic data. Never print a key or decrypt real data during an audit.

**Exceptions.** Turning off a protection whose baseline is Critical needs the [two-person exception](../workflows/finding-approval.md).

**Reporting.** Follow [Security audit](../workflows/security-audit.md) and [Severity scoring](../guides/severity-scoring.md). Sources are in the [source map](../references/source-map.md).

### دری

**هدف.** محافظت معلومات حساس در جریان انتقال و ذخیره با روش‌های خوب بررسی‌شده و کلیدهای با احتیاط نگه‌داری‌شده.

**کاربرد** برای هر پروژه‌ای که معلوماتی را می‌فرستد، ذخیره یا امضا می‌کند که دیگران نباید بخوانند یا تغییر دهند. اگر پروژه چنین وظیفه‌ای ندارد، کنترول را با شواهد `not_applicable` ثبت کنید.

**قوانین برای همهٔ کنترول‌ها**

- هرگز روش جدید رمزگذاری طرح نکنید و آن را دستی ننویسید. از پلتفرم یا کتابخانهٔ نگهداری‌شده استفاده کنید.
- رمزگذاری جای بررسی صلاحیت را نمی‌گیرد. [SEC-003](SEC-003-authorization.md) برای هر کسی که رمزگشایی را از سیستم خواسته می‌تواند همچنان کاربرد دارد.
- رمز عبور هش می‌شود، نه رمزگذاری. [SEC-002](SEC-002-authentication.md) را ببینید.
- نسخه و الگوریتم دقیق با زمان تغییر می‌کند. هنگام انتخاب، رهنمود رسمی فعلی را ببینید و منبع و تاریخ را ثبت کنید.
- از کلید آزمایشی و معلومات ساختگی استفاده کنید. در جریان بررسی هرگز کلید را چاپ یا معلومات واقعی را رمزگشایی نکنید.

**استثناها.** غیرفعال‌کردن محافظتی که سطح پایهٔ آن Critical است به [استثنای دو نفره](../workflows/finding-approval.md) نیاز دارد.

**گزارش.** [بررسی امنیتی](../workflows/security-audit.md) و [نمره‌دهی شدت خطر](../guides/severity-scoring.md) را رعایت کنید. منابع در [نقشهٔ منابع](../references/source-map.md) هستند.

## Controls / کنترول‌ها

### SEC-010-001 — Data classification and flow map / دسته‌بندی معلومات و نقشهٔ جریان

**Baseline / سطح پایه:** Medium (approved / تأییدشده) — data that nobody listed is often left unprotected. / معلومات فهرست‌نشده اغلب بدون محافظت می‌ماند.

#### English

- **Requirement:** The project must have an approved list of its sensitive data, showing its class, where it enters, moves, is stored, copied and deleted, and the protection each place needs.
- **Applies when:** The project handles any data that is not public.
- **Audit:** Follow each kind of data through forms, databases, files, caches, queues, logs, backups, outside services and AI tools. Compare the real flow with the approved list. Use field names, not real records.
- **Project settings:** Data classes, required protection for each class, owner of each kind, and when the list is reviewed.

#### دری

- **نیازمندی:** پروژه باید فهرست تأییدشدهٔ معلومات حساس خود را داشته باشد که دسته، محل ورود، انتقال، ذخیره، کاپی و حذف، و محافظت لازم در هر محل را نشان دهد.
- **زمان کاربرد:** زمانی که پروژه معلومات غیرعمومی دارد.
- **بررسی:** هر نوع معلومات را در فورم، پایگاه داده، فایل، cache، صف، لاگ، نسخهٔ پشتیبان، خدمت بیرونی و ابزار هوش مصنوعی دنبال کنید. جریان واقعی را با فهرست تأییدشده مقایسه کنید. نام فیلد را استفاده کنید، نه ثبت واقعی را.
- **تنظیمات پروژه:** دسته‌های معلومات، محافظت لازم هر دسته، مالک هر نوع، و زمان مرور فهرست.

### SEC-010-002 — Encrypted transport / انتقال رمزگذاری‌شده

**Baseline / سطح پایه:** High (approved / تأییدشده) — data sent openly can be read or changed on the way. / معلومات بدون رمزگذاری در مسیر خوانده یا تغییر داده شده می‌تواند.

#### English

- **Requirement:** All network traffic with private data, sign-in or commands must use a current, secure version of TLS or an equally strong approved protocol. This includes internal traffic, unless an approved decision covers a protected local path.
- **Applies when:** The project sends data over a network.
- **Audit:** List connections between browser, app, server, database, queue, cache, email and outside services. Read the settings for old versions, open addresses and mixed content. Check where a proxy ends the encryption and what happens after it.
- **Project settings:** Minimum version, permitted internal exceptions, certificate renewal, and older clients that must be supported.
- **Implementation:** Turn on only current versions and the library's recommended settings. Redirect the first open web request to HTTPS, and add HSTS after confirming that every needed address supports it. Refuse open API requests instead of redirecting them. Encrypt again after a proxy when the path is not protected. Renew certificates automatically and warn before they expire.
- **Tests:**
  - `P1` Supported clients connect securely.
  - `N1` An old protocol version is refused in a local test.
  - `N2` An open API request is refused, and no secret is accepted through it.
  - `N3` Service settings with an unencrypted remote address fail an automated check.

#### دری

- **نیازمندی:** هر ترافیک شبکه دارای معلومات خصوصی، ورود یا دستور باید از نسخهٔ فعلی و امن TLS یا پروتوکول تأییدشدهٔ به همان اندازه قوی استفاده کند. این شامل ترافیک داخلی است، مگر اینکه تصمیم تأییدشده مسیر محلی محافظت‌شده را پوشش دهد.
- **زمان کاربرد:** زمانی که پروژه معلومات را از طریق شبکه می‌فرستد.
- **بررسی:** اتصال میان مرورگر، برنامه، سرور، پایگاه داده، صف، cache، ایمیل و خدمت بیرونی را فهرست کنید. تنظیمات را برای نسخهٔ قدیمی، آدرس باز و محتوای مخلوط بخوانید. ببینید پراکسی در کجا رمزگذاری را پایان می‌دهد و پس از آن چه می‌شود.
- **تنظیمات پروژه:** حداقل نسخه، استثنای داخلی مجاز، تجدید تصدیق‌نامه، و برنامهٔ قدیمی که باید پشتیبانی شود.
- **تطبیق:** تنها نسخه‌های فعلی و تنظیمات پیشنهادی کتابخانه را فعال کنید. اولین درخواست باز وب را به HTTPS ببرید و پس از تأیید پشتیبانی همهٔ آدرس‌های لازم HSTS را بیفزایید. درخواست باز API را رد کنید، نه اینکه تغییر مسیر دهید. اگر مسیر پس از پراکسی محافظت‌شده نیست دوباره رمزگذاری کنید. تصدیق‌نامه را خودکار تجدید و پیش از انقضا هشدار بدهید.
- **آزمایش‌ها:**
  - `P1` برنامه‌های پشتیبانی‌شده به‌طور امن وصل می‌شوند.
  - `N1` نسخهٔ قدیمی پروتوکول در آزمایش محلی رد می‌شود.
  - `N2` درخواست باز API رد می‌شود و رازی از آن پذیرفته نمی‌شود.
  - `N3` تنظیمات خدمت با آدرس دور رمزگذاری‌نشده در بررسی خودکار ناکام می‌شود.

### SEC-010-003 — Certificate verification / بررسی تصدیق‌نامهٔ TLS

**Baseline / سطح پایه:** High (approved / تأییدشده) — without this check, an attacker can pretend to be the server. / بدون این بررسی، مهاجم می‌تواند خود را سرور نشان دهد.

#### English

- **Requirement:** Every client, service and tool must verify the certificate's trust, name and dates. This check must never be turned off, including to make a test pass.
- **Applies when:** The project opens any TLS connection.
- **Audit:** Search for settings that skip verification, accept every certificate or ignore the name. Include scripts, mobile debug settings, container tools and test code that may reach production.
- **Project settings:** Trusted authorities, private authority for internal services if used, and decision on certificate pinning.
- **Implementation:** Keep the library's normal checks. For internal or test services, add the private authority to that service's trust list instead of skipping the check. Make sure debug trust settings are missing from the production build. Use pinning only with an approved need, a backup key and a replacement plan, because a mistake can lock out users.
- **Tests:**
  - `P1` A certificate from the approved test authority is accepted.
  - `N1` Untrusted, expired and wrong-name certificates are refused.
  - `N2` A setting that turns the check off fails an automated code check.
  - `N3` The production build does not trust the test authority.

#### دری

- **نیازمندی:** هر برنامه، خدمت و ابزار باید اعتبار، نام و تاریخ تصدیق‌نامه را بررسی کند. این بررسی هرگز نباید خاموش شود، حتی برای موفق‌شدن آزمایش.
- **زمان کاربرد:** زمانی که پروژه اتصال TLS باز می‌کند.
- **بررسی:** تنظیماتی را که از بررسی می‌گذرند، هر تصدیق‌نامه را می‌پذیرند یا نام را نادیده می‌گیرند جستجو کنید. اسکریپت، تنظیمات debug موبایل، ابزار container و کد آزمایشی را که به محیط اصلی رسیده می‌تواند شامل کنید.
- **تنظیمات پروژه:** مراجع قابل اعتماد، مرجع خصوصی برای خدمات داخلی در صورت استفاده، و تصمیم دربارهٔ pinning تصدیق‌نامه.
- **تطبیق:** بررسی عادی کتابخانه را حفظ کنید. برای خدمت داخلی یا آزمایشی، مرجع خصوصی را به فهرست اعتماد همان خدمت بیفزایید و بررسی را حذف نکنید. تأیید کنید که تنظیمات اعتماد debug در build محیط اصلی نیست. pinning را تنها با نیاز تأییدشده، کلید پشتیبان و پلان تعویض استفاده کنید، زیرا اشتباه آن دسترسی کاربران را قطع کرده می‌تواند.
- **آزمایش‌ها:**
  - `P1` تصدیق‌نامهٔ مرجع آزمایشی تأییدشده پذیرفته می‌شود.
  - `N1` تصدیق‌نامهٔ غیرقابل اعتماد، منقضی و با نام نادرست رد می‌شود.
  - `N2` تنظیماتی که بررسی را خاموش می‌کند در بررسی خودکار کد ناکام می‌شود.
  - `N3` build محیط اصلی به مرجع آزمایشی اعتماد ندارد.

### SEC-010-004 — Encryption at rest / رمزگذاری معلومات ذخیره‌شده

**Baseline / سطح پایه:** High (approved / تأییدشده) — a lost disk, copy or backup could reveal the data. / دیسک، کاپی یا نسخهٔ پشتیبان گم‌شده می‌تواند معلومات را افشا کند.

#### English

- **Requirement:** Sensitive data must be encrypted where it is stored, at the level its class needs. This includes databases, files, queues, caches, backups and data kept on devices.
- **Applies when:** The project stores sensitive data.
- **Audit:** Compare the data list from SEC-010-001 with storage settings. Check copies, temporary files, search indexes and mobile storage. Ask what each layer protects against: disk encryption does not hide data from a person who can query the database.
- **Project settings:** Data that needs only storage encryption, data that also needs field encryption, key service, and search needs.
- **Implementation:** Turn on the storage service's encryption everywhere sensitive data is kept. For the most sensitive fields, encrypt in the application before storing, with a separate key. Keep the key away from the data. Plan how existing data will be encrypted and old open copies removed. Check permission before every decryption.
- **Tests:**
  - `P1` An approved service stores and reads the protected data.
  - `N1` Reading a protected synthetic field directly from storage, a copy or a backup shows no readable value.
  - `N2` An account without key permission cannot decrypt it.
  - `N3` Temporary files, caches and search indexes do not hold a readable copy where encryption is required.

#### دری

- **نیازمندی:** معلومات حساس باید در محل ذخیره و در سطح لازم دستهٔ خود رمزگذاری شود. این شامل پایگاه داده، فایل، صف، cache، نسخهٔ پشتیبان و معلومات روی دستگاه است.
- **زمان کاربرد:** زمانی که پروژه معلومات حساس را ذخیره می‌کند.
- **بررسی:** فهرست معلومات SEC-010-001 را با تنظیمات ذخیره مقایسه کنید. کاپی، فایل موقت، فهرست جستجو و ذخیرهٔ موبایل را ببینید. بپرسید هر لایه در برابر چه چیزی محافظت می‌کند: رمزگذاری دیسک معلومات را از شخصی که از پایگاه داده پرس‌وجو کرده می‌تواند پنهان نمی‌کند.
- **تنظیمات پروژه:** معلوماتی که تنها رمزگذاری محل ذخیره می‌خواهد، معلوماتی که رمزگذاری فیلد هم می‌خواهد، خدمت کلید، و نیاز جستجو.
- **تطبیق:** رمزگذاری خدمت ذخیره را در هر محل نگهداری معلومات حساس فعال کنید. حساس‌ترین فیلدها را پیش از ذخیره در برنامه و با کلید جدا رمزگذاری کنید. کلید را دور از معلومات نگه دارید. برای رمزگذاری معلومات موجود و حذف کاپی باز قدیمی پلان بسازید. پیش از هر رمزگشایی صلاحیت را بررسی کنید.
- **آزمایش‌ها:**
  - `P1` خدمت تأییدشده معلومات محافظت‌شده را ذخیره می‌کند و می‌خواند.
  - `N1` خواندن مستقیم فیلد ساختگی محافظت‌شده از محل ذخیره، کاپی یا نسخهٔ پشتیبان مقدار خوانا نشان نمی‌دهد.
  - `N2` حساب بدون صلاحیت کلید نمی‌تواند آن را رمزگشایی کند.
  - `N3` جایی که رمزگذاری لازم است، فایل موقت، cache و فهرست جستجو کاپی خوانا ندارد.

### SEC-010-005 — Approved algorithms and libraries / الگوریتم و کتابخانهٔ تأییدشده

**Baseline / سطح پایه:** High (approved / تأییدشده) — weak or wrongly used methods only look secure. / روش ضعیف یا با استفادهٔ نادرست تنها در ظاهر امن است.

#### English

- **Requirement:** The project must use current, approved algorithms through a maintained library, with settings that detect changes to encrypted data. Custom, outdated and wrongly configured methods are not allowed.
- **Applies when:** The project encrypts, signs, hashes or compares protected data itself.
- **Audit:** Find every such operation and record its purpose, algorithm, mode, key size and library version. Look for old hashes, modes that show patterns, fixed starting values, and secrets compared with an ordinary text comparison.
- **Project settings:** Approved algorithms for each purpose, library, reason for any older method, and date to replace it.
- **Implementation:** Prefer a high-level library that chooses safe settings. Use authenticated encryption for stored or sent data. Follow the library's rule for a new value each time and never repeat one with the same key. Tie the data to its user or purpose so it cannot be moved elsewhere. Store a version with the data so that methods can change. Compare secret values with the library's constant-time function.
- **Tests:**
  - `P1` Data encrypted by the project is decrypted correctly, and published test values match where available.
  - `N1` Data with one changed byte is refused completely.
  - `N2` Encrypting the same synthetic value twice gives different results, unless an approved design needs equal results.
  - `N3` Data moved to another user or purpose is refused.
  - `N4` A forbidden algorithm or setting fails an automated check.

#### دری

- **نیازمندی:** پروژه باید الگوریتم فعلی و تأییدشده را از طریق کتابخانهٔ نگهداری‌شده و با تنظیماتی استفاده کند که تغییر معلومات رمزگذاری‌شده را تشخیص دهد. روش ساختگی، قدیمی و با تنظیم نادرست مجاز نیست.
- **زمان کاربرد:** زمانی که پروژه خودش معلومات محافظت‌شده را رمزگذاری، امضا، هش یا مقایسه می‌کند.
- **بررسی:** هر عملیات را پیدا و هدف، الگوریتم، mode، اندازهٔ کلید و نسخهٔ کتابخانه را ثبت کنید. هش قدیمی، حالتی (mode) که الگو را نشان می‌دهد، مقدار آغازین ثابت، و راز مقایسه‌شده با مقایسهٔ عادی متن را جستجو کنید.
- **تنظیمات پروژه:** الگوریتم تأییدشده برای هر هدف، کتابخانه، دلیل روش قدیمی، و تاریخ تعویض آن.
- **تطبیق:** کتابخانهٔ سطح بالا را که تنظیمات مصون را انتخاب می‌کند ترجیح دهید. برای معلومات ذخیره یا فرستاده‌شده از رمزگذاری دارای تأیید درستی استفاده کنید. قانون کتابخانه برای مقدار جدید در هر بار را رعایت کنید و هرگز آن را با همان کلید تکرار نکنید. معلومات را به کاربر یا هدف آن وصل کنید تا در جای دیگر استفاده نشود. نسخه را با معلومات ذخیره کنید تا روش تغییر کرده بتواند. راز را با تابع زمان ثابت کتابخانه مقایسه کنید.
- **آزمایش‌ها:**
  - `P1` معلومات رمزگذاری‌شده درست رمزگشایی می‌شود و در صورت وجود با مقدار آزمایشی نشرشده مطابقت دارد.
  - `N1` معلومات با یک بایت تغییریافته کاملاً رد می‌شود.
  - `N2` رمزگذاری دوبارهٔ همان مقدار ساختگی نتیجهٔ متفاوت می‌دهد، مگر اینکه طرح تأییدشده نتیجهٔ یکسان بخواهد.
  - `N3` معلومات انتقال‌یافته به کاربر یا هدف دیگر رد می‌شود.
  - `N4` الگوریتم یا تنظیم ممنوع در بررسی خودکار ناکام می‌شود.

### SEC-010-006 — Secure randomness / تصادفی‌سازی امن

**Baseline / سطح پایه:** High (approved / تأییدشده) — a value that can be guessed gives no protection. / مقداری که قابل حدس است محافظت نمی‌کند.

#### English

- **Requirement:** Keys, tokens, reset codes, passwords made by the system and similar values must come from the platform's cryptographically secure random source and be long enough for their purpose.
- **Applies when:** The project creates any value that must be hard to guess.
- **Audit:** Find where such values are made. Look for ordinary random functions, time, user IDs, counters, fixed seeds and values that are cut short. Include invitation links, file names and test data that could reach production.
- **Project settings:** Purpose, length and lifetime of each value. Short codes also need the attempt limits in SEC-001.
- **Implementation:** Use one shared function based on the secure source. Choose characters without favoring some of them. Stop with an error if the secure source fails; do not use a weaker one. Never set a fixed seed outside tests. An ID such as a UUID is not a secret unless its method and use were approved for that.
- **Tests:**
  - `P1` The shared function creates values of the approved length and characters.
  - `N1` Use of an ordinary random function for a secret fails an automated check.
  - `N2` A failure of the secure source stops the operation.
  - `N3` A test seed or fixed value cannot be turned on with production settings.

#### دری

- **نیازمندی:** کلید، توکن، کد بازنشانی، رمز ساختهٔ سیستم و مقدار مشابه باید از منبع تصادفی امن رمزنگاری پلتفرم بیاید و برای هدف خود طول کافی داشته باشد.
- **زمان کاربرد:** زمانی که پروژه مقداری می‌سازد که باید سخت حدس زده شود.
- **بررسی:** محل ساخت این مقدارها را پیدا کنید. تابع تصادفی عادی، زمان، شناسهٔ کاربر، شمارنده، seed ثابت و مقدار کوتاه‌شده را جستجو کنید. لینک دعوت، نام فایل و معلومات آزمایشی را که به محیط اصلی رسیده می‌تواند شامل کنید.
- **تنظیمات پروژه:** هدف، طول و عمر هر مقدار. کد کوتاه به محدودیت تلاش SEC-001 هم نیاز دارد.
- **تطبیق:** از یک تابع مشترک بر اساس منبع امن استفاده کنید. نویسه‌ها را بدون برتری بعضی از آن‌ها انتخاب کنید. اگر منبع امن خراب شد با خطا متوقف شوید و از منبع ضعیف‌تر استفاده نکنید. بیرون از آزمایش هرگز seed ثابت نگذارید. شناسه‌ای مانند UUID راز نیست، مگر اینکه روش و استفادهٔ آن برای این هدف تأیید شده باشد.
- **آزمایش‌ها:**
  - `P1` تابع مشترک مقدار با طول و نویسهٔ تأییدشده می‌سازد.
  - `N1` استفاده از تابع تصادفی عادی برای راز در بررسی خودکار ناکام می‌شود.
  - `N2` خرابی منبع امن عملیات را متوقف می‌کند.
  - `N3` seed آزمایشی یا مقدار ثابت با تنظیمات محیط اصلی فعال نمی‌شود.

### SEC-010-007 — Key storage and access / ذخیره و دسترسی کلید

**Baseline / سطح پایه:** Critical (approved / تأییدشده) — a leaked key makes the encryption useless. / افشای کلید رمزگذاری را بی‌اثر می‌کند.

#### English

- **Requirement:** Encryption keys must be created securely, kept in an approved key service or secret store away from the data, and be usable only by the services and people that need them.
- **Applies when:** The project controls any encryption or signing key, including through a cloud key service.
- **Audit:** Find each key's reference, use, location and permissions without reading the key. Look for keys beside the data, in code or backups, one key for every purpose, and administrators who hold both the data and the key.
- **Project settings:** Key owner, permitted use for each service, people who manage keys, separation of duties, and access records.
- **Implementation:** Use a managed key service where suitable, so that the key does not leave it. Otherwise follow SEC-009-003. Use a different key for each purpose and environment, and for each customer where approved. Give a service only the action it needs, such as encrypt but not decrypt. Separate managing a key from using it. Record each use without the data. Never write a key to a log, dump or crash report.
- **Tests:**
  - `P1` The approved service encrypts and decrypts with its own test key.
  - `N1` Another service or user without permission cannot use the key.
  - `N2` A service allowed only to encrypt cannot decrypt.
  - `N3` A key for one environment or purpose does not open another's data.
  - `N4` The test key is missing from the database, its backup, logs and the built application.

#### دری

- **نیازمندی:** کلید رمزگذاری باید به‌طور امن ساخته، در خدمت کلید یا محل اسرار تأییدشده و دور از معلومات نگه داشته شود و تنها برای خدمات و اشخاص نیازمند قابل استفاده باشد.
- **زمان کاربرد:** زمانی که پروژه کلید رمزگذاری یا امضا را کنترول می‌کند، به‌شمول خدمت کلید ابری.
- **بررسی:** مرجع، استفاده، محل و صلاحیت هر کلید را بدون خواندن آن پیدا کنید. کلید در کنار معلومات، در کد یا نسخهٔ پشتیبان، یک کلید برای همهٔ اهداف، و مدیری را که هم معلومات و هم کلید را دارد جستجو کنید.
- **تنظیمات پروژه:** مالک کلید، استفادهٔ مجاز هر خدمت، اشخاص مدیریت‌کننده، جداسازی وظایف، و ثبت دسترسی.
- **تطبیق:** در صورت مناسب‌بودن از خدمت مدیریت‌شدهٔ کلید استفاده کنید تا کلید از آن بیرون نرود. در غیر آن SEC-009-003 را رعایت کنید. برای هر هدف و محیط، و در صورت تأیید برای هر مشتری، کلید جدا داشته باشید. به خدمت تنها عمل لازم را بدهید، مانند رمزگذاری بدون رمزگشایی. مدیریت کلید را از استفادهٔ آن جدا کنید. هر استفاده را بدون معلومات ثبت کنید. کلید را هرگز در لاگ، dump یا گزارش خرابی ننویسید.
- **آزمایش‌ها:**
  - `P1` خدمت تأییدشده با کلید آزمایشی خود رمزگذاری و رمزگشایی می‌کند.
  - `N1` خدمت یا کاربر دیگر بدون صلاحیت از کلید استفاده کرده نمی‌تواند.
  - `N2` خدمتی که تنها اجازهٔ رمزگذاری دارد رمزگشایی کرده نمی‌تواند.
  - `N3` کلید یک محیط یا هدف معلومات محیط یا هدف دیگر را باز نمی‌کند.
  - `N4` کلید آزمایشی در پایگاه داده، نسخهٔ پشتیبان آن، لاگ و برنامهٔ ساخته‌شده نیست.

### SEC-010-008 — Key rotation and recovery / تعویض و بازیابی کلید

**Baseline / سطح پایه:** Medium (approved / تأییدشده) — a lost key can make data unreadable forever. / کلید گم‌شده می‌تواند معلومات را برای همیشه غیرقابل خواندن بسازد.

#### English

- **Requirement:** Each key must have an approved plan for replacement, cancellation, recovery and destruction. No key may be destroyed while needed data still depends on it.
- **Applies when:** The project uses encryption keys for stored data.
- **Audit:** Ask when each key was last replaced and when recovery was last practiced. Check that data records which key version it uses, that old data stays readable, and that deleting a key needs a waiting time or second person.
- **Project settings:** Replacement period, how old data is moved to the new key, recovery method and holders, and conditions for destruction. Practice with test keys only.

#### دری

- **نیازمندی:** هر کلید باید پلان تأییدشده برای تعویض، باطل‌سازی، بازیابی و نابودی داشته باشد. تا زمانی که معلومات لازم به کلید وابسته است، نباید نابود شود.
- **زمان کاربرد:** زمانی که پروژه برای معلومات ذخیره‌شده کلید رمزگذاری دارد.
- **بررسی:** بپرسید هر کلید آخرین بار چه وقت تعویض و بازیابی چه وقت تمرین شده است. ببینید که معلومات نسخهٔ کلید خود را ثبت می‌کند، معلومات قدیمی قابل خواندن می‌ماند، و حذف کلید به زمان انتظار یا شخص دوم نیاز دارد.
- **تنظیمات پروژه:** فاصلهٔ تعویض، روش انتقال معلومات قدیمی به کلید جدید، روش و دارندگان بازیابی، و شرایط نابودی. تنها با کلید آزمایشی تمرین کنید.

### SEC-010-009 — Integrity protection / محافظت از درستی معلومات

**Baseline / سطح پایه:** Medium (approved / تأییدشده) — changed data can cause wrong decisions without being noticed. / معلومات تغییریافته می‌تواند بی‌خبر سبب تصمیم نادرست شود.

#### English

- **Requirement:** The project must be able to detect unapproved changes to important data that leaves its control, such as signed links, cookies, messages, exported files and downloaded updates.
- **Applies when:** The project trusts data that passed through a client, partner, queue or outside storage.
- **Audit:** List such data and how it is checked. Look for a plain hash used where a secret signature is needed, parts of the data left unsigned, and checks done after the data is used. Change one synthetic value and confirm that it is refused.
- **Project settings:** Data that needs protection, method, lifetime, and action when a check fails.

#### دری

- **نیازمندی:** پروژه باید تغییر تأییدنشده در معلومات مهمی را که از کنترول آن بیرون می‌رود تشخیص داده بتواند، مانند لینک امضاشده، کوکی، پیام، فایل خروجی و به‌روزرسانی دانلودشده.
- **زمان کاربرد:** زمانی که پروژه به معلوماتی اعتماد می‌کند که از برنامهٔ کاربر، شریک، صف یا ذخیرهٔ بیرونی گذشته است.
- **بررسی:** این معلومات و روش بررسی آن را فهرست کنید. هش ساده در جایی که امضای دارای راز لازم است، بخش امضانشدهٔ معلومات، و بررسی پس از استفاده را جستجو کنید. یک مقدار ساختگی را تغییر دهید و رد آن را تأیید کنید.
- **تنظیمات پروژه:** معلوماتی که محافظت می‌خواهد، روش، عمر، و اقدام هنگام ناکامی بررسی.

### SEC-010-010 — Evidence for encryption claims / شواهد برای ادعای رمزگذاری

**Baseline / سطح پایه:** Medium (approved / تأییدشده) — a false promise can mislead customers. / وعدهٔ نادرست می‌تواند مشتریان را گمراه کند.

#### English

- **Requirement:** Every public or customer statement about encryption must match evidence. "End-to-end encrypted" may be used only for an approved design in which the server cannot read the content.
- **Applies when:** The project, website, contract or app makes any statement about encryption or data protection.
- **Audit:** Collect the statements from the project's files and compare each one with the code and settings. Record what is protected, from whom, and where it can be read. Report any wider claim as a finding.
- **Project settings:** Who approves a statement, evidence kept for it, and when it is checked again. This framework does not certify any product.

#### دری

- **نیازمندی:** هر بیان عمومی یا به مشتری دربارهٔ رمزگذاری باید با شواهد مطابقت داشته باشد. «رمزگذاری سرتاسری» تنها برای طرح تأییدشده‌ای استفاده می‌شود که سرور در آن محتوا را خوانده نمی‌تواند.
- **زمان کاربرد:** زمانی که پروژه، وب‌سایت، قرارداد یا برنامه دربارهٔ رمزگذاری یا محافظت معلومات بیانی دارد.
- **بررسی:** بیان‌ها را از فایل‌های پروژه جمع و هر کدام را با کد و تنظیمات مقایسه کنید. ثبت کنید چه چیزی، در برابر چه کسی محافظت می‌شود و در کجا قابل خواندن است. ادعای وسیع‌تر را به‌عنوان یافته گزارش دهید.
- **تنظیمات پروژه:** شخص تأییدکنندهٔ بیان، شواهد نگهداری‌شدهٔ آن، و زمان بررسی دوباره. این چارچوب هیچ محصولی را تصدیق نمی‌کند.
