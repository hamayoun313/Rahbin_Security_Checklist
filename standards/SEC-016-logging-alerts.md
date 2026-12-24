# SEC-016 — Logging, Monitoring & Security Alerts / ثبت، نظارت و هشدارهای امنیتی

**Version / نسخه:** 0.9.6-draft · **Status / وضعیت:** approved, baselines approved / تأییدشده، سطوح پایه تأییدشده

## Overview / معرفی

### English

**Purpose.** Record the events needed to notice and investigate an attack, warn the right person in time and keep private data out of the records.

**Applies to** any project that runs a service, stores data or has accounts. Mark a control `not_applicable`, with evidence, when the project has no such function.

**Rules for every control**

- The responsible project developer chooses the tools, alert limits, recipients, retention and readers. Ask for missing values; do not invent them.
- Test with synthetic events and a local mock receiver. Never send a test alert to a real person or service without permission.
- Read only the log samples the developer supplies. Do not copy private log content into a report.
- An AI agent may explain an alert, but a person decides what to do about it.
- Privacy rules belong to [SEC-019](SEC-019-privacy.md), and response steps to [SEC-020](SEC-020-testing-incidents.md).
- Attack alerts and honeypots record only the approved evidence. They do not attack back, scan the other party or collect secrets.

**Exceptions.** Turning off a protection whose baseline is Critical needs the [two-person exception](../workflows/finding-approval.md).

**Reporting.** Follow [Security audit](../workflows/security-audit.md) and [Severity scoring](../guides/severity-scoring.md). Sources are in the [source map](../references/source-map.md).

### دری

**هدف.** ثبت رویدادهای لازم برای دیدن و تحقیق حمله، هشدار به‌موقع به شخص درست و دور نگه‌داشتن معلومات خصوصی از ثبت‌ها.

**کاربرد** برای هر پروژه‌ای که خدمت اجرا می‌کند، معلومات ذخیره می‌کند یا حساب دارد. اگر پروژه چنین وظیفه‌ای ندارد، کنترول را با شواهد `not_applicable` ثبت کنید.

**قوانین برای همهٔ کنترول‌ها**

- توسعه‌دهندهٔ مسئول ابزار، حد هشدار، گیرنده، مدت نگهداری و خواننده را تعیین می‌کند. مقدار نامعلوم را بپرسید و از خود نسازید.
- با رویداد ساختگی و گیرندهٔ mock محلی آزمایش کنید. بدون اجازه هرگز هشدار آزمایشی به شخص یا خدمت واقعی نفرستید.
- تنها نمونهٔ لاگ داده‌شده توسط توسعه‌دهنده را بخوانید. محتوای خصوصی لاگ را در گزارش کاپی نکنید.
- ایجنت هوش مصنوعی هشدار را توضیح داده می‌تواند، اما شخص دربارهٔ اقدام تصمیم می‌گیرد.
- قوانین حریم خصوصی مربوط به [SEC-019](SEC-019-privacy.md) و مراحل پاسخ مربوط به [SEC-020](SEC-020-testing-incidents.md) است.
- هشدار حمله و honeypot تنها شواهد تأییدشده را ثبت می‌کند. حملهٔ متقابل نمی‌کند، طرف مقابل را اسکن نمی‌کند و راز جمع نمی‌کند.

**استثناها.** غیرفعال‌کردن محافظتی که سطح پایهٔ آن Critical است به [استثنای دو نفره](../workflows/finding-approval.md) نیاز دارد.

**گزارش.** [بررسی امنیتی](../workflows/security-audit.md) و [نمره‌دهی شدت خطر](../guides/severity-scoring.md) را رعایت کنید. منابع در [نقشهٔ منابع](../references/source-map.md) هستند.

## Controls / کنترول‌ها

### SEC-016-001 — Security event coverage / پوشش رویدادهای امنیتی

**Baseline / سطح پایه:** High (approved / تأییدشده) — an attack that is not recorded cannot be noticed or investigated. / حملهٔ ثبت‌نشده دیده یا تحقیق نمی‌شود.

#### English

