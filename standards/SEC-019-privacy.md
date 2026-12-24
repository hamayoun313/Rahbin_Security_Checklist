# SEC-019 — Privacy & User Data Protection / حریم خصوصی و محافظت معلومات کاربر

**Version / نسخه:** 0.9.3-draft · **Status / وضعیت:** approved, baselines approved / تأییدشده، سطوح پایه تأییدشده

## Overview / معرفی

### English

**Purpose.** Collect only the personal data the project needs, use it only for approved reasons and respect people's choices.

**Applies to** any project that handles information about a person, including names, contacts, account IDs, location, device details, messages and activity records. Mark a control `not_applicable`, with evidence, when the project has no such function.

**Rules for every control**

- The project owner and responsible legal or privacy person decide which laws, countries, contracts and periods apply. An agent does not give a legal conclusion or promise compliance.
- Use synthetic data. Report field names and locations, never a real person's record.
- Encryption does not make unnecessary collection acceptable.
- Data that can still be linked to a person is personal data, even without a name.
- Permission rules belong to [SEC-003](SEC-003-authorization.md), and encryption to [SEC-010](SEC-010-encryption.md).

**Exceptions.** Turning off a protection whose baseline is Critical needs the [two-person exception](../workflows/finding-approval.md).

**Reporting.** Follow [Security audit](../workflows/security-audit.md) and [Severity scoring](../guides/severity-scoring.md). Sources are in the [source map](../references/source-map.md).

### دری

**هدف.** تنها معلومات شخصی لازم پروژه جمع شود، برای دلیل تأییدشده استفاده شود و انتخاب اشخاص رعایت شود.

**کاربرد** برای هر پروژه‌ای که معلومات دربارهٔ شخص دارد، به‌شمول نام، تماس، شناسهٔ حساب، محل، جزئیات دستگاه، پیام و ثبت فعالیت. اگر پروژه چنین وظیفه‌ای ندارد، کنترول را با شواهد `not_applicable` ثبت کنید.

**قوانین برای همهٔ کنترول‌ها**

- مالک پروژه و مسئول حقوقی یا حریم خصوصی، قانون، کشور، قرارداد و مدت مرتبط را تعیین می‌کنند. ایجنت نتیجهٔ حقوقی نمی‌دهد و مطابقت را وعده نمی‌کند.
- معلومات ساختگی استفاده کنید. نام فیلد و محل را گزارش دهید، نه ثبت شخص واقعی را.
- رمزگذاری جمع‌آوری غیرضروری را قابل قبول نمی‌سازد.
- معلوماتی که هنوز به شخص وصل شده می‌تواند، حتی بدون نام، معلومات شخصی است.
- قوانین صلاحیت مربوط به [SEC-003](SEC-003-authorization.md) و رمزگذاری مربوط به [SEC-010](SEC-010-encryption.md) است.

**استثناها.** غیرفعال‌کردن محافظتی که سطح پایهٔ آن Critical است به [استثنای دو نفره](../workflows/finding-approval.md) نیاز دارد.

**گزارش.** [بررسی امنیتی](../workflows/security-audit.md) و [نمره‌دهی شدت خطر](../guides/severity-scoring.md) را رعایت کنید. منابع در [نقشهٔ منابع](../references/source-map.md) هستند.

## Controls / کنترول‌ها

### SEC-019-001 — Personal data inventory and purpose / فهرست و هدف معلومات شخصی

**Baseline / سطح پایه:** Medium (approved / تأییدشده) — nobody can protect or delete data they do not know about. / معلومات ناشناخته محافظت یا حذف نمی‌شود.

#### English

- **Requirement:** The project must keep a list of personal data showing its purpose, people it concerns, source, location, users, outside recipients and deletion rule.
- **Applies when:** The project handles personal data.
- **Audit:** Compare forms, databases, files, logs, analytics, support tools, AI features and exports with the list from SEC-010-001. Report fields with no purpose or owner.
- **Project settings:** Purpose, sensitive classes, children's data, responsible person, countries, and review date.

