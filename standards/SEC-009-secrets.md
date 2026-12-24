# SEC-009 — Secrets & Environment Variables / اسرار و متغیرهای محیطی

**Version / نسخه:** 0.9.3-draft · **Status / وضعیت:** approved, baselines approved / تأییدشده، سطوح پایه تأییدشده

## Overview / معرفی

### English

**Purpose.** Keep passwords, keys, tokens and other secrets away from code, clients, logs and people who do not need them, and replace them quickly after exposure.

**Applies to** every project that uses a secret, including API keys, database passwords, signing keys, certificates' private keys, webhook secrets and deployment credentials. Mark a control `not_applicable`, with evidence, when the project has no such function.

**Rules for every control**

- An agent must never print, copy or send a secret. In a report, give only its kind and location. If a value appears by accident, stop repeating it and tell the developer that it was shown.
- Never test whether a found secret works. Report a possible live secret at once as an urgent finding.
- Creating, replacing or cancelling a live secret needs separate approval, and a person does it.
- Use made-up secrets that are clearly marked as test values.
- Encryption key rules are in [SEC-010](SEC-010-encryption.md), and session signing keys are in [SEC-004](SEC-004-sessions.md).

**Exceptions.** Turning off a protection whose baseline is Critical needs the [two-person exception](../workflows/finding-approval.md).

**Reporting.** Follow [Security audit](../workflows/security-audit.md) and [Severity scoring](../guides/severity-scoring.md). Sources are in the [source map](../references/source-map.md).

### دری

**هدف.** دور نگه‌داشتن رمز، کلید، توکن و اسرار دیگر از کد، برنامهٔ کاربر، لاگ و اشخاص غیرمرتبط، و تعویض سریع آن‌ها پس از افشا.

**کاربرد** برای هر پروژه‌ای که راز دارد، به‌شمول کلید API، رمز پایگاه داده، کلید امضا، کلید خصوصی تصدیق‌نامه، راز webhook و اعتبارنامهٔ استقرار. اگر پروژه چنین وظیفه‌ای ندارد، کنترول را با شواهد `not_applicable` ثبت کنید.

**قوانین برای همهٔ کنترول‌ها**

- ایجنت هرگز نباید راز را چاپ، کاپی یا ارسال کند. در گزارش تنها نوع و محل آن را بنویسید. اگر مقدار به‌طور تصادفی دیده شد، آن را تکرار نکنید و به توسعه‌دهنده بگویید که نمایش یافته است.
- هرگز آزمایش نکنید که راز پیداشده کار می‌کند یا نه. راز فعال احتمالی را فوراً به‌عنوان یافتهٔ عاجل گزارش دهید.
- ساخت، تعویض یا باطل‌کردن راز فعال به تأیید جداگانه نیاز دارد و یک شخص آن را انجام می‌دهد.
- از راز ساختگی با علامت روشن آزمایشی استفاده کنید.
- قوانین کلید رمزگذاری در [SEC-010](SEC-010-encryption.md) و کلید امضای نشست در [SEC-004](SEC-004-sessions.md) است.

**استثناها.** غیرفعال‌کردن محافظتی که سطح پایهٔ آن Critical است به [استثنای دو نفره](../workflows/finding-approval.md) نیاز دارد.

**گزارش.** [بررسی امنیتی](../workflows/security-audit.md) و [نمره‌دهی شدت خطر](../guides/severity-scoring.md) را رعایت کنید. منابع در [نقشهٔ منابع](../references/source-map.md) هستند.

## Controls / کنترول‌ها

### SEC-009-001 — Secret inventory and owners / فهرست اسرار و مسئولان

**Baseline / سطح پایه:** Medium (approved / تأییدشده) — an unknown secret cannot be replaced after a leak. / راز ناشناخته پس از افشا قابل تعویض نیست.

#### English

- **Requirement:** The project must keep a current list of its secrets by name, never by value, with purpose, owner, environment, storage place and last replacement date.
- **Applies when:** The project uses any secret.
- **Audit:** Build a list from settings names, code, deployment files and provider use, without reading values. Compare it with the project's list. Look for secrets with no owner, no use or no replacement date.
- **Project settings:** Where the list is kept, who can see it, and who updates it when a person or service leaves.

#### دری

