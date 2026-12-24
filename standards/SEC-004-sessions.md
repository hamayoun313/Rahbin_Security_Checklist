# SEC-004 — Session, JWT & Token Security / امنیت نشست، JWT و توکن

**Version / نسخه:** 0.9.2-draft · **Status / وضعیت:** approved, baselines approved / تأییدشده، سطوح پایه تأییدشده

## Overview / معرفی

### English

**Purpose.** Keep a signed-in session under the control of the right person, and end it when it should end.

**Applies to** any project that keeps users, administrators, devices or services signed in. Mark a control `not_applicable`, with evidence, when the project has no such function. For example, a project with only server-side sessions has no refresh token.

**Rules for every control**

- Use the session type that suits the project. JWT is not required.
- The responsible project developer sets every lifetime and device limit. Ask for missing values; do not invent them.
- If a managed provider handles sessions, check its settings and how the project uses its tokens.
- Treat session IDs and tokens like passwords. Never put a real one in a report, log or test file.
- Sign-in rules belong to [SEC-002](SEC-002-authentication.md). Permission rules belong to [SEC-003](SEC-003-authorization.md).

**Exceptions.** Turning off a protection whose baseline is Critical needs the [two-person exception](../workflows/finding-approval.md).

**Reporting.** Follow [Security audit](../workflows/security-audit.md) and [Severity scoring](../guides/severity-scoring.md). Sources are in the [source map](../references/source-map.md).

### دری

**هدف.** نگه‌داشتن نشست واردشده در کنترول شخص درست و پایان‌دادن آن در زمان لازم.

**کاربرد** برای هر پروژه‌ای که کاربر، مدیر، دستگاه یا خدمت را واردشده نگه می‌دارد. اگر پروژه چنین وظیفه‌ای ندارد، کنترول را با شواهد `not_applicable` ثبت کنید. مثلاً پروژه‌ای که تنها نشست سمت سرور دارد، توکن نوسازی ندارد.

**قوانین برای همهٔ کنترول‌ها**

- نوع نشست مناسب پروژه را استفاده کنید. JWT الزامی نیست.
- توسعه‌دهندهٔ مسئول همهٔ مدت‌ها و محدودیت دستگاه را تعیین می‌کند. مقدار نامعلوم را بپرسید و از خود نسازید.
- اگر ارائه‌دهندهٔ مدیریت‌شده نشست‌ها را اداره می‌کند، تنظیمات آن و روش استفادهٔ پروژه از توکن‌ها را بررسی کنید.
- با شناسهٔ نشست و توکن مانند رمز رفتار کنید. هرگز نمونهٔ واقعی را در گزارش، لاگ یا فایل آزمایش ننویسید.
- قوانین ورود مربوط به [SEC-002](SEC-002-authentication.md) و قوانین صلاحیت مربوط به [SEC-003](SEC-003-authorization.md) است.

**استثناها.** غیرفعال‌کردن محافظتی که سطح پایهٔ آن Critical است به [استثنای دو نفره](../workflows/finding-approval.md) نیاز دارد.

**گزارش.** [بررسی امنیتی](../workflows/security-audit.md) و [نمره‌دهی شدت خطر](../guides/severity-scoring.md) را رعایت کنید. منابع در [نقشهٔ منابع](../references/source-map.md) هستند.

## Controls / کنترول‌ها

### SEC-004-001 — Secure session and token creation / ساخت امن نشست و توکن

**Baseline / سطح پایه:** High (approved / تأییدشده) — a predictable session can be guessed or prepared by an attacker. / نشست قابل پیش‌بینی را مهاجم می‌تواند حدس بزند یا از پیش آماده کند.

#### English

- **Requirement:** The server must create every session and token itself, using a secure random source or an approved signing method. It must give signed-in access only after sign-in succeeds. They must contain only necessary data.
- **Applies when:** The project creates its own sessions, tokens, API keys or "remember me" values.
- **Audit:** Find every place that creates one. Check its random source, contents, scope and storage. Decode a synthetic token to see what it reveals.
- **Project settings:** Session type, token contents, audience and scope, and storage of session records.
- **Implementation:** Use the framework's maintained session or token library. Never accept a session ID chosen by the client. Store only a hash of long random tokens on the server. Do not put passwords, secrets or unnecessary personal data in a token, because its contents can usually be read. Give each kind of token a different purpose that the server checks. A random session ID needs at least 128 bits of randomness.
- **Tests:**
  - `P1` Sign-in creates a new session that works.
  - `N1` A session ID supplied before sign-in is not accepted.
  - `N2` A token made for one purpose is refused for another.
  - `N3` A synthetic token contains no secret or unapproved personal data.

