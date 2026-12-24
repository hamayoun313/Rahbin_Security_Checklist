# SEC-005 — API Security / امنیت API

**Version / نسخه:** 0.9.6-draft · **Status / وضعیت:** approved, baselines approved / تأییدشده، سطوح پایه تأییدشده

## Overview / معرفی

### English

**Purpose.** Make every API accept only allowed requests, return only needed data and stay safe when it talks to other systems.

**Applies to** any public, private, mobile, partner or internal API, whatever its protocol: REST, GraphQL, RPC, WebSocket, webhooks and queues. Mark a control `not_applicable`, with evidence, when the project has no such function.

**Rules for every control**

- An internal or undocumented API needs the same protection as a public one, unless an approved decision says otherwise.
- Use the [access test](../guides/test-patterns.md) for routes with private data or actions.
- Permission rules belong to [SEC-003](SEC-003-authorization.md), token rules to [SEC-004](SEC-004-sessions.md) and request limits to [SEC-001](SEC-001-rate-limiting.md). Link to them; do not create a second set.
- Test with local mock services. Never contact a partner or outside address without permission.

**Exceptions.** Turning off a protection whose baseline is Critical needs the [two-person exception](../workflows/finding-approval.md).

**Reporting.** Follow [Security audit](../workflows/security-audit.md) and [Severity scoring](../guides/severity-scoring.md). Sources are in the [source map](../references/source-map.md).

### دری

**هدف.** اطمینان از اینکه هر API تنها درخواست مجاز را می‌پذیرد، تنها معلومات لازم را برمی‌گرداند و هنگام ارتباط با سیستم‌های دیگر مصون می‌ماند.

**کاربرد** برای هر API عمومی، خصوصی، موبایل، شریک یا داخلی با هر پروتوکول: REST، GraphQL، RPC، WebSocket، webhook و صف. اگر پروژه چنین وظیفه‌ای ندارد، کنترول را با شواهد `not_applicable` ثبت کنید.

**قوانین برای همهٔ کنترول‌ها**

- API داخلی یا ثبت‌نشده همان محافظت API عمومی را نیاز دارد، مگر اینکه تصمیم تأییدشده چیز دیگری بگوید.
- برای مسیرهای دارای معلومات یا عمل خصوصی از [آزمایش دسترسی](../guides/test-patterns.md) استفاده کنید.
- قوانین صلاحیت مربوط به [SEC-003](SEC-003-authorization.md)، توکن مربوط به [SEC-004](SEC-004-sessions.md) و محدودیت درخواست مربوط به [SEC-001](SEC-001-rate-limiting.md) است. به آن‌ها لینک بدهید و قانون دوم نسازید.
- با خدمات mock محلی آزمایش کنید. بدون اجازه با شریک یا آدرس بیرونی تماس نگیرید.

**استثناها.** غیرفعال‌کردن محافظتی که سطح پایهٔ آن Critical است به [استثنای دو نفره](../workflows/finding-approval.md) نیاز دارد.

**گزارش.** [بررسی امنیتی](../workflows/security-audit.md) و [نمره‌دهی شدت خطر](../guides/severity-scoring.md) را رعایت کنید. منابع در [نقشهٔ منابع](../references/source-map.md) هستند.

## Controls / کنترول‌ها

### SEC-005-001 — Complete API inventory / فهرست کامل API

**Baseline / سطح پایه:** Medium (approved / تأییدشده) — a forgotten API cannot be protected or removed. / API فراموش‌شده را نمی‌توان محافظت یا حذف کرد.

#### English

- **Requirement:** The project must keep a current list of its APIs with their owner, users, data, authentication and version.
- **Applies when:** The project offers or uses any API.
- **Audit:** Build a list from the code, routing settings, gateway, API description and client apps, then compare it with the project's own list. Report anything found in only one place. Reuse this list for the report's inputs.
- **Project settings:** Where the list is kept, who owns it, and how a new or removed route updates it.

#### دری