- **Requirement:** The project must record the approved list of security events, both successful and refused, on every route that can cause them.
- **Applies when:** The project has accounts, private data, important actions or administration.
- **Audit:** Compare the approved list with the code. Check sign-in, recovery, permission refusal, role change, rate limits, exports, payments, secret use, settings and administrator actions. Look for old routes, jobs and errors that record nothing.
- **Project settings:** Events to record, the reason for each, and events that also need an alert.
- **Implementation:** Record important events on the server, in the same place where the decision is made. Record the attempt and its result. Do not let the client decide what is recorded. Use one shared function so that new routes follow the same format. When a change must not happen without a record, save both together.
- **Tests:**
  - `P1` Each listed action creates one correct record.
  - `N1` A refused sign-in, forbidden action and rate limit also create records.
  - `N2` The same action through an old route or background job is recorded.
  - `N3` A user cannot stop or change the record by changing the request.

#### دری

- **نیازمندی:** پروژه باید فهرست تأییدشدهٔ رویدادهای امنیتی، موفق و ردشده، را در هر مسیری که آن را ایجاد کرده می‌تواند ثبت کند.
- **زمان کاربرد:** زمانی که پروژه حساب، معلومات خصوصی، عمل مهم یا مدیریت دارد.
- **بررسی:** فهرست تأییدشده را با کد مقایسه کنید. ورود، بازیابی، رد صلاحیت، تغییر نقش، محدودیت درخواست، خروجی، پرداخت، استفادهٔ راز، تنظیمات و کار مدیر را ببینید. مسیر قدیمی، کار پس‌زمینه و خطای بدون ثبت را جستجو کنید.
- **تنظیمات پروژه:** رویداد قابل ثبت، دلیل هر کدام، و رویدادی که هشدار هم می‌خواهد.
- **تطبیق:** رویداد مهم را در سرور و همان محل تصمیم ثبت کنید. تلاش و نتیجه را بنویسید. نگذارید برنامهٔ کاربر تعیین کند چه ثبت شود. از یک تابع مشترک استفاده کنید تا مسیر جدید همان شکل را داشته باشد. اگر تغییر نباید بدون ثبت انجام شود، هر دو را باهم ذخیره کنید.
- **آزمایش‌ها:**
  - `P1` هر عمل فهرست‌شده یک ثبت درست می‌سازد.
  - `N1` ورود ردشده، عمل ممنوع و محدودیت درخواست هم ثبت می‌شود.
  - `N2` همان عمل از مسیر قدیمی یا کار پس‌زمینه ثبت می‌شود.
  - `N3` کاربر با تغییر درخواست نمی‌تواند ثبت را متوقف کند یا تغییر دهد.

### SEC-016-002 — Structured records, correlation and time / ثبت ساختاریافته، ارتباط و زمان

**Baseline / سطح پایه:** Medium (approved / تأییدشده) — records that do not match are slow to investigate. / ثبت‌های ناهماهنگ تحقیق را کند می‌کنند.

#### English

- **Requirement:** Security records must use one structure and show the time with its time zone, event, result, user or service reference, target reference and a number that joins records from the same request.
- **Applies when:** The project records security events.
- **Audit:** Follow one synthetic request through all services. Check field names, clock settings, missing references and whether text from a user can create a false line.
- **Project settings:** Required fields, time source, reference format, and permitted clock difference.

#### دری

- **نیازمندی:** ثبت امنیتی باید یک ساختار داشته باشد و زمان با منطقهٔ زمانی، رویداد، نتیجه، مرجع کاربر یا خدمت، مرجع مورد و شماره‌ای را نشان دهد که ثبت‌های یک درخواست را وصل می‌کند.
- **زمان کاربرد:** زمانی که پروژه رویداد امنیتی ثبت می‌کند.
- **بررسی:** یک درخواست ساختگی را در همهٔ خدمات دنبال کنید. نام فیلد، تنظیم ساعت، مرجع ناموجود و امکان ساخت سطر جعلی با متن کاربر را ببینید.
- **تنظیمات پروژه:** فیلد لازم، منبع زمان، شکل مرجع، و تفاوت زمانی مجاز.

### SEC-016-003 — Redaction of secrets and personal data / پنهان‌سازی اسرار و معلومات شخصی

**Baseline / سطح پایه:** High (approved / تأییدشده) — a log can become a second copy of private data. / لاگ می‌تواند کاپی دوم معلومات خصوصی شود.

