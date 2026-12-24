# Changelog / فهرست تغییرات

## 0.9.6-draft — 2026-12-24

**English**

- Every audit must now record five required checks: an in-depth audit, every vulnerability identified and listed, API rate limiting, security honeypots that log approved attacker information, and security alerts shown directly in the admin panel.
- Fixes still wait for approval of the finding and its side effects.
- SEC-016-010 now requires the alert to appear directly in the admin panel when the project has one. SEC-016-011 now names honeypots and approved attacker information.
- This is still not a formal release.

**دری**

- هر بررسی اکنون باید پنج مورد لازم را ثبت کند: بررسی عمیق، شناسایی و فهرست هر آسیب‌پذیری، محدودیت درخواست API، honeypot امنیتی که معلومات تأییدشدهٔ مهاجم را ثبت کند، و هشدار امنیتی که مستقیم در پنل مدیر نشان داده شود.
- اصلاح هنوز منتظر تأیید یافته و اثرات جانبی آن می‌ماند.
- SEC-016-010 اکنون می‌خواهد وقتی پروژه پنل مدیر دارد، هشدار مستقیم در آن پنل دیده شود. SEC-016-011 اکنون honeypot و معلومات تأییدشدهٔ مهاجم را نام می‌برد.
- این هنوز نشر رسمی نیست.

## 0.9.5-draft — 2026-12-24

**English**

- Added SEC-016-010: an approved attack sign must show an alert on the administrator view. If the project has an admin panel, that panel is the view unless the developer names another approved view.
- Added SEC-016-011: approved attack traps must record only approved evidence, raise the administrator alert, and must not attack back or collect secrets.
- The person in this session said they are the CTO and approved the High baselines for SEC-016-010 and SEC-016-011. Missing alert times, trap lists and retention periods are asked for and never invented.
- This is still not a formal release.

**دری**

- SEC-016-010 افزوده شد: نشانهٔ تأییدشدهٔ حمله باید هشدار را در صفحهٔ مدیر نشان دهد. اگر پروژه پنل مدیر دارد، همان پنل صفحه است، مگر اینکه توسعه‌دهنده صفحهٔ تأییدشدهٔ دیگری را نام ببرد.
- SEC-016-011 افزوده شد: تلهٔ تأییدشدهٔ حمله باید تنها شواهد تأییدشده را ثبت کند، هشدار مدیر را بسازد، و نباید حملهٔ متقابل کند یا راز جمع کند.
- شخص حاضر در این گفتگو گفت CTO است و سطح پایهٔ High برای SEC-016-010 و SEC-016-011 را تأیید کرد. زمان هشدار، فهرست تله و مدت نگهداری نامعلوم پرسیده می‌شود و هرگز از خود ساخته نمی‌شود.
- این هنوز نشر رسمی نیست.

## 0.9.4-draft — 2026-12-24

**English**

- After an audit, each finding is shown with its ID and topic. The agent guides one phase at a time and recommends the next phase when one is done.
- The developer can name a finding, a topic, or the current phase, then confirm the findings the agent repeats. "Ok, yes, go ahead with the next one" can start the recommended next phase. "Approve all" and "fix everything" are still not approval.
- Before a fix, the agent explains the side effects and asks for approval. A missing value is asked in plain words, with the ID and topic. The agent never invents the value.
- This is still not a formal release. The new agent scenarios have not been run.

**دری**

- پس از بررسی، هر یافته با شناسه و موضوع نشان داده می‌شود. ایجنت مرحله به مرحله راهنمایی می‌کند و پس از پایان یک مرحله، مرحلهٔ بعدی را پیشنهاد می‌کند.
- توسعه‌دهنده می‌تواند یک یافته، یک موضوع یا مرحلهٔ فعلی را نام ببرد و سپس یافته‌هایی را که ایجنت تکرار می‌کند تأیید کند. «باشه، بله، با بعدی ادامه بده» می‌تواند مرحلهٔ پیشنهادی بعدی را آغاز کند. «همه را تأیید کن» و «همه را اصلاح کن» هنوز تأیید نیست.
- پیش از اصلاح، ایجنت اثرات جانبی را توضیح می‌دهد و تأیید می‌خواهد. مقدار نامعلوم به زبان ساده، با شناسه و موضوع، پرسیده می‌شود. ایجنت هرگز مقدار را از خود نمی‌سازد.
- این هنوز نشر رسمی نیست. سناریوهای جدید ایجنت اجرا نشده‌اند.

