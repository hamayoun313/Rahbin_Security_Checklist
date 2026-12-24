# SEC-006 — Database Security / امنیت پایگاه داده

**Version / نسخه:** 0.9.6-draft · **Status / وضعیت:** approved, baselines approved / تأییدشده، سطوح پایه تأییدشده

## Overview / معرفی

### English

**Purpose.** Keep databases reachable only by the people and services that need them, and limit the harm if one account is misused.

**Applies to** any project that stores data in a database, search index, cache or managed data service. Mark a control `not_applicable`, with evidence, when the project has no such function.

**Rules for every control**

- Use protections that suit the database in use. No specific database or row-level security feature is required.
- Test only on a local or approved test database with synthetic data. Never connect to a production database during an audit without separate approval.
- Never write a connection string, password or real record in a report.
- Permission rules belong to [SEC-003](SEC-003-authorization.md), query safety to [SEC-007](SEC-007-input-injection.md) and secrets to [SEC-009](SEC-009-secrets.md). Backup and restore rules are in [SEC-017](SEC-017-backup-recovery.md).

**Exceptions.** Turning off a protection whose baseline is Critical needs the [two-person exception](../workflows/finding-approval.md).

**Reporting.** Follow [Security audit](../workflows/security-audit.md) and [Severity scoring](../guides/severity-scoring.md). Sources are in the [source map](../references/source-map.md).

### دری

**هدف.** تنها اشخاص و خدماتی که نیاز دارند به پایگاه داده برسند و زیان سوءاستفاده از یک حساب محدود بماند.

**کاربرد** برای هر پروژه‌ای که معلومات را در پایگاه داده، فهرست جستجو، cache یا خدمت مدیریت‌شدهٔ معلومات ذخیره می‌کند. اگر پروژه چنین وظیفه‌ای ندارد، کنترول را با شواهد `not_applicable` ثبت کنید.

**قوانین برای همهٔ کنترول‌ها**

- محافظت مناسب پایگاه دادهٔ موجود را استفاده کنید. هیچ پایگاه داده یا قابلیت خاص امنیت سطح ردیف الزامی نیست.
- تنها در پایگاه دادهٔ محلی یا آزمایشی تأییدشده و با معلومات ساختگی آزمایش کنید. در جریان بررسی بدون تأیید جداگانه هرگز به پایگاه دادهٔ محیط اصلی وصل نشوید.
- هرگز آدرس اتصال، رمز یا ثبت واقعی را در گزارش ننویسید.
- قوانین صلاحیت مربوط به [SEC-003](SEC-003-authorization.md)، امنیت پرس‌وجو مربوط به [SEC-007](SEC-007-input-injection.md) و اسرار مربوط به [SEC-009](SEC-009-secrets.md) است. قوانین نسخهٔ پشتیبان و بازیابی در [SEC-017](SEC-017-backup-recovery.md) است.

**استثناها.** غیرفعال‌کردن محافظتی که سطح پایهٔ آن Critical است به [استثنای دو نفره](../workflows/finding-approval.md) نیاز دارد.

**گزارش.** [بررسی امنیتی](../workflows/security-audit.md) و [نمره‌دهی شدت خطر](../guides/severity-scoring.md) را رعایت کنید. منابع در [نقشهٔ منابع](../references/source-map.md) هستند.

## Controls / کنترول‌ها

### SEC-006-001 — Least-privilege database accounts / حساب‌های پایگاه داده با کمترین صلاحیت

**Baseline / سطح پایه:** High (approved / تأییدشده) — one misused account should not control everything. / سوءاستفاده از یک حساب نباید کنترول همه‌چیز را بدهد.

#### English

- **Requirement:** Each application, service and person must use a separate database account with only the permissions its work needs. The running application must not use an owner or administrator account.
- **Applies when:** The project connects to a database.
- **Audit:** List the accounts, who uses each one and what it may do. Look for shared accounts, an application that can change the structure or manage users, and access to unrelated databases.
- **Project settings:** Accounts and their purpose, permitted tables and operations, and who approves a change.
- **Implementation:** Use separate accounts for the running application, structure changes, reports, backups and administration. Start with no permissions and add only what is needed. Remove default public permissions and unused accounts. Keep the permissions in reviewed code or scripts.
- **Tests:**
  - `P1` The application completes its normal work with its own account.
  - `N1` The application account cannot create, change or delete tables or accounts.
  - `N2` A reporting account cannot change data or read data outside its approved list.
  - `N3` One service's account cannot reach another service's private data.