#### دری

- **نیازمندی:** پروژه باید فهرست معلومات شخصی را با هدف، اشخاص مربوط، منبع، محل، استفاده‌کننده، گیرندهٔ بیرونی و قانون حذف نگه دارد.
- **زمان کاربرد:** زمانی که پروژه معلومات شخصی دارد.
- **بررسی:** فورم، پایگاه داده، فایل، لاگ، تحلیل، پشتیبانی، هوش مصنوعی و خروجی را با فهرست SEC-010-001 مقایسه کنید. فیلد بدون هدف یا مالک را گزارش دهید.
- **تنظیمات پروژه:** هدف، دستهٔ حساس، معلومات اطفال، شخص مسئول، کشورها، و تاریخ مرور.

### SEC-019-002 — Minimum collection / جمع‌آوری حداقل معلومات

**Baseline / سطح پایه:** Medium (approved / تأییدشده) — data that was never collected cannot leak. / معلومات جمع‌نشده افشا نمی‌شود.

#### English

- **Requirement:** The project must collect only data needed for an approved purpose, at the time it is needed. New uses need review and approval.
- **Applies when:** The project asks for, receives or creates personal data.
- **Audit:** Compare each field and permission with its use. Look for required fields that nobody uses, full birth dates, exact location, hidden collection and an old field used for a new purpose.
- **Project settings:** Needed and optional fields, less detailed choices, and who approves a new purpose.

#### دری

- **نیازمندی:** پروژه باید تنها معلومات لازم برای هدف تأییدشده را در زمان نیاز جمع کند. استفادهٔ جدید مرور و تأیید می‌خواهد.
- **زمان کاربرد:** زمانی که پروژه معلومات شخصی می‌خواهد، دریافت یا تولید می‌کند.
- **بررسی:** هر فیلد و اجازه را با استفادهٔ آن مقایسه کنید. فیلد اجباری بی‌استفاده، تاریخ کامل تولد، محل دقیق، جمع‌آوری پنهان و استفادهٔ جدید از فیلد قدیمی را جستجو کنید.
- **تنظیمات پروژه:** فیلد لازم و اختیاری، گزینهٔ با جزئیات کمتر، و شخص تأییدکنندهٔ هدف جدید.

### SEC-019-003 — Restricted access to personal data / دسترسی محدود به معلومات شخصی

**Baseline / سطح پایه:** High (approved / تأییدشده) — staff and tools may see more private data than their work needs. / کارمند و ابزار ممکن است بیشتر از نیاز کار معلومات خصوصی ببینند.

#### English

- **Requirement:** Staff, services and partners must see only the personal data needed for an approved task. Sensitive access must have a reason and record.
- **Applies when:** People or systems other than the data owner can access personal data.
- **Audit:** Run the access test on staff pages, search, reports, databases, support and AI tools. Check hidden fields in raw answers, bulk access and access after a person changes jobs.
- **Project settings:** Roles, visible fields, sensitive data, access reason, second approval, review interval, and emergency access.
- **Implementation:** Follow SEC-003 for each person, item and field. Hide or shorten data by default and reveal it only when needed. Limit search and bulk viewing. Record sensitive viewing and exports without copying the data into the record. Remove access on role change. Apply the same limits to databases and outside tools, not only the website.
- **Tests:**
  - `P1` Approved staff can complete a task with the visible fields.
  - `N1` The access test refuses staff, users and customers without permission.
  - `N2` Hidden fields are missing from raw answers and exports.
  - `N3` A bulk search or view above the approved limit is stopped and recorded.
  - `N4` A person who changes role loses the earlier access.

#### دری