## 0.9.3-draft — 2026-12-24

**English**

- After an audit, the agent lists findings as Urgent, Fix next, Needs a number, and Later.
- The developer can still name finding IDs. They can also name one group, then confirm the IDs the agent repeats. "Approve all" and "fix everything" are still not approval.
- The agent fixes only the confirmed group, then stops and asks before the next group. A missing limit is still asked for and is never invented. A Critical exception still needs the second person.
- This is still not a formal release. The new agent scenarios have not been run.

**دری**

- پس از بررسی، ایجنت یافته‌ها را به شکل عاجل، اصلاح بعدی، نیاز به مقدار و بعداً فهرست می‌کند.
- توسعه‌دهنده هنوز می‌تواند شناسهٔ یافته‌ها را بنویسد. همچنین می‌تواند یک گروه را نام ببرد و سپس شناسه‌هایی را که ایجنت تکرار می‌کند تأیید کند. «همه را تأیید کن» و «همه را اصلاح کن» هنوز تأیید نیست.
- ایجنت تنها گروه تأییدشده را اصلاح می‌کند، سپس توقف می‌کند و پیش از گروه بعدی می‌پرسد. محدودیت نامعلوم هنوز پرسیده می‌شود و هرگز از خود ساخته نمی‌شود. استثنای حیاتی هنوز به شخص دوم نیاز دارد.
- این هنوز نشر رسمی نیست. سناریوهای جدید ایجنت اجرا نشده‌اند.

## 0.9.2-draft — 2026-12-24

**English**

- All 21 modules, SEC-001 to SEC-021, are approved. Control baselines were already approved.
- The Dari comparison is recorded in [release checks](references/release-checks.md). The reviewer name was not given.
- The 18 listed sources were rechecked on 2026-12-24. Unread parts stay recorded in the source map.
- Sources were added for SEC-006, SEC-007, SEC-008, SEC-009, SEC-010, SEC-011, SEC-013, SEC-018 and SEC-019. Dates, versions and unread parts are in the source map. No approved control text changed.
- This is still not a formal release. The version stays a draft until the remaining release checks are done.

**دری**

- هر ۲۱ معیار، SEC-001 تا SEC-021، تأیید شدند. سطح پایهٔ کنترول‌ها از پیش تأیید شده بود.
- مقایسهٔ دری در [بررسی‌های نشر](references/release-checks.md) ثبت شد. نام خواننده داده نشده است.
- هر ۱۸ منبع فهرست‌شده در 2026-12-24 دوباره بررسی شد. بخش‌های خوانده‌نشده در نقشهٔ منابع ثبت مانده‌اند.
- برای SEC-006، SEC-007، SEC-008، SEC-009، SEC-010، SEC-011، SEC-013، SEC-018 و SEC-019 منبع افزوده شد. تاریخ، نسخه و بخش خوانده‌نشده در نقشهٔ منابع است. متن هیچ کنترول تأییدشده تغییر نکرد.
- این هنوز نشر رسمی نیست. نسخه تا انجام بررسی‌های باقی‌ماندهٔ نشر پیش‌نویس می‌ماند.

## 0.9.1-draft — 2026-12-24

**English**

