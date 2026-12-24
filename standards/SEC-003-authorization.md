# SEC-003 — Authorization & Access Control / صلاحیت‌ها و کنترول دسترسی

**Version / نسخه:** 0.9.6-draft · **Status / وضعیت:** approved, baselines approved / تأییدشده، سطوح پایه تأییدشده

## Overview / معرفی

### English

**Purpose.** Make sure each person and service can reach only the data and actions they are allowed to use.

**Applies to** any project with accounts, roles, private data, customers kept apart from each other, or internal services. Mark a control `not_applicable`, with evidence, when the project has no such function.

**Rules for every control**

- The trusted server decides. Hiding a button or page is not authorization.
- Being signed in is not permission. Check the action and the item each time.
- The responsible project developer approves the roles, permitted actions and customer boundaries. Ask for anything missing; do not invent a role.
- Use the [access test](../guides/test-patterns.md) for every control about who may see or change something.
- Sign-in rules belong to [SEC-002](SEC-002-authentication.md). Session rules belong to [SEC-004](SEC-004-sessions.md).

**Exceptions.** Turning off a protection whose baseline is Critical needs the [two-person exception](../workflows/finding-approval.md).

**Reporting.** Follow [Security audit](../workflows/security-audit.md) and [Severity scoring](../guides/severity-scoring.md). Sources are in the [source map](../references/source-map.md).

### دری

**هدف.** اطمینان از اینکه هر شخص و خدمت تنها به معلومات و عملیات مجاز خود دسترسی دارد.

**کاربرد** برای هر پروژه‌ای که حساب، نقش، معلومات خصوصی، مشتریان جدا از هم یا خدمات داخلی دارد. اگر پروژه چنین وظیفه‌ای ندارد، کنترول را با شواهد `not_applicable` ثبت کنید.

**قوانین برای همهٔ کنترول‌ها**

- سرور قابل اعتماد تصمیم می‌گیرد. پنهان‌کردن دکمه یا صفحه، کنترول صلاحیت نیست.
- واردشدن به معنای داشتن اجازه نیست. هر بار عمل و مورد را بررسی کنید.
- توسعه‌دهندهٔ مسئول نقش‌ها، عملیات مجاز و مرز مشتریان را تأیید می‌کند. هر مورد نامعلوم را بپرسید و نقش از خود نسازید.
- برای هر کنترولی که تعیین می‌کند چه کسی چیزی را ببیند یا تغییر دهد، از [آزمایش دسترسی](../guides/test-patterns.md) استفاده کنید.
- قوانین ورود مربوط به [SEC-002](SEC-002-authentication.md) و قوانین نشست مربوط به [SEC-004](SEC-004-sessions.md) است.

**استثناها.** غیرفعال‌کردن محافظتی که سطح پایهٔ آن Critical است به [استثنای دو نفره](../workflows/finding-approval.md) نیاز دارد.

**گزارش.** [بررسی امنیتی](../workflows/security-audit.md) و [نمره‌دهی شدت خطر](../guides/severity-scoring.md) را رعایت کنید. منابع در [نقشهٔ منابع](../references/source-map.md) هستند.

## Controls / کنترول‌ها

### SEC-003-001 — Approved permission matrix, denied by default / جدول تأییدشدهٔ صلاحیت‌ها با رد پیش‌فرض

**Baseline / سطح پایه:** High (approved / تأییدشده) — without an agreed list, nobody can tell a mistake from a feature. / بدون فهرست توافق‌شده، اشتباه از قابلیت عادی جدا نمی‌شود.

#### English