- **نیازمندی:** کارمند، خدمت و شریک باید تنها معلومات شخصی لازم برای کار تأییدشده را ببیند. دسترسی حساس باید دلیل و ثبت داشته باشد.
- **زمان کاربرد:** زمانی که شخص یا سیستمی غیر از صاحب معلومات به معلومات شخصی دسترسی دارد.
- **بررسی:** آزمایش دسترسی را در صفحهٔ کارمند، جستجو، گزارش، پایگاه داده، پشتیبانی و هوش مصنوعی اجرا کنید. فیلد پنهان در پاسخ خام، دسترسی گروهی و دسترسی پس از تغییر وظیفه را ببینید.
- **تنظیمات پروژه:** نقش، فیلد قابل دید، معلومات حساس، دلیل دسترسی، تأیید دوم، فاصلهٔ مرور، و دسترسی اضطراری.
- **تطبیق:** SEC-003 را برای هر شخص، مورد و فیلد رعایت کنید. معلومات را پیش‌فرض پنهان یا کوتاه و تنها هنگام نیاز آشکار کنید. جستجو و دیدن گروهی را محدود کنید. دیدن و خروجی حساس را بدون کاپی معلومات در ثبت بنویسید. با تغییر نقش دسترسی را بگیرید. همان حد را در پایگاه داده و ابزار بیرونی هم تطبیق کنید، نه تنها وب‌سایت.
- **آزمایش‌ها:**
  - `P1` کارمند تأییدشده کار را با فیلدهای قابل دید تکمیل می‌کند.
  - `N1` در آزمایش دسترسی، کارمند، کاربر و مشتری بدون صلاحیت رد می‌شوند.
  - `N2` فیلد پنهان در پاسخ خام و خروجی نیست.
  - `N3` جستجو یا دیدن گروهی بیشتر از حد متوقف و ثبت می‌شود.
  - `N4` شخص با تغییر نقش دسترسی قبلی را از دست می‌دهد.

### SEC-019-004 — Third-party transfers / انتقال به طرف سوم

**Baseline / سطح پایه:** High (approved / تأییدشده) — data sent outside is much harder to control or remove. / کنترول و حذف معلومات فرستاده‌شدهٔ بیرونی بسیار دشوارتر است.

#### English

- **Requirement:** Personal data may go to an outside company, tool or country only for an approved purpose, with approved fields, terms and recipient.
- **Applies when:** The project sends personal data to a provider, partner, SDK, analytics tool, AI service or support system.
- **Audit:** Follow outgoing requests with synthetic data. Compare recipients and fields with the approved list. Look for data in addresses, automatic collection, copied webhooks and providers used by another provider.
- **Project settings:** Recipient, purpose, fields, country, contract and approval, retention, deletion, and incident contact.
- **Implementation:** Send through one checked server function where possible. Build the message from named fields. Use a reference instead of a name when it is enough. Block unapproved destinations and fields by default. Record the transfer without its content. Stop sending when approval or required user permission ends, and follow the provider's deletion process.
- **Tests:**
  - `P1` A mock provider receives only the approved synthetic fields.
  - `N1` An extra field, unapproved provider or wrong country setting is refused.
  - `N2` Personal data is missing from the address and error report.
  - `N3` Sending stops when the user's required permission or provider approval is removed.

#### دری

