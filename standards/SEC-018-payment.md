# SEC-018 — Payment Security / امنیت پرداخت

**Version / نسخه:** 0.9.5-draft · **Status / وضعیت:** approved, baselines approved / تأییدشده، سطوح پایه تأییدشده

## Overview / معرفی

### English

**Purpose.** Make sure the right person pays the right amount once, money leaves only with approval and card data stays with the payment provider.

**Applies to** any project that takes payments, sells subscriptions, keeps a balance, gives refunds or sends money. Mark a control `not_applicable`, with evidence, when the project has no such function.

**Rules for every control**

- Use only the provider's test mode or a local mock with synthetic data. An agent must never make, refund, cancel or withdraw a real payment.
- The server and provider decide the payment result. A page, app or customer screenshot is not proof.
- Never put a full card number, security code, bank login or live payment key in a file, prompt, log or report.
- Ask the responsible people which payment industry, tax and legal duties apply. This framework does not certify compliance.
- Webhook basics belong to [SEC-005](SEC-005-api.md), permission to [SEC-003](SEC-003-authorization.md) and secrets to [SEC-009](SEC-009-secrets.md).

**Exceptions.** Turning off a protection whose baseline is Critical needs the [two-person exception](../workflows/finding-approval.md).

**Reporting.** Follow [Security audit](../workflows/security-audit.md) and [Severity scoring](../guides/severity-scoring.md). Sources are in the [source map](../references/source-map.md).

### دری

**هدف.** شخص درست مبلغ درست را یک بار بپردازد، پول تنها با تأیید خارج شود و معلومات کارت نزد ارائه‌دهندهٔ پرداخت بماند.

**کاربرد** برای هر پروژه‌ای که پرداخت می‌گیرد، اشتراک می‌فروشد، بیلانس دارد، پول را بازپرداخت یا ارسال می‌کند. اگر پروژه چنین وظیفه‌ای ندارد، کنترول را با شواهد `not_applicable` ثبت کنید.

**قوانین برای همهٔ کنترول‌ها**

- تنها حالت آزمایشی ارائه‌دهنده یا mock محلی با معلومات ساختگی را استفاده کنید. ایجنت هرگز نباید پرداخت واقعی را انجام، بازپرداخت، لغو یا برداشت کند.
- سرور و ارائه‌دهنده نتیجهٔ پرداخت را تعیین می‌کنند. صفحه، برنامه یا screenshot مشتری ثبوت نیست.
- هرگز شمارهٔ کامل کارت، کد امنیتی، ورود بانک یا کلید زندهٔ پرداخت را در فایل، prompt، لاگ یا گزارش ننویسید.
- مسئولیت‌های صنعت پرداخت، مالیه و قانون را از اشخاص مسئول بپرسید. این چارچوب مطابقت رسمی را تصدیق نمی‌کند.
- قوانین پایهٔ webhook مربوط به [SEC-005](SEC-005-api.md)، صلاحیت مربوط به [SEC-003](SEC-003-authorization.md) و اسرار مربوط به [SEC-009](SEC-009-secrets.md) است.

**استثناها.** غیرفعال‌کردن محافظتی که سطح پایهٔ آن Critical است به [استثنای دو نفره](../workflows/finding-approval.md) نیاز دارد.

**گزارش.** [بررسی امنیتی](../workflows/security-audit.md) و [نمره‌دهی شدت خطر](../guides/severity-scoring.md) را رعایت کنید. منابع در [نقشهٔ منابع](../references/source-map.md) هستند.

## Controls / کنترول‌ها

### SEC-018-001 — Hosted payments and no stored card data / پرداخت میزبانی‌شده و ذخیره نکردن معلومات کارت

**Baseline / سطح پایه:** Critical (approved / تأییدشده) — stolen card data causes direct harm and legal duties. / دزدی معلومات کارت زیان مستقیم و مسئولیت قانونی دارد.

#### English

- **Requirement:** Card details must go directly to an approved payment provider. The project must not receive, store or record the full card number or security code.
- **Applies when:** The project accepts card payments.
- **Audit:** Follow the payment form and network requests with the provider's test card. Check scripts, server input, database, analytics, support tools and error reports. Look for old forms and phone or email processes that collect cards.
- **Project settings:** Approved provider and payment method, permitted token and short card details, scripts on the page, and responsible compliance person.
- **Implementation:** Prefer a page or field hosted by the provider. Store only the provider's token and the approved short details, such as the last four digits. Follow SEC-011-008 for payment page scripts. Refuse card-like data in ordinary fields where practical, without recording it. Any design that handles full card data needs a separate approved security and compliance design.
- **Tests:**
  - `P1` A provider test payment completes with only a token returned to the project.
  - `N1` The project's server refuses direct full card and security code fields and does not record them.
  - `N2` A search with the provider's test number finds nothing in storage, logs, analytics or support data.
  - `N3` An unapproved script on the payment page fails the check.

#### دری