- **Requirement:** The project must have an approved list of who may do what to which data. Anything not listed must be refused.
- **Applies when:** The project has more than one kind of user, or any private data or action.
- **Audit:** Compare the approved list with the roles, rules and routes in the code. Look for roles that nobody approved, routes with no rule and a default that allows access.
- **Project settings:** Roles, actions, data types, public items, and who approves changes.
- **Implementation:** Keep the rules in one shared place instead of repeating them in each route. Refuse when a rule, role or value is missing or the check fails with an error. Require an explicit mark for public routes, and make an unmarked route fail a test.
- **Tests:**
  - `P1` Each listed role can do its approved actions.
  - `N1` An action with no rule is refused.
  - `N2` An unknown or empty role is refused.
  - `N3` An error in the permission check refuses access.

#### دری

- **نیازمندی:** پروژه باید فهرست تأییدشده‌ای داشته باشد که نشان دهد چه کسی چه کاری را با کدام معلومات انجام داده می‌تواند. هر چیزی که در فهرست نیست باید رد شود.
- **زمان کاربرد:** زمانی که پروژه بیش از یک نوع کاربر، یا معلومات یا عمل خصوصی دارد.
- **بررسی:** فهرست تأییدشده را با نقش‌ها، قوانین و مسیرهای کد مقایسه کنید. نقش‌های تأییدنشده، مسیرهای بدون قانون و حالت پیش‌فرضی را که اجازه می‌دهد جستجو کنید.
- **تنظیمات پروژه:** نقش‌ها، عملیات، انواع معلومات، موارد عمومی و شخص تأییدکنندهٔ تغییرات.
- **تطبیق:** قوانین را در یک محل مشترک نگه دارید و در هر مسیر تکرار نکنید. اگر قانون، نقش یا مقدار موجود نیست یا بررسی خطا می‌دهد، رد کنید. برای مسیرهای عمومی علامت صریح بخواهید و کاری کنید که مسیر بی‌علامت در آزمایش ناکام شود.
- **آزمایش‌ها:**
  - `P1` هر نقش فهرست‌شده عملیات تأییدشدهٔ خود را انجام داده می‌تواند.
  - `N1` عمل بدون قانون رد می‌شود.
  - `N2` نقش ناشناخته یا خالی رد می‌شود.
  - `N3` خطا در بررسی صلاحیت، دسترسی را رد می‌کند.

### SEC-003-002 — Server-side check on every protected action / بررسی سمت سرور برای هر عمل محافظت‌شده

**Baseline / سطح پایه:** Critical (approved / تأییدشده) — a missing check opens the action to everyone. / نبود بررسی، عمل را برای همه باز می‌کند.

#### English

- **Requirement:** The server must check permission for every protected action, on every route that can perform it, before the action has any effect.
- **Applies when:** The project has any action or data that is not public.
- **Audit:** Start from the full input list in the report. For each protected action, find the check and confirm that it runs first. Include older versions, exports, real-time channels, file links, background jobs and direct calls between services.
- **Project settings:** Permission rules from SEC-003-001, and the message shown on refusal.
- **Implementation:** Place the check on the server where every route to the action must pass it. Read the user from the verified session, never from a request field. Check again when delayed work runs, because access may have changed. For real-time channels, check each subscription and message, not only the connection.
- **Tests:**
  - `P1` An allowed user completes the action.
  - `N1` The access test refuses a signed-out visitor and a user without permission, and nothing changes.
  - `N2` Every alternative route to the same action is also refused.
  - `N3` A user ID or role added to the request has no effect.
  - `N4` Delayed work is refused when access was removed before it ran.

#### دری