- **نیازمندی:** پروژه باید فهرست به‌روز اسرار خود را تنها با نام، و هرگز با مقدار، همراه هدف، مالک، محیط، محل ذخیره و تاریخ آخرین تعویض نگه دارد.
- **زمان کاربرد:** زمانی که پروژه راز دارد.
- **بررسی:** از نام تنظیمات، کد، فایل استقرار و استفاده از ارائه‌دهنده، بدون خواندن مقدار، فهرست بسازید. آن را با فهرست پروژه مقایسه کنید. راز بدون مالک، بی‌استفاده یا بدون تاریخ تعویض را جستجو کنید.
- **تنظیمات پروژه:** محل فهرست، اشخاص مجاز برای دیدن آن، و شخص به‌روزکننده هنگام خروج شخص یا خدمت.

### SEC-009-002 — No secrets in code or Git history / نبود اسرار در کد یا تاریخچهٔ Git

**Baseline / سطح پایه:** Critical (approved / تأییدشده) — everyone with the code would hold the key. / هر کس که کد را دارد کلید را هم خواهد داشت.

#### English

- **Requirement:** Secrets must never be in source code, committed settings, tests, documents, container images or Git history.
- **Applies when:** The project has source code. This control always applies.
- **Audit:** Search the current files and the local Git history with output hidden, so that only the file, line and kind are shown. Include notebooks, sample settings, database dumps and scripts. Do not send anything to an online scanner.
- **Project settings:** Approved names for sample values, files Git must ignore, and who receives a report of a found secret.
- **Implementation:** Read secrets from the approved store or environment. Keep a sample settings file with names and empty or clearly false values. Ignore local settings files and stop accidental commits with an automated check. If a secret was ever committed, treat it as exposed and replace it: deleting the line is not enough. Rewriting Git history affects the whole team and needs separate approval.
- **Tests:**
  - `P1` The project starts from the sample file after the developer supplies local test values.
  - `N1` A made-up secret placed in a test file is found and the check fails.
  - `N2` A made-up secret in an earlier local test commit is also found.
  - `N3` A local settings file is ignored by Git, and it is missing from the built image.

#### دری

- **نیازمندی:** راز هرگز نباید در کد، تنظیمات commitشده، آزمایش، سند، تصویر container یا تاریخچهٔ Git باشد.
- **زمان کاربرد:** زمانی که پروژه کد دارد. این کنترول همیشه کاربرد دارد.
- **بررسی:** فایل‌های فعلی و تاریخچهٔ محلی Git را با خروجی پنهان جستجو کنید تا تنها فایل، سطر و نوع دیده شود. notebook، تنظیمات نمونه، خروجی پایگاه داده و اسکریپت را شامل کنید. چیزی را به اسکنر آنلاین نفرستید.
- **تنظیمات پروژه:** نام تأییدشدهٔ مقدار نمونه، فایل‌هایی که Git باید نادیده بگیرد، و گیرندهٔ گزارش راز پیداشده.
- **تطبیق:** راز را از محل تأییدشده یا متغیر محیطی بخوانید. فایل نمونهٔ تنظیمات را با نام و مقدار خالی یا روشن ساختگی نگه دارید. فایل تنظیمات محلی را نادیده بگیرید و با بررسی خودکار از commit تصادفی جلوگیری کنید. رازی که یک بار commit شده افشاشده است و باید تعویض شود؛ حذف سطر کافی نیست. تغییر تاریخچهٔ Git بر تمام تیم اثر دارد و به تأیید جداگانه نیاز دارد.
- **آزمایش‌ها:**
  - `P1` پروژه پس از دادن مقدار آزمایشی محلی توسط توسعه‌دهنده، از روی فایل نمونه آغاز می‌شود.
  - `N1` راز ساختگی در فایل آزمایشی پیدا و بررسی ناکام می‌شود.
  - `N2` راز ساختگی در commit آزمایشی محلی قبلی هم پیدا می‌شود.
  - `N3` Git فایل تنظیمات محلی را نادیده می‌گیرد و این فایل در تصویر ساخته‌شده نیست.

### SEC-009-003 — Approved storage and injection / ذخیره و انتقال تأییدشده

**Baseline / سطح پایه:** High (approved / تأییدشده) — a secret in a shared or open place is easy to copy. / راز در محل مشترک یا باز به‌آسانی کاپی می‌شود.

#### English