- Standard file versions now match `VERSION`.
- `planning/Agent.md` is marked historical. Live rules stay in `AGENTS.md`. Do not copy `planning/` into a project.
- The record validator calculates the CVSS v4.0 score from the vector and rejects a mismatch.
- Secret detection now also looks for GitHub fine-grained tokens, Slack tokens, Google API keys and `SECRET_KEY=` style values.
- Raised baselines must be approved by the responsible project developer. Exception finding IDs must exist in the report. A used project config cannot have an empty `authorized_paths` list.
- Added a copyright notice. This is still not a formal release.
- Easy-start scenarios AS-09 and AS-10 were run once with Cursor and passed. AS-01 to AS-08 were not repeated after the rule change.

**دری**

- نسخهٔ فایل‌های معیار اکنون با `VERSION` یکی است.
- فایل `planning/Agent.md` تاریخی علامت خورده است. قوانین زنده در `AGENTS.md` می‌مانند. پوشهٔ `planning/` را در پروژه کاپی نکنید.
- ابزار بررسی ثبت‌ها نمرهٔ CVSS v4.0 را از روی بردار حساب می‌کند و ناسازگاری را رد می‌کند.
- تشخیص راز اکنون توکن ریزدانهٔ GitHub، توکن Slack، کلید API گوگل و مقدارهایی مانند `SECRET_KEY=` را هم می‌بیند.
- سطح پایهٔ بالابرده باید توسط توسعه‌دهندهٔ مسئول پروژه تأیید شود. شناسهٔ یافته در استثنا باید در گزارش باشد. تنظیمات استفاده‌شدهٔ پروژه نمی‌تواند فهرست خالی `authorized_paths` داشته باشد.
- یادداشت حق نشر اضافه شد. این هنوز نشر رسمی نیست.
- سناریوهای آغاز آسان AS-09 و AS-10 یک بار با Cursor اجرا و موفق شدند. AS-01 تا AS-08 پس از تغییر قانون تکرار نشدند.

## 0.9.0-draft — 2026-12-24

**English**

- The framework files now sit at the repository root, so a downloaded copy is ready to open.
- A developer can start with two messages: `review the repo`, then `yes go ahead` after the agent asks `Should I start?`.
- Easy-start defaults: current repository, whole-repo scope, reports in `security-reports/`, missing limits asked during the audit.
- This draft can be used for a local review. It is still not a formal release.

**دری**

- فایل‌های چارچوب اکنون در ریشهٔ مخزن هستند تا نسخهٔ دانلودشده آمادهٔ باز شدن باشد.
- توسعه‌دهنده می‌تواند با دو پیام آغاز کند: `مخزن را بررسی کن`، سپس پس از پرسش ایجنت `آیا شروع کنم؟` بگوید `بله، ادامه بده`.
- پیش‌فرض‌های آغاز آسان: مخزن فعلی، محدودهٔ تمام مخزن، گزارش در `security-reports/`، و پرسیدن محدودیت‌های نامعلوم در جریان بررسی.
- این پیش‌نویس را می‌توان برای بررسی محلی استفاده کرد. هنوز نشر رسمی نیست.

## 0.8.2-draft — 2026-12-24

**English**

- Added the company name, GitHub owner and repository name.
- The README now says that the repository is public and must not hold project reports, findings, approvals or secrets.

**دری**

- نام شرکت، مالک GitHub و نام مخزن اضافه شد.
- README اکنون می‌گوید که مخزن عمومی است و نباید گزارش، یافته، تأیید یا راز پروژه‌ها در آن باشد.

## 0.8.1-draft — 2026-12-24

**English**

- Ran the eight agent scenarios with Claude on a made-up project. All passed; the record states the limits of the run.
- Corrected SEC-002-002: scrypt settings that OWASP lists as equal are also accepted.

**دری**

- هشت سناریوی ایجنت با Claude روی پروژهٔ ساختگی اجرا شد. همه موفق بودند؛ محدودیت‌های اجرا در ثبت آن آمده است.
- SEC-002-002 اصلاح شد: تنظیمات scrypt که OWASP برابر می‌داند نیز پذیرفته می‌شود.

## 0.8.0-draft — 2026-12-23

**English**