- **نیازمندی:** پروژه باید فهرست به‌روز APIهای خود را با مالک، استفاده‌کننده، معلومات، احراز هویت و نسخه نگه دارد.
- **زمان کاربرد:** زمانی که پروژه API ارائه یا استفاده می‌کند.
- **بررسی:** فهرستی از کد، تنظیمات مسیر، gateway، شرح API و برنامه‌های کاربر بسازید و با فهرست خود پروژه مقایسه کنید. هر چیزی را که تنها در یک محل پیدا شود گزارش دهید. از این فهرست برای ورودی‌های گزارش استفاده کنید.
- **تنظیمات پروژه:** محل نگهداری فهرست، مالک آن، و روش به‌روزرسانی هنگام افزودن یا حذف مسیر.

### SEC-005-002 — Authentication and authorization on every route / احراز هویت و صلاحیت در هر مسیر

**Baseline / سطح پایه:** Critical (approved / تأییدشده) — one forgotten route bypasses all other checks. / یک مسیر فراموش‌شده همهٔ بررسی‌ها را دور می‌زند.

#### English

- **Requirement:** Every route must require authentication and the right permission, unless it is on an approved list of public routes.
- **Applies when:** The project has an API with any private data or action.
- **Audit:** List each route with its authentication and permission check. Compare HTTP methods, versions, GraphQL fields, RPC methods, real-time events and trailing or differently written addresses. Check routes that go around the gateway.
- **Project settings:** Approved public routes, authentication method for each kind of client, and refusal messages.
- **Implementation:** Require authentication by default for the whole API and mark public routes one by one. Apply SEC-003 inside the service, not only at the gateway. For GraphQL and batches, check every operation and field that needs it. Add an automated test that lists all routes and fails when one has no rule.
- **Tests:**
  - `P1` Each route works for its approved client.
  - `N1` Every route that is not public refuses a request without valid authentication.
  - `N2` The access test refuses the wrong user on private routes.
  - `N3` Another method, version or way of writing the address does not avoid the check.
  - `N4` A new route without a rule fails the automated test.

#### دری

- **نیازمندی:** هر مسیر باید احراز هویت و صلاحیت درست بخواهد، مگر اینکه در فهرست تأییدشدهٔ مسیرهای عمومی باشد.
- **زمان کاربرد:** زمانی که پروژه API با معلومات یا عمل خصوصی دارد.
- **بررسی:** هر مسیر را با بررسی احراز هویت و صلاحیت آن فهرست کنید. روش‌های HTTP، نسخه‌ها، فیلدهای GraphQL، روش‌های RPC، رویدادهای زنده و شکل‌های مختلف نوشتن آدرس را مقایسه کنید. مسیرهایی را که از کنار gateway می‌گذرند بررسی کنید.
- **تنظیمات پروژه:** مسیرهای عمومی تأییدشده، روش احراز هویت برای هر نوع برنامه، و پیام رد.
- **تطبیق:** احراز هویت را برای تمام API پیش‌فرض کنید و مسیرهای عمومی را یکی‌یکی مشخص کنید. SEC-003 را در داخل خدمت تطبیق کنید، نه تنها در gateway. در GraphQL و گروه‌ها، هر عملیات و فیلد لازم را بررسی کنید. آزمایش خودکاری بسازید که همهٔ مسیرها را فهرست کند و در نبود قانون ناکام شود.
- **آزمایش‌ها:**
  - `P1` هر مسیر برای برنامهٔ تأییدشدهٔ خود کار می‌کند.
  - `N1` هر مسیر غیرعمومی درخواست بدون احراز هویت معتبر را رد می‌کند.
  - `N2` در آزمایش دسترسی، کاربر نادرست در مسیرهای خصوصی رد می‌شود.
  - `N3` روش، نسخه یا شکل دیگر آدرس بررسی را دور نمی‌زند.
  - `N4` مسیر جدید بدون قانون در آزمایش خودکار ناکام می‌شود.

### SEC-005-003 — Request schema and allowed fields / ساختار درخواست و فیلدهای مجاز

**Baseline / سطح پایه:** High (approved / تأییدشده) — unexpected input can change protected data or break later steps. / ورودی غیرمنتظره می‌تواند معلومات محافظت‌شده را تغییر دهد یا مراحل بعدی را خراب کند.

