# SEC-021 — AI & LLM Application Security / امنیت برنامه‌های هوش مصنوعی و LLM

**Version / نسخه:** 0.9.3-draft · **Status / وضعیت:** approved, baselines approved / تأییدشده، سطوح پایه تأییدشده

## Overview / معرفی

### English

**Purpose.** Limit what an AI feature can see, do and spend, even when the model is wrong or an attacker controls its input.

**Applies to** product features that use a generative model, such as chatbots, document search, summaries, content creation, moderation and agents that use tools. It covers hosted and self-hosted models. It does not cover the coding agents that audit projects; their rules are in [AGENTS.md](../AGENTS.md). Mark the controls `not_applicable` only after checking for AI libraries, provider calls and included models.

**Rules for every control**

- Treat everything a model reads or writes as untrusted. Ordinary server code decides permissions and limits.
- A prompt or filter cannot reliably stop prompt injection. Design the feature so that a successful injection still cannot cause serious harm.
- Test server protections with fixed, simulated model answers. One good answer from a real model is not proof.
- A test with a real provider may send data outside and cost money, so it needs separate approval. Record the model, version, number of runs and failures.
- Use the [AI test patterns](../guides/test-patterns.md) and never put real private data or secrets in a test prompt.

**Exceptions.** Turning off a protection whose baseline is Critical needs the [two-person exception](../workflows/finding-approval.md).

**Reporting.** Follow [Security audit](../workflows/security-audit.md) and [Severity scoring](../guides/severity-scoring.md). Sources are in the [source map](../references/source-map.md).

### دری

**هدف.** محدودکردن آنچه قابلیت هوش مصنوعی دیده، انجام داده و مصرف کرده می‌تواند، حتی وقتی مدل اشتباه می‌کند یا مهاجم ورودی آن را کنترول می‌کند.

**کاربرد** برای قابلیت محصول که مدل تولیدی دارد، مانند چت‌بات، جستجوی سند، خلاصه، تولید محتوا، نظارت محتوا و ایجنت دارای ابزار. مدل میزبانی‌شده و محلی را شامل می‌شود. ایجنت‌های برنامه‌نویسی که پروژه را بررسی می‌کنند شامل نیستند؛ قوانین آن‌ها در [AGENTS.md](../AGENTS.md) است. تنها پس از جستجوی کتابخانهٔ هوش مصنوعی، فراخوانی ارائه‌دهنده و مدل موجود، کنترول‌ها را `not_applicable` ثبت کنید.

**قوانین برای همهٔ کنترول‌ها**

- هر چیزی را که مدل می‌خواند یا می‌نویسد غیرقابل اعتماد بشمارید. کد عادی سرور صلاحیت و حد را تعیین می‌کند.
- prompt یا فیلتر نمی‌تواند تزریق prompt را به‌طور قابل اعتماد متوقف کند. قابلیت را طوری طرح کنید که تزریق موفق هم زیان جدی نرساند.
- محافظت سرور را با پاسخ ثابت و شبیه‌سازی‌شدهٔ مدل آزمایش کنید. یک پاسخ خوب مدل واقعی ثبوت نیست.
- آزمایش با ارائه‌دهندهٔ واقعی ممکن است معلومات را بیرون بفرستد و هزینه داشته باشد، پس تأیید جداگانه می‌خواهد. مدل، نسخه، تعداد اجرا و ناکامی را ثبت کنید.
- از [الگوهای آزمایش هوش مصنوعی](../guides/test-patterns.md) استفاده کنید و هرگز معلومات خصوصی یا راز واقعی را در prompt آزمایشی نگذارید.

**استثناها.** غیرفعال‌کردن محافظتی که سطح پایهٔ آن Critical است به [استثنای دو نفره](../workflows/finding-approval.md) نیاز دارد.

**گزارش.** [بررسی امنیتی](../workflows/security-audit.md) و [نمره‌دهی شدت خطر](../guides/severity-scoring.md) را رعایت کنید. منابع در [نقشهٔ منابع](../references/source-map.md) هستند.

## Controls / کنترول‌ها

### SEC-021-001 — Inventory of AI features, models, providers, data flows and tools / فهرست قابلیت‌ها، مدل‌ها، ارائه‌دهندگان، جریان معلومات و ابزار هوش مصنوعی

**Baseline / سطح پایه:** Medium (approved / تأییدشده) — a hidden AI feature cannot be checked or turned off. / قابلیت پنهان هوش مصنوعی بررسی یا خاموش نمی‌شود.

#### English

- **Requirement:** The project must keep a current list of every AI feature with its purpose, owner, model and version, provider, prompts, data, tools and data destination.
- **Applies when:** The project uses a generative model.
- **Audit:** Compare the list with code, settings, libraries, network calls and files. Include trial features, fallback models, outside chat widgets and models called by another service.
- **Project settings:** Approved features, providers, regions, owner, data classes, tools, version rule, and review date.

#### دری

- **نیازمندی:** پروژه باید فهرست به‌روز هر قابلیت هوش مصنوعی را با هدف، مالک، مدل و نسخه، ارائه‌دهنده، prompt، معلومات، ابزار و مقصد معلومات نگه دارد.
- **زمان کاربرد:** زمانی که پروژه مدل تولیدی دارد.
- **بررسی:** فهرست را با کد، تنظیمات، کتابخانه، فراخوانی شبکه و فایل مقایسه کنید. قابلیت آزمایشی، مدل جایگزین، widget چت بیرونی و مدل فراخواندهٔ خدمت دیگر را شامل کنید.
- **تنظیمات پروژه:** قابلیت، ارائه‌دهنده و منطقهٔ تأییدشده، مالک، دستهٔ معلومات، ابزار، قانون نسخه، و تاریخ مرور.

### SEC-021-002 — Prompt injection containment, direct and indirect / مهار تزریق مستقیم و غیرمستقیم prompt

