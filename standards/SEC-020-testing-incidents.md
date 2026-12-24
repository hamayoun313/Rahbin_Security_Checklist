# SEC-020 — Security Testing & Incident Response / آزمایش امنیتی و پاسخ به رویداد

**Version / نسخه:** 0.9.6-draft · **Status / وضعیت:** approved, baselines approved / تأییدشده، سطوح پایه تأییدشده

## Overview / معرفی

### English

**Purpose.** Find and correct weaknesses with safe tests, and respond quickly and clearly when a security problem happens.

**Applies to** every project. Mark a control `not_applicable`, with evidence, only when its named function does not exist.

**Rules for every control**

- Test only the approved local or test environment, with synthetic data. Live, outside or costly testing needs separate written permission.
- An agent may observe, explain and recommend. A person approves containment, recovery, deletion, live changes and messages.
- A finding, its fix and production deployment need the approvals in [Finding approval](../workflows/finding-approval.md) and [Production deployment](../workflows/production-deployment.md).
- Do not install a tool or send code to an outside service without permission.
- "No finding" means only that the performed tests found nothing. Report what was not checked.

**Exceptions.** Turning off a protection whose baseline is Critical needs the [two-person exception](../workflows/finding-approval.md).

**Reporting.** Follow [Security audit](../workflows/security-audit.md) and [Severity scoring](../guides/severity-scoring.md). Sources are in the [source map](../references/source-map.md).

### دری

**هدف.** یافتن و اصلاح ضعف با آزمایش مصون، و پاسخ سریع و روشن هنگام مشکل امنیتی.

**کاربرد** برای هر پروژه. کنترول را تنها زمانی با شواهد `not_applicable` ثبت کنید که وظیفهٔ نام‌بردهٔ آن وجود ندارد.

**قوانین برای همهٔ کنترول‌ها**

- تنها محیط محلی یا آزمایشی تأییدشده را با معلومات ساختگی آزمایش کنید. آزمایش زنده، بیرونی یا پرهزینه اجازهٔ جداگانهٔ نوشته می‌خواهد.
- ایجنت مشاهده، توضیح و پیشنهاد کرده می‌تواند. شخص مهار، بازیابی، حذف، تغییر زنده و پیام را تأیید می‌کند.
- یافته، اصلاح و نشر محیط اصلی تأییدهای [تأیید یافته](../workflows/finding-approval.md) و [نشر در محیط اصلی](../workflows/production-deployment.md) را می‌خواهد.
- بدون اجازه ابزار نصب نکنید و کد را به خدمت بیرونی نفرستید.
- «یافته‌ای نیست» تنها به این معنا است که آزمایش‌های انجام‌شده چیزی پیدا نکردند. موارد بررسی‌نشده را گزارش دهید.

**استثناها.** غیرفعال‌کردن محافظتی که سطح پایهٔ آن Critical است به [استثنای دو نفره](../workflows/finding-approval.md) نیاز دارد.

**گزارش.** [بررسی امنیتی](../workflows/security-audit.md) و [نمره‌دهی شدت خطر](../guides/severity-scoring.md) را رعایت کنید. منابع در [نقشهٔ منابع](../references/source-map.md) هستند.

## Controls / کنترول‌ها

### SEC-020-001 — Threat model and testing scope / مدل تهدید و محدودهٔ آزمایش

**Baseline / سطح پایه:** Medium (approved / تأییدشده) — testing without a clear target can miss the main danger. / آزمایش بدون هدف روشن خطر اصلی را پیدا نمی‌کند.

#### English

- **Requirement:** The project must record what it protects, possible attackers, trust boundaries, important misuse cases and the exact places tests may touch.
- **Applies when:** Every project. This control always applies.
- **Audit:** Compare the record with inputs, data flow, roles, outside services and recent changes. Look for missing payment, administrator, AI, recovery and partner paths.
- **Project settings:** Important assets, risks accepted, approved environments, accounts, times, forbidden actions, stop contact, and review events.

#### دری