#### دری

- **نیازمندی:** سرور باید هر نشست و توکن را خودش با منبع تصادفی امن یا روش امضای تأییدشده بسازد. دسترسی واردشده باید تنها پس از ورود موفق داده شود. آن‌ها باید تنها معلومات لازم را داشته باشند.
- **زمان کاربرد:** زمانی که پروژه خودش نشست، توکن، کلید API یا مقدار «مرا به خاطر بسپار» می‌سازد.
- **بررسی:** همهٔ محل‌های ساخت را پیدا کنید. منبع تصادفی، محتوا، محدوده و ذخیرهٔ آن را ببینید. یک توکن ساختگی را باز کنید تا ببینید چه چیزی را آشکار می‌کند.
- **تنظیمات پروژه:** نوع نشست، محتوای توکن، مخاطب و محدوده، و محل ذخیرهٔ نشست‌ها.
- **تطبیق:** از کتابخانهٔ نگهداری‌شدهٔ نشست یا توکن استفاده کنید. شناسهٔ نشست انتخاب‌شده توسط برنامهٔ کاربر را هرگز نپذیرید. تنها هش توکن‌های طولانی تصادفی را در سرور ذخیره کنید. رمز، راز یا معلومات شخصی غیرضروری را در توکن نگذارید، زیرا محتوای آن معمولاً قابل خواندن است. به هر نوع توکن هدف جداگانه بدهید که سرور بررسی کند. شناسهٔ تصادفی نشست حداقل 128 بیت تصادفی می‌خواهد.
- **آزمایش‌ها:**
  - `P1` ورود موفق نشست جدید و قابل استفاده می‌سازد.
  - `N1` شناسهٔ نشست داده‌شده پیش از ورود پذیرفته نمی‌شود.
  - `N2` توکن ساخته‌شده برای یک هدف در هدف دیگر رد می‌شود.
  - `N3` توکن ساختگی راز یا معلومات شخصی تأییدنشده ندارد.

### SEC-004-002 — Full validation of every token / بررسی کامل هر توکن

**Baseline / سطح پایه:** Critical (approved / تأییدشده) — accepting a forged token gives full account access. / پذیرش توکن جعلی دسترسی کامل به حساب می‌دهد.

#### English

- **Requirement:** The server must fully check every session or token before trusting anything in it. For signed tokens this means the signature, allowed algorithm, issuer, audience, purpose, start time and expiry.
- **Applies when:** The project accepts sessions, JWTs or other tokens, including between services.
- **Audit:** Find every place that reads a token. Look for decoding without checking, algorithms chosen by the token, keys loaded from an address in the token, and services that skip checks because a gateway did them.
- **Project settings:** Trusted issuers, audiences, algorithms, small allowed clock difference, and key source.
- **Implementation:** Use one shared checking function from a maintained library. Fix the allowed algorithm and key source in server settings. Refuse unsigned tokens. Refuse a token with a missing required value. Check server-side sessions against the store on each request. If a gateway checks tokens, make direct access to the service impossible or check again.
- **Tests:**
  - `P1` A valid token is accepted for its own service and purpose.
  - `N1` Changed, unsigned and wrongly signed tokens are refused.
  - `N2` Tokens with the wrong issuer, audience, purpose or algorithm are refused.
  - `N3` Expired, not-yet-valid and incomplete tokens are refused.
  - `N4` A key or key address supplied inside the token is ignored.
  - `N5` A service behind the gateway refuses a direct request without a valid token.

#### دری