#### English

- **Requirement:** Records, traces, metrics and alerts must not contain passwords, codes, tokens, keys, full payment data or personal data that is not needed.
- **Applies when:** The project records or sends any technical information.
- **Audit:** Send made-up private values through forms, headers, addresses, errors, jobs and outside calls. Search every log, trace, alert and dashboard for them. Look for full request, response or object logging.
- **Project settings:** Fields that may be recorded, fields that must be shortened or hidden, and who approves temporary detailed logging.
- **Implementation:** Choose permitted fields by name instead of recording a whole object. Replace a user's name or contact with an internal reference where possible. Apply shared hiding rules before data leaves the service, then check again at the collector. Remove private values from addresses and error text. Give temporary detailed logging an owner and end time. If a secret was recorded, follow SEC-009-009.
- **Tests:**
  - `P1` A normal event keeps the fields needed for investigation.
  - `N1` A made-up password, token, card number and private message are missing from all outputs.
  - `N2` They are also missing when nested, encoded in an address or included in an error.
  - `N3` A new unlisted field is not recorded automatically.

#### دری

- **نیازمندی:** ثبت، trace، سنجش و هشدار نباید رمز، کد، توکن، کلید، معلومات کامل پرداخت یا معلومات شخصی غیرضروری داشته باشد.
- **زمان کاربرد:** زمانی که پروژه معلومات فنی را ثبت یا ارسال می‌کند.
- **بررسی:** مقدار خصوصی ساختگی را از فورم، header، آدرس، خطا، کار و فراخوانی بیرونی بگذرانید. هر لاگ، trace، هشدار و صفحهٔ نظارت را برای آن جستجو کنید. ثبت کامل درخواست، پاسخ یا شیء را پیدا کنید.
- **تنظیمات پروژه:** فیلد قابل ثبت، فیلدی که باید کوتاه یا پنهان شود، و شخص تأییدکنندهٔ ثبت مفصل موقت.
- **تطبیق:** فیلد مجاز را با نام انتخاب کنید و تمام شیء را ثبت نکنید. در صورت امکان نام یا تماس کاربر را با مرجع داخلی جایگزین کنید. قانون مشترک پنهان‌سازی را پیش از خروج معلومات از خدمت اجرا و در محل جمع‌آوری دوباره بررسی کنید. مقدار خصوصی را از آدرس و متن خطا حذف کنید. به ثبت مفصل موقت مالک و زمان پایان بدهید. اگر راز ثبت شده، SEC-009-009 را اجرا کنید.
- **آزمایش‌ها:**
  - `P1` رویداد عادی فیلدهای لازم برای تحقیق را دارد.
  - `N1` رمز، توکن، شماره کارت و پیام خصوصی ساختگی در هیچ خروجی نیست.
  - `N2` این مقدارها در حالت تودرتو، رمزبندی‌شده در آدرس یا داخل خطا هم دیده نمی‌شوند.
  - `N3` فیلد جدید فهرست‌نشده خودکار ثبت نمی‌شود.

### SEC-016-004 — Log access and tamper protection / دسترسی لاگ و محافظت از دستکاری

**Baseline / سطح پایه:** High (approved / تأییدشده) — an attacker often tries to read or erase the records. / مهاجم اغلب تلاش می‌کند ثبت‌ها را بخواند یا پاک کند.

#### English

- **Requirement:** Only approved people and services may read security records. The application and its administrators must not be able to change or erase them unnoticed.
- **Applies when:** The project stores security records.
- **Audit:** Check who can read, write, export, delete and change retention. Look for public dashboards, shared accounts and an application account that can delete its own records.
- **Project settings:** Readers, administrators, separate storage, export approval, and protection period.
- **Implementation:** Send records soon to a separate protected place. Give the application permission to add only, and give readers permission to read only. Use storage that prevents changes for the approved period where the risk needs it. Record access, exports and retention changes. Encrypt transport and storage as SEC-010 states. Treat log text as untrusted when showing it in a dashboard.
- **Tests:**
  - `P1` The application adds a record and an approved person reads it.
  - `N1` The access test refuses ordinary users and other customers.
  - `N2` The application account cannot change or delete an existing record.
  - `N3` A deletion, export or retention change creates its own protected record.
  - `N4` A script marker inside a record appears as text in the viewer.

