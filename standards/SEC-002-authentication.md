# SEC-002 — Authentication & Password Security / احراز هویت و امنیت رمز

**Version / نسخه:** 0.9.3-draft · **Status / وضعیت:** approved, baselines approved / تأییدشده، سطوح پایه تأییدشده

## Overview / معرفی

### English

**Purpose.** Make sure that only the right person can sign in, recover an account or change how it is protected.

**Applies to** any project where people or administrators sign in. If a managed identity provider does the work, check its configuration instead of building a second system. Mark a control `not_applicable`, with evidence, when the project has no such function.

**Rules for every control**

- The server or the approved identity provider decides. The interface only helps the user.
- The responsible project developer chooses the sign-in methods and supplies every missing value. Do not add a method the project did not ask for.
- The password lengths in SEC-002-001 are company minimums. A project may be stricter, not weaker.
- Attempt limits belong to [SEC-001](SEC-001-rate-limiting.md). Do not create a second set of limits here.
- Session and token rules belong to [SEC-004](SEC-004-sessions.md).
- Use synthetic accounts. Never record a real password, code, token or recovery secret as evidence.

**Exceptions.** Turning off a protection whose baseline is Critical needs the [two-person exception](../workflows/finding-approval.md).

**Reporting.** Follow [Security audit](../workflows/security-audit.md) and [Severity scoring](../guides/severity-scoring.md). Sources are in the [source map](../references/source-map.md).

### دری

**هدف.** اطمینان از اینکه تنها شخص درست بتواند وارد شود، حساب را بازیابی کند یا روش محافظت آن را تغییر دهد.

**کاربرد** برای هر پروژه‌ای که کاربران یا مدیران در آن وارد می‌شوند. اگر ارائه‌دهندهٔ هویت مدیریت‌شده این کار را انجام می‌دهد، به‌جای ساختن سیستم دوم، تنظیمات آن را بررسی کنید. اگر پروژه چنین وظیفه‌ای ندارد، کنترول را با شواهد `not_applicable` ثبت کنید.

**قوانین برای همهٔ کنترول‌ها**

- سرور یا ارائه‌دهندهٔ هویت تأییدشده تصمیم می‌گیرد. رابط کاربری تنها به کاربر کمک می‌کند.
- توسعه‌دهندهٔ مسئول روش‌های ورود را انتخاب و هر مقدار نامعلوم را تعیین می‌کند. روشی را که پروژه نخواسته اضافه نکنید.
- طول رمز در SEC-002-001 حداقل شرکت است. پروژه می‌تواند سخت‌گیرتر باشد، نه ضعیف‌تر.
- محدودیت تلاش‌ها مربوط به [SEC-001](SEC-001-rate-limiting.md) است. در اینجا محدودیت دوم نسازید.
- قوانین نشست و توکن مربوط به [SEC-004](SEC-004-sessions.md) است.
- از حساب‌های ساختگی استفاده کنید. هرگز رمز، کد، توکن یا راز بازیابی واقعی را به‌عنوان شواهد ثبت نکنید.

**استثناها.** غیرفعال‌کردن محافظتی که سطح پایهٔ آن Critical است به [استثنای دو نفره](../workflows/finding-approval.md) نیاز دارد.

**گزارش.** [بررسی امنیتی](../workflows/security-audit.md) و [نمره‌دهی شدت خطر](../guides/severity-scoring.md) را رعایت کنید. منابع در [نقشهٔ منابع](../references/source-map.md) هستند.

## Controls / کنترول‌ها

### SEC-002-001 — Password length and compromised passwords / طول رمز و رمزهای افشاشده

**Baseline / سطح پایه:** High (approved / تأییدشده) — weak and leaked passwords are easy to guess. / رمزهای ضعیف و افشاشده به‌آسانی حدس زده می‌شوند.

#### English

- **Requirement:** A password used alone must have at least 15 characters. A password used only together with MFA must have at least 8. The project must accept at least 64 characters, refuse common and known-compromised passwords, and must not require character mixes or routine password changes. Require a change when there is evidence of compromise.
- **Applies when:** The project or its identity provider sets password rules.
- **Audit:** Compare the rules on every path that sets a password: sign-up, change, reset, admin creation and import. Check for silent shortening, blocked paste and rules that exist only in the interface.
- **Project settings:** Stricter minimum if wanted, maximum length of 64 or more, source and update method of the blocked list, project-specific words to block.
- **Implementation:** Use one server-side rule for every path. Count characters the same way everywhere, accept spaces and Unicode, and never shorten a password silently. Check the blocked list locally. An online breach check needs approval and must never send the full password. Explain a refusal clearly, and allow password managers and paste. Convert Unicode text to one standard form (NFC) before hashing. Compare the whole password with the blocked list. Do not offer password hints.
- **Tests:**
  - `P1` A long password with spaces or Unicode is accepted and signs in.
  - `P2` A 64-character password is accepted, and changing its last character makes sign-in fail.
  - `N1` A password below the minimum is refused on every path when sent directly to the server.
  - `N2` A password on the blocked list is refused.
  - `N3` An 8-character password is refused where MFA is not enforced.

#### دری