- **نیازمندی:** سرور باید هر نشست یا توکن را پیش از اعتماد به محتوای آن کامل بررسی کند. برای توکن امضاشده این شامل امضا، الگوریتم مجاز، صادرکننده، مخاطب، هدف، زمان آغاز و انقضا است.
- **زمان کاربرد:** زمانی که پروژه نشست، JWT یا توکن دیگر را می‌پذیرد، به‌شمول میان خدمات.
- **بررسی:** همهٔ محل‌های خواندن توکن را پیدا کنید. بازکردن بدون بررسی، الگوریتم تعیین‌شده توسط خود توکن، کلید گرفته‌شده از آدرس داخل توکن، و خدماتی را که به دلیل بررسی gateway از آن می‌گذرند جستجو کنید.
- **تنظیمات پروژه:** صادرکنندگان، مخاطبان و الگوریتم‌های قابل اعتماد، تفاوت زمانی کوچک مجاز، و منبع کلید.
- **تطبیق:** از یک تابع مشترک بررسی در کتابخانهٔ نگهداری‌شده استفاده کنید. الگوریتم و منبع کلید مجاز را در تنظیمات سرور ثابت کنید. توکن بدون امضا و توکنی را که مقدار لازم ندارد رد کنید. نشست سمت سرور را در هر درخواست با محل ذخیره بررسی کنید. اگر gateway توکن را بررسی می‌کند، دسترسی مستقیم به خدمت را ناممکن بسازید یا دوباره بررسی کنید.
- **آزمایش‌ها:**
  - `P1` توکن معتبر برای خدمت و هدف خودش پذیرفته می‌شود.
  - `N1` توکن تغییریافته، بدون امضا و با امضای نادرست رد می‌شود.
  - `N2` توکن با صادرکننده، مخاطب، هدف یا الگوریتم نادرست رد می‌شود.
  - `N3` توکن منقضی، هنوز معتبرنشده و ناقص رد می‌شود.
  - `N4` کلید یا آدرس کلید داخل توکن نادیده گرفته می‌شود.
  - `N5` خدمت پشت gateway درخواست مستقیم بدون توکن معتبر را رد می‌کند.

### SEC-004-003 — Idle and maximum lifetime / مدت بی‌فعالیتی و حداکثر عمر

**Baseline / سطح پایه:** High (approved / تأییدشده) — a stolen session stays useful until it ends. / نشست دزدیده‌شده تا زمان پایان قابل استفاده می‌ماند.

#### English

- **Requirement:** Every session and token must end after an approved period without use and after an approved maximum age. The server must enforce both.
- **Applies when:** The project keeps users or services signed in.
- **Audit:** Find each session and token lifetime in code and provider settings. Look for values with no expiry, and for renewals that extend a session forever.
- **Project settings:** Idle time, maximum age, "remember me" period, shorter periods for administrators, and lifetime of access tokens and API keys. As a reference, NIST SP 800-63B-4 advises no more than 24 hours in total and 1 hour without use for sessions that need MFA. A longer choice needs an approved reason.
- **Implementation:** Store the start time and last use on the server and check them there. Renewal may extend the idle time but never the maximum age. Automatic background requests should not count as use unless approved. Make the browser expiry match, but do not rely on it.
- **Tests:**
  - `P1` An active session works within both limits.
  - `N1` A session past its idle time is refused by the server.
  - `N2` A constantly used or renewed session still ends at its maximum age.
  - `N3` Changing the browser's expiry does not extend the session.

#### دری

- **نیازمندی:** هر نشست و توکن باید پس از مدت تأییدشدهٔ بی‌استفاده‌بودن و پس از حداکثر عمر تأییدشده پایان یابد. سرور باید هر دو را اجرا کند.
- **زمان کاربرد:** زمانی که پروژه کاربر یا خدمت را واردشده نگه می‌دارد.
- **بررسی:** مدت هر نشست و توکن را در کد و تنظیمات ارائه‌دهنده پیدا کنید. موارد بدون انقضا و نوسازی‌هایی را که نشست را بی‌پایان ادامه می‌دهند جستجو کنید.
- **تنظیمات پروژه:** مدت بی‌استفاده‌بودن، حداکثر عمر، مدت «مرا به خاطر بسپار»، مدت کوتاه‌تر برای مدیران، و عمر توکن دسترسی و کلید API. برای مرجع، NIST SP 800-63B-4 برای نشست نیازمند MFA حداکثر ۲۴ ساعت در مجموع و ۱ ساعت بدون استفاده را پیشنهاد می‌کند. انتخاب طولانی‌تر دلیل تأییدشده می‌خواهد.
- **تطبیق:** زمان آغاز و آخرین استفاده را در سرور ذخیره و همان‌جا بررسی کنید. نوسازی می‌تواند مدت بی‌استفاده‌بودن را تمدید کند، اما هرگز حداکثر عمر را نه. درخواست خودکار پس‌زمینه بدون تأیید استفاده حساب نشود. انقضای مرورگر را هماهنگ کنید، اما به آن تکیه نکنید.
- **آزمایش‌ها:**
  - `P1` نشست فعال در داخل هر دو حد کار می‌کند.
  - `N1` نشستی که از مدت بی‌استفاده‌بودن گذشته توسط سرور رد می‌شود.
  - `N2` نشستی که همیشه استفاده یا نوسازی می‌شود باز هم در حداکثر عمر پایان می‌یابد.
  - `N3` تغییر انقضا در مرورگر نشست را تمدید نمی‌کند.