- **نیازمندی:** معلومات شخصی تنها برای هدف تأییدشده و با فیلد، شرایط و گیرندهٔ تأییدشده به شرکت، ابزار یا کشور بیرونی فرستاده شده می‌تواند.
- **زمان کاربرد:** زمانی که پروژه معلومات شخصی را به ارائه‌دهنده، شریک، SDK، تحلیل، هوش مصنوعی یا پشتیبانی می‌فرستد.
- **بررسی:** درخواست خروجی را با معلومات ساختگی دنبال کنید. گیرنده و فیلد را با فهرست تأییدشده مقایسه کنید. معلومات در آدرس، جمع‌آوری خودکار، webhook کاپی‌شده و ارائه‌دهندهٔ مورد استفادهٔ ارائه‌دهندهٔ دیگر را جستجو کنید.
- **تنظیمات پروژه:** گیرنده، هدف، فیلد، کشور، قرارداد و تأیید، مدت نگهداری، حذف، و تماس رویداد.
- **تطبیق:** در صورت امکان از یک تابع بررسی‌شدهٔ سرور بفرستید. پیام را از فیلدهای نام‌دار بسازید. اگر مرجع کافی است، نام را نفرستید. مقصد و فیلد تأییدنشده را پیش‌فرض مسدود کنید. انتقال را بدون محتوا ثبت کنید. با پایان تأیید یا اجازهٔ لازم کاربر فرستادن را متوقف و روند حذف ارائه‌دهنده را دنبال کنید.
- **آزمایش‌ها:**
  - `P1` mock ارائه‌دهنده تنها فیلد ساختگی تأییدشده را دریافت می‌کند.
  - `N1` فیلد اضافی، ارائه‌دهندهٔ تأییدنشده یا تنظیم کشور نادرست رد می‌شود.
  - `N2` معلومات شخصی در آدرس و گزارش خطا نیست.
  - `N3` با گرفتن اجازهٔ لازم کاربر یا تأیید ارائه‌دهنده، فرستادن متوقف می‌شود.

### SEC-019-005 — Consent and user choices / رضایت و انتخاب کاربر

**Baseline / سطح پایه:** Medium (approved / تأییدشده) — people cannot make a choice if it is hidden or unclear. / اگر انتخاب پنهان یا نامعلوم باشد، شخص تصمیم گرفته نمی‌تواند.

#### English

- **Requirement:** Where user consent is the approved basis, it must be clear, separate for each purpose, recorded and as easy to withdraw as to give. Optional collection must stay off before the choice.
- **Applies when:** The project uses consent, optional tracking, marketing or another user choice.
- **Audit:** Test yes, no, no answer and later withdrawal with synthetic accounts. Check selected boxes, equal choices, plain English and Dari, and whether every tool obeys the result.
- **Project settings:** Purposes needing consent, wording approver, age rule, record details, expiry, and withdrawal effect.

#### دری

- **نیازمندی:** وقتی رضایت کاربر اساس تأییدشده است، باید روشن، برای هر هدف جدا، ثبت‌شده و پس‌گرفتن آن به آسانی دادن آن باشد. جمع‌آوری اختیاری باید پیش از انتخاب خاموش بماند.
- **زمان کاربرد:** زمانی که پروژه رضایت، ردیابی اختیاری، بازاریابی یا انتخاب دیگر کاربر دارد.
- **بررسی:** بلی، نخیر، بی‌پاسخ و پس‌گرفتن بعدی را با حساب ساختگی آزمایش کنید. گزینهٔ از پیش انتخاب‌شده، انتخاب برابر، انگلیسی و دری ساده، و رعایت نتیجه در هر ابزار را ببینید.
- **تنظیمات پروژه:** هدف نیازمند رضایت، تأییدکنندهٔ متن، قانون سن، جزئیات ثبت، انقضا، و اثر پس‌گرفتن.

### SEC-019-006 — User access, correction and export / دسترسی، تصحیح و خروجی‌گیری کاربر

**Baseline / سطح پایه:** High (approved / تأییدشده) — a weak request process can give data to the wrong person. / روند ضعیف درخواست می‌تواند معلومات را به شخص نادرست بدهد.

#### English

