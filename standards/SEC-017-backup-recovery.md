# SEC-017 — Backup & Disaster Recovery / نسخهٔ پشتیبان و بازیابی

**Version / نسخه:** 0.9.2-draft · **Status / وضعیت:** approved, baselines approved / تأییدشده، سطوح پایه تأییدشده

## Overview / معرفی

### English

**Purpose.** Make sure the project can return after deletion, attack, mistake or service failure, and prove it by restoring a copy.

**Applies to** any project with data, settings or services that must not be lost. Mark a control `not_applicable`, with evidence, when the project has no such function.

**Rules for every control**

- The responsible project developer decides how much data may be lost, how long recovery may take, and how long copies stay. Ask for missing values.
- An agent must never restore over live data, delete a backup or start a live recovery.
- Test only with synthetic data in an approved place outside production.
- "The provider makes backups" is not enough. Ask what is covered and for proof of a restore.
- Encryption belongs to [SEC-010](SEC-010-encryption.md), and incident decisions to [SEC-020](SEC-020-testing-incidents.md).

**Exceptions.** Turning off a protection whose baseline is Critical needs the [two-person exception](../workflows/finding-approval.md).

**Reporting.** Follow [Security audit](../workflows/security-audit.md) and [Severity scoring](../guides/severity-scoring.md). Sources are in the [source map](../references/source-map.md).

### دری

**هدف.** اطمینان از اینکه پروژه پس از حذف، حمله، اشتباه یا خرابی خدمت برگشته می‌تواند و این توان با بازیابی یک کاپی ثابت شده است.

**کاربرد** برای هر پروژه‌ای که معلومات، تنظیمات یا خدمت آن نباید از دست برود. اگر پروژه چنین وظیفه‌ای ندارد، کنترول را با شواهد `not_applicable` ثبت کنید.

**قوانین برای همهٔ کنترول‌ها**

- توسعه‌دهندهٔ مسئول مقدار قابل قبول ازدست‌رفتن معلومات، مدت بازیابی و مدت نگهداری کاپی را تعیین می‌کند. مقدار نامعلوم را بپرسید.
- ایجنت هرگز نباید روی معلومات زنده بازیابی کند، نسخهٔ پشتیبان را حذف کند یا بازیابی زنده را آغاز کند.
- تنها با معلومات ساختگی و در محل تأییدشدهٔ بیرون از محیط اصلی آزمایش کنید.
- «ارائه‌دهنده پشتیبان می‌گیرد» کافی نیست. موارد تحت پوشش و ثبوت بازیابی را بخواهید.
- رمزگذاری مربوط به [SEC-010](SEC-010-encryption.md) و تصمیم رویداد مربوط به [SEC-020](SEC-020-testing-incidents.md) است.

**استثناها.** غیرفعال‌کردن محافظتی که سطح پایهٔ آن Critical است به [استثنای دو نفره](../workflows/finding-approval.md) نیاز دارد.

**گزارش.** [بررسی امنیتی](../workflows/security-audit.md) و [نمره‌دهی شدت خطر](../guides/severity-scoring.md) را رعایت کنید. منابع در [نقشهٔ منابع](../references/source-map.md) هستند.

## Controls / کنترول‌ها

### SEC-017-001 — Recovery scope and approved objectives / محدوده و اهداف تأییدشدهٔ بازیابی

**Baseline / سطح پایه:** Medium (approved / تأییدشده) — a backup plan cannot work if its goal is unknown. / پلان پشتیبان بدون هدف روشن کار نمی‌کند.

#### English

- **Requirement:** The project must list everything needed to recover, with an approved greatest acceptable data loss (RPO), recovery time (RTO) and order for each part.
- **Applies when:** The project has data or a service that must return after failure.
- **Audit:** Compare databases, files, settings, keys, code, build files, domains and outside services with the list. Look for missing parts, one backup account that everything depends on, and goals that the schedule cannot meet.
- **Project settings:** Parts covered, owner, RPO, RTO, order, minimum service, and outside dependencies.

