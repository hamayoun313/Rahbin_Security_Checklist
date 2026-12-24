# Security audit / بررسی امنیتی

## English

1. **Confirm the trigger** in [AGENTS.md](../AGENTS.md). Record `explicit_request`, `entry_prompt` or `easy_start`. For `easy_start`, wait until the developer confirms the start.
2. **Confirm the scope.** Record the project, authorized paths, exclusions, branch, commit, uncommitted changes and framework version. After an easy start, use the defaults in `AGENTS.md` unless the developer already gave different ones. If the target or scope is still unclear, ask before reading further.
3. **Find the real stack.** Read the code, configuration, dependency files and tests. Do not assume a technology from the project name.
4. **List every input** an outsider or user can control: routes and their parameters, uploads, webhooks, messages, imports, scheduled jobs that read outside data, and command arguments. Include alternative routes, old versions, background jobs and admin tools. Give each an ID and follow it to where it is used, including after it is stored. Before the audit ends, record one result for each:
   - `finding`: link the finding
   - `safe`: give the evidence, such as the file and line of the protection
   - `not_checked`: give the reason
5. **Assess every control** in each written module and give it one status:
   - `compliant`: evidence shows the requirement is met
   - `noncompliant`: link at least one finding
   - `not_applicable`: give the reason
   - `unable_to_verify`: say what is missing
6. **List each missing limit** and ask the responsible project developer for it. A control with a `pending` limit cannot be compliant.
7. **Write separate findings.** Each has an ID, linked controls, evidence, affected parts, impact, [severity](../guides/severity-scoring.md), proposed fix and required tests. One control may have several findings. Also record:
   - **Proof level:** `tested` if a safe local test showed the problem, or `code_only` if it was only seen in code or configuration. Never present `code_only` as proven.
   - **Exposure:** can it be reached, can an attacker control it, and what would they gain? Use `unknown` when unsure. These answers guide severity. They never remove a finding: a missing required control is still reported.
8. **Search for the same mistake** across the whole authorized scope after confirming a finding. Record how you searched. Each separate instance gets its own finding and its own approval.
9. **Report gaps in coverage**, including modules marked `planned` and inputs marked `not_checked`.
10. **Complete these required checks.** Record each linked control as `compliant`, `noncompliant`, `not_applicable` or `unable_to_verify`:
    - an in-depth audit of every applicable control in scope
    - every vulnerability identified and listed with an ID and topic
    - API rate limiting on the server, including [SEC-001](../standards/SEC-001-rate-limiting.md)
    - security honeypots that detect suspicious activity and log only approved attacker information, [SEC-016-011](../standards/SEC-016-logging-alerts.md)
    - security alerts shown directly in the admin panel, [SEC-016-010](../standards/SEC-016-logging-alerts.md)

**Urgent findings.** Stop and report immediately, with secrets redacted. Give the evidence, affected parts, uncertainty and smallest proposed fix. Follow [Approval](finding-approval.md) for an emergency fix, then resume the audit.

After the audit is complete, present the findings in the phases in [Approval](finding-approval.md), each with its ID and topic. Guide the developer to the next phase. Identify and list every vulnerability first. Fix only after the finding and its side effects are approved. Do not change code until then.

Read files and run safe local checks only. Use synthetic data. Do not change project code during the audit.

## دری

1. **دلیل آغاز را تأیید کنید** مطابق [AGENTS.md](../AGENTS.md). مقدار `explicit_request`، `entry_prompt` یا `easy_start` را ثبت کنید. برای `easy_start` تا تأیید آغاز توسط توسعه‌دهنده صبر کنید.
2. **محدوده را مشخص کنید.** پروژه، مسیرهای مجاز، استثناها، برنچ، کامیت، تغییرات ثبت‌نشده و نسخهٔ چارچوب را ثبت کنید. پس از آغاز آسان، اگر توسعه‌دهنده مقدار دیگری نداده باشد، پیش‌فرض‌های `AGENTS.md` را به کار ببرید. اگر هدف یا محدوده هنوز روشن نیست، پیش از ادامهٔ خواندن بپرسید.
3. **تکنالوژی واقعی را پیدا کنید.** کد، تنظیمات، فایل‌های وابستگی و آزمایش‌ها را بخوانید. از روی نام پروژه حدس نزنید.
4. **هر ورودی را فهرست کنید** که کاربر یا شخص بیرونی می‌تواند کنترول کند: مسیرها و پارامترهای آن‌ها، بارگذاری‌ها، webhookها، پیام‌ها، واردکردن معلومات، کارهای زمان‌بندی‌شده‌ای که معلومات بیرونی می‌خوانند و آرگومان‌های دستور. مسیرهای بدیل، نسخه‌های قدیمی، کارهای پس‌زمینه و ابزارهای مدیریتی را هم شامل کنید. به هر کدام شناسه بدهید و آن را تا محل استفاده، حتی پس از ذخیره، دنبال کنید. پیش از پایان بررسی، برای هر کدام یک نتیجه ثبت کنید:
   - `finding`: یافته را وصل کنید
   - `safe`: شواهد را بدهید، مانند فایل و سطر محافظت
   - `not_checked`: دلیل را بنویسید
