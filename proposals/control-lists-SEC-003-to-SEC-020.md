# Approved control lists: SEC-003 to SEC-020 / فهرست تأییدشدهٔ کنترول‌ها

**Status / وضعیت:** approved by the CTO on 2026-12-23 (DEC-048) / تأییدشده توسط CTO

**English:** This document lists the 175 approved controls and their baselines for 18 modules: 26 Critical, 99 High, 48 Medium and 2 Low. The topics come from the approved scopes. Each control gets its full bilingual text when its module is written; High and Critical controls also get build requirements and tests. Turning off a Critical protection needs two people. Projects may raise a baseline but not lower it. Agents must use the written files in `standards/`, not this list.

**دری:** این سند 175 کنترول تأییدشده و سطح پایهٔ آن‌ها را برای ۱۸ معیار فهرست می‌کند: 26 حیاتی، 99 زیاد، 48 متوسط و 2 کم. موضوعات از محدوده‌های تأییدشده گرفته شده‌اند. متن کامل دو زبانهٔ هر کنترول هنگام نوشتن معیار آن آماده می‌شود؛ کنترول‌های زیاد و حیاتی شرایط تطبیق و آزمایش هم می‌گیرند. غیرفعال‌کردن محافظت حیاتی به دو نفر نیاز دارد. پروژه می‌تواند سطح پایه را بالا ببرد، اما نمی‌تواند پایین بیاورد. ایجنت‌ها باید از فایل‌های نوشته‌شده در `standards/` استفاده کنند، نه از این فهرست.

## Overlaps / موارد مشترک

Where two modules touch the same subject, one owns the rule and the other links to it. / وقتی دو معیار به یک موضوع می‌پردازند، یکی مالک قانون است و دیگری به آن لینک می‌دهد.

| Subject / موضوع | Owner / مالک | Linked from / لینک از |
|---|---|---|
| Request and resource limits / محدودیت درخواست و منابع | SEC-001 | SEC-005-006, SEC-008-002 |
| Permission and tenant rules / قوانین صلاحیت و مشتری | SEC-003 | SEC-005-002, SEC-006-005, SEC-008-004, SEC-018-008 |
| Cookies and client token storage / کوکی و ذخیرهٔ توکن | SEC-004-007 | SEC-011, SEC-012-001 |
| Query safety / امنیت پرس‌وجو | SEC-007-003 | SEC-006-006 |
| Output encoding / رمزبندی خروجی | SEC-007-005 | SEC-011-001 |
| Secrets / اسرار | SEC-009 | SEC-006-004, SEC-015-004 |
| Webhook checks / بررسی webhook | SEC-005-008 | SEC-018-004 |
| Log redaction / پنهان‌سازی لاگ | SEC-016-003 | SEC-009-006, SEC-018-010, SEC-019-008 |

**Test pattern / الگوی آزمایش:** SEC-003 and SEC-005 tests must use the [access test](../guides/test-patterns.md). / آزمایش‌های SEC-003 و SEC-005 باید از [آزمایش دسترسی](../guides/test-patterns.md) استفاده کنند.

## SEC-003 — Authorization & Access Control / صلاحیت‌ها و کنترول دسترسی

| ID | Control / کنترول | Baseline / سطح پایه | Why Critical / دلیل حیاتی‌بودن |
|---|---|---|---|
| SEC-003-001 | Approved permission matrix, denied by default / جدول تأییدشدهٔ صلاحیت‌ها با رد پیش‌فرض | High / زیاد | — |
| SEC-003-002 | Server-side check on every protected action / بررسی سمت سرور برای هر عمل محافظت‌شده | Critical / حیاتی | A missing check exposes the action to everyone / نبود بررسی، عمل را برای همه باز می‌کند |
| SEC-003-003 | Object and record ownership checks / بررسی مالکیت هر شیء و ثبت | Critical / حیاتی | Changing an ID could open another person's data / تغییر یک شناسه می‌تواند معلومات شخص دیگر را باز کند |
| SEC-003-004 | Field-level read and write permissions / صلاحیت خواندن و نوشتن در سطح فیلد | High / زیاد | — |
| SEC-003-005 | Tenant isolation / جداسازی مشتریان | Critical / حیاتی | One customer could read another customer's data / یک مشتری می‌تواند معلومات مشتری دیگر را ببیند |
| SEC-003-006 | Administrative boundaries / مرزهای دسترسی مدیریتی | High / زیاد | — |
| SEC-003-007 | Role assignment, change and removal / دادن، تغییر و گرفتن نقش | High / زیاد | — |
| SEC-003-008 | Service identities and background job permissions / هویت خدمات و صلاحیت کارهای پس‌زمینه | High / زیاد | — |
| SEC-003-009 | Privileged action audit and access review / ثبت کارهای ویژه و مرور دسترسی | Medium / متوسط | — |