- **نیازمندی:** رمزی که به‌تنهایی استفاده می‌شود باید حداقل 15 نویسه داشته باشد. رمزی که تنها همراه MFA استفاده می‌شود باید حداقل 8 نویسه داشته باشد. پروژه باید حداقل تا 64 نویسه را بپذیرد، رمزهای رایج و افشاشده را رد کند و ترکیب اجباری نویسه‌ها یا تغییر دوره‌ای رمز را نخواهد. هنگام وجود شواهد افشا، تغییر رمز را الزامی کنید.
- **زمان کاربرد:** زمانی که پروژه یا ارائه‌دهندهٔ هویت آن قوانین رمز را تعیین می‌کند.
- **بررسی:** قوانین را در همهٔ مسیرهای تعیین رمز مقایسه کنید: ثبت‌نام، تغییر، بازنشانی، ساخت توسط مدیر و واردکردن حساب‌ها. کوتاه‌کردن بی‌خبر رمز، جلوگیری از paste و قوانینی را که تنها در رابط کاربری هستند پیدا کنید.
- **تنظیمات پروژه:** حداقل سخت‌گیرانه‌تر در صورت نیاز، حداکثر طول 64 یا بیشتر، منبع و روش به‌روزرسانی فهرست ممنوع، کلمات خاص پروژه برای ممنوع‌کردن.
- **تطبیق:** برای همهٔ مسیرها یک قانون واحد در سرور داشته باشید. نویسه‌ها را در همه‌جا یکسان بشمارید، فاصله و Unicode را بپذیرید و هرگز رمز را بی‌خبر کوتاه نکنید. فهرست ممنوع را محلی بررسی کنید. بررسی آنلاین افشا به تأیید نیاز دارد و هرگز نباید رمز کامل را بفرستد. دلیل رد را روشن بیان کنید و استفاده از مدیر رمز و paste را اجازه دهید. متن Unicode را پیش از هش به یک شکل معیاری (NFC) تبدیل کنید. تمام رمز را با فهرست ممنوع مقایسه کنید. راهنمای یادآوری رمز ارائه نکنید.
- **آزمایش‌ها:**
  - `P1` رمز طولانی با فاصله یا Unicode پذیرفته می‌شود و ورود با آن کار می‌کند.
  - `P2` رمز 64 نویسه‌ای پذیرفته می‌شود و تغییر نویسهٔ آخر آن ورود را ناموفق می‌کند.
  - `N1` رمز کوتاه‌تر از حداقل، در همهٔ مسیرها هنگام ارسال مستقیم به سرور رد می‌شود.
  - `N2` رمز موجود در فهرست ممنوع رد می‌شود.
  - `N3` رمز 8 نویسه‌ای در جایی که MFA الزامی نیست رد می‌شود.

### SEC-002-002 — Password hashing and storage / هش و ذخیرهٔ رمز

**Baseline / سطح پایه:** Critical (approved / تأییدشده) — a database leak would expose every weakly stored password. / افشای پایگاه داده همهٔ رمزهای ضعیف ذخیره‌شده را آشکار می‌کند.

#### English

- **Requirement:** Passwords must be stored only as slow, salted hashes from a maintained library. Argon2id is preferred. Plain text, reversible encryption and fast general-purpose hashes are prohibited.
- **Applies when:** The project stores password verifiers, including in old tables, backups or imports.
- **Audit:** Inspect the hashing code, its parameters and the stored format using synthetic accounts. Do not extract real hashes. Look for old formats, passwords in logs and passwords passed to analytics or error tools.
- **Project settings:** Algorithm if Argon2id is not available, cost parameters measured on the project's servers, migration plan and deadline for old hashes, optional separately stored key. Do not go below the current OWASP minimum: Argon2id with 19 MiB memory, 2 iterations and 1 lane; scrypt with N=2^17, r=8 and p=1, or another setting that OWASP lists as equal, such as N=2^14, r=8 and p=5; bcrypt, for old systems only, with cost 10; PBKDF2-HMAC-SHA-256 with 600,000 iterations. Check these numbers again at each framework release.
- **Implementation:** Let the library create a random salt for each password and store the parameters with the hash. Verify with the library's own function. Rehash after a successful sign-in when parameters are outdated. If bcrypt is approved, handle its 72-byte input limit explicitly. Protect old fast hashes at once by wrapping them in the approved slow hash, or require a reset. Limit concurrent hashing so it cannot exhaust memory.
- **Tests:**
  - `P1` A correct password verifies, and a new hash uses the approved algorithm and parameters.
  - `P2` An old synthetic hash is upgraded after a successful sign-in.
  - `N1` The same password on two accounts gives different hashes.
  - `N2` A wrong password, a damaged hash and an unknown format all fail safely.
  - `N3` Synthetic passwords do not appear in the database, logs or error reports.

#### دری

- **نیازمندی:** رمز باید تنها به شکل هش کند و دارای salt از یک کتابخانهٔ فعال و نگهداری‌شده ذخیره شود. Argon2id ترجیح دارد. متن ساده، رمزگذاری قابل بازگشت و هش‌های سریع عمومی ممنوع هستند.
- **زمان کاربرد:** زمانی که پروژه معلومات بررسی رمز را ذخیره می‌کند، به‌شمول جدول‌های قدیمی، نسخه‌های پشتیبان یا معلومات واردشده.
- **بررسی:** کد هش، پارامترها و شکل ذخیره را با حساب‌های ساختگی ببینید. هش‌های واقعی را استخراج نکنید. شکل‌های قدیمی، رمز در لاگ و رمزهای فرستاده‌شده به ابزار تحلیل یا خطا را جستجو کنید.
- **تنظیمات پروژه:** الگوریتم در صورت نبود Argon2id، پارامترهای هزینه که روی سرورهای پروژه اندازه‌گیری شده‌اند، پلان و مهلت انتقال هش‌های قدیمی، کلید اختیاری که جداگانه نگهداری می‌شود. از حداقل فعلی OWASP پایین‌تر نروید: Argon2id با حافظهٔ 19 MiB، دو تکرار و یک lane؛ scrypt با N=2^17، r=8 و p=1، یا تنظیم دیگری که OWASP برابر می‌داند، مانند N=2^14، r=8 و p=5؛ bcrypt تنها برای سیستم قدیمی با cost 10؛ PBKDF2-HMAC-SHA-256 با 600,000 تکرار. این اعداد را در هر نشر چارچوب دوباره بررسی کنید.
- **تطبیق:** بگذارید کتابخانه برای هر رمز salt تصادفی بسازد و پارامترها را همراه هش ذخیره کنید. بررسی را با تابع خود کتابخانه انجام دهید. اگر پارامترها قدیمی‌اند، پس از ورود موفق دوباره هش کنید. اگر bcrypt تأیید شده، حد ورودی 72 بایت آن را صریحاً مدیریت کنید. هش‌های سریع قدیمی را فوراً با هش کند تأییدشده بپوشانید یا بازنشانی رمز را الزامی کنید. هش‌کردن هم‌زمان را محدود کنید تا حافظه تمام نشود.
- **آزمایش‌ها:**
  - `P1` رمز درست تأیید می‌شود و هش جدید الگوریتم و پارامترهای تأییدشده را دارد.
  - `P2` هش ساختگی قدیمی پس از ورود موفق ارتقا می‌یابد.
  - `N1` رمز یکسان در دو حساب هش‌های متفاوت می‌سازد.
  - `N2` رمز نادرست، هش خراب و شکل ناشناخته همه به‌صورت مصون ناموفق می‌شوند.
  - `N3` رمز ساختگی در پایگاه داده، لاگ یا گزارش خطا دیده نمی‌شود.

