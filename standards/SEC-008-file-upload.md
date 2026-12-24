# SEC-008 — File Upload & Storage Security / امنیت بارگذاری و ذخیرهٔ فایل

**Version / نسخه:** 0.9.4-draft · **Status / وضعیت:** approved, baselines approved / تأییدشده، سطوح پایه تأییدشده

## Overview / معرفی

### English

**Purpose.** Accept only the files the project needs, keep them private and never let one harm the server or another user.

**Applies to** any project that receives, stores, processes or serves files from users, partners or other systems, including imports and email attachments. Mark a control `not_applicable`, with evidence, when the project has no such function.

**Rules for every control**

- The responsible project developer decides the allowed types, sizes, storage service, privacy rules and scanning. Ask for missing values; do not invent them.
- Test with small harmless files made for the test. Never use real malware or a user's file.
- Do not send a file to an outside scanning service without separate approval.
- Permission rules belong to [SEC-003](SEC-003-authorization.md), paths to [SEC-007](SEC-007-input-injection.md) and general size limits to [SEC-001](SEC-001-rate-limiting.md).

**Exceptions.** Turning off a protection whose baseline is Critical needs the [two-person exception](../workflows/finding-approval.md).

**Reporting.** Follow [Security audit](../workflows/security-audit.md) and [Severity scoring](../guides/severity-scoring.md). Sources are in the [source map](../references/source-map.md).

### دری

**هدف.** تنها فایل‌های لازم پروژه پذیرفته و خصوصی نگه داشته شوند و هیچ فایلی به سرور یا کاربر دیگر زیان نرساند.

**کاربرد** برای هر پروژه‌ای که فایل کاربر، شریک یا سیستم دیگر را می‌گیرد، ذخیره، پردازش یا ارائه می‌کند، به‌شمول واردکردن و پیوست ایمیل. اگر پروژه چنین وظیفه‌ای ندارد، کنترول را با شواهد `not_applicable` ثبت کنید.

**قوانین برای همهٔ کنترول‌ها**

- توسعه‌دهندهٔ مسئول نوع مجاز، اندازه، خدمت ذخیره، قوانین حریم خصوصی و اسکن را تعیین می‌کند. مقدار نامعلوم را بپرسید و از خود نسازید.
- با فایل کوچک و بی‌ضرر ساخته‌شده برای آزمایش کار کنید. هرگز بدافزار واقعی یا فایل کاربر را استفاده نکنید.
- بدون تأیید جداگانه فایل را به خدمت اسکن بیرونی نفرستید.
- قوانین صلاحیت مربوط به [SEC-003](SEC-003-authorization.md)، مسیر مربوط به [SEC-007](SEC-007-input-injection.md) و حد عمومی اندازه مربوط به [SEC-001](SEC-001-rate-limiting.md) است.

**استثناها.** غیرفعال‌کردن محافظتی که سطح پایهٔ آن Critical است به [استثنای دو نفره](../workflows/finding-approval.md) نیاز دارد.

**گزارش.** [بررسی امنیتی](../workflows/security-audit.md) و [نمره‌دهی شدت خطر](../guides/severity-scoring.md) را رعایت کنید. منابع در [نقشهٔ منابع](../references/source-map.md) هستند.

## Controls / کنترول‌ها

### SEC-008-001 — Allowed types and content checks / نوع مجاز و بررسی محتوا

**Baseline / سطح پایه:** High (approved / تأییدشده) — a file can pretend to be another type. / فایل می‌تواند خود را نوع دیگری نشان دهد.

#### English

- **Requirement:** The server must accept only approved file types and confirm that the extension and the real content agree. The type stated by the client is not proof.
- **Applies when:** The project receives files.
- **Audit:** List every upload path and its type check. Look for checks only in the interface, lists of forbidden types, trust in the stated type and double extensions. Include profile pictures, imports and uploads sent directly to storage.
- **Project settings:** Allowed types for each purpose, and what happens to a refused file.
- **Implementation:** Keep a short allowed list for each purpose. Check the extension and the content with a maintained library. Where possible, open the file with a safe reader and save a newly made copy, as for images. Treat SVG and HTML as active content and refuse them unless approved. For direct uploads to storage, check the file before it becomes available.
- **Tests:**
  - `P1` An approved file of each allowed type is accepted.
  - `N1` A file with an allowed extension but different content is refused.
  - `N2` A forbidden, missing or double extension is refused.
  - `N3` A false stated type does not change the result.
  - `N4` A file sent directly to storage is not available until the server has checked it.