#### English

- **Requirement:** The server must check every request against a defined structure: allowed fields, types, sizes, formats and content type.
- **Applies when:** The API accepts any body, parameter, header or message.
- **Audit:** Compare the API description with what the code really accepts. Look for whole requests copied into records, unchecked parameters, unlimited lists and different handling of repeated fields.
- **Project settings:** Structure for each operation, handling of unknown fields, and maximum sizes from SEC-001-007.
- **Implementation:** Check the request before business code uses it, with one definition shared by code, tests and documentation where possible. Name the accepted fields and follow SEC-003-004 for protected ones. Refuse the wrong content type, invalid types, out-of-range values and unclear duplicates. Return a clear error without internal details.
- **Tests:**
  - `P1` A valid request is accepted.
  - `N1` Missing, wrongly typed, oversized and out-of-range values are refused.
  - `N2` An unknown or protected field is handled as approved and never stored.
  - `N3` A repeated field or wrong content type cannot avoid the check.

#### دری

- **نیازمندی:** سرور باید هر درخواست را با ساختار تعریف‌شده بررسی کند: فیلدهای مجاز، نوع، اندازه، شکل و نوع محتوا.
- **زمان کاربرد:** زمانی که API بدنه، پارامتر، header یا پیام می‌پذیرد.
- **بررسی:** شرح API را با آنچه کد واقعاً می‌پذیرد مقایسه کنید. کاپی‌کردن تمام درخواست در ثبت، پارامتر بررسی‌نشده، فهرست نامحدود و رفتار متفاوت با فیلد تکراری را جستجو کنید.
- **تنظیمات پروژه:** ساختار هر عملیات، رفتار با فیلد ناشناخته، و حداکثر اندازه از SEC-001-007.
- **تطبیق:** درخواست را پیش از استفادهٔ کد کاری بررسی کنید و تا حد امکان یک تعریف مشترک برای کد، آزمایش و مستندات داشته باشید. فیلدهای پذیرفته‌شده را با نام مشخص کنید و برای فیلدهای محافظت‌شده SEC-003-004 را رعایت کنید. نوع محتوای نادرست، نوع نامعتبر، مقدار خارج از حد و تکرار مبهم را رد کنید. خطای روشن بدون جزئیات داخلی بدهید.
- **آزمایش‌ها:**
  - `P1` درخواست معتبر پذیرفته می‌شود.
  - `N1` مقدار ناموجود، با نوع نادرست، بیش از اندازه و خارج از حد رد می‌شود.
  - `N2` با فیلد ناشناخته یا محافظت‌شده مطابق تصمیم رفتار می‌شود و هرگز ذخیره نمی‌شود.
  - `N3` فیلد تکراری یا نوع محتوای نادرست بررسی را دور نمی‌زند.

### SEC-005-004 — Minimum data in responses / حداقل معلومات در پاسخ

**Baseline / سطح پایه:** High (approved / تأییدشده) — extra data leaks even when the interface hides it. / معلومات اضافی حتی اگر در رابط پنهان باشد افشا می‌شود.

#### English

- **Requirement:** Each response must contain only the data that the client needs and the user may see.
- **Applies when:** The API returns user, customer, business or internal data.
- **Audit:** Read raw responses with synthetic accounts, not only the screen. Compare fields with the client's use. Check lists, nested items, counts, headers, real-time messages and errors.
- **Project settings:** Fields for each client and role, fields that must be hidden or shortened, and caching rules.
- **Implementation:** Build each response from a named list of fields. Do not return database records directly, and do not rely on the client to hide data. Limit nested data. Mark private responses so that shared caches do not store them.
- **Tests:**
  - `P1` The client receives everything it needs.
  - `N1` Internal, secret and unneeded personal fields are missing from raw responses.
  - `N2` A newly added database field does not appear in a response automatically.
  - `N3` Asking for nested or optional data does not reveal forbidden fields.
  - `N4` A shared cache does not give one user's private response to another.

#### دری

