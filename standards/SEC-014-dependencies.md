# SEC-014 — Dependencies & Supply Chain Security / امنیت وابستگی‌ها و زنجیرهٔ تأمین

**Version / نسخه:** 0.9.2-draft · **Status / وضعیت:** approved, baselines approved / تأییدشده، سطوح پایه تأییدشده

## Overview / معرفی

### English

**Purpose.** Know which outside code the project uses, where it comes from and whether it is safe enough to keep.

**Applies to** every project that uses packages, libraries, base images, build tools, plugins, copied code or AI models from outside. Mark a control `not_applicable`, with evidence, when the project has no such function.

**Rules for every control**

- Ask before installing, updating or downloading a package, or checking an online service. A package list can reveal private project names.
- A clean scan does not prove that a package is safe. Report what was checked, with which source and on which date.
- Do not run an unknown package or its installation script to examine it.
- Pipeline actions and images belong to [SEC-015](SEC-015-github-cicd.md), system updates to [SEC-013](SEC-013-infrastructure.md) and mobile SDKs to [SEC-012](SEC-012-mobile-application.md).

**Exceptions.** Turning off a protection whose baseline is Critical needs the [two-person exception](../workflows/finding-approval.md).

**Reporting.** Follow [Security audit](../workflows/security-audit.md) and [Severity scoring](../guides/severity-scoring.md). Sources are in the [source map](../references/source-map.md).

### دری

**هدف.** دانستن اینکه پروژه کدام کد بیرونی را استفاده می‌کند، از کجا آمده و آیا نگه‌داشتن آن به اندازهٔ کافی مصون است.

**کاربرد** برای هر پروژه‌ای که بسته، کتابخانه، تصویر پایه، ابزار build، plugin، کد کاپی‌شده یا مدل هوش مصنوعی بیرونی دارد. اگر پروژه چنین وظیفه‌ای ندارد، کنترول را با شواهد `not_applicable` ثبت کنید.

**قوانین برای همهٔ کنترول‌ها**

- پیش از نصب، به‌روزرسانی یا دانلود بسته و استفاده از خدمت آنلاین بپرسید. فهرست بسته می‌تواند نام خصوصی پروژه را آشکار کند.
- اسکن پاک ثابت نمی‌کند که بسته مصون است. مورد، منبع و تاریخ بررسی را گزارش دهید.
- بستهٔ ناشناخته یا اسکریپت نصب آن را برای بررسی اجرا نکنید.
- action و تصویر pipeline مربوط به [SEC-015](SEC-015-github-cicd.md)، به‌روزرسانی سیستم مربوط به [SEC-013](SEC-013-infrastructure.md) و SDK موبایل مربوط به [SEC-012](SEC-012-mobile-application.md) است.

**استثناها.** غیرفعال‌کردن محافظتی که سطح پایهٔ آن Critical است به [استثنای دو نفره](../workflows/finding-approval.md) نیاز دارد.

**گزارش.** [بررسی امنیتی](../workflows/security-audit.md) و [نمره‌دهی شدت خطر](../guides/severity-scoring.md) را رعایت کنید. منابع در [نقشهٔ منابع](../references/source-map.md) هستند.

## Controls / کنترول‌ها

### SEC-014-001 — Dependency inventory and lockfiles / فهرست وابستگی‌ها و lockfile

**Baseline / سطح پایه:** Medium (approved / تأییدشده) — unknown packages cannot be checked or updated. / بستهٔ ناشناخته بررسی یا به‌روز نمی‌شود.

#### English

- **Requirement:** The project must keep a complete list of direct and indirect dependencies. Where the package tool supports a lockfile, the reviewed file must be kept with the code and used for every build.
- **Applies when:** The project uses any outside package or copied code.
- **Audit:** Compare package files, lockfiles, imports, images, copied folders and build tools. Look for missing or conflicting lockfiles, loose versions and builds that change them. Read the files without installing anything.
- **Project settings:** Package tools, lockfile rule, owner, and place for recording copied code and its version.

#### دری