#### دری

- **نیازمندی:** سرور باید تنها نوع فایل تأییدشده را بپذیرد و تأیید کند که پسوند با محتوای واقعی مطابقت دارد. نوع اعلام‌شده توسط برنامهٔ کاربر ثبوت نیست.
- **زمان کاربرد:** زمانی که پروژه فایل می‌گیرد.
- **بررسی:** هر مسیر بارگذاری و بررسی نوع آن را فهرست کنید. بررسی تنها در رابط، فهرست نوع‌های ممنوع، اعتماد به نوع اعلام‌شده و پسوند دوگانه را جستجو کنید. تصویر پروفایل، واردکردن و بارگذاری مستقیم به محل ذخیره را شامل کنید.
- **تنظیمات پروژه:** نوع مجاز برای هر هدف، و رفتار با فایل ردشده.
- **تطبیق:** برای هر هدف فهرست کوتاه مجاز داشته باشید. پسوند و محتوا را با کتابخانهٔ نگهداری‌شده بررسی کنید. در صورت امکان فایل را با خوانندهٔ مصون باز و کاپی نوساخته را ذخیره کنید، مانند تصویر. SVG و HTML را محتوای فعال بشمارید و بدون تأیید رد کنید. در بارگذاری مستقیم، فایل را پیش از قابل دسترس‌شدن بررسی کنید.
- **آزمایش‌ها:**
  - `P1` فایل تأییدشدهٔ هر نوع مجاز پذیرفته می‌شود.
  - `N1` فایلی با پسوند مجاز اما محتوای متفاوت رد می‌شود.
  - `N2` پسوند ممنوع، ناموجود یا دوگانه رد می‌شود.
  - `N3` نوع اعلام‌شدهٔ نادرست نتیجه را تغییر نمی‌دهد.
  - `N4` فایلی که مستقیم به محل ذخیره فرستاده شده تا بررسی سرور قابل دسترس نیست.

### SEC-008-002 — Size, count and storage quota / اندازه، تعداد و سهمیهٔ ذخیره

**Baseline / سطح پایه:** High (approved / تأییدشده) — large or many files can fill storage and stop the service. / فایل بزرگ یا زیاد می‌تواند محل ذخیره را پر و خدمت را متوقف کند.

#### English

- **Requirement:** The server must limit the size of each file, the number of files and the total storage of each user and of the whole project. The limits follow SEC-001-007.
- **Applies when:** The project receives files.
- **Audit:** Compare limits in the web server, application, storage service and direct upload links. Look for unfinished uploads that are never deleted and for totals that count only finished files.
- **Project settings:** Maximum file size, files per request, storage per user and in total, time for an unfinished upload, and behavior at the limit.
- **Implementation:** Count the bytes while receiving and stop at the limit; do not trust the stated size. Reserve quota before accepting a file and return it if the upload fails. Put the size limit into direct upload links too. Delete unfinished uploads on time. Warn the owner before total storage is full.
- **Tests:**
  - `P1` A file at the approved maximum size is accepted.
  - `N1` A larger file is stopped, including when its stated size is false.
  - `N2` Too many files or a full quota is refused, including when several uploads run at once.
  - `N3` Unfinished uploads are deleted after the approved time and their quota is returned.

#### دری