### SEC-004-004 — Renewal after sign-in and privilege change / نوسازی پس از ورود و تغییر صلاحیت

**Baseline / سطح پایه:** High (approved / تأییدشده) — an attacker who knows the old session could gain the new rights. / مهاجمی که نشست قبلی را می‌داند می‌تواند صلاحیت جدید را به دست آورد.

#### English

- **Requirement:** The server must issue a new session ID or token after sign-in, MFA, reauthentication and any increase in rights, and must cancel the old one.
- **Applies when:** The project has sessions that start before sign-in or gain rights later.
- **Audit:** Compare the session value before and after each step, including social login, password change and role change. Check that the old value stops working.
- **Project settings:** Steps that require renewal, and what data moves from the old session.
- **Implementation:** Create the new session, move only the needed data, then cancel the old one as a single operation. Bind pending sign-in steps to the same browser session. After a role change, load the new rights from the server rather than trusting an old token.
- **Tests:**
  - `P1` The user continues normally after renewal.
  - `N1` The value used before sign-in or MFA is refused afterwards.
  - `N2` A session prepared by another person does not become signed in as the victim.
  - `N3` A token from before a role change does not carry the wrong rights beyond the approved time.

#### دری

- **نیازمندی:** سرور باید پس از ورود، MFA، اثبات دوبارهٔ هویت و هر افزایش صلاحیت، شناسهٔ نشست یا توکن جدید بدهد و قبلی را باطل کند.
- **زمان کاربرد:** زمانی که پروژه نشستی دارد که پیش از ورود آغاز می‌شود یا بعداً صلاحیت می‌گیرد.
- **بررسی:** مقدار نشست را پیش و پس از هر مرحله مقایسه کنید، به‌شمول ورود اجتماعی، تغییر رمز و تغییر نقش. ببینید که مقدار قبلی از کار می‌افتد.
- **تنظیمات پروژه:** مراحلی که نوسازی می‌خواهند، و معلوماتی که از نشست قبلی انتقال می‌یابد.
- **تطبیق:** نشست جدید را بسازید، تنها معلومات لازم را انتقال دهید و نشست قبلی را در همان عملیات باطل کنید. مراحل ناتمام ورود را به همان نشست مرورگر وصل کنید. پس از تغییر نقش، صلاحیت جدید را از سرور بخوانید و به توکن قدیمی اعتماد نکنید.
- **آزمایش‌ها:**
  - `P1` کاربر پس از نوسازی به‌طور عادی ادامه می‌دهد.
  - `N1` مقدار استفاده‌شده پیش از ورود یا MFA پس از آن رد می‌شود.
  - `N2` نشستی که شخص دیگری آماده کرده به نشست واردشدهٔ قربانی تبدیل نمی‌شود.
  - `N3` توکن پیش از تغییر نقش، صلاحیت نادرست را بیشتر از مدت تأییدشده نگه نمی‌دارد.

### SEC-004-005 — Sign-out and server-side revocation / خروج و باطل‌سازی در سرور

**Baseline / سطح پایه:** High (approved / تأییدشده) — without it, sign-out only looks as if it worked. / بدون آن، خروج تنها در ظاهر انجام می‌شود.

#### English

