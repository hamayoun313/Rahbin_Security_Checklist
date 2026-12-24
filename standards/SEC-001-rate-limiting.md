# SEC-001 — Rate Limiting & Abuse Prevention / محدودسازی درخواست‌ها و جلوگیری از سوءاستفاده

**Version / نسخه:** 0.9.3-draft · **Status / وضعیت:** approved, baselines approved / تأییدشده، سطوح پایه تأییدشده

## Overview / معرفی

### English

**Purpose.** Stop attackers and faulty clients from guessing credentials, flooding users with messages, exhausting resources or running up costs, without locking out legitimate users.

**Applies to** any project with sign-in, one-time codes, an API, expensive work, paid providers or actions that can be abused. Mark a control `not_applicable`, with evidence, when the project has no such operation.

**Rules for every control**

- The server makes the decision. Where a first-party interface exists, it must also show the limit and prevent repeated submission, but it is never the only protection. For an API with no first-party client, record that the interface part does not apply.
- Every limit comes from the responsible project developer: what is counted, threshold, window, identity scope, restriction, duration, reset rule, exceptions and behavior when the limiter fails. Ask for each missing value. Three attempts is only an example.
- Cover every route to the same operation: web, mobile, older API versions, admin tools and background jobs.
- Keep these problems separate in findings: no limit defined, limit not enforced, limit configured wrongly, and not verified.
- Test with synthetic accounts and mock providers.

**Exceptions.** A limit may differ for a named, approved case such as a trusted service. Turning off a protection whose baseline is Critical needs the [two-person exception](../workflows/finding-approval.md).

**Reporting.** Follow [Security audit](../workflows/security-audit.md) and [Severity scoring](../guides/severity-scoring.md). Sources are in the [source map](../references/source-map.md).

### دری

**هدف.** جلوگیری از حدس‌زدن اعتبارنامه‌ها، ارسال انبوه پیام به کاربران، مصرف بیش از حد منابع و ایجاد هزینه توسط مهاجمان یا برنامه‌های معیوب، بدون بستن راه کاربران واقعی.

**کاربرد** برای هر پروژه‌ای که ورود، کد یک‌بارمصرف، API، کار پرمصرف، ارائه‌دهندهٔ پولی یا عملیات قابل سوءاستفاده دارد. اگر پروژه چنین عملیاتی ندارد، کنترول را با شواهد `not_applicable` ثبت کنید.

**قوانین برای همهٔ کنترول‌ها**

- سرور تصمیم می‌گیرد. اگر رابط کاربری خود پروژه وجود دارد، آن هم باید محدودیت را نشان دهد و از ارسال تکراری جلوگیری کند، اما هرگز تنها محافظت نیست. برای API بدون رابط خودی، ثبت کنید که بخش رابط کاربری کاربرد ندارد.
- هر محدودیت را توسعه‌دهندهٔ مسئول تعیین می‌کند: چه چیزی شمرده شود، حد، بازهٔ زمانی، محدودهٔ هویت، نوع محدودسازی، مدت، قانون بازنشانی، استثناها و رفتار هنگام خرابی محدودکننده. هر مقدار نامعلوم را بپرسید. سه تلاش تنها یک نمونه است.
- همهٔ راه‌های رسیدن به یک عملیات را پوشش دهید: وب، موبایل، نسخه‌های قدیمی API، ابزارهای مدیریتی و کارهای پس‌زمینه.
- این مشکلات را در یافته‌ها جدا نگه دارید: محدودیت تعریف نشده، تطبیق نشده، نادرست تنظیم شده، و تأیید نشده.
- با حساب‌های ساختگی و ارائه‌دهندگان mock آزمایش کنید.

**استثناها.** محدودیت می‌تواند برای یک مورد مشخص و تأییدشده، مانند یک خدمت قابل اعتماد، متفاوت باشد. غیرفعال‌کردن محافظتی که سطح پایهٔ آن Critical است به [استثنای دو نفره](../workflows/finding-approval.md) نیاز دارد.

**گزارش.** [بررسی امنیتی](../workflows/security-audit.md) و [نمره‌دهی شدت خطر](../guides/severity-scoring.md) را رعایت کنید. منابع در [نقشهٔ منابع](../references/source-map.md) هستند.

## Controls / کنترول‌ها

### SEC-001-001 — Password login failure throttling / محدودسازی تلاش‌های ناموفق ورود با رمز

**Baseline / سطح پایه:** High (approved / تأییدشده) — unlimited guessing can lead to account takeover. / حدس‌زدن نامحدود می‌تواند به تصرف حساب منجر شود.

#### English