- **نیازمندی:** سرور باید اندازهٔ هر فایل، تعداد فایل و مجموع ذخیرهٔ هر کاربر و تمام پروژه را محدود کند. حدها SEC-001-007 را رعایت می‌کنند.
- **زمان کاربرد:** زمانی که پروژه فایل می‌گیرد.
- **بررسی:** حد را در سرور وب، برنامه، خدمت ذخیره و لینک بارگذاری مستقیم مقایسه کنید. بارگذاری ناتمامی را که حذف نمی‌شود و مجموعی را که تنها فایل تکمیل‌شده را می‌شمارد جستجو کنید.
- **تنظیمات پروژه:** حداکثر اندازهٔ فایل، تعداد در هر درخواست، ذخیرهٔ هر کاربر و مجموع، مهلت بارگذاری ناتمام، و رفتار در حد.
- **تطبیق:** بایت‌ها را هنگام دریافت بشمارید و در حد متوقف کنید؛ به اندازهٔ اعلام‌شده اعتماد نکنید. پیش از پذیرش، سهمیه را نگه دارید و در صورت ناکامی برگردانید. حد اندازه را در لینک بارگذاری مستقیم هم بگذارید. بارگذاری ناتمام را به‌موقع حذف کنید. پیش از پرشدن ذخیره به مسئول هشدار بدهید.
- **آزمایش‌ها:**
  - `P1` فایل در حداکثر اندازهٔ تأییدشده پذیرفته می‌شود.
  - `N1` فایل بزرگ‌تر متوقف می‌شود، حتی اگر اندازهٔ اعلام‌شده نادرست باشد.
  - `N2` فایل زیاد یا سهمیهٔ پر رد می‌شود، حتی در چند بارگذاری هم‌زمان.
  - `N3` بارگذاری ناتمام پس از مهلت تأییدشده حذف و سهمیه برگردانده می‌شود.

### SEC-008-003 — Safe names and storage paths / نام و مسیر ذخیرهٔ مصون

**Baseline / سطح پایه:** High (approved / تأییدشده) — a chosen name could replace another file. / نام انتخابی می‌تواند فایل دیگری را جایگزین کند.

#### English

- **Requirement:** The server must create the stored name and location itself. The user's file name may be kept only as text for display.
- **Applies when:** The project stores files.
- **Audit:** Find how the storage path is made. Look for the original name, user text or a guessable number in the path. Check what happens when two files have the same name.
- **Project settings:** Storage location, name format, and rules for displayed names.
- **Implementation:** Create a long random name and keep the original separately as cleaned text. Add the user or customer to the location where separation needs it. Refuse to replace an existing file unless the action is an approved replacement. Follow SEC-007-006 for paths. When returning the name, encode it for the download header.
- **Tests:**
  - `P1` Two files with the same name are both stored correctly.
  - `N1` A name with folders, special characters or a reserved word does not affect the location.
  - `N2` One user's upload cannot replace another user's file.
  - `N3` A line break or quote in the name cannot change the download header or page.

#### دری

- **نیازمندی:** سرور باید نام و محل ذخیره را خودش بسازد. نام فایل کاربر تنها به‌صورت متن برای نمایش نگه داشته شده می‌تواند.
- **زمان کاربرد:** زمانی که پروژه فایل ذخیره می‌کند.
- **بررسی:** روش ساخت مسیر ذخیره را پیدا کنید. نام اصلی، متن کاربر یا عدد قابل حدس را در مسیر جستجو کنید. ببینید دو فایل هم‌نام چه می‌شوند.
- **تنظیمات پروژه:** محل ذخیره، شکل نام، و قوانین نام نمایشی.
- **تطبیق:** نام طولانی تصادفی بسازید و نام اصلی را جداگانه به‌صورت متن پاک‌شده نگه دارید. اگر جداسازی لازم است، کاربر یا مشتری را در محل ذخیره بیفزایید. جایگزینی فایل موجود را رد کنید، مگر اینکه عمل جایگزینی تأییدشده باشد. برای مسیر SEC-007-006 را رعایت کنید. هنگام برگرداندن نام، آن را برای header دانلود رمزبندی کنید.
- **آزمایش‌ها:**
  - `P1` دو فایل هم‌نام هر دو درست ذخیره می‌شوند.
  - `N1` نام دارای پوشه، نویسهٔ خاص یا کلمهٔ رزروشده بر محل ذخیره اثر ندارد.
  - `N2` بارگذاری یک کاربر فایل کاربر دیگر را جایگزین نمی‌کند.
  - `N3` شکست سطر یا نقل‌قول در نام، header دانلود یا صفحه را تغییر نمی‌دهد.