#### دری

- **نیازمندی:** تنها شخص و خدمت تأییدشده باید ثبت امنیتی را خوانده بتواند. برنامه و مدیران آن نباید ثبت را بی‌خبر تغییر داده یا پاک کرده بتوانند.
- **زمان کاربرد:** زمانی که پروژه ثبت امنیتی ذخیره می‌کند.
- **بررسی:** ببینید چه کسی خوانده، نوشته، خارج، حذف یا مدت نگهداری را تغییر داده می‌تواند. صفحهٔ نظارت عمومی، حساب مشترک و حساب برنامه با صلاحیت حذف ثبت خود را جستجو کنید.
- **تنظیمات پروژه:** خوانندگان، مدیران، محل جدا، تأیید خروجی، و مدت محافظت.
- **تطبیق:** ثبت را زود به محل جداگانهٔ محافظت‌شده بفرستید. به برنامه تنها صلاحیت افزودن و به خواننده تنها صلاحیت خواندن بدهید. در صورت نیاز خطر، ذخیره‌ای را استفاده کنید که در مدت تأییدشده مانع تغییر شود. دسترسی، خروجی و تغییر مدت نگهداری را ثبت کنید. انتقال و ذخیره را مطابق SEC-010 رمزگذاری کنید. متن لاگ را هنگام نمایش غیرقابل اعتماد بشمارید.
- **آزمایش‌ها:**
  - `P1` برنامه ثبت می‌افزاید و شخص تأییدشده آن را می‌خواند.
  - `N1` در آزمایش دسترسی، کاربر عادی و مشتری دیگر رد می‌شوند.
  - `N2` حساب برنامه ثبت موجود را تغییر داده یا حذف کرده نمی‌تواند.
  - `N3` حذف، خروجی یا تغییر مدت نگهداری ثبت محافظت‌شدهٔ خود را می‌سازد.
  - `N4` نشانهٔ اسکریپت داخل ثبت در صفحهٔ نمایش به‌صورت متن دیده می‌شود.

### SEC-016-005 — Retention and deletion / نگهداری و حذف

**Baseline / سطح پایه:** Medium (approved / تأییدشده) — short storage hides an attack, while long storage adds privacy risk. / نگهداری کوتاه حمله را پنهان و نگهداری طولانی خطر حریم خصوصی را زیاد می‌کند.

#### English

- **Requirement:** Each kind of security record must have an approved retention period, storage limit and automatic deletion rule. Records needed for an active incident must be protected from deletion.
- **Applies when:** The project stores security records.
- **Audit:** Compare settings with the approved period in every copy, archive and outside service. Check that old records are really deleted and that a full disk does not remove important ones early.
- **Project settings:** Period and reason for each kind, storage limit, incident hold and who can approve it. Do not guess a legal period.

#### دری

- **نیازمندی:** هر نوع ثبت امنیتی باید مدت نگهداری، حد ذخیره و قانون حذف خودکار تأییدشده داشته باشد. ثبت لازم برای رویداد فعال باید از حذف محافظت شود.
- **زمان کاربرد:** زمانی که پروژه ثبت امنیتی ذخیره می‌کند.
- **بررسی:** تنظیمات هر کاپی، آرشیف و خدمت بیرونی را با مدت تأییدشده مقایسه کنید. ببینید ثبت قدیمی واقعاً حذف می‌شود و دیسک پر ثبت مهم را زود پاک نمی‌کند.
- **تنظیمات پروژه:** مدت و دلیل هر نوع، حد ذخیره، توقف حذف برای رویداد و شخص تأییدکنندهٔ آن. مدت قانونی را حدس نزنید.

### SEC-016-006 — Alert rules, recipients and escalation / قوانین، گیرندگان و ارجاع هشدار

**Baseline / سطح پایه:** High (approved / تأییدشده) — a record nobody sees does not stop an attack. / ثبتی که کسی نمی‌بیند حمله را متوقف نمی‌کند.

#### English