- **Requirement:** Signing out must end the session on the server. The project must also be able to end one session or all sessions of a user, and must do so after the events approved in SEC-002.
- **Applies when:** The project has sign-in.
- **Audit:** Save a synthetic session, sign out, then try the saved value on every service. Repeat after password reset, account closure and an administrator's action. Find how long signed tokens keep working.
- **Project settings:** Events that end other sessions, the longest accepted delay, and what happens to open real-time connections.
- **Implementation:** Delete or cancel the server record on sign-out. For signed tokens that cannot be cancelled at once, use a short life and check a revocation list or session version for sensitive actions. Cancel refresh tokens as well. Close open real-time connections. Clear private data stored by the browser or app. End every session when an account is disabled or deleted.
- **Tests:**
  - `P1` Signing out ends the current session, and other approved sessions continue.
  - `P2` "Sign out everywhere" ends all sessions.
  - `N1` A saved session or refresh token is refused after sign-out.
  - `N2` Old sessions stop within the approved time after a password reset or account closure.
  - `N3` An open real-time connection stops receiving private data.

#### دری

- **نیازمندی:** خروج باید نشست را در سرور پایان دهد. پروژه باید بتواند یک نشست یا همهٔ نشست‌های کاربر را پایان دهد و پس از رویدادهای تأییدشده در SEC-002 این کار را انجام دهد.
- **زمان کاربرد:** زمانی که پروژه ورود دارد.
- **بررسی:** یک نشست ساختگی را نگه دارید، خارج شوید و مقدار نگه‌داشته‌شده را در همهٔ خدمات امتحان کنید. پس از بازنشانی رمز، بستن حساب و اقدام مدیر تکرار کنید. ببینید توکن امضاشده تا چه مدت کار می‌کند.
- **تنظیمات پروژه:** رویدادهایی که نشست‌های دیگر را پایان می‌دهند، بیشترین تأخیر قابل قبول، و وضعیت اتصال‌های زندهٔ باز.
- **تطبیق:** هنگام خروج، ثبت سرور را حذف یا باطل کنید. برای توکن امضاشده‌ای که فوراً باطل نمی‌شود، عمر کوتاه بگذارید و برای عملیات حساس فهرست باطل‌شده یا نسخهٔ نشست را بررسی کنید. توکن نوسازی را هم باطل کنید. اتصال‌های زندهٔ باز را ببندید. معلومات خصوصی ذخیره‌شده در مرورگر یا برنامه را پاک کنید. هنگام غیرفعال‌شدن یا حذف حساب همهٔ نشست‌ها را پایان دهید.
- **آزمایش‌ها:**
  - `P1` خروج نشست فعلی را پایان می‌دهد و نشست‌های تأییدشدهٔ دیگر ادامه می‌یابند.
  - `P2` «خروج از همه‌جا» همهٔ نشست‌ها را پایان می‌دهد.
  - `N1` نشست یا توکن نوسازی نگه‌داشته‌شده پس از خروج رد می‌شود.
  - `N2` نشست‌های قدیمی پس از بازنشانی رمز یا بستن حساب در مدت تأییدشده از کار می‌افتند.
  - `N3` اتصال زندهٔ باز دیگر معلومات خصوصی دریافت نمی‌کند.

### SEC-004-006 — Refresh token rotation and replay detection / تعویض توکن نوسازی و تشخیص استفادهٔ دوباره

**Baseline / سطح پایه:** High (approved / تأییدشده) — a stolen refresh token can keep access open for a long time. / توکن نوسازی دزدیده‌شده می‌تواند دسترسی را برای مدت طولانی باز نگه دارد.

#### English

- **Requirement:** Each use of a refresh token must replace it, unless it is securely tied to the client by an approved method. Use of an old token must be detected and end the affected session.
- **Applies when:** The project uses refresh tokens or long-lived "remember me" tokens.
- **Audit:** Check storage, expiry, replacement and scope. Use an old synthetic token and see what happens. Check for two refreshes at the same moment.
- **Project settings:** Maximum age, short allowance for retries if any, response to reuse, and user notice.
- **Implementation:** Store a hash and link each token to its session, client and predecessor. Replace it in one atomic operation. When an old token returns outside the approved retry allowance, cancel the whole chain and record the event. Never let a refresh give more rights than the first sign-in.
- **Tests:**
  - `P1` A valid token gives one replacement and access continues.
  - `P2` A normal retry after a lost response follows the approved rule.
  - `N1` Reusing an old token cancels the whole chain.
  - `N2` Two attempts at once cannot create two valid chains.
  - `N3` A token from another client, or one past its maximum age, is refused.
  - `N4` A refresh cannot widen the approved rights.

#### دری