#### دری

- **نیازمندی:** پروژه باید هر چیز لازم برای بازیابی را همراه حداکثر ازدست‌رفتن قابل قبول معلومات (RPO)، مدت بازیابی (RTO) و ترتیب تأییدشدهٔ هر بخش فهرست کند.
- **زمان کاربرد:** زمانی که پروژه معلومات یا خدمتی دارد که باید پس از خرابی برگردد.
- **بررسی:** پایگاه داده، فایل، تنظیمات، کلید، کد، فایل build، دامنه و خدمت بیرونی را با فهرست مقایسه کنید. بخش ناموجود، حساب پشتیبان واحدی که همه به آن وابسته‌اند، و هدف خارج از توان زمان‌بندی را جستجو کنید.
- **تنظیمات پروژه:** بخش‌های تحت پوشش، مالک، RPO، RTO، ترتیب، حداقل خدمت، و وابستگی بیرونی.

### SEC-017-002 — Scheduled backups and failure alerts / پشتیبان‌گیری منظم و هشدار ناکامی

**Baseline / سطح پایه:** High (approved / تأییدشده) — a backup may stop working long before anyone needs it. / پشتیبان‌گیری ممکن است مدت‌ها پیش از نیاز متوقف شده باشد.

#### English

- **Requirement:** Backups must run on the approved schedule for every listed part. A missing, late, empty or failed copy must create an alert.
- **Applies when:** The project has data or settings to recover.
- **Audit:** Compare the schedule and supplied results with SEC-017-001. Look for new databases left out, success messages without a file, copies that are too small and errors nobody receives.
- **Project settings:** Schedule, expected size range, retry rule, alert recipient, and result record.
- **Implementation:** Create a consistent copy, including related databases and files at a matching point. Count success only when the copy is complete and stored. Warn when no success message arrives, not only when an error occurs. Add a check that finds new data stores with no backup rule. Retry within limits and keep the last good copy.
- **Tests:**
  - `P1` A synthetic scheduled backup completes and records its parts and time.
  - `N1` A stopped, late, empty or partial job creates an alert.
  - `N2` A new listed data store without a backup rule fails the check.
  - `N3` A failed job does not replace or delete the last good copy.

#### دری

- **نیازمندی:** نسخهٔ پشتیبان باید برای هر بخش فهرست‌شده در زمان تأییدشده ساخته شود. کاپی ناموجود، دیر، خالی یا ناکام باید هشدار بسازد.
- **زمان کاربرد:** زمانی که پروژه معلومات یا تنظیمات قابل بازیابی دارد.
- **بررسی:** زمان‌بندی و نتیجهٔ داده‌شده را با SEC-017-001 مقایسه کنید. پایگاه دادهٔ جدید بیرون‌مانده، پیام موفقیت بدون فایل، کاپی بیش از حد کوچک و خطایی را که به کسی نمی‌رسد جستجو کنید.
- **تنظیمات پروژه:** زمان‌بندی، محدودهٔ اندازهٔ مورد انتظار، قانون تلاش دوباره، گیرندهٔ هشدار، و ثبت نتیجه.
- **تطبیق:** کاپی هماهنگ بسازید، به‌شمول پایگاه داده و فایل مرتبط در یک نقطهٔ زمانی. موفقیت را تنها پس از تکمیل و ذخیرهٔ کاپی بشمارید. هنگام نرسیدن پیام موفقیت هم هشدار بدهید، نه تنها هنگام خطا. بررسی برای یافتن محل جدید معلومات بدون قانون پشتیبان بیفزایید. در حد معین دوباره تلاش کنید و آخرین کاپی سالم را نگه دارید.
- **آزمایش‌ها:**
  - `P1` پشتیبان‌گیری ساختگی زمان‌بندی‌شده تکمیل و بخش‌ها و زمان آن ثبت می‌شود.
  - `N1` کار متوقف، دیر، خالی یا ناقص هشدار می‌سازد.
  - `N2` محل جدید فهرست‌شدهٔ معلومات بدون قانون پشتیبان در بررسی ناکام می‌شود.
  - `N3` کار ناکام آخرین کاپی سالم را جایگزین یا حذف نمی‌کند.