## SEC-004 — Session, JWT & Token Security / امنیت نشست، JWT و توکن

| ID | Control / کنترول | Baseline / سطح پایه | Why Critical / دلیل حیاتی‌بودن |
|---|---|---|---|
| SEC-004-001 | Secure session and token creation / ساخت امن نشست و توکن | High / زیاد | — |
| SEC-004-002 | Full validation of every token / بررسی کامل هر توکن | Critical / حیاتی | Accepting a forged token gives full account access / پذیرش توکن جعلی دسترسی کامل به حساب می‌دهد |
| SEC-004-003 | Idle and maximum lifetime / مدت بی‌فعالیتی و حداکثر عمر | High / زیاد | — |
| SEC-004-004 | Renewal after sign-in and privilege change / نوسازی پس از ورود و تغییر صلاحیت | High / زیاد | — |
| SEC-004-005 | Sign-out and server-side revocation / خروج و باطل‌سازی در سرور | High / زیاد | — |
| SEC-004-006 | Refresh token rotation and replay detection / تعویض توکن نوسازی و تشخیص استفادهٔ دوباره | High / زیاد | — |
| SEC-004-007 | Cookie and client storage protection / محافظت کوکی و ذخیرهٔ سمت کاربر | High / زیاد | — |
| SEC-004-008 | Device list and multiple sessions / فهرست دستگاه‌ها و نشست‌های متعدد | Medium / متوسط | — |
| SEC-004-009 | Signing key protection and rotation / محافظت و تعویض کلید امضا | Critical / حیاتی | A stolen key lets an attacker create any user's token / کلید دزدیده‌شده ساخت توکن هر کاربر را ممکن می‌کند |
| SEC-004-010 | Session events and compromise response / رویدادهای نشست و پاسخ به افشا | Medium / متوسط | — |

## SEC-005 — API Security / امنیت API

| ID | Control / کنترول | Baseline / سطح پایه | Why Critical / دلیل حیاتی‌بودن |
|---|---|---|---|
| SEC-005-001 | Complete API inventory / فهرست کامل API | Medium / متوسط | — |
| SEC-005-002 | Authentication and authorization on every route / احراز هویت و صلاحیت در هر مسیر | Critical / حیاتی | One forgotten route bypasses all other checks / یک مسیر فراموش‌شده همهٔ بررسی‌ها را دور می‌زند |
| SEC-005-003 | Request schema and allowed fields / ساختار درخواست و فیلدهای مجاز | High / زیاد | — |
| SEC-005-004 | Minimum data in responses / حداقل معلومات در پاسخ | High / زیاد | — |
| SEC-005-005 | Safe error responses / پاسخ خطای مصون | Medium / متوسط | — |
| SEC-005-006 | Pagination, batching and query limits / محدودیت صفحه‌بندی، گروه و جستجو | High / زیاد | — |
| SEC-005-007 | Outbound requests and SSRF prevention / درخواست‌های خروجی و جلوگیری از SSRF | High / زیاد | — |
| SEC-005-008 | Webhook signature, freshness and replay / امضا، تازگی و تکرار webhook | High / زیاد | — |
| SEC-005-009 | Safe retries and idempotency / تلاش دوبارهٔ مصون و idempotency | Medium / متوسط | — |
| SEC-005-010 | Old versions, debug and undocumented routes / نسخه‌های قدیمی، debug و مسیرهای ثبت‌نشده | High / زیاد | — |
| SEC-005-011 | Untrusted third-party API responses / پاسخ‌های غیرقابل اعتماد API بیرونی | Medium / متوسط | — |