### SEC-008-004 — Authorization to upload, read and delete / صلاحیت بارگذاری، خواندن و حذف

**Baseline / سطح پایه:** Critical (approved / تأییدشده) — private files could be opened by anyone. / فایل‌های خصوصی برای هر کس قابل دسترس می‌شوند.

#### English

- **Requirement:** The server must check permission for every upload, view, download, replacement, sharing and deletion of a file, using the rules in SEC-003.
- **Applies when:** The project stores files that are not public.
- **Audit:** List every way to reach a file: page, API, direct storage address, preview, thumbnail, old version, search and export. Run the access test on each one.
- **Project settings:** Owner and sharing rules for each kind of file, and files that are public on purpose.
- **Implementation:** Link each file to its owner and the record it belongs to. Check permission before giving the file or a link to it. Apply the same rule to thumbnails, previews and old versions. A hard-to-guess address does not replace the check. Remove access when sharing ends or the parent record is removed.
- **Tests:**
  - `P1` The owner and an approved person can use the file.
  - `N1` The access test refuses another user, another customer and a signed-out visitor for every action.
  - `N2` Thumbnails, previews and old versions give the same refusals.
  - `N3` A user cannot attach a file to a record they may not change.
  - `N4` A new request is refused after sharing is removed.

#### دری

- **نیازمندی:** سرور باید برای هر بارگذاری، دیدن، دانلود، جایگزینی، اشتراک و حذف فایل، صلاحیت را مطابق SEC-003 بررسی کند.
- **زمان کاربرد:** زمانی که پروژه فایل غیرعمومی ذخیره می‌کند.
- **بررسی:** همهٔ راه‌های رسیدن به فایل را فهرست کنید: صفحه، API، آدرس مستقیم ذخیره، پیش‌نمایش، تصویر کوچک، نسخهٔ قدیمی، جستجو و خروجی. آزمایش دسترسی را در هر کدام اجرا کنید.
- **تنظیمات پروژه:** قوانین مالک و اشتراک برای هر نوع فایل، و فایل‌هایی که عمداً عمومی‌اند.
- **تطبیق:** هر فایل را به مالک و ثبت مربوط آن وصل کنید. پیش از دادن فایل یا لینک آن صلاحیت را بررسی کنید. همین قانون را برای تصویر کوچک، پیش‌نمایش و نسخهٔ قدیمی تطبیق کنید. آدرس غیرقابل‌حدس جای بررسی را نمی‌گیرد. با پایان اشتراک یا حذف ثبت والد، دسترسی را بگیرید.
- **آزمایش‌ها:**
  - `P1` مالک و شخص تأییدشده از فایل استفاده کرده می‌توانند.
  - `N1` در آزمایش دسترسی، کاربر دیگر، مشتری دیگر و بازدیدکنندهٔ واردنشده در هر عمل رد می‌شوند.
  - `N2` تصویر کوچک، پیش‌نمایش و نسخهٔ قدیمی همان ردها را می‌دهند.
  - `N3` کاربر نمی‌تواند فایل را به ثبتی وصل کند که اجازهٔ تغییر آن را ندارد.
  - `N4` درخواست جدید پس از لغو اشتراک رد می‌شود.

### SEC-008-005 — Private storage and expiring links / ذخیرهٔ خصوصی و لینک دارای انقضا

**Baseline / سطح پایه:** High (approved / تأییدشده) — an open storage folder or permanent link can spread private files. / پوشهٔ باز یا لینک دایمی می‌تواند فایل خصوصی را پخش کند.

#### English