### SEC-017-003 — Isolated, deletion-resistant copies / کاپی‌های جدا و مقاوم در برابر حذف

**Baseline / سطح پایه:** Critical (approved / تأییدشده) — one attack could erase the data and every backup. / یک حمله می‌تواند معلومات و همهٔ پشتیبان‌ها را حذف کند.

#### English

- **Requirement:** At least one recent copy must be separated from the live system and protected from change or deletion for the approved period, even if the live administrator account is stolen.
- **Applies when:** The project has data that must survive an attack or administrator mistake.
- **Audit:** Follow the permissions from the application, server, cloud administrator and backup system. Look for one account that can remove everything, storage in the same place, short deletion protection and automatic copying of deletion.
- **Project settings:** Separation method, protected period, who controls the copy, location, and how protection may be changed.
- **Implementation:** Use a separate account and credential for the protected copy. Let the live system add a copy but not change or delete old ones. Turn on storage that prevents deletion for the approved time, or use an offline copy. Keep enough older versions to return to a point before the attack. Alert on deletion attempts and protection changes. A copy that immediately follows live deletion is not a backup.
- **Tests:**
  - `P1` The live test service adds a new protected copy.
  - `N1` Its application and administrator test accounts cannot change or delete an existing copy.
  - `N2` Deleting or encrypting the live synthetic data leaves an earlier copy usable.
  - `N3` An attempt to shorten protection or delete a copy is refused and creates an alert.
  - `N4` A configuration with every copy under one account fails the check.

#### دری

- **نیازمندی:** حداقل یک کاپی تازه باید از سیستم زنده جدا باشد و در مدت تأییدشده، حتی با دزدی حساب مدیر زنده، از تغییر یا حذف محافظت شود.
- **زمان کاربرد:** زمانی که پروژه معلوماتی دارد که باید پس از حمله یا اشتباه مدیر باقی بماند.
- **بررسی:** صلاحیت‌ها را از برنامه، سرور، مدیر ابری و سیستم پشتیبان دنبال کنید. حسابی که همه را حذف کرده می‌تواند، ذخیره در همان محل، محافظت کوتاه از حذف و کاپی خودکار حذف را جستجو کنید.
- **تنظیمات پروژه:** روش جداسازی، مدت محافظت، کنترول‌کنندهٔ کاپی، محل، و روش تغییر محافظت.
- **تطبیق:** برای کاپی محافظت‌شده حساب و اعتبارنامهٔ جدا استفاده کنید. سیستم زنده کاپی افزوده بتواند، اما کاپی قدیمی را تغییر یا حذف نکند. ذخیرهٔ مانع حذف را برای مدت تأییدشده فعال کنید یا کاپی آفلاین داشته باشید. نسخه‌های قدیمی کافی برای بازگشت به پیش از حمله نگه دارید. برای تلاش حذف و تغییر محافظت هشدار بدهید. کاپی‌ای که حذف زنده را فوراً تکرار می‌کند نسخهٔ پشتیبان نیست.
- **آزمایش‌ها:**
  - `P1` خدمت آزمایشی زنده کاپی محافظت‌شدهٔ جدید می‌افزاید.
  - `N1` حساب آزمایشی برنامه و مدیر آن کاپی موجود را تغییر داده یا حذف کرده نمی‌تواند.
  - `N2` حذف یا رمزگذاری معلومات ساختگی زنده کاپی قبلی را قابل استفاده نگه می‌دارد.
  - `N3` تلاش برای کوتاه‌کردن محافظت یا حذف کاپی رد و سبب هشدار می‌شود.
  - `N4` تنظیماتی که همهٔ کاپی‌ها را زیر یک حساب دارد در بررسی ناکام می‌شود.

### SEC-017-004 — Backup encryption and access / رمزگذاری و دسترسی پشتیبان