- **Requirement:** The project must have approved alerts for serious security events, a named recipient and backup person, a target time and steps for passing the alert on.
- **Applies when:** The project runs a service that people depend on or that holds private data.
- **Audit:** Compare rules with the event list. Look for alerts without an owner, channels nobody watches, limits chosen without a reason and alerts that repeat private data. Do not contact a real recipient.
- **Project settings:** Events and limits, severity, recipient, backup, response time, quiet hours, and escalation steps.
- **Implementation:** Alert on signs such as reuse of an old refresh token, many refused actions, a new administrator, turned-off protection or a large export. Include time, event reference, affected part and first safe step, but no secret. Record who accepted the alert. Pass it to the next person when time ends. Protect alert settings and record every change.
- **Tests:**
  - `P1` A synthetic serious event reaches the local mock recipient with the needed details.
  - `N1` An event below the approved limit does not create a serious alert.
  - `N2` An unaccepted alert goes to the backup person after the approved time.
  - `N3` The alert contains no made-up secret or private message.
  - `N4` An unapproved user cannot turn off or change an alert.

#### دری

- **نیازمندی:** پروژه باید برای رویداد جدی امنیتی هشدار تأییدشده، گیرندهٔ مشخص و جایگزین، زمان هدف و مراحل ارجاع داشته باشد.
- **زمان کاربرد:** زمانی که پروژه خدمتی اجرا می‌کند که مردم به آن وابسته‌اند یا معلومات خصوصی دارد.
- **بررسی:** قوانین را با فهرست رویداد مقایسه کنید. هشدار بدون مالک، کانالی که کسی نمی‌بیند، حد بدون دلیل و هشداری که معلومات خصوصی را تکرار می‌کند جستجو کنید. با گیرندهٔ واقعی تماس نگیرید.
- **تنظیمات پروژه:** رویداد و حد، شدت، گیرنده، جایگزین، زمان پاسخ، ساعات سکوت، و مراحل ارجاع.
- **تطبیق:** برای نشانه‌هایی مانند استفادهٔ دوباره از توکن نوسازی قدیمی، ردهای زیاد، مدیر جدید، محافظت خاموش‌شده یا خروجی بزرگ هشدار بدهید. زمان، مرجع رویداد، بخش متأثر و اولین قدم مصون را بدون راز شامل کنید. پذیرندهٔ هشدار را ثبت کنید. پس از پایان مهلت به شخص بعدی بفرستید. تنظیمات هشدار را محافظت و هر تغییر را ثبت کنید.
- **آزمایش‌ها:**
  - `P1` رویداد جدی ساختگی با جزئیات لازم به گیرندهٔ mock محلی می‌رسد.
  - `N1` رویداد پایین‌تر از حد تأییدشده هشدار جدی نمی‌سازد.
  - `N2` هشدار پذیرفته‌نشده پس از مهلت به شخص جایگزین می‌رود.
  - `N3` هشدار راز یا پیام خصوصی ساختگی ندارد.
  - `N4` کاربر تأییدنشده هشدار را خاموش یا تغییر داده نمی‌تواند.

### SEC-016-007 — Alert flooding control / کنترول انبوه هشدارها

**Baseline / سطح پایه:** Medium (approved / تأییدشده) — too many messages can hide the important one. / پیام زیاد می‌تواند پیام مهم را پنهان کند.

#### English

- **Requirement:** Repeated alerts must be grouped and limited without losing the first alert, the count or a new, more serious event.
- **Applies when:** The project sends alerts.
- **Audit:** Create many equal local events, then one different serious event. Check the first message, group count, final record and message cost. Look for users who can fill the channel on purpose.
- **Project settings:** Grouping rule and time, message limit, events that are never held back, and review of noisy rules.

#### دری

- **نیازمندی:** هشدار تکراری باید گروه‌بندی و محدود شود، بدون اینکه هشدار اول، تعداد یا رویداد جدید و جدی‌تر از دست برود.
- **زمان کاربرد:** زمانی که پروژه هشدار می‌فرستد.
- **بررسی:** رویدادهای محلی یکسان زیاد و سپس یک رویداد جدی متفاوت بسازید. پیام اول، تعداد گروه، ثبت نهایی و هزینهٔ پیام را ببینید. کاربری را که عمداً کانال را پر کرده می‌تواند جستجو کنید.
- **تنظیمات پروژه:** قانون و مدت گروه‌بندی، حد پیام، رویدادی که هرگز نگه داشته نمی‌شود، و مرور قانون پرپیام.