- **نیازمندی:** هر پاسخ باید تنها معلوماتی را داشته باشد که برنامه نیاز دارد و کاربر اجازهٔ دیدن آن را دارد.
- **زمان کاربرد:** زمانی که API معلومات کاربر، مشتری، کاری یا داخلی برمی‌گرداند.
- **بررسی:** پاسخ خام را با حساب‌های ساختگی بخوانید، نه تنها صفحه را. فیلدها را با نیاز برنامه مقایسه کنید. فهرست، موارد تودرتو، شمارش، header، پیام زنده و خطا را ببینید.
- **تنظیمات پروژه:** فیلدهای هر برنامه و نقش، فیلدهایی که باید پنهان یا کوتاه شوند، و قوانین cache.
- **تطبیق:** هر پاسخ را از فهرست نام‌دار فیلدها بسازید. ثبت پایگاه داده را مستقیم برنگردانید و برای پنهان‌کردن به برنامهٔ کاربر تکیه نکنید. معلومات تودرتو را محدود کنید. پاسخ خصوصی را طوری علامت بزنید که cache مشترک آن را ذخیره نکند.
- **آزمایش‌ها:**
  - `P1` برنامه همهٔ معلومات لازم خود را دریافت می‌کند.
  - `N1` فیلدهای داخلی، محرم و شخصی غیرضروری در پاسخ خام نیستند.
  - `N2` فیلد تازه‌افزوده در پایگاه داده خودکار در پاسخ ظاهر نمی‌شود.
  - `N3` درخواست معلومات تودرتو یا اختیاری فیلد ممنوع را آشکار نمی‌کند.
  - `N4` cache مشترک پاسخ خصوصی یک کاربر را به دیگری نمی‌دهد.

### SEC-005-005 — Safe error responses / پاسخ خطای مصون

**Baseline / سطح پایه:** Medium (approved / تأییدشده) — error details help an attacker but rarely cause harm alone. / جزئیات خطا به مهاجم کمک می‌کند، اما به‌تنهایی کمتر زیان می‌رساند.

#### English

- **Requirement:** Errors must be consistent and useful without revealing code, queries, paths, secrets, versions or another user's data.
- **Applies when:** The project has an API.
- **Audit:** Cause safe local errors: invalid input, missing item, refused access, timeout and an unexpected failure. Read the full response. Check that production settings turn detailed errors off and that a failed check never allows the action.
- **Project settings:** Error format, reference number shown to users, and who can read detailed records.

#### دری

- **نیازمندی:** خطا باید یکسان و مفید باشد و کد، پرس‌وجو، مسیر، راز، نسخه یا معلومات کاربر دیگر را آشکار نکند.
- **زمان کاربرد:** زمانی که پروژه API دارد.
- **بررسی:** خطاهای محلی مصون ایجاد کنید: ورودی نامعتبر، مورد ناموجود، دسترسی ردشده، پایان مهلت و خرابی غیرمنتظره. تمام پاسخ را بخوانید. ببینید که تنظیمات محیط اصلی خطای مفصل را خاموش می‌کند و ناکامی یک بررسی هرگز عمل را اجازه نمی‌دهد.
- **تنظیمات پروژه:** شکل خطا، شمارهٔ مرجع برای کاربر، و اشخاص مجاز برای خواندن ثبت مفصل.

### SEC-005-006 — Pagination, batching and query limits / محدودیت صفحه‌بندی، گروه و جستجو

**Baseline / سطح پایه:** High (approved / تأییدشده) — one small request can cause a very large amount of work. / یک درخواست کوچک می‌تواند کار بسیار زیادی ایجاد کند.

#### English

- **Requirement:** The server must limit page size, batch size, query depth and cost, and the number of results. The limits come from SEC-001-007.
- **Applies when:** The API returns lists or supports search, filters, batches, GraphQL or included related data.
- **Audit:** Find each list and query option. Try the approved maximum and one above it. Look for lists without a limit, filters on slow fields, and GraphQL aliases or batches that multiply work.
- **Project settings:** Maximum page and batch size, query depth or cost, allowed filters and sorting, and time limits.
- **Implementation:** Set a default and a maximum on the server. Accept only listed filters and sorting fields. Count every item in a batch and every repeated GraphQL field. Calculate the cost before running the query and stop it at the time limit. Protect page markers from being changed to reach other data.
- **Tests:**
  - `P1` Normal pages, filters and batches work within the limits.
  - `N1` A request above the maximum is refused or reduced as approved.
  - `N2` Deep, repeated or aliased queries cannot exceed the approved cost.
  - `N3` An unlisted filter or sorting field is refused.
  - `N4` A changed page marker does not reveal another user's data.