### SEC-002-003 — Registration and sign-in flow / روند ثبت‌نام و ورود

**Baseline / سطح پایه:** Critical (approved / تأییدشده) — a skipped step lets anyone enter an account. / ردشدن از یک مرحله به هر کس اجازهٔ ورود به حساب می‌دهد.

#### English

- **Requirement:** The server must complete every required sign-in step before giving access. An account must not gain trust from an email, phone or identity that has not been verified.
- **Applies when:** The project registers or signs in users, services or administrators.
- **Audit:** Draw each route from start to signed-in state, including mobile, old API versions, admin, test and support routes. Check what a partly signed-in user can reach. Search for default accounts, shared passwords and debug bypasses.
- **Project settings:** Sign-in methods, what must be verified and when, what an unverified account may do, how accounts are linked, who may create administrators.
- **Implementation:** Keep the sign-in state on the server or in a protected token, with a separate state for "password accepted, MFA pending". Give full access only after the last step. Never accept user ID, role or verified status from the client. Verify a new identifier before using it for recovery or linking. Remove default credentials and make test routes impossible to enable in production.
- **Tests:**
  - `P1` Each approved method completes sign-in in the right order.
  - `N1` A user with MFA pending cannot reach protected data through any route.
  - `N2` Skipped, repeated or reordered steps do not give access.
  - `N3` Client-supplied role, user ID or verified status is ignored.
  - `N4` Registering with someone else's unverified email gives no access to their account or data.
  - `N5` Default and test credentials do not work with production settings.

#### دری

- **نیازمندی:** سرور باید پیش از دادن دسترسی، همهٔ مراحل لازم ورود را تکمیل کند. حساب نباید به دلیل ایمیل، تلفن یا هویتی که تأیید نشده قابل اعتماد دانسته شود.
- **زمان کاربرد:** زمانی که پروژه کاربران، خدمات یا مدیران را ثبت‌نام یا وارد می‌کند.
- **بررسی:** هر مسیر را از آغاز تا حالت واردشده دنبال کنید، به‌شمول موبایل، نسخه‌های قدیمی API، مدیریت، آزمایش و پشتیبانی. ببینید کاربری که ورودش ناقص است به چه چیزی دسترسی دارد. حساب‌های پیش‌فرض، رمزهای مشترک و راه‌های دورزدن debug را جستجو کنید.
- **تنظیمات پروژه:** روش‌های ورود، آنچه باید تأیید شود و زمان آن، اجازه‌های حساب تأییدنشده، روش وصل‌کردن حساب‌ها، شخصی که می‌تواند مدیر بسازد.
- **تطبیق:** حالت ورود را در سرور یا توکن محافظت‌شده نگه دارید و برای «رمز پذیرفته شده، MFA باقی مانده» حالت جداگانه داشته باشید. دسترسی کامل را تنها پس از مرحلهٔ آخر بدهید. شناسهٔ کاربر، نقش یا وضعیت تأیید را هرگز از برنامهٔ کاربر نپذیرید. شناسهٔ جدید را پیش از استفاده برای بازیابی یا وصل‌کردن تأیید کنید. اعتبارنامه‌های پیش‌فرض را حذف کنید و فعال‌شدن مسیرهای آزمایشی در محیط اصلی را ناممکن بسازید.
- **آزمایش‌ها:**
  - `P1` هر روش تأییدشده ورود را به ترتیب درست تکمیل می‌کند.
  - `N1` کاربری که MFA او باقی مانده از هیچ مسیری به معلومات محافظت‌شده نمی‌رسد.
  - `N2` ردشدن، تکرار یا تغییر ترتیب مراحل دسترسی نمی‌دهد.
  - `N3` نقش، شناسهٔ کاربر یا وضعیت تأیید فرستاده‌شده از برنامهٔ کاربر نادیده گرفته می‌شود.
  - `N4` ثبت‌نام با ایمیل تأییدنشدهٔ شخص دیگر، دسترسی به حساب یا معلومات او نمی‌دهد.
  - `N5` اعتبارنامه‌های پیش‌فرض و آزمایشی با تنظیمات محیط اصلی کار نمی‌کنند.

### SEC-002-004 — MFA for administrators / MFA برای مدیران

**Baseline / سطح پایه:** Critical (approved / تأییدشده) — one stolen admin password could expose the whole system. / یک رمز دزدیده‌شدهٔ مدیر می‌تواند تمام سیستم را در خطر قرار دهد.

#### English

- **Requirement:** Every administrator and privileged account must use MFA on every route that gives privileged access. Prefer phishing-resistant methods such as passkeys or security keys.
- **Applies when:** The project has admin, support, finance, moderation or other privileged accounts.
- **Audit:** List the privileged roles and every way they sign in, including admin tools, APIs and support access. Compare the rule with the accounts that actually have MFA. Ask a person for evidence from hosting and provider accounts; do not sign in to them.
- **Project settings:** Privileged roles, allowed methods, emergency access procedure, time allowed for a newly promoted user to enroll.
- **Implementation:** Enforce MFA on the server from the current role, not from a user preference. When a user gains a privileged role, require MFA before the first privileged action. Do not offer a weaker fallback silently. Keep emergency access limited, monitored and reviewed after use. For service accounts, which cannot use MFA, use scoped credentials and record them separately.
- **Tests:**
  - `P1` An administrator with an approved method gets privileged access.
  - `N1` An administrator without MFA is refused on every privileged route, including direct API calls.
  - `N2` A promoted user cannot act as an administrator in an old session without MFA.
  - `N3` The administrator cannot turn off the MFA requirement alone.