- **نیازمندی:** جزئیات کارت باید مستقیم به ارائه‌دهندهٔ تأییدشدهٔ پرداخت برود. پروژه نباید شمارهٔ کامل کارت یا کد امنیتی را دریافت، ذخیره یا ثبت کند.
- **زمان کاربرد:** زمانی که پروژه پرداخت کارت می‌پذیرد.
- **بررسی:** فورم پرداخت و درخواست شبکه را با کارت آزمایشی ارائه‌دهنده دنبال کنید. اسکریپت، ورودی سرور، پایگاه داده، ابزار تحلیل، پشتیبانی و گزارش خطا را ببینید. فورم قدیمی و روند تلفون یا ایمیل را که کارت می‌گیرد جستجو کنید.
- **تنظیمات پروژه:** ارائه‌دهنده و روش تأییدشده، توکن و جزئیات کوتاه مجاز کارت، اسکریپت صفحه، و مسئول مطابقت.
- **تطبیق:** صفحه یا فیلد میزبانی‌شدهٔ ارائه‌دهنده را ترجیح دهید. تنها توکن ارائه‌دهنده و جزئیات کوتاه تأییدشده، مانند چهار رقم آخر، را ذخیره کنید. برای اسکریپت صفحهٔ پرداخت SEC-011-008 را رعایت کنید. در صورت عملی‌بودن معلومات مشابه کارت را در فیلد عادی بدون ثبت آن رد کنید. طرحی که معلومات کامل کارت را مدیریت می‌کند به طرح جداگانهٔ تأییدشدهٔ امنیت و مطابقت نیاز دارد.
- **آزمایش‌ها:**
  - `P1` پرداخت آزمایشی ارائه‌دهنده تنها با برگشت توکن به پروژه تکمیل می‌شود.
  - `N1` سرور پروژه فیلد مستقیم شمارهٔ کامل و کد امنیتی را رد می‌کند و آن را ثبت نمی‌کند.
  - `N2` جستجوی شمارهٔ آزمایشی ارائه‌دهنده در ذخیره، لاگ، تحلیل یا پشتیبانی چیزی پیدا نمی‌کند.
  - `N3` اسکریپت تأییدنشده در صفحهٔ پرداخت در بررسی ناکام می‌شود.

### SEC-018-002 — Server-controlled amount and currency / تعیین مبلغ و ارز در سرور

**Baseline / سطح پایه:** Critical (approved / تأییدشده) — a customer could set their own price. / مشتری می‌تواند قیمت دلخواه تعیین کند.

#### English

- **Requirement:** The server must calculate the final amount and currency from trusted order data immediately before payment. It must not accept them from the browser or app.
- **Applies when:** The project calculates or sends an amount to a payment provider.
- **Audit:** Change synthetic price, quantity, currency, tax, delivery, discount and order values in direct requests. Look for stale prices, rounding differences and currencies without the same number of decimal places.
- **Project settings:** Price source, tax and discount rules, currencies, rounding, minimum and maximum, and how long a price stays valid.
- **Implementation:** Store money in a suitable exact form with its currency. Load the items and rules from the server. Lock the final order values for the payment attempt. Create a new attempt when they change. Record the amount given to the provider, and compare it with the confirmed amount. Do not convert currency with a value from the client.
- **Tests:**
  - `P1` A valid test order sends the correct amount and currency to the mock provider.
  - `N1` A changed client price, currency, tax or discount has no effect.
  - `N2` Negative, zero, overflowing and wrongly rounded values are refused as approved.
  - `N3` Changing the order after payment starts cannot use the old lower amount.
  - `N4` Two uses of a one-time discount at once cannot both succeed.

#### دری

- **نیازمندی:** سرور باید مبلغ و ارز نهایی را از معلومات قابل اعتماد سفارش و درست پیش از پرداخت محاسبه کند. نباید آن را از مرورگر یا برنامه بپذیرد.
- **زمان کاربرد:** زمانی که پروژه مبلغ را محاسبه یا به ارائه‌دهندهٔ پرداخت می‌فرستد.
- **بررسی:** قیمت، تعداد، ارز، مالیه، تحویل، تخفیف و مقدار سفارش ساختگی را در درخواست مستقیم تغییر دهید. قیمت کهنه، تفاوت گردکردن و ارز با تعداد متفاوت رقم اعشاری را جستجو کنید.
- **تنظیمات پروژه:** منبع قیمت، قانون مالیه و تخفیف، ارز، گردکردن، حداقل و حداکثر، و مدت اعتبار قیمت.
- **تطبیق:** پول را در شکل دقیق مناسب همراه ارز ذخیره کنید. مورد و قانون را از سرور بگیرید. مقدار نهایی سفارش را برای تلاش پرداخت ثابت کنید. با تغییر آن تلاش جدید بسازید. مبلغ داده‌شده به ارائه‌دهنده را ثبت و با مبلغ تأییدشده مقایسه کنید. با مقدار برنامهٔ کاربر ارز را تبدیل نکنید.
- **آزمایش‌ها:**
  - `P1` سفارش آزمایشی معتبر مبلغ و ارز درست را به mock ارائه‌دهنده می‌فرستد.
  - `N1` قیمت، ارز، مالیه یا تخفیف تغییریافتهٔ کاربر اثری ندارد.
  - `N2` مقدار منفی، صفر، بیش از حد و با گردکردن نادرست مطابق قانون رد می‌شود.
  - `N3` تغییر سفارش پس از آغاز پرداخت از مبلغ پایین قبلی استفاده کرده نمی‌تواند.
  - `N4` دو استفادهٔ هم‌زمان از تخفیف یک‌بارمصرف هر دو موفق نمی‌شوند.