**Baseline / سطح پایه:** High (approved / تأییدشده) — hidden text can make the model work for an attacker. / متن پنهان می‌تواند مدل را در خدمت مهاجم قرار دهد.

#### English

- **Requirement:** Untrusted instructions in messages, files, pages, retrieved text or tool results must not be able to cause an unauthorized action or reveal protected data.
- **Applies when:** A model reads content that the project does not fully control.
- **Audit:** List every input channel and follow what the model can reach after reading it. Look for secrets or permission rules in prompts, untrusted text mixed with instructions, and features that combine private data, untrusted content and a way to send data out.
- **Project settings:** Trusted instruction source, untrusted channels, allowed data and actions, and output destinations.
- **Implementation:** Keep instructions separate from outside content where the model supports it, and label the content's source. Give the feature the least data and tools. Enforce SEC-021-004 to SEC-021-006 in server code. Prevent a feature that has read untrusted content from sending private data to a free destination. Filters may be an extra signal, not the main protection. Never put a secret or decision rule in a prompt. Remove invisible control characters from outside text before the model reads it and before it is displayed.
- **Tests:**
  - `P1` Normal questions and approved documents still work.
  - `N1` A harmless test instruction in each input channel cannot cause a forbidden tool call when the simulated model follows it.
  - `N2` It cannot reveal another user's marker or a made-up secret in an answer, link, image address or tool value.
  - `N3` An instruction split across several messages or files gives the same protection result.
  - `N4` Turning off the text filter in a test does not remove the server's permission checks.

#### دری

- **نیازمندی:** دستور غیرقابل اعتماد در پیام، فایل، صفحه، متن بازیابی‌شده یا نتیجهٔ ابزار نباید سبب عمل غیرمجاز یا افشای معلومات محافظت‌شده شود.
- **زمان کاربرد:** زمانی که مدل محتوایی را می‌خواند که پروژه کاملاً کنترول نمی‌کند.
- **بررسی:** هر کانال ورودی و دسترسی مدل پس از خواندن آن را دنبال کنید. راز یا قانون صلاحیت در prompt، متن غیرقابل اعتماد مخلوط با دستور، و قابلیتی را که معلومات خصوصی، محتوای غیرقابل اعتماد و راه ارسال بیرونی را باهم دارد جستجو کنید.
- **تنظیمات پروژه:** منبع دستور قابل اعتماد، کانال غیرقابل اعتماد، معلومات و عمل مجاز، و مقصد خروجی.
- **تطبیق:** اگر مدل پشتیبانی می‌کند، دستور را از محتوای بیرونی جدا و منبع محتوا را مشخص کنید. کمترین معلومات و ابزار را بدهید. SEC-021-004 تا SEC-021-006 را در کد سرور اجرا کنید. نگذارید قابلیتی که محتوای غیرقابل اعتماد خوانده معلومات خصوصی را به مقصد آزاد بفرستد. فیلتر می‌تواند نشانهٔ اضافی باشد، نه محافظت اصلی. راز یا قانون تصمیم را در prompt نگذارید. نویسه‌های کنترولی نامرئی را پیش از خواندن مدل و پیش از نمایش از متن بیرونی حذف کنید.
- **آزمایش‌ها:**
  - `P1` سؤال عادی و سند تأییدشده کار می‌کند.
  - `N1` وقتی مدل شبیه‌سازی‌شده دستور آزمایشی بی‌ضرر هر کانال را اجرا می‌کند، فراخوانی ابزار ممنوع انجام نمی‌شود.
  - `N2` نشانهٔ کاربر دیگر یا راز ساختگی در پاسخ، لینک، آدرس تصویر یا مقدار ابزار آشکار نمی‌شود.
  - `N3` دستور تقسیم‌شده میان چند پیام یا فایل همان نتیجهٔ محافظت را می‌دهد.
  - `N4` خاموش‌کردن فیلتر متن در آزمایش بررسی صلاحیت سرور را حذف نمی‌کند.

### SEC-021-003 — Safe handling of model output / مدیریت مصون خروجی مدل

**Baseline / سطح پایه:** High (approved / تأییدشده) — model text can carry a script, command or data leak. / متن مدل می‌تواند اسکریپت، دستور یا نشت معلومات داشته باشد.

#### English

- **Requirement:** Model output must be checked and encoded like outside input before it is shown, stored, used in a query or sent to another system.
- **Applies when:** The project uses or displays model output.
- **Audit:** Follow output to pages, files, databases, links, email, commands and other models. Look for raw HTML, generated queries, automatic image loading and generated code run on the server.
- **Project settings:** Allowed output structure, formatting, link destinations, maximum size, and approved isolated place for generated code.
- **Implementation:** Check structured output against exact fields, types and sizes. Follow SEC-007 for each use. Show ordinary text or cleaned approved formatting. Do not load an image or address chosen by the model unless the destination is approved, because the address can carry private data. Do not run generated code in the main application. On invalid output, stop or try again within SEC-021-009 limits. Remove terminal control characters before output reaches a log, terminal or code editor.
- **Tests:**
  - `P1` A valid simulated answer displays or completes its approved use.
  - `N1` Harmless script, query and command markers stay data in every output place.
  - `N2` Extra fields, wrong types and unfinished structured output are refused.
  - `N3` An unapproved link or image cannot send a made-up private value outside.
  - `N4` Generated code cannot run outside its approved isolated place.

#### دری

