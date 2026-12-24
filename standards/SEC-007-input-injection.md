# SEC-007 — Input Validation & Injection Prevention / بررسی ورودی و جلوگیری از تزریق

**Version / نسخه:** 0.9.4-draft · **Status / وضعیت:** approved, baselines approved / تأییدشده، سطوح پایه تأییدشده

## Overview / معرفی

### English

**Purpose.** Keep outside input as data. It must never become a query, command, script, path or object that the system runs or trusts.

**Applies to** any project that receives data from people, files, other systems, queues or stored records. Mark a control `not_applicable`, with evidence, when the project has no such function.

**Rules for every control**

- Checking in the browser or app helps the user but never replaces the server's check.
- No single filter is safe for every use. Protect the data at the place where it is used, such as a query, page or command.
- Data already in the database can still be dangerous. Treat it as untrusted when it first came from outside.
- Test with harmless synthetic values, such as a quote mark or a marker word. Never use a destructive value or test a live system.
- API request structure is covered in [SEC-005](SEC-005-api.md), uploads in [SEC-008](SEC-008-file-upload.md) and sizes in [SEC-001](SEC-001-rate-limiting.md).

**Exceptions.** Turning off a protection whose baseline is Critical needs the [two-person exception](../workflows/finding-approval.md).

**Reporting.** Follow [Security audit](../workflows/security-audit.md) and [Severity scoring](../guides/severity-scoring.md). Sources are in the [source map](../references/source-map.md).

### دری

**هدف.** ورودی بیرونی باید معلومات بماند و هرگز به پرس‌وجو، دستور، اسکریپت، مسیر یا شیئی که سیستم اجرا یا اعتماد می‌کند تبدیل نشود.

**کاربرد** برای هر پروژه‌ای که از اشخاص، فایل، سیستم دیگر، صف یا ثبت ذخیره‌شده معلومات می‌گیرد. اگر پروژه چنین وظیفه‌ای ندارد، کنترول را با شواهد `not_applicable` ثبت کنید.

**قوانین برای همهٔ کنترول‌ها**

- بررسی در مرورگر یا برنامه به کاربر کمک می‌کند، اما هرگز جای بررسی سرور را نمی‌گیرد.
- هیچ فیلتر واحدی برای همهٔ استفاده‌ها مصون نیست. معلومات را در محل استفاده، مانند پرس‌وجو، صفحه یا دستور، محافظت کنید.
- معلومات موجود در پایگاه داده هم می‌تواند خطرناک باشد. اگر در اصل از بیرون آمده، آن را غیرقابل اعتماد بشمارید.
- با مقدار ساختگی بی‌ضرر، مانند علامت نقل‌قول یا یک کلمهٔ نشانه، آزمایش کنید. هرگز مقدار مخرب استفاده نکنید و سیستم زنده را آزمایش نکنید.
- ساختار درخواست API در [SEC-005](SEC-005-api.md)، بارگذاری در [SEC-008](SEC-008-file-upload.md) و اندازه در [SEC-001](SEC-001-rate-limiting.md) است.

**استثناها.** غیرفعال‌کردن محافظتی که سطح پایهٔ آن Critical است به [استثنای دو نفره](../workflows/finding-approval.md) نیاز دارد.

**گزارش.** [بررسی امنیتی](../workflows/security-audit.md) و [نمره‌دهی شدت خطر](../guides/severity-scoring.md) را رعایت کنید. منابع در [نقشهٔ منابع](../references/source-map.md) هستند.

## Controls / کنترول‌ها

### SEC-007-001 — Server-side validation at every trust boundary / بررسی سمت سرور در هر مرز اعتماد

**Baseline / سطح پایه:** High (approved / تأییدشده) — unchecked input is the start of most injection problems. / ورودی بررسی‌نشده آغاز بیشتر مشکلات تزریق است.

#### English