#### دری

- **نیازمندی:** هر حساب مدیر یا دارای صلاحیت ویژه باید در همهٔ مسیرهایی که دسترسی ویژه می‌دهند از MFA استفاده کند. روش‌های مقاوم در برابر فیشینگ، مانند passkey یا کلید امنیتی، ترجیح دارند.
- **زمان کاربرد:** زمانی که پروژه حساب مدیر، پشتیبانی، مالی، ناظر محتوا یا حساب ویژهٔ دیگر دارد.
- **بررسی:** نقش‌های ویژه و همهٔ راه‌های ورود آن‌ها را فهرست کنید، به‌شمول ابزارهای مدیریتی، API و دسترسی پشتیبانی. قانون را با حساب‌هایی که واقعاً MFA دارند مقایسه کنید. شواهد حساب‌های میزبانی و ارائه‌دهندگان را از یک شخص بخواهید؛ خودتان وارد آن‌ها نشوید.
- **تنظیمات پروژه:** نقش‌های ویژه، روش‌های مجاز، روند دسترسی اضطراری، مهلت فعال‌سازی برای کاربری که تازه صلاحیت گرفته است.
- **تطبیق:** MFA را در سرور بر اساس نقش فعلی الزامی کنید، نه بر اساس انتخاب کاربر. وقتی کاربر نقش ویژه می‌گیرد، پیش از نخستین عمل ویژه MFA بخواهید. روش ضعیف‌تر را بی‌خبر به‌عنوان بدیل ارائه نکنید. دسترسی اضطراری باید محدود و زیر نظارت باشد و پس از استفاده مرور شود. برای حساب‌های خدماتی که نمی‌توانند MFA داشته باشند، از اعتبارنامهٔ محدود استفاده و آن‌ها را جداگانه ثبت کنید.
- **آزمایش‌ها:**
  - `P1` مدیر با روش تأییدشده دسترسی ویژه می‌گیرد.
  - `N1` مدیر بدون MFA در همهٔ مسیرهای ویژه، به‌شمول فراخوانی مستقیم API، رد می‌شود.
  - `N2` کاربری که صلاحیت گرفته، در نشست قدیمی و بدون MFA نمی‌تواند به‌عنوان مدیر عمل کند.
  - `N3` مدیر نمی‌تواند به‌تنهایی الزام MFA را غیرفعال کند.

### SEC-002-005 — User MFA and added checks / MFA کاربران و بررسی اضافی

**Baseline / سطح پایه:** Medium (approved / تأییدشده) — need depends on the project; raise it for money or sensitive data. / نیاز به پروژه وابسته است؛ برای پول یا معلومات حساس آن را بالا ببرید.

#### English

- **Requirement:** The project must have an approved decision on MFA for ordinary users and on which risky actions or sign-ins need an added check. Whatever it offers must be enforced on the server.
- **Applies when:** Ordinary users sign in.
- **Audit:** Read the approved decision and compare it with the code. Confirm that a user who turned MFA on is always asked for it, and that risk signals from the client cannot remove the check. Do not count an email code as independent MFA when the same mailbox can reset the password.
- **Project settings:** MFA required, optional or not offered; allowed methods; actions and risk signals that need an added check; how long a trusted device stays trusted.

#### دری

- **نیازمندی:** پروژه باید دربارهٔ MFA برای کاربران عادی و اینکه کدام عملیات یا ورودهای پرخطر بررسی اضافی می‌خواهند تصمیم تأییدشده داشته باشد. هر چیزی که ارائه می‌شود باید در سرور الزامی شود.
- **زمان کاربرد:** زمانی که کاربران عادی وارد می‌شوند.
- **بررسی:** تصمیم تأییدشده را بخوانید و با کد مقایسه کنید. تأیید کنید که کاربری که MFA را فعال کرده همیشه با آن روبه‌رو می‌شود و نشانه‌های خطر فرستاده‌شده از برنامهٔ کاربر نمی‌توانند بررسی را حذف کنند. اگر همان ایمیل می‌تواند رمز را بازنشانی کند، کد ایمیل را MFA مستقل حساب نکنید.
- **تنظیمات پروژه:** MFA الزامی، اختیاری یا بدون ارائه؛ روش‌های مجاز؛ عملیات و نشانه‌های خطری که بررسی اضافی می‌خواهند؛ مدت اعتبار دستگاه قابل اعتماد.

### SEC-002-006 — One-time code security / امنیت کد یک‌بارمصرف

**Baseline / سطح پایه:** High (approved / تأییدشده) — a misused code can approve the wrong action. / کد نادرست استفاده‌شده می‌تواند عمل اشتباه را تأیید کند.

#### English

- **Requirement:** Each code must be random, short-lived, single-use and tied on the server to one account, purpose and challenge. Attempt limits and replay rules follow SEC-001-003.
- **Applies when:** The project creates or checks one-time codes or sign-in links.
- **Audit:** Follow a code from creation to use. Check its random source, storage, purpose, expiry and delivery. Check whether a code for one action works for another, and whether codes appear in responses, logs or notification previews.
- **Project settings:** Code length, validity, delivery methods, accepted clock difference for authenticator apps, message text. A sent code needs at least 6 random digits and at most 10 minutes of validity. An authenticator app code may be accepted for the current time step and at most one step before it.
- **Implementation:** Generate codes with a secure random source and store only a keyed hash where possible. Bind the code to the action's details, such as the new email or the amount. Compare in constant time. State the purpose in the message and tell the user not to share the code. For authenticator apps, protect the secret and refuse a time step that was already used. Do not count a code sent by email as MFA; use it only to confirm an address or for approved recovery. SMS and voice codes are weaker, so where they are approved, also offer a stronger method and explain the risk.
- **Tests:**
  - `P1` A valid code approves the action it was created for.
  - `N1` A sign-in code cannot approve a recovery, payment or identity change.
  - `N2` Changing the action's details after the code is sent makes the code invalid.
  - `N3` Expired and already used codes, including authenticator app codes, are refused.
  - `N4` Codes do not appear in API responses, logs or stored plain text.
  - `N5` A code sent by email does not satisfy an MFA requirement.