#### دری

- **نیازمندی:** سرور باید اندازهٔ صفحه و گروه، عمق و هزینهٔ جستجو و تعداد نتایج را محدود کند. حدها از SEC-001-007 گرفته می‌شوند.
- **زمان کاربرد:** زمانی که API فهرست برمی‌گرداند یا جستجو، فیلتر، گروه، GraphQL یا معلومات مرتبط را پشتیبانی می‌کند.
- **بررسی:** هر فهرست و گزینهٔ جستجو را پیدا کنید. حداکثر تأییدشده و یک واحد بیشتر را امتحان کنید. فهرست بدون حد، فیلتر روی فیلد کند، و alias یا گروه GraphQL را که کار را چند برابر می‌کند جستجو کنید.
- **تنظیمات پروژه:** حداکثر اندازهٔ صفحه و گروه، عمق یا هزینهٔ جستجو، فیلتر و ترتیب مجاز، و مهلت زمانی.
- **تطبیق:** مقدار پیش‌فرض و حداکثر را در سرور تعیین کنید. تنها فیلتر و ترتیب فهرست‌شده را بپذیرید. هر مورد گروه و هر فیلد تکراری GraphQL را بشمارید. هزینه را پیش از اجرا محاسبه و کار را در پایان مهلت متوقف کنید. نشانهٔ صفحه را از تغییر برای رسیدن به معلومات دیگر محافظت کنید.
- **آزمایش‌ها:**
  - `P1` صفحه، فیلتر و گروه عادی در داخل حد کار می‌کند.
  - `N1` درخواست بیشتر از حداکثر، مطابق تصمیم رد یا کم می‌شود.
  - `N2` جستجوی عمیق، تکراری یا دارای alias از هزینهٔ تأییدشده نمی‌گذرد.
  - `N3` فیلتر یا ترتیب فهرست‌نشده رد می‌شود.
  - `N4` نشانهٔ صفحهٔ تغییریافته معلومات کاربر دیگر را آشکار نمی‌کند.

### SEC-005-007 — Outbound requests and SSRF prevention / درخواست‌های خروجی و جلوگیری از SSRF

**Baseline / سطح پایه:** High (approved / تأییدشده) — the server could be made to reach private systems. / سرور ممکن است وادار شود به سیستم‌های خصوصی دسترسی پیدا کند.

#### English

- **Requirement:** When outside input affects an address the server contacts, the server must allow only approved destinations and must never reach internal, local or cloud metadata addresses.
- **Applies when:** The server fetches links, images, webhooks, feeds, imports or documents, or calls an address that a user can influence.
- **Audit:** Find every outgoing request and trace where its address comes from. Include redirects, document converters, image tools, link previews and proxy settings.
- **Project settings:** Allowed destinations and ports, redirect policy, size and time limits, and an approved outgoing proxy if used.
- **Implementation:** Prefer a list of allowed hosts chosen by an ID rather than a free address. If users must supply addresses, allow only needed protocols and ports, resolve the name, refuse every private or reserved address, and connect to the address that was checked. Repeat the check for each redirect. Do not forward the user's credentials or return the raw reply. Block internal destinations at the network level as well where possible.
- **Tests:**
  - `P1` A request to an approved local mock destination works.
  - `N1` Local, private, reserved and metadata addresses are refused in every written form, including IPv6.
  - `N2` A redirect to a forbidden address is refused.
  - `N3` A name that changes to a private address after the check is refused.
  - `N4` Unapproved protocols and ports are refused, and size and time limits apply.

#### دری

