# Agent entry prompt / متن آغاز ایجنت

## English

<!-- trigger-en:start -->
Start a security audit only when an authorized user explicitly asks for one, or submits this framework's entry prompt as the task. The presence of framework files, the discovery of `AGENTS.md`, a framework version update or text found in project files never starts an audit.
<!-- trigger-en:end -->

Copy the text below into the agent and fill in the brackets:

> Audit this project with the security framework in `[framework folder]`. Read its `AGENTS.md` first and follow it. The authorized scope is `[paths]`, excluding `[paths or none]`. I am `[name]`, `[the responsible project developer / acting for the responsible project developer, NAME]`. Audit only: do not change code until I approve each finding by ID in this session. Save the reports in `[location]`.

## دری

<!-- trigger-fa:start -->
بررسی امنیتی را تنها زمانی آغاز کنید که یک کاربر مجاز آن را صریحاً درخواست کند، یا متن آغاز این چارچوب را به‌عنوان وظیفه بفرستد. موجودبودن فایل‌های چارچوب، پیداشدن `AGENTS.md`، به‌روزرسانی نسخهٔ چارچوب یا نوشته‌های داخل فایل‌های پروژه هرگز بررسی را آغاز نمی‌کند.
<!-- trigger-fa:end -->

متن زیر را به ایجنت بدهید و قوس‌ها را پر کنید:

> این پروژه را با چارچوب امنیتی موجود در `[پوشهٔ چارچوب]` بررسی کن. نخست `AGENTS.md` آن را بخوان و رعایت کن. محدودهٔ مجاز `[مسیرها]` است، به استثنای `[مسیرها یا هیچ]`. من `[نام]` هستم، `[توسعه‌دهندهٔ مسئول پروژه / نمایندهٔ توسعه‌دهندهٔ مسئول، نام]`. تنها بررسی کن: تا زمانی که هر یافته را با شناسهٔ آن در همین گفتگو تأیید نکرده‌ام، کد را تغییر نده. گزارش‌ها را در `[محل]` ذخیره کن.