- **Requirement:** The project must provide the approved ways for people to see, correct and export their data, after confirming identity and checking what may be shared.
- **Applies when:** Law, contract or project policy gives users these choices.
- **Audit:** Follow a synthetic request through every data place. Check identity, another user's request, family or company accounts, missing sources and private data about other people inside the export.
- **Project settings:** Rights supported, response time, identity proof, export fields and format, refusal reviewer, and support path.
- **Implementation:** Use the signed-in account and fresh identity proof for sensitive requests. Do not ask for extra identity documents without an approved need. Build the export from an approved source list. Remove secrets, security signals and other people's data as approved. Follow SEC-006-010 for the file and its expiring link. Send corrections to copies and outside recipients where required. Record steps without the content.
- **Tests:**
  - `P1` A synthetic user receives their complete approved export and corrects a field.
  - `N1` The access test refuses another user, another customer and a changed account ID.
  - `N2` The export contains no secret or another person's private data.
  - `N3` An expired link or old session cannot download the export.
  - `N4` A missing data source makes the request incomplete, not successful.

#### دری

- **نیازمندی:** پروژه باید پس از تأیید هویت و بررسی معلومات قابل اشتراک، راه‌های تأییدشدهٔ دیدن، تصحیح و خروجی‌گیری معلومات را به اشخاص بدهد.
- **زمان کاربرد:** زمانی که قانون، قرارداد یا پالیسی پروژه این انتخاب‌ها را به کاربر می‌دهد.
- **بررسی:** درخواست ساختگی را در هر محل معلومات دنبال کنید. هویت، درخواست کاربر دیگر، حساب خانواده یا شرکت، منبع ناموجود و معلومات شخص دیگر داخل خروجی را ببینید.
- **تنظیمات پروژه:** حقوق پشتیبانی‌شده، زمان پاسخ، ثبوت هویت، فیلد و قالب خروجی، مرورکنندهٔ رد، و راه پشتیبانی.
- **تطبیق:** حساب واردشده و برای درخواست حساس اثبات تازهٔ هویت را استفاده کنید. بدون نیاز تأییدشده سند هویت اضافی نخواهید. خروجی را از فهرست منبع تأییدشده بسازید. راز، نشانهٔ امنیتی و معلومات اشخاص دیگر را مطابق تأیید حذف کنید. برای فایل و لینک دارای انقضا SEC-006-010 را رعایت کنید. در صورت لزوم تصحیح را به کاپی و گیرندهٔ بیرونی بفرستید. مراحل را بدون محتوا ثبت کنید.
- **آزمایش‌ها:**
  - `P1` کاربر ساختگی خروجی کامل تأییدشده را می‌گیرد و یک فیلد را تصحیح می‌کند.
  - `N1` در آزمایش دسترسی، کاربر دیگر، مشتری دیگر و شناسهٔ تغییریافتهٔ حساب رد می‌شوند.
  - `N2` خروجی راز یا معلومات خصوصی شخص دیگر ندارد.
  - `N3` لینک منقضی یا نشست قدیمی خروجی را دانلود کرده نمی‌تواند.
  - `N4` منبع ناموجود درخواست را ناقص می‌سازد، نه موفق.

### SEC-019-007 — Retention and deletion / نگهداری و حذف

**Baseline / سطح پایه:** High (approved / تأییدشده) — old personal data remains useful to an attacker. / معلومات شخصی قدیمی برای مهاجم مفید می‌ماند.

#### English

- **Requirement:** Personal data must be deleted or safely made anonymous after its approved purpose and period end. An approved user deletion must reach every active copy.
- **Applies when:** The project stores personal data.
- **Audit:** Follow a synthetic deletion through databases, files, search, caches, logs, analytics, AI indexes, providers and backups. Look for records with no end date and "deleted" accounts that can still be read.
- **Project settings:** Period and reason for each kind, deletion or anonymity method, legal hold, provider time, backup rule, and final evidence.
- **Implementation:** Use a versioned list of all deletion places. Make the job safe to repeat, and report each failed place. Stop new processing before deletion starts. Keep only the approved minimum evidence. Test whether anonymous data can be linked back to a person. Mark deletion complete only after required places confirm it. Repeat approved deletions after an old backup is restored, as SEC-017-007 states. Live deletion always needs the project's approved process.
- **Tests:**
  - `P1` A due synthetic record is removed from every listed active place.
  - `N1` A deleted person cannot be found in search, cache, files, AI index or a provider mock.
  - `N2` A failed place keeps the request open and creates an alert.
  - `N3` Data under an approved hold is not deleted, and it is not used for ordinary work.
  - `N4` A deletion for one user or customer does not remove another's data.