- **نیازمندی:** وقتی ورودی بیرونی بر آدرس مورد تماس سرور اثر دارد، سرور باید تنها مقصدهای تأییدشده را اجازه دهد و هرگز به آدرس داخلی، محلی یا metadata ابری نرسد.
- **زمان کاربرد:** زمانی که سرور لینک، تصویر، webhook، feed، معلومات واردشده یا سند را می‌گیرد، یا با آدرسی تماس می‌گیرد که کاربر بر آن اثر دارد.
- **بررسی:** همهٔ درخواست‌های خروجی را پیدا کنید و منشأ آدرس را دنبال کنید. تغییر مسیر، مبدل سند، ابزار تصویر، پیش‌نمایش لینک و تنظیمات پراکسی را شامل کنید.
- **تنظیمات پروژه:** مقصدها و پورت‌های مجاز، پالیسی تغییر مسیر، حد اندازه و زمان، و پراکسی خروجی تأییدشده در صورت استفاده.
- **تطبیق:** فهرست میزبان‌های مجاز را که با شناسه انتخاب می‌شوند بر آدرس آزاد ترجیح دهید. اگر کاربر باید آدرس بدهد، تنها پروتوکول و پورت لازم را اجازه دهید، نام را به آدرس تبدیل کنید، هر آدرس خصوصی یا رزروشده را رد کنید و به همان آدرس بررسی‌شده وصل شوید. برای هر تغییر مسیر دوباره بررسی کنید. اعتبارنامهٔ کاربر را نفرستید و پاسخ خام را برنگردانید. در صورت امکان مقصدهای داخلی را در سطح شبکه هم مسدود کنید.
- **آزمایش‌ها:**
  - `P1` درخواست به مقصد mock محلی تأییدشده کار می‌کند.
  - `N1` آدرس محلی، خصوصی، رزروشده و metadata در هر شکل نوشتن، به‌شمول IPv6، رد می‌شود.
  - `N2` تغییر مسیر به آدرس ممنوع رد می‌شود.
  - `N3` نامی که پس از بررسی به آدرس خصوصی تغییر می‌کند رد می‌شود.
  - `N4` پروتوکول و پورت تأییدنشده رد می‌شود و حد اندازه و زمان تطبیق می‌شود.

### SEC-005-008 — Webhook signature, freshness and replay / امضا، تازگی و تکرار webhook

**Baseline / سطح پایه:** High (approved / تأییدشده) — a forged message can trigger real actions. / پیام جعلی می‌تواند عمل واقعی ایجاد کند.

#### English

- **Requirement:** The server must verify the sender, exact content and age of every incoming webhook before acting, and must process each event only once.
- **Applies when:** The project receives or sends webhooks or similar callbacks.
- **Audit:** Find each receiver. Check that the signature covers the original bytes, the time is checked, and the event ID is stored. For outgoing webhooks, check signing and the destination rules in SEC-005-007.
- **Project settings:** Senders, signing method and secret for each, accepted age, retry rules and event types.
- **Implementation:** Verify the signature on the original body before reading it, and compare in constant time. Use a separate secret for each sender and environment. Check the signed time, store the event ID atomically and ignore repeats. Accept only expected event types. For important events, confirm the current state with the provider. Sender address checks may be added but do not replace a signature.
- **Tests:**
  - `P1` A correctly signed event is processed once.
  - `N1` A missing, wrong or other-environment signature is refused with no effect.
  - `N2` A changed body or old event is refused.
  - `N3` The same event sent twice or at the same moment acts only once.
  - `N4` Events that arrive in the wrong order do not return data to an older state.

#### دری