#### دری

- **نیازمندی:** هر کد باید تصادفی، کوتاه‌مدت و یک‌بارمصرف باشد و در سرور به یک حساب، هدف و چالش وصل شود. محدودیت تلاش و قوانین استفادهٔ دوباره مطابق SEC-001-003 است.
- **زمان کاربرد:** زمانی که پروژه کد یک‌بارمصرف یا لینک ورود می‌سازد یا بررسی می‌کند.
- **بررسی:** کد را از ساخت تا استفاده دنبال کنید. منبع تصادفی، ذخیره، هدف، انقضا و روش ارسال را ببینید. بررسی کنید که آیا کد یک عمل برای عمل دیگر کار می‌کند و آیا کد در پاسخ، لاگ یا پیش‌نمایش اعلان دیده می‌شود.
- **تنظیمات پروژه:** طول کد، مدت اعتبار، روش‌های ارسال، تفاوت زمانی قابل قبول برای برنامه‌های تولید کد، متن پیام. کد فرستاده‌شده حداقل ۶ رقم تصادفی و حداکثر ۱۰ دقیقه اعتبار می‌خواهد. کد برنامهٔ تولید کد تنها برای گام زمانی فعلی و حداکثر یک گام پیش از آن پذیرفته شده می‌تواند.
- **تطبیق:** کد را با منبع تصادفی امن بسازید و در صورت امکان تنها هش کلیددار آن را ذخیره کنید. کد را به جزئیات عمل، مانند ایمیل جدید یا مبلغ، وصل کنید. مقایسه را در زمان ثابت انجام دهید. هدف کد را در پیام بنویسید و به کاربر بگویید آن را به کسی ندهد. برای برنامه‌های تولید کد، راز را محافظت کنید و گام زمانی استفاده‌شده را رد کنید. کد فرستاده‌شده با ایمیل را MFA نشمارید؛ آن را تنها برای تأیید آدرس یا بازیابی تأییدشده استفاده کنید. کد SMS و تماس صوتی ضعیف‌تر است؛ در صورت تأیید آن، روش قوی‌تر هم ارائه کنید و خطر را توضیح دهید.
- **آزمایش‌ها:**
  - `P1` کد معتبر همان عملی را که برای آن ساخته شده تأیید می‌کند.
  - `N1` کد ورود نمی‌تواند بازیابی، پرداخت یا تغییر هویت را تأیید کند.
  - `N2` تغییر جزئیات عمل پس از ارسال کد، آن کد را نامعتبر می‌کند.
  - `N3` کد منقضی و استفاده‌شده، به‌شمول کد برنامه‌های تولید کد، رد می‌شود.
  - `N4` کد در پاسخ API، لاگ یا متن سادهٔ ذخیره‌شده دیده نمی‌شود.
  - `N5` کد فرستاده‌شده با ایمیل شرط MFA را پوره نمی‌کند.

### SEC-002-007 — Password reset and account recovery / بازنشانی رمز و بازیابی حساب

**Baseline / سطح پایه:** Critical (approved / تأییدشده) — weak recovery bypasses every other sign-in protection. / بازیابی ضعیف همهٔ محافظت‌های دیگر ورود را دور می‌زند.

#### English

- **Requirement:** Recovery must prove control of a previously verified contact or approved factor. It must use random, single-use, expiring tokens and must not be weaker than normal sign-in without an approved decision.
- **Applies when:** Users can reset a password, regain an account or ask support for help.
- **Audit:** Follow every recovery path, including support staff. Check token strength, storage, expiry, binding and what happens to MFA and existing sessions. Check whether links use a web address taken from the request.
- **Project settings:** Recovery methods, token validity, identity checks by support, waiting period or notice for high-risk recovery, what happens to sessions.
- **Implementation:** Store only a hash of the token and tie it to one account. Build links from a fixed, configured address. Consume the token in the same transaction that changes the password. Do not remove MFA during a password reset. After success, cancel other recovery tokens, end existing sessions as approved and notify the user through verified contacts. Do not use security questions. Require support staff to follow a recorded check. Request limits follow SEC-001-004. Do not sign the user in automatically after a reset; send them through normal sign-in.
- **Tests:**
  - `P1` A valid token resets the password once and the user is notified.
  - `N1` Used, expired, altered and older tokens are refused, including parallel use.
  - `N2` A token for one account cannot reset another.
  - `N3` An account with MFA still needs MFA after a password reset.
  - `N4` A forged host header does not change the link's address.
  - `N5` Old sessions stop working as approved.
  - `N6` A successful reset alone does not create a signed-in session.

#### دری

- **نیازمندی:** بازیابی باید کنترول بر یک تماس قبلاً تأییدشده یا عامل تأییدشده را ثابت کند. باید از توکن تصادفی، یک‌بارمصرف و دارای انقضا استفاده کند و بدون تصمیم تأییدشده نباید از ورود عادی ضعیف‌تر باشد.
- **زمان کاربرد:** زمانی که کاربران می‌توانند رمز را بازنشانی کنند، حساب را پس بگیرند یا از پشتیبانی کمک بخواهند.
- **بررسی:** همهٔ راه‌های بازیابی را دنبال کنید، به‌شمول کارمندان پشتیبانی. قوت توکن، ذخیره، انقضا، وصل‌بودن به حساب و وضعیت MFA و نشست‌های موجود را ببینید. بررسی کنید که آیا لینک از آدرس داخل درخواست ساخته می‌شود.
- **تنظیمات پروژه:** روش‌های بازیابی، مدت اعتبار توکن، بررسی هویت توسط پشتیبانی، دورهٔ انتظار یا اطلاع برای بازیابی پرخطر، وضعیت نشست‌ها.
- **تطبیق:** تنها هش توکن را ذخیره و آن را به یک حساب وصل کنید. لینک را از آدرس ثابت تنظیم‌شده بسازید. توکن را در همان تراکنشی مصرف کنید که رمز را تغییر می‌دهد. هنگام بازنشانی رمز، MFA را حذف نکنید. پس از موفقیت، توکن‌های دیگر بازیابی را باطل کنید، نشست‌های موجود را مطابق تصمیم پایان دهید و کاربر را از طریق تماس‌های تأییدشده آگاه کنید. از سؤال امنیتی استفاده نکنید. کارمندان پشتیبانی باید یک بررسی ثبت‌شده را دنبال کنند. محدودیت درخواست مطابق SEC-001-004 است. پس از بازنشانی کاربر را خودکار وارد نکنید؛ او را از روند عادی ورود بگذرانید.
- **آزمایش‌ها:**
  - `P1` توکن معتبر یک بار رمز را بازنشانی می‌کند و کاربر آگاه می‌شود.
  - `N1` توکن استفاده‌شده، منقضی، تغییریافته و قدیمی‌تر رد می‌شود، حتی در استفادهٔ هم‌زمان.
  - `N2` توکن یک حساب نمی‌تواند حساب دیگر را بازنشانی کند.
  - `N3` حسابی که MFA دارد پس از بازنشانی رمز هم به MFA نیاز دارد.
  - `N4` header جعلی host آدرس لینک را تغییر نمی‌دهد.
  - `N5` نشست‌های قدیمی مطابق تصمیم از کار می‌افتند.
  - `N6` بازنشانی موفق به‌تنهایی نشست واردشده نمی‌سازد.