- **Requirement:** The server must check the type, length, format, range and allowed values of all outside data before using it, wherever that data enters.
- **Applies when:** The project receives any outside data.
- **Audit:** Use the report's input list. Include headers, cookies, file names, queue messages, imports, webhook data, settings changed by users and answers from other systems. Look for checks that exist only in the interface.
- **Project settings:** Allowed values and limits for each input, and rules for names, addresses and free text.
- **Implementation:** Prefer a list of what is allowed over a list of what is forbidden. Check early with a maintained library and pass on the checked value, not the original. Allow normal names and languages in free text; do not remove characters blindly. Keep the pattern checks simple so that a long value cannot freeze the server.
- **Tests:**
  - `P1` Valid values, including Dari text and names with apostrophes, are accepted.
  - `N1` A wrong type, length, format or range is refused when sent directly to the server.
  - `N2` The same rule applies to imports, queue messages and other entry points.
  - `N3` A very long or repeated value does not make a pattern check exceed its time limit.

#### دری

- **نیازمندی:** سرور باید نوع، طول، شکل، محدوده و مقدارهای مجاز همهٔ معلومات بیرونی را پیش از استفاده، در هر محل ورود، بررسی کند.
- **زمان کاربرد:** زمانی که پروژه معلومات بیرونی می‌گیرد.
- **بررسی:** از فهرست ورودی‌های گزارش استفاده کنید. header، کوکی، نام فایل، پیام صف، واردکردن، معلومات webhook، تنظیمات تغییرداده‌شده توسط کاربر و پاسخ سیستم دیگر را شامل کنید. بررسی‌هایی را که تنها در رابط کاربری هستند پیدا کنید.
- **تنظیمات پروژه:** مقدار مجاز و حد هر ورودی، و قوانین نام، آدرس و متن آزاد.
- **تطبیق:** فهرست موارد مجاز را بر فهرست موارد ممنوع ترجیح دهید. زود و با کتابخانهٔ نگهداری‌شده بررسی کنید و مقدار بررسی‌شده را انتقال دهید، نه مقدار اصلی را. نام‌ها و زبان‌های عادی را در متن آزاد بپذیرید و نویسه‌ها را کورکورانه حذف نکنید. الگوی بررسی را ساده نگه دارید تا مقدار طولانی سرور را متوقف نکند.
- **آزمایش‌ها:**
  - `P1` مقدار معتبر، به‌شمول متن دری و نام دارای آپاستروف، پذیرفته می‌شود.
  - `N1` نوع، طول، شکل یا محدودهٔ نادرست هنگام ارسال مستقیم به سرور رد می‌شود.
  - `N2` همین قانون در واردکردن، پیام صف و محل‌های دیگر ورود تطبیق می‌شود.
  - `N3` مقدار بسیار طولانی یا تکراری، بررسی الگو را از حد زمان بیرون نمی‌برد.

### SEC-007-002 — Normalization before validation / یکسان‌سازی پیش از بررسی

**Baseline / سطح پایه:** Medium (approved / تأییدشده) — the same value written in another way could avoid a check. / شکل دیگر نوشتن همان مقدار می‌تواند بررسی را دور بزند.

#### English

- **Requirement:** Data must be decoded and brought to one standard form once, before it is checked. The checked form must be the one that is used.
- **Applies when:** The project compares or checks names, addresses, paths, emails, codes or other text.
- **Audit:** Follow a value from arrival to use. Look for decoding after the check, decoding twice, different handling in two services, and Persian or Arabic digits and look-alike letters where they matter.
- **Project settings:** Standard form for each important field, and whether capital letters or digit styles matter. Never change a password this way.

#### دری

- **نیازمندی:** معلومات باید یک بار و پیش از بررسی رمزگشایی و به یک شکل معیاری تبدیل شود. همان شکل بررسی‌شده باید استفاده شود.
- **زمان کاربرد:** زمانی که پروژه نام، آدرس، مسیر، ایمیل، کد یا متن دیگری را مقایسه یا بررسی می‌کند.
- **بررسی:** یک مقدار را از ورود تا استفاده دنبال کنید. رمزگشایی پس از بررسی، رمزگشایی دوباره، رفتار متفاوت در دو خدمت، و رقم‌های فارسی یا عربی و حروف مشابه را در جاهای مهم جستجو کنید.
- **تنظیمات پروژه:** شکل معیاری هر فیلد مهم، و اهمیت حروف بزرگ یا نوع رقم. هرگز رمز عبور را به این روش تغییر ندهید.