- **نیازمندی:** پروژه باید آنچه محافظت می‌کند، مهاجم احتمالی، مرز اعتماد، سوءاستفادهٔ مهم و محل دقیق مجاز آزمایش را ثبت کند.
- **زمان کاربرد:** هر پروژه. این کنترول همیشه کاربرد دارد.
- **بررسی:** ثبت را با ورودی، جریان معلومات، نقش، خدمت بیرونی و تغییر اخیر مقایسه کنید. مسیر ناموجود پرداخت، مدیر، هوش مصنوعی، بازیابی و شریک را جستجو کنید.
- **تنظیمات پروژه:** مورد مهم، خطر پذیرفته‌شده، محیط، حساب و زمان تأییدشده، عمل ممنوع، تماس توقف، و زمان مرور.

### SEC-020-002 — Test plan and schedule / پلان و زمان‌بندی آزمایش

**Baseline / سطح پایه:** Medium (approved / تأییدشده) — unplanned tests are easy to skip before a release. / آزمایش بدون پلان پیش از نشر به‌آسانی فراموش می‌شود.

#### English

- **Requirement:** The project must have an approved plan that links important risks and controls to a test, owner, environment and schedule.
- **Applies when:** Every project. This control always applies.
- **Audit:** Compare the plan with applicable High and Critical controls and changed functions. Check failed, skipped and old results. Look for tests that depend on live data or a certain running order.
- **Project settings:** Tests at each change, before release and on a schedule; time limit; pass rule; responsible person; and approval for skipped tests.

#### دری

- **نیازمندی:** پروژه باید پلان تأییدشده‌ای داشته باشد که خطر و کنترول مهم را به آزمایش، مالک، محیط و زمان وصل کند.
- **زمان کاربرد:** هر پروژه. این کنترول همیشه کاربرد دارد.
- **بررسی:** پلان را با کنترول‌های High و Critical مرتبط و وظیفهٔ تغییریافته مقایسه کنید. نتیجهٔ ناکام، حذف‌شده و کهنه را ببینید. آزمایش وابسته به معلومات زنده یا ترتیب خاص را جستجو کنید.
- **تنظیمات پروژه:** آزمایش هر تغییر، پیش از نشر و زمان‌بندی‌شده؛ حد زمان؛ قانون موفقیت؛ شخص مسئول؛ و تأیید آزمایش حذف‌شده.

### SEC-020-003 — Code, dependency and secret checks / بررسی کد، وابستگی و اسرار

**Baseline / سطح پایه:** High (approved / تأییدشده) — common weaknesses can enter with any code change. / ضعف عام می‌تواند با هر تغییر کد وارد شود.

#### English

- **Requirement:** Approved checks for code, dependencies, secrets and settings must run on important changes. Serious results must be reviewed by a person before release.
- **Applies when:** The project has code or configuration.
- **Audit:** Check tool version, rules, last run, skipped files and ignored results. Place harmless known patterns in a local copy to prove that each check works. Combine tool results with manual review of important paths.
- **Project settings:** Approved local tools, languages and files covered, result limits, release rule, ignored-result approval, and update time.
- **Implementation:** Prefer offline tools and fixed versions. Cover production code, build files, infrastructure settings and dependencies. Check changed code quickly and the full project on a schedule. Fail clearly when a tool cannot read a part or stops early. Confirm important results in the source. Tie each ignored result to an exact place, reason and end date. Protect tool output from secrets.
- **Tests:**
  - `P1` A clean synthetic project completes and shows every covered area.
  - `N1` A harmless unsafe code pattern, made-up secret, bad setting and made-up vulnerable dependency are each found.
  - `N2` A stopped tool, unreadable file or missing check cannot be reported as passed.
  - `N3` An expired or wide ignored-result rule fails.
  - `N4` A new problem in an ignored file is still reported.

#### دری