### SEC-018-003 — Payment status confirmed with the provider / تأیید وضعیت پرداخت با ارائه‌دهنده

**Baseline / سطح پایه:** Critical (approved / تأییدشده) — unpaid orders could be accepted. / سفارش پرداخت‌نشده ممکن است پذیرفته شود.

#### English

- **Requirement:** The project must give the product or value only after the server confirms the final payment with the provider, including the account, order, amount, currency and status.
- **Applies when:** The project gives goods, access, credit or another benefit after payment.
- **Audit:** Open the success page directly without paying. Check pending, failed, expired and later-cancelled payments. Look for orders completed by a browser return, status text or email.
- **Project settings:** Provider's final states, order action for each state, waiting time, and manual review.
- **Implementation:** Get the status through the provider's authenticated server connection or a verified callback, and compare every important value with the stored order. Show "pending" while the result is unknown. Do not assume success after a timeout. Give the benefit once in the same protected step that records it. Handle a later dispute or cancelled payment through an approved process.
- **Tests:**
  - `P1` A confirmed test payment completes the correct order.
  - `N1` Opening the success page or sending a paid status directly does nothing.
  - `N2` Pending, failed, expired and unknown payments do not complete the order.
  - `N3` A valid test payment for another order, account, amount or currency is refused.
  - `N4` A provider timeout leaves the order pending.

#### دری

- **نیازمندی:** پروژه باید محصول یا ارزش را تنها پس از تأیید نهایی پرداخت از ارائه‌دهنده در سرور، به‌شمول حساب، سفارش، مبلغ، ارز و وضعیت، ارائه کند.
- **زمان کاربرد:** زمانی که پروژه پس از پرداخت کالا، دسترسی، اعتبار یا امتیاز دیگر می‌دهد.
- **بررسی:** صفحهٔ موفقیت را بدون پرداخت مستقیم باز کنید. پرداخت در انتظار، ناکام، منقضی و بعداً لغوشده را ببینید. سفارش تکمیل‌شده با برگشت مرورگر، متن وضعیت یا ایمیل را جستجو کنید.
- **تنظیمات پروژه:** وضعیت نهایی ارائه‌دهنده، عمل سفارش برای هر وضعیت، مدت انتظار، و مرور دستی.
- **تطبیق:** وضعیت را از اتصال احراز‌شدهٔ سرور با ارائه‌دهنده یا callback تأییدشده بگیرید و هر مقدار مهم را با سفارش ذخیره‌شده مقایسه کنید. هنگام نامعلوم‌بودن نتیجه «در انتظار» را نشان دهید. پس از پایان مهلت موفقیت را فرض نکنید. ارزش را یک بار و در همان مرحلهٔ محافظت‌شدهٔ ثبت ارائه کنید. اعتراض یا لغو بعدی را با روند تأییدشده مدیریت کنید.
- **آزمایش‌ها:**
  - `P1` پرداخت آزمایشی تأییدشده سفارش درست را تکمیل می‌کند.
  - `N1` بازکردن صفحهٔ موفقیت یا ارسال مستقیم وضعیت پرداخت‌شده کاری نمی‌کند.
  - `N2` پرداخت در انتظار، ناکام، منقضی و نامعلوم سفارش را تکمیل نمی‌کند.
  - `N3` پرداخت آزمایشی معتبر سفارش، حساب، مبلغ یا ارز دیگر رد می‌شود.
  - `N4` پایان مهلت ارائه‌دهنده سفارش را در انتظار نگه می‌دارد.

### SEC-018-004 — Verified provider callbacks / تأیید callback ارائه‌دهنده

**Baseline / سطح پایه:** Critical (approved / تأییدشده) — a forged message could mark an order as paid. / پیام جعلی می‌تواند سفارش را پرداخت‌شده نشان دهد.

#### English

- **Requirement:** Payment callbacks must follow SEC-005-008 and must match a known payment, provider account and environment before any order changes.
- **Applies when:** A payment provider sends callbacks or webhooks to the project.
- **Audit:** Check signature, event ID, account, test or live mode, event type and order link. Look for a callback that trusts the address, a value hidden in the web address, or only the order number.
- **Project settings:** Provider account, event types, secret for each environment, retry rule, and delayed-event handling.
- **Implementation:** Use the provider's maintained verification library on the original body. Store the event safely, answer within the provider's time and do longer work afterwards. Compare it with the project's payment record. Confirm important states with the provider when event order is unclear. Never record the callback secret or full private content.
- **Tests:**
  - `P1` A correctly signed test event updates its known payment once.
  - `N1` A missing, changed, old or wrong-environment signature has no effect.
  - `N2` A valid event for an unknown order, account, amount or currency has no effect and creates a review record.
  - `N3` Repeated and simultaneous events act only once.
  - `N4` A temporary processing failure can be retried without losing the event.

#### دری

