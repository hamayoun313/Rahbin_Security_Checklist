# SEC-011 — Web Application Security / امنیت برنامهٔ وب

**Version / نسخه:** 0.9.4-draft · **Status / وضعیت:** approved, baselines approved / تأییدشده، سطوح پایه تأییدشده

## Overview / معرفی

### English

**Purpose.** Protect users in the browser from hostile scripts, other websites and unsafe site settings.

**Applies to** any project with pages, a web client or content shown in a browser, including admin pages. Mark a control `not_applicable`, with evidence, when the project has no such function.

**Rules for every control**

- Browser protections are an extra barrier. The server must still check sign-in, permission and input.
- Choose settings that fit the real application. Do not copy a header that breaks an approved function; test the main pages after each change.
- Test on a local or approved test site with harmless markers. Never test a live site or another company's site.
- Output encoding belongs to [SEC-007](SEC-007-input-injection.md), cookies and token storage to [SEC-004](SEC-004-sessions.md) and uploaded files to [SEC-008](SEC-008-file-upload.md).

**Exceptions.** Turning off a protection whose baseline is Critical needs the [two-person exception](../workflows/finding-approval.md).

**Reporting.** Follow [Security audit](../workflows/security-audit.md) and [Severity scoring](../guides/severity-scoring.md). Sources are in the [source map](../references/source-map.md).

### دری

**هدف.** محافظت کاربران در مرورگر از اسکریپت مخرب، سایت‌های دیگر و تنظیمات غیرمصون سایت.

**کاربرد** برای هر پروژه‌ای که صفحه، برنامهٔ وب یا محتوای قابل نمایش در مرورگر دارد، به‌شمول صفحات مدیر. اگر پروژه چنین وظیفه‌ای ندارد، کنترول را با شواهد `not_applicable` ثبت کنید.

**قوانین برای همهٔ کنترول‌ها**

- محافظت مرورگر مانع اضافی است. سرور باید باز هم ورود، صلاحیت و ورودی را بررسی کند.
- تنظیمات مناسب برنامهٔ واقعی را انتخاب کنید. headerی را که وظیفهٔ تأییدشده را خراب می‌کند کاپی نکنید و پس از هر تغییر صفحات اصلی را آزمایش کنید.
- در سایت محلی یا آزمایشی تأییدشده و با نشانهٔ بی‌ضرر آزمایش کنید. هرگز سایت زنده یا سایت شرکت دیگر را آزمایش نکنید.
- رمزبندی خروجی مربوط به [SEC-007](SEC-007-input-injection.md)، کوکی و ذخیرهٔ توکن مربوط به [SEC-004](SEC-004-sessions.md) و فایل بارگذاری‌شده مربوط به [SEC-008](SEC-008-file-upload.md) است.

**استثناها.** غیرفعال‌کردن محافظتی که سطح پایهٔ آن Critical است به [استثنای دو نفره](../workflows/finding-approval.md) نیاز دارد.

**گزارش.** [بررسی امنیتی](../workflows/security-audit.md) و [نمره‌دهی شدت خطر](../guides/severity-scoring.md) را رعایت کنید. منابع در [نقشهٔ منابع](../references/source-map.md) هستند.

## Controls / کنترول‌ها

### SEC-011-001 — Cross-site scripting prevention / جلوگیری از XSS

**Baseline / سطح پایه:** High (approved / تأییدشده) — a hostile script can act as the signed-in user. / اسکریپت مخرب می‌تواند به‌جای کاربر واردشده عمل کند.

#### English