- **Requirement:** Each live secret must be kept in an approved secret store and given only to the running service that needs it. The service must stop safely when a required secret is missing.
- **Applies when:** The project runs anywhere other than a developer's own computer.
- **Audit:** Trace each secret from storage to the running service. Look for values in chat, documents, build arguments, command lines, shared drives and default values in code. Check who can read the store.
- **Project settings:** Approved store, delivery method, people with access, and rules for local development values.
- **Implementation:** Use the platform's secret store with its access record turned on. Give the value at run time through a protected file, environment variable or store request. Do not put it in a build step or command line, where others may see it. Check at start that every required secret exists and is not a sample value. Keep it in memory only as long as needed.
- **Tests:**
  - `P1` The service starts with test secrets from the approved source.
  - `N1` A missing, empty or sample secret stops the service with a message that gives only the name.
  - `N2` The built image and process command line do not contain the test secret.
  - `N3` An account without permission cannot read the secret from the store.

#### دری

- **نیازمندی:** هر راز فعال باید در محل تأییدشدهٔ اسرار نگه داشته و تنها به خدمت در حال اجرای نیازمند داده شود. خدمت باید در نبود راز لازم به‌طور مصون متوقف شود.
- **زمان کاربرد:** زمانی که پروژه در جایی غیر از کمپیوتر خود توسعه‌دهنده اجرا می‌شود.
- **بررسی:** هر راز را از محل ذخیره تا خدمت در حال اجرا دنبال کنید. مقدار در گفتگو، سند، آرگومان build، خط فرمان، پوشهٔ مشترک و مقدار پیش‌فرض کد را جستجو کنید. ببینید چه کسی محل ذخیره را خوانده می‌تواند.
- **تنظیمات پروژه:** محل تأییدشده، روش تحویل، اشخاص دارای دسترسی، و قوانین مقدار توسعهٔ محلی.
- **تطبیق:** از محل اسرار پلتفرم با ثبت دسترسی فعال استفاده کنید. مقدار را هنگام اجرا از فایل محافظت‌شده، متغیر محیطی یا درخواست به محل اسرار بدهید. آن را در مرحلهٔ build یا خط فرمان که دیگران دیده می‌توانند نگذارید. هنگام آغاز بررسی کنید که هر راز لازم وجود دارد و مقدار نمونه نیست. آن را تنها تا زمان نیاز در حافظه نگه دارید.
- **آزمایش‌ها:**
  - `P1` خدمت با راز آزمایشی از منبع تأییدشده آغاز می‌شود.
  - `N1` راز ناموجود، خالی یا نمونه خدمت را متوقف می‌کند و پیام تنها نام را نشان می‌دهد.
  - `N2` تصویر ساخته‌شده و خط فرمان process راز آزمایشی را ندارد.
  - `N3` حساب بدون صلاحیت نمی‌تواند راز را از محل ذخیره بخواند.

### SEC-009-004 — Least privilege and separate environments / کمترین صلاحیت و جداسازی محیط‌ها

**Baseline / سطح پایه:** High (approved / تأییدشده) — one leaked key should not open every system. / افشای یک کلید نباید همهٔ سیستم‌ها را باز کند.

#### English

- **Requirement:** Each secret must give only the access its service needs. Development, test and production must use different secrets, and people must not share a personal one.
- **Applies when:** The project uses more than one environment, service or provider.
- **Audit:** Compare the scope and references of each secret without printing its value. Look for one key used everywhere, provider keys with full access, and production secrets available to developers or test jobs.
- **Project settings:** Permitted access for each secret, limits by address or service where offered, and people allowed to read production secrets.
- **Implementation:** Create one secret for each service and environment, with the smallest offered scope. Prefer short-lived platform identity over a permanent key. Add limits on source, service or spending where the provider supports them. Give production access only for an approved task and record it.
- **Tests:**
  - `P1` Each service does its approved work with its own secret.
  - `N1` A test secret is refused by another environment's local mock.
  - `N2` A secret is refused for an action outside its approved scope.
  - `N3` A test job cannot read a production secret; confirm this from permissions, without reading it.

#### دری