### SEC-007-003 — SQL and NoSQL query safety / امنیت پرس‌وجوی SQL و NoSQL

**Baseline / سطح پایه:** Critical (approved / تأییدشده) — injection can expose or erase the whole database. / تزریق می‌تواند تمام پایگاه داده را افشا یا حذف کند.

#### English

- **Requirement:** Queries must keep the command separate from the data by using parameters or an equally safe library feature. Outside data must never be joined into a SQL, NoSQL, search or directory query.
- **Applies when:** The project queries any database, search service or directory.
- **Audit:** Find every query, including raw queries inside a library, reports, migrations and search. Trace each joined value back to its source. For NoSQL, look for request objects passed directly into a query. Include values read back from the database.
- **Project settings:** Approved query library, and permitted names for sorting and filtering.
- **Implementation:** Use parameters for every value. For names that cannot be parameters, such as a column, choose from a fixed list in the code. For NoSQL, require simple types and refuse query operators from outside. Escape wildcard characters in text search. Use a low-permission account, as SEC-006-001 states. Add an automated check for joined queries.
- **Tests:**
  - `P1` Values with quotes, percent signs and Dari text are stored and found correctly.
  - `N1` A harmless quote-based test value does not change the query's result or cause a database error.
  - `N2` A NoSQL operator sent in place of a value is refused.
  - `N3` A sorting or column name outside the list is refused.
  - `N4` A stored test value stays data when a later query uses it.

#### دری

- **نیازمندی:** پرس‌وجو باید با پارامتر یا قابلیت به همان اندازه مصون کتابخانه، دستور را از معلومات جدا نگه دارد. معلومات بیرونی هرگز نباید در پرس‌وجوی SQL، NoSQL، جستجو یا directory وصل شود.
- **زمان کاربرد:** زمانی که پروژه از پایگاه داده، خدمت جستجو یا directory پرس‌وجو می‌کند.
- **بررسی:** هر پرس‌وجو را پیدا کنید، به‌شمول پرس‌وجوی خام داخل کتابخانه، گزارش، تغییر ساختار و جستجو. منشأ هر مقدار وصل‌شده را دنبال کنید. در NoSQL، شیء درخواستی را که مستقیم وارد پرس‌وجو می‌شود جستجو کنید. مقدار خوانده‌شده از پایگاه داده را هم شامل کنید.
- **تنظیمات پروژه:** کتابخانهٔ تأییدشدهٔ پرس‌وجو، و نام‌های مجاز برای ترتیب و فیلتر.
- **تطبیق:** برای هر مقدار از پارامتر استفاده کنید. برای نامی که پارامتر شده نمی‌تواند، مانند ستون، از فهرست ثابت داخل کد انتخاب کنید. در NoSQL نوع ساده بخواهید و عملگر پرس‌وجوی بیرونی را رد کنید. نویسه‌های wildcard را در جستجوی متن بی‌اثر کنید. مطابق SEC-006-001 از حساب کم‌صلاحیت استفاده کنید. بررسی خودکار برای پرس‌وجوی وصل‌شده بیفزایید.
- **آزمایش‌ها:**
  - `P1` مقدار دارای نقل‌قول، علامت فیصد و متن دری درست ذخیره و پیدا می‌شود.
  - `N1` مقدار آزمایشی بی‌ضرر دارای نقل‌قول نتیجهٔ پرس‌وجو را تغییر نمی‌دهد و خطای پایگاه داده ایجاد نمی‌کند.
  - `N2` عملگر NoSQL به‌جای مقدار رد می‌شود.
  - `N3` نام ترتیب یا ستون خارج از فهرست رد می‌شود.
  - `N4` مقدار آزمایشی ذخیره‌شده در پرس‌وجوی بعدی هم معلومات می‌ماند.