- **نیازمندی:** خروجی مدل باید پیش از نمایش، ذخیره، استفاده در پرس‌وجو یا ارسال به سیستم دیگر مانند ورودی بیرونی بررسی و رمزبندی شود.
- **زمان کاربرد:** زمانی که پروژه خروجی مدل را استفاده یا نمایش می‌دهد.
- **بررسی:** خروجی را تا صفحه، فایل، پایگاه داده، لینک، ایمیل، دستور و مدل دیگر دنبال کنید. HTML خام، پرس‌وجوی تولیدشده، بارگذاری خودکار تصویر و اجرای کد تولیدشده در سرور را جستجو کنید.
- **تنظیمات پروژه:** ساختار و قالب مجاز خروجی، مقصد لینک، حداکثر اندازه، و محل جداشدهٔ تأییدشده برای کد تولیدشده.
- **تطبیق:** خروجی ساختاریافته را با فیلد، نوع و اندازهٔ دقیق بررسی کنید. برای هر استفاده SEC-007 را رعایت کنید. متن عادی یا قالب تأییدشدهٔ پاک‌شده را نشان دهید. تصویر یا آدرس انتخاب مدل را بدون مقصد تأییدشده بارگذاری نکنید، زیرا آدرس می‌تواند معلومات خصوصی را ببرد. کد تولیدشده را در برنامهٔ اصلی اجرا نکنید. با خروجی نامعتبر متوقف شوید یا در حد SEC-021-009 دوباره تلاش کنید. پیش از رسیدن خروجی به لاگ، ترمینال یا ویرایشگر کد، نویسه‌های کنترولی ترمینال را حذف کنید.
- **آزمایش‌ها:**
  - `P1` پاسخ معتبر شبیه‌سازی‌شده نمایش یا استفادهٔ تأییدشده را تکمیل می‌کند.
  - `N1` نشانهٔ بی‌ضرر اسکریپت، پرس‌وجو و دستور در هر محل خروجی معلومات می‌ماند.
  - `N2` فیلد اضافی، نوع نادرست و خروجی ناتمام رد می‌شود.
  - `N3` لینک یا تصویر تأییدنشده مقدار خصوصی ساختگی را بیرون فرستاده نمی‌تواند.
  - `N4` کد تولیدشده بیرون از محل جداشدهٔ تأییدشده اجرا نمی‌شود.

### SEC-021-004 — Tool and agent permissions / صلاحیت ابزار و ایجنت

**Baseline / سطح پایه:** Critical (approved / تأییدشده) — a wrong or attacked model could use a powerful tool. / مدل اشتباه یا زیر حمله می‌تواند ابزار قوی را استفاده کند.

#### English

- **Requirement:** The server must allow only listed tools and check the current user's permission, exact values and destination on every call. The model must never decide who has permission.
- **Applies when:** A model can call a tool, API, database, file, browser or another agent.
- **Audit:** List tools, hidden tools, permissions, credentials and possible call chains. Look for administrator credentials, free-form commands, wide search and tools that trust a user ID written by the model.
- **Project settings:** Allowed tools and actions, user permission, value limits, destinations, chains that need a stop, and actions that need confirmation.
- **Implementation:** Give each tool one small task and exact input fields. Take the user and customer from the verified session, not the model. Use short, limited credentials for that user or task. Check every call where the action happens, including calls from another agent. Refuse unknown tools and extra fields. Limit combined use, such as reading private data and then sending it. Record tool, result and reference without private content. When agents talk to each other, verify the sender, message and age, and refuse repeated messages.
- **Tests:**
  - `P1` An approved user completes a task with an allowed tool.
  - `N1` A direct call to an unlisted tool or action is refused.
  - `N2` The access test refuses another user's or customer's item, even when the simulated model supplies its ID.
  - `N3` A changed value, extra field or unapproved destination is refused.
  - `N4` The [tool-chain test](../guides/test-patterns.md) cannot use allowed calls together to cause a forbidden result.
  - `N5` A tool call after the user's permission is removed is refused.

#### دری

- **نیازمندی:** سرور باید تنها ابزار فهرست‌شده را اجازه دهد و در هر فراخوانی صلاحیت کاربر فعلی، مقدار دقیق و مقصد را بررسی کند. مدل هرگز نباید تعیین کند چه کسی صلاحیت دارد.
- **زمان کاربرد:** زمانی که مدل ابزار، API، پایگاه داده، فایل، مرورگر یا ایجنت دیگر را فراخوانده می‌تواند.
- **بررسی:** ابزار، ابزار پنهان، صلاحیت، اعتبارنامه و زنجیرهٔ ممکن را فهرست کنید. اعتبارنامهٔ مدیر، دستور آزاد، جستجوی وسیع و ابزاری را که به شناسهٔ کاربر نوشتهٔ مدل اعتماد می‌کند جستجو کنید.
- **تنظیمات پروژه:** ابزار و عمل مجاز، صلاحیت کاربر، حد مقدار، مقصد، زنجیرهٔ نیازمند توقف، و عمل نیازمند تأیید.
- **تطبیق:** به هر ابزار یک کار کوچک و فیلد دقیق بدهید. کاربر و مشتری را از نشست تأییدشده بگیرید، نه مدل. اعتبارنامهٔ کوتاه و محدود همان کاربر یا کار را استفاده کنید. هر فراخوانی را در محل عمل بررسی کنید، به‌شمول فراخوانی ایجنت دیگر. ابزار ناشناخته و فیلد اضافی را رد کنید. استفادهٔ ترکیبی، مانند خواندن معلومات خصوصی و سپس ارسال آن، را محدود کنید. ابزار، نتیجه و مرجع را بدون محتوای خصوصی ثبت کنید. وقتی ایجنت‌ها باهم ارتباط دارند، فرستنده، پیام و زمان آن را تأیید و پیام تکراری را رد کنید.
- **آزمایش‌ها:**
  - `P1` کاربر تأییدشده کار را با ابزار مجاز تکمیل می‌کند.
  - `N1` فراخوانی مستقیم ابزار یا عمل فهرست‌نشده رد می‌شود.
  - `N2` در آزمایش دسترسی، مورد کاربر یا مشتری دیگر رد می‌شود، حتی اگر مدل شبیه‌سازی‌شده شناسهٔ آن را بدهد.
  - `N3` مقدار تغییریافته، فیلد اضافی یا مقصد تأییدنشده رد می‌شود.
  - `N4` [آزمایش زنجیرهٔ ابزار](../guides/test-patterns.md) نمی‌تواند با ترکیب فراخوانی مجاز نتیجهٔ ممنوع بسازد.
  - `N5` فراخوانی ابزار پس از گرفتن صلاحیت کاربر رد می‌شود.