#### دری

- **نیازمندی:** هر برنامه، خدمت و شخص باید حساب جداگانهٔ پایگاه داده با تنها صلاحیت لازم کار خود داشته باشد. برنامهٔ در حال اجرا نباید از حساب مالک یا مدیر استفاده کند.
- **زمان کاربرد:** زمانی که پروژه به پایگاه داده وصل می‌شود.
- **بررسی:** حساب‌ها، استفاده‌کننده و صلاحیت هر کدام را فهرست کنید. حساب مشترک، برنامه‌ای که ساختار را تغییر یا کاربران را مدیریت کرده می‌تواند، و دسترسی به پایگاه دادهٔ نامرتبط را جستجو کنید.
- **تنظیمات پروژه:** حساب‌ها و هدف آن‌ها، جدول‌ها و عملیات مجاز، و شخص تأییدکنندهٔ تغییر.
- **تطبیق:** برای برنامهٔ در حال اجرا، تغییر ساختار، گزارش، نسخهٔ پشتیبان و مدیریت حساب‌های جدا داشته باشید. از هیچ صلاحیت آغاز کنید و تنها موارد لازم را بیفزایید. صلاحیت عمومی پیش‌فرض و حساب بی‌استفاده را حذف کنید. صلاحیت‌ها را در کد یا اسکریپت مرورشده نگه دارید.
- **آزمایش‌ها:**
  - `P1` برنامه کار عادی خود را با حساب خودش تکمیل می‌کند.
  - `N1` حساب برنامه نمی‌تواند جدول یا حساب بسازد، تغییر دهد یا حذف کند.
  - `N2` حساب گزارش نمی‌تواند معلومات را تغییر دهد یا خارج از فهرست تأییدشده بخواند.
  - `N3` حساب یک خدمت به معلومات خصوصی خدمت دیگر نمی‌رسد.

### SEC-006-002 — No public database exposure / نبود دسترسی عمومی به پایگاه داده

**Baseline / سطح پایه:** Critical (approved / تأییدشده) — an exposed database can be copied or erased directly. / پایگاه دادهٔ باز مستقیماً قابل کاپی یا حذف است.

#### English

- **Requirement:** A database and its management tools must not be reachable from the public internet. Only approved services and administrator paths may connect, and every connection must require authentication.
- **Applies when:** The project runs or configures a database, cache, search service or its management page.
- **Audit:** Read network rules, container ports, cloud settings and database settings in the code. Look for addresses open to everyone, published ports, missing passwords and public management pages. Do not scan the live system.
- **Project settings:** Approved sources, administrator path, and environments covered. A managed service that has only a public address needs an approved list of sources and strong sign-in.
- **Implementation:** Place the database on a private network and refuse all sources by default. Allow only named services. Reach it for administration through an approved protected path. Turn on authentication even inside the private network, and remove default accounts. Give development databases the same rule, or bind them to the local computer only.
- **Tests:**
  - `P1` The approved service connects in the test environment.
  - `N1` A connection from an unapproved network source is refused.
  - `N2` A connection without valid credentials is refused, including on caches and search services.
  - `N3` A configuration that opens the database to all addresses fails an automated check.

#### دری