- **Requirement:** The server must limit failed password attempts per account, with an added signal such as source or device to catch attempts spread over many accounts. It must not permanently lock an account automatically.
- **Applies when:** The project checks passwords itself. For a managed identity provider, verify the provider's settings.
- **Audit:** Find every place a password is checked. Look for the counter, its key, its expiry and the point where it is checked. Look for routes that skip it.
- **Project settings:** Failed-attempt threshold, window, account and source scope, restriction and duration, what resets the counter, recovery path, limiter failure behavior. Also decide how many failures in a row are allowed in total before that password must be replaced through recovery; NIST SP 800-63B-4 sets 100 as the highest acceptable number.
- **Implementation:** Check the restriction before verifying the password. Count failures for unknown accounts in the same way, so the response does not reveal which accounts exist. Reset the account counter only as the approved rule says; a success on one account must not clear a source-wide counter. Show the wait time in the interface from the server's response.
- **Tests:**
  - `P1` A correct password within the limit signs in.
  - `P2` After the restriction ends, a correct password signs in.
  - `N1` The attempt after the threshold is refused, even with the correct password, when sent directly to the API.
  - `N2` Parallel attempts cannot exceed the threshold.
  - `N3` Known and unknown accounts get the same response at the limit.
  - `N4` Attempts spread over many accounts from one source trigger the added limit.

#### دری

- **نیازمندی:** سرور باید تلاش‌های ناموفق رمز را برای هر حساب محدود کند و یک نشانهٔ اضافی مانند منبع یا دستگاه داشته باشد تا تلاش‌های پخش‌شده روی حساب‌های زیاد را هم تشخیص دهد. نباید حساب را به‌صورت خودکار و دایمی قفل کند.
- **زمان کاربرد:** زمانی که پروژه خودش رمز را بررسی می‌کند. اگر ارائه‌دهندهٔ هویت مدیریت‌شده استفاده می‌شود، تنظیمات آن را بررسی کنید.
- **بررسی:** همهٔ محل‌های بررسی رمز را پیدا کنید. شمارنده، کلید آن، زمان انقضا و محل بررسی آن را ببینید. مسیرهایی را که از آن عبور نمی‌کنند پیدا کنید.
- **تنظیمات پروژه:** حد تلاش ناموفق، بازهٔ زمانی، محدودهٔ حساب و منبع، نوع و مدت محدودسازی، شرط بازنشانی شمارنده، راه بازیابی، رفتار هنگام خرابی محدودکننده. همچنین تعیین کنید مجموعاً چند ناکامی پی‌درپی مجاز است تا آن رمز از راه بازیابی تعویض شود؛ NIST SP 800-63B-4 عدد 100 را بالاترین حد قابل قبول می‌داند.
- **تطبیق:** پیش از بررسی رمز، محدودیت را بررسی کنید. تلاش برای حساب‌های ناموجود را هم به همان شکل بشمارید تا پاسخ، وجود حساب را آشکار نکند. شمارندهٔ حساب را تنها مطابق قانون تأییدشده بازنشانی کنید؛ ورود موفق به یک حساب نباید شمارندهٔ کل منبع را پاک کند. زمان انتظار را از پاسخ سرور در رابط کاربری نشان دهید.
- **آزمایش‌ها:**
  - `P1` رمز درست در داخل حد، ورود را موفق می‌کند.
  - `P2` پس از پایان محدودسازی، رمز درست ورود را موفق می‌کند.
  - `N1` تلاش بعد از حد، حتی با رمز درست، هنگام ارسال مستقیم به API رد می‌شود.
  - `N2` تلاش‌های هم‌زمان نمی‌توانند از حد بگذرند.
  - `N3` حساب موجود و ناموجود در زمان رسیدن به حد پاسخ یکسان می‌گیرند.
  - `N4` تلاش‌های پخش‌شده روی حساب‌های زیاد از یک منبع، محدودیت اضافی را فعال می‌کند.

### SEC-001-002 — OTP issuance and resend limits / محدودیت ارسال و ارسال دوبارهٔ OTP

**Baseline / سطح پایه:** High (approved / تأییدشده) — abuse floods users and creates message costs. / سوءاستفاده کاربران را با پیام پر می‌کند و هزینه می‌سازد.

#### English

- **Requirement:** The server must limit how often one-time codes are sent, per account, destination and purpose, and across the whole service. The check must happen before a message is sent.
- **Applies when:** The project sends codes by SMS, email, call, push or a messaging app.
- **Audit:** Find every sending path, including sign-up, sign-in, recovery and identity change. Check whether changing the account, destination format or purpose avoids the limit.
- **Project settings:** Send limit, window, resend wait, destination and account scope, total service budget, restriction, limiter failure behavior.
- **Implementation:** Normalize the destination before counting. Reserve the allowance in one atomic step, then send. Make repeated requests with the same request key send once. Drive the resend timer in the interface from the server's remaining time.
- **Tests:**
  - `P1` A first request sends exactly one message through the mock provider.
  - `P2` A resend after the approved wait works.
  - `N1` A resend before the wait is refused and the mock provider is not called.
  - `N2` Parallel requests send no more than the limit.
  - `N3` Different formats of the same phone number or email share one limit.
  - `N4` Reaching the service budget stops sending and raises an alert.

#### دری