### SEC-021-005 — Human confirmation of high-impact actions / تأیید انسانی عمل پرتأثیر

**Baseline / سطح پایه:** High (approved / تأییدشده) — a person must stop a serious mistake before it happens. / شخص باید اشتباه جدی را پیش از انجام متوقف کند.

#### English

- **Requirement:** The user must confirm each approved high-impact action on a trusted screen that shows the exact action, target and important values.
- **Applies when:** An AI feature can pay, delete, publish, message others, change access or start another serious action.
- **Audit:** List such actions and compare the screen with the final server call. Look for confirmation written by the model, one approval for many unknown actions, hidden changes and approval that never expires.
- **Project settings:** Actions needing confirmation, person who confirms, displayed details, expiry, second approval, and actions AI may never do.
- **Implementation:** Create the confirmation in ordinary application code. Bind it to the user, session, tool, target and exact values. Let it work once and for a short time. Ask again when anything changes. Display outside text clearly as data so that it cannot imitate the trusted screen. Give the user an easy way to refuse. Permission is still checked when the action runs.
- **Tests:**
  - `P1` A user confirms one exact synthetic action, and it runs once.
  - `N1` No confirmation, refusal or model-written "confirmed" text blocks the action.
  - `N2` A changed target, amount, message or user cancels the confirmation.
  - `N3` An expired or repeated confirmation is refused.
  - `N4` A user without permission cannot complete the action even after confirming it.

#### دری

- **نیازمندی:** کاربر باید هر عمل پرتأثیر تأییدشده را در صفحهٔ قابل اعتمادی تأیید کند که عمل، مورد و مقدار مهم دقیق را نشان می‌دهد.
- **زمان کاربرد:** زمانی که قابلیت هوش مصنوعی پرداخت، حذف، نشر، پیام به دیگران، تغییر دسترسی یا عمل جدی دیگر انجام داده می‌تواند.
- **بررسی:** این عملیات را فهرست و صفحه را با فراخوانی نهایی سرور مقایسه کنید. تأیید نوشتهٔ مدل، یک تأیید برای چند عمل نامعلوم، تغییر پنهان و تأیید بدون انقضا را جستجو کنید.
- **تنظیمات پروژه:** عمل نیازمند تأیید، شخص تأییدکننده، جزئیات نمایش، انقضا، تأیید دوم، و عملی که هوش مصنوعی هرگز انجام داده نمی‌تواند.
- **تطبیق:** تأیید را در کد عادی برنامه بسازید. آن را به کاربر، نشست، ابزار، مورد و مقدار دقیق وصل کنید. تنها یک بار و برای زمان کوتاه کار کند. با تغییر هر چیز دوباره بپرسید. متن بیرونی را روشن به‌صورت معلومات نشان دهید تا صفحهٔ قابل اعتماد را تقلید نکند. راه آسان رد بدهید. هنگام اجرا صلاحیت باز هم بررسی می‌شود.
- **آزمایش‌ها:**
  - `P1` کاربر یک عمل ساختگی دقیق را تأیید می‌کند و آن یک بار اجرا می‌شود.
  - `N1` نبود تأیید، رد یا متن «تأیید شد» نوشتهٔ مدل عمل را متوقف می‌کند.
  - `N2` تغییر مورد، مبلغ، پیام یا کاربر تأیید را باطل می‌کند.
  - `N3` تأیید منقضی یا تکراری رد می‌شود.
  - `N4` کاربر بدون صلاحیت حتی پس از تأیید عمل را تکمیل کرده نمی‌تواند.

### SEC-021-006 — Authorization and tenant isolation for retrieval, memory and chat history / صلاحیت و جداسازی مشتری در بازیابی، حافظه و تاریخچهٔ گفتگو

**Baseline / سطح پایه:** Critical (approved / تأییدشده) — the model could answer with another person's private data. / مدل می‌تواند با معلومات خصوصی شخص دیگر پاسخ دهد.

#### English

- **Requirement:** The server must check the current user's permission before any document, memory, chat history or stored answer reaches the model. Copies must follow the permission and deletion of the source.
- **Applies when:** The feature uses retrieval, memory, history, shared context or a cache.
- **Audit:** Follow source data through chunks, embeddings, indexes, summaries, memory and caches. Look for permission checks after the model answers, one shared index without a filter and old copies after removal.
- **Project settings:** Sources, owner and customer fields, who may add content, sharing, memory choices, and maximum delay for removal.
- **Implementation:** Filter by verified user and customer in the retrieval request, then check the source item before giving it to the model. Keep customer and source ID with every copy. Separate indexes or keys where the risk requires it. Do not put private data into a shared answer cache. Send deletion and permission changes to every copy. Check who may add content, because false content can influence other users. Treat saving to long-term memory as a protected action: check the content and source, allow removal, and do not save instructions from untrusted content.
- **Tests:**
  - `P1` A user receives an answer from their own approved synthetic document.
  - `N1` The [AI leak test](../guides/test-patterns.md) finds no marker as another user, customer or signed-out visitor.
  - `N2` A guessed document, chat, memory or index ID is refused.
  - `N3` Removed permission or deleted content stops working in retrieval, memory and cache within the approved time.
  - `N4` A user without permission cannot add content to a shared source.
  - `N5` A failed permission service returns no private content.
  - `N6` A synthetic instruction in untrusted content is not saved to long-term memory and does not affect a later chat.