- **نیازمندی:** callback پرداخت باید SEC-005-008 را رعایت کند و پیش از تغییر سفارش با پرداخت، حساب ارائه‌دهنده و محیط شناخته‌شده مطابقت داشته باشد.
- **زمان کاربرد:** زمانی که ارائه‌دهندهٔ پرداخت callback یا webhook به پروژه می‌فرستد.
- **بررسی:** امضا، شناسهٔ رویداد، حساب، حالت آزمایشی یا زنده، نوع و وصل سفارش را ببینید. callbackی را که به آدرس، مقدار پنهان آدرس وب یا تنها شمارهٔ سفارش اعتماد می‌کند جستجو کنید.
- **تنظیمات پروژه:** حساب ارائه‌دهنده، نوع رویداد، راز هر محیط، قانون تلاش دوباره، و مدیریت رویداد دیررس.
- **تطبیق:** کتابخانهٔ تأیید نگهداری‌شدهٔ ارائه‌دهنده را روی بدنهٔ اصلی استفاده کنید. رویداد را مصون ذخیره، در زمان ارائه‌دهنده پاسخ و کار طولانی را بعداً انجام دهید. آن را با ثبت پرداخت پروژه مقایسه کنید. اگر ترتیب رویداد نامعلوم است، وضعیت مهم را با ارائه‌دهنده تأیید کنید. راز callback یا محتوای کامل خصوصی را هرگز ثبت نکنید.
- **آزمایش‌ها:**
  - `P1` رویداد آزمایشی با امضای درست پرداخت شناخته‌شده را یک بار تغییر می‌دهد.
  - `N1` امضای ناموجود، تغییریافته، قدیمی یا مربوط به محیط دیگر اثری ندارد.
  - `N2` رویداد معتبر سفارش، حساب، مبلغ یا ارز ناشناخته اثری ندارد و ثبت مرور می‌سازد.
  - `N3` رویداد تکراری و هم‌زمان تنها یک بار اثر می‌کند.
  - `N4` خرابی موقت پردازش بدون ازدست‌رفتن رویداد دوباره تلاش شده می‌تواند.

### SEC-018-005 — Duplicate payment prevention / جلوگیری از پرداخت تکراری

**Baseline / سطح پایه:** High (approved / تأییدشده) — a repeated click or network retry can charge twice. / کلیک یا تلاش دوبارهٔ شبکه می‌تواند دو بار پول بگیرد.

#### English

- **Requirement:** One intended purchase, refund or withdrawal must have one stable operation ID and must not move money twice.
- **Applies when:** The project sends a payment, refund, withdrawal or balance change.
- **Audit:** Repeat local requests one after another, at the same moment and after an unknown provider answer. Check browser, app, server, queue and provider retries. Look for a new key made on every retry.
- **Project settings:** Operation covered, key owner and life, retry rule, and support steps for an unclear result.
- **Implementation:** Create the operation in the database before contacting the provider. Tie its unique key to the user, order, type, amount and currency. Use the provider's repeat protection with the same key. Protect the local record with a unique rule or lock. After an unknown answer, check the first operation before making another. Refuse the same key with changed details.
- **Tests:**
  - `P1` A retry returns the result of the first test operation.
  - `N1` Two equal requests at once create only one mock provider payment.
  - `N2` The same key with another amount, order or user is refused.
  - `N3` A lost provider answer does not cause a second payment.
  - `N4` A repeated queue message does not add credit or stock twice.

#### دری

- **نیازمندی:** هر خرید، بازپرداخت یا برداشت مورد نظر باید یک شناسهٔ ثابت عملیات داشته باشد و پول را دو بار جابه‌جا نکند.
- **زمان کاربرد:** زمانی که پروژه پرداخت، بازپرداخت، برداشت یا تغییر بیلانس می‌فرستد.
- **بررسی:** درخواست محلی را پشت سر هم، هم‌زمان و پس از پاسخ نامعلوم ارائه‌دهنده تکرار کنید. تلاش دوبارهٔ مرورگر، برنامه، سرور، صف و ارائه‌دهنده را ببینید. کلید جدید در هر تلاش را جستجو کنید.
- **تنظیمات پروژه:** عملیات تحت پوشش، مالک و عمر کلید، قانون تلاش دوباره، و مراحل پشتیبانی برای نتیجهٔ نامعلوم.
- **تطبیق:** پیش از تماس با ارائه‌دهنده، عملیات را در پایگاه داده بسازید. کلید یکتا را به کاربر، سفارش، نوع، مبلغ و ارز وصل کنید. محافظت تکرار ارائه‌دهنده را با همان کلید استفاده کنید. ثبت محلی را با قانون یکتا یا قفل محافظت کنید. پس از پاسخ نامعلوم، عملیات اول را پیش از ساخت دیگری بررسی کنید. همان کلید با جزئیات تغییریافته را رد کنید.
- **آزمایش‌ها:**
  - `P1` تلاش دوباره نتیجهٔ عملیات آزمایشی اول را برمی‌گرداند.
  - `N1` دو درخواست هم‌زمان یکسان تنها یک پرداخت mock می‌سازند.
  - `N2` همان کلید با مبلغ، سفارش یا کاربر دیگر رد می‌شود.
  - `N3` گم‌شدن پاسخ ارائه‌دهنده سبب پرداخت دوم نمی‌شود.
  - `N4` پیام تکراری صف اعتبار یا موجودی را دو بار تغییر نمی‌دهد.

