# Version updates / به‌روزرسانی نسخه

## English

- Versions use `MAJOR.MINOR.PATCH`. Major: a requirement becomes stricter or a record format breaks. Minor: new controls or modules. Patch: corrections that do not change a requirement.
- A project stays on its recorded version until the responsible project developer reviews the [changelog](../CHANGELOG.md) and adopts a new one. An agent must not update it silently.
- To update: read the changelog, replace the whole folder, record the new version and commit, validate the project records, then list new or changed controls and missing limits.
- Control IDs are never reused. Retired controls stay in the catalog as `deprecated`.
- An update does not start an audit and does not change existing approvals.

## دری

- نسخه‌ها به شکل `MAJOR.MINOR.PATCH` هستند. Major: نیازمندی سخت‌گیرانه‌تر شده یا ساختار ثبت‌ها ناسازگار شده است. Minor: کنترول یا معیار جدید. Patch: تصحیحی که نیازمندی را تغییر نمی‌دهد.
- پروژه تا زمانی که توسعه‌دهندهٔ مسئول [فهرست تغییرات](../CHANGELOG.md) را مرور و نسخهٔ جدید را قبول نکند، روی نسخهٔ ثبت‌شده می‌ماند. ایجنت نباید آن را بی‌خبر به‌روز کند.
- برای به‌روزرسانی: فهرست تغییرات را بخوانید، تمام پوشه را عوض کنید، نسخه و کامیت جدید را ثبت کنید، ثبت‌های پروژه را بررسی کنید و سپس کنترول‌های جدید یا تغییریافته و محدودیت‌های نامعلوم را فهرست کنید.
- شناسهٔ کنترول هرگز دوباره استفاده نمی‌شود. کنترول کنارگذاشته‌شده با وضعیت `deprecated` در فهرست می‌ماند.
- به‌روزرسانی، بررسی را آغاز نمی‌کند و تأییدهای موجود را تغییر نمی‌دهد.