- **Requirement:** File storage must be private by default. A link that gives direct access must be for one file and action and must expire after the approved time.
- **Applies when:** The project uses a storage service, shared folder or direct file links.
- **Audit:** Read storage rules, public settings, listing permission, cross-site settings and link creation in the code. Look for long-lived links and links kept in logs, emails or caches.
- **Project settings:** Public files, link lifetime for each purpose, who may create a link, and how access is stopped early.
- **Implementation:** Block public access and listing for the whole storage area; put approved public files in a separate one. Create a link only after the permission check. Limit it to one file, one action and a short time, and for uploads also to the type and size. Do not log full links. Tell the developer that a link normally works for anyone who has it until it expires.
- **Tests:**
  - `P1` An approved user opens a file through a fresh link.
  - `N1` Direct access and listing without a link are refused.
  - `N2` An expired or changed link is refused.
  - `N3` A download link cannot upload, delete or open another file.
  - `N4` A configuration that makes private storage public fails an automated check.

#### دری

- **نیازمندی:** محل ذخیرهٔ فایل باید به‌طور پیش‌فرض خصوصی باشد. لینک دسترسی مستقیم باید تنها برای یک فایل و عمل باشد و پس از مدت تأییدشده منقضی شود.
- **زمان کاربرد:** زمانی که پروژه خدمت ذخیره، پوشهٔ مشترک یا لینک مستقیم فایل دارد.
- **بررسی:** قوانین ذخیره، تنظیمات عمومی، صلاحیت فهرست‌کردن، تنظیمات میان‌سایتی و ساخت لینک را در کد بخوانید. لینک با عمر طولانی و لینک مانده در لاگ، ایمیل یا cache را جستجو کنید.
- **تنظیمات پروژه:** فایل‌های عمومی، عمر لینک برای هر هدف، شخص مجاز برای ساخت لینک، و روش قطع زودهنگام دسترسی.
- **تطبیق:** دسترسی و فهرست‌کردن عمومی را برای تمام محل ذخیره مسدود کنید؛ فایل عمومی تأییدشده را در محل جدا بگذارید. لینک را تنها پس از بررسی صلاحیت بسازید. آن را به یک فایل، یک عمل و زمان کوتاه، و در بارگذاری به نوع و اندازه هم محدود کنید. لینک کامل را در لاگ ننویسید. به توسعه‌دهنده بگویید که لینک معمولاً تا انقضا برای هر دارندهٔ آن کار می‌کند.
- **آزمایش‌ها:**
  - `P1` کاربر تأییدشده فایل را با لینک تازه باز می‌کند.
  - `N1` دسترسی مستقیم و فهرست‌کردن بدون لینک رد می‌شود.
  - `N2` لینک منقضی یا تغییریافته رد می‌شود.
  - `N3` لینک دانلود نمی‌تواند بارگذاری یا حذف کند یا فایل دیگر را باز کند.
  - `N4` تنظیماتی که ذخیرهٔ خصوصی را عمومی می‌سازد در بررسی خودکار ناکام می‌شود.

### SEC-008-006 — Safe download and display / دانلود و نمایش مصون

**Baseline / سطح پایه:** High (approved / تأییدشده) — an uploaded page or image could run a script in the user's browser. / صفحه یا تصویر بارگذاری‌شده می‌تواند در مرورگر کاربر اسکریپت اجرا کند.

#### English

- **Requirement:** Uploaded files must be served so that the browser cannot treat them as part of the site or guess a more dangerous type.
- **Applies when:** Users can download, preview or view uploaded files.
- **Audit:** Check the response headers and address for each file type, preview and error. Look for files served from the main site, a type taken from the user, and preview tools that show HTML or SVG directly.
- **Project settings:** Types that may open in the browser, separate address for user files, and caching rules.
- **Implementation:** Send the type decided by the server and tell the browser not to guess. Send files as downloads unless the type is approved for viewing. Serve them from a separate address without the site's cookies where possible. Show active formats as a safe image or plain text, or in a locked-down frame. Mark private files so that shared caches do not keep them.
- **Tests:**
  - `P1` Approved types download or display correctly.
  - `N1` A harmless script marker inside an HTML or SVG file does not run on the site.
  - `N2` A file with unclear content is downloaded, not displayed.
  - `N3` A private file is not stored in a shared cache.

#### دری