- **Requirement:** Outside data must never run as a script in any page. This includes scripts that change the page in the browser as well as pages built on the server.
- **Applies when:** The project shows any outside or stored data in a browser.
- **Audit:** Follow outside values into the page: server templates, browser code, web addresses, messages between windows and stored content. Look for functions that insert raw HTML, run text as code or set a link without checking it.
- **Project settings:** Any approved place where raw HTML is needed, and supported browsers.
- **Implementation:** Follow SEC-007-005 for encoding. In browser code, set text with text functions, not HTML functions. Check link and image addresses for approved types. Check the sender of messages from other windows. Add an automated code check for unsafe functions, and require review for each approved use.
- **Tests:**
  - `P1` Names and comments with symbols and Dari text display correctly.
  - `N1` A harmless script marker from a form, web address or stored record appears as text and does not run.
  - `N2` The same marker does not run on admin, error, search and email preview pages.
  - `N3` A message from an unapproved window or site is ignored.

#### دری

- **نیازمندی:** معلومات بیرونی هرگز نباید در صفحه به‌صورت اسکریپت اجرا شود. این شامل اسکریپتی که صفحه را در مرورگر تغییر می‌دهد و صفحهٔ ساخته‌شده در سرور است.
- **زمان کاربرد:** زمانی که پروژه معلومات بیرونی یا ذخیره‌شده را در مرورگر نشان می‌دهد.
- **بررسی:** مقدار بیرونی را تا صفحه دنبال کنید: قالب سرور، کد مرورگر، آدرس وب، پیام میان پنجره‌ها و محتوای ذخیره‌شده. تابعی را که HTML خام می‌گذارد، متن را به‌صورت کد اجرا می‌کند یا لینک را بدون بررسی تعیین می‌کند جستجو کنید.
- **تنظیمات پروژه:** محل تأییدشده‌ای که HTML خام نیاز دارد، و مرورگرهای پشتیبانی‌شده.
- **تطبیق:** برای رمزبندی SEC-007-005 را رعایت کنید. در کد مرورگر، متن را با تابع متن بگذارید، نه تابع HTML. آدرس لینک و تصویر را برای نوع تأییدشده بررسی کنید. فرستندهٔ پیام از پنجرهٔ دیگر را بررسی کنید. بررسی خودکار کد برای تابع غیرمصون بیفزایید و برای هر استفادهٔ تأییدشده مرور بخواهید.
- **آزمایش‌ها:**
  - `P1` نام و نظر دارای نشانه و متن دری درست نمایش می‌یابد.
  - `N1` نشانهٔ بی‌ضرر اسکریپت از فورم، آدرس وب یا ثبت ذخیره‌شده به‌صورت متن دیده می‌شود و اجرا نمی‌شود.
  - `N2` همان نشانه در صفحهٔ مدیر، خطا، جستجو و پیش‌نمایش ایمیل اجرا نمی‌شود.
  - `N3` پیام از پنجره یا سایت تأییدنشده نادیده گرفته می‌شود.

### SEC-011-002 — Untrusted HTML and rich content / HTML و محتوای غیرقابل اعتماد

**Baseline / سطح پایه:** High (approved / تأییدشده) — formatted content can hide a script or a false form. / محتوای قالب‌بندی‌شده می‌تواند اسکریپت یا فورم جعلی را پنهان کند.

#### English

- **Requirement:** HTML or other rich content from outside must be cleaned with a maintained library and a short approved list before it is shown. Content that must stay active must be separated from the site.
- **Applies when:** Users, partners or outside systems can supply HTML, Markdown, SVG, embedded pages or text from an editor.
- **Audit:** Find each editor, import, preview and embed. Check which tags and attributes pass, where cleaning happens and whether anything changes the content afterwards. Check old stored content too.
- **Project settings:** Allowed tags, attributes and embed providers, and how links and images behave.
- **Implementation:** Clean the content as close as possible to showing it, using the same rules everywhere. Remove scripts, event attributes, forms and page-wide styles unless approved. Do not edit the cleaned result as text. Show active content in a restricted frame from a separate address. Update the cleaning library and check old content after a rule change.
- **Tests:**
  - `P1` Approved formatting, links and images still work.
  - `N1` Harmless markers in scripts, event attributes and script links are removed or shown as text.
  - `N2` Broken or nested tags do not avoid the cleaning.
  - `N3` Embedded content cannot read the site's cookies, storage or page.