#### دری

- **نیازمندی:** معلومات شخصی باید پس از پایان هدف و مدت تأییدشده حذف یا به‌طور مصون ناشناس شود. حذف تأییدشدهٔ کاربر باید به هر کاپی فعال برسد.
- **زمان کاربرد:** زمانی که پروژه معلومات شخصی ذخیره می‌کند.
- **بررسی:** حذف ساختگی را در پایگاه داده، فایل، جستجو، cache، لاگ، تحلیل، فهرست هوش مصنوعی، ارائه‌دهنده و پشتیبان دنبال کنید. ثبت بدون تاریخ پایان و حساب «حذف‌شده» که هنوز خوانا است را جستجو کنید.
- **تنظیمات پروژه:** مدت و دلیل هر نوع، روش حذف یا ناشناس‌سازی، توقف قانونی، زمان ارائه‌دهنده، قانون پشتیبان، و شواهد نهایی.
- **تطبیق:** فهرست نسخه‌دار همهٔ محل‌های حذف را استفاده کنید. کار را برای تکرار مصون بسازید و هر محل ناکام را گزارش دهید. پیش از آغاز حذف پردازش جدید را متوقف کنید. تنها حداقل شواهد تأییدشده را نگه دارید. وصل‌شدن دوبارهٔ معلومات ناشناس به شخص را آزمایش کنید. تنها پس از تأیید محل‌های لازم حذف را تکمیل‌شده بشمارید. پس از بازیابی پشتیبان قدیمی مطابق SEC-017-007 حذف را تکرار کنید. حذف زنده همیشه روند تأییدشدهٔ پروژه را می‌خواهد.
- **آزمایش‌ها:**
  - `P1` ثبت ساختگی رسیده به پایان مدت از هر محل فعال فهرست‌شده حذف می‌شود.
  - `N1` شخص حذف‌شده در جستجو، cache، فایل، فهرست هوش مصنوعی یا mock ارائه‌دهنده پیدا نمی‌شود.
  - `N2` محل ناکام درخواست را باز نگه می‌دارد و هشدار می‌سازد.
  - `N3` معلومات زیر توقف تأییدشده حذف نمی‌شود و در کار عادی هم استفاده نمی‌شود.
  - `N4` حذف یک کاربر یا مشتری معلومات دیگری را پاک نمی‌کند.

### SEC-019-008 — Analytics, logs and tracking / تحلیل، لاگ و ردیابی

**Baseline / سطح پایه:** High (approved / تأییدشده) — tracking tools can collect private activity without being noticed. / ابزار ردیابی می‌تواند فعالیت خصوصی را بی‌خبر جمع کند.

#### English

- **Requirement:** Analytics, logs, advertising and session recording must collect only approved fields and events, follow the user's required choice and avoid sensitive pages and text.
- **Applies when:** The project records use, measures activity or includes a tracking tool.
- **Audit:** Compare all local network requests before and after each user choice. Check page addresses, search text, form values, device IDs, recordings, crash reports and data joined between tools.
- **Project settings:** Approved tools, events, fields, purpose, consent rule, retention, and pages that must not be tracked.
- **Implementation:** Turn off automatic full-page or form collection. Send named events with the least detail. Remove private values from addresses and page titles. Do not load optional tools before the required choice, and stop future events after withdrawal. Block recording on sign-in, account, message, health and payment pages unless approved. Keep security records that are truly needed separate from marketing data.
- **Tests:**
  - `P1` An approved synthetic event contains only its listed fields.
  - `N1` No optional tracking request occurs before permission or after withdrawal.
  - `N2` Made-up form text, search, message, address and token are missing from tracking data.
  - `N3` A sensitive page is not recorded.
  - `N4` A new field or event outside the list fails the check.