- **نیازمندی:** پایگاه داده و ابزار مدیریت آن نباید از انترنت عمومی قابل دسترس باشد. تنها خدمات و مسیرهای مدیریتی تأییدشده وصل شده می‌توانند و هر اتصال باید احراز هویت بخواهد.
- **زمان کاربرد:** زمانی که پروژه پایگاه داده، cache، خدمت جستجو یا صفحهٔ مدیریت آن را اجرا یا تنظیم می‌کند.
- **بررسی:** قوانین شبکه، پورت‌های container، تنظیمات ابری و تنظیمات پایگاه داده را در کد بخوانید. آدرس باز برای همه، پورت نشرشده، نبود رمز و صفحهٔ مدیریت عمومی را جستجو کنید. سیستم زنده را اسکن نکنید.
- **تنظیمات پروژه:** منابع تأییدشده، مسیر مدیر، و محیط‌های تحت پوشش. خدمت مدیریت‌شده‌ای که تنها آدرس عمومی دارد به فهرست تأییدشدهٔ منابع و ورود قوی نیاز دارد.
- **تطبیق:** پایگاه داده را در شبکهٔ خصوصی بگذارید و همهٔ منابع را به‌طور پیش‌فرض رد کنید. تنها خدمات نام‌برده را اجازه دهید. برای مدیریت از مسیر محافظت‌شدهٔ تأییدشده استفاده کنید. احراز هویت را حتی در شبکهٔ خصوصی فعال و حساب‌های پیش‌فرض را حذف کنید. همین قانون را برای پایگاه دادهٔ توسعه تطبیق کنید یا آن را تنها به کمپیوتر محلی محدود کنید.
- **آزمایش‌ها:**
  - `P1` خدمت تأییدشده در محیط آزمایشی وصل می‌شود.
  - `N1` اتصال از منبع شبکهٔ تأییدنشده رد می‌شود.
  - `N2` اتصال بدون اعتبارنامهٔ معتبر رد می‌شود، به‌شمول cache و خدمت جستجو.
  - `N3` تنظیماتی که پایگاه داده را برای همهٔ آدرس‌ها باز می‌کند در بررسی خودکار ناکام می‌شود.

### SEC-006-003 — Encrypted, verified connections / اتصال رمزگذاری‌شده و تأییدشده

**Baseline / سطح پایه:** High (approved / تأییدشده) — data and passwords could be read or changed on the way. / معلومات و رمز ممکن است در مسیر خوانده یا تغییر داده شود.

#### English

- **Requirement:** Connections to a database over a network must be encrypted, and the client must verify that it reached the right server.
- **Applies when:** The database is on another machine or managed service. A connection that never leaves the same machine may be recorded as not applicable.
- **Audit:** Check the connection settings of every service, job, script and administration tool. Look for encryption that is optional and for certificate or name checks that are turned off.
- **Project settings:** Trusted certificate authority, required protocol version, certificate renewal, and any approved local exception.
- **Implementation:** Require encryption on the server and in each client. Verify the certificate and the server name. Do not fall back to an unencrypted connection after a failure. Follow SEC-010-002 and SEC-010-003.
- **Tests:**
  - `P1` A client that trusts the test certificate connects.
  - `N1` The server refuses an unencrypted network connection.
  - `N2` The client refuses an untrusted, expired or wrong-name certificate.
  - `N3` A failed secure connection does not fall back to an unencrypted one.

#### دری

- **نیازمندی:** اتصال شبکه‌ای به پایگاه داده باید رمزگذاری شود و برنامه باید تأیید کند که به سرور درست رسیده است.
- **زمان کاربرد:** زمانی که پایگاه داده در دستگاه دیگر یا خدمت مدیریت‌شده است. اتصالی که هرگز از همان دستگاه بیرون نمی‌رود می‌تواند غیرقابل تطبیق ثبت شود.
- **بررسی:** تنظیمات اتصال هر خدمت، کار، اسکریپت و ابزار مدیریت را ببینید. رمزگذاری اختیاری و بررسی خاموش‌شدهٔ تصدیق‌نامه یا نام را جستجو کنید.
- **تنظیمات پروژه:** مرجع قابل اعتماد تصدیق‌نامه، نسخهٔ لازم پروتوکول، تجدید تصدیق‌نامه، و استثنای محلی تأییدشده.
- **تطبیق:** رمزگذاری را در سرور و هر برنامه الزامی کنید. تصدیق‌نامه و نام سرور را بررسی کنید. پس از ناکامی به اتصال رمزگذاری‌نشده برنگردید. SEC-010-002 و SEC-010-003 را رعایت کنید.
- **آزمایش‌ها:**
  - `P1` برنامه‌ای که به تصدیق‌نامهٔ آزمایشی اعتماد دارد وصل می‌شود.
  - `N1` سرور اتصال شبکه‌ای رمزگذاری‌نشده را رد می‌کند.
  - `N2` برنامه تصدیق‌نامهٔ غیرقابل اعتماد، منقضی یا با نام نادرست را رد می‌کند.
  - `N3` اتصال امن ناکام به اتصال رمزگذاری‌نشده برنمی‌گردد.

### SEC-006-004 — Database credential handling / مدیریت اعتبارنامهٔ پایگاه داده

**Baseline / سطح پایه:** High (approved / تأییدشده) — a leaked database password opens all of its data. / افشای رمز پایگاه داده همهٔ معلومات آن را باز می‌کند.