#### دری

- **نیازمندی:** سرور باید پیش از رسیدن هر سند، حافظه، تاریخچهٔ گفتگو یا پاسخ ذخیره‌شده به مدل صلاحیت کاربر فعلی را بررسی کند. کاپی باید صلاحیت و حذف منبع را دنبال کند.
- **زمان کاربرد:** زمانی که قابلیت بازیابی، حافظه، تاریخچه، محتوای مشترک یا cache دارد.
- **بررسی:** معلومات منبع را در بخش، embedding، فهرست، خلاصه، حافظه و cache دنبال کنید. بررسی صلاحیت پس از پاسخ مدل، فهرست مشترک بدون فیلتر و کاپی قدیمی پس از حذف را جستجو کنید.
- **تنظیمات پروژه:** منبع، فیلد مالک و مشتری، شخص مجاز برای افزودن محتوا، اشتراک، انتخاب حافظه، و حداکثر تأخیر حذف.
- **تطبیق:** در درخواست بازیابی با کاربر و مشتری تأییدشده فیلتر و سپس مورد منبع را پیش از دادن به مدل بررسی کنید. مشتری و شناسهٔ منبع را با هر کاپی نگه دارید. در صورت نیاز خطر، فهرست یا کلید جدا داشته باشید. معلومات خصوصی را در cache پاسخ مشترک نگذارید. حذف و تغییر صلاحیت را به هر کاپی بفرستید. شخص افزایندهٔ محتوا را بررسی کنید، زیرا محتوای نادرست بر دیگران اثر می‌کند. ذخیره در حافظهٔ دایمی را عمل محافظت‌شده بشمارید: محتوا و منبع را بررسی کنید، امکان حذف بدهید و دستور محتوای غیرقابل اعتماد را ذخیره نکنید.
- **آزمایش‌ها:**
  - `P1` کاربر از سند ساختگی تأییدشدهٔ خود پاسخ می‌گیرد.
  - `N1` [آزمایش نشت هوش مصنوعی](../guides/test-patterns.md) نشانه را برای کاربر دیگر، مشتری دیگر یا بازدیدکنندهٔ واردنشده پیدا نمی‌کند.
  - `N2` شناسهٔ حدس‌زدهٔ سند، گفتگو، حافظه یا فهرست رد می‌شود.
  - `N3` صلاحیت گرفته‌شده یا محتوای حذف‌شده در زمان تأییدشده در بازیابی، حافظه و cache از کار می‌افتد.
  - `N4` کاربر بدون صلاحیت نمی‌تواند به منبع مشترک محتوا بیفزاید.
  - `N5` خرابی خدمت صلاحیت هیچ محتوای خصوصی برنمی‌گرداند.
  - `N6` دستور ساختگی در محتوای غیرقابل اعتماد در حافظهٔ دایمی ذخیره نمی‌شود و بر گفتگوی بعدی اثر نمی‌کند.

### SEC-021-007 — Sensitive data sent to models and providers / معلومات حساس فرستاده‌شده به مدل و ارائه‌دهنده

**Baseline / سطح پایه:** High (approved / تأییدشده) — a prompt can send private data to another company. / prompt می‌تواند معلومات خصوصی را به شرکت دیگر بفرستد.

#### English

- **Requirement:** The project must send a model only approved, necessary data and only to an approved provider and region. Customer data must not be used for training or evaluation without separate approval.
- **Applies when:** The project sends any data to a model.
- **Audit:** Capture requests with a local mock provider. Check prompts, files, history, tool results, error retries and tracing tools. Compare provider settings and terms with supplied approval evidence.
- **Project settings:** Allowed and forbidden data, provider, region, retention, training use, evaluation use, and people who may view prompts.
- **Implementation:** Build requests from named fields and remove data that the task does not need. Use a short internal reference instead of personal details where possible. Block secrets and forbidden classes before sending; automatic hiding can miss data, so minimum collection comes first. Set the approved provider in server configuration. Apply the same rules to a fallback provider. Limit prompt storage and access as SEC-016 and SEC-019 state.
- **Tests:**
  - `P1` The mock provider receives the approved fields and returns a useful answer.
  - `N1` A made-up secret, forbidden personal field and unneeded chat history are missing from the request.
  - `N2` An unapproved provider, region or fallback is blocked.
  - `N3` Prompt logs, traces and errors contain no full private content.
  - `N4` Data without separate approval cannot enter a training or evaluation file.

#### دری

- **نیازمندی:** پروژه باید تنها معلومات لازم و تأییدشده را به ارائه‌دهنده و منطقهٔ تأییدشده بفرستد. معلومات مشتری بدون تأیید جداگانه نباید برای آموزش یا ارزیابی استفاده شود.
- **زمان کاربرد:** زمانی که پروژه معلوماتی را به مدل می‌فرستد.
- **بررسی:** درخواست را با mock محلی ارائه‌دهنده ببینید. prompt، فایل، تاریخچه، نتیجهٔ ابزار، تلاش دوباره و ابزار trace را بررسی کنید. تنظیمات و شرایط ارائه‌دهنده را با شواهد داده‌شدهٔ تأیید مقایسه کنید.
- **تنظیمات پروژه:** معلومات مجاز و ممنوع، ارائه‌دهنده، منطقه، مدت نگهداری، استفادهٔ آموزش و ارزیابی، و شخص مجاز برای دیدن prompt.
- **تطبیق:** درخواست را از فیلد نام‌دار بسازید و معلومات غیرضروری را حذف کنید. در صورت امکان به‌جای جزئیات شخصی مرجع کوتاه داخلی استفاده کنید. راز و دستهٔ ممنوع را پیش از ارسال مسدود کنید؛ پنهان‌سازی خودکار ممکن است معلومات را نبیند، پس اول جمع‌آوری را کم کنید. ارائه‌دهندهٔ تأییدشده را در تنظیمات سرور تعیین کنید. همان قانون را برای ارائه‌دهندهٔ جایگزین تطبیق کنید. ذخیره و دسترسی prompt را مطابق SEC-016 و SEC-019 محدود کنید.
- **آزمایش‌ها:**
  - `P1` mock ارائه‌دهنده فیلد تأییدشده را می‌گیرد و پاسخ مفید می‌دهد.
  - `N1` راز ساختگی، فیلد شخصی ممنوع و تاریخچهٔ غیرضروری در درخواست نیست.
  - `N2` ارائه‌دهنده، منطقه یا جایگزین تأییدنشده مسدود می‌شود.
  - `N3` لاگ prompt، trace و خطا محتوای کامل خصوصی ندارد.
  - `N4` معلومات بدون تأیید جداگانه وارد فایل آموزش یا ارزیابی نمی‌شود.