### SEC-007-004 — Command and code execution prevention / جلوگیری از اجرای دستور و کد

**Baseline / سطح پایه:** Critical (approved / تأییدشده) — it can give an attacker control of the server. / می‌تواند کنترول سرور را به مهاجم بدهد.

#### English

- **Requirement:** Outside data must never be run as code or as part of a system command. The project must use a safe library function instead of a command wherever one exists.
- **Applies when:** The project starts other programs, evaluates expressions, loads plugins or modules by name, or builds code.
- **Audit:** Search for command, evaluation, dynamic import and script functions, including in build scripts, media tools and scheduled jobs. Trace each argument. Check for outside values that begin with a dash and act as an option.
- **Project settings:** Approved programs and their options, and any approved feature that runs user code.
- **Implementation:** Replace the command with a library. If a program is needed, call it directly without a shell, give a fixed program path and pass each argument separately. Allow only listed options and mark where options end. Run it with a low-permission account, a time limit and no unneeded network. Do not evaluate text as code; use a small parser for formulas. A feature that runs user code needs its own approved isolated design.
- **Tests:**
  - `P1` The approved operation works with normal names, including spaces.
  - `N1` A harmless marker placed after a shell separator does not run.
  - `N2` A value that begins with a dash is not treated as an option.
  - `N3` A module, function or formula outside the approved list is refused.
  - `N4` The program stops at its time limit and cannot read files outside its work folder.

#### دری

- **نیازمندی:** معلومات بیرونی هرگز نباید به‌صورت کد یا بخشی از دستور سیستم اجرا شود. هر جا که تابع مصون کتابخانه وجود دارد، پروژه باید به‌جای دستور از آن استفاده کند.
- **زمان کاربرد:** زمانی که پروژه برنامهٔ دیگری را آغاز، عبارتی را ارزیابی، plugin یا ماژول را با نام بارگذاری یا کد تولید می‌کند.
- **بررسی:** تابع‌های دستور، ارزیابی، import پویا و اسکریپت را جستجو کنید، به‌شمول اسکریپت build، ابزار رسانه و کار زمان‌بندی‌شده. هر آرگومان را دنبال کنید. مقدار بیرونی را که با خط تیره آغاز می‌شود و مانند گزینه عمل می‌کند بررسی کنید.
- **تنظیمات پروژه:** برنامه‌های تأییدشده و گزینه‌های آن‌ها، و هر قابلیت تأییدشده‌ای که کد کاربر را اجرا می‌کند.
- **تطبیق:** دستور را با کتابخانه جایگزین کنید. اگر برنامه لازم است، آن را مستقیم و بدون shell فرا بخوانید، مسیر ثابت بدهید و هر آرگومان را جدا بفرستید. تنها گزینه‌های فهرست‌شده را اجازه دهید و پایان گزینه‌ها را مشخص کنید. با حساب کم‌صلاحیت، حد زمان و بدون شبکهٔ غیرضروری اجرا کنید. متن را به‌صورت کد ارزیابی نکنید؛ برای فورمول از parser کوچک استفاده کنید. قابلیتی که کد کاربر را اجرا می‌کند به طرح جداگانهٔ تأییدشده و جداشده نیاز دارد.
- **آزمایش‌ها:**
  - `P1` عمل تأییدشده با نام عادی، به‌شمول فاصله، کار می‌کند.
  - `N1` نشانهٔ بی‌ضرر پس از جداکنندهٔ shell اجرا نمی‌شود.
  - `N2` مقداری که با خط تیره آغاز می‌شود گزینه شمرده نمی‌شود.
  - `N3` ماژول، تابع یا فورمول خارج از فهرست تأییدشده رد می‌شود.
  - `N4` برنامه در حد زمان متوقف می‌شود و فایل خارج از پوشهٔ کار خود را خوانده نمی‌تواند.

### SEC-007-005 — Safe templates and output encoding / قالب مصون و رمزبندی خروجی