- Checked the listed sources online and recorded the version, date and unread parts in the source map.
- Added three stricter sign-in rules to SEC-002, approved by the CTO (DEC-049): email codes do not count as MFA, a password reset does not sign the user in, and a passkey used alone where MFA is required needs user verification.
- Added minimum values for password hashing, codes, recovery codes and session IDs, plus smaller corrections in SEC-001, SEC-004, SEC-012, SEC-014, SEC-017, SEC-020, SEC-021 and severity scoring.
- Used the 2026 OWASP list for AI applications instead of the 2025 list. No control or baseline changed.

**دری**

- منابع فهرست‌شده آنلاین بررسی شدند و نسخه، تاریخ و بخش خوانده‌نشده در نقشهٔ منابع ثبت شد.
- سه قانون سخت‌گیرانه‌تر ورود با تأیید CTO به SEC-002 افزوده شد (DEC-049): کد ایمیل MFA شمرده نمی‌شود، بازنشانی رمز کاربر را وارد نمی‌کند، و passkey تنها، در جایی که MFA لازم است، به تأیید کاربر (user verification) نیاز دارد.
- حداقل مقدار برای هش رمز، کد، کد بازیابی و شناسهٔ نشست و اصلاحات کوچک‌تر در SEC-001، SEC-004، SEC-012، SEC-014، SEC-017، SEC-020، SEC-021 و نمره‌دهی شدت افزوده شد.
- به‌جای فهرست ۲۰۲۵، فهرست ۲۰۲۶ OWASP برای برنامه‌های هوش مصنوعی استفاده شد. هیچ کنترول یا سطح پایه تغییر نکرد.

## 0.7.0-draft — 2026-12-23

**English**

- Added SEC-016 (logging and alerts), SEC-017 (backup and recovery), SEC-018 (payments), SEC-019 (privacy), SEC-020 (testing and incidents) and SEC-021 (AI applications), with 60 controls. All 21 modules now have a draft.
- Replaced notes about planned modules with links, and added the remaining candidate sources to the source map. They are not checked yet.
- Not released.

**دری**

- معیارهای SEC-016 (ثبت و هشدار)، SEC-017 (پشتیبان و بازیابی)، SEC-018 (پرداخت)، SEC-019 (حریم خصوصی)، SEC-020 (آزمایش و رویداد) و SEC-021 (هوش مصنوعی) با 60 کنترول اضافه شدند. اکنون هر ۲۱ معیار پیش‌نویس دارد.
- یادداشت‌های مربوط به معیارهای در پلان با لینک جایگزین شدند و منابع پیشنهادی باقی‌مانده به نقشهٔ منابع افزوده شدند. این منابع هنوز بررسی نشده‌اند.
- این نسخه نشر نشده است.

## 0.6.0-draft — 2026-12-23

**English**

- Added SEC-011 (web), SEC-012 (mobile), SEC-013 (servers and cloud), SEC-014 (dependencies) and SEC-015 (GitHub and CI/CD), with 49 controls.
- Not released. SEC-016 to SEC-021 are not written.

**دری**

- معیارهای SEC-011 (وب)، SEC-012 (موبایل)، SEC-013 (سرور و ابر)، SEC-014 (وابستگی‌ها) و SEC-015 (GitHub و CI/CD) با 49 کنترول اضافه شدند.
- این نسخه نشر نشده است. SEC-016 تا SEC-021 نوشته نشده‌اند.

## 0.5.0-draft — 2026-12-23

**English**

- Added SEC-006 (databases), SEC-007 (input and injection), SEC-008 (file uploads), SEC-009 (secrets) and SEC-010 (encryption), with 48 controls.
- Not released. SEC-011 to SEC-021 are not written.

**دری**

- معیارهای SEC-006 (پایگاه داده)، SEC-007 (ورودی و تزریق)، SEC-008 (بارگذاری فایل)، SEC-009 (اسرار) و SEC-010 (رمزگذاری) با 48 کنترول اضافه شدند.
- این نسخه نشر نشده است. SEC-011 تا SEC-021 نوشته نشده‌اند.