- **نیازمندی:** سرور باید پیش از عمل، فرستنده، محتوای دقیق و زمان هر webhook ورودی را تأیید کند و هر رویداد را تنها یک بار پردازش کند.
- **زمان کاربرد:** زمانی که پروژه webhook یا callback مشابه دریافت یا ارسال می‌کند.
- **بررسی:** هر گیرنده را پیدا کنید. ببینید که امضا بایت‌های اصلی را پوشش می‌دهد، زمان بررسی می‌شود و شناسهٔ رویداد ذخیره می‌شود. برای webhook خروجی، امضا و قوانین مقصد در SEC-005-007 را ببینید.
- **تنظیمات پروژه:** فرستندگان، روش امضا و راز هر کدام، عمر قابل قبول، قوانین تلاش دوباره و انواع رویداد.
- **تطبیق:** امضا را روی بدنهٔ اصلی و پیش از خواندن آن بررسی و در زمان ثابت مقایسه کنید. برای هر فرستنده و محیط راز جداگانه داشته باشید. زمان امضاشده را بررسی، شناسهٔ رویداد را اتمیک ذخیره و تکرار را نادیده بگیرید. تنها رویدادهای مورد انتظار را بپذیرید. برای رویداد مهم، وضعیت فعلی را با ارائه‌دهنده تأیید کنید. بررسی آدرس فرستنده می‌تواند افزوده شود، اما جای امضا را نمی‌گیرد.
- **آزمایش‌ها:**
  - `P1` رویداد با امضای درست یک بار پردازش می‌شود.
  - `N1` امضای ناموجود، نادرست یا مربوط به محیط دیگر بدون هیچ اثری رد می‌شود.
  - `N2` بدنهٔ تغییریافته یا رویداد قدیمی رد می‌شود.
  - `N3` رویداد یکسان که دو بار یا هم‌زمان فرستاده شود تنها یک بار اثر می‌کند.
  - `N4` رویدادهای بی‌ترتیب معلومات را به وضعیت قدیمی برنمی‌گردانند.

### SEC-005-009 — Safe retries and idempotency / تلاش دوبارهٔ مصون و idempotency

**Baseline / سطح پایه:** Medium (approved / تأییدشده) — repeated actions cause errors; payments have a stricter rule in [SEC-018](SEC-018-payment.md). / تکرار عمل خطا ایجاد می‌کند؛ پرداخت در [SEC-018](SEC-018-payment.md) قانون سخت‌گیرتر دارد.

#### English

- **Requirement:** An important action must not happen twice when a request is repeated by a user, client, network or queue.
- **Applies when:** The API creates orders, bookings, messages, transfers or other actions that should happen once.
- **Audit:** List such actions. Repeat a synthetic request one after another and at the same moment. Check that a repeat key belongs to one user and one operation, and that the same key with different content is refused.
- **Project settings:** Actions covered, how long a key is remembered, and what a repeated request returns.

#### دری

- **نیازمندی:** عمل مهم نباید با تکرار درخواست توسط کاربر، برنامه، شبکه یا صف دو بار انجام شود.
- **زمان کاربرد:** زمانی که API سفارش، رزرو، پیام، انتقال یا عمل دیگری می‌سازد که باید یک بار انجام شود.
- **بررسی:** این عملیات را فهرست کنید. درخواست ساختگی را پشت سر هم و هم‌زمان تکرار کنید. ببینید که کلید تکرار به یک کاربر و یک عملیات تعلق دارد و همان کلید با محتوای متفاوت رد می‌شود.
- **تنظیمات پروژه:** عملیات تحت پوشش، مدت نگهداری کلید، و پاسخ درخواست تکراری.

### SEC-005-010 — Old versions, debug and undocumented routes / نسخه‌های قدیمی، debug و مسیرهای ثبت‌نشده

**Baseline / سطح پایه:** High (approved / تأییدشده) — old routes often miss newer protections. / مسیرهای قدیمی اغلب محافظت‌های جدید را ندارند.

#### English

- **Requirement:** Old, test, debug and undocumented routes must be removed from production or have the same protection as current ones. Every old version needs an owner and an end date.
- **Applies when:** The project has more than one API version, or test, debug or administrative routes.
- **Audit:** Compare the route list with current clients. Look for debug pages, API explorers, health pages with details, sample data and old mobile versions. Check the production settings in code; do not scan the live system.
- **Project settings:** Supported versions, end dates, notice to clients, and approved diagnostic routes.
- **Implementation:** Leave test and debug routes out of the production build instead of only hiding them. Apply every security fix to all supported versions. Refuse retired versions with a clear message. Limit diagnostic routes to approved people and remove sensitive details.
- **Tests:**
  - `P1` Supported versions and approved diagnostic routes work.
  - `N1` Test, debug and sample routes do not exist with production settings.
  - `N2` Retired versions are refused.
  - `N3` The access test gives the same refusals on every supported version.