- **نیازمندی:** فایل بارگذاری‌شده باید طوری ارائه شود که مرورگر آن را بخشی از سایت نشمارد و نوع خطرناک‌تری حدس نزند.
- **زمان کاربرد:** زمانی که کاربران فایل بارگذاری‌شده را دانلود، پیش‌نمایش یا مشاهده کرده می‌توانند.
- **بررسی:** header پاسخ و آدرس را برای هر نوع فایل، پیش‌نمایش و خطا ببینید. فایل ارائه‌شده از سایت اصلی، نوع گرفته‌شده از کاربر، و ابزار پیش‌نمایشی را که HTML یا SVG را مستقیم نشان می‌دهد جستجو کنید.
- **تنظیمات پروژه:** نوع‌هایی که در مرورگر باز شده می‌توانند، آدرس جدا برای فایل کاربر، و قوانین cache.
- **تطبیق:** نوع تعیین‌شده توسط سرور را بفرستید و به مرورگر بگویید حدس نزند. فایل را برای دانلود بفرستید، مگر اینکه نوع آن برای مشاهده تأیید شده باشد. در صورت امکان از آدرس جدا و بدون کوکی سایت ارائه کنید. قالب فعال را به‌صورت تصویر مصون، متن ساده یا در frame محدودشده نشان دهید. فایل خصوصی را طوری علامت بزنید که cache مشترک آن را نگه ندارد.
- **آزمایش‌ها:**
  - `P1` نوع تأییدشده درست دانلود یا نمایش می‌شود.
  - `N1` نشانهٔ بی‌ضرر اسکریپت داخل فایل HTML یا SVG در سایت اجرا نمی‌شود.
  - `N2` فایل با محتوای نامعلوم دانلود می‌شود، نه نمایش.
  - `N3` فایل خصوصی در cache مشترک ذخیره نمی‌شود.

### SEC-008-007 — Archive, image and document processing / پردازش فایل فشرده، تصویر و سند

**Baseline / سطح پایه:** High (approved / تأییدشده) — file tools are complex and small files can create huge work. / ابزار فایل پیچیده است و فایل کوچک می‌تواند کار بسیار زیاد ایجاد کند.

#### English

- **Requirement:** Unpacking and converting files must have limits on size, count, depth, time and memory. It must run separately from the main application with little permission and no unneeded network.
- **Applies when:** The project unpacks archives, resizes images, reads documents, makes previews or converts media.
- **Audit:** List the tools, versions and settings. Check archive entries for path and link safety, image dimensions, outside references in documents and what happens when a tool fails or hangs.
- **Project settings:** Maximum unpacked size, number and depth of entries, image dimensions, time and memory, and approved tools.
- **Implementation:** Add up the real unpacked size while working and stop at the limit. Check each entry as SEC-007-006 states and refuse links and special files. Read image dimensions before opening the full image. Turn off macros, scripts and outside references. Run the tool in a separate low-permission process and delete its temporary files. Keep its version updated.
- **Tests:**
  - `P1` A normal archive, image and document are processed correctly.
  - `N1` A small safe test archive that would unpack above the limit is stopped.
  - `N2` An entry that points outside the folder, or a link entry, is refused.
  - `N3` An image or document above the size, page or time limit is stopped, and other users are not affected.
  - `N4` A document reference to a local mock address is not opened.

#### دری