#### دری

- **نیازمندی:** HTML یا محتوای غنی بیرونی باید پیش از نمایش با کتابخانهٔ نگهداری‌شده و فهرست کوتاه تأییدشده پاک شود. محتوایی که باید فعال بماند باید از سایت جدا باشد.
- **زمان کاربرد:** زمانی که کاربر، شریک یا سیستم بیرونی HTML، Markdown، SVG، صفحهٔ embed یا متن ویرایشگر داده می‌تواند.
- **بررسی:** هر ویرایشگر، واردکردن، پیش‌نمایش و embed را پیدا کنید. ببینید کدام tag و attribute می‌گذرد، پاک‌سازی در کجا انجام می‌شود و آیا محتوا پس از آن تغییر می‌کند. محتوای ذخیره‌شدهٔ قدیمی را هم ببینید.
- **تنظیمات پروژه:** tag، attribute و ارائه‌دهندهٔ embed مجاز، و رفتار لینک و تصویر.
- **تطبیق:** محتوا را تا حد امکان نزدیک به نمایش و در همه‌جا با یک قانون پاک کنید. اسکریپت، attribute رویداد، فورم و style تمام صفحه را بدون تأیید حذف کنید. نتیجهٔ پاک‌شده را به‌صورت متن ویرایش نکنید. محتوای فعال را در frame محدود از آدرس جدا نشان دهید. کتابخانه را به‌روز و پس از تغییر قانون محتوای قدیمی را بررسی کنید.
- **آزمایش‌ها:**
  - `P1` قالب‌بندی، لینک و تصویر تأییدشده کار می‌کند.
  - `N1` نشانهٔ بی‌ضرر در اسکریپت، attribute رویداد و لینک اسکریپت حذف یا به‌صورت متن دیده می‌شود.
  - `N2` tag خراب یا تودرتو پاک‌سازی را دور نمی‌زند.
  - `N3` محتوای embed نمی‌تواند کوکی، ذخیره یا صفحهٔ سایت را بخواند.

### SEC-011-003 — Cross-site request forgery prevention / جلوگیری از CSRF

**Baseline / سطح پایه:** High (approved / تأییدشده) — another site could make the user's browser perform an action. / سایت دیگر می‌تواند مرورگر کاربر را به انجام عمل وادار کند.

#### English

- **Requirement:** Every request that changes something and relies on a cookie or other automatic sign-in must prove that it came from the project's own pages.
- **Applies when:** The browser sends the session automatically. A client that adds its own token to each request may be not applicable, with evidence.
- **Audit:** List actions that change data, including sign-in, sign-out, settings and uploads. Look for changes made by a simple link, routes left out of the protection and rules that are off for one content type.
- **Project settings:** Protection method, approved sites that may send requests, and any exception such as a signed webhook.
- **Implementation:** Use the framework's built-in protection. Never change data on a GET request. Use a token tied to the session or an equally strong method, and check the request's origin as well. Set SameSite as SEC-004-007 states, but do not rely on it alone. Ask for fresh proof of identity for the most sensitive actions, as in SEC-002-008.
- **Tests:**
  - `P1` The project's own form completes the action.
  - `N1` The same request from a local page on another origin is refused, with no change.
  - `N2` A missing, wrong or other user's token is refused.
  - `N3` A GET request does not change data.
  - `N4` Changing the content type or method does not avoid the check.

#### دری