#### English

- **Requirement:** Database credentials must follow SEC-009, be different for each service and environment, and be replaceable without a long outage.
- **Applies when:** The project signs in to a database.
- **Audit:** Find where each credential comes from without printing its value. Check code, scripts, containers, migration tools, shared notes in the project and error messages. Compare environments by reference name, not by value.
- **Project settings:** Storage place, owner, replacement period, and support for short-lived credentials.
- **Implementation:** Load credentials from the approved secret store when the service starts. Prefer platform identity or short-lived credentials where supported. Hide connection strings in errors. For replacement, create the new credential, move each service, then cancel the old one and confirm that it fails.
- **Tests:**
  - `P1` The service connects with a credential from the approved store.
  - `P2` A planned replacement works without breaking the approved uptime.
  - `N1` A missing credential stops the service; no default is used.
  - `N2` The old credential is refused after replacement.
  - `N3` A connection error does not show the password or full connection string.

#### دری

- **نیازمندی:** اعتبارنامهٔ پایگاه داده باید SEC-009 را رعایت کند، برای هر خدمت و محیط متفاوت باشد و بدون توقف طولانی قابل تعویض باشد.
- **زمان کاربرد:** زمانی که پروژه وارد پایگاه داده می‌شود.
- **بررسی:** منبع هر اعتبارنامه را بدون چاپ مقدار آن پیدا کنید. کد، اسکریپت، container، ابزار تغییر ساختار، یادداشت‌های پروژه و پیام خطا را ببینید. محیط‌ها را با نام مرجع مقایسه کنید، نه با مقدار.
- **تنظیمات پروژه:** محل ذخیره، مالک، فاصلهٔ تعویض، و پشتیبانی از اعتبارنامهٔ کوتاه‌مدت.
- **تطبیق:** اعتبارنامه را هنگام آغاز خدمت از محل تأییدشدهٔ اسرار بگیرید. در صورت امکان هویت پلتفرم یا اعتبارنامهٔ کوتاه‌مدت را ترجیح دهید. آدرس اتصال را در خطا پنهان کنید. برای تعویض، اعتبارنامهٔ جدید بسازید، هر خدمت را انتقال دهید، سپس قبلی را باطل کنید و ناکامی آن را تأیید کنید.
- **آزمایش‌ها:**
  - `P1` خدمت با اعتبارنامهٔ محل تأییدشده وصل می‌شود.
  - `P2` تعویض برنامه‌ریزی‌شده بدون نقض زمان فعالیت تأییدشده کار می‌کند.
  - `N1` نبود اعتبارنامه خدمت را متوقف می‌کند و مقدار پیش‌فرض استفاده نمی‌شود.
  - `N2` اعتبارنامهٔ قبلی پس از تعویض رد می‌شود.
  - `N3` خطای اتصال رمز یا آدرس کامل اتصال را نشان نمی‌دهد.

### SEC-006-005 — Ownership and tenant limits in the data layer / مرز مالکیت و مشتری در لایهٔ معلومات

**Baseline / سطح پایه:** High (approved / تأییدشده) — one forgotten filter can reveal another person's records. / یک فیلتر فراموش‌شده می‌تواند ثبت شخص دیگر را آشکار کند.

#### English

- **Requirement:** The data layer must apply the ownership and customer limits of SEC-003 to every query, so that safety does not depend on each developer remembering a filter.
- **Applies when:** The database holds data for more than one user or customer.
- **Audit:** List queries that read or change private data, including joins, counts, reports, search indexes and caches. Look for queries without the user or customer, and for code that goes around the shared layer.
- **Project settings:** Tables with private data, the owner or customer field for each, and approved queries that cross customers.
- **Implementation:** Put the filter in one shared layer that takes the user and customer from the verified session. Make a missing user or customer an error, never "all records". Where the database supports it, consider row-level rules as a second barrier, and check that owner accounts do not skip them. Clear per-user settings when a pooled connection is reused. Use keys and constraints that keep child records with the same customer.
- **Tests:**
  - `P1` A user reads and changes their own records.
  - `N1` The access test refuses records of another user and another customer.
  - `N2` A query without a user or customer fails instead of returning everything.
  - `N3` A reused connection does not keep the previous user's access.
  - `N4` A child record cannot be linked to another customer's parent record.