- **نیازمندی:** سرور باید تعداد ارسال کد یک‌بارمصرف را برای هر حساب، مقصد و هدف، و برای کل خدمت محدود کند. این بررسی باید پیش از ارسال پیام انجام شود.
- **زمان کاربرد:** زمانی که پروژه کد را با پیامک، ایمیل، تماس، اعلان یا پیام‌رسان می‌فرستد.
- **بررسی:** همهٔ مسیرهای ارسال را پیدا کنید، به‌شمول ثبت‌نام، ورود، بازیابی و تغییر هویت. ببینید آیا تغییر حساب، شکل نوشتن مقصد یا هدف، محدودیت را دور می‌زند.
- **تنظیمات پروژه:** حد ارسال، بازهٔ زمانی، انتظار برای ارسال دوباره، محدودهٔ مقصد و حساب، بودجهٔ کل خدمت، نوع محدودسازی، رفتار هنگام خرابی محدودکننده.
- **تطبیق:** مقصد را پیش از شمارش یکسان‌سازی کنید. سهمیه را در یک مرحلهٔ اتمیک رزرو کنید و سپس بفرستید. درخواست‌های تکراری با کلید درخواست یکسان باید تنها یک بار ارسال شوند. زمان‌سنج ارسال دوباره در رابط کاربری را از زمان باقی‌ماندهٔ سرور بگیرید.
- **آزمایش‌ها:**
  - `P1` درخواست اول دقیقاً یک پیام از طریق ارائه‌دهندهٔ mock می‌فرستد.
  - `P2` ارسال دوباره پس از انتظار تأییدشده کار می‌کند.
  - `N1` ارسال دوباره پیش از پایان انتظار رد می‌شود و ارائه‌دهندهٔ mock فراخوانده نمی‌شود.
  - `N2` درخواست‌های هم‌زمان بیشتر از حد پیام نمی‌فرستند.
  - `N3` شکل‌های مختلف یک شمارهٔ تلفن یا ایمیل یک محدودیت مشترک دارند.
  - `N4` رسیدن به بودجهٔ خدمت، ارسال را متوقف و هشدار ایجاد می‌کند.

### SEC-001-003 — OTP verification limits and replay prevention / محدودیت بررسی OTP و جلوگیری از استفادهٔ دوباره

**Baseline / سطح پایه:** Critical (approved / تأییدشده) — short codes are quickly guessed without a limit. / کدهای کوتاه بدون محدودیت به‌سرعت حدس زده می‌شوند.

#### English

- **Requirement:** The server must limit wrong code entries per challenge and per account. Requesting a new code must not reset the account's failed count. A code must work once, before it expires, and only for its own account and purpose.
- **Applies when:** The project verifies one-time codes, including authenticator apps and recovery codes.
- **Audit:** Trace how a code is created, stored, checked and consumed. Check what happens to the failed count when a new code is sent.
- **Project settings:** Wrong attempts per challenge, wider failed-attempt limit and window, code validity, restriction, limiter failure behavior.
- **Implementation:** Link each challenge to the account, purpose and expiry on the server. Count the attempt and consume the code atomically. Invalidate the challenge at its limit and earlier challenges when a new one is issued. Generate codes with a secure random source, and never return or log them.
- **Tests:**
  - `P1` A correct, unexpired code works once.
  - `P2` After the approved recovery or wait, a new code works.
  - `N1` The same code is refused the second time, including in parallel requests.
  - `N2` Expired codes and codes for another account or purpose are refused.
  - `N3` At the limit, even the correct code is refused.
  - `N4` Requesting new codes does not reset the wider failed count.

#### دری

- **نیازمندی:** سرور باید واردکردن کد نادرست را برای هر چالش و هر حساب محدود کند. درخواست کد جدید نباید شمارش ناموفق حساب را بازنشانی کند. هر کد باید تنها یک بار، پیش از انقضا و تنها برای حساب و هدف خودش کار کند.
- **زمان کاربرد:** زمانی که پروژه کد یک‌بارمصرف را بررسی می‌کند، به‌شمول برنامه‌های تولید کد و کدهای بازیابی.
- **بررسی:** روند ساخت، ذخیره، بررسی و مصرف کد را دنبال کنید. ببینید با ارسال کد جدید، شمارش ناموفق چه می‌شود.
- **تنظیمات پروژه:** تلاش نادرست برای هر چالش، حد وسیع‌تر تلاش ناموفق و بازهٔ آن، مدت اعتبار کد، نوع محدودسازی، رفتار هنگام خرابی محدودکننده.
- **تطبیق:** هر چالش را در سرور به حساب، هدف و زمان انقضا وصل کنید. شمارش تلاش و مصرف کد را به‌صورت اتمیک انجام دهید. چالش را در حد آن و چالش‌های قبلی را هنگام صدور چالش جدید باطل کنید. کد را با منبع تصادفی امن بسازید و هرگز آن را در پاسخ یا لاگ ننویسید.
- **آزمایش‌ها:**
  - `P1` کد درست و منقضی‌نشده یک بار کار می‌کند.
  - `P2` پس از بازیابی یا انتظار تأییدشده، کد جدید کار می‌کند.
  - `N1` همان کد بار دوم رد می‌شود، حتی در درخواست‌های هم‌زمان.
  - `N2` کد منقضی یا مربوط به حساب یا هدف دیگر رد می‌شود.
  - `N3` در زمان رسیدن به حد، حتی کد درست رد می‌شود.
  - `N4` درخواست کد جدید شمارش وسیع‌تر ناموفق را بازنشانی نمی‌کند.