## SEC-006 — Database Security / امنیت پایگاه داده

| ID | Control / کنترول | Baseline / سطح پایه | Why Critical / دلیل حیاتی‌بودن |
|---|---|---|---|
| SEC-006-001 | Least-privilege database accounts / حساب‌های پایگاه داده با کمترین صلاحیت | High / زیاد | — |
| SEC-006-002 | No public database exposure / نبود دسترسی عمومی به پایگاه داده | Critical / حیاتی | An exposed database can be copied or erased directly / پایگاه دادهٔ باز مستقیماً قابل کاپی یا حذف است |
| SEC-006-003 | Encrypted, verified connections / اتصال رمزگذاری‌شده و تأییدشده | High / زیاد | — |
| SEC-006-004 | Database credential handling / مدیریت اعتبارنامهٔ پایگاه داده | High / زیاد | — |
| SEC-006-005 | Ownership and tenant limits in the data layer / مرز مالکیت و مشتری در لایهٔ معلومات | High / زیاد | — |
| SEC-006-006 | Safe stored procedures and reporting queries / روال‌های ذخیره‌شده و پرس‌وجوهای گزارش مصون | High / زیاد | — |
| SEC-006-007 | Safe schema changes and rollback / تغییر ساختار و بازگشت مصون | Medium / متوسط | — |
| SEC-006-008 | Administrator access and audit / دسترسی مدیر و ثبت آن | High / زیاد | — |
| SEC-006-009 | Production data outside production / معلومات اصلی در خارج از محیط اصلی | High / زیاد | — |
| SEC-006-010 | Access to exports and copies / دسترسی به خروجی‌ها و کاپی‌ها | High / زیاد | — |

## SEC-007 — Input Validation & Injection Prevention / بررسی ورودی و جلوگیری از تزریق

| ID | Control / کنترول | Baseline / سطح پایه | Why Critical / دلیل حیاتی‌بودن |
|---|---|---|---|
| SEC-007-001 | Server-side validation at every trust boundary / بررسی سمت سرور در هر مرز اعتماد | High / زیاد | — |
| SEC-007-002 | Normalization before validation / یکسان‌سازی پیش از بررسی | Medium / متوسط | — |
| SEC-007-003 | SQL and NoSQL query safety / امنیت پرس‌وجوی SQL و NoSQL | Critical / حیاتی | Injection can expose or erase the whole database / تزریق می‌تواند تمام پایگاه داده را افشا یا حذف کند |
| SEC-007-004 | Command and code execution prevention / جلوگیری از اجرای دستور و کد | Critical / حیاتی | It can give an attacker control of the server / می‌تواند کنترول سرور را به مهاجم بدهد |
| SEC-007-005 | Safe templates and output encoding / قالب مصون و رمزبندی خروجی | High / زیاد | — |
| SEC-007-006 | Safe file path handling / مدیریت مصون مسیر فایل | High / زیاد | — |
| SEC-007-007 | Safe deserialization and XML parsing / تبدیل مصون معلومات و خواندن XML | Critical / حیاتی | Unsafe parsing can run attacker code / خواندن غیرمصون می‌تواند کد مهاجم را اجرا کند |
| SEC-007-008 | Business rule validation / بررسی قوانین کاری | High / زیاد | — |
| SEC-007-009 | Safe failure on malformed input / ناکامی مصون در برابر ورودی خراب | Medium / متوسط | — |

## SEC-008 — File Upload & Storage Security / امنیت بارگذاری و ذخیرهٔ فایل

