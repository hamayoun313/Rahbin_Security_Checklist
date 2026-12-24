# Security Standards Framework (draft)

**Company:** Rahbin · **GitHub owner:** `hamayoun313` · **Repository:** `Rahbin_Security_Checklist`

This repository is public. You can use this draft for a local review. It is not a formal release and claims no certification. Never add project reports, findings, approvals or secrets here.

## Start / آغاز

**English**

1. Download or copy this repository into the project you want reviewed.
2. Open that project in your coding agent.
3. Say: `review the repo`
4. The agent will ask: `Should I start?`
5. Say: `yes go ahead`

That is enough to begin. The agent performs an in-depth audit, identifies and lists every vulnerability, and checks API rate limiting, security honeypots and admin panel alerts. After the audit it shows each finding with its ID and topic, guides one phase at a time, and explains side effects before a fix. It does not change code until you approve that phase or topic and its side effects. Details are in [Using the framework](guides/consuming-projects.md).

**دری**

1. این مخزن را دانلود کنید یا در پروژه‌ای که می‌خواهید بررسی شود کاپی کنید.
2. آن پروژه را در ایجنت برنامه‌نویسی باز کنید.
3. بگویید: `مخزن را بررسی کن`
4. ایجنت می‌پرسد: `آیا شروع کنم؟`
5. بگویید: `بله، ادامه بده`

همین برای آغاز کافی است. ایجنت بررسی عمیق انجام می‌دهد، هر آسیب‌پذیری را شناسایی و فهرست می‌کند، و محدودیت درخواست API، honeypot امنیتی و هشدار پنل مدیر را بررسی می‌کند. پس از بررسی هر یافته را با شناسه و موضوع نشان می‌دهد، مرحله به مرحله راهنمایی می‌کند و پیش از اصلاح اثرات جانبی را توضیح می‌دهد. تا تأیید آن مرحله یا موضوع و اثرات جانبی آن، کد را تغییر نمی‌دهد. جزئیات در [استفاده از چارچوب](guides/consuming-projects.md) است.

## English

This framework holds the company's security requirements in one place. Authorized AI coding agents use it to audit a project, propose fixes, apply the fixes a developer approves, test them and report the results.

**Status:** draft version, usable for a local review, not a formal release. All 21 modules, SEC-001 to SEC-021, are approved. All control baselines are approved. The Dari comparison is recorded in [release checks](references/release-checks.md). The remaining release checks are listed in [Contribution and release](guides/contribution-and-release.md). See the [catalog](standards/catalog.json).

| Need | Go to |
|---|---|
| Rules every agent must follow | [AGENTS.md](AGENTS.md) |
| Start an audit | [Easy start](guides/consuming-projects.md) |
| Add the framework to a project | [Using the framework in a project](guides/consuming-projects.md) |
| Adopt a new version | [Version updates](guides/version-updates.md) |
| Score a finding | [Severity scoring](guides/severity-scoring.md) |
| Test permissions and AI features | [Test patterns](guides/test-patterns.md) |
| Change a standard | [Contribution and release](guides/contribution-and-release.md) |
| Rate limiting and abuse prevention | [SEC-001](standards/SEC-001-rate-limiting.md) |
| Authentication and password security | [SEC-002](standards/SEC-002-authentication.md) |
| Authorization and access control | [SEC-003](standards/SEC-003-authorization.md) |
| Sessions, JWT and tokens | [SEC-004](standards/SEC-004-sessions.md) |
| API security | [SEC-005](standards/SEC-005-api.md) |
| Database security | [SEC-006](standards/SEC-006-database.md) |
| Input validation and injection prevention | [SEC-007](standards/SEC-007-input-injection.md) |
| File upload and storage | [SEC-008](standards/SEC-008-file-upload.md) |
| Secrets and environment variables | [SEC-009](standards/SEC-009-secrets.md) |
| Encryption and data protection | [SEC-010](standards/SEC-010-encryption.md) |
| Web applications | [SEC-011](standards/SEC-011-web-application.md) |
| Mobile applications | [SEC-012](standards/SEC-012-mobile-application.md) |
| Servers and cloud infrastructure | [SEC-013](standards/SEC-013-infrastructure.md) |
| Dependencies and supply chain | [SEC-014](standards/SEC-014-dependencies.md) |
| GitHub and CI/CD | [SEC-015](standards/SEC-015-github-cicd.md) |
| Logging and security alerts | [SEC-016](standards/SEC-016-logging-alerts.md) |
| Backup and recovery | [SEC-017](standards/SEC-017-backup-recovery.md) |
| Payments | [SEC-018](standards/SEC-018-payment.md) |
| Privacy and user data | [SEC-019](standards/SEC-019-privacy.md) |
| Security testing and incidents | [SEC-020](standards/SEC-020-testing-incidents.md) |
| AI and LLM applications | [SEC-021](standards/SEC-021-ai-llm.md) |
| Approved control lists | [SEC-003 to SEC-020](proposals/control-lists-SEC-003-to-SEC-020.md) |
| Sources and their review status | [Source map](references/source-map.md) |

Check the framework offline. Python 3.9 or later is enough; nothing needs to be installed:

```bash
python3 tools/validate_framework.py
```

```bash
python3 -m unittest discover -s tests
```

Passing checks show that the framework files are consistent. They do not show that any project is secure, and this framework claims no certification.

## دری

این چارچوب نیازمندی‌های امنیتی شرکت را در یک محل نگه می‌دارد. ایجنت‌های مجاز برنامه‌نویسی از آن برای بررسی پروژه، پیشنهاد اصلاحات، تطبیق اصلاحاتی که توسعه‌دهنده تأیید می‌کند، آزمایش و گزارش نتایج استفاده می‌کنند.

**وضعیت:** نسخه پیش‌نویس است، برای بررسی محلی قابل استفاده است و نشر رسمی نیست. هر ۲۱ معیار، SEC-001 تا SEC-021، تأیید شده‌اند. همهٔ سطوح پایهٔ کنترول تأیید شده‌اند. مقایسهٔ دری در [بررسی‌های نشر](references/release-checks.md) ثبت شده است. بررسی‌های باقی‌ماندهٔ نشر در [مشارکت و نشر](guides/contribution-and-release.md) آمده است. [فهرست معیارها](standards/catalog.json) را ببینید.

این مخزن عمومی است. این پیش‌نویس را می‌توان برای بررسی محلی استفاده کرد. نشر رسمی نیست و ادعای تصدیق‌نامه ندارد. گزارش، یافته، تأیید یا راز هیچ پروژه‌ای را در اینجا نگذارید.

| نیاز | محل |
|---|---|
| قوانین الزامی برای همهٔ ایجنت‌ها | [AGENTS.md](AGENTS.md) |
| آغاز بررسی | [آغاز آسان](guides/consuming-projects.md) |
| افزودن چارچوب به پروژه | [استفاده در پروژه](guides/consuming-projects.md) |
| استفاده از نسخهٔ جدید | [به‌روزرسانی نسخه](guides/version-updates.md) |
| نمره‌دهی یافته | [نمره‌دهی شدت خطر](guides/severity-scoring.md) |
| آزمایش صلاحیت‌ها و هوش مصنوعی | [الگوهای آزمایش](guides/test-patterns.md) |
| تغییر معیار | [مشارکت و نشر نسخه](guides/contribution-and-release.md) |
| محدودسازی درخواست‌ها و جلوگیری از سوءاستفاده | [SEC-001](standards/SEC-001-rate-limiting.md) |
| احراز هویت و امنیت رمز | [SEC-002](standards/SEC-002-authentication.md) |
| صلاحیت‌ها و کنترول دسترسی | [SEC-003](standards/SEC-003-authorization.md) |
| نشست، JWT و توکن | [SEC-004](standards/SEC-004-sessions.md) |
| امنیت API | [SEC-005](standards/SEC-005-api.md) |
| امنیت پایگاه داده | [SEC-006](standards/SEC-006-database.md) |
| بررسی ورودی و جلوگیری از تزریق | [SEC-007](standards/SEC-007-input-injection.md) |
| بارگذاری و ذخیرهٔ فایل | [SEC-008](standards/SEC-008-file-upload.md) |
| اسرار و متغیرهای محیطی | [SEC-009](standards/SEC-009-secrets.md) |
| رمزگذاری و محافظت معلومات | [SEC-010](standards/SEC-010-encryption.md) |
| برنامهٔ وب | [SEC-011](standards/SEC-011-web-application.md) |
| برنامهٔ موبایل | [SEC-012](standards/SEC-012-mobile-application.md) |
| سرور و زیرساخت ابری | [SEC-013](standards/SEC-013-infrastructure.md) |
| وابستگی‌ها و زنجیرهٔ تأمین | [SEC-014](standards/SEC-014-dependencies.md) |
| GitHub و CI/CD | [SEC-015](standards/SEC-015-github-cicd.md) |
| ثبت و هشدارهای امنیتی | [SEC-016](standards/SEC-016-logging-alerts.md) |
| نسخهٔ پشتیبان و بازیابی | [SEC-017](standards/SEC-017-backup-recovery.md) |
| پرداخت | [SEC-018](standards/SEC-018-payment.md) |
| حریم خصوصی و معلومات کاربر | [SEC-019](standards/SEC-019-privacy.md) |
| آزمایش امنیتی و رویدادها | [SEC-020](standards/SEC-020-testing-incidents.md) |
| برنامه‌های هوش مصنوعی و LLM | [SEC-021](standards/SEC-021-ai-llm.md) |
| فهرست تأییدشدهٔ کنترول‌ها | [SEC-003 تا SEC-020](proposals/control-lists-SEC-003-to-SEC-020.md) |
| منابع و وضعیت بررسی آن‌ها | [نقشهٔ منابع](references/source-map.md) |

دو دستور بالا چارچوب را بدون اینترنت بررسی می‌کنند. Python 3.9 یا جدیدتر کافی است و نصب چیز دیگری لازم نیست. موفقیت این آزمایش‌ها تنها هماهنگی فایل‌های چارچوب را نشان می‌دهد، نه امن‌بودن یک پروژه را. این چارچوب ادعای هیچ تصدیق‌نامه‌ای ندارد.