### SEC-001-004 — Password reset and recovery abuse prevention / جلوگیری از سوءاستفاده در بازیابی حساب

**Baseline / سطح پایه:** High (approved / تأییدشده) — recovery is another way into an account. / بازیابی یک راه دیگر ورود به حساب است.

#### English

- **Requirement:** The server must limit recovery requests and verification attempts. It must not reveal whether an account exists, and a request alone must not lock or change an account.
- **Applies when:** The project offers password reset or any account recovery, including through support staff.
- **Audit:** Compare responses, status and noticeable timing for existing and missing accounts. Check link or code expiry, single use and support tools.
- **Project settings:** Request limit, window, token validity, verification limit, restriction, limiter failure behavior.
- **Implementation:** Return one generic response and send messages in the background. Apply limits per account, destination and source. Keep the current password valid until recovery succeeds. Use single-use, expiring tokens and invalidate older ones after success.
- **Tests:**
  - `P1` A valid recovery works within the limits.
  - `N1` Existing and missing accounts receive the same response and status.
  - `N2` Requests over the limit send no message.
  - `N3` Many requests do not stop the owner from signing in.
  - `N4` Used, expired and altered tokens are refused.

#### دری

- **نیازمندی:** سرور باید درخواست‌های بازیابی و تلاش‌های بررسی را محدود کند. نباید وجود حساب را آشکار کند و درخواست به‌تنهایی نباید حساب را قفل کند یا تغییر دهد.
- **زمان کاربرد:** زمانی که پروژه بازنشانی رمز یا هر نوع بازیابی حساب دارد، به‌شمول بازیابی از طریق کارمندان پشتیبانی.
- **بررسی:** پاسخ، وضعیت و تفاوت زمانی محسوس را برای حساب موجود و ناموجود مقایسه کنید. انقضای لینک یا کد، یک‌بارمصرف‌بودن و ابزارهای پشتیبانی را بررسی کنید.
- **تنظیمات پروژه:** حد درخواست، بازهٔ زمانی، مدت اعتبار توکن، حد بررسی، نوع محدودسازی، رفتار هنگام خرابی محدودکننده.
- **تطبیق:** یک پاسخ عمومی یکسان بدهید و پیام را در پس‌زمینه بفرستید. محدودیت را برای حساب، مقصد و منبع تطبیق کنید. رمز فعلی را تا موفقیت بازیابی معتبر نگه دارید. از توکن یک‌بارمصرف و دارای انقضا استفاده کنید و پس از موفقیت، توکن‌های قبلی را باطل کنید.
- **آزمایش‌ها:**
  - `P1` بازیابی معتبر در داخل حد کار می‌کند.
  - `N1` حساب موجود و ناموجود پاسخ و وضعیت یکسان می‌گیرند.
  - `N2` درخواست بیشتر از حد هیچ پیامی نمی‌فرستد.
  - `N3` درخواست‌های زیاد مانع ورود صاحب حساب نمی‌شود.
  - `N4` توکن استفاده‌شده، منقضی یا تغییریافته رد می‌شود.

### SEC-001-005 — Registration, identity change and MFA throttling / محدودسازی ثبت‌نام، تغییر هویت و MFA

**Baseline / سطح پایه:** High (approved / تأییدشده) — these flows allow mass accounts and account takeover. / این روندها امکان ساخت انبوه حساب و تصرف حساب را می‌دهند.

#### English

- **Requirement:** The server must apply a separate approved limit to registration, email or phone changes, password changes, MFA enrollment and MFA challenges.
- **Applies when:** Any of these flows exists.
- **Audit:** List each flow and its limit. Check whether switching to another MFA method avoids the limit of the first.
- **Project settings:** Limit, window, scope and restriction for each operation; verification steps; recovery path; limiter failure behavior.
- **Implementation:** Count registration by several signals, because no account exists yet; do not rely on IP address alone. Count MFA failures per account across all methods. Count identity changes per account, and do not let a new session reset them.
- **Tests:**
  - `P1` Normal registration, identity change and MFA work within the limits.
  - `N1` Each operation is refused over its own limit when called directly.
  - `N2` Switching MFA method or session does not reset the count.
  - `N3` One user's limit does not block another user on the same network, apart from an approved source limit.

#### دری

