# Using the framework in a project / استفاده در پروژه

## English

The easy path needs no filled form.

1. Download or copy this repository into the project, or open a project that already contains these files. Copy the framework files. Do not copy `planning/`; that folder is a historical planning brief.
2. Open the project in the coding agent.
3. Say: `review the repo`
4. When the agent asks `Should I start?`, say: `yes go ahead`

The agent then performs an in-depth audit of the current repository. It identifies and lists every vulnerability, and checks API rate limiting, security honeypots and admin panel alerts. It asks for any missing limit, and does not change code until the findings and their side effects are approved. After the audit it lists the findings as Urgent, Fix next, Needs a value, and Later. Each line shows the ID and the topic. It says which phase is next. You can say `Start with Urgent. Go ahead.`, or name one topic, then confirm the findings it repeats. After a phase, it recommends the next one. You can say `Ok, yes, go ahead with the next one.` Before a fix, it explains the side effects and asks for your approval.

Optional later steps, if the project wants a stored config:

- Record the version and source commit in the project config.
- Copy [the config template](../templates/project-security-config.json) to a location the project chooses. Empty limits stay `pending`; never fill them from the examples.
- Decide who can read the reports and how long they are kept. The default report folder is `security-reports/`.
- In the agent tool's own permission settings, block `git push`, `git fetch`, `git pull` and `gh`.

This draft can be used for a local review. It is not a formal release and claims no certification. Never put project reports, findings, approvals or secrets in the public framework repository.

Check project records at any time:

```bash
python3 tools/validate_records.py --config CONFIG.json --report REPORT.json --approvals APPROVALS.json --exceptions EXCEPTIONS.json
```

## دری

راه آسان به فرم پرشده نیاز ندارد.

1. این مخزن را دانلود یا در پروژه کاپی کنید، یا پروژه‌ای را باز کنید که این فایل‌ها را دارد. فایل‌های چارچوب را کاپی کنید. پوشهٔ `planning/` را کاپی نکنید؛ آن پوشه سند تاریخی پلان است.
2. پروژه را در ایجنت برنامه‌نویسی باز کنید.
3. بگویید: `مخزن را بررسی کن`
4. وقتی ایجنت پرسید `آیا شروع کنم؟`، بگویید: `بله، ادامه بده`

سپس ایجنت بررسی عمیق مخزن فعلی را انجام می‌دهد. هر آسیب‌پذیری را شناسایی و فهرست می‌کند و محدودیت درخواست API، honeypot امنیتی و هشدار پنل مدیر را بررسی می‌کند. هر محدودیت نامعلوم را می‌پرسد و تا تأیید یافته‌ها و اثرات جانبی آن‌ها کد را تغییر نمی‌دهد. پس از بررسی، یافته‌ها را به شکل عاجل، اصلاح بعدی، نیاز به مقدار و بعداً فهرست می‌کند. هر سطر شناسه و موضوع را نشان می‌دهد. می‌گوید مرحلهٔ بعدی چیست. می‌توانید بگویید `از عاجل آغاز کن. ادامه بده.` یا یک موضوع را نام ببرید و سپس یافته‌هایی را که تکرار می‌کند تأیید کنید. پس از یک مرحله، مرحلهٔ بعدی را پیشنهاد می‌کند. می‌توانید بگویید `باشه، بله، با بعدی ادامه بده.` پیش از اصلاح، اثرات جانبی را توضیح می‌دهد و تأیید شما را می‌خواهد.

گام‌های اختیاری بعدی، اگر پروژه تنظیمات ذخیره‌شده بخواهد:

- نسخه و کامیت منبع را در تنظیمات پروژه ثبت کنید.
- [قالب تنظیمات](../templates/project-security-config.json) را در محلی که پروژه تعیین می‌کند کاپی کنید. محدودیت‌های خالی `pending` می‌مانند؛ هرگز آن‌ها را از نمونه‌ها پر نکنید.
- تعیین کنید چه کسانی گزارش را می‌خوانند و تا چه مدت نگه داشته می‌شود. پوشهٔ پیش‌فرض گزارش `security-reports/` است.
- در تنظیمات صلاحیت خود ابزار ایجنت، `git push`، `git fetch`، `git pull` و `gh` را مسدود کنید.

این پیش‌نویس را می‌توان برای بررسی محلی استفاده کرد. نشر رسمی نیست و ادعای تصدیق‌نامه ندارد. گزارش، یافته، تأیید یا راز پروژه را در مخزن عمومی چارچوب نگذارید.

با دستور بالا می‌توانید ثبت‌های پروژه را هر زمان بررسی کنید.