5. **هر کنترول را ارزیابی کنید** و یک وضعیت بدهید:
   - `compliant`: شواهد نشان می‌دهد نیازمندی برآورده شده است
   - `noncompliant`: حداقل یک یافته را وصل کنید
   - `not_applicable`: دلیل را بنویسید
   - `unable_to_verify`: بگویید چه چیزی موجود نیست
6. **هر محدودیت نامعلوم را فهرست کنید** و از توسعه‌دهندهٔ مسئول بپرسید. کنترولی که محدودیت `pending` دارد نمی‌تواند compliant باشد.
7. **یافته‌ها را جداگانه بنویسید.** هر یافته شناسه، کنترول‌های مرتبط، شواهد، بخش‌های متأثر، تأثیر، [شدت خطر](../guides/severity-scoring.md)، اصلاح پیشنهادی و آزمایش‌های لازم دارد. یک کنترول می‌تواند چند یافته داشته باشد. این موارد را هم ثبت کنید:
   - **سطح اثبات:** `tested` اگر آزمایش محلی مصون مشکل را نشان داد، یا `code_only` اگر تنها در کد یا تنظیمات دیده شد. هرگز `code_only` را ثابت‌شده معرفی نکنید.
   - **در معرض بودن:** آیا قابل دسترس است، آیا مهاجم می‌تواند آن را کنترول کند و چه چیزی به دست می‌آورد؟ اگر مطمئن نیستید `unknown` بنویسید. این پاسخ‌ها به تعیین شدت کمک می‌کنند. آن‌ها هرگز یافته را حذف نمی‌کنند: نبود کنترول لازم باز هم گزارش می‌شود.
8. **همان اشتباه را جستجو کنید** در تمام محدودهٔ مجاز، پس از تأیید یک یافته. روش جستجو را ثبت کنید. هر مورد جداگانه یافته و تأیید جداگانه می‌گیرد.
9. **کمبود پوشش را گزارش دهید**، به‌شمول معیارهایی که وضعیت `planned` و ورودی‌هایی که نتیجهٔ `not_checked` دارند.
10. **این بررسی‌های لازم را کامل کنید.** هر کنترول مرتبط را با وضعیت `compliant`، `noncompliant`، `not_applicable` یا `unable_to_verify` ثبت کنید:
    - بررسی عمیق هر کنترول قابل اجرا در محدوده
    - هر آسیب‌پذیری شناسایی و با شناسه و موضوع فهرست شده باشد
    - محدودیت درخواست API در سرور، به‌شمول [SEC-001](../standards/SEC-001-rate-limiting.md)
    - تلهٔ امنیتی (honeypot) که فعالیت مشکوک را تشخیص دهد و تنها معلومات تأییدشدهٔ مهاجم را ثبت کند، [SEC-016-011](../standards/SEC-016-logging-alerts.md)
    - هشدار امنیتی که مستقیم در پنل مدیر نشان داده شود، [SEC-016-010](../standards/SEC-016-logging-alerts.md)

**یافته‌های عاجل.** توقف کنید و فوراً گزارش دهید و اسرار را پنهان کنید. شواهد، بخش‌های متأثر، میزان عدم اطمینان و کوچک‌ترین اصلاح پیشنهادی را بنویسید. برای اصلاح اضطراری، [روند تأیید](finding-approval.md) را رعایت کنید و سپس بررسی را ادامه دهید.

پس از تکمیل بررسی، یافته‌ها را در مرحله‌های [روند تأیید](finding-approval.md)، هر کدام با شناسه و موضوع، ارائه کنید. توسعه‌دهنده را به مرحلهٔ بعدی راهنمایی کنید. نخست هر آسیب‌پذیری را شناسایی و فهرست کنید. اصلاح تنها پس از تأیید یافته و اثرات جانبی آن انجام شود. تا آن زمان کد را تغییر ندهید.

تنها فایل‌ها را بخوانید و بررسی‌های محلی مصون را اجرا کنید. از معلومات ساختگی استفاده کنید. در جریان بررسی، کد پروژه را تغییر ندهید.