- **نیازمندی:** سرور باید برای ثبت‌نام، تغییر ایمیل یا تلفن، تغییر رمز، فعال‌سازی MFA و چالش MFA محدودیت تأییدشدهٔ جداگانه تطبیق کند.
- **زمان کاربرد:** زمانی که هر یک از این روندها وجود دارد.
- **بررسی:** هر روند و محدودیت آن را فهرست کنید. ببینید آیا تغییر به روش دیگر MFA محدودیت روش اول را دور می‌زند.
- **تنظیمات پروژه:** حد، بازهٔ زمانی، محدوده و نوع محدودسازی برای هر عملیات؛ مراحل تأیید؛ راه بازیابی؛ رفتار هنگام خرابی محدودکننده.
- **تطبیق:** ثبت‌نام را با چند نشانه بشمارید، زیرا هنوز حسابی وجود ندارد؛ تنها به آدرس IP تکیه نکنید. تلاش ناموفق MFA را برای هر حساب در همهٔ روش‌ها بشمارید. تغییر هویت را برای هر حساب بشمارید و نگذارید نشست جدید آن را بازنشانی کند.
- **آزمایش‌ها:**
  - `P1` ثبت‌نام، تغییر هویت و MFA عادی در داخل حد کار می‌کنند.
  - `N1` هر عملیات بیشتر از حد خودش، هنگام فراخوانی مستقیم رد می‌شود.
  - `N2` تغییر روش MFA یا نشست، شمارش را بازنشانی نمی‌کند.
  - `N3` محدودیت یک کاربر، کاربر دیگری را در همان شبکه مسدود نمی‌کند، مگر محدودیت تأییدشدهٔ منبع.

### SEC-001-006 — API request limits / محدودیت درخواست‌های API

**Baseline / سطح پایه:** Medium (approved / تأییدشده) — general limits reduce abuse; sensitive operations have their own controls. / محدودیت عمومی سوءاستفاده را کم می‌کند؛ عملیات حساس کنترول جداگانه دارند.

#### English

- **Requirement:** The server must apply approved request limits to authenticated and unauthenticated API traffic, including alternative routes and older versions.
- **Applies when:** The project exposes an API, WebSocket or similar interface.
- **Audit:** Compare the full route list with the routes that are limited. Check that client addresses come only from trusted proxy settings. Confirm that normal traffic fits within the limit and that extra requests are refused.
- **Project settings:** Limits for signed-in and anonymous clients, burst allowance, service-to-service exceptions, limiter failure behavior.

#### دری

- **نیازمندی:** سرور باید برای درخواست‌های API با ورود و بدون ورود محدودیت تأییدشده تطبیق کند، به‌شمول مسیرهای بدیل و نسخه‌های قدیمی.
- **زمان کاربرد:** زمانی که پروژه API، WebSocket یا رابط مشابه دارد.
- **بررسی:** فهرست کامل مسیرها را با مسیرهای محدودشده مقایسه کنید. مطمئن شوید که آدرس کاربر تنها از تنظیمات پراکسی قابل اعتماد گرفته می‌شود. تأیید کنید که استفادهٔ عادی در داخل حد است و درخواست اضافی رد می‌شود.
- **تنظیمات پروژه:** حد برای کاربران واردشده و ناشناس، اجازهٔ افزایش ناگهانی، استثنای خدمت به خدمت، رفتار هنگام خرابی محدودکننده.

### SEC-001-007 — Resource and expensive-operation limits / محدودیت منابع و عملیات پرمصرف

**Baseline / سطح پایه:** High (approved / تأییدشده) — a few large requests can stop a service. / چند درخواست بزرگ می‌تواند خدمت را متوقف کند.

#### English

- **Requirement:** The server must limit the size, quantity, duration and concurrency of work a request can cause, and refuse excess work before doing it.
- **Applies when:** The project accepts bodies or files, returns lists, supports batches or complex queries, or runs exports, media processing or reports.
- **Audit:** Find the most expensive operations. Check body size, page size, batch size, query depth, timeouts, concurrent jobs and queue length.
- **Project settings:** Maximum body, file, page and batch sizes; timeouts; concurrent jobs per user and in total; restriction; limiter failure behavior.
- **Implementation:** Reject an oversized body while reading it; do not trust its declared length. Cap page and batch size on the server. Set timeouts and cancel abandoned work. Count each item in a batch, not only the request. Also limit the memory, processes and open files that one service can use.
- **Tests:**
  - `P1` Requests at the approved maximum succeed.
  - `N1` Oversized bodies are refused, including when the declared length is false.
  - `N2` Page, batch and query depth above the maximum are refused or capped as approved.
  - `N3` Jobs above the concurrency limit do not start.
  - `N4` Work that passes its time limit stops and releases its resources.

#### دری

- **نیازمندی:** سرور باید اندازه، تعداد، مدت و هم‌زمانی کاری را که یک درخواست ایجاد می‌کند محدود کند و کار اضافی را پیش از انجام آن رد کند.
- **زمان کاربرد:** زمانی که پروژه بدنه یا فایل می‌پذیرد، فهرست برمی‌گرداند، درخواست گروهی یا پیچیده دارد، یا خروجی‌گیری، پردازش رسانه یا گزارش اجرا می‌کند.
- **بررسی:** پرمصرف‌ترین عملیات را پیدا کنید. اندازهٔ بدنه، صفحه و گروه، عمق درخواست، مهلت زمانی، کارهای هم‌زمان و طول صف را بررسی کنید.
- **تنظیمات پروژه:** حداکثر اندازهٔ بدنه، فایل، صفحه و گروه؛ مهلت زمانی؛ کارهای هم‌زمان برای هر کاربر و در مجموع؛ نوع محدودسازی؛ رفتار هنگام خرابی محدودکننده.
- **تطبیق:** بدنهٔ بیش از حد را در جریان خواندن رد کنید؛ به اندازهٔ اعلام‌شده اعتماد نکنید. اندازهٔ صفحه و گروه را در سرور محدود کنید. مهلت زمانی بگذارید و کار رهاشده را لغو کنید. هر مورد داخل گروه را بشمارید، نه تنها خود درخواست را. حافظه، process و فایل باز قابل استفادهٔ هر خدمت را هم محدود کنید.
- **آزمایش‌ها:**
  - `P1` درخواست در حداکثر تأییدشده موفق است.
  - `N1` بدنهٔ بیش از حد رد می‌شود، حتی اگر اندازهٔ اعلام‌شده نادرست باشد.
  - `N2` صفحه، گروه و عمق بیشتر از حد، مطابق تصمیم تأییدشده رد یا محدود می‌شود.
  - `N3` کار بیشتر از حد هم‌زمانی آغاز نمی‌شود.
  - `N4` کاری که از مهلت بگذرد متوقف می‌شود و منابع را آزاد می‌کند.