**Baseline / سطح پایه:** High (approved / تأییدشده) — attacker text could run in another user's browser or on the server. / متن مهاجم می‌تواند در مرورگر کاربر دیگر یا سرور اجرا شود.

#### English

- **Requirement:** Outside data must be encoded for the exact place where it appears: page text, attribute, script, style, address, email, spreadsheet or log. Users must never supply the template itself.
- **Applies when:** The project shows, sends or exports outside data.
- **Audit:** Find places that turn off automatic encoding, insert raw HTML, build script text or build a template from input. Include emails, PDFs, admin pages and error pages. Check stored data, not only direct input.
- **Project settings:** Pages that allow formatted text, allowed tags, and approved cleaning library.
- **Implementation:** Keep the template system's automatic encoding on. Pass data to scripts as safely encoded JSON. Allow only approved address types in links. For formatted text, clean it with a maintained library and a short list of allowed tags. Load templates only from project files and pass outside data as values. Remove line breaks from values used in headers and logs. Browser rules such as CSP are in [SEC-011](SEC-011-web-application.md).
- **Tests:**
  - `P1` Normal text, symbols and approved formatting display correctly.
  - `N1` A harmless script marker appears as text in every place it is shown, including admin pages and emails.
  - `N2` A template expression entered by a user is not calculated.
  - `N3` A link with a script address is refused or made harmless.
  - `N4` A line break in a value cannot create a new header or log entry.

#### دری

- **نیازمندی:** معلومات بیرونی باید برای همان محل نمایش رمزبندی شود: متن صفحه، attribute، اسکریپت، style، آدرس، ایمیل، صفحهٔ گسترده یا لاگ. کاربر هرگز نباید خود قالب را تعیین کند.
- **زمان کاربرد:** زمانی که پروژه معلومات بیرونی را نشان می‌دهد، می‌فرستد یا خارج می‌کند.
- **بررسی:** محل‌هایی را پیدا کنید که رمزبندی خودکار را خاموش می‌کنند، HTML خام می‌گذارند، متن اسکریپت می‌سازند یا از ورودی قالب می‌سازند. ایمیل، PDF، صفحهٔ مدیر و صفحهٔ خطا را شامل کنید. معلومات ذخیره‌شده را هم ببینید، نه تنها ورودی مستقیم.
- **تنظیمات پروژه:** صفحاتی که متن دارای قالب‌بندی می‌پذیرند، tagهای مجاز، و کتابخانهٔ پاک‌سازی تأییدشده.
- **تطبیق:** رمزبندی خودکار سیستم قالب را روشن نگه دارید. معلومات را به‌صورت JSON با رمزبندی مصون به اسکریپت بدهید. در لینک تنها نوع آدرس تأییدشده را اجازه دهید. متن قالب‌بندی‌شده را با کتابخانهٔ نگهداری‌شده و فهرست کوتاه tag مجاز پاک کنید. قالب را تنها از فایل پروژه بگیرید و معلومات بیرونی را به‌صورت مقدار بدهید. شکست سطر را از مقدار header و لاگ حذف کنید. قوانین مرورگر مانند CSP در [SEC-011](SEC-011-web-application.md) است.
- **آزمایش‌ها:**
  - `P1` متن عادی، نشانه‌ها و قالب‌بندی تأییدشده درست نمایش می‌یابد.
  - `N1` نشانهٔ بی‌ضرر اسکریپت در هر محل نمایش، به‌شمول صفحهٔ مدیر و ایمیل، به‌صورت متن دیده می‌شود.
  - `N2` عبارت قالب که کاربر وارد کرده محاسبه نمی‌شود.
  - `N3` لینک دارای آدرس اسکریپت رد یا بی‌ضرر می‌شود.
  - `N4` شکست سطر در مقدار، header یا ثبت لاگ جدید نمی‌سازد.

### SEC-007-006 — Safe file path handling / مدیریت مصون مسیر فایل

**Baseline / سطح پایه:** High (approved / تأییدشده) — a changed path could open or replace a private file. / مسیر تغییریافته می‌تواند فایل خصوصی را باز یا جایگزین کند.