- **نیازمندی:** پروژه باید فهرست کامل وابستگی مستقیم و غیرمستقیم را نگه دارد. اگر ابزار بسته lockfile دارد، فایل مرورشده باید همراه کد نگه داشته و در هر build استفاده شود.
- **زمان کاربرد:** زمانی که پروژه بستهٔ بیرونی یا کد کاپی‌شده دارد.
- **بررسی:** فایل بسته، lockfile، import، تصویر، پوشهٔ کاپی‌شده و ابزار build را مقایسه کنید. lockfile ناموجود یا متناقض، نسخهٔ باز و buildی را که آن را تغییر می‌دهد جستجو کنید. فایل‌ها را بدون نصب بخوانید.
- **تنظیمات پروژه:** ابزار بسته، قانون lockfile، مالک، و محل ثبت کد کاپی‌شده و نسخهٔ آن.

### SEC-014-002 — Trusted sources and look-alike packages / منابع قابل اعتماد و بسته‌های مشابه جعلی

**Baseline / سطح پایه:** High (approved / تأییدشده) — a false package can run inside the company's project. / بستهٔ جعلی می‌تواند داخل پروژهٔ شرکت اجرا شود.

#### English

- **Requirement:** Packages must come only from approved sources. Each new package must be confirmed by exact name, publisher and purpose before it is added.
- **Applies when:** The project adds or downloads outside packages.
- **Audit:** Read package sources and settings. Look for names close to a popular package, private names that could also exist in a public source, direct web or Git downloads and packages suggested by AI without proof that they are the intended ones. Confirm that a package name suggested by AI really exists and was not recently created to copy that name.
- **Project settings:** Approved sources, private name rules, person who approves a new package, and evidence needed.
- **Implementation:** Tie private names to the private source and prevent a public package from replacing them. Check the official project page, publisher, age, activity and reason for use before adding a package. Prefer an existing or built-in function when it is enough. Record the approval. Block unlisted sources in the build settings.
- **Tests:**
  - `P1` An approved package resolves from its approved source in a local test source.
  - `N1` An unlisted source is refused.
  - `N2` A higher version with a private name in the public test source is not selected.
  - `N3` A new or similar-looking name without approval fails the check.

#### دری

- **نیازمندی:** بسته باید تنها از منبع تأییدشده بیاید. نام دقیق، ناشر و هدف هر بستهٔ جدید باید پیش از افزودن تأیید شود.
- **زمان کاربرد:** زمانی که پروژه بستهٔ بیرونی می‌افزاید یا دانلود می‌کند.
- **بررسی:** منبع و تنظیمات بسته را بخوانید. نام مشابه بستهٔ مشهور، نام خصوصی قابل ایجاد در منبع عمومی، دانلود مستقیم وب یا Git و بستهٔ پیشنهادی هوش مصنوعی بدون ثبوت هدف درست را جستجو کنید. تأیید کنید نام بستهٔ پیشنهادی هوش مصنوعی واقعاً وجود دارد و تازه برای سوءاستفاده از آن نام ساخته نشده است.
- **تنظیمات پروژه:** منبع تأییدشده، قانون نام خصوصی، شخص تأییدکنندهٔ بستهٔ جدید، و شواهد لازم.
- **تطبیق:** نام خصوصی را به منبع خصوصی وصل و از جایگزینی آن با بستهٔ عمومی جلوگیری کنید. پیش از افزودن، صفحهٔ رسمی، ناشر، عمر، فعالیت و دلیل استفاده را ببینید. اگر قابلیت موجود کافی است، آن را ترجیح دهید. تأیید را ثبت کنید. منبع فهرست‌نشده را در تنظیمات build مسدود کنید.
- **آزمایش‌ها:**
  - `P1` بستهٔ تأییدشده در منبع آزمایشی محلی از منبع درست انتخاب می‌شود.
  - `N1` منبع فهرست‌نشده رد می‌شود.
  - `N2` نسخهٔ بالاتر با نام خصوصی در منبع آزمایشی عمومی انتخاب نمی‌شود.
  - `N3` نام جدید یا مشابه بدون تأیید در بررسی ناکام می‌شود.