- **نیازمندی:** بازکردن و تبدیل فایل باید حد اندازه، تعداد، عمق، زمان و حافظه داشته باشد. این کار باید جدا از برنامهٔ اصلی، با صلاحیت کم و بدون شبکهٔ غیرضروری اجرا شود.
- **زمان کاربرد:** زمانی که پروژه آرشیف را باز، تصویر را تغییر اندازه، سند را می‌خواند، پیش‌نمایش می‌سازد یا رسانه را تبدیل می‌کند.
- **بررسی:** ابزارها، نسخه‌ها و تنظیمات را فهرست کنید. مصون‌بودن مسیر و لینک موارد آرشیف، ابعاد تصویر، ارجاع بیرونی سند، و رفتار هنگام خرابی یا توقف ابزار را ببینید.
- **تنظیمات پروژه:** حداکثر اندازهٔ بازشده، تعداد و عمق موارد، ابعاد تصویر، زمان و حافظه، و ابزارهای تأییدشده.
- **تطبیق:** اندازهٔ واقعی بازشده را هنگام کار جمع کنید و در حد متوقف شوید. هر مورد را مطابق SEC-007-006 بررسی و لینک و فایل خاص را رد کنید. ابعاد تصویر را پیش از بازکردن کامل بخوانید. macro، اسکریپت و ارجاع بیرونی را خاموش کنید. ابزار را در process جداگانهٔ کم‌صلاحیت اجرا و فایل موقت آن را حذف کنید. نسخهٔ آن را به‌روز نگه دارید.
- **آزمایش‌ها:**
  - `P1` آرشیف، تصویر و سند عادی درست پردازش می‌شود.
  - `N1` آرشیف کوچک و مصون آزمایشی که از حد بیشتر باز می‌شود متوقف می‌شود.
  - `N2` موردی که به بیرون پوشه اشاره می‌کند یا لینک است رد می‌شود.
  - `N3` تصویر یا سند بیش از حد اندازه، صفحه یا زمان متوقف می‌شود و کاربران دیگر متأثر نمی‌شوند.
  - `N4` ارجاع سند به آدرس mock محلی باز نمی‌شود.

### SEC-008-008 — Malware handling / مدیریت بدافزار

**Baseline / سطح پایه:** Medium (approved / تأییدشده) — the need depends on who opens the files; raise it where files are shared widely. / نیاز به این وابسته است که چه کسی فایل را باز می‌کند؛ در اشتراک گسترده آن را بالا ببرید.

#### English

- **Requirement:** The project must have an approved decision on malware scanning. If scanning is used, a file must not reach other people until the scan has passed.
- **Applies when:** Files from one person or system are opened by another.
- **Audit:** Ask for the decision and its reason. If a scanner exists, check what happens when it is slow, unavailable, out of date or cannot read a file, such as one with a password. Use the scanner maker's harmless test file only after approval.
- **Project settings:** Whether scanning is needed, approved scanner and where files are sent, behavior on failure, and who handles a detected file. A clean scan does not prove that a file is safe.

#### دری

- **نیازمندی:** پروژه باید تصمیم تأییدشده دربارهٔ اسکن بدافزار داشته باشد. اگر اسکن استفاده می‌شود، فایل نباید پیش از موفقیت اسکن به دیگران برسد.
- **زمان کاربرد:** زمانی که فایل یک شخص یا سیستم را شخص دیگری باز می‌کند.
- **بررسی:** تصمیم و دلیل آن را بخواهید. اگر اسکنر وجود دارد، ببینید هنگام کندی، خرابی، کهنگی یا ناتوانی در خواندن فایل، مانند فایل رمزدار، چه می‌شود. فایل آزمایشی بی‌ضرر سازندهٔ اسکنر را تنها پس از تأیید استفاده کنید.
- **تنظیمات پروژه:** نیاز به اسکن، اسکنر تأییدشده و مقصد فایل، رفتار هنگام خرابی، و شخص مسئول فایل کشف‌شده. اسکن پاک ثابت نمی‌کند که فایل مصون است.

### SEC-008-009 — Uploaded files never execute / اجرا نشدن فایل بارگذاری‌شده

**Baseline / سطح پایه:** Critical (approved / تأییدشده) — an executed upload can take over the server. / فایل اجراشده می‌تواند کنترول سرور را بگیرد.

#### English

- **Requirement:** No uploaded file may ever be run, imported or interpreted by the server. Uploads must be stored where the server does not run code.
- **Applies when:** The project stores files on or near a server that runs code.
- **Audit:** Check where files are stored and what the web server does with each extension there. Look for uploads inside the website folder, plugin or theme uploads, code that loads files by name, and settings files that a user could upload.
- **Project settings:** Storage location, and any approved feature that installs plugins or runs user code.
- **Implementation:** Prefer separate storage outside the application. If files must be on the server, keep them outside the website and code folders, turn off script handling there and remove execute permission. Make the application's own folders read-only for the service account. Follow SEC-007-004 for any approved plugin feature.
- **Tests:**
  - `P1` An approved file is stored and returned unchanged.
  - `N1` A harmless server script marker with a script extension is refused, and if placed there in a local test it is returned as data and never run.
  - `N2` A server settings file cannot be uploaded or take effect.
  - `N3` The service account cannot write into the application's code folder.