- **نیازمندی:** بررسی تأییدشدهٔ کد، وابستگی، راز و تنظیمات باید در تغییر مهم اجرا شود. نتیجهٔ جدی باید پیش از نشر توسط شخص مرور شود.
- **زمان کاربرد:** زمانی که پروژه کد یا تنظیمات دارد.
- **بررسی:** نسخهٔ ابزار، قانون، آخرین اجرا، فایل حذف‌شده و نتیجهٔ نادیده‌گرفته‌شده را ببینید. الگوی بی‌ضرر شناخته‌شده را در کاپی محلی بگذارید تا کارکرد هر بررسی ثابت شود. نتیجهٔ ابزار را با مرور دستی مسیر مهم یکجا کنید.
- **تنظیمات پروژه:** ابزار محلی، زبان و فایل تأییدشده، حد نتیجه، قانون نشر، تأیید نادیده‌گرفتن، و زمان به‌روزرسانی.
- **تطبیق:** ابزار بدون انترنت و نسخهٔ ثابت را ترجیح دهید. کد اصلی، فایل build، تنظیم زیرساخت و وابستگی را پوشش دهید. کد تغییریافته را سریع و تمام پروژه را در زمان معین بررسی کنید. اگر ابزار بخشی را خوانده نتواند یا زود متوقف شود، روشن ناکام شوید. نتیجهٔ مهم را در منبع تأیید کنید. هر نادیده‌گرفتن را به محل دقیق، دلیل و تاریخ پایان وصل کنید. راز را از خروجی ابزار دور نگه دارید.
- **آزمایش‌ها:**
  - `P1` پروژهٔ ساختگی پاک تکمیل و هر بخش پوشش‌یافته نشان داده می‌شود.
  - `N1` الگوی کد غیرمصون بی‌ضرر، راز ساختگی، تنظیم بد و وابستگی آسیب‌پذیر ساختگی هر کدام پیدا می‌شود.
  - `N2` ابزار متوقف، فایل خوانده‌نشده یا بررسی ناموجود موفق گزارش نمی‌شود.
  - `N3` قانون نادیده‌گرفتن منقضی یا وسیع ناکام می‌شود.
  - `N4` مشکل جدید در فایل نادیده‌گرفته‌شده باز هم گزارش می‌شود.

### SEC-020-004 — Authorization and negative testing / آزمایش صلاحیت و حالات منفی

**Baseline / سطح پایه:** High (approved / تأییدشده) — normal tests often check only the correct user and path. / آزمایش عادی اغلب تنها کاربر و مسیر درست را می‌بیند.

#### English

- **Requirement:** The project must test important permissions, inputs, limits and workflows with refused, changed, repeated and simultaneous actions.
- **Applies when:** The project has private data, accounts, important actions or limits.
- **Audit:** Map tests to roles, objects and High or Critical controls. Use the [test patterns](../guides/test-patterns.md). Look for tests that check only the screen, only a status code or only one user.
- **Project settings:** Roles and synthetic accounts, permitted actions, limits, environments, and approval for load or security tools.
- **Implementation:** Send requests directly to the local server. Check stored data, messages and outside mock calls as well as the answer. Test the owner, another user, a signed-out visitor, a lower role and another customer where they exist. Add boundary values, missing steps, replay and two requests at once. Keep each test independent, limited and safe to repeat. Do not weaken a control to make a test pass.
- **Tests:**
  - `P1` The correct user completes each important workflow.
  - `N1` The access test refuses every unapproved identity and leaves data unchanged.
  - `N2` Changed, missing, repeated and out-of-order requests are refused as approved.
  - `N3` Simultaneous requests do not exceed a limit or repeat an action.
  - `N4` Removing a test copy's permission check makes at least one test fail.

#### دری

- **نیازمندی:** پروژه باید صلاحیت، ورودی، حد و روند مهم را با عمل ردشده، تغییریافته، تکراری و هم‌زمان آزمایش کند.
- **زمان کاربرد:** زمانی که پروژه معلومات خصوصی، حساب، عمل مهم یا حد دارد.
- **بررسی:** آزمایش را به نقش، مورد و کنترول High یا Critical وصل کنید. از [الگوهای آزمایش](../guides/test-patterns.md) استفاده کنید. آزمایشی را که تنها صفحه، کد وضعیت یا یک کاربر را می‌بیند جستجو کنید.
- **تنظیمات پروژه:** نقش و حساب ساختگی، عمل مجاز، حد، محیط، و تأیید ابزار فشار یا امنیت.
- **تطبیق:** درخواست را مستقیم به سرور محلی بفرستید. معلومات ذخیره‌شده، پیام و فراخوانی mock بیرونی را همراه پاسخ ببینید. مالک، کاربر دیگر، بازدیدکنندهٔ واردنشده، نقش پایین و مشتری دیگر موجود را آزمایش کنید. مقدار مرزی، مرحلهٔ ناموجود، تکرار و دو درخواست هم‌زمان را بیفزایید. هر آزمایش را مستقل، محدود و مصون برای تکرار بسازید. برای موفق‌شدن آزمایش کنترول را ضعیف نکنید.
- **آزمایش‌ها:**
  - `P1` کاربر درست هر روند مهم را تکمیل می‌کند.
  - `N1` در آزمایش دسترسی هر هویت تأییدنشده رد و معلومات بدون تغییر می‌ماند.
  - `N2` درخواست تغییریافته، ناموجود، تکراری و بی‌ترتیب مطابق تصمیم رد می‌شود.
  - `N3` درخواست هم‌زمان از حد نمی‌گذرد و عمل را تکرار نمی‌کند.
  - `N4` حذف بررسی صلاحیت در کاپی آزمایشی حداقل یک آزمایش را ناکام می‌کند.