**Baseline / سطح پایه:** High (approved / تأییدشده) — a stolen backup can contain the whole system. / پشتیبان دزدیده‌شده می‌تواند تمام سیستم را داشته باشد.

#### English

- **Requirement:** Backups must be encrypted during movement and storage, and only separate, approved identities may create, read, restore or manage them.
- **Applies when:** The project has a backup, snapshot or recovery copy.
- **Audit:** Check permissions, public access, sharing, temporary files and key references without opening a real copy. Look for developers who can read it when live access is refused, and for the key stored only in the same backup.
- **Project settings:** Roles, key owner, recovery key location, approved places and outside providers.
- **Implementation:** Follow SEC-010 for encryption and keys. Give creation, restoring and deletion to different roles where possible. Keep recovery keys available through a separate protected path. Require approval and a record for reading or restoring. Apply SEC-006-010 to exports. Check permissions again after restore, before users can enter.
- **Tests:**
  - `P1` An approved test identity restores an encrypted synthetic copy.
  - `N1` A copied backup file is unreadable without its key.
  - `N2` The access test refuses unapproved reading, sharing and restoring.
  - `N3` The identity that creates a copy cannot delete protected copies.
  - `N4` A made-up key is missing from the backup, its name and its logs.

#### دری

- **نیازمندی:** نسخهٔ پشتیبان باید در انتقال و ذخیره رمزگذاری شود و تنها هویت جداگانهٔ تأییدشده آن را ساخته، خوانده، بازیابی یا مدیریت کرده بتواند.
- **زمان کاربرد:** زمانی که پروژه نسخهٔ پشتیبان، snapshot یا کاپی بازیابی دارد.
- **بررسی:** صلاحیت، دسترسی عمومی، اشتراک، فایل موقت و مرجع کلید را بدون بازکردن کاپی واقعی ببینید. توسعه‌دهنده‌ای را که بدون دسترسی زنده کاپی را خوانده می‌تواند و کلید ذخیره‌شده تنها در همان پشتیبان را جستجو کنید.
- **تنظیمات پروژه:** نقش، مالک کلید، محل کلید بازیابی، محل و ارائه‌دهندهٔ تأییدشده.
- **تطبیق:** برای رمزگذاری و کلید SEC-010 را رعایت کنید. در صورت امکان ساخت، بازیابی و حذف را به نقش‌های جدا بدهید. کلید بازیابی را از مسیر محافظت‌شدهٔ جدا قابل دسترس نگه دارید. برای خواندن یا بازیابی تأیید و ثبت بخواهید. SEC-006-010 را برای خروجی رعایت کنید. پس از بازیابی و پیش از ورود کاربران صلاحیت را دوباره بررسی کنید.
- **آزمایش‌ها:**
  - `P1` هویت آزمایشی تأییدشده کاپی ساختگی رمزگذاری‌شده را بازیابی می‌کند.
  - `N1` فایل پشتیبان کاپی‌شده بدون کلید خوانا نیست.
  - `N2` در آزمایش دسترسی، خواندن، اشتراک و بازیابی تأییدنشده رد می‌شود.
  - `N3` هویت سازندهٔ کاپی نمی‌تواند کاپی محافظت‌شده را حذف کند.
  - `N4` کلید ساختگی در پشتیبان، نام آن و لاگ نیست.

### SEC-017-005 — Backup integrity checks / بررسی درستی پشتیبان

**Baseline / سطح پایه:** Medium (approved / تأییدشده) — a damaged copy may look complete. / کاپی خراب ممکن است کامل به نظر برسد.

#### English

- **Requirement:** Each backup must be checked for completeness and unexpected change after it is made and again on the approved schedule.
- **Applies when:** The project keeps backups.
- **Audit:** Check recorded size, item count, hash and tool result. Change one byte in a synthetic copy and confirm that it is noticed. Look for a hash kept where the same attacker can change both.
- **Project settings:** Check method, schedule, comparison values, alert recipient, and action on failure.

#### دری