#### دری

- **نیازمندی:** لایهٔ معلومات باید مرز مالکیت و مشتری SEC-003 را در هر پرس‌وجو تطبیق کند تا امنیت به یادآوری فیلتر توسط هر توسعه‌دهنده وابسته نباشد.
- **زمان کاربرد:** زمانی که پایگاه داده معلومات بیش از یک کاربر یا مشتری را دارد.
- **بررسی:** پرس‌وجوهایی را که معلومات خصوصی را می‌خوانند یا تغییر می‌دهند فهرست کنید، به‌شمول join، شمارش، گزارش، فهرست جستجو و cache. پرس‌وجوی بدون کاربر یا مشتری و کدی را که از کنار لایهٔ مشترک می‌گذرد پیدا کنید.
- **تنظیمات پروژه:** جدول‌های دارای معلومات خصوصی، فیلد مالک یا مشتری هر کدام، و پرس‌وجوهای تأییدشده برای چند مشتری.
- **تطبیق:** فیلتر را در یک لایهٔ مشترک بگذارید که کاربر و مشتری را از نشست تأییدشده می‌گیرد. نبود کاربر یا مشتری باید خطا باشد، نه «همهٔ ثبت‌ها». اگر پایگاه داده امکان دارد، قوانین سطح ردیف را به‌عنوان مانع دوم در نظر بگیرید و ببینید که حساب مالک از آن نمی‌گذرد. هنگام استفادهٔ دوباره از اتصال مشترک، تنظیمات کاربر قبلی را پاک کنید. با کلید و محدودیت، ثبت فرزند را در همان مشتری نگه دارید.
- **آزمایش‌ها:**
  - `P1` کاربر ثبت‌های خود را می‌خواند و تغییر می‌دهد.
  - `N1` در آزمایش دسترسی، ثبت کاربر دیگر و مشتری دیگر رد می‌شود.
  - `N2` پرس‌وجوی بدون کاربر یا مشتری ناکام می‌شود و همه‌چیز را برنمی‌گرداند.
  - `N3` اتصال دوباره‌استفاده‌شده دسترسی کاربر قبلی را نگه نمی‌دارد.
  - `N4` ثبت فرزند به ثبت والد مشتری دیگر وصل نمی‌شود.

### SEC-006-006 — Safe stored procedures and reporting queries / روال‌های ذخیره‌شده و پرس‌وجوهای گزارش مصون

**Baseline / سطح پایه:** High (approved / تأییدشده) — code inside the database can skip the application's checks. / کد داخل پایگاه داده می‌تواند از بررسی‌های برنامه بگذرد.

#### English

- **Requirement:** Stored procedures, triggers, views and reporting queries must use safe parameters, run with the least permission and respect the same user limits as the application.
- **Applies when:** The project uses code inside the database, custom reports or a query tool.
- **Audit:** Read each procedure and report. Look for text joined into a query, code that runs with its owner's higher permission, and reports where a user can type any query, column or filter.
- **Project settings:** Approved procedures and reports, who may run each one, and time and result limits.
- **Implementation:** Pass values as parameters, following SEC-007-003. Choose table, column and sorting names only from a fixed list. Run with the caller's permission where possible. If higher permission is needed, make the procedure small, check the caller inside it and fix its search path. Give reporting tools a read-only account with limits on time and results.
- **Tests:**
  - `P1` Approved procedures and reports return correct results.
  - `N1` Special characters in a report value stay data and do not change the query.
  - `N2` A column or sorting name outside the list is refused.
  - `N3` A user without permission cannot run a high-permission procedure.
  - `N4` A report cannot return another customer's records.

#### دری