### SEC-020-005 — Finding triage and tracking / ارزیابی و پیگیری یافته‌ها

**Baseline / سطح پایه:** Medium (approved / تأییدشده) — a confirmed problem can be forgotten without an owner. / مشکل تأییدشده بدون مالک فراموش می‌شود.

#### English

- **Requirement:** Every finding must have a unique ID, evidence, severity, owner, decision, target time and status until it is verified, rejected with a reason or accepted through an approved process.
- **Applies when:** Every project that receives a finding.
- **Audit:** Compare reports, issue lists and approvals. Look for changed severity without a reason, duplicate records, overdue work, missing evidence and "fixed" findings without a retest.
- **Project settings:** Tracking place, access, target time for each severity, owner, overdue escalation, and accepted-risk review date.

#### دری

- **نیازمندی:** هر یافته باید شناسهٔ یکتا، شواهد، شدت، مالک، تصمیم، زمان هدف و وضعیت داشته باشد تا تأیید نهایی، با دلیل رد یا با روند تأییدشده پذیرفته شود.
- **زمان کاربرد:** هر پروژه‌ای که یافته دریافت می‌کند.
- **بررسی:** گزارش، فهرست مشکل و تأیید را مقایسه کنید. تغییر شدت بدون دلیل، ثبت تکراری، کار گذشته از مهلت، شواهد ناموجود و یافتهٔ «اصلاح‌شده» بدون آزمایش دوباره را جستجو کنید.
- **تنظیمات پروژه:** محل پیگیری، دسترسی، زمان هدف هر شدت، مالک، ارجاع مورد دیر، و تاریخ مرور خطر پذیرفته‌شده.

### SEC-020-006 — Retesting and regression / آزمایش دوباره و رگرسیون

**Baseline / سطح پایه:** High (approved / تأییدشده) — a change may hide the test without removing the weakness. / تغییر ممکن است آزمایش را پنهان کند، اما ضعف را حذف نکند.

#### English

- **Requirement:** Every approved fix must be tested against the original failure and nearby cases. The project must keep a regression test where practical and confirm that normal functions still work.
- **Applies when:** A finding was changed or marked fixed.
- **Audit:** Read the original evidence, approved change and new result. Look for a removed failing test, a different environment, one tested route while others remain and a result written by the person who made the change without review.
- **Project settings:** Retester, required evidence, environment, related checks, and action when a test cannot run.
- **Implementation:** Prove the test fails on the old vulnerable version where it is safe and available. Run it on the fix, then test other routes, users, values and repeated actions. Search for the same mistake elsewhere. Mark the finding `verified` only when every required test passes; until then keep it `implemented`. Mark a test that cannot run `blocked` and say why. Do not erase the first result. Production deployment needs its own approval.
- **Tests:**
  - `P1` The original safe test fails before the fix and passes after it.
  - `N1` Another route or value cannot reproduce the original weakness.
  - `N2` A missing, skipped or different test cannot mark the finding verified.
  - `N3` A related normal function that breaks makes the fix fail.
  - `N4` Returning the weakness in a test copy makes the regression test fail.

#### دری