### SEC-018-006 — Valid payment state changes / تغییر معتبر وضعیت پرداخت

**Baseline / سطح پایه:** High (approved / تأییدشده) — a wrong status can give value without payment. / وضعیت نادرست می‌تواند بدون پرداخت ارزش بدهد.

#### English

- **Requirement:** The server must allow only approved changes between payment states. Old events and direct edits must not move a payment to an invalid state.
- **Applies when:** The project stores a payment, subscription, refund or withdrawal status.
- **Audit:** Draw the states from the code and compare them with the approved list. Try reversed, skipped, repeated and simultaneous test events. Look for administrator pages or jobs that edit status directly.
- **Project settings:** States, allowed changes, who or what may cause each, actions linked to them, and manual correction process.
- **Implementation:** Put state changes in one shared server function. Check the current state inside a transaction. Keep a history that users and support staff cannot edit. Separate the provider's state from the delivery state. Add a correcting entry instead of changing old money records. Require approval and a reason for a manual correction.
- **Tests:**
  - `P1` A test payment follows its approved states and performs each linked action once.
  - `N1` A failed or refunded payment cannot become paid through an old event.
  - `N2` A skipped or unknown state is refused.
  - `N3` Two changes at once leave one valid state.
  - `N4` A support or administrator request cannot edit the state directly.

#### دری

- **نیازمندی:** سرور باید تنها تغییر تأییدشده میان وضعیت‌های پرداخت را اجازه دهد. رویداد قدیمی و ویرایش مستقیم نباید پرداخت را به وضعیت نامعتبر ببرد.
- **زمان کاربرد:** زمانی که پروژه وضعیت پرداخت، اشتراک، بازپرداخت یا برداشت را ذخیره می‌کند.
- **بررسی:** وضعیت‌ها را از کد بیرون بکشید و با فهرست تأییدشده مقایسه کنید. رویداد آزمایشی معکوس، حذف‌شده، تکراری و هم‌زمان را امتحان کنید. صفحهٔ مدیر یا کاری را که مستقیم وضعیت را ویرایش می‌کند جستجو کنید.
- **تنظیمات پروژه:** وضعیت، تغییر مجاز، عامل هر تغییر، عمل وابسته، و روند اصلاح دستی.
- **تطبیق:** تغییر وضعیت را در یک تابع مشترک سرور بگذارید. وضعیت فعلی را داخل transaction بررسی کنید. تاریخچه‌ای نگه دارید که کاربر و پشتیبانی ویرایش کرده نتواند. وضعیت ارائه‌دهنده را از وضعیت تحویل جدا کنید. به‌جای تغییر ثبت پولی قدیمی، ثبت اصلاحی بیفزایید. برای اصلاح دستی تأیید و دلیل بخواهید.
- **آزمایش‌ها:**
  - `P1` پرداخت آزمایشی وضعیت‌های تأییدشده را دنبال و هر عمل وابسته را یک بار انجام می‌دهد.
  - `N1` پرداخت ناکام یا بازپرداخت‌شده با رویداد قدیمی پرداخت‌شده نمی‌شود.
  - `N2` وضعیت حذف‌شده یا ناشناخته رد می‌شود.
  - `N3` دو تغییر هم‌زمان یک وضعیت معتبر باقی می‌گذارند.
  - `N4` درخواست پشتیبانی یا مدیر وضعیت را مستقیم ویرایش کرده نمی‌تواند.

### SEC-018-007 — Refund and withdrawal authorization / صلاحیت بازپرداخت و برداشت

**Baseline / سطح پایه:** Critical (approved / تأییدشده) — misuse moves money out directly. / سوءاستفاده مستقیماً پول را خارج می‌کند.

#### English

- **Requirement:** Every refund, withdrawal and other outgoing payment must check permission, ownership, available amount and destination, and follow approved limits and approval steps.
- **Applies when:** The project can return, withdraw or send money or value.
- **Audit:** List every route, support tool, job and provider dashboard role that can move money. Check total earlier refunds, changed bank details, high amounts and one person who can both request and approve.
- **Project settings:** Roles, limits, second-person amount, destination checks, waiting time, daily total, and emergency stop.
- **Implementation:** Keep requesting, approving and changing a destination as separate permissions where approved. Ask for fresh identity proof as in SEC-002-008. Return money to the original method where possible. Reserve the amount before sending and count all earlier and pending refunds. Tie approval to amount, currency and destination, and cancel it when they change. Alert on unusual activity. The agent never performs the live action.
- **Tests:**
  - `P1` An approved test refund goes once to the correct mock destination.
  - `N1` The access test refuses users and staff without the exact permission.
  - `N2` An amount above the available or refundable total is refused, including in two requests at once.
  - `N3` A changed amount, currency or destination cancels the earlier approval.
  - `N4` The requester cannot provide the required second approval.
  - `N5` A request above an approved daily or single limit is stopped.

#### دری