| ID | Control / کنترول | Baseline / سطح پایه | Why Critical / دلیل حیاتی‌بودن |
|---|---|---|---|
| SEC-008-001 | Allowed types and content checks / نوع مجاز و بررسی محتوا | High / زیاد | — |
| SEC-008-002 | Size, count and storage quota / اندازه، تعداد و سهمیهٔ ذخیره | High / زیاد | — |
| SEC-008-003 | Safe names and storage paths / نام و مسیر ذخیرهٔ مصون | High / زیاد | — |
| SEC-008-004 | Authorization to upload, read and delete / صلاحیت بارگذاری، خواندن و حذف | Critical / حیاتی | Private files could be opened by anyone / فایل‌های خصوصی برای هر کس قابل دسترس می‌شوند |
| SEC-008-005 | Private storage and expiring links / ذخیرهٔ خصوصی و لینک دارای انقضا | High / زیاد | — |
| SEC-008-006 | Safe download and display / دانلود و نمایش مصون | High / زیاد | — |
| SEC-008-007 | Archive, image and document processing / پردازش فایل فشرده، تصویر و سند | High / زیاد | — |
| SEC-008-008 | Malware handling / مدیریت بدافزار | Medium / متوسط | — |
| SEC-008-009 | Uploaded files never execute / اجرا نشدن فایل بارگذاری‌شده | Critical / حیاتی | An executed upload can take over the server / فایل اجراشده می‌تواند کنترول سرور را بگیرد |
| SEC-008-010 | Metadata, retention and deletion / فراداده، نگهداری و حذف | Medium / متوسط | — |

## SEC-009 — Secrets & Environment Variables / اسرار و متغیرهای محیطی

| ID | Control / کنترول | Baseline / سطح پایه | Why Critical / دلیل حیاتی‌بودن |
|---|---|---|---|
| SEC-009-001 | Secret inventory and owners / فهرست اسرار و مسئولان | Medium / متوسط | — |
| SEC-009-002 | No secrets in code or Git history / نبود اسرار در کد یا تاریخچهٔ Git | Critical / حیاتی | Everyone with the code would hold the key / هر کس که کد را دارد کلید را هم خواهد داشت |
| SEC-009-003 | Approved storage and injection / ذخیره و انتقال تأییدشده | High / زیاد | — |
| SEC-009-004 | Least privilege and separate environments / کمترین صلاحیت و جداسازی محیط‌ها | High / زیاد | — |
| SEC-009-005 | No secrets in web or mobile clients / نبود اسرار در برنامهٔ وب یا موبایل | Critical / حیاتی | Any user can extract them / هر کاربر می‌تواند آن‌ها را استخراج کند |
| SEC-009-006 | Redaction in logs, builds and reports / پنهان‌سازی در لاگ، build و گزارش | High / زیاد | — |
| SEC-009-007 | Automated secret detection / تشخیص خودکار اسرار | High / زیاد | — |
| SEC-009-008 | Rotation and revocation / تعویض و باطل‌سازی | High / زیاد | — |
| SEC-009-009 | Exposure response / پاسخ به افشا | High / زیاد | — |

## SEC-010 — Encryption & Data Protection / رمزگذاری و محافظت معلومات

| ID | Control / کنترول | Baseline / سطح پایه | Why Critical / دلیل حیاتی‌بودن |
|---|---|---|---|
| SEC-010-001 | Data classification and flow map / دسته‌بندی معلومات و نقشهٔ جریان | Medium / متوسط | — |
| SEC-010-002 | Encrypted transport / انتقال رمزگذاری‌شده | High / زیاد | — |
| SEC-010-003 | Certificate verification / بررسی تصدیق‌نامهٔ TLS | High / زیاد | — |
| SEC-010-004 | Encryption at rest / رمزگذاری معلومات ذخیره‌شده | High / زیاد | — |
| SEC-010-005 | Approved algorithms and libraries / الگوریتم و کتابخانهٔ تأییدشده | High / زیاد | — |
| SEC-010-006 | Secure randomness / تصادفی‌سازی امن | High / زیاد | — |
| SEC-010-007 | Key storage and access / ذخیره و دسترسی کلید | Critical / حیاتی | A leaked key makes the encryption useless / افشای کلید رمزگذاری را بی‌اثر می‌کند |
| SEC-010-008 | Key rotation and recovery / تعویض و بازیابی کلید | Medium / متوسط | — |
| SEC-010-009 | Integrity protection / محافظت از درستی معلومات | Medium / متوسط | — |
| SEC-010-010 | Evidence for encryption claims / شواهد برای ادعای رمزگذاری | Medium / متوسط | — |