- **نیازمندی:** هر استفاده از توکن نوسازی باید آن را عوض کند، مگر اینکه با روش تأییدشده به‌طور امن به برنامهٔ کاربر وصل باشد. استفاده از توکن قدیمی باید تشخیص داده شود و نشست متأثر را پایان دهد.
- **زمان کاربرد:** زمانی که پروژه توکن نوسازی یا توکن طولانی‌مدت «مرا به خاطر بسپار» دارد.
- **بررسی:** ذخیره، انقضا، تعویض و محدوده را ببینید. یک توکن قدیمی ساختگی را استفاده کنید و نتیجه را ببینید. دو نوسازی هم‌زمان را بررسی کنید.
- **تنظیمات پروژه:** حداکثر عمر، مهلت کوتاه برای تلاش دوباره در صورت نیاز، واکنش به استفادهٔ دوباره، و اطلاع به کاربر.
- **تطبیق:** هش را ذخیره و هر توکن را به نشست، برنامه و توکن قبلی وصل کنید. تعویض را در یک عملیات اتمیک انجام دهید. اگر توکن قدیمی خارج از مهلت تأییدشده برگشت، تمام زنجیره را باطل و رویداد را ثبت کنید. نوسازی هرگز نباید صلاحیتی بیشتر از ورود اول بدهد.
- **آزمایش‌ها:**
  - `P1` توکن معتبر یک جایگزین می‌دهد و دسترسی ادامه می‌یابد.
  - `P2` تلاش دوبارهٔ عادی پس از گم‌شدن پاسخ، قانون تأییدشده را دنبال می‌کند.
  - `N1` استفادهٔ دوباره از توکن قدیمی تمام زنجیره را باطل می‌کند.
  - `N2` دو تلاش هم‌زمان نمی‌توانند دو زنجیرهٔ معتبر بسازند.
  - `N3` توکن برنامهٔ دیگر یا توکن گذشته از حداکثر عمر رد می‌شود.
  - `N4` نوسازی نمی‌تواند صلاحیت تأییدشده را زیاد کند.

### SEC-004-007 — Cookie and client storage protection / محافظت کوکی و ذخیرهٔ سمت کاربر

**Baseline / سطح پایه:** High (approved / تأییدشده) — scripts, other sites or lost devices could take the session. / اسکریپت، سایت دیگر یا دستگاه گم‌شده می‌تواند نشست را بگیرد.

#### English

- **Requirement:** Sessions and tokens must be kept in the safest suitable client storage and sent only over encrypted connections to the intended service.
- **Applies when:** A browser, mobile app, desktop app or command-line tool holds a session or token.
- **Audit:** Inspect cookies, browser storage, app storage, addresses, logs and crash reports with a synthetic account. Check cookie domain, path and flags in every environment.
- **Project settings:** Client types, cookie domain and cross-site needs, and storage method for each app.
- **Implementation:** In browsers, prefer a cookie marked Secure and HttpOnly, with the strictest SameSite value that works and the narrowest domain. Add request-forgery protection where cookies are sent automatically. If a script must hold a token, keep it short-lived and record the approved reason. In mobile apps, use the platform's secure storage. Never place tokens in web addresses. Remove them from logs and analytics. Do not keep session secrets in browser local storage. Use the `__Host-` cookie prefix where the design allows it.
- **Tests:**
  - `P1` Sign-in works in each supported client with the approved settings.
  - `N1` A page script cannot read the session cookie.
  - `N2` The cookie is not sent over an unencrypted connection or to an unrelated subdomain.
  - `N3` Tokens do not appear in addresses, logs, analytics or crash reports.
  - `N4` A cross-site request cannot use the cookie to change data.

#### دری