- **نیازمندی:** سرور باید برای هر عمل محافظت‌شده، در هر مسیری که آن را انجام داده می‌تواند، پیش از هر اثری صلاحیت را بررسی کند.
- **زمان کاربرد:** زمانی که پروژه عمل یا معلومات غیرعمومی دارد.
- **بررسی:** از فهرست کامل ورودی‌های گزارش آغاز کنید. برای هر عمل محافظت‌شده، بررسی را پیدا کنید و مطمئن شوید که اول اجرا می‌شود. نسخه‌های قدیمی، خروجی‌گیری، کانال‌های زنده، لینک فایل، کارهای پس‌زمینه و فراخوانی مستقیم میان خدمات را هم شامل کنید.
- **تنظیمات پروژه:** قوانین صلاحیت از SEC-003-001 و پیام هنگام رد.
- **تطبیق:** بررسی را در سرور و در محلی بگذارید که همهٔ مسیرهای آن عمل از آن بگذرند. کاربر را از نشست تأییدشده بخوانید، نه از فیلد درخواست. هنگام اجرای کار به‌تعویق‌افتاده دوباره بررسی کنید، زیرا دسترسی ممکن است تغییر کرده باشد. در کانال‌های زنده هر اشتراک و پیام را بررسی کنید، نه تنها اتصال را.
- **آزمایش‌ها:**
  - `P1` کاربر مجاز عمل را تکمیل می‌کند.
  - `N1` در آزمایش دسترسی، بازدیدکنندهٔ واردنشده و کاربر بدون صلاحیت رد می‌شوند و چیزی تغییر نمی‌کند.
  - `N2` همهٔ مسیرهای بدیل همان عمل هم رد می‌شوند.
  - `N3` شناسهٔ کاربر یا نقش اضافه‌شده به درخواست اثری ندارد.
  - `N4` اگر دسترسی پیش از اجرای کار به‌تعویق‌افتاده گرفته شود، آن کار رد می‌شود.

### SEC-003-003 — Object and record ownership checks / بررسی مالکیت هر شیء و ثبت

**Baseline / سطح پایه:** Critical (approved / تأییدشده) — changing an ID could open another person's data. / تغییر یک شناسه می‌تواند معلومات شخص دیگر را باز کند.

#### English

- **Requirement:** The server must confirm that the user may use the specific item in the request, including items inside lists, files, batches and nested data.
- **Applies when:** Users can view, change or refer to individual records or files.
- **Audit:** Find every place that accepts an ID, name, path or link. Check that the user is part of the lookup. Look closely at batches, search, counts, exports and references to a parent item.
- **Project settings:** Ownership and sharing rules, how access ends, and whether refusal says "not found" or "not allowed".
- **Implementation:** Include the allowed user in the data query, or check the loaded item before using it. Check every item in a batch. When an item is attached to another, check both. Hard-to-guess IDs help but never replace the check.
- **Tests:**
  - `P1` The owner and a person with approved shared access can use the item.
  - `N1` The access test refuses another user for reading, listing, changing, deleting and exporting.
  - `N2` A batch containing one forbidden item does not reveal or change that item.
  - `N3` A user cannot attach their item to another person's parent item.
  - `N4` Access stops when sharing is removed.

#### دری

- **نیازمندی:** سرور باید تأیید کند که کاربر اجازهٔ استفاده از همان مورد مشخص در درخواست را دارد، به‌شمول موارد داخل فهرست، فایل، گروه و معلومات تودرتو.
- **زمان کاربرد:** زمانی که کاربران ثبت یا فایل مشخصی را می‌بینند، تغییر می‌دهند یا به آن اشاره می‌کنند.
- **بررسی:** همهٔ محل‌هایی را که شناسه، نام، مسیر یا لینک می‌پذیرند پیدا کنید. ببینید که کاربر بخشی از جستجو است. گروه‌ها، جستجو، شمارش، خروجی‌گیری و اشاره به مورد والد را با دقت ببینید.
- **تنظیمات پروژه:** قوانین مالکیت و اشتراک، روش پایان دسترسی، و اینکه پیام رد «پیدا نشد» باشد یا «اجازه نیست».
- **تطبیق:** کاربر مجاز را در پرس‌وجوی معلومات شامل کنید، یا مورد بارگذاری‌شده را پیش از استفاده بررسی کنید. هر مورد گروه را بررسی کنید. وقتی یک مورد به مورد دیگر وصل می‌شود، هر دو را بررسی کنید. شناسهٔ غیرقابل‌حدس کمک می‌کند، اما هرگز جای بررسی را نمی‌گیرد.
- **آزمایش‌ها:**
  - `P1` مالک و شخص دارای اشتراک تأییدشده از مورد استفاده کرده می‌توانند.
  - `N1` در آزمایش دسترسی، کاربر دیگر برای خواندن، فهرست‌کردن، تغییر، حذف و خروجی‌گیری رد می‌شود.
  - `N2` گروهی که یک مورد ممنوع دارد، آن مورد را آشکار نمی‌کند و تغییر نمی‌دهد.
  - `N3` کاربر نمی‌تواند مورد خود را به مورد والد شخص دیگر وصل کند.
  - `N4` پس از لغو اشتراک، دسترسی پایان می‌یابد.