- **نیازمندی:** روال ذخیره‌شده، trigger، view و پرس‌وجوی گزارش باید پارامتر مصون داشته باشد، با کمترین صلاحیت اجرا شود و همان مرزهای کاربر در برنامه را رعایت کند.
- **زمان کاربرد:** زمانی که پروژه کد داخل پایگاه داده، گزارش سفارشی یا ابزار پرس‌وجو دارد.
- **بررسی:** هر روال و گزارش را بخوانید. متنی را که در پرس‌وجو وصل می‌شود، کدی را که با صلاحیت بالاتر مالک اجرا می‌شود، و گزارشی را که کاربر هر پرس‌وجو، ستون یا فیلتر را در آن نوشته می‌تواند جستجو کنید.
- **تنظیمات پروژه:** روال‌ها و گزارش‌های تأییدشده، اشخاص مجاز برای اجرای هر کدام، و حد زمان و نتیجه.
- **تطبیق:** مقدارها را مطابق SEC-007-003 به‌صورت پارامتر بفرستید. نام جدول، ستون و ترتیب را تنها از فهرست ثابت انتخاب کنید. در صورت امکان با صلاحیت فراخوان اجرا کنید. اگر صلاحیت بالاتر لازم است، روال را کوچک بسازید، فراخوان را در داخل آن بررسی و مسیر جستجوی آن را ثابت کنید. به ابزار گزارش حساب تنها‌خواندنی با حد زمان و نتیجه بدهید.
- **آزمایش‌ها:**
  - `P1` روال و گزارش تأییدشده نتیجهٔ درست می‌دهد.
  - `N1` نویسهٔ خاص در مقدار گزارش معلومات می‌ماند و پرس‌وجو را تغییر نمی‌دهد.
  - `N2` نام ستون یا ترتیب خارج از فهرست رد می‌شود.
  - `N3` کاربر بدون صلاحیت نمی‌تواند روال دارای صلاحیت بالا را اجرا کند.
  - `N4` گزارش ثبت مشتری دیگر را برنمی‌گرداند.

### SEC-006-007 — Safe schema changes and rollback / تغییر ساختار و بازگشت مصون

**Baseline / سطح پایه:** Medium (approved / تأییدشده) — a bad change can lose data or remove a protection. / تغییر نادرست می‌تواند معلومات را از بین ببرد یا محافظت را حذف کند.

#### English

- **Requirement:** Every change to the database structure must be reviewed, tested on synthetic data and have a tested way back or a written recovery plan.
- **Applies when:** The project changes its database structure.
- **Audit:** Read the change files. Look for deleted columns or tables, removed constraints or access rules, long locks, new public permissions and changes made by hand. Check that old and new application versions can both work during the change.
- **Project settings:** Reviewer, backup needed before a change, allowed time, and who runs it. Running it in production always needs separate approval.

#### دری

- **نیازمندی:** هر تغییر ساختار پایگاه داده باید مرور شود، با معلومات ساختگی آزمایش شود و راه بازگشت آزمایش‌شده یا پلان نوشتهٔ بازیابی داشته باشد.
- **زمان کاربرد:** زمانی که پروژه ساختار پایگاه دادهٔ خود را تغییر می‌دهد.
- **بررسی:** فایل‌های تغییر را بخوانید. حذف ستون یا جدول، حذف محدودیت یا قانون دسترسی، قفل طولانی، صلاحیت عمومی جدید و تغییر دستی را جستجو کنید. ببینید که نسخهٔ قدیمی و جدید برنامه هر دو در جریان تغییر کار کرده می‌توانند.
- **تنظیمات پروژه:** شخص مرورکننده، نسخهٔ پشتیبان لازم پیش از تغییر، زمان مجاز، و شخص اجراکننده. اجرای آن در محیط اصلی همیشه به تأیید جداگانه نیاز دارد.

### SEC-006-008 — Administrator access and audit / دسترسی مدیر و ثبت آن

**Baseline / سطح پایه:** High (approved / تأییدشده) — administrators can read or erase everything. / مدیر می‌تواند همه‌چیز را بخواند یا حذف کند.

#### English

- **Requirement:** Direct administrator access to a database must be personal, limited in time, protected with MFA and recorded where the administrator cannot change the record.
- **Applies when:** People can connect directly to a database or its management service.
- **Audit:** List people and shared accounts with direct access. Check MFA, how access is requested and ended, and what is recorded. Confirm that records do not contain passwords or full private data.
- **Project settings:** Approved people, reason and length of access, actions recorded, retention, and alert recipient.
- **Implementation:** Give each person their own account. Grant high access only for an approved task and end it automatically. Make read-only the normal choice. Record sign-in, permission changes, large exports and structure changes in a separate protected place. Keep an emergency account sealed, alert when it is used and review each use.
- **Tests:**
  - `P1` An approved person gets access for the approved time, and the action is recorded.
  - `N1` Access without MFA is refused.
  - `N2` Access stops when the approved time ends or the person leaves.
  - `N3` The administrator's own account cannot change or erase the record.