- **نیازمندی:** هر درخواستی که چیزی را تغییر می‌دهد و به کوکی یا ورود خودکار وابسته است باید ثابت کند که از صفحات خود پروژه آمده است.
- **زمان کاربرد:** زمانی که مرورگر نشست را خودکار می‌فرستد. برنامه‌ای که خودش توکن را به هر درخواست می‌افزاید با شواهد می‌تواند غیرقابل تطبیق باشد.
- **بررسی:** عملیات تغییردهنده را فهرست کنید، به‌شمول ورود، خروج، تنظیمات و بارگذاری. تغییر با لینک ساده، مسیر بیرون‌مانده از محافظت و قانون خاموش‌شده برای یک نوع محتوا را جستجو کنید.
- **تنظیمات پروژه:** روش محافظت، سایت‌های مجاز برای فرستادن درخواست، و استثنایی مانند webhook امضاشده.
- **تطبیق:** از محافظت داخلی framework استفاده کنید. هرگز با درخواست GET معلومات را تغییر ندهید. توکن وصل به نشست یا روش به همان اندازه قوی را استفاده و origin درخواست را هم بررسی کنید. SameSite را مطابق SEC-004-007 تعیین کنید، اما تنها به آن تکیه نکنید. برای حساس‌ترین عملیات مانند SEC-002-008 اثبات تازهٔ هویت بخواهید.
- **آزمایش‌ها:**
  - `P1` فورم خود پروژه عمل را تکمیل می‌کند.
  - `N1` همان درخواست از صفحهٔ محلی با origin دیگر بدون هیچ تغییر رد می‌شود.
  - `N2` توکن ناموجود، نادرست یا مربوط به کاربر دیگر رد می‌شود.
  - `N3` درخواست GET معلومات را تغییر نمی‌دهد.
  - `N4` تغییر نوع محتوا یا روش درخواست بررسی را دور نمی‌زند.

### SEC-011-004 — Cross-origin access (CORS) / دسترسی میان‌دامنه‌ای (CORS)

**Baseline / سطح پایه:** High (approved / تأییدشده) — a wide rule lets another site read private answers. / قانون باز به سایت دیگر اجازهٔ خواندن پاسخ خصوصی می‌دهد.

#### English

- **Requirement:** Only listed sites may read the project's responses from a browser. Private responses must never be open to every site.
- **Applies when:** Pages on another origin call the project's API, or any cross-origin setting exists.
- **Audit:** Read the settings in code, gateway and storage. Look for a rule that repeats any sender's origin, accepts null, matches part of a name or allows every subdomain. CORS does not stop requests; it only limits reading, so check permission separately.
- **Project settings:** Exact approved origins, methods and headers for each environment, and whether sign-in data may be sent.
- **Implementation:** Compare the full origin with an exact list. Keep test addresses out of production settings. Allow sign-in data only for origins that need it. Limit methods and headers. Tell caches that the answer depends on the origin. Check the origin of WebSocket connections too, because CORS does not cover them.
- **Tests:**
  - `P1` An approved origin reads the response.
  - `N1` An unlisted, null or similar-looking origin receives no permission to read.
  - `N2` A private response never allows every origin.
  - `N3` A WebSocket connection from an unapproved origin is refused.

#### دری

- **نیازمندی:** تنها سایت‌های فهرست‌شده اجازه دارند پاسخ پروژه را از مرورگر بخوانند. پاسخ خصوصی هرگز نباید برای هر سایت باز باشد.
- **زمان کاربرد:** زمانی که صفحهٔ origin دیگر API پروژه را فرا می‌خواند یا تنظیم میان‌دامنه‌ای وجود دارد.
- **بررسی:** تنظیمات را در کد، gateway و محل ذخیره بخوانید. قانونی را که origin هر فرستنده را تکرار می‌کند، null را می‌پذیرد، بخشی از نام را مقایسه یا هر زیردامنه را اجازه می‌دهد جستجو کنید. CORS درخواست را متوقف نمی‌کند و تنها خواندن را محدود می‌سازد؛ پس صلاحیت را جدا بررسی کنید.
- **تنظیمات پروژه:** origin، روش و header دقیق تأییدشده برای هر محیط، و اجازهٔ فرستادن معلومات ورود.
- **تطبیق:** origin کامل را با فهرست دقیق مقایسه کنید. آدرس آزمایشی را در تنظیمات محیط اصلی نگذارید. معلومات ورود را تنها برای origin نیازمند اجازه دهید. روش و header را محدود کنید. به cache بگویید که پاسخ به origin وابسته است. origin اتصال WebSocket را هم بررسی کنید، زیرا CORS آن را پوشش نمی‌دهد.
- **آزمایش‌ها:**
  - `P1` origin تأییدشده پاسخ را می‌خواند.
  - `N1` origin فهرست‌نشده، null یا مشابه اجازهٔ خواندن نمی‌گیرد.
  - `N2` پاسخ خصوصی هرگز همهٔ originها را اجازه نمی‌دهد.
  - `N3` اتصال WebSocket از origin تأییدنشده رد می‌شود.