### SEC-003-004 — Field-level read and write permissions / صلاحیت خواندن و نوشتن در سطح فیلد

**Baseline / سطح پایه:** High (approved / تأییدشده) — users could read hidden fields or give themselves rights. / کاربر می‌تواند فیلد پنهان را بخواند یا به خود صلاحیت بدهد.

#### English

- **Requirement:** The server must decide which fields each user may read and which they may set. Fields such as role, owner, price, balance and verified status must never be set from ordinary input.
- **Applies when:** Different users see different fields, or records contain fields the user must not control.
- **Audit:** Compare stored fields with those accepted and returned. Look for code that copies a whole request into a record or returns a whole record. Check errors, exports, search and sorting for hidden fields.
- **Project settings:** Readable and writable fields for each role, and fields that only the system may set.
- **Implementation:** List accepted fields by name for each action. Build responses from a named list too. Set protected fields only in server code. Refuse or ignore extra fields in one consistent, approved way.
- **Tests:**
  - `P1` A user can read and change their permitted fields.
  - `N1` A protected field added to a create or update request does not change the record.
  - `N2` Hidden fields are missing from responses, lists, exports and errors.
  - `N3` Sorting, filtering or searching cannot reveal a hidden field.

#### دری

- **نیازمندی:** سرور باید تعیین کند هر کاربر کدام فیلدها را خوانده و کدام را تعیین کرده می‌تواند. فیلدهایی مانند نقش، مالک، قیمت، بیلانس و وضعیت تأیید هرگز نباید از ورودی عادی گرفته شوند.
- **زمان کاربرد:** زمانی که کاربران مختلف فیلدهای مختلف می‌بینند، یا ثبت‌ها فیلدهایی دارند که کاربر نباید کنترول کند.
- **بررسی:** فیلدهای ذخیره‌شده را با فیلدهای پذیرفته‌شده و برگشتی مقایسه کنید. کدی را که تمام درخواست را در ثبت کاپی می‌کند یا تمام ثبت را برمی‌گرداند پیدا کنید. خطا، خروجی، جستجو و ترتیب را برای فیلدهای پنهان بررسی کنید.
- **تنظیمات پروژه:** فیلدهای قابل خواندن و نوشتن برای هر نقش، و فیلدهایی که تنها سیستم تعیین می‌کند.
- **تطبیق:** فیلدهای پذیرفته‌شده را برای هر عمل با نام فهرست کنید. پاسخ را هم از فهرست نام‌دار بسازید. فیلدهای محافظت‌شده را تنها در کد سرور تعیین کنید. فیلدهای اضافی را به یک روش یکسان و تأییدشده رد کنید یا نادیده بگیرید.
- **آزمایش‌ها:**
  - `P1` کاربر فیلدهای مجاز خود را خوانده و تغییر داده می‌تواند.
  - `N1` فیلد محافظت‌شدهٔ اضافه‌شده به درخواست ساخت یا تغییر، ثبت را تغییر نمی‌دهد.
  - `N2` فیلدهای پنهان در پاسخ، فهرست، خروجی و خطا دیده نمی‌شوند.
  - `N3` ترتیب، فیلتر یا جستجو نمی‌تواند فیلد پنهان را آشکار کند.