- **نیازمندی:** هر اصلاح تأییدشده باید در برابر ناکامی اصلی و حالت‌های نزدیک آزمایش شود. پروژه باید در صورت عملی‌بودن آزمایش رگرسیون نگه دارد و کارکرد عادی را تأیید کند.
- **زمان کاربرد:** زمانی که یافته تغییر کرده یا اصلاح‌شده ثبت شده است.
- **بررسی:** شواهد اصلی، تغییر تأییدشده و نتیجهٔ جدید را بخوانید. آزمایش ناکام حذف‌شده، محیط متفاوت، آزمایش یک مسیر با باقی‌ماندن دیگران و نتیجهٔ مرورنشدهٔ سازندهٔ تغییر را جستجو کنید.
- **تنظیمات پروژه:** آزمایش‌کنندهٔ دوباره، شواهد لازم، محیط، بررسی مرتبط، و اقدام هنگام اجرا نشدن آزمایش.
- **تطبیق:** اگر نسخهٔ آسیب‌پذیر قدیمی مصون و موجود است، ثابت کنید آزمایش در آن ناکام می‌شود. آن را روی اصلاح اجرا و سپس مسیر، کاربر، مقدار و عمل تکراری دیگر را آزمایش کنید. همان اشتباه را در جای دیگر جستجو کنید. یافته را تنها پس از موفقیت همهٔ آزمایش‌های لازم `verified` ثبت کنید؛ تا آن زمان `implemented` نگه دارید. آزمایشی را که اجرا نمی‌شود `blocked` ثبت و دلیل را بنویسید. نتیجهٔ اول را پاک نکنید. نشر محیط اصلی تأیید جداگانه می‌خواهد.
- **آزمایش‌ها:**
  - `P1` آزمایش مصون اصلی پیش از اصلاح ناکام و پس از آن موفق می‌شود.
  - `N1` مسیر یا مقدار دیگر ضعف اصلی را دوباره ایجاد نمی‌کند.
  - `N2` آزمایش ناموجود، حذف‌شده یا متفاوت یافته را تأیید نهایی کرده نمی‌تواند.
  - `N3` خراب‌شدن وظیفهٔ عادی مرتبط اصلاح را ناکام می‌سازد.
  - `N4` برگرداندن ضعف در کاپی آزمایشی آزمایش رگرسیون را ناکام می‌کند.

### SEC-020-007 — Incident roles, contacts and escalation / نقش‌ها، تماس‌ها و ارجاع رویداد

**Baseline / سطح پایه:** High (approved / تأییدشده) — confusion wastes the most important first minutes. / سردرگمی مهم‌ترین دقایق اول را ضایع می‌کند.

#### English

- **Requirement:** The project must have approved incident roles, backup people, protected contact methods, severity rules and steps for passing a problem on.
- **Applies when:** The project runs a service, holds private data or releases software.
- **Audit:** Walk through a synthetic report outside working hours. Check who decides, who acts and who speaks to customers. Look for old contacts, one person in every role and plans stored only in the affected system.
- **Project settings:** Incident leader, technical and privacy contacts, backup people, severity, response times, outside contacts, and approved message channel. Include key providers and suppliers who must help during an incident.
- **Implementation:** Keep a short contact list outside the main system and review it on schedule. Give one person clear leadership, with authority written in advance. Separate facts, estimates and unknown points. Use a safe channel when normal accounts may be affected. Do not put secrets or personal data in messages. Outside messages need the named approver. Test contacts without contacting real people unexpectedly.
- **Tests:**
  - `P1` A synthetic serious report reaches the mock leader and creates an incident record.
  - `N1` When the first contact does not answer, the backup receives it within the approved time.
  - `N2` A person without the role cannot close the incident or approve an outside message.
  - `N3` The plan remains available when the main test system is offline.

#### دری