- **نیازمندی:** هر بازپرداخت، برداشت و پرداخت خروجی دیگر باید صلاحیت، مالکیت، مبلغ موجود و مقصد را بررسی و حد و مراحل تأییدشده را رعایت کند.
- **زمان کاربرد:** زمانی که پروژه پول یا ارزش را برگردانده، برداشت یا ارسال کرده می‌تواند.
- **بررسی:** هر مسیر، ابزار پشتیبانی، کار و نقش صفحهٔ ارائه‌دهنده را که پول انتقال داده می‌تواند فهرست کنید. مجموع بازپرداخت قبلی، تغییر معلومات بانکی، مبلغ بالا و شخصی را که هم درخواست و هم تأیید کرده می‌تواند ببینید.
- **تنظیمات پروژه:** نقش، حد، مبلغ نیازمند شخص دوم، بررسی مقصد، مدت انتظار، مجموع روزانه، و توقف اضطراری.
- **تطبیق:** در صورت تأیید، درخواست، تأیید و تغییر مقصد را صلاحیت‌های جدا بسازید. مانند SEC-002-008 اثبات تازهٔ هویت بخواهید. در صورت امکان پول را به روش اصلی برگردانید. پیش از ارسال مبلغ را نگه دارید و همهٔ بازپرداخت‌های قبلی و در انتظار را بشمارید. تأیید را به مبلغ، ارز و مقصد وصل و با تغییر آن باطل کنید. برای فعالیت غیرعادی هشدار بدهید. ایجنت هرگز عمل زنده را انجام نمی‌دهد.
- **آزمایش‌ها:**
  - `P1` بازپرداخت آزمایشی تأییدشده یک بار به مقصد mock درست می‌رود.
  - `N1` در آزمایش دسترسی، کاربر و کارمند بدون صلاحیت دقیق رد می‌شوند.
  - `N2` مبلغ بیشتر از موجودی یا مقدار قابل بازپرداخت، حتی در دو درخواست هم‌زمان، رد می‌شود.
  - `N3` تغییر مبلغ، ارز یا مقصد تأیید قبلی را باطل می‌کند.
  - `N4` درخواست‌کننده تأیید دوم لازم را داده نمی‌تواند.
  - `N5` درخواست بیشتر از حد روزانه یا یک‌بارهٔ تأییدشده متوقف می‌شود.

### SEC-018-008 — Payment ownership checks / بررسی مالکیت پرداخت

**Baseline / سطح پایه:** High (approved / تأییدشده) — changing an ID could reveal or use another person's payment. / تغییر شناسه می‌تواند پرداخت شخص دیگر را آشکار یا استفاده کند.

#### English

- **Requirement:** The server must apply SEC-003-003 to every payment, invoice, receipt, subscription, saved method and balance.
- **Applies when:** The project links payments to users or customers.
- **Audit:** Run the access test on viewing, listing, paying, cancelling, exporting and changing a saved method. Include receipt files, provider return addresses and support search.
- **Project settings:** Who may view or manage each payment item, company account rules, and receipt sharing.
- **Implementation:** Store the owner when the operation begins. Get the provider reference from the project's own record instead of trusting an ID from the client. Check both the order and payment owner before linking them. Show only needed payment details. Use an expiring private link for a receipt where approved, and never expose the provider's internal response.
- **Tests:**
  - `P1` The owner sees and uses their own test payment item.
  - `N1` The access test refuses another user, another customer and a signed-out visitor.
  - `N2` A user cannot attach another person's payment or saved method to an order.
  - `N3` A changed provider customer or payment reference has no effect.

#### دری

- **نیازمندی:** سرور باید SEC-003-003 را برای هر پرداخت، فاکتور، رسید، اشتراک، روش ذخیره‌شده و بیلانس تطبیق کند.
- **زمان کاربرد:** زمانی که پروژه پرداخت را به کاربر یا مشتری وصل می‌کند.
- **بررسی:** آزمایش دسترسی را برای دیدن، فهرست، پرداخت، لغو، خروجی و تغییر روش ذخیره‌شده اجرا کنید. فایل رسید، آدرس برگشت ارائه‌دهنده و جستجوی پشتیبانی را شامل کنید.
- **تنظیمات پروژه:** شخص مجاز برای دیدن یا مدیریت هر مورد، قانون حساب شرکت، و اشتراک رسید.
- **تطبیق:** مالک را در آغاز عملیات ذخیره کنید. مرجع ارائه‌دهنده را از ثبت خود پروژه بگیرید و به شناسهٔ برنامهٔ کاربر اعتماد نکنید. پیش از وصل‌کردن، مالک سفارش و پرداخت را بررسی کنید. تنها جزئیات لازم پرداخت را نشان دهید. در صورت تأیید برای رسید لینک خصوصی دارای انقضا استفاده کنید و پاسخ داخلی ارائه‌دهنده را آشکار نکنید.
- **آزمایش‌ها:**
  - `P1` مالک مورد پرداخت آزمایشی خود را می‌بیند و استفاده می‌کند.
  - `N1` در آزمایش دسترسی، کاربر دیگر، مشتری دیگر و بازدیدکنندهٔ واردنشده رد می‌شوند.
  - `N2` کاربر نمی‌تواند پرداخت یا روش ذخیره‌شدهٔ شخص دیگر را به سفارش وصل کند.
  - `N3` مرجع تغییریافتهٔ مشتری یا پرداخت ارائه‌دهنده اثری ندارد.