### SEC-014-003 — Package integrity checks / بررسی درستی بسته

**Baseline / سطح پایه:** High (approved / تأییدشده) — a package could change after it was reviewed. / بسته ممکن است پس از مرور تغییر کند.

#### English

- **Requirement:** The build must confirm that every downloaded package is exactly the reviewed one, using a recorded hash or verified signature.
- **Applies when:** The project downloads packages, tools, images or models.
- **Audit:** Check whether lockfiles contain integrity values, whether the build uses strict mode and whether any script downloads a file without checking it. Look for version names that can point to different content later.
- **Project settings:** Accepted integrity method, trusted signer, and process when a value changes.
- **Implementation:** Use the package tool's locked and strict installation mode. Store a hash from a trusted source for direct downloads. Use a content identifier for images. Never replace a failed value just to make the build pass; find the reason first. Keep integrity checks on in local and shared builds.
- **Tests:**
  - `P1` An unchanged local test package passes.
  - `N1` A package with one changed byte stops the build.
  - `N2` A missing or unapproved integrity value fails the check.
  - `N3` A build cannot silently change the lockfile.

#### دری

- **نیازمندی:** build باید با هش ثبت‌شده یا امضای تأییدشده ثابت کند که هر بستهٔ دانلودشده دقیقاً همان بستهٔ مرورشده است.
- **زمان کاربرد:** زمانی که پروژه بسته، ابزار، تصویر یا مدل دانلود می‌کند.
- **بررسی:** ببینید lockfile مقدار integrity دارد، build حالت دقیق را استفاده می‌کند و اسکریپتی فایل بررسی‌نشده را دانلود می‌کند یا نه. نام نسخه‌ای را که بعداً به محتوای دیگر اشاره کرده می‌تواند جستجو کنید.
- **تنظیمات پروژه:** روش پذیرفته‌شدهٔ integrity، امضاکنندهٔ قابل اعتماد، و روند تغییر مقدار.
- **تطبیق:** حالت نصب قفل‌شده و دقیق ابزار را استفاده کنید. برای دانلود مستقیم هش منبع قابل اعتماد را ذخیره کنید. برای تصویر شناسهٔ محتوا را استفاده کنید. هرگز مقدار ناکام را تنها برای موفق‌شدن build عوض نکنید؛ اول علت را پیدا کنید. بررسی را در build محلی و مشترک فعال نگه دارید.
- **آزمایش‌ها:**
  - `P1` بستهٔ آزمایشی محلی بدون تغییر موفق می‌شود.
  - `N1` بسته با یک بایت تغییر build را متوقف می‌کند.
  - `N2` مقدار integrity ناموجود یا تأییدنشده در بررسی ناکام می‌شود.
  - `N3` build نمی‌تواند lockfile را بی‌خبر تغییر دهد.

### SEC-014-004 — Vulnerability triage by actual use / ارزیابی آسیب‌پذیری بر اساس استفادهٔ واقعی

**Baseline / سطح پایه:** High (approved / تأییدشده) — a known weak package can give attackers a ready path. / بستهٔ ضعیف شناخته‌شده می‌تواند راه آماده به مهاجم بدهد.

#### English

- **Requirement:** Known weaknesses in dependencies must be checked regularly. Each result must be judged by how the project uses the package and resolved within the approved time.
- **Applies when:** The project uses outside packages.
- **Audit:** Use an approved local source or tool, or ask before an online check. Record its date and the packages it could not read. For each result, check the installed version, affected function, whether an attacker can reach it and existing protection.
- **Project settings:** Approved source, checking interval, time for each severity, exception owner and end date.
- **Implementation:** Check when dependencies change and on a schedule, because new weaknesses appear without a code change. Follow the severity guide and record evidence when a result does not affect the project. "Not used" must be shown from the code, not guessed. Prefer an update; if none exists, remove the use, limit it or replace the package. Recheck exceptions.
- **Tests:**
  - `P1` A clean test dependency list passes and shows its source date.
  - `N1` A made-up vulnerable package in the test source is reported.
  - `N2` A result without evidence, owner or decision fails the check.
  - `N3` An expired exception fails the check.
  - `N4` An unreadable package list is reported as incomplete, not clean.