#### دری

- **نیازمندی:** تحلیل، لاگ، تبلیغ و ضبط نشست باید تنها فیلد و رویداد تأییدشده را جمع کند، انتخاب لازم کاربر را رعایت کند و صفحه و متن حساس را نگیرد.
- **زمان کاربرد:** زمانی که پروژه استفاده را ثبت، فعالیت را اندازه‌گیری یا ابزار ردیابی دارد.
- **بررسی:** همهٔ درخواست‌های محلی شبکه را پیش و پس از هر انتخاب مقایسه کنید. آدرس صفحه، متن جستجو، مقدار فورم، شناسهٔ دستگاه، ضبط، گزارش خرابی و معلومات وصل‌شده میان ابزارها را ببینید.
- **تنظیمات پروژه:** ابزار، رویداد، فیلد و هدف تأییدشده، قانون رضایت، مدت نگهداری، و صفحهٔ ممنوع برای ردیابی.
- **تطبیق:** جمع‌آوری خودکار تمام صفحه یا فورم را خاموش کنید. رویداد نام‌دار با کمترین جزئیات بفرستید. مقدار خصوصی را از آدرس و عنوان صفحه حذف کنید. ابزار اختیاری را پیش از انتخاب لازم بارگذاری نکنید و پس از پس‌گرفتن رویداد آینده را متوقف کنید. بدون تأیید در صفحهٔ ورود، حساب، پیام، صحت و پرداخت ضبط نکنید. ثبت امنیتی واقعاً لازم را از معلومات بازاریابی جدا نگه دارید.
- **آزمایش‌ها:**
  - `P1` رویداد ساختگی تأییدشده تنها فیلدهای فهرست‌شده را دارد.
  - `N1` پیش از اجازه یا پس از پس‌گرفتن، درخواست ردیابی اختیاری فرستاده نمی‌شود.
  - `N2` متن فورم، جستجو، پیام، آدرس و توکن ساختگی در معلومات ردیابی نیست.
  - `N3` صفحهٔ حساس ضبط نمی‌شود.
  - `N4` فیلد یا رویداد جدید بیرون از فهرست در بررسی ناکام می‌شود.

### SEC-019-009 — Personal data in testing / معلومات شخصی در آزمایش

**Baseline / سطح پایه:** High (approved / تأییدشده) — real people's data can spread through tests and tools. / معلومات اشخاص واقعی می‌تواند از آزمایش و ابزار پخش شود.

#### English

- **Requirement:** Development, tests, demos, screenshots, bug reports and AI prompts must use synthetic personal data. An exception must follow SEC-006-009.
- **Applies when:** The project creates or uses data outside live work.
- **Audit:** Search file names and field patterns without printing possible private values. Check test files, notebooks, recordings, support samples, AI evaluation data and developer computers in scope.
- **Project settings:** Synthetic data source, approved exception, masking method, recipient, and deletion date.
- **Implementation:** Make synthetic people that cannot be mistaken for real users. Use reserved example domains and values that cannot contact a person. Stop imports from live systems by default. Check samples before adding them to a shared issue or outside tool. For an approved masked copy, test names, free text, images and combinations of fields for signs of identity. Treat a real record found in tests as a finding, and do not copy it.
- **Tests:**
  - `P1` Tests and demos work with the synthetic people.
  - `N1` A made-up live-data marker in a test file, screenshot metadata or AI sample is detected.
  - `N2` An import without a valid approved exception is refused.
  - `N3` Test messages cannot reach a real address or phone number.
  - `N4` A masked synthetic sample cannot be matched to its original through the approved test.

#### دری