### SEC-003-005 — Tenant isolation / جداسازی مشتریان

**Baseline / سطح پایه:** Critical (approved / تأییدشده) — one customer could read another customer's data. / یک مشتری می‌تواند معلومات مشتری دیگر را ببیند.

#### English

- **Requirement:** Data, files, caches, searches, jobs and settings of one customer must never be available to another. The customer must come from verified server data.
- **Applies when:** One system serves several customers, companies, schools, shops or teams that must stay apart.
- **Audit:** List every place that stores or moves customer data. Check how the customer is chosen and applied in each. Look for shared cache keys, search indexes, file paths, reports, support tools and jobs that run for all customers.
- **Project settings:** What counts as a customer, users who belong to several customers, approved cross-customer roles, and what is shared on purpose.
- **Implementation:** Take the customer from the verified session and confirm membership on each request. Apply the filter in a shared data layer so a developer cannot forget it. Add the customer to cache keys, file paths, search filters and job data. Where the database supports it, consider a second check there. Record every approved cross-customer access.
- **Tests:**
  - `P1` A member sees only their own customer's data.
  - `N1` The access test refuses a user from another customer in data, files, search, cache and exports.
  - `N2` Changing a customer ID in the address, header or body does not change access.
  - `N3` A background job for one customer cannot read or change another's data.
  - `N4` A user removed from a customer loses access.

#### دری

- **نیازمندی:** معلومات، فایل، cache، جستجو، کارها و تنظیمات یک مشتری هرگز نباید برای مشتری دیگر قابل دسترس باشد. مشتری باید از معلومات تأییدشدهٔ سرور تعیین شود.
- **زمان کاربرد:** زمانی که یک سیستم به چند مشتری، شرکت، مکتب، فروشگاه یا تیم خدمت می‌کند که باید جدا بمانند.
- **بررسی:** همهٔ محل‌هایی را که معلومات مشتری را ذخیره یا منتقل می‌کنند فهرست کنید. ببینید مشتری در هر کدام چگونه تعیین و تطبیق می‌شود. کلیدهای مشترک cache، فهرست جستجو، مسیر فایل، گزارش، ابزار پشتیبانی و کارهایی را که برای همهٔ مشتریان اجرا می‌شوند بررسی کنید.
- **تنظیمات پروژه:** تعریف مشتری، کاربران عضو چند مشتری، نقش‌های تأییدشده برای چند مشتری، و آنچه عمداً مشترک است.
- **تطبیق:** مشتری را از نشست تأییدشده بگیرید و عضویت را در هر درخواست تأیید کنید. فیلتر را در لایهٔ مشترک معلومات تطبیق کنید تا فراموش نشود. مشتری را در کلید cache، مسیر فایل، فیلتر جستجو و معلومات کارها بیفزایید. اگر پایگاه داده امکان دارد، بررسی دوم را هم در آنجا در نظر بگیرید. هر دسترسی تأییدشده به چند مشتری را ثبت کنید.
- **آزمایش‌ها:**
  - `P1` عضو تنها معلومات مشتری خود را می‌بیند.
  - `N1` در آزمایش دسترسی، کاربر مشتری دیگر در معلومات، فایل، جستجو، cache و خروجی رد می‌شود.
  - `N2` تغییر شناسهٔ مشتری در آدرس، header یا بدنه دسترسی را تغییر نمی‌دهد.
  - `N3` کار پس‌زمینهٔ یک مشتری نمی‌تواند معلومات مشتری دیگر را بخواند یا تغییر دهد.
  - `N4` کاربری که از مشتری حذف شده دسترسی را از دست می‌دهد.

### SEC-003-006 — Administrative boundaries / مرزهای دسترسی مدیریتی