### SEC-002-008 — Sensitive account changes / تغییرات حساس حساب

**Baseline / سطح پایه:** High (approved / تأییدشده) — someone using an open session could take the account permanently. / کسی که به نشست باز دسترسی دارد می‌تواند حساب را برای همیشه بگیرد.

#### English

- **Requirement:** Changing a password, email, phone, MFA method or recovery option, or deleting an account, must require recent proof of identity on the server.
- **Applies when:** Users can change how they sign in or recover an account, or can delete it.
- **Audit:** List these actions on every client and API version. Check that each one tests the age and strength of the last sign-in, and that the old contact is told.
- **Project settings:** How recent the proof must be, accepted methods, waiting period or undo option, notice text, effect on other sessions.
- **Implementation:** Record on the server when and how the user last proved their identity, and check it inside the action itself. Verify a new email or phone before it replaces the old one. Notify the old and new contacts without including secrets. Offer a safe way to report an unwanted change.
- **Tests:**
  - `P1` A user with recent proof completes the change.
  - `N1` An old session without recent proof is refused through a direct API call.
  - `N2` An unverified new contact does not replace the old one or receive recovery messages.
  - `N3` Proof from one user or session cannot be used in another.
  - `N4` The old contact receives a notice.

#### دری

- **نیازمندی:** تغییر رمز، ایمیل، تلفن، روش MFA یا گزینهٔ بازیابی، و حذف حساب باید اثبات تازهٔ هویت را در سرور بخواهد.
- **زمان کاربرد:** زمانی که کاربران می‌توانند روش ورود یا بازیابی را تغییر دهند یا حساب را حذف کنند.
- **بررسی:** این عملیات را در همهٔ برنامه‌ها و نسخه‌های API فهرست کنید. ببینید که هر کدام تازگی و قوت آخرین اثبات هویت را بررسی می‌کند و تماس قبلی آگاه می‌شود.
- **تنظیمات پروژه:** تازگی لازم برای اثبات، روش‌های قابل قبول، دورهٔ انتظار یا امکان برگشت، متن اطلاع، اثر بر نشست‌های دیگر.
- **تطبیق:** زمان و روش آخرین اثبات هویت را در سرور ثبت کنید و آن را در داخل خود عملیات بررسی کنید. ایمیل یا تلفن جدید را پیش از جایگزینی تأیید کنید. تماس قدیمی و جدید را بدون نوشتن اسرار آگاه کنید. راه مصونی برای گزارش تغییر ناخواسته بدهید.
- **آزمایش‌ها:**
  - `P1` کاربر با اثبات تازه تغییر را تکمیل می‌کند.
  - `N1` نشست قدیمی بدون اثبات تازه، هنگام فراخوانی مستقیم API رد می‌شود.
  - `N2` تماس جدید تأییدنشده جای تماس قبلی را نمی‌گیرد و پیام بازیابی دریافت نمی‌کند.
  - `N3` اثبات یک کاربر یا نشست در دیگری قابل استفاده نیست.
  - `N4` تماس قبلی اطلاع دریافت می‌کند.

### SEC-002-009 — MFA enrollment, recovery and removal / فعال‌سازی، بازیابی و حذف MFA

**Baseline / سطح پایه:** High (approved / تأییدشده) — attackers often target the MFA replacement process. / مهاجمان اغلب روند تعویض MFA را هدف می‌گیرند.

#### English

- **Requirement:** Adding, replacing, recovering or removing an MFA method must need recent proof of identity and an approved check. Losing one method must not make the account open to a weaker takeover.
- **Applies when:** The project offers MFA.
- **Audit:** Follow the first enrollment, a second device, a lost device, recovery codes and support help. Check that a method becomes active only after it is confirmed.
- **Project settings:** Allowed methods, number of recovery codes, lost-device procedure, waiting period, who in support may act and what they must check.
- **Implementation:** Follow SEC-002-008 for every change. Activate a method only after a successful challenge. Create recovery codes with a secure random source, show them once, store only hashes and use each once. Let users see and remove their methods. Notify them of every change. Do not let one support person bypass the approved check. Give each saved recovery code at least 64 bits of randomness, limit attempts, and issue a new code after one is used.
- **Tests:**
  - `P1` Enrollment works after a successful challenge.
  - `P2` A recovery code works once.
  - `N1` An unconfirmed method does not count as MFA.
  - `N2` A removed method or used recovery code is refused.
  - `N3` A password alone cannot add, replace or remove MFA on a protected account.
  - `N4` Setup secrets and recovery codes cannot be read again after setup.

#### دری