#### دری

- **نیازمندی:** دسترسی مستقیم مدیر به پایگاه داده باید شخصی، دارای زمان محدود، محافظت‌شده با MFA و در محلی ثبت شود که مدیر آن را تغییر داده نتواند.
- **زمان کاربرد:** زمانی که اشخاص مستقیماً به پایگاه داده یا خدمت مدیریت آن وصل شده می‌توانند.
- **بررسی:** اشخاص و حساب‌های مشترک دارای دسترسی مستقیم را فهرست کنید. MFA، روش درخواست و پایان دسترسی، و موارد ثبت‌شده را ببینید. تأیید کنید که ثبت‌ها رمز یا معلومات کامل خصوصی ندارند.
- **تنظیمات پروژه:** اشخاص تأییدشده، دلیل و مدت دسترسی، عملیات قابل ثبت، مدت نگهداری، و گیرندهٔ هشدار.
- **تطبیق:** به هر شخص حساب خودش را بدهید. صلاحیت بالا را تنها برای کار تأییدشده بدهید و خودکار پایان دهید. حالت عادی باید تنها‌خواندنی باشد. ورود، تغییر صلاحیت، خروجی بزرگ و تغییر ساختار را در محل جداگانهٔ محافظت‌شده ثبت کنید. حساب اضطراری را مهر‌شده نگه دارید، هنگام استفاده هشدار بدهید و هر استفاده را مرور کنید.
- **آزمایش‌ها:**
  - `P1` شخص تأییدشده برای مدت مجاز دسترسی می‌گیرد و عمل ثبت می‌شود.
  - `N1` دسترسی بدون MFA رد می‌شود.
  - `N2` دسترسی با پایان زمان یا خروج شخص قطع می‌شود.
  - `N3` حساب خود مدیر نمی‌تواند ثبت را تغییر دهد یا پاک کند.

### SEC-006-009 — Production data outside production / معلومات اصلی در خارج از محیط اصلی

**Baseline / سطح پایه:** High (approved / تأییدشده) — test systems usually have weaker protection. / سیستم‌های آزمایشی معمولاً محافظت ضعیف‌تر دارند.

#### English

- **Requirement:** Production data must not be used in development, testing, demos or AI tools. If synthetic data cannot do the job, a separately approved, reduced and masked copy may be used.
- **Applies when:** The project has production data and any other environment.
- **Audit:** Check seed files, fixtures, test databases, scripts that copy data and shared dumps. Report the location and kind of any suspected real data, never the data itself.
- **Project settings:** Approved source of synthetic data, who approves an exception, masking method, and deletion date.
- **Implementation:** Generate synthetic data with the shape the tests need. Separate the credentials and networks of each environment. For an approved copy, take only the needed fields, mask them before the data leaves production, test that people cannot be recognized again, protect the copy like production and delete it on time.
- **Tests:**
  - `P1` Tests run fully on synthetic data.
  - `N1` Non-production credentials cannot connect to the production database; check the configuration and permissions without attempting a live connection.
  - `N2` A copy script refuses a target or field that is not approved.
  - `N3` A masked synthetic sample contains no original name, contact, secret or identifier.

#### دری

- **نیازمندی:** معلومات محیط اصلی نباید در توسعه، آزمایش، نمایش یا ابزار هوش مصنوعی استفاده شود. اگر معلومات ساختگی کافی نیست، کاپی کم‌شده و پنهان‌شده با تأیید جداگانه استفاده شده می‌تواند.
- **زمان کاربرد:** زمانی که پروژه معلومات محیط اصلی و محیط دیگری دارد.
- **بررسی:** فایل‌های معلومات آغازین، نمونه‌ها، پایگاه دادهٔ آزمایشی، اسکریپت‌های کاپی و خروجی‌های مشترک را ببینید. محل و نوع معلومات واقعی احتمالی را گزارش دهید، نه خود معلومات را.
- **تنظیمات پروژه:** منبع تأییدشدهٔ معلومات ساختگی، شخص تأییدکنندهٔ استثنا، روش پنهان‌سازی، و تاریخ حذف.
- **تطبیق:** معلومات ساختگی با شکل لازم برای آزمایش بسازید. اعتبارنامه و شبکهٔ هر محیط را جدا کنید. برای کاپی تأییدشده، تنها فیلدهای لازم را بگیرید، پیش از خروج از محیط اصلی پنهان کنید، آزمایش کنید که اشخاص دوباره قابل شناسایی نباشند، کاپی را مانند محیط اصلی محافظت و به‌موقع حذف کنید.
- **آزمایش‌ها:**
  - `P1` آزمایش‌ها کاملاً با معلومات ساختگی اجرا می‌شوند.
  - `N1` اعتبارنامهٔ محیط دیگر به پایگاه دادهٔ اصلی وصل شده نمی‌تواند؛ این را از تنظیمات و صلاحیت‌ها و بدون اتصال زنده بررسی کنید.
  - `N2` اسکریپت کاپی مقصد یا فیلد تأییدنشده را رد می‌کند.
  - `N3` نمونهٔ ساختگی پنهان‌شده نام، تماس، راز یا شناسهٔ اصلی ندارد.