- **نیازمندی:** پروژه باید نقش رویداد، شخص جایگزین، راه تماس محافظت‌شده، قانون شدت و مراحل ارجاع تأییدشده داشته باشد.
- **زمان کاربرد:** زمانی که پروژه خدمت اجرا می‌کند، معلومات خصوصی دارد یا نرم‌افزار نشر می‌کند.
- **بررسی:** گزارش ساختگی بیرون از ساعت کار را مرور کنید. تصمیم‌گیرنده، انجام‌دهنده و شخص مسئول گفتگو با مشتری را ببینید. تماس کهنه، یک شخص در همهٔ نقش‌ها و پلان ذخیره‌شده تنها در سیستم متأثر را جستجو کنید.
- **تنظیمات پروژه:** رهبر رویداد، تماس فنی و حریم خصوصی، شخص جایگزین، شدت، زمان پاسخ، تماس بیرونی، و کانال تأییدشدهٔ پیام. ارائه‌دهندگان و تأمین‌کنندگان مهمی را که باید هنگام رویداد کمک کنند شامل کنید.
- **تطبیق:** فهرست کوتاه تماس را بیرون از سیستم اصلی نگه دارید و به‌موقع مرور کنید. رهبری روشن را به یک شخص با صلاحیت از پیش نوشته بدهید. حقیقت، تخمین و مورد نامعلوم را جدا کنید. وقتی حساب عادی متأثر است، کانال مصون را استفاده کنید. راز یا معلومات شخصی را در پیام نگذارید. پیام بیرونی تأییدکنندهٔ مشخص می‌خواهد. تماس را بدون تماس ناگهانی با شخص واقعی آزمایش کنید.
- **آزمایش‌ها:**
  - `P1` گزارش جدی ساختگی به رهبر mock می‌رسد و ثبت رویداد می‌سازد.
  - `N1` وقتی تماس اول پاسخ نمی‌دهد، شخص جایگزین در زمان تأییدشده آن را دریافت می‌کند.
  - `N2` شخص بدون نقش رویداد را بسته یا پیام بیرونی را تأیید کرده نمی‌تواند.
  - `N3` پلان در نبود سیستم آزمایشی اصلی قابل دسترس می‌ماند.

### SEC-020-008 — Containment and recovery / مهار و بازیابی

**Baseline / سطح پایه:** High (approved / تأییدشده) — a rushed action can increase damage or remove evidence. / اقدام عجولانه می‌تواند زیان را زیاد یا شواهد را حذف کند.

#### English

- **Requirement:** The project must have approved options to limit damage and recover safely. Each option must state its effect, who approves it, evidence to keep and how to return.
- **Applies when:** The project runs a service or releases software.
- **Audit:** Walk through stolen accounts, leaked secrets, malicious updates, data exposure and an unavailable provider. Check that shutdown, access removal, key replacement and restore steps exist. Never run them on the live system.
- **Project settings:** Approved actions, person who decides, target time, minimum service, customer effect, recovery proof, and emergency-only rights.
- **Implementation:** Prefer the smallest action that stops harm, such as closing one route or account. Save needed evidence before changing a system when this does not increase danger. Remove the cause before restoring service. Use a known safe build and SEC-017 recovery steps. Change affected credentials through a person. Check access, data, logs and important functions, then watch closely for return of the problem. Bring services back in the approved order and check restored files for signs of attack before use.
- **Tests:**
  - `P1` A test environment contains the synthetic incident and returns to an approved safe state.
  - `N1` A person or agent without approval cannot use a live containment action.
  - `N2` The blocked test account, key or route cannot be used after containment.
  - `N3` Recovery stops when the cause, unsafe build or damaged data remains.
  - `N4` A failed step has a safe tested alternative or a clear stop.

#### دری

- **نیازمندی:** پروژه باید گزینهٔ تأییدشده برای محدودکردن زیان و بازیابی مصون داشته باشد. هر گزینه باید اثر، تأییدکننده، شواهد لازم و راه بازگشت را بیان کند.
- **زمان کاربرد:** زمانی که پروژه خدمت اجرا یا نرم‌افزار نشر می‌کند.
- **بررسی:** حساب دزدیده‌شده، راز افشاشده، به‌روزرسانی مخرب، افشای معلومات و نبود ارائه‌دهنده را مرور کنید. مراحل خاموش‌کردن، گرفتن دسترسی، تعویض کلید و بازیابی را ببینید. هرگز آن را در سیستم زنده اجرا نکنید.
- **تنظیمات پروژه:** اقدام تأییدشده، تصمیم‌گیرنده، زمان هدف، حداقل خدمت، اثر مشتری، ثبوت بازیابی، و صلاحیت تنها اضطراری.
- **تطبیق:** کوچک‌ترین اقدام متوقف‌کنندهٔ زیان، مانند بستن یک مسیر یا حساب، را ترجیح دهید. اگر خطر را زیاد نمی‌کند، پیش از تغییر سیستم شواهد لازم را ذخیره کنید. پیش از بازگشت خدمت علت را حذف کنید. build شناخته‌شدهٔ مصون و مراحل SEC-017 را استفاده کنید. اعتبارنامهٔ متأثر را یک شخص تعویض کند. دسترسی، معلومات، لاگ و وظیفهٔ مهم را بررسی و بازگشت مشکل را با دقت نظارت کنید. خدمات را به ترتیب تأییدشده برگردانید و فایل بازیابی‌شده را پیش از استفاده برای نشانهٔ حمله بررسی کنید.
- **آزمایش‌ها:**
  - `P1` محیط آزمایشی رویداد ساختگی را مهار و به وضعیت مصون تأییدشده برمی‌گردد.
  - `N1` شخص یا ایجنت بدون تأیید اقدام مهار زنده را استفاده کرده نمی‌تواند.
  - `N2` حساب، کلید یا مسیر آزمایشی مسدودشده پس از مهار استفاده نمی‌شود.
  - `N3` با باقی‌ماندن علت، build غیرمصون یا معلومات خراب، بازیابی متوقف می‌شود.
  - `N4` مرحلهٔ ناکام بدیل آزمایش‌شدهٔ مصون یا توقف روشن دارد.