**Baseline / سطح پایه:** High (approved / تأییدشده) — admin functions affect many users at once. / عملیات مدیریتی هم‌زمان بر کاربران زیادی اثر دارد.

#### English

- **Requirement:** Administrative functions must be separate from ordinary ones and limited to the smallest role that needs them. No single role may have unlimited access without approval.
- **Applies when:** The project has admin, support, finance, moderation or maintenance functions.
- **Audit:** List these functions, including scripts, hidden pages, debug tools and viewing the system as another user. Check the role and reach of each one.
- **Project settings:** Administrative roles, actions that need a second person, rules for acting as another user, and access limits by network or device.
- **Implementation:** Give each function its own permission instead of one general "admin" check. Require MFA as SEC-002-004 states. When staff act as a user, show it clearly, limit the time, record both identities and block sensitive changes unless approved. Keep maintenance tools away from public routes.
- **Tests:**
  - `P1` Each administrative role can use its own functions.
  - `N1` The access test refuses ordinary users on every administrative route, including hidden ones.
  - `N2` A support role cannot use finance or system functions.
  - `N3` Acting as another user ends on time and records both identities.

#### دری

- **نیازمندی:** عملیات مدیریتی باید از عملیات عادی جدا و محدود به کوچک‌ترین نقشی باشد که به آن نیاز دارد. هیچ نقشی نباید بدون تأیید دسترسی نامحدود داشته باشد.
- **زمان کاربرد:** زمانی که پروژه عملیات مدیریتی، پشتیبانی، مالی، نظارت محتوا یا نگهداری دارد.
- **بررسی:** این عملیات را فهرست کنید، به‌شمول اسکریپت‌ها، صفحات پنهان، ابزار debug و دیدن سیستم به‌جای کاربر دیگر. نقش و محدودهٔ هر کدام را ببینید.
- **تنظیمات پروژه:** نقش‌های مدیریتی، عملیاتی که به شخص دوم نیاز دارند، قوانین عمل‌کردن به‌جای کاربر، و محدودیت دسترسی بر اساس شبکه یا دستگاه.
- **تطبیق:** به هر عمل صلاحیت خودش را بدهید، نه یک بررسی عمومی «مدیر». مطابق SEC-002-004 از MFA استفاده کنید. وقتی کارمند به‌جای کاربر عمل می‌کند، آن را روشن نشان دهید، زمان را محدود کنید، هر دو هویت را ثبت کنید و تغییرات حساس را بدون تأیید مسدود کنید. ابزارهای نگهداری را از مسیرهای عمومی دور نگه دارید.
- **آزمایش‌ها:**
  - `P1` هر نقش مدیریتی عملیات خود را انجام داده می‌تواند.
  - `N1` در آزمایش دسترسی، کاربر عادی در همهٔ مسیرهای مدیریتی، حتی پنهان، رد می‌شود.
  - `N2` نقش پشتیبانی نمی‌تواند از عملیات مالی یا سیستمی استفاده کند.
  - `N3` عمل‌کردن به‌جای کاربر در زمان تعیین‌شده پایان می‌یابد و هر دو هویت ثبت می‌شوند.

### SEC-003-007 — Role assignment, change and removal / دادن، تغییر و گرفتن نقش

**Baseline / سطح پایه:** High (approved / تأییدشده) — a user could raise their own rights or keep old ones. / کاربر می‌تواند صلاحیت خود را بالا ببرد یا صلاحیت قدیمی را نگه دارد.

#### English