### SEC-016-008 — Logging and alerting failure / خرابی لاگ و هشدار

**Baseline / سطح پایه:** Medium (approved / تأییدشده) — silence can mean safety or a broken monitor. / سکوت می‌تواند نشانهٔ امنیت یا خرابی نظارت باشد.

#### English

- **Requirement:** The project must notice when recording or alerting stops, and must have an approved decision for each important action: continue with a protected temporary copy or stop.
- **Applies when:** The project depends on security records or alerts.
- **Audit:** Stop the local collector, fill its test storage and block its test network. Check for a separate health warning, lost records, private data in temporary files and use of too much memory.
- **Project settings:** Health-check time, temporary storage limit, actions that must stop, and recovery steps.

#### دری

- **نیازمندی:** پروژه باید توقف ثبت یا هشدار را تشخیص دهد و برای هر عمل مهم تصمیم تأییدشده داشته باشد: ادامه با کاپی موقت محافظت‌شده یا توقف.
- **زمان کاربرد:** زمانی که پروژه به ثبت یا هشدار امنیتی وابسته است.
- **بررسی:** جمع‌کنندهٔ محلی را متوقف، ذخیرهٔ آزمایشی آن را پر و شبکهٔ آزمایشی را مسدود کنید. هشدار جداگانهٔ سلامت، ثبت ازدست‌رفته، معلومات خصوصی در فایل موقت و مصرف زیاد حافظه را ببینید.
- **تنظیمات پروژه:** زمان بررسی سلامت، حد ذخیرهٔ موقت، عملی که باید متوقف شود، و مراحل بازیابی.

### SEC-016-009 — Detection testing / آزمایش تشخیص

**Baseline / سطح پایه:** Medium (approved / تأییدشده) — an alert rule may look correct but never work. / قانون هشدار ممکن است درست به نظر برسد، اما هرگز کار نکند.

#### English

- **Requirement:** The project must test its important detection rules on a schedule and after changes, from the event to the person or mock receiver.
- **Applies when:** The project has security alerts.
- **Audit:** Ask for the last test date, event, result and corrected problems. Run approved synthetic events locally. Check that an old field name or silent rule causes a failed test.
- **Project settings:** Rules to test, schedule, safe receiver, expected time, and owner of failed tests.

#### دری

- **نیازمندی:** پروژه باید قوانین مهم تشخیص را به‌طور منظم و پس از تغییر، از رویداد تا شخص یا گیرندهٔ mock، آزمایش کند.
- **زمان کاربرد:** زمانی که پروژه هشدار امنیتی دارد.
- **بررسی:** تاریخ، رویداد، نتیجه و مشکل اصلاح‌شدهٔ آخرین آزمایش را بخواهید. رویداد ساختگی تأییدشده را محلی اجرا کنید. ببینید نام قدیمی فیلد یا قانون خاموش سبب ناکامی آزمایش می‌شود.
- **تنظیمات پروژه:** قوانین قابل آزمایش، زمان‌بندی، گیرندهٔ مصون، زمان مورد انتظار، و مسئول آزمایش ناکام.

### SEC-016-010 — Attack alerts in the admin panel / هشدار حمله در پنل مدیر

**Baseline / سطح پایه:** High (approved / تأییدشده) — an attack that administrators do not see can continue. / حمله‌ای که مدیران نمی‌بینند ادامه پیدا کرده می‌تواند.

#### English

- **Requirement:** When the project detects an approved attack sign, it must show a security alert directly in the admin panel. If the project has no admin panel, ask for the approved administrator view and record that the panel part does not apply. The alert must also follow the recipients and escalation in SEC-016-006.
- **Applies when:** The project runs a service, has accounts or holds private data.
- **Audit:** Ask whether the project has an admin panel. Compare the approved attack signs with the alerts that appear directly in that panel. Look for alerts that exist only in a log, a panel that ordinary users can open, and attack signs with no alert.
- **Project settings:** Attack signs that must alert, admin panel or approved administrator view, who may see the alert, and the time by which the alert must appear.
- **Implementation:** Raise the alert on the server when the approved attack sign happens, including refused sign-in bursts, rate-limit hits, permission refusals, honeypot hits and other approved signs. Show the alert directly in the admin panel. Include time, event reference, affected part and first safe step. Do not show a password, code, token, key or unnecessary personal data. Keep the admin panel behind the approved administrator permission. Record who opened or accepted the alert.
- **Tests:**
  - `P1` A synthetic approved attack sign shows an alert directly in the admin panel with the needed details.
  - `P2` An administrator can open and accept that alert.
  - `N1` An ordinary user cannot open the admin panel alert view.
  - `N2` The alert contains no made-up secret or private message.
  - `N3` An attack sign that is only written to a log, with no admin panel alert, fails the check.
  - `N4` An unapproved user cannot turn off or hide the admin panel alert.