- **نیازمندی:** هر راز باید تنها دسترسی لازم خدمت خود را بدهد. توسعه، آزمایش و محیط اصلی باید راز متفاوت داشته باشند و اشخاص نباید راز شخصی را شریک کنند.
- **زمان کاربرد:** زمانی که پروژه بیش از یک محیط، خدمت یا ارائه‌دهنده دارد.
- **بررسی:** محدوده و مرجع هر راز را بدون چاپ مقدار مقایسه کنید. یک کلید برای همه‌جا، کلید ارائه‌دهنده با دسترسی کامل، و راز محیط اصلی قابل دسترس برای توسعه‌دهنده یا کار آزمایشی را جستجو کنید.
- **تنظیمات پروژه:** دسترسی مجاز هر راز، محدودیت آدرس یا خدمت در صورت امکان، و اشخاص مجاز برای خواندن راز محیط اصلی.
- **تطبیق:** برای هر خدمت و محیط یک راز با کوچک‌ترین محدودهٔ موجود بسازید. هویت کوتاه‌مدت پلتفرم را بر کلید دایمی ترجیح دهید. اگر ارائه‌دهنده امکان دارد، حد منبع، خدمت یا مصرف بگذارید. دسترسی محیط اصلی را تنها برای کار تأییدشده بدهید و ثبت کنید.
- **آزمایش‌ها:**
  - `P1` هر خدمت کار تأییدشده را با راز خودش انجام می‌دهد.
  - `N1` راز آزمایشی در mock محلی محیط دیگر رد می‌شود.
  - `N2` راز برای عمل خارج از محدودهٔ تأییدشده رد می‌شود.
  - `N3` کار آزمایشی نمی‌تواند راز محیط اصلی را بخواند؛ این را از صلاحیت‌ها و بدون خواندن راز تأیید کنید.

### SEC-009-005 — No secrets in web or mobile clients / نبود اسرار در برنامهٔ وب یا موبایل

**Baseline / سطح پایه:** Critical (approved / تأییدشده) — any user can extract them. / هر کاربر می‌تواند آن‌ها را استخراج کند.

#### English

- **Requirement:** A web page, mobile app, desktop app or browser extension must not contain a secret. Work that needs a secret must go through the server.
- **Applies when:** The project has any client that users receive.
- **Audit:** Build the client locally and search the result, source maps, settings and network calls for made-up markers and key patterns. Check settings that a framework publishes automatically because of their name.
- **Project settings:** Values that are public on purpose, such as a public key, and the restrictions on each one.
- **Implementation:** Move the call to a server route that checks the user, the permitted action and the limits. List every value the client may receive and fail the build when another appears. Hiding or scrambling a value in the app does not protect it. If a provider's client key is meant to be public, limit it by app, address and permitted service. If a real secret has already been shipped, follow SEC-009-009.
- **Tests:**
  - `P1` The client completes the action through the server without receiving the secret.
  - `N1` A made-up server secret is missing from the built client, source maps and responses.
  - `N2` Adding a value outside the public list makes the build check fail.
  - `N3` The access test refuses the server route for users without permission.

#### دری

- **نیازمندی:** صفحهٔ وب، برنامهٔ موبایل، برنامهٔ دسکتاپ یا افزونهٔ مرورگر نباید راز داشته باشد. کاری که راز می‌خواهد باید از طریق سرور انجام شود.
- **زمان کاربرد:** زمانی که پروژه برنامه‌ای دارد که کاربران دریافت می‌کنند.
- **بررسی:** برنامه را محلی بسازید و نتیجه، source map، تنظیمات و درخواست‌های شبکه را برای نشانهٔ ساختگی و الگوی کلید جستجو کنید. تنظیماتی را که framework به دلیل نام آن خودکار نشر می‌کند ببینید.
- **تنظیمات پروژه:** مقدارهایی که عمداً عمومی‌اند، مانند کلید عمومی، و محدودیت هر کدام.
- **تطبیق:** فراخوانی را به مسیر سروری ببرید که کاربر، عمل مجاز و حدها را بررسی می‌کند. هر مقداری را که برنامه گرفته می‌تواند فهرست کنید و با ظاهرشدن مقدار دیگر build را ناکام سازید. پنهان‌کردن یا درهم‌ساختن مقدار در برنامه محافظت نیست. اگر کلید سمت کاربر ارائه‌دهنده برای عمومی‌بودن ساخته شده، آن را به برنامه، آدرس و خدمت مجاز محدود کنید. اگر راز واقعی قبلاً نشر شده، SEC-009-009 را اجرا کنید.
- **آزمایش‌ها:**
  - `P1` برنامه عمل را از طریق سرور و بدون دریافت راز تکمیل می‌کند.
  - `N1` راز ساختگی سرور در برنامهٔ ساخته‌شده، source map و پاسخ‌ها نیست.
  - `N2` افزودن مقدار خارج از فهرست عمومی بررسی build را ناکام می‌سازد.
  - `N3` در آزمایش دسترسی، کاربر بدون صلاحیت از مسیر سرور رد می‌شود.