### SEC-011-005 — Content security policy / پالیسی امنیت محتوا (CSP)

**Baseline / سطح پایه:** Medium (approved / تأییدشده) — it limits harm when another protection fails. / وقتی محافظت دیگر ناکام شود، زیان را محدود می‌کند.

#### English

- **Requirement:** Pages must send a content security policy that allows only the scripts and other sources the project needs. The policy does not replace SEC-011-001.
- **Applies when:** The project serves HTML pages.
- **Audit:** Read the policy on the main, admin and error pages. Look for rules that allow any inline script, text run as code or every address. Compare the listed sources with those really used.
- **Project settings:** Approved sources, reason for each exception, whether the policy is only reporting or enforced, and where reports go. Reports may contain private addresses.

#### دری

- **نیازمندی:** صفحات باید پالیسی امنیت محتوا بفرستند که تنها اسکریپت و منابع لازم پروژه را اجازه دهد. این پالیسی جای SEC-011-001 را نمی‌گیرد.
- **زمان کاربرد:** زمانی که پروژه صفحهٔ HTML ارائه می‌کند.
- **بررسی:** پالیسی را در صفحات اصلی، مدیر و خطا بخوانید. قانونی را که هر اسکریپت داخلی، اجرای متن به‌صورت کد یا هر آدرس را اجازه می‌دهد جستجو کنید. منابع فهرست‌شده را با منابع واقعی مقایسه کنید.
- **تنظیمات پروژه:** منابع تأییدشده، دلیل هر استثنا، گزارشی یا اجرایی‌بودن پالیسی، و مقصد گزارش‌ها. گزارش می‌تواند آدرس خصوصی داشته باشد.

### SEC-011-006 — Security headers and framing / headerهای امنیتی و قاب‌گیری

**Baseline / سطح پایه:** Medium (approved / تأییدشده) — missing headers leave the browser's weaker defaults in place. / نبود header حالت پیش‌فرض ضعیف‌تر مرورگر را باقی می‌گذارد.

#### English

- **Requirement:** Pages must use suitable security headers: no guessing of file types, limited sharing of the page address, limited device features and control over which sites may place the page in a frame.
- **Applies when:** The project serves pages or files to a browser.
- **Audit:** Check headers on pages, files, redirects and errors in a local run. Place a sensitive page in a frame from another local origin and see whether it opens. Look for headers set in one layer and removed in another.
- **Project settings:** Sites allowed to frame the page, device features needed, and address-sharing rule. HTTPS rules are in SEC-010-002.

#### دری

- **نیازمندی:** صفحات باید header امنیتی مناسب داشته باشند: حدس‌نزدن نوع فایل، اشتراک محدود آدرس صفحه، قابلیت محدود دستگاه، و کنترول سایت‌هایی که صفحه را در frame می‌گذارند.
- **زمان کاربرد:** زمانی که پروژه صفحه یا فایل به مرورگر می‌دهد.
- **بررسی:** headerهای صفحه، فایل، تغییر مسیر و خطا را در اجرای محلی ببینید. صفحهٔ حساس را در frame از origin محلی دیگر بگذارید و ببینید باز می‌شود یا نه. headerی را که در یک لایه گذاشته و در لایهٔ دیگر حذف می‌شود جستجو کنید.
- **تنظیمات پروژه:** سایت‌های مجاز برای frame، قابلیت‌های لازم دستگاه، و قانون اشتراک آدرس. قوانین HTTPS در SEC-010-002 است.