## SEC-011 — Web Application Security / امنیت برنامهٔ وب

| ID | Control / کنترول | Baseline / سطح پایه | Why Critical / دلیل حیاتی‌بودن |
|---|---|---|---|
| SEC-011-001 | Cross-site scripting prevention / جلوگیری از XSS | High / زیاد | — |
| SEC-011-002 | Untrusted HTML and rich content / HTML و محتوای غیرقابل اعتماد | High / زیاد | — |
| SEC-011-003 | Cross-site request forgery prevention / جلوگیری از CSRF | High / زیاد | — |
| SEC-011-004 | Cross-origin access (CORS) / دسترسی میان‌دامنه‌ای (CORS) | High / زیاد | — |
| SEC-011-005 | Content security policy / پالیسی امنیت محتوا (CSP) | Medium / متوسط | — |
| SEC-011-006 | Security headers and framing / headerهای امنیتی و قاب‌گیری | Medium / متوسط | — |
| SEC-011-007 | Safe redirects / تغییر مسیر مصون | Medium / متوسط | — |
| SEC-011-008 | Third-party scripts / اسکریپت‌های بیرونی | High / زیاد | — |
| SEC-011-009 | Caching of private responses / cache پاسخ‌های خصوصی | High / زیاد | — |
| SEC-011-010 | Debug and production configuration / تنظیمات debug و محیط اصلی | High / زیاد | — |

## SEC-012 — Mobile Application Security / امنیت برنامهٔ موبایل

| ID | Control / کنترول | Baseline / سطح پایه | Why Critical / دلیل حیاتی‌بودن |
|---|---|---|---|
| SEC-012-001 | Secure local storage / ذخیرهٔ محلی امن | High / زیاد | — |
| SEC-012-002 | Network and certificate security / امنیت شبکه و تصدیق‌نامه | High / زیاد | — |
| SEC-012-003 | Minimum device permissions / حداقل اجازه‌های دستگاه | Medium / متوسط | — |
| SEC-012-004 | Deep links and exported components / لینک‌های عمیق و اجزای قابل دسترس | High / زیاد | — |
| SEC-012-005 | Server never trusts the app / اعتماد نکردن سرور به برنامه | Critical / حیاتی | A modified app can send any request / برنامهٔ تغییریافته می‌تواند هر درخواستی بفرستد |
| SEC-012-006 | WebViews and native bridges / WebView و پل‌های بومی | High / زیاد | — |
| SEC-012-007 | Sensitive screens, clipboard, cache and logs / صفحات حساس، clipboard، cache و لاگ | Medium / متوسط | — |
| SEC-012-008 | Third-party SDK review / مرور SDKهای بیرونی | Medium / متوسط | — |
| SEC-012-009 | Build signing and release integrity / امضای build و درستی نشر | High / زیاد | — |
| SEC-012-010 | Tampering and rooted-device measures / تدابیر دستکاری و دستگاه root شده | Low / کم | — |

## SEC-013 — Server & Cloud Infrastructure Security / امنیت سرور و زیرساخت ابری