- **نیازمندی:** نشست و توکن باید در امن‌ترین محل مناسب سمت کاربر نگه داشته شود و تنها از اتصال رمزگذاری‌شده به خدمت مورد نظر فرستاده شود.
- **زمان کاربرد:** زمانی که مرورگر، برنامهٔ موبایل، برنامهٔ دسکتاپ یا ابزار خط فرمان نشست یا توکن را نگه می‌دارد.
- **بررسی:** کوکی، ذخیرهٔ مرورگر، ذخیرهٔ برنامه، آدرس‌ها، لاگ و گزارش خرابی را با حساب ساختگی ببینید. دامنه، مسیر و نشانه‌های کوکی را در هر محیط بررسی کنید.
- **تنظیمات پروژه:** انواع برنامه، دامنهٔ کوکی و نیاز میان‌سایتی، و روش ذخیره در هر برنامه.
- **تطبیق:** در مرورگر، کوکی با Secure و HttpOnly، سخت‌ترین مقدار SameSite که کار کند و محدودترین دامنه را ترجیح دهید. جایی که کوکی خودکار فرستاده می‌شود، محافظت در برابر جعل درخواست بیفزایید. اگر اسکریپت باید توکن را نگه دارد، عمر آن را کوتاه کنید و دلیل تأییدشده را ثبت کنید. در موبایل از ذخیرهٔ امن سیستم استفاده کنید. توکن را هرگز در آدرس وب نگذارید. آن را از لاگ و ابزار تحلیل حذف کنید. راز نشست را در local storage مرورگر نگه ندارید. اگر طرح اجازه می‌دهد، پیشوند کوکی `__Host-` را استفاده کنید.
- **آزمایش‌ها:**
  - `P1` ورود در هر برنامهٔ پشتیبانی‌شده با تنظیمات تأییدشده کار می‌کند.
  - `N1` اسکریپت صفحه نمی‌تواند کوکی نشست را بخواند.
  - `N2` کوکی از اتصال رمزگذاری‌نشده یا به زیر‌دامنهٔ نامرتبط فرستاده نمی‌شود.
  - `N3` توکن در آدرس، لاگ، ابزار تحلیل یا گزارش خرابی دیده نمی‌شود.
  - `N4` درخواست میان‌سایتی نمی‌تواند با کوکی معلومات را تغییر دهد.

### SEC-004-008 — Device list and multiple sessions / فهرست دستگاه‌ها و نشست‌های متعدد

**Baseline / سطح پایه:** Medium (approved / تأییدشده) — it helps users notice misuse; raise it for sensitive accounts. / به کاربر در کشف سوءاستفاده کمک می‌کند؛ برای حساب‌های حساس آن را بالا ببرید.

#### English

- **Requirement:** Users must be able to see their active sessions and end any of them. The project must follow the approved limit on simultaneous sessions, if there is one.
- **Applies when:** Users can sign in on more than one device.
- **Audit:** Compare the list with the real sessions of a synthetic account. End one and confirm that it stops working. Check that a user cannot see or end another user's session, and that the list reveals no session value.
- **Project settings:** Information shown, session limit and what happens at the limit, and notices for a new device.

#### دری

- **نیازمندی:** کاربر باید بتواند نشست‌های فعال خود را ببیند و هر کدام را پایان دهد. اگر حد تأییدشده برای نشست‌های هم‌زمان وجود دارد، پروژه باید آن را رعایت کند.
- **زمان کاربرد:** زمانی که کاربر از بیش از یک دستگاه وارد شده می‌تواند.
- **بررسی:** فهرست را با نشست‌های واقعی یک حساب ساختگی مقایسه کنید. یکی را پایان دهید و ببینید که از کار می‌افتد. تأیید کنید که کاربر نشست شخص دیگر را دیده یا پایان داده نمی‌تواند و فهرست مقدار نشست را آشکار نمی‌کند.
- **تنظیمات پروژه:** معلومات قابل نمایش، حد نشست و رفتار در آن حد، و اطلاع برای دستگاه جدید.

### SEC-004-009 — Signing key protection and rotation / محافظت و تعویض کلید امضا

**Baseline / سطح پایه:** Critical (approved / تأییدشده) — a stolen key lets an attacker create any user's token. / کلید دزدیده‌شده ساخت توکن هر کاربر را ممکن می‌کند.

#### English

- **Requirement:** Keys that sign or encrypt sessions must be strong, secret, separate for each environment and replaceable without a long outage. Only the service that issues tokens may hold the signing key.
- **Applies when:** The project signs or encrypts tokens, cookies or links.
- **Audit:** Find where each key comes from, who can read it and whether an example or default value is accepted. Do not print the key. Ask for the date of the last replacement and the emergency steps.
- **Project settings:** Key storage, holders, replacement period, overlap time, and who acts if a key leaks.
- **Implementation:** Create keys with a secure random source at the strength the algorithm needs. Store them as [SEC-009](SEC-009-secrets.md) requires, never in code. Prefer a key pair when several services check tokens, so that they hold only the public key. Give keys an ID, and accept the old key only for the approved overlap. Refuse to start with a missing, default or weak key. In an emergency, remove the old key at once and end affected sessions.
- **Tests:**
  - `P1` After a planned replacement, new tokens use the new key and old ones work only during the overlap.
  - `N1` A token signed with a removed key is refused.
  - `N2` The service does not start with a missing, default or short key.
  - `N3` A key from one environment does not work in another.
  - `N4` Services that only check tokens cannot create them, where a key pair is used.