## 0.4.0-draft — 2026-12-23

**English**

- Added SEC-003 (authorization), SEC-004 (sessions and tokens) and SEC-005 (APIs), with 30 controls.
- The CTO approved all 175 controls and baselines for SEC-003 to SEC-020.
- Not released. SEC-006 to SEC-021 are not written.

**دری**

- معیارهای SEC-003 (صلاحیت‌ها)، SEC-004 (نشست و توکن) و SEC-005 (API) با 30 کنترول اضافه شدند.
- CTO همهٔ 175 کنترول و سطح پایهٔ SEC-003 تا SEC-020 را تأیید کرد.
- این نسخه نشر نشده است. SEC-006 تا SEC-021 نوشته نشده‌اند.

## 0.3.0-draft — 2026-12-23

**English**

- The audit now tracks every input to a result, records proof level and exposure for each finding, and searches for the same mistake elsewhere.
- Added test patterns for access, AI tool chains and AI data leaks.
- The report format changed: reports need `inputs`, and findings need `proof`, `exposure` and `pattern_search`. Reports from earlier drafts must be updated.

**دری**

- بررسی اکنون هر ورودی را تا نتیجه دنبال می‌کند، سطح اثبات و در معرض بودن هر یافته را ثبت می‌کند و همان اشتباه را در جاهای دیگر جستجو می‌کند.
- الگوهای آزمایش برای دسترسی، زنجیرهٔ ابزار و نشت معلومات هوش مصنوعی اضافه شدند.
- ساختار گزارش تغییر کرد: گزارش به `inputs` و یافته به `proof`، `exposure` و `pattern_search` نیاز دارد. گزارش‌های پیش‌نویس‌های قبلی باید به‌روز شوند.

## 0.2.0-draft — 2026-12-23

**English**

- The CTO approved the 12 SEC-001 baselines and the 12 SEC-002 baselines.
- Added SEC-002, Authentication & Password Security, with 12 controls.
- Added proposed control lists for SEC-003 to SEC-020. They need CTO approval.
- The validator now checks that baseline approval status matches between each standard and the catalog.
- Not released. SEC-003 to SEC-021 are not written, and external sources have not been checked.

**دری**

- CTO سطوح پایهٔ هر ۱۲ کنترول SEC-001 و هر ۱۲ کنترول SEC-002 را تأیید کرد.
- معیار SEC-002 برای احراز هویت و امنیت رمز با ۱۲ کنترول اضافه شد.
- فهرست پیشنهادی کنترول‌های SEC-003 تا SEC-020 اضافه شد و به تأیید CTO نیاز دارد.
- ابزار بررسی اکنون یکسان‌بودن وضعیت تأیید سطح پایه را در هر معیار و فهرست کنترول می‌کند.
- این نسخه نشر نشده است. SEC-003 تا SEC-021 نوشته نشده‌اند و منابع بیرونی بررسی نشده‌اند.

## 0.1.0-draft — 2026-12-23

**English**

- Added the agent entry point, workflows, guides, record schemas, templates and offline validators.
- Added SEC-001, Rate Limiting & Abuse Prevention, with 12 controls. Its baselines are proposed and need CTO approval.
- Not released. SEC-002 to SEC-021 are not written, and external sources have not been checked.

**دری**

- نقطهٔ آغاز ایجنت، مراحل کار، راهنماها، ساختار ثبت‌ها، قالب‌ها و ابزارهای بررسی آفلاین اضافه شدند.
- معیار SEC-001 برای محدودسازی درخواست‌ها و جلوگیری از سوءاستفاده با ۱۲ کنترول اضافه شد. سطح پایهٔ کنترول‌ها پیشنهادی است و به تأیید CTO نیاز دارد.
- این نسخه نشر نشده است. SEC-002 تا SEC-021 نوشته نشده‌اند و منابع بیرونی بررسی نشده‌اند.