| ID | Control / کنترول | Baseline / سطح پایه | Why Critical / دلیل حیاتی‌بودن |
|---|---|---|---|
| SEC-013-001 | Server and cloud asset inventory / فهرست سرورها و منابع ابری | Medium / متوسط | — |
| SEC-013-002 | Network exposure and firewall rules / دسترسی شبکه و قوانین firewall | High / زیاد | — |
| SEC-013-003 | Secure administrator access / دسترسی امن مدیر | Critical / حیاتی | Admin access controls every hosted system / دسترسی مدیر همهٔ سیستم‌ها را کنترول می‌کند |
| SEC-013-004 | Least-privilege cloud permissions / صلاحیت ابری با کمترین دسترسی | High / زیاد | — |
| SEC-013-005 | Operating system and service hardening / سخت‌سازی سیستم‌عامل و خدمات | High / زیاد | — |
| SEC-013-006 | Security patching / نصب اصلاحات امنیتی | High / زیاد | — |
| SEC-013-007 | Container and workload isolation / جداسازی container و workload | High / زیاد | — |
| SEC-013-008 | Separate environments / جداسازی محیط‌ها | High / زیاد | — |
| SEC-013-009 | No unintended public cloud storage / نبود ذخیرهٔ ابری عمومی ناخواسته | Critical / حیاتی | Public storage exposes files without any sign-in / ذخیرهٔ عمومی فایل‌ها را بدون ورود افشا می‌کند |
| SEC-013-010 | Change, drift and recovery records / ثبت تغییر، انحراف و بازیابی | Medium / متوسط | — |

## SEC-014 — Dependencies & Supply Chain Security / امنیت وابستگی‌ها و زنجیرهٔ تأمین

| ID | Control / کنترول | Baseline / سطح پایه | Why Critical / دلیل حیاتی‌بودن |
|---|---|---|---|
| SEC-014-001 | Dependency inventory and lockfiles / فهرست وابستگی‌ها و lockfile | Medium / متوسط | — |
| SEC-014-002 | Trusted sources and look-alike packages / منابع قابل اعتماد و بسته‌های مشابه جعلی | High / زیاد | — |
| SEC-014-003 | Package integrity checks / بررسی درستی بسته | High / زیاد | — |
| SEC-014-004 | Vulnerability triage by actual use / ارزیابی آسیب‌پذیری بر اساس استفادهٔ واقعی | High / زیاد | — |
| SEC-014-005 | Controlled, tested updates / به‌روزرسانی کنترول‌شده و آزمایش‌شده | Medium / متوسط | — |
| SEC-014-006 | Unused and abandoned packages / بسته‌های بی‌استفاده و رهاشده | Medium / متوسط | — |
| SEC-014-007 | Installation scripts and build-time code / اسکریپت نصب و کد زمان build | High / زیاد | — |
| SEC-014-008 | Software bill of materials and provenance / فهرست اجزای نرم‌افزار و منشأ آن | Medium / متوسط | — |
| SEC-014-009 | License review / مرور مجوزها | Low / کم | — |

## SEC-015 — GitHub & CI/CD Security / امنیت GitHub و CI/CD

| ID | Control / کنترول | Baseline / سطح پایه | Why Critical / دلیل حیاتی‌بودن |
|---|---|---|---|
| SEC-015-001 | Repository access and administration / دسترسی و مدیریت مخزن | High / زیاد | — |
| SEC-015-002 | Protected branches and review / محافظت برنچ و مرور | High / زیاد | — |
| SEC-015-003 | Review of workflow changes / مرور تغییرات workflow | High / زیاد | — |
| SEC-015-004 | Pipeline secrets and token scope / اسرار pipeline و محدودهٔ توکن | Critical / حیاتی | These credentials can often change production / این اعتبارنامه‌ها اغلب می‌توانند محیط اصلی را تغییر دهند |
| SEC-015-005 | Untrusted code in pipelines / کد غیرقابل اعتماد در pipeline | Critical / حیاتی | Outside code could steal release credentials / کد بیرونی می‌تواند اعتبارنامهٔ نشر را بدزدد |
| SEC-015-006 | Pinned and verified CI dependencies / وابستگی‌های ثابت و تأییدشدهٔ CI | High / زیاد | — |
| SEC-015-007 | Build artifact integrity / درستی محصول build | High / زیاد | — |
| SEC-015-008 | Release and deployment gates / دروازه‌های نشر و استقرار | High / زیاد | — |
| SEC-015-009 | Runner isolation / جداسازی runner | High / زیاد | — |
| SEC-015-010 | Pipeline logs and artifact retention / لاگ pipeline و نگهداری محصول | Medium / متوسط | — |