- **نیازمندی:** هر نسخهٔ پشتیبان باید پس از ساخت و دوباره در زمان تأییدشده برای کامل‌بودن و تغییر غیرمنتظره بررسی شود.
- **زمان کاربرد:** زمانی که پروژه نسخهٔ پشتیبان نگه می‌دارد.
- **بررسی:** اندازهٔ ثبت‌شده، تعداد موارد، هش و نتیجهٔ ابزار را ببینید. یک بایت کاپی ساختگی را تغییر دهید و تشخیص آن را تأیید کنید. هشی را که همان مهاجم همراه کاپی تغییر داده می‌تواند جستجو کنید.
- **تنظیمات پروژه:** روش بررسی، زمان‌بندی، مقدار مقایسه، گیرندهٔ هشدار، و اقدام هنگام ناکامی.

### SEC-017-006 — Restore testing / آزمایش بازیابی

**Baseline / سطح پایه:** High (approved / تأییدشده) — only a completed restore proves that a backup works. / تنها بازیابی تکمیل‌شده کارکرد پشتیبان را ثابت می‌کند.

#### English

- **Requirement:** The project must regularly restore its approved test copy in a separate place, check the application and measure the result against RPO and RTO.
- **Applies when:** The project depends on a backup.
- **Audit:** Ask for the last test's date, copy, steps, time, checks and problems. Look for tests that only open a file, skip permissions or use undocumented help. A missing or old test cannot be reported as success.
- **Project settings:** Schedule, test place, data allowed, checks, people, and action after failure.
- **Implementation:** Use an isolated environment that cannot send messages, payments or events to live systems. Start from the written steps and an empty environment. Check data, files, keys, permissions, application functions and jobs. Record the actual data loss and time. Delete the test copy as approved. Fix problems, then repeat the failed step. Production data needs separate approval and equal protection. Before using a copy, check it for signs of attack as well as damage.
- **Tests:**
  - `P1` A synthetic copy restores a working application within the approved goals.
  - `N1` A missing file, wrong key or damaged copy makes the test fail clearly.
  - `N2` The restored test system cannot contact a mock live payment or message service.
  - `N3` Old users, revoked permissions and deleted synthetic data are handled by the recovery steps before access opens.
  - `N4` A test beyond RPO or RTO is reported as failed.

#### دری

- **نیازمندی:** پروژه باید کاپی آزمایشی تأییدشده را به‌طور منظم در محل جدا بازیابی، برنامه را بررسی و نتیجه را با RPO و RTO اندازه‌گیری کند.
- **زمان کاربرد:** زمانی که پروژه به نسخهٔ پشتیبان وابسته است.
- **بررسی:** تاریخ، کاپی، مراحل، زمان، بررسی و مشکل آخرین آزمایش را بخواهید. آزمایشی را که تنها فایل را باز می‌کند، صلاحیت را نمی‌بیند یا به کمک ثبت‌نشده نیاز دارد جستجو کنید. نبود آزمایش یا آزمایش کهنه موفقیت گزارش نمی‌شود.
- **تنظیمات پروژه:** زمان‌بندی، محل آزمایش، معلومات مجاز، بررسی، اشخاص، و اقدام پس از ناکامی.
- **تطبیق:** محیط جداشده‌ای را استفاده کنید که پیام، پرداخت یا رویداد به سیستم زنده فرستاده نتواند. از مراحل نوشته و محیط خالی آغاز کنید. معلومات، فایل، کلید، صلاحیت، وظیفهٔ برنامه و کارها را ببینید. ازدست‌رفتن واقعی معلومات و زمان را ثبت کنید. کاپی آزمایشی را مطابق تأیید حذف کنید. مشکل را اصلاح و مرحلهٔ ناکام را تکرار کنید. معلومات محیط اصلی تأیید جداگانه و محافظت برابر می‌خواهد. پیش از استفاده، کاپی را برای نشانهٔ حمله هم بررسی کنید، نه تنها خرابی.
- **آزمایش‌ها:**
  - `P1` کاپی ساختگی برنامهٔ قابل استفاده را در هدف تأییدشده بازیابی می‌کند.
  - `N1` فایل ناموجود، کلید نادرست یا کاپی خراب آزمایش را روشن ناکام می‌کند.
  - `N2` سیستم آزمایشی بازیابی‌شده با mock پرداخت یا پیام زنده تماس گرفته نمی‌تواند.
  - `N3` مراحل بازیابی، کاربر قدیمی، صلاحیت باطل‌شده و معلومات ساختگی حذف‌شده را پیش از بازکردن دسترسی مدیریت می‌کند.
  - `N4` آزمایش بیرون از RPO یا RTO ناکام گزارش می‌شود.