### SEC-011-007 — Safe redirects / تغییر مسیر مصون

**Baseline / سطح پایه:** Medium (approved / تأییدشده) — a trusted address can lead users to a false page. / آدرس قابل اعتماد می‌تواند کاربر را به صفحهٔ جعلی ببرد.

#### English

- **Requirement:** The project must redirect only to its own approved pages or listed outside sites. Outside data must not choose the full destination.
- **Applies when:** The project redirects after sign-in, sign-out, payment, language change or a link click.
- **Audit:** Find redirects on the server and in browser code. Try local test values with a full outside address, two slashes, encoded characters and a script address. Check that tokens are not added to the destination.
- **Project settings:** Approved destinations, default page when a value is refused, and any warning page for outside links.

#### دری

- **نیازمندی:** پروژه باید تنها به صفحات تأییدشدهٔ خود یا سایت‌های بیرونی فهرست‌شده تغییر مسیر دهد. معلومات بیرونی نباید مقصد کامل را تعیین کند.
- **زمان کاربرد:** زمانی که پروژه پس از ورود، خروج، پرداخت، تغییر زبان یا کلیک لینک تغییر مسیر می‌دهد.
- **بررسی:** تغییر مسیر را در سرور و کد مرورگر پیدا کنید. مقدار آزمایشی محلی با آدرس کامل بیرونی، دو خط مورب، نویسهٔ رمزبندی‌شده و آدرس اسکریپت را امتحان کنید. ببینید که توکن به مقصد افزوده نمی‌شود.
- **تنظیمات پروژه:** مقصدهای تأییدشده، صفحهٔ پیش‌فرض هنگام رد، و صفحهٔ هشدار برای لینک بیرونی.

### SEC-011-008 — Third-party scripts / اسکریپت‌های بیرونی

**Baseline / سطح پایه:** High (approved / تأییدشده) — an outside script has the same power as the site's own code. / اسکریپت بیرونی همان قدرت کد خود سایت را دارد.

#### English

- **Requirement:** Every script from another company must be approved, limited to the pages that need it and protected from unnoticed change where possible.
- **Applies when:** Pages load scripts, styles, tags, widgets or analytics from outside.
- **Audit:** List all outside sources on each page in a local run, including those loaded by a tag manager. Check what data they can read and whether they appear on sign-in, account and payment pages.
- **Project settings:** Approved providers, purpose, pages, data they receive, owner, and removal date. Privacy rules are in [SEC-019](SEC-019-privacy.md).
- **Implementation:** Prefer a reviewed copy served by the project. For a fixed outside file, state the exact version and an integrity value. If a provider changes its file often, isolate it in a restricted frame or accept the risk through an approved decision. Keep unneeded scripts away from pages with passwords, private data or payments. Limit who can change a tag manager, and review its changes like code.
- **Tests:**
  - `P1` An approved script loads on its approved page.
  - `N1` A file with a changed integrity value does not run.
  - `N2` An unlisted source fails an automated check or is blocked by the enforced policy.
  - `N3` Sign-in, account and payment pages load no unapproved outside script.

#### دری