- **نیازمندی:** افزودن، تعویض، بازیابی یا حذف روش MFA باید اثبات تازهٔ هویت و بررسی تأییدشده بخواهد. ازدست‌دادن یک روش نباید حساب را در برابر تصرف از راه ضعیف‌تر باز بگذارد.
- **زمان کاربرد:** زمانی که پروژه MFA ارائه می‌کند.
- **بررسی:** نخستین فعال‌سازی، دستگاه دوم، دستگاه گم‌شده، کدهای بازیابی و کمک پشتیبانی را دنبال کنید. ببینید که روش تنها پس از تأیید فعال می‌شود.
- **تنظیمات پروژه:** روش‌های مجاز، تعداد کدهای بازیابی، روند دستگاه گم‌شده، دورهٔ انتظار، اشخاص مجاز در پشتیبانی و بررسی‌های لازم آن‌ها.
- **تطبیق:** برای هر تغییر SEC-002-008 را رعایت کنید. روش را تنها پس از چالش موفق فعال کنید. کدهای بازیابی را با منبع تصادفی امن بسازید، یک بار نشان دهید، تنها هش آن‌ها را ذخیره کنید و هر کدام را یک بار بپذیرید. بگذارید کاربران روش‌های خود را ببینند و حذف کنند. از هر تغییر به آن‌ها اطلاع دهید. نگذارید یک کارمند پشتیبانی به‌تنهایی بررسی تأییدشده را دور بزند. به هر کد بازیابی ذخیره‌شونده حداقل 64 بیت تصادفی بدهید، تلاش را محدود کنید و پس از استفادهٔ یک کد، کد جدید بدهید.
- **آزمایش‌ها:**
  - `P1` فعال‌سازی پس از چالش موفق کار می‌کند.
  - `P2` کد بازیابی یک بار کار می‌کند.
  - `N1` روش تأییدنشده به‌عنوان MFA حساب نمی‌شود.
  - `N2` روش حذف‌شده یا کد بازیابی استفاده‌شده رد می‌شود.
  - `N3` رمز به‌تنهایی نمی‌تواند MFA را در حساب محافظت‌شده اضافه، تعویض یا حذف کند.
  - `N4` اسرار فعال‌سازی و کدهای بازیابی پس از راه‌اندازی دوباره قابل خواندن نیستند.

### SEC-002-010 — Identity providers, social login and passkeys / ارائه‌دهندگان هویت، ورود اجتماعی و passkey

**Baseline / سطح پایه:** High (approved / تأییدشده) — accepting the wrong token or linking the wrong account gives full access. / پذیرش توکن نادرست یا وصل‌کردن حساب اشتباه دسترسی کامل می‌دهد.

#### English

- **Requirement:** The server must fully validate every response from an identity provider or passkey. It must identify users by the provider's stable ID, and must not link accounts only because the email matches.
- **Applies when:** The project uses a managed identity service, social or company login, or passkeys.
- **Audit:** Compare the configuration with the provider's current documentation, after permission to open it. Check allowed return addresses, token checks, account linking, test settings and what happens when a user loses the provider account.
- **Project settings:** Providers, client settings for each environment, allowed return addresses, linking rules, passkey domain and whether user verification is required.
- **Implementation:** Use a maintained library. For OpenID Connect, use the authorization code flow with PKCE; check signature, issuer, audience, expiry, state and nonce. Match return addresses exactly. Require sign-in to the existing account before linking. For passkeys, check the challenge, origin, domain and signature, and use each challenge once. Keep client secrets on the server. When a passkey is used without another factor where MFA is required, require user verification and check its result on the server.
- **Tests:**
  - `P1` A valid response from a local mock provider signs in the right user.
  - `N1` Tokens with a wrong signature, issuer, audience, nonce or expiry are refused.
  - `N2` A missing or reused state value and an unlisted return address are refused.
  - `N3` A matching email alone does not link or open an existing account.
  - `N4` A passkey response with a wrong origin or reused challenge is refused.
  - `N5` Where MFA is required, a passkey response without user verification is refused when no other factor is used.

#### دری

- **نیازمندی:** سرور باید هر پاسخ ارائه‌دهندهٔ هویت یا passkey را کامل بررسی کند. کاربر باید با شناسهٔ ثابت ارائه‌دهنده شناخته شود و حساب‌ها نباید تنها به دلیل یکسان‌بودن ایمیل وصل شوند.
- **زمان کاربرد:** زمانی که پروژه از خدمت هویت مدیریت‌شده، ورود اجتماعی یا شرکتی، یا passkey استفاده می‌کند.
- **بررسی:** پس از گرفتن اجازه برای دیدن مستندات فعلی ارائه‌دهنده، تنظیمات را با آن مقایسه کنید. آدرس‌های بازگشت مجاز، بررسی توکن، وصل‌کردن حساب، تنظیمات آزمایشی و وضعیت کاربری را که حساب ارائه‌دهنده را از دست می‌دهد ببینید.
- **تنظیمات پروژه:** ارائه‌دهندگان، تنظیمات client برای هر محیط، آدرس‌های بازگشت مجاز، قوانین وصل‌کردن، دامنهٔ passkey و الزامی‌بودن تأیید کاربر.
- **تطبیق:** از کتابخانهٔ نگهداری‌شده استفاده کنید. برای OpenID Connect از authorization code flow با PKCE استفاده کنید؛ امضا، صادرکننده، مخاطب، انقضا، state و nonce را بررسی کنید. آدرس بازگشت را دقیق مطابقت دهید. پیش از وصل‌کردن، ورود به حساب موجود را بخواهید. برای passkey، چالش، origin، دامنه و امضا را بررسی کنید و هر چالش را یک بار بپذیرید. اسرار client را در سرور نگه دارید. وقتی MFA لازم است و passkey بدون عامل دیگر استفاده می‌شود، تأیید کاربر (user verification) را بخواهید و نتیجهٔ آن را در سرور بررسی کنید.
- **آزمایش‌ها:**
  - `P1` پاسخ معتبر از ارائه‌دهندهٔ mock محلی، کاربر درست را وارد می‌کند.
  - `N1` توکن با امضا، صادرکننده، مخاطب، nonce یا انقضای نادرست رد می‌شود.
  - `N2` state ناموجود یا تکراری و آدرس بازگشت ثبت‌نشده رد می‌شود.
  - `N3` یکسان‌بودن ایمیل به‌تنهایی حساب موجود را وصل یا باز نمی‌کند.
  - `N4` پاسخ passkey با origin نادرست یا چالش تکراری رد می‌شود.
  - `N5` جایی که MFA لازم است، پاسخ passkey بدون تأیید کاربر و بدون عامل دیگر رد می‌شود.