### SEC-017-007 — Retention and safe deletion / نگهداری و حذف مصون

**Baseline / سطح پایه:** Medium (approved / تأییدشده) — copies kept forever add cost and privacy risk. / کاپی دایمی هزینه و خطر حریم خصوصی را زیاد می‌کند.

#### English

- **Requirement:** Backups must have approved retention and safe deletion rules. Data deleted at a user's request must not return to use through an old copy.
- **Applies when:** The project keeps backups.
- **Audit:** Compare every copy with its period, including provider snapshots and copies by staff. Check who can delete it, protected periods and the record used to repeat user deletions after a restore.
- **Project settings:** Period and reason, incident or legal hold, deletion approver, and user deletion method. Ask the responsible person about legal duties.

#### دری

- **نیازمندی:** نسخهٔ پشتیبان باید قانون تأییدشدهٔ نگهداری و حذف مصون داشته باشد. معلومات حذف‌شده به درخواست کاربر نباید از کاپی قدیمی به استفاده برگردد.
- **زمان کاربرد:** زمانی که پروژه نسخهٔ پشتیبان نگه می‌دارد.
- **بررسی:** هر کاپی را با مدت آن مقایسه کنید، به‌شمول snapshot ارائه‌دهنده و کاپی کارمند. شخص حذف‌کننده، مدت محافظت و ثبت لازم برای تکرار حذف کاربر پس از بازیابی را ببینید.
- **تنظیمات پروژه:** مدت و دلیل، توقف حذف برای رویداد یا قانون، تأییدکنندهٔ حذف، و روش حذف کاربر. مسئولیت قانونی را از شخص مسئول بپرسید.

### SEC-017-008 — Recovery procedure and responsibilities / روند و مسئولیت‌های بازیابی

**Baseline / سطح پایه:** Medium (approved / تأییدشده) — people under pressure need clear steps. / اشخاص زیر فشار به مراحل روشن نیاز دارند.

#### English

- **Requirement:** The project must have a written, practiced recovery procedure with named roles, backup people, decision points and a copy available when the main system is down.
- **Applies when:** The project has recovery goals.
- **Audit:** Follow the steps with a person who did not write them. Look for missing access, unclear order, one person who knows everything and contacts stored only in the failed system.
- **Project settings:** Roles, backup people, who declares recovery, who approves return to service, contacts, and review schedule. Live recovery always needs an approved person's decision.

#### دری

- **نیازمندی:** پروژه باید روند بازیابی نوشته و تمرین‌شده با نقش، شخص جایگزین، محل تصمیم و کاپی قابل دسترس هنگام خرابی سیستم اصلی داشته باشد.
- **زمان کاربرد:** زمانی که پروژه هدف بازیابی دارد.
- **بررسی:** مراحل را با شخصی دنبال کنید که آن را ننوشته است. دسترسی ناموجود، ترتیب نامعلوم، دانستن همه‌چیز توسط یک شخص و تماس ذخیره‌شده تنها در سیستم خراب را جستجو کنید.
- **تنظیمات پروژه:** نقش، شخص جایگزین، اعلام‌کنندهٔ بازیابی، تأییدکنندهٔ بازگشت خدمت، تماس، و زمان مرور. بازیابی زنده همیشه به تصمیم شخص تأییدشده نیاز دارد.