### SEC-001-008 — Paid provider quotas and cost alerts / سهمیه و هشدار هزینهٔ ارائه‌دهندگان پولی

**Baseline / سطح پایه:** High (approved / تأییدشده) — abuse can cause direct financial loss. / سوءاستفاده می‌تواند زیان مالی مستقیم ایجاد کند.

#### English

- **Requirement:** The project must limit its own use of each paid provider, stop or degrade as approved at the limit, and alert a named person before the limit is reached.
- **Applies when:** The project pays per message, call, request, token, map lookup or similar unit.
- **Audit:** List the paid providers and every code path that calls them. Check for retries that multiply calls. Ask for evidence of provider-side limits; do not sign in to the provider.
- **Project settings:** Quota per user and in total, budget period, alert level and recipient, behavior at the limit, limiter failure behavior.
- **Implementation:** Reserve quota before the call and correct it from the actual use. Limit retries and use the provider's idempotency key where available. Set a provider-side spending limit as well when it exists; a person changes that setting.
- **Tests:**
  - `P1` Calls within the quota reach the mock provider once each.
  - `N1` At the quota, the mock provider is not called and the approved behavior occurs.
  - `N2` Timeouts and retries stay within the retry limit and the quota.
  - `N3` The alert is created at the approved level, before the limit.

#### دری

- **نیازمندی:** پروژه باید استفادهٔ خود از هر ارائه‌دهندهٔ پولی را محدود کند، در حد تعیین‌شده مطابق تصمیم توقف کند یا خدمت را کاهش دهد، و پیش از رسیدن به حد به شخص مشخصی هشدار دهد.
- **زمان کاربرد:** زمانی که پروژه برای هر پیام، تماس، درخواست، توکن، جستجوی نقشه یا واحد مشابه پول می‌پردازد.
- **بررسی:** ارائه‌دهندگان پولی و همهٔ مسیرهای کدی را که آن‌ها را فرا می‌خوانند فهرست کنید. تلاش‌های دوباره‌ای را که تعداد فراخوانی را چند برابر می‌کند پیدا کنید. شواهد محدودیت سمت ارائه‌دهنده را بخواهید؛ خودتان وارد حساب ارائه‌دهنده نشوید.
- **تنظیمات پروژه:** سهمیه برای هر کاربر و در مجموع، دورهٔ بودجه، سطح و گیرندهٔ هشدار، رفتار در حد، رفتار هنگام خرابی محدودکننده.
- **تطبیق:** پیش از فراخوانی، سهمیه را رزرو کنید و پس از آن با مصرف واقعی اصلاح کنید. تلاش دوباره را محدود کنید و در صورت امکان از کلید idempotency ارائه‌دهنده استفاده کنید. اگر ارائه‌دهنده محدودیت مصرف دارد، آن را هم تنظیم کنید؛ این تنظیم را یک شخص انجام می‌دهد.
- **آزمایش‌ها:**
  - `P1` هر فراخوانی در داخل سهمیه یک بار به ارائه‌دهندهٔ mock می‌رسد.
  - `N1` در حد سهمیه، ارائه‌دهندهٔ mock فراخوانده نمی‌شود و رفتار تأییدشده انجام می‌شود.
  - `N2` پایان مهلت و تلاش دوباره در داخل حد تلاش و سهمیه می‌ماند.
  - `N3` هشدار در سطح تأییدشده و پیش از رسیدن به حد ایجاد می‌شود.

### SEC-001-009 — Project-specific abuse prevention / جلوگیری از سوءاستفادهٔ خاص پروژه

**Baseline / سطح پایه:** Medium (approved / تأییدشده) — risk depends on the feature; raise it for payments or withdrawals. / خطر به قابلیت وابسته است؛ برای پرداخت یا برداشت آن را بالا ببرید.

#### English

- **Requirement:** The project must identify features that can be abused through repetition or automation and apply approved limits to each.
- **Applies when:** The project has actions such as messages, invitations, calls, posts, bookings, cancellations, coupons, payments, withdrawals or exports.
- **Audit:** List such actions with the developer. For each, check the limit, direct API access and the effect on normal use. Confirm that normal use works and that repeated abuse is refused.
- **Project settings:** Limit, window, scope, restriction and exceptions for each action; whether a person reviews blocked cases; limiter failure behavior.