## SEC-016 — Logging, Monitoring & Security Alerts / ثبت، نظارت و هشدارهای امنیتی

| ID | Control / کنترول | Baseline / سطح پایه | Why Critical / دلیل حیاتی‌بودن |
|---|---|---|---|
| SEC-016-001 | Security event coverage / پوشش رویدادهای امنیتی | High / زیاد | — |
| SEC-016-002 | Structured records, correlation and time / ثبت ساختاریافته، ارتباط و زمان | Medium / متوسط | — |
| SEC-016-003 | Redaction of secrets and personal data / پنهان‌سازی اسرار و معلومات شخصی | High / زیاد | — |
| SEC-016-004 | Log access and tamper protection / دسترسی لاگ و محافظت از دستکاری | High / زیاد | — |
| SEC-016-005 | Retention and deletion / نگهداری و حذف | Medium / متوسط | — |
| SEC-016-006 | Alert rules, recipients and escalation / قوانین، گیرندگان و ارجاع هشدار | High / زیاد | — |
| SEC-016-007 | Alert flooding control / کنترول انبوه هشدارها | Medium / متوسط | — |
| SEC-016-008 | Logging and alerting failure / خرابی لاگ و هشدار | Medium / متوسط | — |
| SEC-016-009 | Detection testing / آزمایش تشخیص | Medium / متوسط | — |
| SEC-016-010 | Attack alerts in the admin panel / هشدار حمله در پنل مدیر | High / زیاد | — |
| SEC-016-011 | Security honeypots and approved attacker information / تلهٔ امنیتی و معلومات تأییدشدهٔ مهاجم | High / زیاد | — |

## SEC-017 — Backup & Disaster Recovery / نسخهٔ پشتیبان و بازیابی

| ID | Control / کنترول | Baseline / سطح پایه | Why Critical / دلیل حیاتی‌بودن |
|---|---|---|---|
| SEC-017-001 | Recovery scope and approved objectives / محدوده و اهداف تأییدشدهٔ بازیابی | Medium / متوسط | — |
| SEC-017-002 | Scheduled backups and failure alerts / پشتیبان‌گیری منظم و هشدار ناکامی | High / زیاد | — |
| SEC-017-003 | Isolated, deletion-resistant copies / کاپی‌های جدا و مقاوم در برابر حذف | Critical / حیاتی | One attack could erase the data and every backup / یک حمله می‌تواند معلومات و همهٔ پشتیبان‌ها را حذف کند |
| SEC-017-004 | Backup encryption and access / رمزگذاری و دسترسی پشتیبان | High / زیاد | — |
| SEC-017-005 | Backup integrity checks / بررسی درستی پشتیبان | Medium / متوسط | — |
| SEC-017-006 | Restore testing / آزمایش بازیابی | High / زیاد | — |
| SEC-017-007 | Retention and safe deletion / نگهداری و حذف مصون | Medium / متوسط | — |
| SEC-017-008 | Recovery procedure and responsibilities / روند و مسئولیت‌های بازیابی | Medium / متوسط | — |

## SEC-018 — Payment Security / امنیت پرداخت