### SEC-002-011 — Safe errors and sensitive data / خطاهای مصون و معلومات حساس

**Baseline / سطح پایه:** Medium (approved / تأییدشده) — leaked account details help other attacks. / افشای معلومات حساب به حملات دیگر کمک می‌کند.

#### English

- **Requirement:** Authentication responses must not reveal whether an account exists or which part was wrong. Credentials must not appear in addresses, logs, analytics, caches or error reports.
- **Applies when:** The project has sign-in, registration or recovery.
- **Audit:** Compare message, status, size and noticeable timing for existing and missing accounts. Check that a missing account still causes comparable password work. Search logs and tracking code for credentials. If registration must reveal that an account exists, record the approved reason and its limit under SEC-001-005.
- **Project settings:** User messages, registration behavior for an existing contact, fields to remove from logs and error tools.

#### دری

- **نیازمندی:** پاسخ‌های احراز هویت نباید وجود حساب یا بخش نادرست را آشکار کند. اعتبارنامه نباید در آدرس، لاگ، ابزار تحلیل، cache یا گزارش خطا دیده شود.
- **زمان کاربرد:** زمانی که پروژه ورود، ثبت‌نام یا بازیابی دارد.
- **بررسی:** پیام، وضعیت، اندازه و تفاوت زمانی محسوس را برای حساب موجود و ناموجود مقایسه کنید. ببینید که حساب ناموجود هم کار مشابه بررسی رمز را ایجاد می‌کند. لاگ و کد ردیابی را برای اعتبارنامه جستجو کنید. اگر ثبت‌نام ناچار وجود حساب را آشکار می‌کند، دلیل تأییدشده و محدودیت آن را مطابق SEC-001-005 ثبت کنید.
- **تنظیمات پروژه:** پیام‌های کاربر، رفتار ثبت‌نام برای تماس موجود، موارد قابل حذف از لاگ و ابزار خطا.

### SEC-002-012 — Authentication events, compromise and migration / رویدادها، افشا و انتقال

**Baseline / سطح پایه:** High (approved / تأییدشده) — without records and a response plan, account takeover can continue unnoticed. / بدون ثبت و پلان پاسخ، تصرف حساب می‌تواند بدون آگاهی ادامه یابد.

#### English

- **Requirement:** The project must record important authentication events without secrets, have an approved way to secure a compromised account, and move users between authentication systems without weakening protection.
- **Applies when:** The project signs in users. The migration part applies only when a move is planned, under way or left unfinished.
- **Audit:** Check events for sign-in, failure, recovery, MFA and contact changes, and admin actions. Walk through the compromise procedure with the developer. Look for old sign-in routes and tables left after a migration.
- **Project settings:** Events, retention and access; alert recipients; who may secure an account; migration steps, end date and rollback.
- **Implementation:** Log event, account reference, time, source and result. Provide one action that ends sessions, cancels recovery tokens and requires a password change or MFA check. Tell affected users through verified contacts. During migration, apply the stronger rule on both systems, keep MFA status and remove the old route at the end.
- **Tests:**
  - `P1` Each listed event is recorded with the right account and result.
  - `P2` A migrated synthetic user signs in with the same MFA requirement.
  - `N1` Logs contain no passwords, codes, tokens or recovery secrets.
  - `N2` After an account is secured, old sessions, tokens and the old password fail.
  - `N3` The old sign-in route cannot bypass the new rules during or after migration.

#### دری

- **نیازمندی:** پروژه باید رویدادهای مهم احراز هویت را بدون اسرار ثبت کند، روش تأییدشده برای امن‌کردن حساب افشاشده داشته باشد و کاربران را بدون ضعیف‌کردن محافظت میان سیستم‌های احراز هویت انتقال دهد.
- **زمان کاربرد:** زمانی که پروژه کاربران را وارد می‌کند. بخش انتقال تنها زمانی کاربرد دارد که انتقال در پلان، در جریان یا ناتمام باشد.
- **بررسی:** رویدادهای ورود، ناکامی، بازیابی، تغییر MFA و تماس، و کارهای مدیر را ببینید. روند پاسخ به افشا را با توسعه‌دهنده مرور کنید. مسیرها و جدول‌های قدیمی باقی‌مانده پس از انتقال را جستجو کنید.
- **تنظیمات پروژه:** رویدادها، مدت نگهداری و دسترسی؛ گیرندگان هشدار؛ شخص مجاز برای امن‌کردن حساب؛ مراحل انتقال، تاریخ پایان و روش بازگشت.
- **تطبیق:** رویداد، مرجع حساب، زمان، منبع و نتیجه را ثبت کنید. یک عملیات واحد بسازید که نشست‌ها را پایان دهد، توکن‌های بازیابی را باطل کند و تغییر رمز یا بررسی MFA بخواهد. کاربران متأثر را از طریق تماس‌های تأییدشده آگاه کنید. در جریان انتقال، قانون قوی‌تر را در هر دو سیستم اجرا کنید، وضعیت MFA را حفظ کنید و در پایان مسیر قدیمی را حذف کنید.
- **آزمایش‌ها:**
  - `P1` هر رویداد فهرست‌شده با حساب و نتیجهٔ درست ثبت می‌شود.
  - `P2` کاربر ساختگی انتقال‌یافته با همان الزام MFA وارد می‌شود.
  - `N1` لاگ رمز، کد، توکن یا راز بازیابی ندارد.
  - `N2` پس از امن‌کردن حساب، نشست‌ها، توکن‌ها و رمز قدیمی کار نمی‌کنند.
  - `N3` مسیر قدیمی ورود، در جریان انتقال یا پس از آن، قوانین جدید را دور نمی‌زند.