#### دری

- **نیازمندی:** هیچ فایل بارگذاری‌شده‌ای نباید توسط سرور اجرا، import یا تفسیر شود. فایل‌ها باید در محلی ذخیره شوند که سرور در آن کد اجرا نمی‌کند.
- **زمان کاربرد:** زمانی که پروژه فایل را در سرور اجراکنندهٔ کد یا نزدیک آن ذخیره می‌کند.
- **بررسی:** محل ذخیره و رفتار سرور وب با هر پسوند در آن را ببینید. بارگذاری داخل پوشهٔ سایت، بارگذاری plugin یا theme، کدی که فایل را با نام بارگذاری می‌کند، و فایل تنظیماتی را که کاربر بارگذاری کرده می‌تواند جستجو کنید.
- **تنظیمات پروژه:** محل ذخیره، و هر قابلیت تأییدشده‌ای که plugin نصب یا کد کاربر را اجرا می‌کند.
- **تطبیق:** محل ذخیرهٔ جدا و بیرون از برنامه را ترجیح دهید. اگر فایل باید در سرور باشد، آن را بیرون از پوشهٔ سایت و کد نگه دارید، اجرای اسکریپت را در آنجا خاموش و صلاحیت اجرا را حذف کنید. پوشه‌های خود برنامه را برای حساب خدمت تنها‌خواندنی بسازید. برای قابلیت تأییدشدهٔ plugin، SEC-007-004 را رعایت کنید.
- **آزمایش‌ها:**
  - `P1` فایل تأییدشده بدون تغییر ذخیره و برگردانده می‌شود.
  - `N1` نشانهٔ بی‌ضرر اسکریپت سرور با پسوند اسکریپت رد می‌شود و اگر در آزمایش محلی در آنجا گذاشته شود، به‌صورت معلومات برمی‌گردد و هرگز اجرا نمی‌شود.
  - `N2` فایل تنظیمات سرور بارگذاری نمی‌شود یا اثر نمی‌کند.
  - `N3` حساب خدمت نمی‌تواند در پوشهٔ کد برنامه بنویسد.

### SEC-008-010 — Metadata, retention and deletion / فراداده، نگهداری و حذف

**Baseline / سطح پایه:** Medium (approved / تأییدشده) — files can carry hidden personal data and stay too long. / فایل می‌تواند معلومات شخصی پنهان داشته باشد و بیش از حد بماند.

#### English

- **Requirement:** The project must remove hidden file data that others do not need, such as a photo's location, and delete files after the approved period.
- **Applies when:** The project stores or shares files that may contain personal data.
- **Audit:** Upload a synthetic photo with a made-up location and check every copy. Delete a file and look for thumbnails, old versions, caches, search entries and files with no owner. Compare with the approved period.
- **Project settings:** Metadata to keep or remove, retention period for each kind, deletion from backups, and any legal reason to keep a file. Privacy rules are in [SEC-019](SEC-019-privacy.md).

#### دری

- **نیازمندی:** پروژه باید معلومات پنهان فایل را که دیگران نیاز ندارند، مانند محل عکس، حذف کند و فایل را پس از مدت تأییدشده پاک کند.
- **زمان کاربرد:** زمانی که پروژه فایل دارای احتمال معلومات شخصی را ذخیره یا شریک می‌سازد.
- **بررسی:** عکس ساختگی با محل خیالی را بارگذاری و همهٔ کاپی‌ها را ببینید. فایلی را حذف کنید و تصویر کوچک، نسخهٔ قدیمی، cache، مورد جستجو و فایل بی‌مالک را جستجو کنید. با مدت تأییدشده مقایسه کنید.
- **تنظیمات پروژه:** فراداده‌ای که حفظ یا حذف می‌شود، مدت نگهداری هر نوع، حذف از نسخهٔ پشتیبان، و دلیل قانونی نگهداری. قوانین حریم خصوصی در [SEC-019](SEC-019-privacy.md) است.