### SEC-009-006 — Redaction in logs, builds and reports / پنهان‌سازی در لاگ، build و گزارش

**Baseline / سطح پایه:** High (approved / تأییدشده) — logs and reports are read by many people and tools. / لاگ و گزارش را اشخاص و ابزارهای زیادی می‌خوانند.

#### English

- **Requirement:** Secrets must not appear in logs, errors, monitoring, crash reports, build output, screenshots, support tools or AI prompts and reports.
- **Applies when:** The project records, builds, monitors or reports anything.
- **Audit:** Send a made-up secret through sign-in, errors, outgoing calls and builds in a local test, then search every output for it. Check debug mode, full request logging and address query text.
- **Project settings:** Field names to hide, output places, and what to do when a secret has already been recorded.
- **Implementation:** Do not record the value in the first place; record a name or short reference. Add a shared filter for known fields and headers as a second barrier. Keep secrets out of web addresses. Turn off full request logging in production settings. Hide values in build tools, but do not rely only on their automatic hiding. The general log rule is in [SEC-016](SEC-016-logging-alerts.md).
- **Tests:**
  - `P1` Normal events are recorded with enough detail to investigate.
  - `N1` A made-up secret is missing from logs, errors, monitoring and build output.
  - `N2` It is also missing when it is inside nested data, a header, an address or an exception.
  - `N3` An audit report shows only the kind and location of a found secret.

#### دری

- **نیازمندی:** راز نباید در لاگ، خطا، نظارت، گزارش خرابی، خروجی build، تصویر صفحه، ابزار پشتیبانی یا prompt و گزارش هوش مصنوعی دیده شود.
- **زمان کاربرد:** زمانی که پروژه چیزی را ثبت، build، نظارت یا گزارش می‌کند.
- **بررسی:** در آزمایش محلی راز ساختگی را از ورود، خطا، فراخوانی خروجی و build بگذرانید و سپس هر خروجی را برای آن جستجو کنید. حالت debug، ثبت کامل درخواست و متن query آدرس را ببینید.
- **تنظیمات پروژه:** نام فیلدهای قابل پنهان‌سازی، محل‌های خروجی، و کار لازم اگر راز قبلاً ثبت شده باشد.
- **تطبیق:** در قدم اول مقدار را ثبت نکنید؛ نام یا مرجع کوتاه را ثبت کنید. فیلتر مشترک برای فیلد و header شناخته‌شده را به‌عنوان مانع دوم بیفزایید. راز را در آدرس وب نگذارید. ثبت کامل درخواست را در تنظیمات محیط اصلی خاموش کنید. مقدار را در ابزار build پنهان کنید، اما تنها به پنهان‌سازی خودکار آن تکیه نکنید. قانون عمومی لاگ در [SEC-016](SEC-016-logging-alerts.md) است.
- **آزمایش‌ها:**
  - `P1` رویداد عادی با جزئیات کافی برای بررسی ثبت می‌شود.
  - `N1` راز ساختگی در لاگ، خطا، نظارت و خروجی build نیست.
  - `N2` راز ساختگی در معلومات تودرتو، header، آدرس یا exception هم دیده نمی‌شود.
  - `N3` گزارش بررسی تنها نوع و محل راز پیداشده را نشان می‌دهد.

### SEC-009-007 — Automated secret detection / تشخیص خودکار اسرار

**Baseline / سطح پایه:** High (approved / تأییدشده) — people miss secrets, so a tool must also check. / اشخاص راز را نادیده می‌گیرند، پس ابزار هم باید بررسی کند.

#### English

- **Requirement:** An approved automated check must look for secrets before code is shared and again in the build process. A found secret must stop the change until a person decides.
- **Applies when:** The project has source code. This control always applies.
- **Audit:** Check that the tool runs for every branch and developer, what it skips, who can turn it off and how ignored results are approved. Place a made-up secret in a local copy to prove that it works.
- **Project settings:** Approved tool and where it runs, custom patterns, ignored results with reason and end date, and who decides. Installing or connecting a tool needs separate approval.
- **Implementation:** Prefer a tool that works offline. Run it before each commit as a quick help and again in a place that a developer cannot skip. Show only the kind and location in its output. Record each ignored result by exact place, with a reason, instead of skipping a whole folder. Check the full history once when the tool is introduced.
- **Tests:**
  - `P1` A clean change passes.
  - `N1` A made-up secret stops the change, and the output does not show its value.
  - `N2` Skipping the local check does not skip the shared check.
  - `N3` An ignored result does not hide a new made-up secret in the same file.