#### دری

- **نیازمندی:** ضعف شناخته‌شدهٔ وابستگی باید به‌طور منظم بررسی شود. هر نتیجه باید بر اساس استفادهٔ پروژه ارزیابی و در زمان تأییدشده حل شود.
- **زمان کاربرد:** زمانی که پروژه بستهٔ بیرونی دارد.
- **بررسی:** منبع یا ابزار محلی تأییدشده را استفاده کنید یا پیش از بررسی آنلاین بپرسید. تاریخ آن و بستهٔ خوانده‌نشده را ثبت کنید. برای هر نتیجه نسخهٔ نصب‌شده، قابلیت متأثر، دسترسی مهاجم و محافظت موجود را ببینید.
- **تنظیمات پروژه:** منبع تأییدشده، فاصلهٔ بررسی، مهلت هر شدت، مالک استثنا و تاریخ پایان.
- **تطبیق:** هنگام تغییر وابستگی و هم در زمان منظم بررسی کنید، زیرا ضعف جدید بدون تغییر کد پیدا می‌شود. رهنمای شدت را رعایت و شواهد بی‌اثر بودن را ثبت کنید. «استفاده نمی‌شود» باید از کد ثابت شود، نه حدس. به‌روزرسانی را ترجیح دهید؛ اگر وجود ندارد، استفاده را حذف یا محدود و یا بسته را عوض کنید. استثنا را دوباره بررسی کنید.
- **آزمایش‌ها:**
  - `P1` فهرست آزمایشی پاک موفق می‌شود و تاریخ منبع را نشان می‌دهد.
  - `N1` بستهٔ آسیب‌پذیر ساختگی در منبع آزمایشی گزارش می‌شود.
  - `N2` نتیجهٔ بدون شواهد، مالک یا تصمیم در بررسی ناکام می‌شود.
  - `N3` استثنای منقضی در بررسی ناکام می‌شود.
  - `N4` فهرست غیرقابل خواندن ناقص گزارش می‌شود، نه پاک.

### SEC-014-005 — Controlled, tested updates / به‌روزرسانی کنترول‌شده و آزمایش‌شده

**Baseline / سطح پایه:** Medium (approved / تأییدشده) — a rushed update can break the project or bring unsafe code. / به‌روزرسانی عجولانه می‌تواند پروژه را خراب یا کد غیرمصون وارد کند.

#### English

- **Requirement:** Dependency updates must be small enough to review, tested and approved. They must include the lockfile and a way to return to the working version.
- **Applies when:** The project updates outside packages.
- **Audit:** Check recent updates for a reason, change notes, new indirect packages, permission or license changes, and test results. Look for automatic merging and version changes unrelated to the task.
- **Project settings:** Who approves updates, normal schedule, waiting time for new releases, emergency process, and required tests.

#### دری

- **نیازمندی:** به‌روزرسانی وابستگی باید به اندازهٔ قابل مرور کوچک، آزمایش‌شده و تأییدشده باشد. باید lockfile و راه بازگشت به نسخهٔ سالم را شامل کند.
- **زمان کاربرد:** زمانی که پروژه بستهٔ بیرونی را به‌روز می‌کند.
- **بررسی:** دلیل، یادداشت تغییر، بستهٔ غیرمستقیم جدید، تغییر اجازه یا مجوز و نتیجهٔ آزمایش به‌روزرسانی‌های اخیر را ببینید. merge خودکار و تغییر نسخهٔ نامرتبط با کار را جستجو کنید.
- **تنظیمات پروژه:** شخص تأییدکننده، زمان عادی، مدت انتظار برای نسخهٔ جدید، روند اضطراری، و آزمایش لازم.