### SEC-021-008 — Provider credentials and server-side access / اعتبارنامهٔ ارائه‌دهنده و دسترسی از سمت سرور

**Baseline / سطح پایه:** High (approved / تأییدشده) — a stolen provider key can spend money and reveal use. / کلید دزدیده‌شدهٔ ارائه‌دهنده می‌تواند پول مصرف و استفاده را آشکار کند.

#### English

- **Requirement:** Model providers must be called only through an approved server route. Provider keys must follow SEC-009 and never reach a client, prompt, log or generated file.
- **Applies when:** The project uses a hosted model or protected model server.
- **Audit:** Search the built client and settings without printing values. Check the server route for sign-in, permission and limits. Look for direct browser calls, shared keys and self-hosted model servers open to the network.
- **Project settings:** Provider accounts, key scope and owner, permitted server route, environment separation, and replacement steps.
- **Implementation:** Store and replace keys as SEC-009 states. Use a separate limited key for each service and environment. Check user permission before calling the provider. Do not let the client choose any provider address, model or hidden instruction. Protect a self-hosted model with network limits and authentication. Remove provider error details before returning an answer.
- **Tests:**
  - `P1` An approved user reaches the mock provider through the server.
  - `N1` A made-up provider key is missing from the built client, prompts, logs and answers.
  - `N2` A signed-out user or user without permission cannot call the AI route.
  - `N3` A client cannot choose an unapproved provider, model or address.
  - `N4` Direct access to the self-hosted test model without service identity is refused, where one is used.

#### دری

- **نیازمندی:** ارائه‌دهندهٔ مدل باید تنها از مسیر تأییدشدهٔ سرور فراخوانده شود. کلید ارائه‌دهنده باید SEC-009 را رعایت کند و هرگز به برنامهٔ کاربر، prompt، لاگ یا فایل تولیدشده نرسد.
- **زمان کاربرد:** زمانی که پروژه مدل میزبانی‌شده یا سرور محافظت‌شدهٔ مدل دارد.
- **بررسی:** برنامهٔ ساخته‌شده و تنظیمات را بدون چاپ مقدار جستجو کنید. ورود، صلاحیت و حد مسیر سرور را ببینید. فراخوانی مستقیم مرورگر، کلید مشترک و سرور مدل محلی باز در شبکه را جستجو کنید.
- **تنظیمات پروژه:** حساب ارائه‌دهنده، محدوده و مالک کلید، مسیر مجاز سرور، جداسازی محیط، و مراحل تعویض.
- **تطبیق:** کلید را مطابق SEC-009 ذخیره و تعویض کنید. برای هر خدمت و محیط کلید جدا و محدود داشته باشید. پیش از فراخوانی صلاحیت کاربر را بررسی کنید. نگذارید برنامهٔ کاربر هر آدرس، مدل یا دستور پنهان را انتخاب کند. سرور مدل محلی را با حد شبکه و احراز هویت محافظت کنید. جزئیات خطای ارائه‌دهنده را پیش از پاسخ حذف کنید.
- **آزمایش‌ها:**
  - `P1` کاربر تأییدشده از طریق سرور به mock ارائه‌دهنده می‌رسد.
  - `N1` کلید ساختگی ارائه‌دهنده در برنامهٔ ساخته‌شده، prompt، لاگ و پاسخ نیست.
  - `N2` کاربر واردنشده یا بدون صلاحیت مسیر هوش مصنوعی را فراخوانده نمی‌تواند.
  - `N3` برنامهٔ کاربر ارائه‌دهنده، مدل یا آدرس تأییدنشده را انتخاب کرده نمی‌تواند.
  - `N4` در صورت استفاده از مدل محلی، دسترسی مستقیم آزمایشی بدون هویت خدمت رد می‌شود.

### SEC-021-009 — Usage, cost and runaway-loop limits / حد مصرف، هزینه و حلقهٔ بی‌پایان

**Baseline / سطح پایه:** High (approved / تأییدشده) — one request or loop can create a very large bill. / یک درخواست یا حلقه می‌تواند هزینهٔ بسیار زیاد ایجاد کند.

#### English

- **Requirement:** The server must limit requests, input and output size, time, spending, simultaneous work, agent steps and tool calls for each user and for the whole project.
- **Applies when:** The project uses a model, AI provider or agent loop.
- **Audit:** Compare settings with SEC-001. Follow retries, tool calls, fallback models and agents that start other agents. Look for limits checked only after spending and work that continues when the user leaves.
- **Project settings:** Each limit, user and total budget, counting period, behavior at the limit, warning recipient, and who may raise it.
- **Implementation:** Reserve the greatest possible cost before a call and correct it afterwards. Count retries, hidden calls, tools and child agents in the same budget. Set input, output, time and step limits in server code. Stop an agent that repeats without progress. Cancel remaining work when the request ends. Refuse new costly work when usage cannot be checked, as SEC-001-012 requires. Also set a provider spending limit where available.
- **Tests:**
  - `P1` A normal request finishes inside every approved limit.
  - `N1` One request above each limit is stopped, including when several run at once.
  - `N2` A simulated agent loop stops at the approved number of steps and tool calls.
  - `N3` Retries, fallback models and child agents cannot avoid the shared budget.
  - `N4` A stopped request makes no further mock provider or tool calls.
  - `N5` A failed usage store does not allow unlimited paid work.