- **Requirement:** Only approved people may give, change or remove a role, and never one above their own authority. Changes must take effect on active sessions within the approved time.
- **Applies when:** Roles, memberships or permissions can change.
- **Audit:** Find every way a role can change: admin pages, invitations, sign-up, imports, provider groups and scripts. Check what happens to active sessions, API keys and shared links when access is removed.
- **Project settings:** Who may assign each role, time limit for a change to take effect, approval for high roles, temporary access and steps when someone leaves.
- **Implementation:** Check on the server that the person may assign that exact role to that user. Prevent self-promotion and removal of the last approved administrator. Make invitations single-use, expiring and tied to one person and role. When access is removed, refresh or end sessions and cancel the keys that depend on it. Record the old and new role.
- **Tests:**
  - `P1` An approved person assigns a permitted role and it takes effect.
  - `N1` A user cannot raise their own role or assign one above their authority.
  - `N2` A changed, reused or expired invitation is refused.
  - `N3` Removed access stops working in active sessions and keys within the approved time.
  - `N4` Two role changes at once cannot remove the last administrator.

#### دری

- **نیازمندی:** تنها اشخاص تأییدشده نقش را داده، تغییر داده یا گرفته می‌توانند، و هرگز نقشی بالاتر از صلاحیت خود. تغییر باید در مدت تأییدشده بر نشست‌های فعال اثر کند.
- **زمان کاربرد:** زمانی که نقش، عضویت یا صلاحیت تغییر کرده می‌تواند.
- **بررسی:** همهٔ راه‌های تغییر نقش را پیدا کنید: صفحهٔ مدیریت، دعوت، ثبت‌نام، واردکردن، گروه‌های ارائه‌دهنده و اسکریپت. ببینید هنگام گرفتن دسترسی، نشست‌های فعال، کلیدهای API و لینک‌های مشترک چه می‌شوند.
- **تنظیمات پروژه:** اشخاص مجاز برای دادن هر نقش، مهلت اثرکردن تغییر، تأیید نقش‌های بالا، دسترسی موقت و مراحل خروج یک شخص.
- **تطبیق:** در سرور بررسی کنید که شخص اجازهٔ دادن همان نقش به همان کاربر را دارد. از بالا بردن نقش خود و حذف آخرین مدیر تأییدشده جلوگیری کنید. دعوت باید یک‌بارمصرف، دارای انقضا و وصل به یک شخص و نقش باشد. هنگام گرفتن دسترسی، نشست‌ها را نوسازی یا ختم کنید و کلیدهای وابسته را باطل کنید. نقش قبلی و جدید را ثبت کنید.
- **آزمایش‌ها:**
  - `P1` شخص تأییدشده نقش مجاز را می‌دهد و اثر می‌کند.
  - `N1` کاربر نمی‌تواند نقش خود را بالا ببرد یا نقشی بالاتر از صلاحیت خود بدهد.
  - `N2` دعوت تغییریافته، تکراری یا منقضی رد می‌شود.
  - `N3` دسترسی گرفته‌شده در نشست‌ها و کلیدهای فعال در مدت تأییدشده از کار می‌افتد.
  - `N4` دو تغییر هم‌زمان نقش نمی‌توانند آخرین مدیر را حذف کنند.

### SEC-003-008 — Service identities and background job permissions / هویت خدمات و صلاحیت کارهای پس‌زمینه

**Baseline / سطح پایه:** High (approved / تأییدشده) — a service with broad rights can be used to bypass user limits. / خدمتی با صلاحیت زیاد می‌تواند برای دورزدن محدودیت کاربر استفاده شود.

#### English

- **Requirement:** Each service, job and integration must have its own identity and only the permissions it needs. Work done for a user must also respect that user's permissions.
- **Applies when:** Services call each other, jobs run in the background, or outside systems have access.
- **Audit:** List services, jobs, API keys and integrations with their permissions. Look for shared keys, trust based only on network location, and jobs that accept a user or customer without checking who created them.
- **Project settings:** Permissions for each identity, key owner and lifetime, jobs allowed to run for all users, and callers each service accepts.
- **Implementation:** Verify the calling service with a credential, not only its address. Pass the user's verified identity with the work, protect it from change, and check permission where the work happens. Validate queue messages like any other input. Use separate credentials for each environment.
- **Tests:**
  - `P1` Each service completes its approved work.
  - `N1` A service is refused an action outside its permissions.
  - `N2` A direct call without a valid service identity is refused, even from the internal network.
  - `N3` A job started by a user cannot reach data that user may not use.
  - `N4` A changed user or customer in a queue message is refused.

