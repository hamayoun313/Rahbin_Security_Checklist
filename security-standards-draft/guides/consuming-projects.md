# Using the framework in a project / استفاده در پروژه

## English

1. Choose a released version. This draft is for review only.
2. Copy the whole framework folder into the project, for example as `security-framework/`. Agents need the files locally; a link is not enough.
3. Record the version and source commit in the project config.
4. Copy [the config template](../templates/project-security-config.json) to a location the project chooses. The responsible project developer fills in the missing values. Empty limits stay `pending`; never fill them from the examples.
5. Decide where reports are stored, who can read them and how long they are kept.
6. In the agent tool's own permission settings, block `git push`, `git fetch`, `git pull` and `gh`. The framework's rule is an instruction; this setting enforces it.
7. Start an audit with the [entry prompt](agent-entry-prompt.md).

Check project records at any time:

```bash
python3 security-framework/tools/validate_records.py --config CONFIG.json --report REPORT.json --approvals APPROVALS.json --exceptions EXCEPTIONS.json
```

## دری

1. یک نسخهٔ نشرشده را انتخاب کنید. این پیش‌نویس تنها برای مرور است.
2. تمام پوشهٔ چارچوب را در پروژه کاپی کنید، مثلاً با نام `security-framework/`. ایجنت به فایل‌های محلی نیاز دارد؛ لینک کافی نیست.
3. نسخه و کامیت منبع را در تنظیمات پروژه ثبت کنید.
4. [قالب تنظیمات](../templates/project-security-config.json) را در محلی که پروژه تعیین می‌کند کاپی کنید. توسعه‌دهندهٔ مسئول مقدارهای خالی را پر می‌کند. محدودیت‌های خالی `pending` می‌مانند؛ هرگز آن‌ها را از نمونه‌ها پر نکنید.
5. محل ذخیرهٔ گزارش‌ها، اشخاص دارای دسترسی و مدت نگهداری را تعیین کنید.
6. در تنظیمات صلاحیت خود ابزار ایجنت، `git push`، `git fetch`، `git pull` و `gh` را مسدود کنید. قانون چارچوب تنها یک دستور است؛ این تنظیم آن را عملاً اجرا می‌کند.
7. بررسی را با [متن آغاز](agent-entry-prompt.md) شروع کنید.

با دستور بالا می‌توانید ثبت‌های پروژه را هر زمان بررسی کنید.