#### دری

- **نیازمندی:** بررسی خودکار تأییدشده باید پیش از شریک‌سازی کد و دوباره در روند build راز را جستجو کند. راز پیداشده باید تغییر را تا تصمیم یک شخص متوقف کند.
- **زمان کاربرد:** زمانی که پروژه کد دارد. این کنترول همیشه کاربرد دارد.
- **بررسی:** ببینید ابزار برای هر شاخه و توسعه‌دهنده اجرا می‌شود، چه چیزی را نمی‌بیند، چه کسی آن را خاموش کرده می‌تواند و نتیجهٔ نادیده‌گرفته‌شده چگونه تأیید می‌شود. راز ساختگی را در کاپی محلی بگذارید تا کارکرد آن ثابت شود.
- **تنظیمات پروژه:** ابزار تأییدشده و محل اجرای آن، الگوی خاص، نتیجهٔ نادیده‌گرفته‌شده با دلیل و تاریخ پایان، و شخص تصمیم‌گیرنده. نصب یا اتصال ابزار به تأیید جداگانه نیاز دارد.
- **تطبیق:** ابزاری را ترجیح دهید که بدون انترنت کار می‌کند. آن را پیش از هر commit برای کمک سریع و دوباره در محلی که توسعه‌دهنده از آن گذشته نمی‌تواند اجرا کنید. در خروجی تنها نوع و محل را نشان دهید. هر نتیجهٔ نادیده‌گرفته‌شده را با محل دقیق و دلیل ثبت کنید، نه اینکه تمام پوشه را کنار بگذارید. هنگام معرفی ابزار، تمام تاریخچه را یک بار بررسی کنید.
- **آزمایش‌ها:**
  - `P1` تغییر پاک موفق می‌شود.
  - `N1` راز ساختگی تغییر را متوقف می‌کند و خروجی مقدار آن را نشان نمی‌دهد.
  - `N2` گذشتن از بررسی محلی، بررسی مشترک را دور نمی‌زند.
  - `N3` نتیجهٔ نادیده‌گرفته‌شده راز ساختگی جدید در همان فایل را پنهان نمی‌کند.

### SEC-009-008 — Rotation and revocation / تعویض و باطل‌سازی

**Baseline / سطح پایه:** High (approved / تأییدشده) — a secret that cannot be replaced stays useful to a thief. / رازی که تعویض نمی‌شود برای دزد مفید می‌ماند.

#### English

- **Requirement:** Every secret must have a tested way to be replaced and cancelled. It must be replaced at the approved time, and at once when it is exposed or a person with access leaves.
- **Applies when:** The project uses any long-lived secret.
- **Audit:** Ask for the steps and last date for each secret. Look for secrets with no end date, services that need a code change to use a new value, and old values that still work.
- **Project settings:** Replacement period for each kind, overlap time, person responsible, and events that need immediate replacement.
- **Implementation:** Allow the new and old values to work together for a short approved time, then cancel the old one. Load a new value without changing code. Practice the steps with test secrets. Confirm that the old value is refused; creating a new one is not enough. Live replacement needs separate approval and is done by a person.
- **Tests:**
  - `P1` A test secret is replaced while the service keeps working as approved.
  - `N1` The old value is refused after the overlap.
  - `N2` An emergency replacement cancels the old value without an overlap.
  - `N3` A failed replacement does not leave the service using a sample or empty value.

#### دری