- **نیازمندی:** هر اسکریپت شرکت دیگر باید تأیید، به صفحات نیازمند محدود و در صورت امکان از تغییر بی‌خبر محافظت شود.
- **زمان کاربرد:** زمانی که صفحه اسکریپت، style، tag، widget یا ابزار تحلیل بیرونی را بارگذاری می‌کند.
- **بررسی:** همهٔ منابع بیرونی هر صفحه را در اجرای محلی فهرست کنید، به‌شمول آنچه tag manager بارگذاری می‌کند. ببینید چه معلوماتی را خوانده می‌توانند و آیا در صفحهٔ ورود، حساب و پرداخت هستند.
- **تنظیمات پروژه:** ارائه‌دهندگان تأییدشده، هدف، صفحات، معلومات دریافتی، مالک، و تاریخ حذف. قوانین حریم خصوصی در [SEC-019](SEC-019-privacy.md) است.
- **تطبیق:** کاپی مرورشده‌ای را که پروژه ارائه می‌کند ترجیح دهید. برای فایل ثابت بیرونی، نسخهٔ دقیق و مقدار integrity را مشخص کنید. اگر ارائه‌دهنده فایل را زیاد تغییر می‌دهد، آن را در frame محدود جدا یا خطر را با تصمیم تأییدشده قبول کنید. اسکریپت غیرضروری را از صفحهٔ دارای رمز، معلومات خصوصی یا پرداخت دور نگه دارید. اشخاص مجاز برای تغییر tag manager را محدود و تغییر آن را مانند کد مرور کنید.
- **آزمایش‌ها:**
  - `P1` اسکریپت تأییدشده در صفحهٔ تأییدشدهٔ خود بارگذاری می‌شود.
  - `N1` فایلی که با مقدار integrity مطابقت ندارد اجرا نمی‌شود.
  - `N2` منبع فهرست‌نشده در بررسی خودکار ناکام یا توسط پالیسی اجرایی مسدود می‌شود.
  - `N3` صفحهٔ ورود، حساب و پرداخت اسکریپت بیرونی تأییدنشده ندارد.

### SEC-011-009 — Caching of private responses / cache پاسخ‌های خصوصی

**Baseline / سطح پایه:** High (approved / تأییدشده) — a saved private page can be shown to the next person. / صفحهٔ خصوصی ذخیره‌شده می‌تواند به شخص بعدی نشان داده شود.

#### English

- **Requirement:** Private responses must not be stored by shared caches, and must be stored in the browser only when approved.
- **Applies when:** The project has signed-in pages, private data or any cache, CDN or service worker.
- **Audit:** Check cache settings in the application, proxy, CDN and browser code. Request a private page as user A and then as user B through the local cache. Look for cache rules based only on the file ending, and for data left after sign-out.
- **Project settings:** Responses that may be cached, time, cache key parts, and data that may be kept for offline use.
- **Implementation:** Mark private responses so that they are not stored. Cache by an approved list of routes. Add everything that changes the answer, such as user, customer and language, to the cache key, or do not cache. Do not cache errors that contain private data. Clear private browser storage and offline copies at sign-out.
- **Tests:**
  - `P1` An approved public file is served from the cache.
  - `N1` User B and a signed-out visitor never receive user A's response.
  - `N2` A private address with a file ending added to it is not stored by a shared cache.
  - `N3` After sign-out, the back button and offline mode do not show private data.

#### دری

- **نیازمندی:** پاسخ خصوصی نباید در cache مشترک ذخیره شود و ذخیرهٔ آن در مرورگر تنها با تأیید مجاز است.
- **زمان کاربرد:** زمانی که پروژه صفحهٔ پس از ورود، معلومات خصوصی، cache، CDN یا service worker دارد.
- **بررسی:** تنظیمات cache را در برنامه، پراکسی، CDN و کد مرورگر ببینید. صفحهٔ خصوصی را به‌جای کاربر الف و سپس کاربر ب از cache محلی بخواهید. قانون cache تنها بر اساس پسوند فایل و معلومات باقی‌مانده پس از خروج را جستجو کنید.
- **تنظیمات پروژه:** پاسخ‌های قابل cache، مدت، بخش‌های کلید cache، و معلومات قابل نگهداری برای حالت آفلاین.
- **تطبیق:** پاسخ خصوصی را طوری علامت بزنید که ذخیره نشود. cache را با فهرست تأییدشدهٔ مسیرها تعیین کنید. هر چیزی را که پاسخ را تغییر می‌دهد، مانند کاربر، مشتری و زبان، در کلید cache بیفزایید یا cache نکنید. خطای دارای معلومات خصوصی را cache نکنید. هنگام خروج، ذخیرهٔ خصوصی مرورگر و کاپی آفلاین را پاک کنید.
- **آزمایش‌ها:**
  - `P1` فایل عمومی تأییدشده از cache ارائه می‌شود.
  - `N1` کاربر ب و بازدیدکنندهٔ واردنشده هرگز پاسخ کاربر الف را دریافت نمی‌کنند.
  - `N2` آدرس خصوصی با پسوند فایل اضافه‌شده در cache مشترک ذخیره نمی‌شود.
  - `N3` پس از خروج، دکمهٔ بازگشت و حالت آفلاین معلومات خصوصی را نشان نمی‌دهند.