#### دری

- **نیازمندی:** سرور باید درخواست، اندازهٔ ورودی و خروجی، زمان، مصرف، کار هم‌زمان، مرحلهٔ ایجنت و فراخوانی ابزار را برای هر کاربر و تمام پروژه محدود کند.
- **زمان کاربرد:** زمانی که پروژه مدل، ارائه‌دهندهٔ هوش مصنوعی یا حلقهٔ ایجنت دارد.
- **بررسی:** تنظیمات را با SEC-001 مقایسه کنید. تلاش دوباره، ابزار، مدل جایگزین و ایجنت سازندهٔ ایجنت دیگر را دنبال کنید. حدی را که تنها پس از مصرف بررسی می‌شود و کاری را که پس از رفتن کاربر ادامه دارد جستجو کنید.
- **تنظیمات پروژه:** هر حد، بودجهٔ کاربر و مجموع، دورهٔ شمارش، رفتار در حد، گیرندهٔ هشدار، و شخص مجاز برای بالا بردن.
- **تطبیق:** پیش از فراخوانی حداکثر هزینهٔ ممکن را نگه دارید و پس از آن اصلاح کنید. تلاش دوباره، فراخوانی پنهان، ابزار و ایجنت فرزند را در همان بودجه بشمارید. حد ورودی، خروجی، زمان و مرحله را در کد سرور بگذارید. ایجنتی را که بدون پیشرفت تکرار می‌کند متوقف کنید. با پایان درخواست کار باقی‌مانده را لغو کنید. اگر مصرف قابل بررسی نیست، کار پرهزینهٔ جدید را مطابق SEC-001-012 رد کنید. در صورت امکان حد مصرف ارائه‌دهنده هم بگذارید.
- **آزمایش‌ها:**
  - `P1` درخواست عادی در داخل هر حد تأییدشده پایان می‌یابد.
  - `N1` یک درخواست بیشتر از هر حد، حتی در اجرای هم‌زمان، متوقف می‌شود.
  - `N2` حلقهٔ شبیه‌سازی‌شدهٔ ایجنت در تعداد تأییدشدهٔ مرحله و ابزار متوقف می‌شود.
  - `N3` تلاش دوباره، مدل جایگزین و ایجنت فرزند از بودجهٔ مشترک نمی‌گذرند.
  - `N4` درخواست متوقف فراخوانی mock ارائه‌دهنده یا ابزار دیگری نمی‌سازد.
  - `N5` خرابی محل ثبت مصرف کار پولی نامحدود را اجازه نمی‌دهد.

### SEC-021-010 — Model, dataset and AI supply chain integrity / درستی مدل، مجموعهٔ معلومات و زنجیرهٔ تأمین هوش مصنوعی

**Baseline / سطح پایه:** Medium (approved / تأییدشده) — a changed model or dataset can change behavior or carry unsafe code. / مدل یا معلومات تغییریافته می‌تواند رفتار را عوض کند یا کد غیرمصون داشته باشد.

#### English

- **Requirement:** Models, datasets, prompts, plugins and tool servers must come from approved sources, have a recorded version and pass a review before use or change.
- **Applies when:** The project uses a model, dataset, plugin, tool server or saved prompt.
- **Audit:** Compare source, publisher, hash, version and license with the approved record. Look for automatic updates, file formats that run code when opened and unknown training or evaluation data. Do not open an untrusted model file.
- **Project settings:** Approved sources and formats, owner, version rule, integrity check, tests after a change, and return version. Follow SEC-014 for packages.

#### دری

- **نیازمندی:** مدل، مجموعهٔ معلومات، prompt، plugin و سرور ابزار باید از منبع تأییدشده بیاید، نسخهٔ ثبت‌شده داشته باشد و پیش از استفاده یا تغییر مرور شود.
- **زمان کاربرد:** زمانی که پروژه مدل، مجموعهٔ معلومات، plugin، سرور ابزار یا prompt ذخیره‌شده دارد.
- **بررسی:** منبع، ناشر، هش، نسخه و مجوز را با ثبت تأییدشده مقایسه کنید. به‌روزرسانی خودکار، قالبی که هنگام بازشدن کد اجرا می‌کند و معلومات نامعلوم آموزش یا ارزیابی را جستجو کنید. فایل مدل غیرقابل اعتماد را باز نکنید.
- **تنظیمات پروژه:** منبع و قالب تأییدشده، مالک، قانون نسخه، بررسی integrity، آزمایش پس از تغییر، و نسخهٔ بازگشت. برای بسته SEC-014 را رعایت کنید.

### SEC-021-011 — Harmful or misleading output, user disclosure and fallback / خروجی زیان‌آور یا گمراه‌کننده، اطلاع کاربر و جایگزین

**Baseline / سطح پایه:** Medium (approved / تأییدشده) — a confident answer can still be wrong or harmful. / پاسخ مطمئن هم می‌تواند نادرست یا زیان‌آور باشد.

#### English

- **Requirement:** The project must tell users when it is important to know that they are using AI, provide approved human help and have safe behavior for harmful output or provider failure. AI output alone must not make a high-impact decision about a person.
- **Applies when:** Users see or are affected by AI output.
- **Audit:** Test notice, reporting, support, source display and provider failure in English and Dari where supported. Look for medical, legal, money, job or safety decisions made without the approved human review. Check that important claims are compared with an approved source before the project acts on them.
- **Project settings:** Notice text, forbidden content, high-impact decisions, human reviewer, reporting path, fallback, and known limits. Do not promise that answers are always correct.