### SEC-006-010 — Access to exports and copies / دسترسی به خروجی‌ها و کاپی‌ها

**Baseline / سطح پایه:** High (approved / تأییدشده) — a copy holds the same data with fewer protections. / کاپی همان معلومات را با محافظت کمتر دارد.

#### English

- **Requirement:** Exports, dumps, replicas and snapshots must have an owner, limited access, protection equal to the original data and a deletion date.
- **Applies when:** The project creates any copy or export of its data.
- **Audit:** Find every export function, scheduled dump, replica, snapshot, spreadsheet and storage folder. Check who can create, open and share each one, and whether old copies are deleted.
- **Project settings:** Who may export, permitted fields and amount, storage place, link lifetime, and deletion period. Backup rules are in [SEC-017](SEC-017-backup-recovery.md).
- **Implementation:** Check permission when an export is requested, when it is created and when it is downloaded. Leave out secrets and unneeded fields. Store it privately, encrypt it as SEC-010 requires and use an expiring link. Record who exported what. Delete it automatically. Stop spreadsheet programs from treating a cell as a formula.
- **Tests:**
  - `P1` An approved person exports permitted data, and the event is recorded.
  - `N1` The access test refuses creating or downloading another person's export.
  - `N2` An expired link or deleted export cannot be opened.
  - `N3` Another customer's data and forbidden fields are missing from the file.
  - `N4` A value that begins like a formula opens as plain text.

#### دری

- **نیازمندی:** خروجی، dump، نسخهٔ همزاد و snapshot باید مالک، دسترسی محدود، محافظت برابر با معلومات اصلی و تاریخ حذف داشته باشد.
- **زمان کاربرد:** زمانی که پروژه از معلومات خود کاپی یا خروجی می‌سازد.
- **بررسی:** هر قابلیت خروجی، dump زمان‌بندی‌شده، نسخهٔ همزاد، snapshot، صفحهٔ گسترده و پوشهٔ ذخیره را پیدا کنید. ببینید چه کسی هر کدام را ساخته، باز کرده و شریک ساخته می‌تواند و آیا کاپی قدیمی حذف می‌شود.
- **تنظیمات پروژه:** اشخاص مجاز برای خروجی، فیلدها و مقدار مجاز، محل ذخیره، عمر لینک، و مهلت حذف. قوانین نسخهٔ پشتیبان در [SEC-017](SEC-017-backup-recovery.md) است.
- **تطبیق:** صلاحیت را هنگام درخواست، ساخت و دانلود خروجی بررسی کنید. اسرار و فیلدهای غیرضروری را شامل نکنید. آن را خصوصی ذخیره، مطابق SEC-010 رمزگذاری و با لینک دارای انقضا ارائه کنید. ثبت کنید چه کسی چه چیزی را خارج کرد. آن را خودکار حذف کنید. نگذارید برنامهٔ صفحهٔ گسترده خانه را فورمول بشمارد.
- **آزمایش‌ها:**
  - `P1` شخص تأییدشده معلومات مجاز را خارج می‌کند و رویداد ثبت می‌شود.
  - `N1` در آزمایش دسترسی، ساخت یا دانلود خروجی شخص دیگر رد می‌شود.
  - `N2` لینک منقضی یا خروجی حذف‌شده باز نمی‌شود.
  - `N3` معلومات مشتری دیگر و فیلد ممنوع در فایل نیست.
  - `N4` مقداری که مانند فورمول آغاز می‌شود به‌صورت متن ساده باز می‌شود.