#### دری

- **نیازمندی:** پروژه باید قابلیت‌هایی را که با تکرار یا خودکارسازی قابل سوءاستفاده‌اند مشخص کند و برای هر کدام محدودیت تأییدشده تطبیق کند.
- **زمان کاربرد:** زمانی که پروژه عملیاتی مانند پیام، دعوت، تماس، نشر محتوا، رزرو، لغو، کوپن، پرداخت، برداشت پول یا خروجی‌گیری دارد.
- **بررسی:** این عملیات را با توسعه‌دهنده فهرست کنید. برای هر کدام محدودیت، دسترسی مستقیم API و تأثیر بر استفادهٔ عادی را بررسی کنید. تأیید کنید که استفادهٔ عادی کار می‌کند و سوءاستفادهٔ تکراری رد می‌شود.
- **تنظیمات پروژه:** حد، بازهٔ زمانی، محدوده، نوع محدودسازی و استثناها برای هر عملیات؛ اینکه آیا یک شخص موارد مسدودشده را مرور می‌کند؛ رفتار هنگام خرابی محدودکننده.

### SEC-001-010 — Reliable counters / شمارنده‌های قابل اعتماد

**Baseline / سطح پایه:** High (approved / تأییدشده) — a faulty counter defeats every other limit. / شمارندهٔ معیوب همهٔ محدودیت‌های دیگر را بی‌اثر می‌کند.

#### English

- **Requirement:** Counters must be atomic, expire correctly, stay separate between identities and operations, and be shared by all running instances.
- **Applies when:** The project enforces any limit in this module.
- **Audit:** Find where counters are stored and how many instances run. Look for in-memory counters behind a load balancer, read-then-write updates, missing expiry and keys built from values the client controls.
- **Project settings:** Counting method, window, identity scope and reset rule for each limit, limiter failure behavior. The agent may choose storage that suits the existing design, but a new dependency or service needs approval.
- **Implementation:** Check and increase in one atomic operation. Set the expiry in the same operation. Build keys from the operation and server-verified identity, and hash personal identifiers. Use server time. Limit the number and life of keys so the store cannot be filled.
- **Tests:**
  - `P1` The counter allows exactly the approved number, then recovers after its window.
  - `N1` Parallel requests at the boundary do not exceed the limit.
  - `N2` Two instances share the same count, where the project runs more than one.
  - `N3` Different users and operations do not affect each other.
  - `N4` A changed client header does not create a new identity.
  - `N5` An application restart has the approved effect and does not silently remove restrictions.

#### دری

- **نیازمندی:** شمارنده‌ها باید اتمیک باشند، درست منقضی شوند، میان هویت‌ها و عملیات جدا بمانند و میان همهٔ نمونه‌های در حال اجرا مشترک باشند.
- **زمان کاربرد:** زمانی که پروژه هر محدودیت این معیار را تطبیق می‌کند.
- **بررسی:** محل ذخیرهٔ شمارنده‌ها و تعداد نمونه‌های در حال اجرا را پیدا کنید. شمارندهٔ داخل حافظه پشت load balancer، خواندن و سپس نوشتن جداگانه، نبود انقضا و کلیدهای ساخته‌شده از مقدار زیر کنترول کاربر را جستجو کنید.
- **تنظیمات پروژه:** روش شمارش، بازهٔ زمانی، محدودهٔ هویت و قانون بازنشانی برای هر محدودیت، رفتار هنگام خرابی محدودکننده. ایجنت می‌تواند محل ذخیرهٔ مناسب با طرح موجود را انتخاب کند، اما وابستگی یا خدمت جدید به تأیید نیاز دارد.
- **تطبیق:** بررسی و افزایش را در یک عملیات اتمیک انجام دهید. انقضا را در همان عملیات تنظیم کنید. کلید را از عملیات و هویت تأییدشده در سرور بسازید و شناسه‌های شخصی را هش کنید. از زمان سرور استفاده کنید. تعداد و عمر کلیدها را محدود کنید تا محل ذخیره پر نشود.
- **آزمایش‌ها:**
  - `P1` شمارنده دقیقاً تعداد تأییدشده را اجازه می‌دهد و پس از بازهٔ زمانی دوباره آزاد می‌شود.
  - `N1` درخواست‌های هم‌زمان در مرز از حد نمی‌گذرند.
  - `N2` اگر پروژه بیش از یک نمونه اجرا می‌کند، دو نمونه شمارش مشترک دارند.
  - `N3` کاربران و عملیات مختلف بر یکدیگر تأثیر نمی‌گذارند.
  - `N4` تغییر header توسط کاربر هویت جدید نمی‌سازد.
  - `N5` راه‌اندازی دوبارهٔ برنامه اثر تأییدشده را دارد و محدودیت‌ها را بی‌خبر حذف نمی‌کند.

### SEC-001-011 — Safe restrictions, responses and recovery / محدودسازی، پاسخ و بازیابی مصون