### SEC-018-009 — Reconciliation with provider records / تطبیق حساب با ثبت ارائه‌دهنده

**Baseline / سطح پایه:** High (approved / تأییدشده) — small differences can reveal fraud or lost payments. / تفاوت کوچک می‌تواند تقلب یا پرداخت گم‌شده را نشان دهد.

#### English

- **Requirement:** The project must compare its payment records with the provider at the approved interval and give every difference to a named person.
- **Applies when:** The project keeps payment records or gives value after payment.
- **Audit:** Check the last comparison, missing days and unresolved items. Compare payments, refunds, fees, disputes, withdrawals, currency and delivered value. Look for automatic corrections with no record.
- **Project settings:** Interval, provider data source, permitted time difference, amount rules, reviewer, and target time.
- **Implementation:** Import provider records through an approved protected method. Match by provider ID and the project's operation ID, not only amount or date. Keep original data unchanged. Report missing, extra, repeated and different items. Repeat the job without creating duplicate results. Use a reviewed correction instead of editing history, and alert when the comparison does not run.
- **Tests:**
  - `P1` Matching synthetic records complete with no difference.
  - `N1` A missing, extra, repeated or changed payment is reported.
  - `N2` A difference in currency, refund or delivered value is reported.
  - `N3` Running the comparison twice does not create a second correction.
  - `N4` A failed or missed comparison creates an alert.

#### دری

- **نیازمندی:** پروژه باید ثبت پرداخت خود را در فاصلهٔ تأییدشده با ارائه‌دهنده مقایسه و هر تفاوت را به شخص مشخص بدهد.
- **زمان کاربرد:** زمانی که پروژه ثبت پرداخت دارد یا پس از پرداخت ارزش می‌دهد.
- **بررسی:** آخرین مقایسه، روز ناموجود و مورد حل‌نشده را ببینید. پرداخت، بازپرداخت، فیس، اعتراض، برداشت، ارز و ارزش ارائه‌شده را مقایسه کنید. اصلاح خودکار بدون ثبت را جستجو کنید.
- **تنظیمات پروژه:** فاصله، منبع معلومات ارائه‌دهنده، تفاوت زمانی مجاز، قانون مبلغ، مرورکننده، و زمان هدف.
- **تطبیق:** ثبت ارائه‌دهنده را با روش محافظت‌شدهٔ تأییدشده وارد کنید. با شناسهٔ ارائه‌دهنده و عملیات پروژه مطابقت دهید، نه تنها مبلغ یا تاریخ. معلومات اصلی را بدون تغییر نگه دارید. مورد ناموجود، اضافی، تکراری و متفاوت را گزارش دهید. تکرار کار نباید نتیجهٔ دوم بسازد. به‌جای تغییر تاریخچه اصلاح مرورشده بیفزایید و هنگام اجرا نشدن مقایسه هشدار بدهید.
- **آزمایش‌ها:**
  - `P1` ثبت‌های ساختگی یکسان بدون تفاوت تکمیل می‌شوند.
  - `N1` پرداخت ناموجود، اضافی، تکراری یا تغییریافته گزارش می‌شود.
  - `N2` تفاوت ارز، بازپرداخت یا ارزش ارائه‌شده گزارش می‌شود.
  - `N3` اجرای دوبارهٔ مقایسه اصلاح دوم نمی‌سازد.
  - `N4` مقایسهٔ ناکام یا اجرا‌نشده هشدار می‌سازد.

### SEC-018-010 — Payment data in logs and support tools / معلومات پرداخت در لاگ و ابزار پشتیبانی

**Baseline / سطح پایه:** High (approved / تأییدشده) — support tools can spread payment data to many people. / ابزار پشتیبانی می‌تواند معلومات پرداخت را به اشخاص زیادی پخش کند.

#### English

- **Requirement:** Logs, emails, exports and support tools must show only approved payment details to people who need them. Full card data and security codes are never allowed.
- **Applies when:** The project has payment logs, receipts, reports or support staff.
- **Audit:** Check raw provider responses, error reports, analytics, screenshots, exports and support search with synthetic values. Look for full bank details, access tokens and private notes.
- **Project settings:** Visible fields for each role, support purpose, export rules, retention, and rule for customers who send card data by mistake.
- **Implementation:** Follow SEC-016-003 and choose fields by name. Show a short provider reference and only the approved last digits. Hide provider tokens and bank data. Record each view or export of sensitive payment details. Give staff a safe way to remove card data sent in a message, without copying it again.
- **Tests:**
  - `P1` Approved support staff can find a test payment by its safe reference.
  - `N1` Full test card data, security code and provider token are missing from logs, tools, messages and exports.
  - `N2` The access test refuses staff without the payment support role.
  - `N3` A provider error does not place its full private response in a report.

#### دری