#### English

- **Requirement:** Outside data must not choose a file path directly. The server must confirm that the final location is inside the approved folder before reading, writing or deleting.
- **Applies when:** The project opens, saves, includes or deletes files using a name, ID, address or archive entry from outside.
- **Audit:** Trace file operations to their input. Try harmless test names with parent folders, absolute paths, encoded separators, links and different capital letters. Include downloads, languages, themes and log viewers.
- **Project settings:** Approved folders, allowed file kinds, and how file IDs are mapped.
- **Implementation:** Use an ID that the server maps to a path. If a name is unavoidable, allow a small set of characters, work out the final real path and compare it with the approved folder as a path, not as plain text. Do not follow links that leave the folder, and avoid a gap between the check and the use. Limit the service account's file permissions too.
- **Tests:**
  - `P1` An approved file is opened by its ID.
  - `N1` Parent-folder and absolute paths are refused, including encoded forms.
  - `N2` A link inside the folder that points outside it is refused.
  - `N3` A folder with a similar beginning to the approved name is not accepted.

#### دری

- **نیازمندی:** معلومات بیرونی نباید مسیر فایل را مستقیماً تعیین کند. سرور باید پیش از خواندن، نوشتن یا حذف تأیید کند که محل نهایی در داخل پوشهٔ تأییدشده است.
- **زمان کاربرد:** زمانی که پروژه فایل را با نام، شناسه، آدرس یا مورد داخل آرشیف بیرونی باز، ذخیره، شامل یا حذف می‌کند.
- **بررسی:** عملیات فایل را تا ورودی دنبال کنید. نام آزمایشی بی‌ضرر با پوشهٔ والد، مسیر مطلق، جداکنندهٔ رمزبندی‌شده، لینک و حروف بزرگ و کوچک را امتحان کنید. دانلود، زبان، theme و نمایش لاگ را شامل کنید.
- **تنظیمات پروژه:** پوشه‌های تأییدشده، نوع فایل مجاز، و روش وصل‌کردن شناسه به فایل.
- **تطبیق:** شناسه‌ای را استفاده کنید که سرور به مسیر تبدیل می‌کند. اگر نام لازم است، مجموعهٔ کوچک نویسه را اجازه دهید، مسیر واقعی نهایی را پیدا و آن را به‌صورت مسیر، نه متن ساده، با پوشهٔ تأییدشده مقایسه کنید. لینکی را که از پوشه بیرون می‌رود دنبال نکنید و میان بررسی و استفاده فاصله نگذارید. صلاحیت فایل حساب خدمت را هم محدود کنید.
- **آزمایش‌ها:**
  - `P1` فایل تأییدشده با شناسهٔ خود باز می‌شود.
  - `N1` مسیر پوشهٔ والد و مسیر مطلق، به‌شمول شکل رمزبندی‌شده، رد می‌شود.
  - `N2` لینک داخل پوشه که به بیرون اشاره می‌کند رد می‌شود.
  - `N3` پوشه‌ای که آغاز نام آن مشابه نام تأییدشده است پذیرفته نمی‌شود.

### SEC-007-007 — Safe deserialization and XML parsing / تبدیل مصون معلومات و خواندن XML

**Baseline / سطح پایه:** Critical (approved / تأییدشده) — unsafe parsing can run attacker code. / خواندن غیرمصون می‌تواند کد مهاجم را اجرا کند.

#### English