| ID | Control / کنترول | Baseline / سطح پایه | Why Critical / دلیل حیاتی‌بودن |
|---|---|---|---|
| SEC-018-001 | Hosted payments and no stored card data / پرداخت میزبانی‌شده و ذخیره نکردن معلومات کارت | Critical / حیاتی | Stolen card data causes direct harm and legal duties / دزدی معلومات کارت زیان مستقیم و مسئولیت قانونی دارد |
| SEC-018-002 | Server-controlled amount and currency / تعیین مبلغ و ارز در سرور | Critical / حیاتی | A customer could set their own price / مشتری می‌تواند قیمت دلخواه تعیین کند |
| SEC-018-003 | Payment status confirmed with the provider / تأیید وضعیت پرداخت با ارائه‌دهنده | Critical / حیاتی | Unpaid orders could be accepted / سفارش پرداخت‌نشده ممکن است پذیرفته شود |
| SEC-018-004 | Verified provider callbacks / تأیید callback ارائه‌دهنده | Critical / حیاتی | A forged message could mark an order as paid / پیام جعلی می‌تواند سفارش را پرداخت‌شده نشان دهد |
| SEC-018-005 | Duplicate payment prevention / جلوگیری از پرداخت تکراری | High / زیاد | — |
| SEC-018-006 | Valid payment state changes / تغییر معتبر وضعیت پرداخت | High / زیاد | — |
| SEC-018-007 | Refund and withdrawal authorization / صلاحیت بازپرداخت و برداشت | Critical / حیاتی | Misuse moves money out directly / سوءاستفاده مستقیماً پول را خارج می‌کند |
| SEC-018-008 | Payment ownership checks / بررسی مالکیت پرداخت | High / زیاد | — |
| SEC-018-009 | Reconciliation with provider records / تطبیق حساب با ثبت ارائه‌دهنده | High / زیاد | — |
| SEC-018-010 | Payment data in logs and support tools / معلومات پرداخت در لاگ و ابزار پشتیبانی | High / زیاد | — |
| SEC-018-011 | Separate test and live payments / جداسازی پرداخت آزمایشی و واقعی | High / زیاد | — |

## SEC-019 — Privacy & User Data Protection / حریم خصوصی و محافظت معلومات کاربر

| ID | Control / کنترول | Baseline / سطح پایه | Why Critical / دلیل حیاتی‌بودن |
|---|---|---|---|
| SEC-019-001 | Personal data inventory and purpose / فهرست و هدف معلومات شخصی | Medium / متوسط | — |
| SEC-019-002 | Minimum collection / جمع‌آوری حداقل معلومات | Medium / متوسط | — |
| SEC-019-003 | Restricted access to personal data / دسترسی محدود به معلومات شخصی | High / زیاد | — |
| SEC-019-004 | Third-party transfers / انتقال به طرف سوم | High / زیاد | — |
| SEC-019-005 | Consent and user choices / رضایت و انتخاب کاربر | Medium / متوسط | — |
| SEC-019-006 | User access, correction and export / دسترسی، تصحیح و خروجی‌گیری کاربر | High / زیاد | — |
| SEC-019-007 | Retention and deletion / نگهداری و حذف | High / زیاد | — |
| SEC-019-008 | Analytics, logs and tracking / تحلیل، لاگ و ردیابی | High / زیاد | — |
| SEC-019-009 | Personal data in testing / معلومات شخصی در آزمایش | High / زیاد | — |
| SEC-019-010 | Breach notification coordination / هماهنگی اطلاع‌رسانی افشا | Medium / متوسط | — |

## SEC-020 — Security Testing & Incident Response / آزمایش امنیتی و پاسخ به رویداد

| ID | Control / کنترول | Baseline / سطح پایه | Why Critical / دلیل حیاتی‌بودن |
|---|---|---|---|
| SEC-020-001 | Threat model and testing scope / مدل تهدید و محدودهٔ آزمایش | Medium / متوسط | — |
| SEC-020-002 | Test plan and schedule / پلان و زمان‌بندی آزمایش | Medium / متوسط | — |
| SEC-020-003 | Code, dependency and secret checks / بررسی کد، وابستگی و اسرار | High / زیاد | — |
| SEC-020-004 | Authorization and negative testing / آزمایش صلاحیت و حالات منفی | High / زیاد | — |
| SEC-020-005 | Finding triage and tracking / ارزیابی و پیگیری یافته‌ها | Medium / متوسط | — |
| SEC-020-006 | Retesting and regression / آزمایش دوباره و رگرسیون | High / زیاد | — |
| SEC-020-007 | Incident roles, contacts and escalation / نقش‌ها، تماس‌ها و ارجاع رویداد | High / زیاد | — |
| SEC-020-008 | Containment and recovery / مهار و بازیابی | High / زیاد | — |
| SEC-020-009 | Evidence handling / مدیریت شواهد | Medium / متوسط | — |
| SEC-020-010 | Exercises and lessons learned / تمرین و درس‌های آموخته‌شده | Medium / متوسط | — |