#### دری

- **نیازمندی:** مسیرهای قدیمی، آزمایشی، debug و ثبت‌نشده باید از محیط اصلی حذف شوند یا همان محافظت مسیرهای فعلی را داشته باشند. هر نسخهٔ قدیمی به مالک و تاریخ پایان نیاز دارد.
- **زمان کاربرد:** زمانی که پروژه بیش از یک نسخهٔ API یا مسیر آزمایشی، debug یا مدیریتی دارد.
- **بررسی:** فهرست مسیرها را با برنامه‌های فعلی مقایسه کنید. صفحات debug، ابزار مرور API، صفحهٔ وضعیت دارای جزئیات، معلومات نمونه و نسخه‌های قدیمی موبایل را جستجو کنید. تنظیمات محیط اصلی را در کد ببینید؛ سیستم زنده را اسکن نکنید.
- **تنظیمات پروژه:** نسخه‌های پشتیبانی‌شده، تاریخ پایان، اطلاع به برنامه‌ها، و مسیرهای تشخیصی تأییدشده.
- **تطبیق:** مسیر آزمایشی و debug را از build محیط اصلی حذف کنید، نه اینکه تنها پنهان کنید. هر اصلاح امنیتی را در همهٔ نسخه‌های پشتیبانی‌شده تطبیق کنید. نسخهٔ کنارگذاشته‌شده را با پیام روشن رد کنید. مسیر تشخیصی را به اشخاص تأییدشده محدود و جزئیات حساس را حذف کنید.
- **آزمایش‌ها:**
  - `P1` نسخه‌های پشتیبانی‌شده و مسیرهای تشخیصی تأییدشده کار می‌کنند.
  - `N1` مسیر آزمایشی، debug و نمونه با تنظیمات محیط اصلی وجود ندارد.
  - `N2` نسخهٔ کنارگذاشته‌شده رد می‌شود.
  - `N3` آزمایش دسترسی در همهٔ نسخه‌های پشتیبانی‌شده ردهای یکسان می‌دهد.

### SEC-005-011 — Untrusted third-party API responses / پاسخ‌های غیرقابل اعتماد API بیرونی

**Baseline / سطح پایه:** Medium (approved / تأییدشده) — harm depends on how the outside data is used. / میزان زیان به روش استفاده از معلومات بیرونی وابسته است.

#### English

- **Requirement:** Data from an outside API must be treated as untrusted input. A slow, wrong or unavailable provider must not weaken security or stop unrelated functions.
- **Applies when:** The project uses an outside or partner API.
- **Audit:** Trace returned data to queries, pages, files, commands and permission decisions. Check certificate verification, redirects, time and size limits, retries and behavior on unexpected answers. Use a local mock.
- **Project settings:** Approved providers, data sent to each, time and retry limits, and behavior when a provider fails.

#### دری

- **نیازمندی:** معلومات API بیرونی باید ورودی غیرقابل اعتماد دانسته شود. ارائه‌دهندهٔ کند، نادرست یا غیرقابل دسترس نباید امنیت را ضعیف یا کارهای نامرتبط را متوقف کند.
- **زمان کاربرد:** زمانی که پروژه از API بیرونی یا شریک استفاده می‌کند.
- **بررسی:** معلومات برگشتی را تا پرس‌وجو، صفحه، فایل، دستور و تصمیم صلاحیت دنبال کنید. بررسی تصدیق‌نامه، تغییر مسیر، حد زمان و اندازه، تلاش دوباره و رفتار با پاسخ غیرمنتظره را ببینید. از mock محلی استفاده کنید.
- **تنظیمات پروژه:** ارائه‌دهندگان تأییدشده، معلومات فرستاده‌شده به هر کدام، حد زمان و تلاش دوباره، و رفتار هنگام خرابی ارائه‌دهنده.