- **نیازمندی:** لاگ، ایمیل، خروجی و ابزار پشتیبانی باید تنها جزئیات تأییدشدهٔ پرداخت را به شخص نیازمند نشان دهد. معلومات کامل کارت و کد امنیتی هرگز مجاز نیست.
- **زمان کاربرد:** زمانی که پروژه لاگ پرداخت، رسید، گزارش یا کارمند پشتیبانی دارد.
- **بررسی:** پاسخ خام ارائه‌دهنده، گزارش خطا، تحلیل، screenshot، خروجی و جستجوی پشتیبانی را با مقدار ساختگی ببینید. معلومات کامل بانک، توکن دسترسی و یادداشت خصوصی را جستجو کنید.
- **تنظیمات پروژه:** فیلد قابل دید هر نقش، هدف پشتیبانی، قانون خروجی، مدت نگهداری، و قانون مشتری که اشتباهاً معلومات کارت می‌فرستد.
- **تطبیق:** SEC-016-003 را رعایت و فیلد را با نام انتخاب کنید. مرجع کوتاه ارائه‌دهنده و تنها رقم‌های آخر تأییدشده را نشان دهید. توکن ارائه‌دهنده و معلومات بانک را پنهان کنید. هر دیدن یا خروجی جزئیات حساس پرداخت را ثبت کنید. به کارمند راه مصون حذف کارت فرستاده‌شده در پیام را بدون کاپی دوباره بدهید.
- **آزمایش‌ها:**
  - `P1` پشتیبانی تأییدشده پرداخت آزمایشی را با مرجع مصون پیدا می‌کند.
  - `N1` معلومات کامل کارت آزمایشی، کد امنیتی و توکن ارائه‌دهنده در لاگ، ابزار، پیام و خروجی نیست.
  - `N2` در آزمایش دسترسی، کارمند بدون نقش پشتیبانی پرداخت رد می‌شود.
  - `N3` خطای ارائه‌دهنده پاسخ کامل خصوصی آن را در گزارش نمی‌گذارد.

### SEC-018-011 — Separate test and live payments / جداسازی پرداخت آزمایشی و واقعی

**Baseline / سطح پایه:** High (approved / تأییدشده) — a mixed setting can move real money or give free products. / تنظیم مخلوط می‌تواند پول واقعی انتقال یا محصول رایگان بدهد.

#### English

- **Requirement:** Test and live payments must use separate keys, accounts, callback secrets, records and settings. Test payments must never give live value.
- **Applies when:** The project uses a payment provider's test and live modes.
- **Audit:** Compare references, not key values, across environments. Look for a default live mode, test events accepted by production, shared callback addresses without mode checks and tests that contact a live service.
- **Project settings:** Accounts and modes, permitted environments, person who turns on live mode, and test data rule.
- **Implementation:** Require an exact mode when the service starts. Stop if the key type, provider address, callback secret and environment do not match. Store the mode with every payment and callback. Prevent normal tests from reaching the live provider. Show clearly when an administrator page is in test mode. Turning on live payments needs separate deployment approval.
- **Tests:**
  - `P1` The test environment completes a mock or provider test payment.
  - `N1` A test key, card or callback is refused by a local production configuration.
  - `N2` A live-key marker is refused by the test configuration without contacting the provider.
  - `N3` A test payment cannot deliver a live product or balance.
  - `N4` A missing or mixed mode stops the service.

#### دری

- **نیازمندی:** پرداخت آزمایشی و واقعی باید کلید، حساب، راز callback، ثبت و تنظیم جدا داشته باشد. پرداخت آزمایشی هرگز نباید ارزش واقعی بدهد.
- **زمان کاربرد:** زمانی که پروژه حالت آزمایشی و زندهٔ ارائه‌دهندهٔ پرداخت دارد.
- **بررسی:** مرجع‌ها را میان محیط‌ها مقایسه کنید، نه مقدار کلید را. حالت زندهٔ پیش‌فرض، رویداد آزمایشی پذیرفته‌شده در محیط اصلی، آدرس callback مشترک بدون بررسی حالت و آزمایش متصل به خدمت زنده را جستجو کنید.
- **تنظیمات پروژه:** حساب و حالت، محیط مجاز، شخص فعال‌کنندهٔ حالت زنده، و قانون معلومات آزمایشی.
- **تطبیق:** هنگام آغاز خدمت حالت دقیق را بخواهید. اگر نوع کلید، آدرس ارائه‌دهنده، راز callback و محیط مطابقت ندارند، متوقف شوید. حالت را با هر پرداخت و callback ذخیره کنید. از رسیدن آزمایش عادی به ارائه‌دهندهٔ زنده جلوگیری کنید. حالت آزمایشی صفحهٔ مدیر را روشن نشان دهید. فعال‌کردن پرداخت زنده به تأیید جداگانهٔ استقرار نیاز دارد.
- **آزمایش‌ها:**
  - `P1` محیط آزمایشی پرداخت mock یا آزمایشی ارائه‌دهنده را تکمیل می‌کند.
  - `N1` تنظیمات محلی محیط اصلی کلید، کارت یا callback آزمایشی را رد می‌کند.
  - `N2` تنظیمات آزمایشی نشانهٔ کلید زنده را بدون تماس با ارائه‌دهنده رد می‌کند.
  - `N3` پرداخت آزمایشی محصول یا بیلانس واقعی نمی‌دهد.
  - `N4` حالت ناموجود یا مخلوط خدمت را متوقف می‌کند.