- **Requirement:** The project must not turn outside data into program objects with a format that can choose types or run code. XML and similar readers must not load outside files or addresses.
- **Applies when:** The project reads serialized objects, XML, YAML, SVG, office documents or similar data from outside, including cookies, caches and queues.
- **Audit:** Find each reader and its settings. Look for language-specific object formats, readers that accept type names, unsafe YAML loading and XML with outside references turned on. Check the libraries inside document tools.
- **Project settings:** Approved formats and readers, size and depth limits, and any older format that must still be supported.
- **Implementation:** Use a simple data format such as JSON and check it against a structure. Choose the reader's safe mode. For XML, turn off document type definitions and outside references. Limit size, depth and expansion. A signature proves who made the data; it does not make an unsafe format safe. If an old format cannot be removed yet, isolate it and record an approved plan.
- **Tests:**
  - `P1` Valid approved documents are read correctly.
  - `N1` Data naming an unexpected type is refused, and no object of that type is created.
  - `N2` An XML reference to a local test file or mock address is not loaded.
  - `N3` A deeply nested or expanding document stops at the limit.
  - `N4` A changed cookie, cache or queue value is refused before it is read as an object.

#### دری

- **نیازمندی:** پروژه نباید معلومات بیرونی را با قالبی که نوع را تعیین یا کد را اجرا کرده می‌تواند به شیء برنامه تبدیل کند. خوانندهٔ XML و مشابه آن نباید فایل یا آدرس بیرونی را بارگذاری کند.
- **زمان کاربرد:** زمانی که پروژه شیء ذخیره‌شده، XML، YAML، SVG، سند اداری یا معلومات مشابه را از بیرون می‌خواند، به‌شمول کوکی، cache و صف.
- **بررسی:** هر خواننده و تنظیمات آن را پیدا کنید. قالب شیء خاص زبان، خوانندهٔ پذیرندهٔ نام نوع، بارگذاری غیرمصون YAML و XML با ارجاع بیرونی فعال را جستجو کنید. کتابخانه‌های داخل ابزار سند را ببینید.
- **تنظیمات پروژه:** قالب‌ها و خواننده‌های تأییدشده، حد اندازه و عمق، و قالب قدیمی که هنوز باید پشتیبانی شود.
- **تطبیق:** از قالب سادهٔ معلومات مانند JSON استفاده و آن را با ساختار بررسی کنید. حالت مصون خواننده را انتخاب کنید. در XML تعریف نوع سند و ارجاع بیرونی را خاموش کنید. اندازه، عمق و گسترش را محدود کنید. امضا سازندهٔ معلومات را ثابت می‌کند، اما قالب غیرمصون را مصون نمی‌سازد. اگر قالب قدیمی هنوز حذف نمی‌شود، آن را جدا و پلان تأییدشده را ثبت کنید.
- **آزمایش‌ها:**
  - `P1` سند معتبر تأییدشده درست خوانده می‌شود.
  - `N1` معلومات دارای نوع غیرمنتظره رد می‌شود و شیئی از آن نوع ساخته نمی‌شود.
  - `N2` ارجاع XML به فایل آزمایشی محلی یا آدرس mock بارگذاری نمی‌شود.
  - `N3` سند بسیار تودرتو یا گسترش‌یابنده در حد متوقف می‌شود.
  - `N4` مقدار تغییریافتهٔ کوکی، cache یا صف پیش از خواندن به‌صورت شیء رد می‌شود.

### SEC-007-008 — Business rule validation / بررسی قوانین کاری

**Baseline / سطح پایه:** High (approved / تأییدشده) — correctly formed input can still break a business rule. / ورودی با شکل درست هم می‌تواند قانون کاری را نقض کند.

#### English

- **Requirement:** The server must enforce business rules at the moment of the action: valid amounts, order of steps, ownership, limits and current state. It must work out important values itself.
- **Applies when:** The project has prices, amounts, stock, approvals, bookings, points or multi-step processes.
- **Audit:** Ask for the rules and compare them with the code. Try zero, negative, very large and decimal values, skipped steps, old forms and two actions at once. Look for prices or totals accepted from the client.
- **Project settings:** Approved rules, minimum and maximum values, permitted changes of state, and rounding.
- **Implementation:** Load prices, totals, discounts and status from trusted data. Define which states may follow each other and refuse the rest. Check and change shared values in one transaction. Use a suitable exact number type for money. Payment rules are in [SEC-018](SEC-018-payment.md).
- **Tests:**
  - `P1` A valid process completes with the correct result.
  - `N1` A changed price, total, discount or status from the client has no effect.
  - `N2` Zero, negative, too-large and wrongly rounded values are refused as the rules state.
  - `N3` A skipped or repeated step is refused.
  - `N4` Two actions at once cannot use the same stock, balance or approval twice.