#### دری

- **نیازمندی:** هر خدمت، کار و اتصال بیرونی باید هویت جداگانه و تنها صلاحیت لازم را داشته باشد. کاری که برای کاربر انجام می‌شود باید صلاحیت همان کاربر را هم رعایت کند.
- **زمان کاربرد:** زمانی که خدمات یکدیگر را فرا می‌خوانند، کارها در پس‌زمینه اجرا می‌شوند یا سیستم‌های بیرونی دسترسی دارند.
- **بررسی:** خدمات، کارها، کلیدهای API و اتصالات را با صلاحیت‌هایشان فهرست کنید. کلید مشترک، اعتماد تنها بر اساس محل شبکه، و کارهایی را که کاربر یا مشتری را بدون بررسی سازندهٔ آن می‌پذیرند پیدا کنید.
- **تنظیمات پروژه:** صلاحیت هر هویت، مالک و عمر کلید، کارهایی که برای همهٔ کاربران اجرا شده می‌توانند، و فراخوان‌های مجاز هر خدمت.
- **تطبیق:** خدمت فراخوان را با اعتبارنامه تأیید کنید، نه تنها با آدرس آن. هویت تأییدشدهٔ کاربر را همراه کار بفرستید، از تغییر محافظت کنید و صلاحیت را در محل انجام کار بررسی کنید. پیام صف را مانند هر ورودی دیگر بررسی کنید. برای هر محیط اعتبارنامهٔ جدا استفاده کنید.
- **آزمایش‌ها:**
  - `P1` هر خدمت کار تأییدشدهٔ خود را تکمیل می‌کند.
  - `N1` عمل خارج از صلاحیت خدمت رد می‌شود.
  - `N2` فراخوانی مستقیم بدون هویت معتبر خدمت رد می‌شود، حتی از شبکهٔ داخلی.
  - `N3` کاری که کاربر آغاز کرده به معلومات غیرمجاز آن کاربر نمی‌رسد.
  - `N4` کاربر یا مشتری تغییریافته در پیام صف رد می‌شود.

### SEC-003-009 — Privileged action audit and access review / ثبت کارهای ویژه و مرور دسترسی

**Baseline / سطح پایه:** Medium (approved / تأییدشده) — it helps find misuse but does not stop it directly. / به کشف سوءاستفاده کمک می‌کند، اما مستقیماً مانع آن نمی‌شود.

#### English

- **Requirement:** The project must record privileged actions and important refusals, and a named person must review privileged access at the approved interval.
- **Applies when:** The project has privileged roles or services.
- **Audit:** Check that records show who acted, on what, when and with what result, without secrets. Confirm that the person acting cannot remove them. Ask for the date and result of the last access review.
- **Project settings:** Actions to record, review interval and reviewer, retention, and how unused access is removed.

#### دری

- **نیازمندی:** پروژه باید عملیات ویژه و ردهای مهم را ثبت کند و یک شخص مشخص باید دسترسی‌های ویژه را در فاصلهٔ زمانی تأییدشده مرور کند.
- **زمان کاربرد:** زمانی که پروژه نقش یا خدمت دارای صلاحیت ویژه دارد.
- **بررسی:** ببینید که ثبت‌ها شخص، مورد، زمان و نتیجه را بدون اسرار نشان می‌دهند. تأیید کنید که انجام‌دهندهٔ عمل نمی‌تواند آن‌ها را حذف کند. تاریخ و نتیجهٔ آخرین مرور دسترسی را بخواهید.
- **تنظیمات پروژه:** عملیات قابل ثبت، فاصله و شخص مرورکننده، مدت نگهداری، و روش گرفتن دسترسی بی‌استفاده.