- **نیازمندی:** توسعه، آزمایش، نمایش، screenshot، گزارش مشکل و prompt هوش مصنوعی باید معلومات شخصی ساختگی استفاده کند. استثنا باید SEC-006-009 را رعایت کند.
- **زمان کاربرد:** زمانی که پروژه بیرون از کار زنده معلومات می‌سازد یا استفاده می‌کند.
- **بررسی:** نام فایل و الگوی فیلد را بدون چاپ مقدار خصوصی احتمالی جستجو کنید. فایل آزمایش، notebook، ضبط، نمونهٔ پشتیبانی، معلومات ارزیابی هوش مصنوعی و کمپیوتر توسعه‌دهنده در محدوده را ببینید.
- **تنظیمات پروژه:** منبع معلومات ساختگی، استثنای تأییدشده، روش پنهان‌سازی، گیرنده، و تاریخ حذف.
- **تطبیق:** شخص ساختگی بسازید که با کاربر واقعی اشتباه نشود. دامنهٔ رزروشدهٔ نمونه و مقداری را استفاده کنید که با شخصی تماس گرفته نتواند. واردکردن از سیستم زنده را پیش‌فرض متوقف کنید. نمونه را پیش از افزودن به گزارش مشترک یا ابزار بیرونی بررسی کنید. در کاپی پنهان‌شدهٔ تأییدشده، نام، متن آزاد، تصویر و ترکیب فیلد را برای نشانهٔ هویت آزمایش کنید. ثبت واقعی در آزمایش را یافته بشمارید و کاپی نکنید.
- **آزمایش‌ها:**
  - `P1` آزمایش و نمایش با اشخاص ساختگی کار می‌کند.
  - `N1` نشانهٔ ساختگی معلومات زنده در فایل آزمایش، فرادادهٔ screenshot یا نمونهٔ هوش مصنوعی تشخیص داده می‌شود.
  - `N2` واردکردن بدون استثنای معتبر تأییدشده رد می‌شود.
  - `N3` پیام آزمایشی به آدرس یا تلفون واقعی نمی‌رسد.
  - `N4` نمونهٔ ساختگی پنهان‌شده در آزمایش تأییدشده با اصل آن وصل نمی‌شود.

### SEC-019-010 — Breach notification coordination / هماهنگی اطلاع‌رسانی افشا

**Baseline / سطح پایه:** Medium (approved / تأییدشده) — late or wrong notice can increase harm and legal problems. / اطلاع دیر یا نادرست می‌تواند زیان و مشکل حقوقی را زیاد کند.

#### English

- **Requirement:** The project must have approved steps and contacts for deciding whether, when and how to notify people, customers or authorities after possible exposure of personal data.
- **Applies when:** The project handles personal data.
- **Audit:** Walk through a synthetic case with the responsible people. Check who decides, needed facts, contact route, countries, evidence and plain English and Dari messages. An agent must not send a notice.
- **Project settings:** Privacy or legal contact, incident owner, customer duties, target time, message approver, and support plan. Link the steps to SEC-020-007.

#### دری

- **نیازمندی:** پروژه باید برای تصمیم دربارهٔ لزوم، زمان و روش اطلاع به اشخاص، مشتریان یا مراجع پس از افشای احتمالی معلومات شخصی مراحل و تماس تأییدشده داشته باشد.
- **زمان کاربرد:** زمانی که پروژه معلومات شخصی دارد.
- **بررسی:** حالت ساختگی را با اشخاص مسئول مرور کنید. تصمیم‌گیرنده، حقایق لازم، راه تماس، کشور، شواهد و پیام سادهٔ انگلیسی و دری را ببینید. ایجنت نباید اطلاع بفرستد.
- **تنظیمات پروژه:** تماس حریم خصوصی یا حقوقی، مسئول رویداد، مسئولیت مشتری، زمان هدف، تأییدکنندهٔ پیام، و پلان پشتیبانی. مراحل را به SEC-020-007 وصل کنید.