### SEC-020-009 — Evidence handling / مدیریت شواهد

**Baseline / سطح پایه:** Medium (approved / تأییدشده) — missing or changed evidence can lead to a wrong conclusion. / شواهد ناموجود یا تغییریافته می‌تواند نتیجهٔ نادرست بدهد.

#### English

- **Requirement:** Incident evidence must be collected only when needed, protected from change, linked to its source and time, and deleted or kept under an approved rule.
- **Applies when:** The project investigates a finding or incident.
- **Audit:** Check original records, copies, hashes, access, movements and private data. Look for screenshots without a source and evidence kept in an open chat. Never collect data outside the approved scope.
- **Project settings:** Evidence types, collector, storage, readers, transfer method, retention, incident hold, and legal contact.

#### دری

- **نیازمندی:** شواهد رویداد باید تنها هنگام نیاز جمع، از تغییر محافظت، به منبع و زمان وصل و مطابق قانون تأییدشده حذف یا نگهداری شود.
- **زمان کاربرد:** زمانی که پروژه یافته یا رویداد را تحقیق می‌کند.
- **بررسی:** ثبت اصلی، کاپی، هش، دسترسی، انتقال و معلومات خصوصی را ببینید. screenshot بدون منبع و شواهد در گفتگوی باز را جستجو کنید. هرگز بیرون از محدودهٔ تأییدشده معلومات جمع نکنید.
- **تنظیمات پروژه:** نوع شواهد، جمع‌کننده، محل، خواننده، روش انتقال، مدت نگهداری، توقف حذف برای رویداد، و تماس حقوقی.

### SEC-020-010 — Exercises and lessons learned / تمرین و درس‌های آموخته‌شده

**Baseline / سطح پایه:** Medium (approved / تأییدشده) — a written plan can fail when people try it for the first time. / پلان نوشته ممکن است در اولین اجرا ناکام شود.

#### English

- **Requirement:** The project must practice its incident plan on schedule and after a serious event, record what worked and give each improvement an owner and date.
- **Applies when:** The project has an incident plan.
- **Audit:** Read the last practice and real incident review, with private details removed. Check time, decisions, missing contacts and unfinished improvements. Review the system and process, not who to blame.
- **Project settings:** Practice schedule, scenarios, people, permitted environment, target times, improvement owner, and repeat date.

#### دری

- **نیازمندی:** پروژه باید پلان رویداد را به‌موقع و پس از رویداد جدی تمرین کند، نتیجه را ثبت کند و به هر بهبود مالک و تاریخ بدهد.
- **زمان کاربرد:** زمانی که پروژه پلان رویداد دارد.
- **بررسی:** آخرین تمرین و مرور رویداد واقعی را بدون جزئیات خصوصی بخوانید. زمان، تصمیم، تماس ناموجود و بهبود ناتمام را ببینید. سیستم و روند را مرور کنید، نه اینکه چه کسی ملامت است.
- **تنظیمات پروژه:** زمان تمرین، حالت، شخص، محیط مجاز، زمان هدف، مالک بهبود، و تاریخ تکرار.