**Baseline / سطح پایه:** Medium (approved / تأییدشده) — poor handling confuses users and may reveal account details. / رفتار نادرست کاربران را سردرگم می‌کند و ممکن است معلومات حساب را آشکار کند.

#### English

- **Requirement:** Restrictions must be temporary, follow the approved method for each operation, tell the user when to try again without revealing account details, and leave a safe recovery path.
- **Applies when:** The project enforces any limit in this module.
- **Audit:** Trigger each restriction locally. Check the status code, message, retry time, interface state and recovery. Confirm that reloading the page or using another client does not remove the restriction.
- **Project settings:** Restriction type, duration, any progressive steps, user message, recovery path and who may lift a restriction.

#### دری

- **نیازمندی:** محدودسازی باید موقت باشد، روش تأییدشدهٔ هر عملیات را دنبال کند، بدون آشکارکردن معلومات حساب زمان تلاش دوباره را بگوید و یک راه بازیابی مصون باقی بگذارد.
- **زمان کاربرد:** زمانی که پروژه هر محدودیت این معیار را تطبیق می‌کند.
- **بررسی:** هر محدودسازی را به‌صورت محلی فعال کنید. کد وضعیت، پیام، زمان تلاش دوباره، حالت رابط کاربری و بازیابی را ببینید. تأیید کنید که بارگذاری دوبارهٔ صفحه یا استفاده از برنامهٔ دیگر محدودسازی را از بین نمی‌برد.
- **تنظیمات پروژه:** نوع و مدت محدودسازی، مراحل تدریجی، پیام کاربر، راه بازیابی و شخصی که می‌تواند محدودسازی را بردارد.

### SEC-001-012 — Logging and limiter failure / ثبت رویداد و خرابی محدودکننده

**Baseline / سطح پایه:** High (approved / تأییدشده) — a silent failure removes protection without anyone knowing. / خرابی بی‌صدا محافظت را بدون آگاهی کسی از بین می‌برد.

#### English

- **Requirement:** The project must record abuse events without secrets, alert on limiter failure, and apply the approved failure behavior for each operation.
- **Applies when:** The project enforces any limit in this module.
- **Audit:** Read the error handling around the limiter. Check what happens when its storage is slow or unavailable. Search log statements for passwords, codes, tokens and full personal identifiers.
- **Project settings:** Failure behavior for each operation (`fail_closed`, `fail_open` or `fallback`), alert recipient and level, log retention and access.
- **Implementation:** Set a short timeout for the limiter store and handle its errors explicitly. Do not let a general error handler decide. Log the operation, result, control, time and a pseudonymous identity. Group repeated events so an attack cannot flood the logs or alerts.
- **Tests:**
  - `P1` A blocked attempt creates one useful event without secrets.
  - `P2` Normal limiting resumes when the store recovers.
  - `N1` With the store unavailable, each operation follows its approved behavior.
  - `N2` A slow store does not hold requests beyond the timeout.
  - `N3` Limiter failure raises an alert.
  - `N4` Synthetic passwords, codes and tokens do not appear in the logs.

#### دری

- **نیازمندی:** پروژه باید رویدادهای سوءاستفاده را بدون اسرار ثبت کند، هنگام خرابی محدودکننده هشدار دهد و رفتار تأییدشدهٔ هر عملیات را اجرا کند.
- **زمان کاربرد:** زمانی که پروژه هر محدودیت این معیار را تطبیق می‌کند.
- **بررسی:** مدیریت خطا در اطراف محدودکننده را بخوانید. ببینید اگر محل ذخیرهٔ آن کند یا غیرقابل دسترس شود چه اتفاق می‌افتد. دستورهای لاگ را برای رمز، کد، توکن و شناسهٔ شخصی کامل جستجو کنید.
- **تنظیمات پروژه:** رفتار هنگام خرابی برای هر عملیات (`fail_closed`، `fail_open` یا `fallback`)، گیرنده و سطح هشدار، مدت نگهداری و دسترسی لاگ.
- **تطبیق:** برای محل ذخیرهٔ محدودکننده مهلت کوتاه بگذارید و خطاهای آن را صریحاً مدیریت کنید. نگذارید مدیریت عمومی خطا تصمیم بگیرد. عملیات، نتیجه، کنترول، زمان و هویت مستعار را ثبت کنید. رویدادهای تکراری را گروه‌بندی کنید تا حمله نتواند لاگ یا هشدارها را پر کند.
- **آزمایش‌ها:**
  - `P1` تلاش مسدودشده یک رویداد مفید و بدون اسرار ایجاد می‌کند.
  - `P2` پس از بازگشت محل ذخیره، محدودسازی عادی از سر گرفته می‌شود.
  - `N1` هنگام غیرقابل‌دسترس‌بودن محل ذخیره، هر عملیات رفتار تأییدشدهٔ خود را دنبال می‌کند.
  - `N2` محل ذخیرهٔ کند، درخواست را بیشتر از مهلت نگه نمی‌دارد.
  - `N3` خرابی محدودکننده هشدار ایجاد می‌کند.
  - `N4` رمز، کد و توکن ساختگی در لاگ دیده نمی‌شود.