#### دری

- **نیازمندی:** کلیدهایی که نشست را امضا یا رمزگذاری می‌کنند باید قوی، محرم، برای هر محیط جدا و بدون توقف طولانی قابل تعویض باشند. تنها خدمت صادرکنندهٔ توکن باید کلید امضا را داشته باشد.
- **زمان کاربرد:** زمانی که پروژه توکن، کوکی یا لینک را امضا یا رمزگذاری می‌کند.
- **بررسی:** ببینید هر کلید از کجا می‌آید، چه کسی آن را خوانده می‌تواند و آیا مقدار نمونه یا پیش‌فرض پذیرفته می‌شود. کلید را چاپ نکنید. تاریخ آخرین تعویض و مراحل اضطراری را بخواهید.
- **تنظیمات پروژه:** محل ذخیرهٔ کلید، دارندگان، فاصلهٔ تعویض، مدت هم‌پوشانی، و شخص مسئول هنگام افشا.
- **تطبیق:** کلید را با منبع تصادفی امن و قوت لازم برای الگوریتم بسازید. آن را مطابق [SEC-009](SEC-009-secrets.md) ذخیره کنید، نه در کد. اگر چند خدمت توکن را بررسی می‌کنند، جفت کلید را ترجیح دهید تا تنها کلید عمومی را داشته باشند. به کلید شناسه بدهید و کلید قدیمی را تنها در مدت هم‌پوشانی تأییدشده بپذیرید. با کلید ناموجود، پیش‌فرض یا ضعیف آغاز به کار نکنید. در حالت اضطراری کلید قدیمی را فوراً حذف و نشست‌های متأثر را ختم کنید.
- **آزمایش‌ها:**
  - `P1` پس از تعویض برنامه‌ریزی‌شده، توکن جدید کلید جدید دارد و توکن قدیمی تنها در مدت هم‌پوشانی کار می‌کند.
  - `N1` توکن امضاشده با کلید حذف‌شده رد می‌شود.
  - `N2` خدمت با کلید ناموجود، پیش‌فرض یا کوتاه آغاز نمی‌شود.
  - `N3` کلید یک محیط در محیط دیگر کار نمی‌کند.
  - `N4` در صورت استفاده از جفت کلید، خدمتی که تنها توکن را بررسی می‌کند نمی‌تواند توکن بسازد.

### SEC-004-010 — Session events and compromise response / رویدادهای نشست و پاسخ به افشا

**Baseline / سطح پایه:** Medium (approved / تأییدشده) — it supports detection and recovery after a theft. / به کشف و بازیابی پس از دزدی کمک می‌کند.

#### English

- **Requirement:** The project must record important session events without session values, and have approved steps for a stolen session.
- **Applies when:** The project has sign-in.
- **Audit:** Check records for creation, renewal, sign-out, revocation, refused tokens and reuse of old refresh tokens. Confirm that only a short reference identifies the session. Walk through the stolen-session steps with the developer and compare them with SEC-002-012.
- **Project settings:** Events, alert conditions and recipient, retention, and who may end a user's sessions.

#### دری

- **نیازمندی:** پروژه باید رویدادهای مهم نشست را بدون مقدار نشست ثبت کند و مراحل تأییدشده برای نشست دزدیده‌شده داشته باشد.
- **زمان کاربرد:** زمانی که پروژه ورود دارد.
- **بررسی:** ثبت ساخت، نوسازی، خروج، باطل‌سازی، توکن ردشده و استفادهٔ دوباره از توکن نوسازی قدیمی را ببینید. تأیید کنید که نشست تنها با مرجع کوتاه شناخته می‌شود. مراحل نشست دزدیده‌شده را با توسعه‌دهنده مرور و با SEC-002-012 مقایسه کنید.
- **تنظیمات پروژه:** رویدادها، شرایط و گیرندهٔ هشدار، مدت نگهداری، و شخص مجاز برای پایان‌دادن نشست کاربر.