### SEC-011-010 — Debug and production configuration / تنظیمات debug و محیط اصلی

**Baseline / سطح پایه:** High (approved / تأییدشده) — debug pages can reveal code, settings and secrets. / صفحهٔ debug می‌تواند کد، تنظیمات و اسرار را آشکار کند.

#### English

- **Requirement:** The production build must have debug tools, detailed errors, sample accounts and public source files turned off or removed.
- **Applies when:** The project has a web application or administration page that is deployed.
- **Audit:** Build with production settings locally. Look for debug mode, detailed errors, source maps, folder listing, sample pages, default accounts, backup files and hidden settings files in the public folder. Compare the settings of each environment.
- **Project settings:** Production settings, who may see source maps, and approved diagnostic pages.
- **Implementation:** Make the safe setting the default, and require a clear choice to turn debug on. Stop the production service if debug or a sample secret is on. Publish only a listed set of files. If source maps are needed for error reports, keep them private. Follow SEC-005-010 for test routes.
- **Tests:**
  - `P1` The production build works and shows a simple error page.
  - `N1` The production service does not start with debug on or a default account.
  - `N2` Source maps, settings, backup and repository files are missing from the public files.
  - `N3` A forced local error shows no code, path, query or secret.

#### دری

- **نیازمندی:** build محیط اصلی باید ابزار debug، خطای مفصل، حساب نمونه و فایل منبع عمومی را خاموش یا حذف کرده باشد.
- **زمان کاربرد:** زمانی که پروژه برنامهٔ وب یا صفحهٔ مدیر مستقرشده دارد.
- **بررسی:** با تنظیمات محیط اصلی به‌صورت محلی build کنید. حالت debug، خطای مفصل، source map، فهرست پوشه، صفحهٔ نمونه، حساب پیش‌فرض، فایل پشتیبان و فایل پنهان تنظیمات را در پوشهٔ عمومی جستجو کنید. تنظیمات محیط‌ها را مقایسه کنید.
- **تنظیمات پروژه:** تنظیمات محیط اصلی، اشخاص مجاز برای دیدن source map، و صفحهٔ تشخیصی تأییدشده.
- **تطبیق:** حالت مصون را پیش‌فرض بسازید و برای فعال‌کردن debug انتخاب روشن بخواهید. اگر debug یا راز نمونه فعال است، خدمت محیط اصلی را متوقف کنید. تنها فایل‌های فهرست‌شده را نشر کنید. اگر source map برای گزارش خطا لازم است، آن را خصوصی نگه دارید. برای مسیر آزمایشی SEC-005-010 را رعایت کنید.
- **آزمایش‌ها:**
  - `P1` build محیط اصلی کار می‌کند و صفحهٔ خطای ساده نشان می‌دهد.
  - `N1` خدمت محیط اصلی با debug فعال یا حساب پیش‌فرض آغاز نمی‌شود.
  - `N2` source map، تنظیمات، فایل پشتیبان و فایل مخزن در فایل‌های عمومی نیست.
  - `N3` خطای محلی ایجادشده کد، مسیر، پرس‌وجو یا راز را نشان نمی‌دهد.