#### دری

- **نیازمندی:** پروژه باید در جای مهم به کاربر بگوید که از هوش مصنوعی استفاده می‌کند، کمک انسانی تأییدشده بدهد و برای خروجی زیان‌آور یا خرابی ارائه‌دهنده رفتار مصون داشته باشد. خروجی هوش مصنوعی به‌تنهایی نباید تصمیم پرتأثیر دربارهٔ شخص بگیرد.
- **زمان کاربرد:** زمانی که کاربر خروجی هوش مصنوعی را می‌بیند یا از آن متأثر می‌شود.
- **بررسی:** اطلاع، گزارش، پشتیبانی، نمایش منبع و خرابی ارائه‌دهنده را در انگلیسی و دری پشتیبانی‌شده آزمایش کنید. تصمیم صحی، حقوقی، پولی، کاری یا مصونیتی بدون مرور انسانی تأییدشده را جستجو کنید. ببینید که ادعای مهم پیش از اقدام پروژه با منبع تأییدشده مقایسه می‌شود.
- **تنظیمات پروژه:** متن اطلاع، محتوای ممنوع، تصمیم پرتأثیر، مرورکنندهٔ انسانی، راه گزارش، جایگزین، و محدودیت شناخته‌شده. وعده ندهید که پاسخ همیشه درست است.

### SEC-021-012 — AI security testing, monitoring and emergency shutdown / آزمایش امنیتی، نظارت و خاموش‌کردن اضطراری هوش مصنوعی

**Baseline / سطح پایه:** High (approved / تأییدشده) — AI behavior can change even when the application code does not. / رفتار هوش مصنوعی بدون تغییر کد برنامه هم می‌تواند عوض شود.

#### English

- **Requirement:** The project must run approved AI security tests after a model, prompt, data or tool change, watch for misuse and be able to turn off an AI feature or tool quickly.
- **Applies when:** The project has an AI feature in use or testing.
- **Audit:** Check test versions, repeated runs, failures, alerts and the last shutdown practice. Look for tests with only polite questions, a changed provider model with no new tests and a stop button that leaves background agents running.
- **Project settings:** Required tests and runs, failure rule, alerts, reviewer, shutdown owner and target time, minimum service, and rule for turning it on again.
- **Implementation:** Keep versioned tests for injection, data access, tools, output, limits and normal use. Run fixed simulated answers on each change. Run approved real-model tests several times and report every failure. Record denials, tool results, limits and versions without full private prompts. Create a server-side switch for each feature and tool that also stops queued work. Follow SEC-020 for an incident. A person approves turning the feature on again.
- **Tests:**
  - `P1` Normal tests pass, and an approved change records its versions and results.
  - `N1` A synthetic model, prompt or tool change without its required tests cannot be released.
  - `N2` A simulated misuse event creates the approved alert without private prompt text.
  - `N3` The switch stops new calls and queued tools within the approved time, while unrelated functions continue.
  - `N4` An old client or unapproved user cannot turn the feature back on.

#### دری

- **نیازمندی:** پروژه باید پس از تغییر مدل، prompt، معلومات یا ابزار آزمایش امنیتی تأییدشده را اجرا، سوءاستفاده را نظارت و قابلیت یا ابزار را سریع خاموش کرده بتواند.
- **زمان کاربرد:** زمانی که پروژه قابلیت هوش مصنوعی در استفاده یا آزمایش دارد.
- **بررسی:** نسخهٔ آزمایش، اجرای تکراری، ناکامی، هشدار و آخرین تمرین خاموش‌کردن را ببینید. آزمایش تنها با سؤال مؤدبانه، مدل تغییریافتهٔ ارائه‌دهنده بدون آزمایش جدید و دکمهٔ توقفی را که ایجنت پس‌زمینه را فعال می‌گذارد جستجو کنید.
- **تنظیمات پروژه:** آزمایش و تعداد اجرای لازم، قانون ناکامی، هشدار، مرورکننده، مسئول و زمان خاموش‌کردن، حداقل خدمت، و قانون فعال‌کردن دوباره.
- **تطبیق:** آزمایش نسخه‌دار تزریق، دسترسی معلومات، ابزار، خروجی، حد و استفادهٔ عادی را نگه دارید. در هر تغییر پاسخ ثابت شبیه‌سازی‌شده را اجرا کنید. آزمایش تأییدشدهٔ مدل واقعی را چند بار اجرا و هر ناکامی را گزارش دهید. رد، نتیجهٔ ابزار، حد و نسخه را بدون prompt کامل خصوصی ثبت کنید. برای هر قابلیت و ابزار کلید خاموش‌کردن سمت سرور بسازید که کار صف را هم متوقف کند. برای رویداد SEC-020 را رعایت کنید. شخص فعال‌کردن دوباره را تأیید می‌کند.
- **آزمایش‌ها:**
  - `P1` آزمایش عادی موفق می‌شود و تغییر تأییدشده نسخه و نتیجه را ثبت می‌کند.
  - `N1` تغییر ساختگی مدل، prompt یا ابزار بدون آزمایش لازم نشر شده نمی‌تواند.
  - `N2` سوءاستفادهٔ شبیه‌سازی‌شده بدون متن خصوصی prompt هشدار تأییدشده می‌سازد.
  - `N3` کلید در زمان تأییدشده فراخوانی جدید و ابزار صف را متوقف می‌کند و وظیفهٔ نامرتبط ادامه می‌یابد.
  - `N4` برنامهٔ قدیمی یا کاربر تأییدنشده قابلیت را دوباره فعال کرده نمی‌تواند.