### SEC-014-006 — Unused and abandoned packages / بسته‌های بی‌استفاده و رهاشده

**Baseline / سطح پایه:** Medium (approved / تأییدشده) — unneeded code adds risk without helping the project. / کد غیرضروری بدون کمک به پروژه خطر می‌افزاید.

#### English

- **Requirement:** Packages that are unused, no longer maintained or no longer needed must be found, reviewed and removed or given an approved replacement date.
- **Applies when:** The project uses outside packages.
- **Audit:** Compare packages with code, settings, plugins and build steps. Automated results can be wrong, so confirm each one. Check official maintenance status only with permission to go online.
- **Project settings:** What counts as unmaintained, review interval, owner, and replacement date. Removal is a code change and needs approval.

#### دری

- **نیازمندی:** بستهٔ بی‌استفاده، بدون نگهداری یا غیرضروری باید پیدا، مرور و حذف شود یا تاریخ تعویض تأییدشده داشته باشد.
- **زمان کاربرد:** زمانی که پروژه بستهٔ بیرونی دارد.
- **بررسی:** بسته‌ها را با کد، تنظیمات، plugin و مرحلهٔ build مقایسه کنید. نتیجهٔ خودکار ممکن است نادرست باشد؛ هر مورد را تأیید کنید. وضعیت رسمی نگهداری را تنها با اجازهٔ آنلاین ببینید.
- **تنظیمات پروژه:** تعریف بدون نگهداری، فاصلهٔ مرور، مالک، و تاریخ تعویض. حذف، تغییر کد است و به تأیید نیاز دارد.

### SEC-014-007 — Installation scripts and build-time code / اسکریپت نصب و کد زمان build

**Baseline / سطح پایه:** High (approved / تأییدشده) — installing a package can run its code immediately. / نصب بسته می‌تواند فوراً کد آن را اجرا کند.

#### English

- **Requirement:** Installation and build scripts from outside packages must be off by default where supported. Each needed script must be reviewed, approved and run with limited access.
- **Applies when:** The package tool, plugin or build system can run code while installing or building.
- **Audit:** Read package information and lockfiles for scripts and native build steps. Check commands that download and run a file. Look for secrets or production access in the installation environment. Do not run the script.
- **Project settings:** Approved scripts and versions, access they need, network rule, and person who reviews a change.
- **Implementation:** Turn scripts off and allow exact packages and versions. If the tool cannot do this, install in a separate restricted environment. Provide no production secret, and limit files and network. Download, check and review a file before running it as a separate approved step. Review an allowed script again when its version changes.
- **Tests:**
  - `P1` A project with an approved harmless script builds correctly.
  - `N1` A marker script in an unapproved local test package does not run.
  - `N2` An approved test script cannot read a made-up secret or a file outside its folder.
  - `N3` A script change without a new approval fails the check.
  - `N4` A command that downloads and directly runs code fails the check.

#### دری

- **نیازمندی:** اسکریپت نصب و build بستهٔ بیرونی باید در صورت امکان به‌طور پیش‌فرض خاموش باشد. هر اسکریپت لازم باید مرور، تأیید و با دسترسی محدود اجرا شود.
- **زمان کاربرد:** زمانی که ابزار بسته، plugin یا سیستم build هنگام نصب یا ساخت کد اجرا کرده می‌تواند.
- **بررسی:** معلومات بسته و lockfile را برای اسکریپت و مرحلهٔ build بومی بخوانید. دستور دانلود و اجرا را ببینید. راز یا دسترسی محیط اصلی در محیط نصب را جستجو کنید. اسکریپت را اجرا نکنید.
- **تنظیمات پروژه:** اسکریپت و نسخهٔ تأییدشده، دسترسی لازم، قانون شبکه، و شخص مرورکنندهٔ تغییر.
- **تطبیق:** اسکریپت را خاموش و بسته و نسخهٔ دقیق را مجاز کنید. اگر ابزار این امکان را ندارد، در محیط جداگانهٔ محدود نصب کنید. راز محیط اصلی ندهید و فایل و شبکه را محدود کنید. فایل را دانلود، بررسی و مرور و سپس در مرحلهٔ جداگانهٔ تأییدشده اجرا کنید. با تغییر نسخه، اسکریپت مجاز را دوباره مرور کنید.
- **آزمایش‌ها:**
  - `P1` پروژه با اسکریپت بی‌ضرر تأییدشده درست ساخته می‌شود.
  - `N1` اسکریپت نشانه در بستهٔ آزمایشی محلی تأییدنشده اجرا نمی‌شود.
  - `N2` اسکریپت آزمایشی تأییدشده راز ساختگی یا فایل بیرون از پوشهٔ خود را خوانده نمی‌تواند.
  - `N3` تغییر اسکریپت بدون تأیید جدید در بررسی ناکام می‌شود.
  - `N4` دستور دانلود و اجرای مستقیم کد در بررسی ناکام می‌شود.