#### دری

- **نیازمندی:** وقتی پروژه نشانهٔ تأییدشدهٔ حمله را تشخیص دهد، باید هشدار امنیتی را مستقیم در پنل مدیر نشان دهد. اگر پروژه پنل مدیر ندارد، صفحهٔ تأییدشدهٔ مدیر را بپرسید و ثبت کنید که بخش پنل کاربرد ندارد. هشدار باید گیرنده و ارجاع SEC-016-006 را هم رعایت کند.
- **زمان کاربرد:** زمانی که پروژه خدمت اجرا می‌کند، حساب دارد یا معلومات خصوصی نگه می‌دارد.
- **بررسی:** بپرسید آیا پروژه پنل مدیر دارد. نشانه‌های تأییدشدهٔ حمله را با هشدارهایی که مستقیم در آن پنل دیده می‌شود مقایسه کنید. هشداری که تنها در لاگ است، پنلی که کاربر عادی باز کرده می‌تواند، و نشانهٔ حمله بدون هشدار را جستجو کنید.
- **تنظیمات پروژه:** نشانهٔ حمله‌ای که باید هشدار دهد، پنل مدیر یا صفحهٔ تأییدشدهٔ مدیر، کسی که هشدار را دیده می‌تواند، و زمانی که هشدار باید ظاهر شود.
- **تطبیق:** وقتی نشانهٔ تأییدشدهٔ حمله رخ دهد، هشدار را در سرور بسازید، به‌شمول ورود ردشدهٔ پی‌درپی، رسیدن به محدودیت درخواست، رد صلاحیت، برخورد با honeypot و دیگر نشانه‌های تأییدشده. هشدار را مستقیم در پنل مدیر نشان دهید. زمان، مرجع رویداد، بخش متأثر و اولین قدم مصون را شامل کنید. رمز، کد، توکن، کلید یا معلومات شخصی غیرضروری نشان ندهید. پنل مدیر را پشت صلاحیت تأییدشدهٔ مدیر نگه دارید. کسی که هشدار را باز یا قبول کرده ثبت کنید.
- **آزمایش‌ها:**
  - `P1` نشانهٔ حملهٔ ساختگی تأییدشده، هشدار را با جزئیات لازم مستقیم در پنل مدیر نشان می‌دهد.
  - `P2` مدیر می‌تواند آن هشدار را باز و قبول کند.
  - `N1` کاربر عادی صفحهٔ هشدار پنل مدیر را باز کرده نمی‌تواند.
  - `N2` هشدار راز یا پیام خصوصی ساختگی ندارد.
  - `N3` نشانهٔ حمله‌ای که تنها در لاگ نوشته شود و هشدار پنل مدیر نداشته باشد، بررسی را ناکام می‌کند.
  - `N4` کاربر تأییدنشده هشدار پنل مدیر را خاموش یا پنهان کرده نمی‌تواند.

### SEC-016-011 — Security honeypots and approved attacker information / تلهٔ امنیتی و معلومات تأییدشدهٔ مهاجم

**Baseline / سطح پایه:** High (approved / تأییدشده) — a trap that records too much, or no trap at all, either leaks data or misses a probe. / تله‌ای که زیاد ثبت کند، یا نبود تله، یا معلومات را افشا می‌کند یا جستجوی حمله را از دست می‌دهد.

#### English