#### دری

- **نیازمندی:** سرور باید قوانین کاری را در لحظهٔ عمل اجرا کند: مقدار معتبر، ترتیب مراحل، مالکیت، حد و وضعیت فعلی. مقدارهای مهم را باید خودش محاسبه کند.
- **زمان کاربرد:** زمانی که پروژه قیمت، مقدار، موجودی، تأیید، رزرو، امتیاز یا روند چندمرحله‌ای دارد.
- **بررسی:** قوانین را بخواهید و با کد مقایسه کنید. صفر، منفی، بسیار بزرگ و اعشاری، مرحلهٔ حذف‌شده، فورم قدیمی و دو عمل هم‌زمان را امتحان کنید. قیمت یا مجموع پذیرفته‌شده از برنامهٔ کاربر را جستجو کنید.
- **تنظیمات پروژه:** قوانین تأییدشده، حداقل و حداکثر مقدار، تغییرات مجاز وضعیت، و روش گردکردن.
- **تطبیق:** قیمت، مجموع، تخفیف و وضعیت را از معلومات قابل اعتماد بگیرید. تعیین کنید کدام وضعیت پس از کدام آمده می‌تواند و بقیه را رد کنید. مقدار مشترک را در یک transaction بررسی و تغییر دهید. برای پول از نوع عددی دقیق مناسب استفاده کنید. قوانین پرداخت در [SEC-018](SEC-018-payment.md) است.
- **آزمایش‌ها:**
  - `P1` روند معتبر با نتیجهٔ درست تکمیل می‌شود.
  - `N1` قیمت، مجموع، تخفیف یا وضعیت تغییریافته از برنامهٔ کاربر اثری ندارد.
  - `N2` مقدار صفر، منفی، بیش از حد و با گردکردن نادرست مطابق قوانین رد می‌شود.
  - `N3` مرحلهٔ حذف‌شده یا تکراری رد می‌شود.
  - `N4` دو عمل هم‌زمان نمی‌توانند یک موجودی، بیلانس یا تأیید را دو بار استفاده کنند.

### SEC-007-009 — Safe failure on malformed input / ناکامی مصون در برابر ورودی خراب

**Baseline / سطح پایه:** Medium (approved / تأییدشده) — broken input should cause a clear refusal, not a half-finished action. / ورودی خراب باید رد روشن ایجاد کند، نه عمل نیمه‌تمام.

#### English

- **Requirement:** When input cannot be read or checked, the project must refuse it, leave data unchanged and continue serving other users.
- **Applies when:** The project receives any outside data.
- **Audit:** Send harmless broken values locally: cut-off JSON, wrong text encoding, empty bodies and invalid numbers. Check the status, the stored data, the memory and the error text. Check that one bad item in a queue does not repeat forever.
- **Project settings:** Error messages, what happens to a batch with one bad item, and handling of repeatedly failing messages.

#### دری

- **نیازمندی:** وقتی ورودی خوانده یا بررسی شده نمی‌تواند، پروژه باید آن را رد کند، معلومات را تغییر ندهد و خدمت به کاربران دیگر را ادامه دهد.
- **زمان کاربرد:** زمانی که پروژه معلومات بیرونی می‌گیرد.
- **بررسی:** مقدار خراب بی‌ضرر را محلی بفرستید: JSON ناتمام، رمزبندی نادرست متن، بدنهٔ خالی و عدد نامعتبر. کد وضعیت، معلومات ذخیره‌شده، حافظه و متن خطا را ببینید. ببینید که یک مورد خراب در صف بی‌پایان تکرار نمی‌شود.
- **تنظیمات پروژه:** پیام خطا، رفتار با گروهی که یک مورد خراب دارد، و رفتار با پیامی که پیوسته ناکام می‌شود.