### SEC-014-008 — Software bill of materials and provenance / فهرست اجزای نرم‌افزار و منشأ آن

**Baseline / سطح پایه:** Medium (approved / تأییدشده) — it helps find affected releases quickly. / یافتن سریع نسخهٔ متأثر را ممکن می‌کند.

#### English

- **Requirement:** Each release must have a record of its components, versions, source commit and build. Use a standard software bill of materials when customers, law or project risk require one.
- **Applies when:** The project makes releases for customers, production or another team.
- **Audit:** Compare the record with the final built package, not only the source files. Look for packages in images, copied code and files added during the build. Check that private details are removed before sharing.
- **Project settings:** Required format, releases covered, storage, retention, people who receive it, and provenance evidence.

#### دری

- **نیازمندی:** هر نسخه باید ثبت اجزا، نسخه‌ها، commit منبع و build داشته باشد. اگر مشتری، قانون یا خطر پروژه نیاز دارد، از فهرست معیاری اجزای نرم‌افزار (SBOM) استفاده کنید.
- **زمان کاربرد:** زمانی که پروژه برای مشتری، محیط اصلی یا تیم دیگر نسخه می‌سازد.
- **بررسی:** ثبت را با بستهٔ نهایی مقایسه کنید، نه تنها فایل منبع. بستهٔ داخل تصویر، کد کاپی‌شده و فایل افزوده‌شده در build را جستجو کنید. پیش از اشتراک، حذف جزئیات خصوصی را ببینید.
- **تنظیمات پروژه:** قالب لازم، نسخه‌های تحت پوشش، محل، مدت نگهداری، دریافت‌کنندگان، و شواهد منشأ.

### SEC-014-009 — License review / مرور مجوزها

**Baseline / سطح پایه:** Low (approved / تأییدشده) — a license problem is mainly a legal and business risk. / مشکل مجوز بیشتر خطر حقوقی و کاری است.

#### English

- **Requirement:** The project must record the license of each dependency and copied code, and ask the approved person about licenses that are unknown or outside the company list.
- **Applies when:** The project uses outside code, images, fonts, models or other protected material.
- **Audit:** Read local license files and package information. Report missing, conflicting or changed licenses. Do not give a legal conclusion.
- **Project settings:** Allowed licenses, those needing review, responsible person, required notices, and delivery method.

#### دری

- **نیازمندی:** پروژه باید مجوز هر وابستگی و کد کاپی‌شده را ثبت کند و دربارهٔ مجوز نامعلوم یا بیرون از فهرست شرکت از شخص تأییدشده بپرسد.
- **زمان کاربرد:** زمانی که پروژه کد، تصویر، فونت، مدل یا مواد محافظت‌شدهٔ بیرونی دارد.
- **بررسی:** فایل مجوز و معلومات بسته را محلی بخوانید. مجوز ناموجود، متناقض یا تغییریافته را گزارش دهید. نتیجهٔ حقوقی ندهید.
- **تنظیمات پروژه:** مجوز مجاز، مجوز نیازمند مرور، شخص مسئول، اعلان لازم، و روش ارائه.