- **Requirement:** The project must have approved security honeypots that detect suspicious activity. A normal user has no reason to touch them. A hit must create a security record, log only the approved attacker information, and raise the admin panel alert in SEC-016-010. The project must not attack back, scan the other party or contact them.
- **Applies when:** The project runs a service, API or admin panel that outsiders can reach.
- **Audit:** Ask for the approved honeypot list. Check that each honeypot uses no real private data, that a normal user path does not hit it, and that a hit records only the approved attacker information. Look for honeypots that store passwords, codes, tokens or full request bodies.
- **Project settings:** Honeypot list, approved attacker-information fields, retention, readers, and the alert that a hit must raise. Do not invent a retention period.
- **Implementation:** Use decoy routes, unused names, canary records or similar honeypots that hold no real secret or private user data. Treat any hit as suspicious activity. Record time, honeypot reference, source reference, path and result, plus any other attacker-information field the developer approved. Hide or shorten personal data as SEC-016-003 and SEC-019 require. Store the record with the protection in SEC-016-004. A honeypot must not weaken a real control or give access to real data.
- **Tests:**
  - `P1` A synthetic hit on an approved honeypot creates one record of the approved attacker information and one admin panel alert.
  - `P2` A normal user journey does not hit a honeypot.
  - `N1` The honeypot record contains no made-up password, token or private message.
  - `N2` The honeypot does not return real private data or a real secret.
  - `N3` An ordinary user cannot read or delete the honeypot records.
  - `N4` The project does not send a probe, scan or message back to the source of the hit.

#### دری

- **نیازمندی:** پروژه باید honeypotهای امنیتی تأییدشده داشته باشد که فعالیت مشکوک را تشخیص دهند. کاربر عادی دلیلی برای دست‌زدن به آن‌ها ندارد. برخورد باید ثبت امنیتی بسازد، تنها معلومات تأییدشدهٔ مهاجم را ثبت کند و هشدار پنل مدیر در SEC-016-010 را ایجاد کند. پروژه نباید حملهٔ متقابل کند، طرف مقابل را اسکن کند یا با او تماس بگیرد.
- **زمان کاربرد:** زمانی که پروژه خدمت، API یا پنل مدیری دارد که افراد بیرونی به آن می‌رسند.
- **بررسی:** فهرست تأییدشدهٔ honeypot را بخواهید. ببینید هر honeypot معلومات خصوصی واقعی ندارد، مسیر کاربر عادی به آن نمی‌خورد، و برخورد تنها معلومات تأییدشدهٔ مهاجم را ثبت می‌کند. هر honeypot که رمز، کد، توکن یا بدنهٔ کامل درخواست را ذخیره کند جستجو کنید.
- **تنظیمات پروژه:** فهرست honeypot، فیلد معلومات تأییدشدهٔ مهاجم، مدت نگهداری، خوانندگان، و هشداری که برخورد باید بسازد. مدت نگهداری را از خود نسازید.
- **تطبیق:** از مسیر فریب، نام استفاده‌نشده، ثبت نشانه یا honeypot مشابه استفاده کنید که راز واقعی یا معلومات خصوصی کاربر واقعی ندارد. هر برخورد را فعالیت مشکوک بشمارید. زمان، مرجع honeypot، مرجع منبع، مسیر و نتیجه را ثبت کنید، به‌اضافهٔ هر فیلد دیگر معلومات مهاجم که توسعه‌دهنده تأیید کرده است. معلومات شخصی را مطابق SEC-016-003 و SEC-019 پنهان یا کوتاه کنید. ثبت را با محافظت SEC-016-004 نگه دارید. honeypot نباید کنترول واقعی را ضعیف کند یا به معلومات واقعی دسترسی بدهد.
- **آزمایش‌ها:**
  - `P1` برخورد ساختگی با honeypot تأییدشده یک ثبت از معلومات تأییدشدهٔ مهاجم و یک هشدار پنل مدیر می‌سازد.
  - `P2` مسیر عادی کاربر به honeypot نمی‌خورد.
  - `N1` ثبت honeypot رمز، توکن یا پیام خصوصی ساختگی ندارد.
  - `N2` honeypot معلومات خصوصی واقعی یا راز واقعی برنمی‌گرداند.
  - `N3` کاربر عادی ثبت honeypot را خوانده یا حذف کرده نمی‌تواند.
  - `N4` پروژه به منبع برخورد، کاوش، اسکن یا پیام پس نمی‌فرستد.