- **نیازمندی:** هر راز باید روش آزمایش‌شدهٔ تعویض و باطل‌کردن داشته باشد. باید در زمان تأییدشده، و هنگام افشا یا خروج شخص دارای دسترسی فوراً تعویض شود.
- **زمان کاربرد:** زمانی که پروژه راز طولانی‌مدت دارد.
- **بررسی:** مراحل و تاریخ آخرین تعویض هر راز را بخواهید. راز بدون تاریخ پایان، خدمتی که برای مقدار جدید تغییر کد می‌خواهد، و مقدار قبلی که هنوز کار می‌کند را جستجو کنید.
- **تنظیمات پروژه:** فاصلهٔ تعویض هر نوع، مدت هم‌پوشانی، شخص مسئول، و رویدادهایی که تعویض فوری می‌خواهند.
- **تطبیق:** مقدار جدید و قبلی را برای مدت کوتاه تأییدشده باهم فعال بگذارید و سپس قبلی را باطل کنید. مقدار جدید را بدون تغییر کد بارگذاری کنید. مراحل را با راز آزمایشی تمرین کنید. تأیید کنید که مقدار قبلی رد می‌شود؛ ساختن مقدار جدید کافی نیست. تعویض راز فعال به تأیید جداگانه نیاز دارد و یک شخص آن را انجام می‌دهد.
- **آزمایش‌ها:**
  - `P1` راز آزمایشی تعویض می‌شود و خدمت مطابق تصمیم به کار ادامه می‌دهد.
  - `N1` مقدار قبلی پس از هم‌پوشانی رد می‌شود.
  - `N2` تعویض اضطراری مقدار قبلی را بدون هم‌پوشانی باطل می‌کند.
  - `N3` تعویض ناکام خدمت را با مقدار نمونه یا خالی رها نمی‌کند.

### SEC-009-009 — Exposure response / پاسخ به افشا

**Baseline / سطح پایه:** High (approved / تأییدشده) — every hour of delay gives an attacker more time. / هر ساعت تأخیر به مهاجم وقت بیشتر می‌دهد.

#### English

- **Requirement:** The project must have approved, practiced steps for an exposed secret: report, cancel, replace, check for misuse and remove the cause.
- **Applies when:** The project uses any secret.
- **Audit:** Walk through a made-up case with the developer, such as a key in a commit or shipped app. Check who is called, who can act outside working hours and how use of the secret is examined.
- **Project settings:** Contacts and backup person, target time for each kind of secret, places to check for misuse, and who decides whether to inform customers.
- **Implementation:** Treat a secret as exposed when it reached a place where unapproved people or tools could read it. Limit or cancel it first, then replace it and clean up. Check the provider's and project's records from the first possible exposure. Record the actions and times without the value. Fix the cause and search for the same mistake elsewhere. An agent only reports and advises; it does not touch the live secret. Incident records are covered in [SEC-016](SEC-016-logging-alerts.md).
- **Tests:**
  - `P1` A practice with a made-up secret completes every step within the approved time.
  - `N1` The exposed test value is refused everywhere it was used.
  - `N2` The practice record and messages do not contain the value.
  - `N3` The steps still work when the main contact is unavailable.

#### دری

- **نیازمندی:** پروژه باید برای راز افشاشده مراحل تأییدشده و تمرین‌شده داشته باشد: گزارش، باطل‌سازی، تعویض، بررسی سوءاستفاده و رفع علت.
- **زمان کاربرد:** زمانی که پروژه راز دارد.
- **بررسی:** یک حالت ساختگی، مانند کلید در commit یا برنامهٔ نشرشده، را با توسعه‌دهنده مرور کنید. ببینید با چه کسی تماس گرفته می‌شود، چه کسی بیرون از ساعت کار اقدام کرده می‌تواند و استفاده از راز چگونه بررسی می‌شود.
- **تنظیمات پروژه:** تماس‌ها و شخص جایگزین، زمان هدف برای هر نوع راز، محل بررسی سوءاستفاده، و شخص تصمیم‌گیرنده دربارهٔ اطلاع به مشتریان.
- **تطبیق:** رازی را که به محل قابل خواندن برای شخص یا ابزار تأییدنشده رسیده افشاشده بشمارید. اول آن را محدود یا باطل، سپس تعویض و پاک‌سازی کنید. ثبت‌های ارائه‌دهنده و پروژه را از اولین زمان ممکن افشا بررسی کنید. کارها و زمان را بدون مقدار ثبت کنید. علت را رفع و همان اشتباه را در جاهای دیگر جستجو کنید. ایجنت تنها گزارش و مشوره می‌دهد و به راز فعال دست نمی‌زند. ثبت رویداد امنیتی در [SEC-016](SEC-016-logging-alerts.md) است.
- **آزمایش‌ها:**
  - `P1` تمرین با راز ساختگی همهٔ مراحل را در زمان تأییدشده تکمیل می‌کند.
  - `N1` مقدار آزمایشی افشاشده در هر محل استفاده رد می‌شود.
  - `N2` ثبت و پیام‌های تمرین مقدار راز را ندارند.
  - `N3` مراحل در نبود شخص اصلی هم کار می‌کنند.
